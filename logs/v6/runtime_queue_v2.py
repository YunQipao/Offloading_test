"""Project-only serial admin queue. Targets remain gated by reviewed runner."""
from pathlib import Path
import subprocess,json,datetime,os,sys,hashlib
R=Path('/luot/luotao/Offloading_TMC_Research');os.chdir(R)
manifest=Path(sys.argv[1]);plan=json.loads(manifest.read_text());tag=plan['queue_id']
def event(x):
 x['at_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
 with open(R/'logs/v6'/f'{tag}_events.jsonl','a') as f:f.write(json.dumps(x)+'\n');f.flush();os.fsync(f.fileno())
error=None
try:
 for c in plan['configs']:
  p=R/c['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==c['byte_sha256']
  cfg=json.loads(p.read_text());rid=cfg['run_id'];assert not (R/'results/v6/raw'/rid).exists()
  with open(R/'logs/v6'/f'{tag}_{rid}_runner.log','xb') as f:
   child=subprocess.Popen([str(R/'.venv_v6/bin/python'),'scripts/run_v6_experiment.py',c['path']],stdout=f,stderr=subprocess.STDOUT)
   event(dict(event='STARTED',run_id=rid,pid=child.pid));rc=child.wait()
  rows=[json.loads(x) for x in (R/'experiments/v6/REGISTRY.jsonl').read_text().splitlines()]
  row=[x for x in rows if x.get('run_id')==rid][-1] if any(x.get('run_id')==rid for x in rows) else {}
  event(dict(event='ENDED',run_id=rid,returncode=rc,status=row.get('status')))
  if rc or row.get('status')!='SUCCEEDED':raise RuntimeError(str((rid,rc,row.get('status'))))
except BaseException as e:error=repr(e)
finally:
 b=R/'TRAINING_BUDGET.json';v=json.loads(b.read_text());v['execution']['hold']=True;v['execution']['approved_config_hashes']=[]
 tmp=b.with_suffix('.queue_tmp');tmp.write_text(json.dumps(v,indent=2)+'\n');os.replace(tmp,b)
 event(dict(event='QUEUE_CLOSED',error=error))
