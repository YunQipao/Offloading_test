"""HELD source proposal: one newly charged B parent with charged CF branches.

No imports/tests/physical execution performed by author. External exact runner
must approve source, ordinary1, each CF attempt and all interaction reservations.
Only original keyed future; no resampling, oracle teacher or observation rebuild.
"""
from collections import deque
from fractions import Fraction
import copy
import gzip
import hashlib
import json
import math
import os
from pathlib import Path
import time

GENERATOR_SHA='dcd9f9f312627738b878b6ceaaec173741d38ce96358e37b9cc03848cf9906a8'
SCHEMA='v7-B-single-parent-paired-original-future-v1'
SOURCE_MODULE='methods.v7_route_b'

def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def append(path,row):
    with path.open('a') as f:
        f.write(json.dumps(row,sort_keys=True,allow_nan=False)+'\n');f.flush();os.fsync(f.fileno())

def exclusive(path,row):
    with path.open('x') as f:
        json.dump(row,f,sort_keys=True,allow_nan=False);f.write('\n');f.flush();os.fsync(f.fileno())

def ratio(x):
    x=Fraction(x);return dict(numerator=x.numerator,denominator=x.denominator)

def private_state_digest(episode,teacher):
    """Evaluator-only alias-preserving graph checksum, never actor input.

    Includes full instance dictionaries, lazy caches, event queues and teacher
    memory without indexing a radio path or invoking a user-defined property.
    Unsupported opaque objects raise; no lossy repr/address fallback.
    Classes are code identities under the separately sealed source manifest.
    """
    memo={}
    def encode(x):
        if x is None or type(x) in (bool,int,str):return x
        if type(x) is float:
            if not math.isfinite(x):raise ValueError('nonfinite private state')
            return {'float_hex':x.hex()}
        if isinstance(x,Fraction):return {'fraction':[x.numerator,x.denominator]}
        if isinstance(x,bytes):return {'bytes':x.hex()}
        if isinstance(x,type):return {'class':[x.__module__,x.__qualname__]}
        ident=id(x)
        if ident in memo:return {'ref':memo[ident]}
        node=len(memo);memo[ident]=node
        if isinstance(x,dict):
            # All physical state keys are scalar or tuples of such values.
            def key(k):
                if k is None or type(k) in (bool,int,str):return repr(k)
                if isinstance(k,tuple) and all(v is None or type(v) in (bool,int,str) for v in k):return repr(k)
                raise TypeError('unsupported state-map key')
            value={'dict':[[encode(k),encode(v)] for k,v in sorted(x.items(),key=lambda kv:key(kv[0]))]}
        elif isinstance(x,(list,tuple,deque)):
            value={type(x).__name__:[encode(v) for v in x]}
            if isinstance(x,deque):value['maxlen']=x.maxlen
        elif isinstance(x,(set,frozenset)):
            values=[encode(v) for v in sorted(x,key=repr)]
            value={type(x).__name__:values}
        elif hasattr(x,'__dict__') and type(x).__module__.startswith(('simulator.','baselines.','methods.')):
            value={'instance':[type(x).__module__,type(x).__qualname__], 'attrs':encode(vars(x))}
        else:raise TypeError('opaque state type '+type(x).__module__+'.'+type(x).__qualname__)
        return {'node':node,'value':value}
    return digest(encode((episode,teacher)))

def build_sampling_plan(*,public_stream,parent_world_id,parent_group,max_states=25):
    """Offline PUBLIC-only one-pass stratified reservoir; never invokes physics.

    The externally charged public-data processing task freezes this artifact
    before CF collection. Only snapshot dictionaries are read, never rewards or
    complete/branch costs. Final retained ordinals are replayed in a NEW paid
    physical parent, not reconstructed into an environment from these rows.
    """
    from methods import v7_route_b as B
    if parent_group not in ('fitting','heldout_signal') or not 1<=max_states<=25:raise ValueError('plan scope')
    stream=Path(public_stream);raw=stream.read_bytes();ordinal=0;representatives={};global_pool=[];seen={}
    for line in raw.splitlines():
        row=json.loads(line);public=row['public']
        if not (public['location_job_order'] or len(public['upload_choices'])>2):continue
        ordinal+=1;stratum=tuple(B.public_stratum(public));seen[stratum]=seen.get(stratum,0)+1
        item=dict(eligible_ordinal=ordinal,public_sha256=digest(public),public_stratum=list(stratum))
        priority=digest(dict(parent=parent_world_id,ordinal=ordinal,public=item['public_sha256'],purpose='B-public-reservoir-v1'))
        entry=(priority,item)
        if stratum not in representatives or priority<representatives[stratum][0]:representatives[stratum]=entry
        global_pool.append(entry);global_pool.sort(key=lambda x:x[0]);global_pool=global_pool[:max_states]
    reps=sorted(representatives.items(),key=lambda pair:digest(list(pair[0])))
    selected={entry[1]['eligible_ordinal']:entry[1] for _,entry in reps[:max_states]}
    for _,item in global_pool:
        if len(selected)>=max_states:break
        selected.setdefault(item['eligible_ordinal'],item)
    return dict(schema='v7-B-public-stratified-reservoir-plan-v1',parent_world_id=parent_world_id,
        parent_group=parent_group,public_stream_sha256=hashlib.sha256(raw).hexdigest(),
        eligible_invocations=ordinal,max_states=max_states,
        stratum_counts=[dict(stratum=list(k),count=v) for k,v in sorted(seen.items())],
        selection='one-pass keyed minimum per public stratum, then keyed global reservoir; no outcome/reward labels',
        states=[selected[k] for k in sorted(selected)],future_label_access=False)

