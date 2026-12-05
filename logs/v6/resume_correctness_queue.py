from pathlib import Path
import subprocess,json,datetime,os
R=Path(__file__).resolve().parents[2]; os.chdir(R)
def event(x):
 x['at_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
 with open(R/'logs/v6/resume_correctness_queue_events.jsonl','a') as f: f.write(json.dumps(x)+'\n'); f.flush(); os.fsync(f.fileno())
error=None
try:
 for c in sorted((R/'configs/v6/runtime').glob('*CORRECTNESS*.json')):
  cfg=json.loads(c.read_text()); rid=cfg['run_id']; assert not (R/'results/v6/raw'/rid).exists()
  with open(R/'logs/v6'/f'{rid}_runner.log','xb') as f:
   p=subprocess.Popen([str(R/'.venv_v6/bin/python'),'scripts/run_v6_experiment.py',str(c.relative_to(R))],stdout=f,stderr=subprocess.STDOUT)
   event(dict(event='STARTED',run_id=rid,pid=p.pid)); rc=p.wait()
  rows=[json.loads(x) for x in (R/'experiments/v6/REGISTRY.jsonl').read_text().splitlines()]
  row=[x for x in rows if x.get('run_id')==rid][-1] if any(x.get('run_id')==rid for x in rows) else {}
  event(dict(event='ENDED',run_id=rid,returncode=rc,status=row.get('status')))
  if rc or row.get('status')!='SUCCEEDED': raise RuntimeError(str((rid,rc,row.get('status'))))
except BaseException as e: error=repr(e)
finally:
 b=R/'TRAINING_BUDGET.json'; v=json.loads(b.read_text()); v['execution']['hold']=True; v['execution']['approved_config_hashes']=[]; b.write_text(json.dumps(v,indent=2)+'\n')
 event(dict(event='QUEUE_CLOSED',error=error))
