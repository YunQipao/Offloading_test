#!/usr/bin/env python3
"""One prospective E2 trace. No seed selection, fitting or repeated evaluation."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simulator.v5_kernel import Kernel, MODEL_SHA256
from simulator.v5_workload import build_main
from simulator.v5_failure_snapshot import capture
from baselines.v5_controls import BC1Controller
from baselines.v5_simple_controls import SimpleController

BC1 = ('SEPARATE', 'MATURE_CALENDAR', 'ACTION_CONDITIONED_PREDICTOR_ZF')
SIMPLE = ('ALL_LOCAL', 'AVG_QUEUE_EFT')


def digest(value):
    encoded = json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()
    return hashlib.sha256(encoded).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    cfg_bytes = Path(args.config).read_bytes()
    cfg = json.loads(cfg_bytes)
    contract = dict(physical_evaluation_count=0, physical_evaluations=[],
        environment_reset_count=0, branch_replays=0, training_episodes=0, fits=0,
        gradient_updates=0, checkpoint_writes=0, checkpoint_evaluations=0,
        validation_evaluations=0, model_contract_sha256=MODEL_SHA256,
        config_sha256=hashlib.sha256(cfg_bytes).hexdigest())
    evidence = dict(implementation='v5-one-frozen-E2-controller', config=cfg,
                    passed_execution=False, failure=None)
    output = dict(schema='v5-e2-one-trace-v1', evidence=[evidence], execution_contract=contract)
    kernel = None
    controller = None
    try:
        p = cfg['payload']
        if (cfg['kind'] != 'experiment' or cfg['budget_run_units'] != 1
                or cfg.get('accounting_contract') != 'v5-physical-v1'
                or cfg.get('v5_operation') != 'e2_one_trace'):
            raise ValueError('E2 permits one explicitly audited physical evaluation only')
        if p['role'] != 'V5_E2_FROZEN_COMPARISON' or p['law'] != 'main-law-v1':
            raise ValueError('unreviewed E2 role/law')
        if type(cfg['seed']) is not int or not 0 <= cfg['seed'] < 2**64:
            raise ValueError('E2 requires one explicit evaluator seed')
        family = p['policy']
        mode = p['cost_regime']
        if family not in BC1 + SIMPLE:
            raise ValueError('unreviewed controller family')
        if mode not in ('ACTUAL_WALL', 'COMMON_FIXED_5MS'):
            raise ValueError('unreviewed decision-cost regime')
        model = build_main(cfg['seed'], service='ideal_bucket')
        # These evaluator-only fingerprints NEVER enter the policy observation.
        output['exogenous_component_sha256'] = {
            k: digest(model[k]) for k in ('jobs', 'edges', 'local', 'network', 'reports', 'buffers')}
        # The prospective structural reference spends 4ms before fresh-state
        # validation and another 1ms afterward. No earlier rounding slack is
        # used to backdate a decision informed by the late state.
        model['fixed_decision_latency_ms'] = None if mode == 'ACTUAL_WALL' else 4
        model['fixed_late_validation_latency_ms'] = 0 if mode == 'ACTUAL_WALL' else 1
        model['public_model']['declared_controller_cost_regime'] = mode
        model['public_model']['fixed_reference_stage_budgets_ms'] = None if mode == 'ACTUAL_WALL' else [4, 1]
        output['public_law_sha256'] = digest(model['public_model'])
        output['cost_regime'] = mode
        # Durable evaluator-only pairing evidence survives a hard CPU/wall kill.
        # No component value, seed or hash is provided to a controller.
        commitment = dict(schema='v5-prephysical-commitment-v1',
            config_sha256=contract['config_sha256'], model_contract_sha256=MODEL_SHA256,
            exogenous_component_sha256=output['exogenous_component_sha256'],
            public_law_sha256=output['public_law_sha256'], cost_regime=mode,
            physical_entries_before_commitment=0)
        commitment_path = Path(args.output).with_name('prephysical_commitment.json')
        with commitment_path.open('x') as handle:
            json.dump(commitment, handle, sort_keys=True, indent=2, allow_nan=False)
            handle.write('\n')
            handle.flush()
            os.fsync(handle.fileno())
        output['evidence_scope'] = ('synthetic physical model with measured controller wall delay'
            if mode == 'ACTUAL_WALL' else
            'nondeployable equal-cost structural ablation; actual planner CPU/wall still measured')
        controller = BC1Controller(family, 'ideal_bucket') if family in BC1 else SimpleController(family)
        kernel = Kernel(model, cfg['seed'])
        result = kernel.run(controller)  # sole physical evaluation; no retry loop
        evidence.update(result=result, controller=controller.evidence(),
                        passed_execution=result['status'] == 'COMPLETE')
        if not evidence['passed_execution']:
            evidence['failure'] = 'required workload did not fully drain; no complete-mean ranking'
    except Exception as error:
        evidence['failure'] = type(error).__name__ + ': ' + str(error)
        if controller is not None:
            evidence['controller'] = controller.evidence()
        if kernel is not None and kernel.physical_entry_count:
            evidence['partial_prefix'] = capture(kernel)
    finally:
        count = 0 if kernel is None else kernel.physical_entry_count
        contract['physical_evaluation_count'] = count
        if count:
            contract['physical_evaluations'].append(dict(seed=cfg['seed'],
                policy=cfg['payload']['policy'], purpose='e2_one_trace'))
    Path(args.output).write_text(json.dumps(output, sort_keys=True, indent=2, allow_nan=False) + '\n')
    return 0 if evidence['passed_execution'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
