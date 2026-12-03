#!/usr/bin/env python3
"""Sealed independent input-domain confirmation; no policy/method modifications."""
import argparse
import json
import os
from pathlib import Path
import sys
import time

import recovery_b_rev2 as b
import recovery_b_rev2_baselines as simple

BASE_SHA256 = 'd0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee'
BASELINE_SHA256 = '4e069a493c49be92bcdb8ead55615ff6c901edcd67099ef83573cd980f4138d8'
DESIGN_SHA256 = 'e4380132227623ee198fbf2d86e5ec58ef3c6dee7c7bc70f45bf87c21e347c9d'
POLICIES = ('criticality_recovery', 'last_block_first',
            'expected_remaining_cpu_srpt', 'expected_remaining_total_work',
            'causal_two_step', 'causal_reference')
# cpu, sending ticks, feedback delay, uniform prior loss sets, realized index,
# parameter-generation seed (provenance only, never passed to a Planner).
CASES = {
    'C1-DENSE-1': ((2, 2, 4, 4), tuple(range(20)), 2, ((), (2,)), 1, 202612031),
    'C2-DENSE-2': ((3, 4, 4, 4), tuple(range(20)), 4, ((), (0, 1)), 1, 202612032),
    'C3-GAP-1': ((1, 4, 2, 1), (0, 1, 2, 3) + tuple(range(7, 20)),
                 4, ((), (0,)), 1, 202612033),
    'C4-NOLOSS': ((3, 2, 1, 3), tuple(range(20)), 2, ((),), 0, 202612034),
}
PAYLOAD_FIELDS = frozenset(('idea', 'case', 'policy', 'cpu', 'deadlines',
    'loss_scenarios', 'realized_scenario', 'opportunities', 'feedback_delay',
    'object_packets', 'horizon', 'reference_state_cap'))
WRAPPER_FIELDS = frozenset(('kind', 'idea_id', 'hypothesis_id', 'label', 'entry',
    'single_process_reviewed', 'data_version', 'data_files', 'seed',
    'budget_run_units', 'cpu_limit_seconds', 'wall_limit_seconds', 'memory_mib',
    'gpu', 'payload'))


def integer_list(value, minimum=0):
    return (type(value) is list and all(type(x) is int and x >= minimum for x in value))


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON object key')
        result[key] = value
    return result