class Meter:
    def __init__(self,out,spec):
        self.out,self.spec=out,spec;self.attempts=self.completed=0
        self.location=self.upload_heads=self.upload=self.noop=self.ticks=0
        self.cf=0;self.world_counts={}
    def event(self,**row):append(self.out/'registration_progress.jsonl',row)
    def register_cf(self,state_ordinal,action_index,action_hash):
        if self.cf>=self.spec['max_counterfactual_branches']:raise RuntimeError('CF allocation exhausted')
        self.cf+=1;ident=self.spec['run_id']+'/cf/'+str(self.cf)
        self.event(event='REGISTER',kind='counterfactual',id=ident,
            state_ordinal=state_ordinal,action_index=action_index,action_sha256=action_hash)
        # No cloning/constructing/propagating this CF before durable REGISTER.
        return ident
    def step(self,episode,policy,world):
        if self.attempts>=self.spec['max_learning_related_steps']:raise RuntimeError('interaction cap')
        self.attempts+=1
        self.event(event='ADVANCE_REGISTER',ordinal=self.attempts,world_id=world)
        before=dict(episode.counts);ticks0=episode._env.physical_ticks
        reward,done,truncated,info=episode.step(policy)
        self.completed+=1
        counts=episode.counts
        self.location+=counts['location_choices']-before['location_choices']
        self.upload_heads+=counts['upload_heads']-before['upload_heads']
        self.upload+=counts['upload_choices']-before['upload_choices']
        self.noop+=counts['noop_advances']-before['noop_advances']
        self.ticks+=episode._env.physical_ticks-ticks0
        self.world_counts[world]=self.world_counts.get(world,0)+1
        self.event(event='ADVANCE_COMPLETE',learning_related_steps=self.completed,
            location_actions=self.location,upload_heads=self.upload_heads,
            upload_proposals=self.upload,no_action_advances=self.noop,
            actualphysicalticks=self.ticks,world_id=world)
        return reward,done,truncated,info

class Intervention:
    def __init__(self,teacher,public_hash,action):
        self.teacher,self.public_hash,self.action=teacher,public_hash,copy.deepcopy(action)
        self.first=True
    def __call__(self,public):
        if self.first:
            if digest(public)!=self.public_hash:raise AssertionError('preview differs from actual paid callback')
            # Prefix teacher is copied BEFORE current invocation ingestion.
            self.teacher.begin_view(public)
            self.first=False
            from simulator.v7_public_api import validate_action
            return validate_action(public,copy.deepcopy(self.action))
        return self.teacher(public)

