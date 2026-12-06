"""Administrative HELD configuration generator; no experiment/permit/budget action.

Source-only proposal. Root requested excluding its independently prepared
V7_D_C3_MODEL_AUDIT_1: this generator creates ONLY20CFlabel pairs +C3prefix12.
No simulator/torch/model imports, task execution, TB reads/writes or PASS claims.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

EXPECTED_MF='538157a477bdf8f1a025b2e3d73578625ea07a7295f0de465518efc74461a081'
MATRIX='research/v7/cf_label_parameter_matrix.json'
PROTOCOL='research/v7/next_stage_protocol.md'
C3='research/v7/c3_logical_configuration.json'
VALUE='research/v7/next_stage_value_admission.md'
CF_A='research/v7/cf_dependency_actual_value.md'
CF_B='research/v7/cf_dependency_actual_reliability.md'
D_B='research/v7/c3_affected_audit_source_reliability.md'
GENERATOR='dcd9f9f312627738b878b6ceaaec173741d38ce96358e37b9cc03848cf9906a8'
POOLS=('research/v7/train_validation_seed_pools.json','research/v7/train_validation_gray_amendment.json','research/v7/shared_teacher_enrollment.json')
MARKS=('results/v7/raw/V7_RGB_GRAY_BATCH_1/target/result.json',)+tuple(
 'results/v7/raw/V7_MOBILENET_CPU_'+mark+'_1/target/'+name+'.json'
 for mark in ('MIXED','NOISE','SMOOTH') for name in ('batch','result'))
SAMPLING='results/v7/raw/V7_B_SAMPLING_PLAN_1'

def digest(x):
 return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def write_held(path,obj):
 raw=(json.dumps(obj,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
 if path.exists():
  if path.read_bytes()!=raw:raise FileExistsError('different existing configuration; root must explicitly preserve/reseal: '+str(path))
  return
 with path.open('xb') as f:f.write(raw)

def prepare(root,expected_source_manifest):
 root=Path(root).resolve();start=time.process_time();wall=time.monotonic()
 def path(name):
  p=Path(name)
  if p.is_absolute() or '..' in p.parts or any('sealed' in v or 'reserved_confirmation' in v for v in p.parts):raise ValueError('nonpublic path')
  p=(root/p).resolve()
  if not p.is_relative_to(root):raise ValueError('outside authorized root')
  return p
 def sha(name):return hashlib.sha256(path(name).read_bytes()).hexdigest()
 def hashes(names):return {n:sha(n) for n in sorted(set(names))}
 # Source inventories only four sanctioned source trees, not research payloads.
 mf={str(p.relative_to(root)):sha(str(p.relative_to(root)))
  for d in ('simulator','baselines','methods','scripts')
  for p in sorted((root/d).rglob('*.py')) if not p.name.startswith('._')}
 mf['requirements-v6-lock.txt']=sha('requirements-v6-lock.txt')
 mh=digest(mf)
 if mh!=expected_source_manifest:raise ValueError('source changed; final root reseal required: '+mh)
 matrix=json.loads(path(MATRIX).read_text());rows=matrix['rows']
 if len(rows)!=20 or len({r['spec']['run_id'] for r in rows})!=20:raise ValueError('exact20frozen label tasks')
 if sum(r['spec']['counterfactual_branches'] for r in rows)!=matrix['maximum_branches'] or matrix['maximum_branches']!=1556:raise ValueError('frozen1556label branches')
 if sum(r['spec']['max_learning_related_steps'] for r in rows)!=1000000:raise ValueError('frozen1m step allocation')
 common=set(MARKS)|set(POOLS)|{MATRIX,PROTOCOL,SAMPLING+'/receipt.json',SAMPLING+'/target/plans/manifest.json'}
 outputs=[]
 def seal(inner,inner_name,outer,review_paths):
  inner['launch_authorized']=False
  write_held(path(inner_name),inner)
  data={n:h for n,h in inner['source_inputs'].items() if not n.endswith('.py')}
  data.update(hashes(review_paths));data[inner_name]=sha(inner_name)
  outer.update(launch_authorized=False,target_spec=inner_name,inputs_sha256=data)
  outer_name='configs/v7/'+outer['run_id']+'.json'
  write_held(path(outer_name),outer)
  outputs.append(dict(run_id=outer['run_id'],operation=outer['operation'],outer=outer_name,outer_sha256=sha(outer_name),
   inner=inner_name,inner_sha256=sha(inner_name),full_source_manifest_sha256=mh,
   ordinary_units=outer['ordinary_units'],training_starts=outer['training_starts'],
   counterfactual_branches=outer['counterfactual_branches'],max_learning_related_steps=outer['max_learning_related_steps'],
   source_review_A=review_paths[0],source_review_B=review_paths[1],execution_status='HELD_NOT_APPROVED'))
 for row in rows:
  inner=json.loads(json.dumps(row['spec']));rid=inner['run_id'];source_parent=inner['source_parent_run_id']
  if inner.get('launch_authorized') is not False or inner['operation']!='b_counterfactual' or inner['collection_stage']!='labels':raise ValueError('held frozen label row')
  if (row['cpu_limit_seconds'],row['wall_limit_seconds'],inner['max_learning_related_steps'])!=(3600,5400,50000):raise ValueError('frozen label resources')
  parent='results/v7/raw/'+source_parent
  names=common|{inner['public_sampling_plan_path']}|{parent+'/'+n for n in ('receipt.json','target/provenance.json','target/result.json','target/public_stream.jsonl')}
  inner['source_inputs']={**mf,**hashes(names)};inner['source_sha256']=digest(inner['source_inputs'])
  outer={k:inner[k] for k in ('run_id','phase','operation','ordinary_units','training_starts','training_configurations','counterfactual_branches','max_learning_related_steps','collection_stage')}
  outer.update(target_module='scripts.v7_b_counterfactual',cpu_limit_seconds=3600,wall_limit_seconds=5400,memory_mib=2048,logical_cpus=1)
  seal(inner,'configs/v7/cf_target_'+rid+'.json',outer,(CF_A,CF_B,VALUE))
 # Audit is intentionally NOT generated or touched; root owns its exact ID.
 cfg=json.loads(path(C3).read_text())
 if cfg['family']!='C3_BC_JOINT_PPO_VALUE_SECONDS' or cfg['max_episodes']!=240 or cfg['value_unit_ms']!=1000:raise ValueError('fixed C3logical identity')
 shared=json.loads(path(POOLS[2]).read_text());fit=[p for p in shared['parents'] if p['parent_group']=='fitting']
 if len(fit)!=12:raise ValueError('exact12fitting teachers')
 teacher_paths=['results/v7/raw/'+p['run_id'] for p in fit]
 d_names=set(MARKS)|set(POOLS)|{C3,PROTOCOL}
 for parent in teacher_paths:d_names|={parent+'/'+n for n in ('receipt.json','target/provenance.json','target/result.json','target/public_stream.jsonl')}
 rid='V7_D_C3_PREFIX12_SEED1'
 inner=dict(run_id=rid,phase='V7',operation='train',launch_authorized=False,ordinary_units=0,training_starts=1,
  counterfactual_branches=0,max_learning_related_steps=30000,clock='FIXED_5MS',model_source_dir='methods',
  generator_source_sha256=GENERATOR,logical_configuration=cfg,model_seed=7308101,replica=0,
  stop_after_episode=12,prefix_episodes=None,resume_checkpoint=None,runtime_source_certificate_path=None,
  teacher_parent_paths=teacher_paths)
 inner['source_inputs']={**mf,**hashes(d_names)};inner['source_sha256']=digest(inner['source_inputs'])
 outer=dict(run_id=rid,phase='V7',operation='train',target_module='scripts.v7_route_d_entry',
  ordinary_units=0,training_starts=1,counterfactual_branches=0,max_learning_related_steps=30000,
  cpu_limit_seconds=2400,wall_limit_seconds=3600,memory_mib=2048,logical_cpus=1,
  logical_configuration_sha256=digest(cfg),model_seed=7308101)
 seal(inner,'configs/v7/learning_target_'+rid+'.json',outer,(VALUE,D_B))
 # Final source recheck detects any concurrent promotion; it cannot authorize.
 if {n:sha(n) for n in mf}!=mf:raise RuntimeError('source changed during generation; all output remainsHELD')
 catalog=dict(status='HELD_CONFIGS_NO_EXECUTION_AUTHORITY',outputs=outputs,
  full_source_manifest=mf,full_source_manifest_sha256=mh,source_matrix_sha256=sha(MATRIX),
  next_stage_protocol_sha256=sha(PROTOCOL),generated_label_ordinary_units=20,
  generated_label_cf_max=1556,generated_label_steps_max=1000000,
  generated_prefix_starts=1,generated_prefix_steps_max=30000,
  logical_configuration_sha256=digest(cfg),audit_excluded='V7_D_C3_MODEL_AUDIT_1; root-owned, untouched',
  prefix_gate='requires actual C3audit evidence and separate root budget/exact launch approval',
  measured_partial_generation_CPU_seconds=time.process_time()-start,wall_seconds=time.monotonic()-wall,
  measurement_scope='this admin function only; interpreter/import/finalcatalogwrite/tool/provider outside scope')
 write_held(path('research/v7/label_c3_held_config_catalog.json'),catalog)
 return catalog

if __name__=='__main__':
 parser=argparse.ArgumentParser(description='Only writesHELD configs, no task launch')
 parser.add_argument('--root',required=True,type=Path)
 parser.add_argument('--expected-source-manifest',default=EXPECTED_MF)
 args=parser.parse_args();result=prepare(args.root,args.expected_source_manifest)
 print(json.dumps({k:v for k,v in result.items() if k not in ('outputs','full_source_manifest')},sort_keys=True))
