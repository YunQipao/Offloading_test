from pathlib import Path
import tarfile, hashlib, json, subprocess, datetime
R=Path('/luot/luotao/Offloading_TMC_Research'); import os; os.chdir(R)
a=R/'logs/v6/runtime_stage_1.tar'
assert hashlib.sha256(a.read_bytes()).hexdigest()=='2dd567b3df8df8542911c9692c7e72f103f70540fd4e5f5e97e3eabda9d7f937'
reg=R/'experiments/v6/REGISTRY.jsonl'; assert not reg.exists() or reg.stat().st_size==0
assert hashlib.sha256((R/'EXPERIMENT_REGISTRY.jsonl').read_bytes()).hexdigest()=='6a2af11faf25290c71647b60115177731614dc71211fe7a71090a21484abd3a5'
with tarfile.open(a) as t:
 for m in t.getmembers():
  p=Path(m.name); assert m.isfile() and not p.is_absolute() and '..' not in p.parts and not m.name.startswith('results/') and not m.name.endswith('REGISTRY.jsonl')
 t.extractall(R)
s=json.loads((R/'research/v6/runtime_source_seal.json').read_text())
for n,h in s['source_manifest'].items(): assert hashlib.sha256((R/n).read_bytes()).hexdigest()==h,n
script=R/'logs/v6/resume_correctness_queue.py'
code='''from pathlib import Path
import subprocess,json,datetime,os
R=Path(__file__).resolve().parents[2]; os.chdir(R)
def event(x):
 x['at_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
 with open(R/'logs/v6/resume_correctness_queue_events.jsonl','a') as f: f.write(json.dumps(x)+'\\n'); f.flush(); os.fsync(f.fileno())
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
 b=R/'TRAINING_BUDGET.json'; v=json.loads(b.read_text()); v['execution']['hold']=True; v['execution']['approved_config_hashes']=[]; b.write_text(json.dumps(v,indent=2)+'\\n')
 event(dict(event='QUEUE_CLOSED',error=error))
'''
with script.open('x') as f:f.write(code)
with (R/'logs/v6/resume_correctness_queue_supervisor.log').open('xb') as f:p=subprocess.Popen([str(R/'.venv/bin/python'),str(script)],stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
r=dict(queue_pid=p.pid,private_code_checkpoint='6e93e9f029d8e80ac095b1bc46d812ef29604201',source_sha256=s['source_manifest_sha256'],allowed_calls=6,training_permission=False,profile_permission=False,at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
with (R/'logs/v6/resume_correctness_launcher.json').open('x') as f:json.dump(r,f,indent=2)
print(json.dumps(r))
