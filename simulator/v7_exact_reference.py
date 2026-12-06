"""Prospective fixed-policy-class reference. No execution on import.

One CLI branch is ONE ordinary evaluation AND ONE counterfactual branch.
No batching, internal policy lookahead, clone, optimizer or hidden actor input.
The restricted class is NOT the full M1 optimum. Exact physics is inherited.
"""
import argparse
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path

POLICY_COUNT = 162

def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def policy_spec(index):
    if type(index) is not int or not 0<=index<POLICY_COUNT:
        raise ValueError('branch index outside 0..161')
    routes=list(itertools.product(range(3),repeat=3))[index//6]
    priority=list(itertools.permutations(range(3)))[index%6]
    return routes,priority

def build_config():
    from simulator.v6_workload import build_fixture_path,canonical_hash
    cfg=build_fixture_path('FIXED_5MS')
    law=cfg['public_model'];law.pop('v6_law_sha256')
    # Explicit public knowledge ONLY for this deterministic reference anchor.
    # This is a known-world submodel, not a delayed-feedback stochastic optimum.
    law['v7_exact_anchor_contract']='known_deterministic_path_fixed_policy_class_v1'
    # Actor never reads actual_work_ms: publish identical known deterministic work
    # under a model-law name, not a private realized-work channel.
    law['v7_known_jobs']=[dict(id=j['id'],user=j['user'],release_ms=j['release_ms'],input_bytes=j['input_bytes'],result_bytes=j['result_bytes'],known_required_work_ms=j['actual_work_ms']) for j in cfg['jobs']]
    law['v7_known_cap_phase_ms']=[0,0]
    law['v7_information_scope']='all laws, deterministic work/releases,constant rates,host1,phase0 public; no random realization exists'
    law['v6_law_sha256']=canonical_hash(law);cfg['v6_law_sha256']=law['v6_law_sha256']
    return cfg

class FixedJointPolicy:
    """Wait for all3 delivered descriptors, bind all once; static upload ranking.

    Rank eligible uploads, rather than waiting for an unready rank-head. Pause
    only when no publicly eligible unfinished input exists. CPU is fixed FCFS.
    No future state/seed/kernel supplied. This class does not access model law.
    """
    def __init__(self,index):
        self.routes,self.priority=policy_spec(index)
    def __call__(self,observation):
        descriptors={j['id']:j for j in observation['descriptors']}
        commands={j['job_id']:j for j in observation['commands']}
        assignments=[]
        if set(descriptors)=={0,1,2} and not commands:
            assignments=[dict(job_id=j,destination=self.routes[j]) for j in (0,1,2)]
        progress={j['job_id']:j for j in observation['progress']}
        status={j['job_id']:j for j in observation['gateway_job_status']}
        eligible=[]
        for jid in self.priority:
            c=commands.get(jid);g=status.get(jid,{})
            if c is None or c['destination']==0 or c.get('ack_received_ms') is None:continue
            if c.get('result_ack_ms') is not None:continue
            if any(g.get(k) is not None for k in ('upload_received_ms','result_received_ms','result_serialized_ms','usable_ack_received_ms')):continue
            if progress.get(jid,{}).get('uploaded_bytes',0)>=descriptors[jid]['input_bytes']:continue
            eligible.append(jid)
        return dict(assignments=assignments,uplink_job_id=eligible[0] if eligible else None)

def optimistic_lower_bound(cfg):
    """Evaluator-only bound: ignore caps/queues/control/reports/propagation.

    Store-and-forward input->CPU->result is serial for each remote task.
    Instantaneous maxima, not mean quota service. Bound invalid for streaming
    execution/splitting/reuse; none is permitted in this anchor.
    """
    n=cfg['network'];rows=[]
    for j in cfg['jobs']:
        work=Fraction(str(j['actual_work_ms']))
        candidates=[work/Fraction(str(cfg['local']['speed']))]
        for edge in cfg['edges']:
            candidates.append(Fraction(j['input_bytes'])/Fraction(str(n['uplink_bytes_per_ms']))+work/Fraction(str(edge['speed']))+Fraction(j['result_bytes'])/Fraction(str(n['downlink_bytes_per_ms'])))
        rows.append(min(candidates))
    value=sum(rows,Fraction())/len(rows)
    return dict(mean_flow_lower_bound_rational=str(value),per_job_lower_bounds_rational=list(map(str,rows)),scope='optimistic physical bound, not causal attainable value')

def run_one(spec_path,out_path,index):
    # Outer reviewed runner must reserve resources and atomically charge both
    # budgets BEFORE invoking this function. This program cannot authorize runs.
    spec=json.loads(Path(spec_path).read_text())
    expected={'schema':'v7-exact-anchor-v1','clock':'FIXED_5MS','fixture':'path','policy_count':162,'ordinary_per_branch':1,'counterfactual_per_branch':1}
    if any(spec.get(k)!=v for k,v in expected.items()):raise ValueError('anchor contract differs')
    if not spec.get('launch_authorized'):raise RuntimeError('execution held')
    routes,priority=policy_spec(index);run_id=f'V7_EXACT_ANCHOR_B{index:03d}'
    out=Path(out_path);out.mkdir(parents=True,exist_ok=False)
    cfg=build_config();config_hash=digest(cfg)
    (out/'physical_config.json').write_text(json.dumps(cfg,indent=2)+'\n')
    from simulator.v6_env import V6Stepper
    env=V6Stepper(cfg,None);policy=FixedJointPolicy(index);env.start_episode();reward=Fraction();no_action_advances=0
    while not(env.terminated or env.truncated):
        step=env.advance(policy);reward+=step['reward'];no_action_advances+=int(step['controller_invocations']==0)
    result=env.episode_result()
    (out/'full_result.json').write_text(json.dumps(result,indent=2)+'\n')
    complete=result['status']=='COMPLETE'
    if -reward*3!=env.holding:raise AssertionError('reward identity')
    record=dict(schema='v7-exact-anchor-branch-v1',run_id=run_id,index=index,routes=list(routes),upload_priority=list(priority),policy_count=POLICY_COUNT,information_scope='fully known deterministic fixture only',optimality_scope='one feasible member of restricted static policy class',physical_config_sha256=config_hash,spec_sha256=digest(spec),status=result['status'],mean_flow_ms=result['mean_flow_ms'],holding_job_ms=result['holding_job_ms'],complete=complete,charged_ordinary=1,charged_counterfactual_branches=1,training_steps=0,environment_steps=env.environment_steps,location_actions=env.location_heads,upload_proposals=sum(d['proposed_action']['uplink_job_id'] is not None for d in result['decisions']),no_action_advances=no_action_advances,reward_integral_rational=str(reward),source_file_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),lower_bound=optimistic_lower_bound(cfg))
    (out/'branch_result.json').write_text(json.dumps(record,indent=2)+'\n')
    return record

