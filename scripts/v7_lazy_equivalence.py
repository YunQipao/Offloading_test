"""Four individually gated lazy equivalence cases; no import-time target calls.

VARIABLE/CONSTANT: pure config/path fixture each. S20/L3: one lazy physical
rollout each against locked existing eager evidence; never rerun reference.
"""
import copy
import hashlib
import json
import random
import sys
from pathlib import Path
from fractions import Fraction
from simulator.v7_workload import build_v7
from simulator.v7_lazy_workload import build_v7_lazy
from simulator.v7_lazy_radio import LazyKeyedRadio, serialize_private_config, restore_private_config
from simulator.v7_fast import V7BufferAggregatedStepper
from simulator.v7_public_api import build_view, PublicContractError
from baselines.v5_simple_controls import SimpleController

DROP={'wall_ns','cpu_ns','late_validation_wall_ns','late_validation_cpu_ns'}
GEN_DEPS={'simulator/v5_workload.py','simulator/v5_kernel.py','simulator/v6_workload.py','simulator/v7_lazy_radio.py','simulator/v7_lazy_workload.py'}

def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)
def digest(x):return hashlib.sha256(wire(x).encode()).hexdigest()
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()
def norm(x):
    if isinstance(x,dict):return {k:norm(v) for k,v in x.items() if k not in DROP}
    if isinstance(x,list):return [norm(v) for v in x]
    return x

def reject(fn,kind):
    try:fn()
    except kind:return
    raise AssertionError('expected rejection did not occur')

def primitive(c):
    p=copy.deepcopy(c);p['network'].pop('uplink_series');return p

def save(path,x):path.write_text(json.dumps(x,indent=2,allow_nan=False)+'\n')

def locked(root,entry):
    p=(root/entry['path']).resolve()
    assert p.is_relative_to(root) and sha(p)==entry['sha256'],'reference identity'
    return p

def exact_paths(eager,lazy):
    assert set(eager)==set(lazy)
    for user,path in lazy.items():
        assert len(path)==len(eager[user])
        assert path[:]==eager[user],'entire private path mismatch'

def pure_case(spec,source_sha,root,out):
    mode='variable' if spec['case']=='VARIABLE' else 'constant'
    args=dict(family='S',rho=.6,users=3,jobs_per_user=2,radio_mode=mode,cost_regime='FIXED_5MS')
    eager=build_v7(spec['seed'],**args)
    lazy=build_v7_lazy(spec['seed'],**args,generator_source_sha256=source_sha)
    # Save private artifacts before assertions. Never present recipe as eager JSON.
    recipe=serialize_private_config(lazy,generator_source_sha256=source_sha)
    save(out/'eager_config.json',eager);save(out/'private_config_recipe.json',recipe)
    assert wire(primitive(eager))==wire(primitive(lazy)),'non-radio physical/public mismatch'
    for user,path in lazy['network']['uplink_series'].items():
        reference=eager['network']['uplink_series'][user];n=len(reference)
        indices=list(range(n));random.Random(7).shuffle(indices)
        for i in indices:assert path[i]==reference[i]
        for i in (0,1,19,20,n-1,1,-1,-n):assert path[i]==reference[i]
        assert path[1:25:3]==reference[1:25:3] and path[::-1]==reference[::-1]
        reject(lambda:path[n],IndexError);reject(lambda:path[-n-1],IndexError)
        # Clone a fresh partially generated prefix, not an already full cache.
        partial=LazyKeyedRadio.from_recipe(path.recipe(),source_sha);assert partial[2]==reference[2]
        other=copy.deepcopy(partial);prefix=list(partial._rates)
        assert other._rates is not partial._rates and other._states is not partial._states
        assert other[40]==reference[40] and partial._rates==prefix
        assert partial[40]==reference[40]
    # Actual JSON serialization/restore, not just a Python object roundtrip.
    restored=restore_private_config(json.loads(wire(recipe)),expected_generator_source_sha256=source_sha)
    assert wire(primitive(eager))==wire(primitive(restored))
    exact_paths(eager['network']['uplink_series'],restored['network']['uplink_series'])
    tampered=copy.deepcopy(recipe);tampered['physical_config']['users']=99
    reject(lambda:restore_private_config(tampered,expected_generator_source_sha256=source_sha),ValueError)
    reject(lambda:restore_private_config(recipe,expected_generator_source_sha256='0'*64),ValueError)
    first=next(iter(lazy['network']['uplink_series'].values()))
    reject(lambda:serialize_private_config({'public_model':{'private_radio':first}},generator_source_sha256=source_sha),ValueError)
    # A copied private recipe must not be admitted by public observation boundary.
    base=json.loads((root/'tests/v7_public_cases.json').read_text())['base_observation']
    positive=build_view(base)
    assert positive['schema']=='v7-public-view-v1'
    fake=copy.deepcopy(base);fake['public_model']['private_recipe']=first.recipe()
    reject(lambda:build_view(fake),PublicContractError)
    return dict(status='PASS',case=spec['case'],physical_evaluations=0,
        comparison='full non-radio config, all rate entries, indexing/deepcopy/JSON recipe',
        public_model_sha256=digest(eager['public_model']),environment_steps=0,location_actions=0,upload_proposals=0,no_action_advances=0)

