from pathlib import Path
import json,hashlib
p=Path('/Users/palma/Documents/Codex/2026-12-03/agent-ieee-tmc-computation-offloading-task/outputs/Offloading_TMC_Research')
def sha(n):return hashlib.sha256((p/n).read_bytes()).hexdigest()
def dg(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def save(n,x):
 f=p/n
 if f.exists():raise RuntimeError('immutable draft ID already exists '+n)
 f.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
# Draft parameter matrix only; final source seal assembled after C3 audit integration.
t=json.loads((p/'configs/v7/cf_target_V7_B_CF_GATE_2.json').read_text());en=json.loads((p/'research/v7/shared_teacher_enrollment.json').read_text());plans=json.loads((p/'results/v7/raw/V7_B_SAMPLING_PLAN_1/target/plans/manifest.json').read_text());rows=[]
for parent,plan in zip(en['parents'],plans['plans']):
 assert parent['run_id']==plan['parent_run_id']
 ident=parent['run_id'].replace('V7_TEACHER_','V7_B_LABEL_'); count=plan['selected_states'];s={k:v for k,v in t.items() if k not in ('source_inputs','source_sha256')};s.update(run_id=ident,collection_stage='labels',source_parent_run_id=parent['run_id'],application=parent['application'],rho=parent['rho'],seed=parent['seed'],parent_group=parent['parent_group'],public_sampling_plan_path='results/v7/raw/V7_B_SAMPLING_PLAN_1/target/plans/'+plan['plan'],max_states=count,counterfactual_branches=count*4,max_counterfactual_branches=count*4,max_learning_related_steps=50000,launch_authorized=False)
 rows.append(dict(spec=s,cpu_limit_seconds=3600,wall_limit_seconds=5400))
save('research/v7/cf_label_parameter_matrix.json',dict(status='DRAFT_HELD_UNSEALED',ordinary_units=20,maximum_branches=sum(x['spec']['counterfactual_branches'] for x in rows),maximum_allocated_steps=1000000,lifetime_label_measured_CPU_seconds_ceiling=24000,rows=rows))
print('parameter-only held20 matrix',sum(x['spec']['counterfactual_branches'] for x in rows))
