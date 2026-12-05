#!/usr/bin/env python3
"""Frozen baseline adapter: review-only until independently approved.

Stage beside unchanged recovery_b_rev2.py; import has no executor side effect.
"""
import argparse
import json
import os
from pathlib import Path
import sys
import time

import recovery_b_rev2 as b

BASE_SHA256 = 'd0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee'
POLICIES = ('expected_remaining_cpu_srpt', 'expected_remaining_total_work')


class Planner(b.Planner):
    """Greedy workflow priorities computed only from the shared public belief."""
    def choose(self, belief):
        if belief in self.choice_memo:
            return self.choice_memo[belief]
        obs = self.obs(belief)
        self.stats['states']['selector'] += 1
        policy = self.model['policy']
        if policy not in POLICIES:
            raise ValueError('unrecognized baseline policy')
        legal = b.actions(obs, self.model)
        if b.terminal(obs) or legal == (-1,):
            result = (-1, ())
        else:
            # Both workflow expectations have the SAME positive denominator
            # len(belief). Rank their integer sums to preserve exact ties.
            work_sum = [0, 0]
            for _, predicted in belief:
                tick, _, received, stages, running, end, _, _, _ = predicted
                for workflow in range(2):
                    for stage in (2 * workflow, 2 * workflow + 1):
                        if stages[stage] == 2:
                            remaining = 0
                        elif stages[stage] == 1:
                            if running != stage:
                                raise ValueError('inconsistent predicted running stage')
                            remaining = max(0, end - tick)
                        else:
                            remaining = self.model['cpu'][stage]
                        work_sum[workflow] += remaining
                        if policy == 'expected_remaining_total_work':
                            work_sum[workflow] += sum(
                                not received[packet] for packet in b.OBJECTS[stage])

            def key(packet):
                workflow = b.PACKET_OBJECT[packet] // 2
                return (work_sum[workflow], workflow,
                        int(obs[1][packet] != 3), packet)

            # All legal new/retry packets compete. Retry preference applies
            # only WITHIN a workflow after its objective-aligned priority.
            result = (min(legal, key=key), ())
        self.choice_memo[belief] = result
        return result


def validate(payload):
    if payload.get('policy') not in POLICIES:
        raise ValueError('unrecognized baseline policy')
    # Base checks the exact science payload/schema. Only replace the policy
    # in a new validation copy; neither payload nor module globals are mutated.
    b.validate(dict(payload, policy='causal_reference'))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    config_path, output_path = Path(args.config), Path(args.output)
    if not config_path.is_absolute() or not output_path.is_absolute():
        raise ValueError('absolute paths required')
    if output_path.exists() or output_path == config_path or output_path.is_symlink():
        raise ValueError('output must be new and distinct')
    result = {'schema': 'recovery-b-rev2-v1', 'status': 'PARTIAL', 'events': [],
              'actual_evaluation_calls': 0,
              'planner': {'states': {'reference': 0, 'rollout': 0,
                                     'fixed_policy_expectation': 0, 'selector': 0},
                          'model_transitions': dict.fromkeys(('reference', 'rollout',
                              'fixed_policy_expectation', 'belief_filter'), 0),
                          'physical_tick_transitions': 0,
                          'prior_prediction_cpu_seconds': 0.0,
                          'actual_decision_cpu_seconds': 0.0,
                          'reference_state_cap': b.REFERENCE_CAP,
                          'horizon_cap': b.HORIZON}}
    started = time.process_time()
    try:
        raw = config_path.read_bytes()
        wrapper = json.loads(raw)
        payload = wrapper['payload']
        if wrapper.get('budget_run_units') != 1 or wrapper.get('seed') != 0:
            raise ValueError('one unit and seed0 required')
        if wrapper.get('cpu_limit_seconds') != 60 or wrapper.get('wall_limit_seconds') != 75 \
                or wrapper.get('memory_mib') != 512 or wrapper.get('gpu') is not False:
            raise ValueError('frozen baseline resources required')
        validate(payload)
        source_hash = b.sha(Path(__file__).read_bytes())
        base_hash = b.sha(Path(b.__file__).read_bytes())
        if base_hash != BASE_SHA256:
            raise ValueError('base source hash mismatch')
        result.update({'config_sha256': b.sha(raw),
                       'input_sha256': b.sha(b.canonical(payload)),
                       'code_sha256': source_hash,
                       'adapter_sha256': source_hash, 'base_code_sha256': base_hash,
                       'idea': payload['idea'], 'case': payload['case'],
                       'policy': payload['policy'],
                       'evaluation_identity': b.sha(b.canonical({
                           'payload': payload, 'code': source_hash, 'base_code': base_hash})),
                       'evidence_level': 'dimensionless deterministic structural model; no deployment claim'})
        model = {k: value for k, value in payload.items() if k != 'realized_scenario'}
        planner = Planner(model, result['planner'])
        prediction_started = time.process_time()
        try:
            result['prior_expected_sum_completion'] = planner.expected(planner.root())
        finally:
            result['planner']['prior_prediction_cpu_seconds'] = time.process_time() - prediction_started
        b.execute(model, payload['loss_scenarios'][payload['realized_scenario']], result, planner)
        result['status'] = 'COMPLETE'
    except BaseException as exc:
        result['error'] = type(exc).__name__ + ': ' + str(exc)
    finally:
        result['process_cpu_seconds'] = time.process_time() - started
        with output_path.open('x') as stream:
            json.dump(result, stream, sort_keys=True, indent=2)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
    if result['status'] != 'COMPLETE':
        sys.exit(1)


if __name__ == '__main__':
    main()
