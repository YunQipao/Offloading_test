"""Recovered administrative dispatcher; exactly frozen14 targets, never retries."""
import json,os,sys,time,hashlib,datetime,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R));os.chdir(R)
from scripts.v7_run_cost_probe import atomic
state=R/'logs/v7/platform14_retry_dispatcher_state.json'
if state.exists():raise RuntimeError('existing dispatcher; inspect, no automatic resume')
t0=time.monotonic();c0=time.process_time()
s=dict(status='STARTING',pid=os.getpid(),source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),run_ids=[],completed=[],current=None,started_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),children_accounting='only child run receipts count target+runnerCPU; do not sum waited children again')
atomic(state,s)
try:
 raw=(R/'logs/v7/platform14_retry_queue.json').read_bytes();ids=json.loads(raw)
 if len(ids)!=14 or len(set(ids))!=len(ids) or not all(x.startswith('V7_PLATFORM_') for x in ids):raise RuntimeError('invalid exact14 queue')
 b=json.loads((R/'TRAINING_BUDGET_V7.json').read_text())
 if b['usage']['ordinary_evaluations']!=290 or b['usage']['active_run_ids'] or set(b['execution']['run_approvals'])!=set(ids):raise RuntimeError('unexpected ledger; inspect instead of retry')
 os.sched_setaffinity(0,{sorted(os.sched_getaffinity(0))[0]})
 s.update(status='RUNNING',run_ids=ids,queue_sha256=hashlib.sha256(raw).hexdigest());atomic(state,s)
 for rid in ids:
  s['current']=rid;atomic(state,s)
  code=subprocess.run([str(R/'.venv_v6/bin/python'),'-m','scripts.v7_run_single',rid]).returncode
  if code:raise RuntimeError('STOP_NO_RETRY '+rid+' code='+str(code))
  s['completed'].append(rid);s['current']=None;atomic(state,s)
 s['status']='SUCCEEDED'
except BaseException as ex:
 s['status']='FAILED';s['error']=repr(ex)
finally:
 s['wall_seconds']=time.monotonic()-t0;s['measured_partial_own_cpu_seconds']=time.process_time()-c0
 s['cpu_scope']='parent only afterimports through main work, excludes startup/finalwrite/tool/provider; no child CPU doublecharge'
 s['finished_at_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();atomic(state,s)
print(json.dumps(s),flush=True)