def physical_case(spec,source_sha,root,out):
    old=spec['reference']
    reference_config=json.loads(locked(root,old['physical_config']).read_text())
    reference_result=json.loads(locked(root,old['full_result']).read_text())
    old_receipt=json.loads(locked(root,old['receipt']).read_text())
    assert old_receipt['status']=='SUCCEEDED' and old_receipt['source_sha256']==old['source_sha256']
    expected=('S',20,10,710010) if spec['case']=='S20' else ('L',3,2,710011)
    assert (spec['family'],spec['users'],spec['jobs_per_user'],spec['seed'])==expected
    c=build_v7_lazy(spec['seed'],family=spec['family'],rho=.6,users=spec['users'],jobs_per_user=spec['jobs_per_user'],radio_mode='variable',cost_regime='FIXED_5MS',generator_source_sha256=source_sha)
    recipe=serialize_private_config(c,generator_source_sha256=source_sha)
    save(out/'private_config_recipe.json',recipe)
    c=restore_private_config(json.loads(wire(recipe)),expected_generator_source_sha256=source_sha)
    assert wire(primitive(c))==wire(primitive(reference_config)),'non-radio config mismatch'
    # Deliberately materialize all future paths for correctness. This audit is
    # NOT a production lazy speed/memory measurement.
    exact_paths(reference_config['network']['uplink_series'],c['network']['uplink_series'])
    actor=SimpleController('ALL_LOCAL');public_stream=hashlib.sha256()
    def policy(obs):
        build_view(obs)  # scope includes producer integration; no private cfg
        action=actor(obs);public_stream.update((wire(obs)+'\n'+wire(action)+'\n').encode());return action
    env=V7BufferAggregatedStepper(c,spec['seed']);env.start_episode();reward=Fraction();no_calls=0
    while not(env.terminated or env.truncated):
        step=env.advance(policy);reward+=step['reward'];no_calls+=int(step['controller_invocations']==0)
    full=env.episode_result();save(out/'full_result.json',full)
    projection=norm(full);save(out/'normative_projection.json',projection)
    assert full['status']=='COMPLETE' and -reward*len(c['jobs'])==env.holding
    assert wire(projection)==wire(norm(reference_result)),'full normative result mismatch'
    return dict(status='PASS',case=spec['case'],physical_evaluations=1,
        normative_projection_sha256=digest(projection),reference_projection_sha256=digest(norm(reference_result)),
        public_action_stream_sha256=public_stream.hexdigest(),direct_old_public_stream_comparison='UNAVAILABLE; never claimed tested',
        physical_ticks=env.physical_ticks,environment_steps=env.environment_steps,location_actions=env.location_heads,
        upload_proposals=sum(d['proposed_action']['uplink_job_id'] is not None for d in full['decisions']),no_action_advances=no_calls,
        comparison='entire normative result excluding only four measured timer fields; ALL_LOCAL/FIXED_CLOCK',
        runtime_scope='includes full path equality materialization; not production speedup')

def main():
    if not __debug__:raise RuntimeError('Python optimization forbidden')
    root=Path.cwd().resolve();spec=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=False)
    assert spec['ordinary_units']==1 and spec['counterfactual_branches']==0 and spec['training_starts']==0
    assert spec['cpu_limit_seconds']<=90 and spec['wall_limit_seconds']<=120 and spec['memory_mib']==1024
    assert set(spec['generator_dependencies'])==GEN_DEPS
    actual={p:sha(root/p) for p in sorted(GEN_DEPS)}
    assert actual==spec['generator_dependencies']
    source_sha=digest(actual);assert source_sha==spec['generator_source_sha256']
    for p,h in spec['source_inputs'].items():assert sha(root/p)==h
    result=pure_case(spec,source_sha,root,out) if spec['case'] in ('VARIABLE','CONSTANT') else physical_case(spec,source_sha,root,out)
    result.update(generator_source_sha256=source_sha,ordinary_units=1,counterfactual_branches=0,training_starts=0)
    save(out/'result.json',result)
if __name__=='__main__':main()
