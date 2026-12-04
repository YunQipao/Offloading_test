#!/usr/bin/env python3
"""Project-only single-process experiment runner. Linux required for verified limits.
Not a hostile-code sandbox. Only reviewed, non-forking experiment scripts are allowed.
All seeds are separate invocations; comparisons within a seed share the same workload.
"""
import argparse, datetime as dt, fcntl, hashlib, json, os, pathlib, platform
import resource, shutil, signal, subprocess, sys, time, uuid
from budget_accounting import account
ROOT=pathlib.Path(__file__).resolve().parents[1]
REG=ROOT/'EXPERIMENT_REGISTRY.jsonl'
def utc(): return dt.datetime.now(dt.timezone.utc).isoformat()
def digest(obj): return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def append(row):
 with REG.open('a') as f:
  f.write(json.dumps(row,sort_keys=True)+'\n'); f.flush(); os.fsync(f.fileno())
def ledger():
 if not REG.exists(): return []
 # Refuse truncated/corrupt records instead of erasing them.
 return [json.loads(l) for l in REG.read_text().splitlines() if l.strip()]
def current(rows):
 d={}
 for x in rows: d[x['run_id']]=x
 return d

def v5_evaluation_audit(cfg, result, succeeded):
 """Additional opt-in audit for NEW V5 calls; no historical ledger rewriting.
 Source review must establish that the counters instrument actual control flow.
 This validates reported calls, not a hostile-code security boundary.
 """
 contract=result.get('execution_contract')
 if not isinstance(contract,dict):raise ValueError('V5 execution_contract missing')
 calls=contract.get('physical_evaluations')
 if not isinstance(calls,list):raise ValueError('V5 physical call list missing')
 count=contract.get('physical_evaluation_count')
 if type(count) is not int or count!=len(calls):raise ValueError('V5 call count mismatch')
 analytic=contract.get('analytic_evaluations',[])
 analytic_count=contract.get('independent_analytic_evaluation_count',0)
 if not isinstance(analytic,list) or type(analytic_count) is not int or analytic_count!=len(analytic):
  raise ValueError('V5 independent analytic call count mismatch')
 if cfg.get('v5_operation')=='analytic_equivalence':
  if cfg['kind']!='correctness' or cfg.get('budget_run_units')!=2 or count!=0:
   raise ValueError('V5 analytic equivalence is exactly two pure implementations, zero physical entries')
  if not 0<=analytic_count<=2 or (succeeded and analytic_count!=2):
   raise ValueError('V5 analytic equivalence requires two completed implementation calls on success')
  expected=cfg.get('analytic_implementations')
  if expected!=['FROZEN_REFERENCE','SHARED_PREFIX']:
   raise ValueError('V5 analytic implementation identities not frozen')
  if [x.get('policy') for x in analytic if isinstance(x,dict)]!=expected[:analytic_count]:
   raise ValueError('V5 analytic call identities differ from config')
  for key in ('branch_replays','training_episodes','fits','gradient_updates','checkpoint_writes','checkpoint_evaluations','validation_evaluations'):
   if type(contract.get(key)) is not int or contract[key]!=0:
    raise ValueError('V5 pure analytic check forbids '+key)
  if succeeded:
   evidence=result.get('evidence')
   if not isinstance(evidence,list) or len(evidence)!=2 or not all(isinstance(x,dict) for x in evidence):
    raise ValueError('V5 analytic check needs exactly two implementation evidence rows')
   if [x.get('implementation') for x in evidence]!=expected or not all(x.get('passed_execution') is True for x in evidence):
    raise ValueError('V5 analytic implementation evidence mismatch')
   if result.get('equivalence_passed') is not True:
    raise ValueError('V5 analytic success omitted explicit equivalence assertion')
 elif analytic_count or analytic:
  raise ValueError('V5 independent analytic evaluations require their own exact operation/config')
 elif count==0 and succeeded:
  raise ValueError('V5 successful physical run has no physical evaluation')
 # A pre-evaluator failure can report zero physical entries. The outer runner
 # still charges its full reserved attempted-run units, never zero.
 resets=contract.get('environment_reset_count')
 if type(resets) is not int or resets!=0:raise ValueError('V5 resets require a separately reviewed contract')
 for call in calls+analytic:
  if not isinstance(call,dict) or call.get('seed')!=cfg.get('seed'):
   raise ValueError('V5 call seed differs from exact config')
  if not isinstance(call.get('policy'),str) or not call['policy']:
   raise ValueError('V5 call policy missing')
  if not isinstance(call.get('purpose'),str) or not call['purpose']:
   raise ValueError('V5 call purpose missing')
 if cfg.get('v5_operation') in ('fit','probe_learning'):
  for key in ('gradient_updates','checkpoint_writes','checkpoint_evaluations','validation_evaluations'):
   if type(contract.get(key)) is not int or contract[key]<0:
    raise ValueError('V5 training counter missing: '+key)
  if contract['checkpoint_evaluations'] or contract['validation_evaluations']:
   raise ValueError('V5 independent checkpoint/validation calls not authorized in this contract')
 return {'physical':count,'analytic':analytic_count,'billable':count+analytic_count}

