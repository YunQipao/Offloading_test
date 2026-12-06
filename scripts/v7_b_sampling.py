"""HELD source-only public B sampling-plan preparation; no physical world.

No author import/test/execution. This derives frozen metadata from20 already
paid public streams, never labels, rewards, future private state or simulator.
"""
import hashlib
import json
import os
from pathlib import Path

SAMPLING_SEED=730611
SCHEMA='v7-B-public-stratified-reservoir-plan-v1'

def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def exclusive(path,obj):
    with path.open('x') as f:
        json.dump(obj,f,sort_keys=True,allow_nan=False);f.write('\n');f.flush();os.fsync(f.fileno())

def public_stratum(public):
    # Exact source B public_stratum; duplicated only to avoid importing actor.
    p=max(public['public_model']['edge_P_ms']);now=public['time_ms'];reports=public['reports']
    age=max(now-r['snapshot_ms'] for r in reports) if reports else 2*p
    waiting=sum(len(r.get('waiting_job_ids',[])) for r in reports)
    return (bool(public['location_job_order']),len(public['upload_choices'])>2,
            min(2,int(age//p)),0 if waiting==0 else 1 if waiting<=4 else 2)

def plan_one(stream,*,parent,max_states):
    if not 1<=max_states<=25:raise ValueError('state cap')
    hasher=hashlib.sha256();eligible=invocations=0;reps={};reservoir=[];counts={};previous=-1
    with Path(stream).open('rb') as f:
        for raw in f:
            hasher.update(raw);record=json.loads(raw);public=record['public']
            invocations+=1
            if record['invocation_ordinal']!=invocations or public['time_ms']<=previous:raise ValueError('public chronology')
            previous=public['time_ms']
            if record['public_sha256']!=digest(public):raise ValueError('public row identity')
            law=public['public_model']
            if (law['v7_application'],law['v7_nominal_local_rho'],law['v6_cost_regime'])!=(parent['application'],parent['rho'],'FIXED_5MS'):raise ValueError('public law versus enrollment')
            if not (public['location_job_order'] or len(public['upload_choices'])>2):continue
            eligible+=1;stratum=public_stratum(public);counts[stratum]=counts.get(stratum,0)+1
            item=dict(eligible_ordinal=eligible,public_sha256=digest(public),public_stratum=list(stratum),
                invocation_ordinal=invocations,public_time_ms=public['time_ms'])
            priority=digest(dict(sampling_seed=SAMPLING_SEED,parent=parent['run_id'],ordinal=eligible,
                snapshot=item['public_sha256'],purpose='B-public-stratified-reservoir-v1'))
            entry=(priority,item)
            if stratum not in reps or priority<reps[stratum][0]:reps[stratum]=entry
            reservoir.append(entry);reservoir.sort(key=lambda x:x[0]);reservoir=reservoir[:max_states]
    # Final reservoir selection uses public stream only, no branch labels.
    representatives=sorted(reps.items(),key=lambda x:digest(dict(seed=SAMPLING_SEED,stratum=list(x[0]))))
    selected={e[1]['eligible_ordinal']:e[1] for _,e in representatives[:max_states]}
    for _,item in reservoir:
        if len(selected)>=max_states:break
        selected.setdefault(item['eligible_ordinal'],item)
    return dict(schema=SCHEMA,parent_world_id=parent['run_id'],parent_group=parent['parent_group'],
        public_stream_sha256=hasher.hexdigest(),sampling_seed=SAMPLING_SEED,invocations=invocations,
        eligible_invocations=eligible,max_states=max_states,
        stratum_counts=[dict(stratum=list(k),count=v) for k,v in sorted(counts.items())],
        selection='one-pass keyed minimum per public stratum then keyed global reservoir; no labels/outcomes',
        states=[selected[k] for k in sorted(selected)],future_label_access=False)

def prepare(*,root,spec,output,permit):
    root,output=Path(root).resolve(),Path(output)
    if not permit.get('processing_gate') or not spec.get('launch_authorized'):raise PermissionError('HELD')
    if permit.get('spec_identity')!=digest(spec):raise PermissionError('exact processing identity')
    if (spec['operation'],spec['sampling_seed'])!=('b_public_sampling_plan',SAMPLING_SEED):raise ValueError('frozen sampler')
    inputs=spec['inputs_sha256']
    for rel,sha in inputs.items():
        p=Path(rel)
        if p.is_absolute() or '..' in p.parts or any('sealed' in x or 'reserved_confirmation' in x for x in p.parts):raise ValueError('unsafe/nonpublic path')
        if hashlib.sha256((root/p).read_bytes()).hexdigest()!=sha:raise ValueError('input identity '+rel)
    ep='research/v7/shared_teacher_enrollment.json'
    if ep not in inputs:raise ValueError('unsealed public enrollment')
    enrollment=json.loads((root/ep).read_text())
    parents=enrollment['parents'];by_id={p['run_id']:p for p in parents}
    if len(parents)!=20 or len(by_id)!=20:raise ValueError('frozen20parents')
    if len(spec['parents'])!=20 or {p['run_id'] for p in spec['parents']}!=set(by_id):raise ValueError('all20 explicitly listed')
    gate_ids=[p['run_id'] for p in parents[:2]]
    output.mkdir(parents=True,exist_ok=False);index=[]
    for entry in spec['parents']:
        parent=by_id[entry['run_id']];directory=root/entry['directory']
        needed=[str(Path(entry['directory'])/name) for name in ('receipt.json','target/provenance.json','target/result.json','target/public_stream.jsonl')]
        if not set(needed)<=set(inputs):raise ValueError('unsealed paid parent artifacts')
        receipt=json.loads((directory/'receipt.json').read_text());provenance=json.loads((directory/'target/provenance.json').read_text());result=json.loads((directory/'target/result.json').read_text())
        if receipt['status']!='SUCCEEDED' or result['status']!='COMPLETE' or not result['completed_parent_episode'] or result['required_jobs']!=200:raise ValueError('parent incomplete/unpaid')
        for k in ('run_id','application','rho','seed','parent_group'):
            field='environment_seed' if k=='seed' else k
            if provenance[field]!=parent[k]:raise ValueError('provenance mismatch '+k)
        if provenance['teacher']!='AVG_EFT/M0_COMMON' or provenance['clock']!='FIXED_5MS':raise ValueError('teacher contract')
        plan=plan_one(directory/'target/public_stream.jsonl',parent=parent,max_states=25)
        if not plan['states']:raise ValueError('no eligible public states')
        name=parent['run_id']+'.plan.json';exclusive(output/name,plan)
        gate=None
        if parent['run_id'] in gate_ids:
            gate=dict(plan);gate['max_states']=1;gate['states']=plan['states'][:1];gate['dependency_gate']=True;gate['max_counterfactual_branches']=4
            exclusive(output/(parent['run_id']+'.gate.json'),gate)
        index.append(dict(parent_run_id=parent['run_id'],parent_group=parent['parent_group'],
            plan=name,plan_canonical_sha256=digest(plan),plan_file_sha256=hashlib.sha256((output/name).read_bytes()).hexdigest(),selected_states=len(plan['states']),gate=gate is not None))
    exclusive(output/'manifest.json',dict(status='PUBLIC_FROZEN_B_SAMPLING_PLANS',sampling_seed=SAMPLING_SEED,
        plans=index,dependency_gate_parent_ids=gate_ids,dependency_gate_ordinary_max=2,dependency_gate_cf_max=8,
        full_B_cf_cap=2000,gate_cf_included_in_full_cap=True,physical_worlds_created=0,
        counterfactual_branches_created=0,training_starts=0,processing_cpu_claim='measured by external runner, never assumed0'))
    return index

if __name__=='__main__':raise SystemExit('HELD public data-processing proposal; exact external accounting required')
