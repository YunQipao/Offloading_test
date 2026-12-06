"""Serial administration only: invoke exactly26 separately metered approved runs."""
import json,os,sys,time,hashlib,datetime
from pathlib import Path
import subprocess
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R));os.chdir(R)
from scripts.v7_run_cost_probe import atomic
state=R/'logs/v7/panel26_dispatcher_state.json'
if state.exists():raise RuntimeError('dispatcher exists; inspect before any resume')
start_cpu=time.process_time();start=time.monotonic()
qpath=R/'logs/v7/panel26_queue.json';raw=qpath.read_bytes();ids=json.loads(raw)
assert len(ids)==26 and len(set(ids))==26 and all(x.startswith('V7_APP_PANEL_') for x in ids)
os.sched_setaffinity(0,{sorted(os.sched_getaffinity(0))[0]})
s=dict(status='RUNNING',pid=os.getpid(),queue_sha256=hashlib.sha256(raw).hexdigest(),source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),run_ids=ids,completed=[],current=None,started_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),children_accounting='Each child runner records target+ownCPU; do not bill child aggregate again')
atomic(state,s)
try:
 for rid in ids:
  s['current']=rid;atomic(state,s)
  code=subprocess.run([str(R/'.venv_v6/bin/python'),'-m','scripts.v7_run_single',rid]).returncode
  if code:raise RuntimeError('STOP_NO_RETRY '+rid+' code='+str(code))
  s['completed'].append(rid);s['current']=None;atomic(state,s)
 s['status']='SUCCEEDED'
except BaseException as ex:
 s['status']='FAILED';s['error']=str(ex)
finally:
 s['wall_seconds']=time.monotonic()-start;s['measured_partial_own_cpu_seconds']=time.process_time()-start_cpu
 s['cpu_scope']='parent own process afterimports only, excludes startup/finalwrite/tool/provider; children already accounted once by run receipts'
 s['finished_at_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();atomic(state,s)
print(json.dumps(s),flush=True)