def summarize(paths):
    """Read already charged branch records only; never launches missing work."""
    rows=[json.loads(Path(p).read_text()) for p in paths]
    if not rows:raise ValueError('no existing branch records')
    indices=[r['index'] for r in rows]
    if len(set(indices))!=len(rows):raise ValueError('duplicate branch IDs')
    if any(r['schema']!='v7-exact-anchor-branch-v1' for r in rows):raise ValueError('record schema')
    if len({r['physical_config_sha256'] for r in rows})!=1 or len({r['spec_sha256'] for r in rows})!=1:raise ValueError('incomparable worlds/specs')
    for r in rows:
        routes,priority=policy_spec(r['index'])
        if r['routes']!=list(routes) or r['upload_priority']!=list(priority):raise ValueError('policy identity')
        if r['complete']!=(r['status']=='COMPLETE'):raise ValueError('completion identity')
        if -Fraction(r['reward_integral_rational'])*3!=r['holding_job_ms']:raise ValueError('reward identity')
        if r['complete'] and abs(r['mean_flow_ms']-r['holding_job_ms']/3)>1e-10:raise ValueError('flow identity')
        if not r['complete'] and r['mean_flow_ms'] is not None:raise ValueError('censored full mean')
    if len({r['source_file_sha256'] for r in rows})!=1:raise ValueError('source identity')
    complete=[r for r in rows if r['complete']]
    all_done=set(indices)==set(range(POLICY_COUNT)) and len(complete)==POLICY_COUNT
    best=min(complete,key=lambda r:r['holding_job_ms']) if complete else None
    return dict(status='EXHAUSTIVE_RESTRICTED_CLASS' if all_done else 'INCOMPLETE_ENUMERATION',evaluated=len(rows),required=POLICY_COUNT,best=best,full_M1_optimal=False,causal_equals_offline_only_within_this_public_known_deterministic_class=True,note='Even complete enumeration excludes adaptive order/deferral/different binding times and is NOT full M1 optimum. Best incomplete incumbent is only a feasible upper bound, physical LB a separate relaxation.')

def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='mode',required=True)
    b=sub.add_parser('branch');b.add_argument('--spec',required=True);b.add_argument('--out',required=True);b.add_argument('--index',required=True,type=int)
    s=sub.add_parser('summarize');s.add_argument('records',nargs='+');s.add_argument('--out',required=True)
    a=p.parse_args()
    if a.mode=='branch':run_one(a.spec,a.out,a.index)
    else:
        out=Path(a.out)
        with out.open('x') as f:json.dump(summarize(a.records),f,indent=2);f.write('\n')
if __name__=='__main__':main()