def code_manifest():
 files={}
 for pattern in ('scripts/*.py','simulator/*.py','baselines/*.py','methods/*.py','prototypes/*.py','tests/*.py'):
  for p in sorted(ROOT.glob(pattern)):
   if p.name.startswith('.') or p.is_symlink(): continue
   files[str(p.relative_to(ROOT))]=hashlib.sha256(p.read_bytes()).hexdigest()
 return files

def preflight(memory_bytes):
 if platform.system()!='Linux' or not hasattr(os,'sched_setaffinity'):
  raise RuntimeError('WAITING_RESOURCE: verified Linux affinity/address-space enforcement required')
 mem={}
 for line in pathlib.Path('/proc/meminfo').read_text().splitlines():
  k,v=line.split(':',1);mem[k]=int(v.strip().split()[0])*1024
 disk=shutil.disk_usage(ROOT)
 if mem['MemAvailable']<memory_bytes+2*1024**3: raise RuntimeError('WAITING_RESOURCE: insufficient memory headroom')
 if disk.free<256*1024**2: raise RuntimeError('WAITING_RESOURCE: insufficient project disk headroom')
 affinity=sorted(os.sched_getaffinity(0))
 if not affinity: raise RuntimeError('WAITING_RESOURCE: empty CPU affinity')
 return {'timestamp':utc(),'cpu_available':affinity,'memory_available_bytes':mem['MemAvailable'],
         'memory_total_bytes':mem['MemTotal'],'disk_free_bytes':disk.free,'loadavg':os.getloadavg(),
         'host':platform.node(),'os':platform.platform(),'python':sys.version}

