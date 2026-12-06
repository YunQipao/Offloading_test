import json,os,time,subprocess,datetime,hashlib
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from scripts.v7_run_cost_probe import atomic
r=Path.cwd();sfile=r/'logs/v7/next9_diagnostics_state.json'
if sfile.exists():raise RuntimeError('existing state; no automatic resume')
start=time.monotonic();cpu=time.process_time();ids=json.loads((r/'logs/v7/next9_diagnostics_queue.json').read_text());assert len(ids)==len(set(ids))==9
os.sched_setaffinity(0,{min(os.sched_getaffinity(0))})
s=dict(status='RUNNING',pid=os.getpid(),run_ids=ids,completed=[],current=None,started_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat());atomic(sfile,s)
try:
 for rid in ids:
  s['current']=rid;atomic(sfile,s)
  code=subprocess.run([str(r/'.venv_v7/bin/python'),'-m','scripts.v7_learning_runner','--run',rid]).returncode
  if code:raise RuntimeError('STOP_NO_RETRY '+rid)
  s['completed'].append(rid);s['current']=None;atomic(sfile,s)
 s['status']='SUCCEEDED'
except BaseException as ex:s['status']='FAILED';s['error']=repr(ex)
finally:
 s['measured_partial_own_cpu_seconds']=time.process_time()-cpu;s['wall_seconds']=time.monotonic()-start;s['scope']='own parent afterimports only; children separately counted, startup/finalwrite/tool/provider unmeasured';atomic(sfile,s)
print(json.dumps(s),flush=True)
