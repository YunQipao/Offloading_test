#!/usr/bin/env python3
"""One public-observation analytic check, exactly old/new once each.

No physical evaluator, workload generator, RNG, reset, fit or checkpoint import.
Full search score queries are passively recorded, never requested a second time.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import sys
import time

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from baselines import v5_controls_reference as reference
from baselines import v5_controls as repaired


def exact(value):
    """Typed bit-exact numeric representation, including infinity diagnostics."""
    if isinstance(value,float):return {'float_hex':value.hex()}
    if isinstance(value,dict):return {'dict':[[exact(k),exact(v)] for k,v in value.items()]}
    if isinstance(value,(tuple,list)):return {type(value).__name__:[exact(v) for v in value]}
    return value


def evaluate_once(module,fixture):
    controller=module.BC1Controller('MATURE_CALENDAR','ideal_bucket')
    controller.previous_payload=fixture['previous_payload']
    trace=[];original=module.SnapshotForecast.score
    def observed_score(snapshot,plan):
        value=original(snapshot,plan)
        trace.append(dict(plan=exact(plan),wait_dest=exact(snapshot.wait_dest),value=exact(value)))
        return value
    module.SnapshotForecast.score=observed_score
    wall0,cpu0=time.monotonic_ns(),time.process_time_ns()
    try:
        action=controller(copy.deepcopy(fixture['observation']))  # sole analytic controller entry for this implementation
        return dict(action=action,score_queries=trace,controller=controller.evidence(),
            wall_ns=time.monotonic_ns()-wall0,cpu_ns=time.process_time_ns()-cpu0,
            measurement_scope='one analytic controller call including passive differential logging; no deployment cost claim')
    finally:
        module.SnapshotForecast.score=original


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--config',required=True);parser.add_argument('--output',required=True)
    args=parser.parse_args();raw=Path(args.config).read_bytes();cfg=json.loads(raw)
    names=['FROZEN_REFERENCE','SHARED_PREFIX']
    if (cfg['kind']!='correctness' or cfg['budget_run_units']!=2 or
        cfg['v5_operation']!='analytic_equivalence' or cfg['analytic_implementations']!=names):
        raise ValueError('exact two-implementation analytic check required')
    contract=dict(physical_evaluation_count=0,physical_evaluations=[],environment_reset_count=0,
        independent_analytic_evaluation_count=0,analytic_evaluations=[],branch_replays=0,
        training_episodes=0,fits=0,gradient_updates=0,checkpoint_writes=0,
        checkpoint_evaluations=0,validation_evaluations=0,
        config_sha256=hashlib.sha256(raw).hexdigest())
    rows=[]
    for name,module in zip(names,[reference,repaired]):
        row=dict(implementation=name,config=cfg,passed_execution=False,analytic_call_completed=False,failure=None)
        rows.append(row)
        # Count before the actual old/new call so failed arithmetic is retained.
        contract['independent_analytic_evaluation_count']+=1
        contract['analytic_evaluations'].append(dict(seed=cfg['seed'],policy=name,purpose='analytic_equivalence'))
        try:
            row['result']=evaluate_once(module,cfg['payload']['fixture'])
            row['analytic_call_completed']=True
        except Exception as error:
            row['failure']=type(error).__name__+': '+str(error)
    complete=all(r['analytic_call_completed'] for r in rows)
    assertions=dict(both_completed=complete,exact_actions=False,exact_full_query_values_and_order=False,
        one_public_observation=True,physical_evaluations_zero=True)
    if complete:
        assertions['exact_actions']=exact(rows[0]['result']['action'])==exact(rows[1]['result']['action'])
        assertions['exact_full_query_values_and_order']=rows[0]['result']['score_queries']==rows[1]['result']['score_queries']
    passed=all(assertions.values())
    for row in rows:
        row['assertions']=assertions;row['passed_execution']=passed
        if not passed and row['failure'] is None:row['failure']='analytic differential agreement failed'
    out=dict(schema='v5-prefix-one-observation-differential-v1',execution_contract=contract,evidence=rows,
        equivalence_passed=passed,
        scope='one explicit public observation, two analytic implementation calls; no physical environment; not an all-case proof')
    Path(args.output).write_text(json.dumps(out,sort_keys=True,indent=2,allow_nan=False)+'\n')
    return 0 if passed else 1


if __name__=='__main__':raise SystemExit(main())