def main():
 a=argparse.ArgumentParser();a.add_argument('config');a.add_argument('--inspect',action='store_true');args=a.parse_args()
 cfg_path=pathlib.Path(args.config).resolve();cfg=json.loads(cfg_path.read_text())
 lockdir=ROOT/'locks';lockdir.mkdir(exist_ok=True)
 with (lockdir/'registry.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  state=json.loads((ROOT/'STATE.json').read_text());b=state['budgets']
  rows=ledger();runs=current(rows)
  recon_path=ROOT/'BUDGET_RECONCILIATIONS.jsonl'
  reconciliations=[json.loads(l) for l in recon_path.read_text().splitlines() if l.strip()] if recon_path.exists() else []
  accounting=account(rows,reconciliations,state.get('accounting_extra_cpu_seconds',0))
  spent=accounting['accounted_cpu_seconds']
  active=accounting['unreconciled_started']
  charged_units=accounting['experiment_run_units']
  units=int(cfg.get('budget_run_units',1))
  if not 1<=units<=24:raise RuntimeError('Unapproved subevaluation budget')
  if cfg['kind']=='infrastructure' and units!=1:raise RuntimeError('Infrastructure requires one run unit')
  if args.inspect:
   print(json.dumps(accounting,indent=2));return
  if state.get('execution_hold',True) or state.get('status','').startswith('STOPPED'):
   raise RuntimeError('EXECUTION_HELD: need explicit current-stage exact approval')
  if accounting['unreconciled_unknown_cpu_ids']:
   raise RuntimeError('RECOVERY_REQUIRED: per-ID CPU reconciliation missing')
  config_key=digest({k:v for k,v in cfg.items() if k!='label'})
  if not state.get('experiments_allowed',False) or config_key not in state.get('approved_config_hashes',[]):
   raise RuntimeError('GATE_CLOSED: exact config approval required for every kind')
  now=dt.datetime.now(dt.timezone.utc)
  if now>=dt.datetime.fromisoformat(state['deadline_utc'].replace('Z','+00:00')):raise RuntimeError('BUDGET_EXHAUSTED: time')
  if charged_units+units>b['experiment_runs_limit']:raise RuntimeError('BUDGET_EXHAUSTED: run count')
  if any(x['status'] in ('BUDGET_CONTRACT_FAILED','INVALID_EVIDENCE') for x in runs.values()):
   raise RuntimeError('RECOVERY_REQUIRED: prior experiment evidence/accounting contract needs review')
  if active:
   # Do not silently assume a remote STARTED PID is dead; director must reconcile.
   raise RuntimeError('RECOVERY_REQUIRED: inspect existing STARTED runs before new launch')
  cpu_s=int(cfg.get('cpu_limit_seconds',30));wall_s=float(cfg.get('wall_limit_seconds',60))
  memory=int(cfg.get('memory_mib',1024))*1024**2
  if not 1<=cpu_s<=600 or not 0<wall_s<=600 or not 64*1024**2<=memory<=1024**3:
   raise RuntimeError('Unapproved per-run resource request')
  reserved=cpu_s
  if spent+reserved>b['cpu_core_hours_limit']*3600:raise RuntimeError('BUDGET_EXHAUSTED: CPU reservation')
  if (now+dt.timedelta(seconds=wall_s)).timestamp()>dt.datetime.fromisoformat(state['deadline_utc'].replace('Z','+00:00')).timestamp():
   raise RuntimeError('BUDGET_EXHAUSTED: run would exceed deadline')
  if cfg.get('gpu',False):raise RuntimeError('GPU forbidden')
  entry=(ROOT/cfg['entry']).resolve()
  if not entry.is_relative_to(ROOT) or entry.suffix!='.py' or not entry.is_file():raise RuntimeError('Entry must be project Python file')
  if cfg.get('single_process_reviewed') is not True:raise RuntimeError('Single-process code review attestation required')
  manifest=code_manifest();code_hash=digest(manifest)
  if code_hash not in state.get('approved_code_hashes',[]):
   raise RuntimeError('GATE_CLOSED: code manifest is not approved')
  entry_rel=str(entry.relative_to(ROOT))
  if entry_rel not in manifest:raise RuntimeError('Entry absent from reviewed code manifest')
  if cfg['data_version']!='none' or cfg.get('data_files'):raise RuntimeError('External data not yet approved; only config+seed synthetic inputs allowed')
  # Intentionally exclude display run label, but include replicate tag if explicitly predeclared.
  ident_cfg={k:v for k,v in cfg.items() if k not in ('label',)}
  identity=digest({'config':ident_cfg,'code_hash':code_hash,'data_version':cfg['data_version']})
  if any(x.get('identity')==identity for x in runs.values()):
   print(json.dumps({'status':'DUPLICATE_REFUSED','identity':identity}));return
  pf=preflight(memory)
  run_id=now.strftime('%Y%m%dT%H%M%S')+'-'+uuid.uuid4().hex[:8]
  out=ROOT/'results/raw'/run_id;out.mkdir(parents=True,exist_ok=False)
  (out/'config.json').write_text(json.dumps(cfg,indent=2,sort_keys=True)+'\n')
  (out/'code_manifest.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
  snap=out/'source';snap.mkdir()
  for rel in manifest:
   target=snap/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/rel,target)
   if hashlib.sha256(target.read_bytes()).hexdigest()!=manifest[rel]:raise RuntimeError('Source changed during snapshot')
  try:commit=subprocess.check_output(['git','-C',str(ROOT),'rev-parse','HEAD'],text=True,stderr=subprocess.DEVNULL).strip()
  except Exception:
   version_file=ROOT/'CODE_VERSION.json'
   commit=json.loads(version_file.read_text()).get('git_commit','UNCOMMITTED') if version_file.exists() else 'UNCOMMITTED'
  cmd=[sys.executable,str(snap/entry_rel),'--config',str(out/'config.json'),'--output',str(out/'result.json')]
  record={'run_id':run_id,'kind':cfg['kind'],'idea_id':cfg['idea_id'],'hypothesis_id':cfg['hypothesis_id'],
    'budget_run_units':units,'identity':identity,'config_hash':digest(ident_cfg),'code_hash':code_hash,'git_commit':commit,
    'data_version':cfg['data_version'],'seed':cfg.get('seed'),'command':cmd,'started_at':utc(),
    'status':'STARTED','raw_path':str(out.relative_to(ROOT)),'preflight':pf,
    'limits':{'cpu_seconds':cpu_s,'wall_seconds':wall_s,'memory_bytes':memory,'logical_cpus':1,'gpu':0},
    'resource_scope':'reviewed single process; no experiment subprocesses permitted'}
  # Reserve durably BEFORE launch. If parent crashes, require explicit reconciliation.
  append(record)
  started=time.monotonic();proc=None;usage=None;status=None;timedout=False
  child_cpu_before=resource.getrusage(resource.RUSAGE_CHILDREN)
  def limits():
   os.setsid();os.sched_setaffinity(0,{pf['cpu_available'][0]})
   resource.setrlimit(resource.RLIMIT_AS,(memory,memory))
   resource.setrlimit(resource.RLIMIT_CPU,(cpu_s,cpu_s))
   resource.setrlimit(resource.RLIMIT_FSIZE,(64*1024**2,64*1024**2))
   resource.setrlimit(resource.RLIMIT_CORE,(0,0))
  env=os.environ.copy()
  for key in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS']:
   env[key]='1'
  env['PYTHONPATH']=str(snap);env['CUDA_VISIBLE_DEVICES']='';env['PYTHONHASHSEED']='0';env['PYTHONDONTWRITEBYTECODE']='1'
  with (out/'stdout.log').open('wb') as so,(out/'stderr.log').open('wb') as se:
   try:
    proc=subprocess.Popen(cmd,cwd=snap,env=env,preexec_fn=limits,stdout=so,stderr=se)
    record['pid']=proc.pid;record['process_group']=proc.pid;append(record)
    while True:
     pid,status,polled_usage=os.wait4(proc.pid,os.WNOHANG)
     if pid:
      usage=polled_usage;break
     if time.monotonic()-started>wall_s:
      # Only the exact process group created above; never pattern matching.
      os.killpg(proc.pid,signal.SIGKILL);pid,status,usage=os.wait4(proc.pid,0);timedout=True;break
     time.sleep(.01)
    proc.returncode=os.waitstatus_to_exitcode(status)
    record['returncode']=proc.returncode
    record['status']='TIMEOUT' if timedout else ('SUCCEEDED' if proc.returncode==0 else 'FAILED')
   except BaseException as e:
    if proc is not None and usage is None:
     try:
      os.killpg(proc.pid,signal.SIGKILL);_,status,usage=os.wait4(proc.pid,0)
      proc.returncode=os.waitstatus_to_exitcode(status)
     except ProcessLookupError:pass
    record['status']='INTERRUPTED' if isinstance(e,(KeyboardInterrupt,SystemExit)) else 'LAUNCH_FAILED'
    record['failure_reason']=type(e).__name__+': '+str(e)
   finally:
    after=resource.getrusage(resource.RUSAGE_CHILDREN)
    cpu=usage.ru_utime+usage.ru_stime if usage else (after.ru_utime+after.ru_stime-child_cpu_before.ru_utime-child_cpu_before.ru_stime)
    record['ended_at']=utc();record['root_source_hashes_unchanged']=(code_manifest()==manifest);record['resources']={'wall_seconds':time.monotonic()-started,
      'cpu_seconds':cpu,'cpu_core_hours':cpu/3600,'peak_rss_bytes':usage.ru_maxrss*1024 if usage else None,
      'disk_bytes':sum(p.stat().st_size for p in out.rglob('*') if p.is_file()),'gpu_seconds':0,'disk_scope':'raw payload before final_record.json and shared registry'}
    if record['status']!='SUCCEEDED' and 'failure_reason' not in record:
     record['failure_reason']='wall timeout' if timedout else 'nonzero exit; see preserved stderr'
    if cfg['kind']=='correctness' and (out/'result.json').exists():
     try:
      evidence=json.loads((out/'result.json').read_text()).get('evidence',[])
      if not isinstance(evidence,list) or not all(isinstance(row,dict) for row in evidence):
       raise ValueError('evidence must be a list of objects')
      record['subevaluations']=[{'experiment_id':run_id+'/E'+str(i+1).zfill(3),'implementation':row.get('implementation'),'input_hash':digest(row.get('config',{'tasks':row.get('tasks'),'options':row.get('options')})),'raw_json_pointer':'/evidence/'+str(i),'status':'EXECUTED' if row.get('passed_execution') else 'FAILED','cpu_accounting':'included once in parent process resources'} for i,row in enumerate(evidence)]
      record['actual_subevaluations']=len(evidence)
      if len(evidence)>units:
       record['budget_run_units']=len(evidence)
       record['status']='BUDGET_CONTRACT_FAILED';record['failure_reason']='actual subevaluations exceed reserved units; charged actual and block new launches'
     except Exception as error:
      record['subevaluation_evidence_error']=type(error).__name__+': '+str(error)
      record['status']='INVALID_EVIDENCE';record['failure_reason']='evidence extraction failed; retain reservation and require review'
    if cfg.get('accounting_contract')=='v5-physical-v1' and (out/'result.json').exists():
     result=None
     try:
      result=json.loads((out/'result.json').read_text())
      counts=v5_evaluation_audit(cfg,result,record.get('returncode')==0)
      record['v5_execution_contract']=result['execution_contract']
      record['actual_physical_evaluations']=counts['physical']
      record['actual_independent_analytic_evaluations']=counts['analytic']
      record['actual_billable_evaluations']=counts['billable']
      if counts['billable']>units:
       record['budget_run_units']=max(record['budget_run_units'],counts['billable'])
       record['status']='BUDGET_CONTRACT_FAILED'
       record['failure_reason']='V5 physical/independent analytic evaluations exceed reservation; charge actual and block'
     except Exception as error:
      # Preserve known reported overrun counts even when operation/identity
      # validation failed. Invalid evidence still blocks all subsequent calls.
      contract=result.get('execution_contract',{}) if isinstance(result,dict) else {}
      lists=[contract.get('physical_evaluations'),contract.get('analytic_evaluations',[])] if isinstance(contract,dict) else []
      if len(lists)==2 and all(isinstance(x,list) and all(isinstance(y,dict) for y in x) for x in lists):
       reported=sum(len(x) for x in lists)
       record['reported_evaluation_entries_on_invalid_audit']=reported
       record['budget_run_units']=max(record['budget_run_units'],reported)
      record['v5_audit_error']=type(error).__name__+': '+str(error)
      record['status']='INVALID_EVIDENCE'
      record['failure_reason']='V5 evaluation audit failed; preserve reservation and require review'
    elif cfg.get('accounting_contract')=='v5-physical-v1' and record['status']=='SUCCEEDED':
     record['status']='INVALID_EVIDENCE'
     record['failure_reason']='V5 successful target omitted result/audit; preserve reservation and require review'
    record['raw_hashes']={str(p.relative_to(out)):hashlib.sha256(p.read_bytes()).hexdigest() for p in out.rglob('*') if p.is_file()}
    append(record)
    (out/'final_record.json').write_text(json.dumps(record,indent=2,sort_keys=True)+'\n')
  print(json.dumps({k:record[k] for k in ('run_id','status','raw_path','resources')}))
  if record['status']!='SUCCEEDED':sys.exit(1)
if __name__=='__main__':
 signal.signal(signal.SIGTERM,lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
 main()
