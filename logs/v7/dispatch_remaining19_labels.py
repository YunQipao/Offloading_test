"""SOURCE ONLY: fixed19 label dispatcher, not run/approved by this author.

Reads Root's exact staged approvals and live budget; NEVER mutates budget or
permits. Delegates every real run to existing v7_cf_runner, serial, fail-stop.
Use only after D C3prefix success, exact independent review and Root release.
"""
import argparse
import datetime as dt
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import time

STAGED='research/v7/b_remaining19_exact_staged_approvals.json'
PROBE='V7_D_C3_PREFIX12_SEED1'
LIFETIME_CPU=24000

def require(ok,msg):
 if not ok:raise RuntimeError(msg)

def digest(value):return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def now():return dt.datetime.now(dt.timezone.utc)

def atomic(path,value):
 tmp=path.with_name(path.name+'.pending')
 with tmp.open('w') as f:json.dump(value,f,sort_keys=True,indent=2,allow_nan=False);f.write('\n');f.flush();os.fsync(f.fileno())
 os.replace(tmp,path)
 fd=os.open(path.parent,os.O_RDONLY)
 try:os.fsync(fd)
 finally:os.close(fd)

def append(path,value):
 with path.open('a') as f:f.write(json.dumps(value,sort_keys=True,allow_nan=False)+'\n');f.flush();os.fsync(f.fileno())

def checked_path(root,relative):
 p=Path(relative)
 require(not p.is_absolute() and '..' not in p.parts,'nonrelative input')
 require(not any('sealed' in x or 'reserved_confirmation' in x for x in p.parts),'nonpublic input')
 p=(root/p).resolve();require(p.is_relative_to(root),'outside project');return p

def source_manifest(root):
 result={str(p.relative_to(root)):sha(checked_path(root,str(p.relative_to(root))))
  for d in ('simulator','baselines','methods','scripts') for p in sorted((root/d).rglob('*.py')) if not p.name.startswith('._')}
 result['requirements-v6-lock.txt']=sha(root/'requirements-v6-lock.txt');return result

def registry_records(root):
 rows=[]
 with (root/'experiments/v7/REGISTRY.jsonl').open() as stream:
  for line in stream:
   require(bool(line.strip()),'blank/corrupt registry');rows.append(json.loads(line))
 return rows

def label_history(rows):
 starts={};finals={}
 for row in rows:
  config=row.get('config',{})
  if config.get('operation')!='b_counterfactual' or config.get('collection_stage')!='labels':continue
  ident=row['run_id'];status=row['status']
  if status=='STARTED':
   require(ident not in starts,'duplicate label STARTED');starts[ident]=row
  elif status in ('SUCCEEDED','FAILED'):
   require(ident not in finals,'duplicate label terminal');finals[ident]=row
  else:raise RuntimeError('unknown label status '+status)
 require(set(starts)==set(finals),'unresolved STARTED label task; Director reconciliation required')
 total=0.
 for ident,row in finals.items():
  cpu=row.get('measured_target_cpu_seconds')
  require(type(cpu) in (int,float) and math.isfinite(cpu) and cpu>=0,'unknown label target CPU '+ident)
  require(row['config_sha256']==starts[ident]['config_sha256'] and row['source_sha256']==starts[ident]['source_sha256'],'label source/config changed within task')
  total+=cpu
 require('V7_B_LABEL_FIT_01' in finals and finals['V7_B_LABEL_FIT_01']['status']=='SUCCEEDED','first full parent not successful')
 require(total<=LIFETIME_CPU,'lifetime label target CPU exhausted')
 return starts,finals,total

def exact_success(root,rid,approval,config,starts,finals):
 if rid not in finals:
  require(rid not in starts and not (root/'results/v7/raw'/rid).exists(),'existing unknown/partial output; no replay')
  return False
 row=finals[rid]
 require(row['status']=='SUCCEEDED','failed label task cannot be retried/skipped: '+rid)
 require(row['source_sha256']==approval['source_sha256'] and row['source_manifest']==approval['source_manifest'],'completed source differs: '+rid)
 require(row['config_sha256']==approval['config_sha256'] and row['config']==config,'completed config differs: '+rid)
 require(row.get('exit_code')==0 and row.get('timed_out') is False and row.get('parent_error') is None and row.get('result_error') is None,'completed target not clean')
 require(not row.get('partial_counter_unknown') and row.get('unresolved_cf_capacity')==0 and row.get('unresolved_step_capacity')==0,'completed counters unresolved')
 receipt=root/'results/v7/raw'/rid/'receipt.json'
 require(receipt.is_file() and json.loads(receipt.read_text())==row,'receipt/registration mismatch')
 require(row['interaction_accounting']['ordinary_registered'] is True,'ordinary not registered')
 return True