def validate(root,spec,permit):
    if not spec.get('launch_authorized') or not permit.get('launch_gate'):raise PermissionError('HELD')
    if permit.get('spec_identity')!=digest(spec) or permit.get('run_id')!=spec['run_id']:raise PermissionError('identity')
    if (spec['phase'],spec['operation'],spec['ordinary_units'],spec['training_starts'])!=('V7','b_counterfactual',1,0):raise ValueError('one fresh parent, no fit')
    if spec['clock']!='FIXED_5MS' or spec['generator_source_sha256']!=GENERATOR_SHA:raise ValueError('frozen law')
    if not (1<=spec['max_states']<=25 and 1<=spec['max_counterfactual_branches']<=100):raise ValueError('per-parent bound')
    if spec['counterfactual_branches']!=spec['max_counterfactual_branches']:raise ValueError('reserve full explicit CF cap')
    if type(spec['max_learning_related_steps']) is not int or spec['max_learning_related_steps']<=0:raise ValueError('step allocation')
    if spec['total_B_branch_ceiling']!=2000 or permit.get('B_used_plus_reserved',2001)>2000:raise ValueError('global B cap requires external ledger check')
    if permit.get('reserved_cf_for_this_run')!=spec['max_counterfactual_branches']:raise PermissionError('exact branch capacity not reserved')
    if spec['parent_group'] not in ('fitting','heldout_signal'):raise ValueError('parent group')
    enrollment_path='research/v7/shared_teacher_enrollment.json'
    inputs=spec['source_inputs']
    collector=spec['collector_source_path']
    if collector not in ('work/v7_learning_proposals/v7_b_counterfactual.py','scripts/v7_b_counterfactual.py'):raise ValueError('collector path')
    required={collector,'methods/v7_route_b.py','simulator/v7_platform/private_clone.py','simulator/v7_platform/stepping.py','simulator/v7_platform/public_bridge.py','simulator/v7_platform/actor_only_baseline.py','simulator/v7_application_workload.py'}
    if not required<=set(inputs) or hashlib.sha256(Path(__file__).read_bytes()).hexdigest()!=inputs[collector]:raise ValueError('exact core source identity')
    if enrollment_path not in inputs or digest(inputs)!=spec['source_sha256']:raise ValueError('input seal')
    for name,sha in inputs.items():
        p=Path(name)
        if p.is_absolute() or '..' in p.parts or any('sealed' in s or 'reserved_confirmation' in s for s in p.parts):raise ValueError('unapproved input path')
        if hashlib.sha256((root/p).read_bytes()).hexdigest()!=sha:raise ValueError('input mismatch '+name)
    enrollment=json.loads((root/enrollment_path).read_text())
    matches=[p for p in enrollment['parents'] if p['run_id']==spec['source_parent_run_id']]
    if len(matches)!=1:raise ValueError('enrolled source parent')
    for k in ('application','rho','seed','parent_group'):
        if matches[0][k]!=spec[k]:raise ValueError('parent-group or law mismatch')
    if spec['run_id']==spec['source_parent_run_id']:raise ValueError('fresh replay must have new paid ID')
    if spec['branch_cpu_cap_seconds']!=30 or spec['branch_wall_cap_seconds']!=60:raise ValueError('final once-repaired feasibility stop caps30CPU/60wall; no further extension')
    plan_path=spec['public_sampling_plan_path']
    if plan_path not in inputs:raise ValueError('sampling plan must be input-sealed')
    plan=json.loads((root/plan_path).read_text())
    if (plan['schema'],plan['parent_world_id'],plan['parent_group'])!=('v7-B-public-stratified-reservoir-plan-v1',spec['source_parent_run_id'],spec['parent_group']):raise ValueError('sampling plan lineage')
    if not 1<=len(plan['states'])<=spec['max_states']:raise ValueError('no sampled states or plan exceeds cap')
    ordinals=[x['eligible_ordinal'] for x in plan['states']]
    if ordinals!=sorted(set(ordinals)):raise ValueError('unique ordered sampling ordinals')
    return matches[0],plan

def write_compressed(path,value):
    raw=json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
    data=gzip.compress(raw,mtime=0)
    with path.open('xb') as f:f.write(data);f.flush();os.fsync(f.fileno())
    return {'compressed_sha256':hashlib.sha256(data).hexdigest(),'uncompressed_sha256':hashlib.sha256(raw).hexdigest()}

