"""Director administrative serial queue; each target is independently paid by existing runner."""
import datetime,hashlib,json,os,pathlib,resource,subprocess,sys,time
ROOT=pathlib.Path('/luot/luotao/Offloading_TMC_Research')
TAG='V5_E2_STRUCTURAL_20261204'
EVENTS=ROOT/'logs'/f'{TAG}_queue_events.jsonl'
wall0=time.monotonic();cpu0=time.process_time();children0=resource.getrusage(resource.RUSAGE_CHILDREN)
measured_target_cpu=0.0;done=[];reason=None;paired_components={}

def event(row):
 row['at_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
 with EVENTS.open('a') as f:f.write(json.dumps(row,sort_keys=True)+'\n');f.flush();os.fsync(f.fileno())

def latest():
 rows=[json.loads(x) for x in (ROOT/'EXPERIMENT_REGISTRY.jsonl').read_text().splitlines()]
 return {x['run_id']:x for x in rows}

try:
 matrix=json.loads((ROOT/'configs/v5_e2/matrix.json').read_text());assert matrix['config_count']==20
 source=json.loads((ROOT/'research/v5/e2_source_freeze.json').read_text())
 for rel,h in source['files'].items():assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==h
 for row in matrix['execution_order'][10:20]:
  path=ROOT/row['path'];assert row['cost_regime']=='COMMON_FIXED_5MS' and row['conditional']
  assert hashlib.sha256(path.read_bytes()).hexdigest()==row['byte_sha256']
  before=set(latest());log=ROOT/'logs'/f'{TAG}_{row["execution_order"]:02d}_runner.log'
  cmd=[str(ROOT/'.venv/bin/python'),str(ROOT/'scripts/run_experiment.py'),str(path)]
  with log.open('xb') as out:
   proc=subprocess.Popen(cmd,cwd=ROOT,stdin=subprocess.DEVNULL,stdout=out,stderr=subprocess.STDOUT,start_new_session=True,close_fds=True)
   event(dict(event='RUNNER_STARTED',order=row['execution_order'],config=row['path'],runner_pid=proc.pid,command=cmd))
   rc=proc.wait()
  after=latest();new=set(after)-before
  if len(new)!=1:raise RuntimeError('not exactly one new durable attempt; inspect runner log')
  record=after[new.pop()];measured_target_cpu+=record.get('resources',{}).get('cpu_seconds',0)
  if record['status']=='STARTED':raise RuntimeError('unreconciled STARTED; stop')
  raw=ROOT/record['raw_path'];commit=raw/'prephysical_commitment.json'
  event(dict(event='RUNNER_FINISHED',order=row['execution_order'],run_id=record['run_id'],status=record['status'],returncode=rc))
  done.append(record['run_id'])
  if not record.get('root_source_hashes_unchanged'):raise RuntimeError('source identity changed')
  if not commit.exists():raise RuntimeError('missing prephysical commitment; unknown cause')
  commitment=json.loads(commit.read_text());components=commitment['exogenous_component_sha256'];stream=row['stream_index']
  if stream in paired_components and paired_components[stream]!=components:raise RuntimeError('paired full-horizon exogenous commitments differ')
  paired_components[stream]=components
  result=json.loads((raw/'result.json').read_text()) if (raw/'result.json').exists() else None
  if record['status']=='SUCCEEDED':
   assert record.get('actual_physical_evaluations')==1 and record.get('actual_billable_evaluations')==1
  elif (record['status']=='FAILED' and result and record.get('actual_physical_evaluations')==1
        and str(result['evidence'][0].get('failure','')).startswith('ForecastLimit:')):
   event(dict(event='DECLARED_FORECAST_COST_LIMIT_CONTINUE',run_id=record['run_id']))
  else:raise RuntimeError('non-success without independently recognizable predeclared ForecastLimit; STOP dependent launches')
  time.sleep(0.1)
except BaseException as error:
 reason=type(error).__name__+': '+str(error)
 event(dict(event='QUEUE_STOPPED',reason=reason,completed_attempt_ids=done))
finally:
 # Administrative Director gate closure, not a policy/model operation.
 s=json.loads((ROOT/'STATE.json').read_text());s['execution_hold']=True;s['experiments_allowed']=False;s['approved_config_hashes']=[];s['approved_code_hashes']=[]
 s['v5']['e2_structural_queue_finished_ids']=done;s['v5']['e2_structural_queue_failure']=reason;s['v5']['active_run']=None
 temp=ROOT/'STATE.json.queue-tmp'
 with temp.open('w') as f:json.dump(s,f,ensure_ascii=False,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
 os.replace(temp,ROOT/'STATE.json')
 children=resource.getrusage(resource.RUSAGE_CHILDREN)
 total_children_cpu=children.ru_utime+children.ru_stime-children0.ru_utime-children0.ru_stime
 event(dict(event='QUEUE_CLOSED',attempts=len(done),stop_reason=reason,wall_seconds=time.monotonic()-wall0,
   administrative_self_cpu_seconds=time.process_time()-cpu0,waited_children_cpu_seconds=total_children_cpu,
   target_cpu_already_in_registry_seconds=measured_target_cpu,
   administrative_overhead_not_in_target_registry_seconds=max(0,total_children_cpu-measured_target_cpu)+time.process_time()-cpu0,
   accounting_scope='POSIX waited-child CPU includes runner descendants; subtract exactly registered target wait4 CPU; queue startup/imports and external SSH unmetered'))
if reason:sys.exit(1)
