from pathlib import Path
import datetime as dt
import hashlib,json,sys,tarfile,shutil
B=Path('/Users/palma/Documents/Codex/2026-12-03/agent-ieee-tmc-computation-offloading-task')
P=B/'outputs/Offloading_TMC_Research';W=B/'work/v3';E=W/'baseline_engineering'
SHA='a0798144648b86b22d300578076a651f3c0cd7fef9d927c28f8fa54af35969fc'
def sha(x):return hashlib.sha256(x).hexdigest()
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
sys.path.insert(0,str(P/'scripts'))
from budget_accounting import account
mode=sys.argv[1];s=json.loads((P/'STATE.json').read_text())
assert sha((P/'prototypes/recovery_b_rev2.py').read_bytes())==s['v3']['frozen_rollout_sha256']
assert dt.datetime.now(dt.timezone.utc)<dt.datetime.fromisoformat(s['deadline_utc'].replace('Z','+00:00'))
if mode=='stage':
 assert s['execution_hold'] and not s['experiments_allowed']
 assert sha((E/'prototypes/v3_mature_baselines.py').read_bytes())==SHA
 for tag in ('a','b'):
  report=(W/('baseline_code_review_'+tag+'.md')).read_text()
  assert SHA in report and 'GO' in report
  shutil.copyfile(W/('baseline_code_review_'+tag+'.md'),P/'reviews'/('v3_baseline_code_'+tag+'.md'))
 target=P/'prototypes/v3_mature_baselines.py';assert not target.exists();shutil.copyfile(E/'prototypes/v3_mature_baselines.py',target)
 dest=P/'configs/v3_mature_baselines';dest.mkdir(exist_ok=False)
 manifests={}
 for f in sorted((E/'configs').glob('*.json')):
  d=json.loads(f.read_text());assert d['single_process_reviewed'] is False
  d['single_process_reviewed']=True
  out=dest/f.name;out.write_text(json.dumps(d,sort_keys=True,indent=2)+'\n')
  manifests[str(out.relative_to(P))]={'sha256':sha(out.read_bytes()),'gate_hash':sha(canonical({k:v for k,v in d.items() if k!='label'}))}
 assert len(manifests)==8
 (P/'research/v3/baseline_approved_configs.json').write_text(json.dumps(manifests,indent=2)+'\n')
 for name in ('spec.md','handoff.md','paper_fixtures.md','static_audit.json','source_manifest.json','implementation_fixes.md'):
  shutil.copyfile(E/name,P/'research/v3'/('baseline_'+name))
elif mode=='approve':
 assert sha((P/'prototypes/v3_mature_baselines.py').read_bytes())==SHA
 a=account([json.loads(x) for x in (P/'EXPERIMENT_REGISTRY.jsonl').read_text().splitlines()],[json.loads(x) for x in (P/'BUDGET_RECONCILIATIONS.jsonl').read_text().splitlines()],s['accounting_extra_cpu_seconds'])
 assert a['experiment_run_units']==140 and not a['unreconciled_started'] and not a['unreconciled_unknown_cpu_ids']
 configs=json.loads((P/'research/v3/baseline_approved_configs.json').read_text())
 manifest={str(f.relative_to(P)):sha(f.read_bytes()) for pat in ('scripts/*.py','simulator/*.py','baselines/*.py','methods/*.py','prototypes/*.py','tests/*.py') for f in sorted(P.glob(pat)) if not f.name.startswith('.') and not f.is_symlink()}
 for rel,item in configs.items():assert sha((P/rel).read_bytes())==item['sha256']
 s.update(experiments_allowed=True,execution_hold=False,approved_config_hashes=[x['gate_hash'] for x in configs.values()],approved_code_hashes=[sha(canonical(manifest))],pending_configs=list(configs),stage='V3_MATURE_BASELINES_8_EXACT_APPROVED')
 s['v3']['approved_baseline_units']=8
 template=(P/'logs/B_confirmation_queue.py').read_text();start=template.index('configs=');end=template.index('\nlog=',start)
 template=template[:start]+'configs='+repr(list(configs))+template[end:]
 template=template.replace('B_confirmation_queue.log','v3_baseline_queue.log')
 (P/'logs/v3_baseline_queue.py').write_text(template)
 (P/'STATE.json').write_text(json.dumps(s,indent=2)+'\n')
 with tarfile.open(W/'baseline_ready.tar.gz','w:gz') as t:
  for rel in list(manifest)+list(configs)+['STATE.json','CODE_VERSION.json','BUDGET_RECONCILIATIONS.jsonl','logs/v3_baseline_queue.py']:t.add(P/rel,arcname=rel)
 print(json.dumps({'units':8,'manifest_hash':sha(canonical(manifest)),'accounting':a}))
elif mode=='pull':
 with tarfile.open(W/'baseline_results.tar.gz','r:gz') as t:
  for m in t.getmembers():
   if not m.isfile():continue
   f=P/m.name;assert str(f.resolve()).startswith(str(P.resolve())+'/')
   data=t.extractfile(m).read()
   if f.exists():
    old=f.read_bytes()
    if f.name=='EXPERIMENT_REGISTRY.jsonl':assert data.startswith(old)
    else:assert data==old;continue
   f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(data)
 a=account([json.loads(x) for x in (P/'EXPERIMENT_REGISTRY.jsonl').read_text().splitlines()],[json.loads(x) for x in (P/'BUDGET_RECONCILIATIONS.jsonl').read_text().splitlines()],s['accounting_extra_cpu_seconds'])
 s.update(experiments_allowed=False,execution_hold=True,approved_config_hashes=[],approved_code_hashes=[],pending_configs=[],stage='V3_MATURE_BASELINES_EXECUTED_PENDING_ANALYSIS',accounting_summary=a)
 s['usage'].update(experiment_runs=a['experiment_run_units'],experiment_run_units=a['experiment_run_units'],cpu_seconds=a['measured_cpu_seconds'],launch_count=a['controlled_launches'],cpu_budget_accounted_seconds=a['accounted_cpu_seconds'])
 s['budget_remaining'].update(experiment_run_units=200-a['experiment_run_units'],cpu_core_hours=96-a['accounted_cpu_seconds']/3600,wall_seconds=(dt.datetime.fromisoformat(s['deadline_utc'].replace('Z','+00:00'))-dt.datetime.now(dt.timezone.utc)).total_seconds())
 (P/'STATE.json').write_text(json.dumps(s,indent=2)+'\n');print(json.dumps(a))
else:raise ValueError(mode)