def probe_success(root,mh):
 base=root/'results/v7/raw'/PROBE
 require((base/'receipt.json').is_file() and (base/'target/result.json').is_file(),'C3probe not yet complete')
 receipt=json.loads((base/'receipt.json').read_text());result=json.loads((base/'target/result.json').read_text())
 cfg=json.loads((root/'research/v7/c3_logical_configuration.json').read_text())
 require(receipt['status']=='SUCCEEDED' and receipt['source_sha256']==mh and receipt['config']['operation']=='train','C3probe source/status mismatch')
 require(receipt['config']['model_seed']==7308101 and receipt['config']['logical_configuration_sha256']==digest(cfg),'C3probe config mismatch')
 require(result['status']=='PREFIX_COMPLETE' and result['outcome']['trained_episodes_total']==12,'C3probe did not complete12episodes')
 require(result['outcome']['value_unit_ms']==1000,'C3probe wrong value coordinate')

def boundary(root,staged,configurations):
 b=json.loads((root/'TRAINING_BUDGET_V7.json').read_text());u=b['usage'];e=b['execution']
 require(b['phase']=='V7' and not u['active_run_ids'] and not u.get('blocking_records'),'active/unresolved project task; stop without interference')
 require(now()<dt.datetime.fromisoformat(b['deadline_utc']),'V7deadline')
 mf=source_manifest(root);mh=digest(mf)
 require(mh==staged['source_sha256'],'source changed')
 probe_success(root,mh)
 rows=registry_records(root);starts,finals,total=label_history(rows)
 done=[];pending=[]
 for rid in staged['run_order']:
  a=staged['run_approvals'][rid];c=configurations[rid]
  require(a['source_manifest']==mf and a['source_sha256']==mh,'staged source mismatch')
  require(sha(root/'configs/v7'/(rid+'.json'))==a['config_sha256'],'config changed: '+rid)
  (done if exact_success(root,rid,a,c,starts,finals) else pending).append(rid)
 require(set(e['run_approvals'])==set(pending),'TB approval set differs from remaining exact queue')
 for rid in pending:require(e['run_approvals'][rid]==staged['run_approvals'][rid],'TB/staged approval mismatch: '+rid)
 if pending:require(e['hold'] is False,'Root has not released queue')
 # Registration and settlement must agree; no completed receipt is counted as
 # free just because dispatcher skips its already-paid exact identity.
 b_finals={}
 for row in rows:
  if row.get('config',{}).get('operation')=='b_counterfactual' and row.get('status') in ('SUCCEEDED','FAILED'):
   require(row['run_id'] not in b_finals,'duplicate B settlement');b_finals[row['run_id']]=row
 require(u.get('route_B_counterfactual_branches',0)==sum(r['counterfactual_registered_attempts'] for r in b_finals.values()),'B registry/ledger CF settlement differs')
 require(u['ordinary_evaluations']>=len(starts) and u['measured_experiment_cpu_seconds']+1e-8>=total,'label registration/CPU not reflected in ledger')
 return done,pending,total,b