def validate(wrapper):
    """Independent strict confirmation whitelist; no old validator bypass."""
    if type(wrapper) is not dict or set(wrapper) != WRAPPER_FIELDS:
        raise ValueError('unexpected confirmation wrapper schema')
    payload = wrapper['payload']
    if type(payload) is not dict or set(payload) != PAYLOAD_FIELDS:
        raise ValueError('unexpected confirmation science schema')
    for name in ('idea', 'case', 'policy'):
        if type(payload[name]) is not str:
            raise ValueError('science identifier must be string')
    if payload['idea'] != 'B2-B2-rev2' or payload['case'] not in CASES \
            or payload['policy'] not in POLICIES:
        raise ValueError('unsealed confirmation case or policy')
    for name in ('realized_scenario', 'feedback_delay', 'horizon', 'reference_state_cap'):
        if type(payload[name]) is not int:
            raise ValueError('science integer required without bool aliases')
    if not integer_list(payload['cpu'], 1) or len(payload['cpu']) != 4:
        raise ValueError('exactly four positive CPU durations required')
    for name in ('deadlines', 'object_packets', 'opportunities'):
        if not integer_list(payload[name]):
            raise ValueError('science integer list required without bool aliases')
    opportunities = payload['opportunities']
    if opportunities != sorted(set(opportunities)) or not opportunities \
            or opportunities[-1] >= 48:
        raise ValueError('sorted unique bounded opportunities required')
    scenarios = payload['loss_scenarios']
    if type(scenarios) is not list or not scenarios:
        raise ValueError('nonempty uniform finite prior required')
    for loss in scenarios:
        if not integer_list(loss) or loss != sorted(set(loss)) \
                or not set(loss).issubset(opportunities):
            raise ValueError('invalid prior loss ticks')
        if len(opportunities) < 6 + len(loss):
            raise ValueError('insufficient sealed opportunity capacity')
    if len({tuple(loss) for loss in scenarios}) != len(scenarios):
        raise ValueError('duplicate prior scenario')
    if not 0 <= payload['realized_scenario'] < len(scenarios):
        raise ValueError('invalid realized scenario index')
    cpu, sending, delay, prior, realized, _ = CASES[payload['case']]
    expected = (cpu, sending, delay, prior, realized)
    actual = (tuple(payload['cpu']), tuple(opportunities), payload['feedback_delay'],
              tuple(tuple(loss) for loss in scenarios), payload['realized_scenario'])
    if actual != expected or payload['deadlines'] != [30, 30] \
            or payload['object_packets'] != [3, 1, 1, 1] \
            or payload['horizon'] != 48 or payload['reference_state_cap'] != 150000:
        raise ValueError('sealed confirmation science mismatch')
    for name in ('seed', 'budget_run_units', 'cpu_limit_seconds', 'wall_limit_seconds', 'memory_mib'):
        if type(wrapper[name]) is not int:
            raise ValueError('wrapper integer required without bool aliases')
    if wrapper['seed'] != 0 or wrapper['budget_run_units'] != 1 \
            or wrapper['cpu_limit_seconds'] != 60 or wrapper['wall_limit_seconds'] != 75 \
            or wrapper['memory_mib'] != 512 or wrapper['gpu'] is not False:
        raise ValueError('frozen seed/unit/resources required')
    if type(wrapper['single_process_reviewed']) is not bool:
        raise ValueError('review attestation must be boolean')
    metadata = {'kind': 'experiment', 'idea_id': 'B2-B2',
                'hypothesis_id': payload['case'],
                'label': payload['case'] + '-' + payload['policy'],
                'entry': 'prototypes/recovery_b_confirmation.py', 'data_version': 'none'}
    if any(type(wrapper[k]) is not str or wrapper[k] != value for k, value in metadata.items()) \
            or type(wrapper['data_files']) is not list or wrapper['data_files'] != []:
        raise ValueError('unregistered confirmation wrapper metadata/data')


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
                          'reference_state_cap': 150000, 'horizon_cap': 48}}
    started = time.process_time()
    try:
        source_hash = b.sha(Path(__file__).read_bytes())
        base_hash = b.sha(Path(b.__file__).read_bytes())
        baseline_hash = b.sha(Path(simple.__file__).read_bytes())
        result.update({'code_sha256': source_hash, 'harness_sha256': source_hash,
                       'base_code_sha256': base_hash, 'baseline_code_sha256': baseline_hash})
        if base_hash != BASE_SHA256 or baseline_hash != BASELINE_SHA256:
            raise ValueError('frozen method source hash mismatch')
        if simple.b is not b:
            raise ValueError('baseline imports different base module')
        raw = config_path.read_bytes()
        wrapper = json.loads(raw, object_pairs_hook=unique_object)
        validate(wrapper)
        payload = wrapper['payload']
        cpu, sending, delay, prior, realized, parameter_seed = CASES[payload['case']]
        seal = {'case': payload['case'], 'cpu': cpu, 'opportunities': sending,
                'feedback_delay': delay, 'loss_scenarios': prior,
                'realized_scenario': realized, 'parameter_generation_seed': parameter_seed}
        provenance = {'design': 'B_confirmation_design.md sealed four-condition table',
                      'design_sha256': DESIGN_SHA256,
                      'parameter_generation_seed': parameter_seed,
                      'generator': 'Python stdlib random.Random(seed); four consecutive randint(1,4) in stage order; no redraw/sort',
                      'run_seed': 0, 'case_seal': seal}
        validation_identity = b.sha(b.canonical({'schema': 'confirmation-whitelist-v1',
            'seal': seal, 'payload': payload, 'harness': source_hash}))
        code_identity = {'harness': source_hash, 'base': base_hash, 'baseline': baseline_hash}
        data_identity = {'data_version': 'none', 'data_files': [],
                         'payload_sha256': b.sha(b.canonical(payload)),
                         'case_seal_sha256': b.sha(b.canonical(seal))}
        result.update({'config_sha256': b.sha(raw), 'input_sha256': data_identity['payload_sha256'],
                       'idea': payload['idea'], 'case': payload['case'], 'policy': payload['policy'],
                       'validation_identity': validation_identity,
                       'parameter_provenance': provenance, 'code_identity': code_identity,
                       'data_identity': data_identity,
                       'evaluation_identity': b.sha(b.canonical({'payload': payload,
                           'code': code_identity, 'data': data_identity,
                           'validation': validation_identity, 'provenance': provenance})),
                       'evidence_level': 'dimensionless deterministic structural model; no deployment claim'})
        # Physical selected branch is excluded from every Planner model.
        model = {k: value for k, value in payload.items() if k != 'realized_scenario'}
        planner_class = simple.Planner if payload['policy'] in simple.POLICIES else b.Planner
        planner = planner_class(model, result['planner'])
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
