#!/usr/bin/env python3
"""One V5 public-law physical evaluation; no training/validation/replay loop."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from simulator.v5_kernel import Kernel, MODEL_SHA256
from simulator.v5_workload import build_main
from baselines.v5_controls import BC1Controller


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--config',required=True);parser.add_argument('--output',required=True)
    args=parser.parse_args();raw=Path(args.config).read_bytes();cfg=json.loads(raw)
    contract=dict(physical_evaluation_count=0,physical_evaluations=[],environment_reset_count=0,
        branch_replays=0,gradient_updates=0,checkpoint_writes=0,checkpoint_evaluations=0,
        validation_evaluations=0,model_contract_sha256=MODEL_SHA256,
        config_sha256=hashlib.sha256(raw).hexdigest())
    evidence=dict(implementation='v5-BC1-public-law',config=cfg,passed_execution=False,failure=None)
    output=dict(schema='v5-one-public-law-trace-v1',execution_contract=contract,evidence=[evidence])
    kernel=None;controller=None
    try:
        p=cfg['payload']
        if cfg['budget_run_units']!=1 or cfg.get('accounting_contract')!='v5-physical-v1':
            raise ValueError('one explicitly audited physical trace required')
        if p['law']!='main-law-v1' or p['role']!='P1_MATURE_CALENDAR_COST':
            raise ValueError('this proposed entry is restricted to the one P1 main cost trace')
        if p['policy']!='MATURE_CALENDAR' or cfg['seed']!=3819525115838345977:
            raise ValueError('P1 immutable policy/seed mismatch')
        model=build_main(cfg['seed'],service=p['service'])
        controller=BC1Controller(p['policy'],p['service'])
        kernel=Kernel(model,cfg['seed'])
        result=kernel.run(controller)  # sole physical evaluation entry in this script
        evidence.update(result=result,controller=controller.evidence(),passed_execution=result['status']=='COMPLETE')
        if not evidence['passed_execution']:evidence['failure']='physical workload did not fully drain'
    except Exception as error:
        evidence['failure']=type(error).__name__+': '+str(error)
        if controller is not None:evidence['controller']=controller.evidence()
        if kernel is not None and kernel.physical_entry_count:
            evidence['partial_prefix']=dict(status='FAILED_INCOMPLETE_BASELINE',time_ms=kernel.t,
                required_jobs=len(kernel.jobs),holding_job_ms=kernel.holding,mean_flow_ms=None,
                restricted_mean_lower_bound_ms=(kernel.holding/len(kernel.jobs) if kernel.t>=kernel.cfg['arrival_window_ms'] else None),
                unfinished=[dict(job_id=i,release_ms=j['release_ms'],released=j['release_ms']<=kernel.t,
                    age_ms=max(0,kernel.t-j['release_ms']),state=j['owner']) for i,j in kernel.jobs.items() if j['usable_ms'] is None])
    finally:
        count=0 if kernel is None else kernel.physical_entry_count
        contract['physical_evaluation_count']=count
        if count:contract['physical_evaluations'].append(dict(seed=cfg['seed'],policy=cfg['payload']['policy'],purpose='cost_probe'))
    Path(args.output).write_text(json.dumps(output,sort_keys=True,indent=2,allow_nan=False)+'\n')
    return 0 if evidence['passed_execution'] else 1


if __name__=='__main__':raise SystemExit(main())