def run(root,resume):
 root=Path(root).resolve();require(sys.platform=='linux','Linux project runner required')
 start_cpu=time.process_time();start_wall=time.monotonic()
 directory=root/'logs/v7/remaining19_labels_dispatch';directory.mkdir(parents=True,exist_ok=True)
 state_path=root/'logs/v7/remaining19_labels_dispatch_state.json'
 history=directory/'dispatcher_history.jsonl'
 lock=(root/'experiments/v7/REMAINING19_DISPATCH.lock').open('a')
 fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
 raw=(root/STAGED).read_bytes();staged=json.loads(raw);ids=staged['run_order']
 require(len(ids)==19 and len(set(ids))==19 and set(staged['run_approvals'])==set(ids),'exact19IDs required')
 require(staged['label_target_CPU_lifetime_ceiling']==LIFETIME_CPU and staged['maximum_new_ordinary_units']==19 and staged['maximum_new_counterfactual_branches']==1456 and staged['maximum_new_allocated_advances']==950000,'staged fixed envelope differs')
 require(staged['activation_requires_C3_probe_success_no_active'] is True,'probe activation contract')
 if state_path.exists():
  require(resume,'existing dispatcher state; explicit Director --resume required')
  old=json.loads(state_path.read_text())
  require(old['staged_sha256']==hashlib.sha256(raw).hexdigest() and old['dispatcher_source_sha256']==sha(Path(__file__).resolve()),'resume identity changed')
  append(history,dict(event='PRESERVED_PRIOR_STATE',state=old))
 else:require(not resume,'resume requested without prior state')
 configurations={rid:json.loads((root/'configs/v7'/(rid+'.json')).read_text()) for rid in ids}
 for rid,c in configurations.items():
  require(c['run_id']==rid and c['operation']=='b_counterfactual' and c['collection_stage']=='labels' and c['ordinary_units']==1 and c['training_starts']==0 and c['launch_authorized'] is True,'exact released label configuration')
 require(sum(c['counterfactual_branches'] for c in configurations.values())==1456 and sum(c['max_learning_related_steps'] for c in configurations.values())==950000,'configuration envelope differs')
 os.sched_setaffinity(0,{sorted(os.sched_getaffinity(0))[0]})
 state=dict(status='STARTING',pid=os.getpid(),dispatcher_source_sha256=sha(Path(__file__).resolve()),
  staged_sha256=hashlib.sha256(raw).hexdigest(),source_sha256=staged['source_sha256'],run_order=ids,
  current=None,completed=[],deduplicated=[],children=[],started_at_utc=now().isoformat(),
  cpu_scope='own process_time afterimports only; child runner/target CPU already charged by receipts, never summed again')
 def save():
  state['measured_partial_own_cpu_seconds']=time.process_time()-start_cpu
  state['wall_seconds']=time.monotonic()-start_wall;state['updated_at_utc']=now().isoformat();atomic(state_path,state)
 save()
 try:
  done,pending,total,b=boundary(root,staged,configurations);state['deduplicated']=done;state['completed']=done
  state['label_target_CPU_lifetime_seconds']=total;state['status']='RUNNING';save()
  for rid in ids:
   done,pending,total,b=boundary(root,staged,configurations)
   state['completed']=done;state['label_target_CPU_lifetime_seconds']=total
   if rid in done:continue
   require(pending and rid==pending[0],'cannot skip an unfinished parent')
   c=configurations[rid]
   require(total+c['cpu_limit_seconds']+60<=LIFETIME_CPU,'label lifetime CPU cannot cover next full allocation; STOP')
   require(c['cpu_limit_seconds']==3600 and c['wall_limit_seconds']==5400,'frozen label resource ceiling')
   for rel,expected in c['inputs_sha256'].items():require(sha(checked_path(root,rel))==expected,'next input changed: '+rel)
   command=[str(root/'.venv_v7/bin/python'),'-m','scripts.v7_cf_runner','--run',rid]
   output=directory/(rid+'.runner_stdout.log');require(not output.exists(),'existing unknown child log; no automatic replay')
   state['current']=rid;state['next_command']=command;save()
   with output.open('xb') as stream:
    process=subprocess.Popen(command,cwd=root,stdout=stream,stderr=subprocess.STDOUT,start_new_session=True,
     env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',CUDA_VISIBLE_DEVICES=''))
    child=dict(run_id=rid,pid=process.pid,command=command,stdout=str(output.relative_to(root)),started_at_utc=now().isoformat())
    state['children'].append(child);save();child_wall=time.monotonic()
    while True:
     try:code=process.wait(timeout=30);break
     except subprocess.TimeoutExpired:
      state['heartbeat_at_utc']=now().isoformat();save()
      if time.monotonic()-child_wall>c['wall_limit_seconds']+120:
       state['status']='STOPPED_UNRESOLVED_CHILD';state['error']='runner exceeded finite watchdog; no kill/relaunch, Director reconcile owned PID'
       save();return 1
   child.update(exit_code=code,finished_at_utc=now().isoformat());save()
   require(code==0,'CF runner failed; no retry or next parent: '+rid)
   done,pending,total,b=boundary(root,staged,configurations)
   require(rid in done,'successful process lacks exact settled successful receipt')
   state['current']=None;state['completed']=done;state['label_target_CPU_lifetime_seconds']=total;save()
  state['status']='SUCCEEDED';state['finished_at_utc']=now().isoformat();save();return 0
 except BaseException as exc:
  state['status']='STOPPED_FAILURE';state['error']=repr(exc);state['finished_at_utc']=now().isoformat();save();return 1
 finally:
  append(history,dict(event='DISPATCHER_FINAL',state=state))

if __name__=='__main__':
 parser=argparse.ArgumentParser(description='Exact19 fail-stop dispatcher; never edits budget/permission')
 parser.add_argument('--root',required=True,type=Path);parser.add_argument('--resume',action='store_true')
 args=parser.parse_args();sys.exit(run(args.root,args.resume))