def collect_one(*,root,spec,output,permit):
    """Exact one-parent collector. This module never approves itself or loops parents."""
    root,output=Path(root).resolve(),Path(output)
    enrolled,plan=validate(root,spec,permit)
    planned={x['eligible_ordinal']:x for x in plan['states']}
    output.mkdir(parents=True,exist_ok=False)
    exclusive(output/'spec.json',spec)
    meter=Meter(output,spec);parent_id=spec['run_id']+'/parent'
    meter.event(event='REGISTER',kind='ordinary',id=parent_id,source_parent=enrolled['run_id'],new_charge=True)
    directory=os.open(output,os.O_RDONLY)
    try:os.fsync(directory)
    finally:os.close(directory)
    from simulator.v7_application_workload import build_application,private_config_to_wire
    from simulator.v7_platform.stepping import JointEpisode
    from simulator.v7_platform.actor_only_baseline import ActorOnlyBaseline
    from simulator.v7_platform.private_clone import safe_clone,physical_projection
    from simulator.v7_platform.public_bridge import public_view
    from methods import v7_route_b as B
    config=build_application(spec['seed'],spec['application'],spec['rho'],20,10,record_trace=True,generator_source_sha256=GENERATOR_SHA)
    exclusive(output/'private_parent_recipe.json',private_config_to_wire(config,generator_source_sha256=GENERATOR_SHA))
    episode=JointEpisode(config);teacher=ActorOnlyBaseline('AVG_EFT','M0_COMMON')
    context=B.Actor();eligible_ordinal=selected=0;anchors=[];total=Fraction();status='FAILED';error=None
    active_cf=None;branch=None
    try:
        while not (episode._env.terminated or episode._env.truncated):
            env=episode._env
            if env.pending_action is not None or not env.boundary_finalized or env.t%env.cfg['decision_interval_ms'] or env.public_policy_guard.policy is not None:
                raise RuntimeError('outside admitted no-pending finalized boundary scope')
            public=public_view(env.observation());ph=digest(public)
            # A separate public-only helper consumes every causal prefix view.
            # The frozen physical teacher is untouched until its actual callback.
            base=context.common.begin_view(public);context._history(public,base)
            eligible=bool(public['location_job_order']) or len(public['upload_choices'])>2
            if eligible:eligible_ordinal+=1
            choose=eligible and eligible_ordinal in planned and selected<spec['max_states']
            if choose:
                planned_state=planned[eligible_ordinal]
                if ph!=planned_state['public_sha256'] or list(B.public_stratum(public))!=planned_state['public_stratum']:raise AssertionError('public plan replay mismatch')
                a0,items=B.candidates(public,base)
                chosen,mode=B.sampled_macros(public,items,eligible_ordinal)
                if len({B._action_key(c['action']) for c in chosen})!=len(chosen) or not chosen[0]['anchor']:raise AssertionError('macro identity')
                # Reserve COMPLETE unique-action set before a state; no padding.
                if meter.cf+len(chosen)>spec['max_counterfactual_branches']:break
                selected+=1;state_id=spec['run_id']+'/state/'+str(eligible_ordinal)
                private_hash=private_state_digest(episode,teacher)
                q0=B.nominal_parent(public,next(c for c in chosen if c['anchor']))
                q=[B.nominal_parent(public,c) for c in chosen]
                features=[B.transform(B.features(public,base,c,v,q0,a0)) for c,v in zip(chosen,q)]
                state=dict(schema=SCHEMA,id=state_id,parent_world_id=parent_id,
                    parent_group=spec['parent_group'],invocation_eligible_ordinal=eligible_ordinal,
                    public_time_ms=env.t,public_sha256=ph,private_snapshot_sha256=private_hash,
                    source_sha256=spec['source_sha256'],original_keyed_future=True,mode=mode,
                    source_parent_run_id=enrolled['run_id'],public_stratum=B.public_stratum(public),
                    actions=[dict(action=c['action'],anchor=c['anchor'],destination=c['destination'],nomination=c['nomination'],
                        support_key=B.support_key(public,c),nominal_q=v,transformed85=x)
                        for c,v,x in zip(chosen,q,features)])
                exclusive(output/('state_'+str(selected)+'.json'),state)
                costs=[];branch_ids=[]
                for ai,c in enumerate(chosen):
                    ident=meter.register_cf(eligible_ordinal,ai,digest(c['action']))
                    active_cf=ident;branch=None;start_holding=None;cpu0=time.process_time();wall0=time.monotonic()
                    # CF attempt is already fsynced even if clone/fingerprint fails.
                    branch,bt=safe_clone(episode,teacher)
                    if private_state_digest(branch,bt)!=private_hash:raise AssertionError('whole clone state differs')
                    start_holding=branch._env.holding;start_ms=branch._env.t
                    policy=Intervention(bt,ph,c['action']);reward=Fraction()
                    while not (branch._env.terminated or branch._env.truncated):
                        if time.process_time()-cpu0>30 or time.monotonic()-wall0>60:raise RuntimeError('branch feasibility stop cap')
                        rr,_,_,_=meter.step(branch,policy,ident);reward+=rr
                    if branch._env.truncated or policy.first:raise RuntimeError('unfinished/unused intervention: no complete label')
                    value=Fraction(branch._env.holding-start_holding,len(branch._env.jobs))
                    if reward!=-value:raise AssertionError('continuation holding identity')
                    projection=physical_projection(branch);projection_hash=digest(projection)
                    artifact=write_compressed(output/('cf_'+str(meter.cf)+'.physical.json.gz'),projection)
                    receipt=dict(id=ident,state_id=state_id,action_index=ai,action_sha256=digest(c['action']),
                        start_ms=start_ms,end_ms=branch._env.t,required_jobs=len(branch._env.jobs),
                        complete=True,unfinished_job_ids=[],remaining_mean_flow=ratio(value),
                        physical_projection_sha256=projection_hash,physical_artifact=artifact,
                        branch_cpu_seconds=time.process_time()-cpu0,branch_wall_seconds=time.monotonic()-wall0,
                        future_kind='same original keyed realization, no resampling',
                        teacher='AVG_EFT/M0_COMMON; first callback ingest once then intervention',
                        public_snapshot_sha256=ph,private_snapshot_sha256=private_hash)
                    exclusive(output/('cf_'+str(meter.cf)+'.json'),receipt)
                    meter.event(event='COUNTERFACTUAL_COMPLETE',**receipt)
                    costs.append(value);branch_ids.append(ident)
                    if c['anchor']:anchors.append((state_id,projection_hash))
                    active_cf=None;branch=None
                if not chosen[0]['anchor']:raise AssertionError('a0 index')
                # Labels are emitted only after every unique branch fully drains.
                pairs=[dict(a=i,b=j,realized_advantage_ms=ratio(costs[i]-costs[j]),
                    physical_advantage_ms=q[i]-q[j],
                    residual_target=float((costs[i]-costs[j]-(Fraction(str(q[i]))-Fraction(str(q[j]))))/Fraction(str(public['public_model']['delta_ms']))))
                    for i in range(len(chosen)) for j in range(i)]
                exclusive(output/('labels_'+str(selected)+'.json'),dict(state_id=state_id,branch_ids=branch_ids,
                    scope='paired one realized future; not posterior expectation/global optimum',pairs=pairs))
            # No externally previewed state can silently differ from paid callback.
            def checked_parent(p):
                if digest(p)!=ph:raise AssertionError('parent preview differs from actual callback')
                return teacher(p)
            rr,_,_,_=meter.step(episode,checked_parent,parent_id);total+=rr
        # Insufficient branch capacity stops collection, but parent must still drain.
        while not (episode._env.terminated or episode._env.truncated):
            rr,_,_,_=meter.step(episode,teacher,parent_id);total+=rr
        if not episode._env.terminated:raise RuntimeError('censored parent')
        if total!=-Fraction(episode._env.holding,len(episode._env.jobs)):raise AssertionError('parent whole holding')
        parent_projection=physical_projection(episode);parent_hash=digest(parent_projection)
        for state_id,anchor_hash in anchors:
            if anchor_hash!=parent_hash:raise AssertionError('same-action teacher continuation differs at '+state_id)
        artifact=write_compressed(output/'parent.physical.json.gz',parent_projection)
        exclusive(output/'parent_result.json',dict(status='COMPLETE',parent_id=parent_id,
            mean_flow_ms=float(-total),physical_projection_sha256=parent_hash,artifact=artifact,
            same_action_identity_checked=len(anchors),selected_states=selected))
        status='COMPLETE'
    except BaseException as exc:
        error=dict(type=type(exc).__name__,message=str(exc))
        if active_cf is not None:
            e=branch._env if branch is not None else None
            failure=dict(id=active_cf,status='FAILED',error=error,clone_initialized=e is not None,
                physical_terminated=e.terminated if e else None,
                partial_holding=ratio(e.holding-start_holding) if e is not None and start_holding is not None else None,
                unfinished_job_ids=[j for j,v in e.jobs.items() if v['usable_ms'] is None] if e else None,
                complete_label=False,measured_cpu_scope='whole runner still bills all work; branch may be partial')
            exclusive(output/('cf_'+str(meter.cf)+'.failure.json'),failure)
            meter.event(event='COUNTERFACTUAL_FAILED',**failure)
        raise
    finally:
        result=dict(status=status,error=error,ordinary_units=1,counterfactual_registered_attempts=meter.cf,
            learning_related_steps=meter.attempts,environment_steps=meter.completed,
            location_actions=meter.location,upload_heads=meter.upload_heads,upload_proposals=meter.upload,
            no_action_advances=meter.noop,actualphysicalticks=meter.ticks,selected_states=selected,
            parent_group=spec['parent_group'],parent_world_id=parent_id,
            parent_complete=episode._env.terminated,required_jobs=len(episode._env.jobs),
            incomplete_advance_accounting=meter.attempts!=meter.completed,
            labels_usable=status=='COMPLETE',training_starts=0,training_configurations=0)
        exclusive(output/'result.json',result)
        meter.event(event='FINAL',**result)
    return result

if __name__=='__main__':raise SystemExit('HELD: no approved CF runner/permit; source proposal only')
