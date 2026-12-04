#!/usr/bin/env python3
"""PRIVATE mature list comparators; author artifact, NOT execution approval.

Stage beside the immutable D0 module. Forecasts are predictions, never executors.
No imports run a model. Every actual launch requires independent hash review.
"""
import argparse
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import resource
import sys
import time

import recovery_b_rev2 as b

BASE_SHA256 = 'd0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee'
POLICIES = ('calendar_individual_completion', 'queue_expected_sum_lists')
LISTS = ((0, 1, 2, 3, 4, 5), (4, 5, 0, 1, 2, 3),
         (0, 4, 1, 5, 2, 3), (4, 0, 5, 1, 2, 3))
STATE_CAP = 150000
TRANSITION_CAP = 500000
# Literal same C1-C4 table as frozen fc12; last column is provenance only.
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
    return type(value) is list and all(type(x) is int and x >= minimum for x in value)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON object key')
        result[key] = value
    return result


def validate(wrapper):
    """Strict eight-unit whitelist; booleans cannot alias scientific integers."""
    if type(wrapper) is not dict or set(wrapper) != WRAPPER_FIELDS:
        raise ValueError('unexpected mature-baseline wrapper schema')
    payload = wrapper['payload']
    if type(payload) is not dict or set(payload) != PAYLOAD_FIELDS:
        raise ValueError('unexpected science schema')
    for name in ('idea', 'case', 'policy'):
        if type(payload[name]) is not str:
            raise ValueError('science identifier must be string')
    if payload['idea'] != 'B2-B2-rev2' or payload['case'] not in CASES \
            or payload['policy'] not in POLICIES:
        raise ValueError('unsealed case or policy')
    for name in ('realized_scenario', 'feedback_delay', 'horizon', 'reference_state_cap'):
        if type(payload[name]) is not int:
            raise ValueError('science integer required without bool aliases')
    if not integer_list(payload['cpu'], 1) or len(payload['cpu']) != 4:
        raise ValueError('exactly four positive CPU durations required')
    for name in ('deadlines', 'object_packets', 'opportunities'):
        if not integer_list(payload[name]):
            raise ValueError('science integer list required without bool aliases')
    opportunities = payload['opportunities']
    if opportunities != sorted(set(opportunities)) or not opportunities or opportunities[-1] >= 48:
        raise ValueError('sorted unique bounded opportunities required')
    scenarios = payload['loss_scenarios']
    if type(scenarios) is not list or not scenarios:
        raise ValueError('nonempty uniform finite prior required')
    for loss in scenarios:
        if not integer_list(loss) or loss != sorted(set(loss)) \
                or not set(loss).issubset(opportunities) or len(opportunities) < 6 + len(loss):
            raise ValueError('invalid prior loss ticks or capacity')
    if len({tuple(loss) for loss in scenarios}) != len(scenarios):
        raise ValueError('duplicate prior scenario')
    if not 0 <= payload['realized_scenario'] < len(scenarios):
        raise ValueError('invalid realized scenario index')
    cpu, sending, delay, prior, realized, _ = CASES[payload['case']]
    actual = (tuple(payload['cpu']), tuple(opportunities), payload['feedback_delay'],
              tuple(tuple(loss) for loss in scenarios), payload['realized_scenario'])
    if actual != (cpu, sending, delay, prior, realized) or payload['deadlines'] != [30, 30] \
            or payload['object_packets'] != [3, 1, 1, 1] \
            or payload['horizon'] != 48 or payload['reference_state_cap'] != STATE_CAP:
        raise ValueError('sealed science mismatch')
    for name in ('seed', 'budget_run_units', 'cpu_limit_seconds', 'wall_limit_seconds', 'memory_mib'):
        if type(wrapper[name]) is not int:
            raise ValueError('wrapper integer required without bool aliases')
    if wrapper['seed'] != 0 or wrapper['budget_run_units'] != 1 \
            or wrapper['cpu_limit_seconds'] != 60 or wrapper['wall_limit_seconds'] != 75 \
            or wrapper['memory_mib'] != 1024 or wrapper['gpu'] is not False:
        raise ValueError('frozen seed/unit/resources required')
    if type(wrapper['single_process_reviewed']) is not bool:
        raise ValueError('review attestation must be boolean')
    metadata = {'kind': 'experiment', 'idea_id': 'B2-B2',
                'hypothesis_id': payload['case'], 'label': payload['case'] + '-' + payload['policy'],
                'entry': 'prototypes/v3_mature_baselines.py', 'data_version': 'none'}
    if any(type(wrapper[k]) is not str or wrapper[k] != value for k, value in metadata.items()) \
            or type(wrapper['data_files']) is not list or wrapper['data_files'] != []:
        raise ValueError('unregistered wrapper metadata/data')
    if wrapper['single_process_reviewed'] is not True:
        raise ValueError('author configs are not approval; Director attestation required')


def rational(value):
    value = Fraction(value)
    return {'numerator': value.numerator, 'denominator': value.denominator, 'value': float(value)}


def new_stats():
    return {'states': dict.fromkeys(('reference', 'rollout', 'selector', 'forecast',
                                    'fixed_policy_expectation'), 0),
            'model_transitions': dict.fromkeys(('reference', 'rollout', 'forecast',
                                      'fixed_policy_expectation', 'belief_filter'), 0),
            'physical_tick_transitions': 0, 'actual_decision_cpu_seconds': 0.0,
            'prior_prediction_cpu_seconds': 0.0, 'belief_filter_cpu_seconds': 0.0,
            'forecast_cpu_seconds': 0.0,
            'model_transition_cpu_seconds': dict.fromkeys(('forecast', 'fixed_policy_expectation', 'belief_filter'), 0.0),
            'cache_hits': dict.fromkeys(('forecast', 'choice', 'expected'), 0),
            'cache_misses': dict.fromkeys(('forecast', 'choice', 'expected'), 0),
            'decision_records': [], 'reference_state_cap': STATE_CAP, 'horizon_cap': 48}


class WorkMeter:
    """Shared across both FRESH planners; no reset between actual and expectation."""
    def __init__(self):
        self.states = 0
        self.transitions = 0

    def state(self):
        if self.states >= STATE_CAP:
            raise b.Incomplete('combined forecast/expectation state cap reached')
        self.states += 1

    def transition(self):
        if self.transitions >= TRANSITION_CAP:
            raise b.Incomplete('combined prediction/filter transition cap reached')
        self.transitions += 1


class Planner(b.Planner):
    """Full public posterior and immutable model only; no actual branch indicator.

    Only the selector and metered prediction/evaluation machinery are extended.
    All physical dynamics remain literal D0 functions; no monkeypatching.
    """
    def __init__(self, model, stats, meter, phase):
        if 'realized_scenario' in model or model['policy'] not in POLICIES:
            raise ValueError('selector model contains forbidden actual branch or policy')
        super().__init__(model, stats)
        self.meter, self.phase = meter, phase
        self.scope = b.sha(b.canonical(model))
        self.forecast_memo = {}
        self.expected_completions = {k: [None, None] for k in range(len(model['loss_scenarios']))}
        self.decision_seconds = []

    def key(self, belief):
        return (self.scope, belief)

    def list_action(self, list_id, obs):
        legal = b.actions(obs, self.model)
        if legal == (-1,):
            return -1
        return next(packet for packet in LISTS[list_id] if packet in legal)

    def branches(self, belief, action, purpose):
        started = time.process_time()
        groups, immediate = {}, 0
        try:
            for scenario, state in belief:
                self.meter.transition()
                nxt, cost = b.transition(state, action, self.model['loss_scenarios'][scenario], self.model)
                self.stats['model_transitions'][purpose] += 1
                immediate += cost
                groups.setdefault(b.observation(nxt), []).append((scenario, nxt))
                if purpose == 'fixed_policy_expectation':
                    for workflow, stage in enumerate((1, 3)):
                        if state[3][stage] != 2 and nxt[3][stage] == 2:
                            previous = self.expected_completions[scenario][workflow]
                            if previous is not None and previous != nxt[0]:
                                raise ValueError('closed-loop scenario branched inconsistently')
                            self.expected_completions[scenario][workflow] = nxt[0]
            return Fraction(immediate, len(belief)), tuple(tuple(group) for group in groups.values())
        finally:
            elapsed = time.process_time() - started
            self.stats['model_transition_cpu_seconds'][purpose] += elapsed
            if purpose == 'belief_filter':
                self.stats['belief_filter_cpu_seconds'] += elapsed

    def forecast(self, belief, list_id, target):
        """target None: future sum completion charges; 0/1: remaining target delay.

        ONE list is fixed at entry and retained in EVERY refined public group.
        Target delay is sum of one tick per still-unfinished target: zero once
        physically finished, including a target already finished at entry.
        Both metrics drain to PUBLIC termination, without truncated substitution.
        """
        key = (self.scope, belief, list_id, target)
        if key in self.forecast_memo:
            self.stats['cache_hits']['forecast'] += 1
            return self.forecast_memo[key]
        self.stats['cache_misses']['forecast'] += 1
        obs = self.obs(belief)
        if b.terminal(obs):
            return Fraction(0)
        self.meter.state()
        self.stats['states']['forecast'] += 1
        action = self.list_action(list_id, obs)
        immediate, groups = self.branches(belief, action, 'forecast')
        if target is not None:
            stage = (1, 3)[target]
            immediate = Fraction(sum(state[3][stage] != 2 for _, state in belief), len(belief))
        value = immediate + sum((Fraction(len(group), len(belief)) *
                         self.forecast(group, list_id, target) for group in groups), Fraction(0))
        self.forecast_memo[key] = value
        return value

    def choose(self, belief):
        started = time.process_time()
        key = self.key(belief)
        hit = key in self.choice_memo
        try:
            if hit:
                self.stats['cache_hits']['choice'] += 1
                return self.choice_memo[key]
            self.stats['cache_misses']['choice'] += 1
            obs = self.obs(belief)
            self.stats['states']['selector'] += 1
            forecasts, selected = [], None
            if b.terminal(obs) or b.actions(obs, self.model) == (-1,):
                action = -1
            else:
                is_cal = self.model['policy'] == POLICIES[0]
                count = 2 if is_cal else 4
                forecast_started = time.process_time()
                try:
                    values = [(self.forecast(belief, lid, lid if is_cal else None), lid)
                              for lid in range(count)]
                finally:
                    self.stats['forecast_cpu_seconds'] += time.process_time()-forecast_started
                _, selected = min(values)
                action = self.list_action(selected, obs)
                forecasts = [{'list_id': lid,
                    'metric': 'remaining_individual_final_delay' if is_cal else 'future_sum_final_completion',
                    'target_workflow': lid if is_cal else None, 'score': rational(score)}
                    for score, lid in values]
            if action not in b.actions(obs, self.model):
                raise ValueError('selector violated global D0 legal set')
            # Empty legacy action-score field: list scores are NOT action q-values.
            result = (action, ())
            self.choice_memo[key] = result
            self.stats['decision_records'].append({'tick': obs[0], 'phase': self.phase,
                'belief_sha256': b.sha(b.canonical(belief)), 'observation': obs,
                'action': action, 'selected_list_id': selected, 'list_forecasts': forecasts})
            return result
        finally:
            self.decision_seconds.append(time.process_time() - started)

    def expected(self, belief):
        key = self.key(belief)
        if key in self.expected_memo:
            self.stats['cache_hits']['expected'] += 1
            return self.expected_memo[key]
        self.stats['cache_misses']['expected'] += 1
        obs = self.obs(belief)
        if b.terminal(obs):
            return Fraction(0)
        self.meter.state()
        self.stats['states']['fixed_policy_expectation'] += 1
        action, _ = self.choose(belief)
        immediate, groups = self.branches(belief, action, 'fixed_policy_expectation')
        value = immediate + sum((Fraction(len(group), len(belief)) * self.expected(group)
                                 for group in groups), Fraction(0))
        self.expected_memo[key] = value
        return value

    def cache_sizes(self):
        return {'forecast': len(self.forecast_memo), 'choice': len(self.choice_memo),
                'expected': len(self.expected_memo)}


def resource_evidence():
    """Runner applies limits before startup. Refuse unverifiable enforcement."""
    if not sys.platform.startswith('linux') or not hasattr(os, 'sched_getaffinity'):
        raise ValueError('Linux affinity/rlimit enforcement required')
    affinity = sorted(os.sched_getaffinity(0))
    cpu, address = resource.getrlimit(resource.RLIMIT_CPU), resource.getrlimit(resource.RLIMIT_AS)
    if len(affinity) != 1 or any(v <= 0 or v > 60 for v in cpu) \
            or any(v <= 0 or v > 1024**3 for v in address):
        raise ValueError('unverified one-core/CPU60/address-space1GiB enforcement')
    threads = {name: os.environ.get(name) for name in
               ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS')}
    if any(value != '1' for value in threads.values()) or os.environ.get('CUDA_VISIBLE_DEVICES') != '':
        raise ValueError('thread/GPU environment caps not verified')
    return {'affinity': affinity, 'rlimit_cpu': cpu, 'rlimit_as': address,
            'thread_environment': threads, 'gpu_visible': '', 'pid': os.getpid()}


def physical_metrics(result, model):
    physical = max(result['completion'])
    sent_before = sum(e['kind'] == 'packet' and e['tick'] < physical for e in result['events'])
    capacity_before = sum(t < physical for t in model['opportunities'])
    result.update({'physical_last_completion': physical,
        'cpu_idle_through_physical_completion': physical-result['cpu_service'],
        'application_feedback_drain_ticks': result['horizon']-physical,
        'opportunity_capacity_before_physical_completion': capacity_before,
        'unused_opportunities_before_physical_completion': capacity_before-sent_before,
        'full_calendar_capacity': len(model['opportunities']),
        'full_calendar_unused_capacity': len(model['opportunities'])-result['opportunities_used'],
        'control_bytes': 0, 'time_units': 'model ticks; host CPU reported separately'})
    # Relabel inherited drain/full-capacity fields so they cannot be called waste.
    result['cpu_idle_through_public_termination'] = result.pop('cpu_idle')
    result['full_calendar_unused_capacity_legacy'] = result.pop('opportunities_idle')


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
    started, wall_started = time.process_time(), time.monotonic()
    meter = WorkMeter()
    result = {'schema': 'v3-mature-baselines-v1', 'status': 'PARTIAL', 'events': [],
              'actual_evaluation_calls': 0, 'planner': new_stats(), 'expected_planner': new_stats(),
              'ordering': 'one actual D0 executor first; exact prior second in separate fresh planner'}
    online = expected = None
    try:
        source_hash = b.sha(Path(__file__).read_bytes())
        base_path = Path(b.__file__).resolve()
        if base_path != Path(__file__).resolve().with_name('recovery_b_rev2.py'):
            raise ValueError('D0 must be immutable sibling source')
        base_hash = b.sha(base_path.read_bytes())
        if base_hash != BASE_SHA256:
            raise ValueError('immutable D0 hash mismatch')
        raw = config_path.read_bytes()
        wrapper = json.loads(raw, object_pairs_hook=unique_object)
        validate(wrapper)
        result['resource_enforcement'] = resource_evidence()
        payload = wrapper['payload']
        code_identity = {'harness': source_hash, 'base': base_hash}
        result.update({'config_sha256': b.sha(raw), 'input_sha256': b.sha(b.canonical(payload)),
            'code_sha256': source_hash, 'base_code_sha256': base_hash, 'code_identity': code_identity,
            'case': payload['case'], 'policy': payload['policy'], 'idea': payload['idea'],
            'data_identity': {'data_version': 'none', 'data_files': []},
            'evaluation_identity': b.sha(b.canonical({'payload': payload, 'code': code_identity})),
            'parameter_generation_seed_provenance_only': CASES[payload['case']][-1],
            'evidence_level': 'seen dimensionless synthetic diagnostic; mature custom list adaptation'})
        # No selected branch, actual receiver, or future observation reaches either planner.
        model = {k: value for k, value in payload.items() if k != 'realized_scenario'}
        online = Planner(model, result['planner'], meter, 'actual_online')
        b.execute(model, payload['loss_scenarios'][payload['realized_scenario']], result, online)
        physical_metrics(result, model)
        times = online.decision_seconds
        result['online_timing'] = {'first_cold_decision_cpu_seconds': times[0] if times else None,
            'subsequent_decisions_cpu_seconds': sum(times[1:]),
            'subsequent_decision_max_cpu_seconds': max(times[1:], default=0.0),
            'number_decisions': len(times), 'comparison_caveat': 'old replay decision times were warm; no speedup claim'}
        expected = Planner(model, result['expected_planner'], meter, 'exact_prior')
        prediction_started = time.process_time()
        try:
            value = expected.expected(expected.root())
        finally:
            result['expected_planner']['prior_prediction_cpu_seconds'] = time.process_time()-prediction_started
        completions = expected.expected_completions
        if any(c is None for pair in completions.values() for c in pair):
            raise ValueError('incomplete per-prior-branch physical completion accounting')
        check = Fraction(sum(sum(pair) for pair in completions.values()), len(completions))
        if value != check:
            raise ValueError('exact expected charge differs from per-branch physical completion')
        result['prior_expected_sum_completion'] = float(value)
        result['prior_expected_sum_completion_exact'] = rational(value)
        result['per_prior_branch_physical_completions'] = completions
        result['prior_expected_workflow_completion_exact'] = [rational(Fraction(
            sum(pair[i] for pair in completions.values()), len(completions))) for i in (0, 1)]
        if result['actual_evaluation_calls'] != 1:
            raise ValueError('completed unit requires exactly one physical executor')
        result['status'] = 'COMPLETE'
    except b.Incomplete as exc:
        result['status'] = 'INCOMPLETE'
        result['error'] = type(exc).__name__ + ': ' + str(exc)
    except BaseException as exc:
        result['status'] = 'FAILED'
        result['error'] = type(exc).__name__ + ': ' + str(exc)
    finally:
        result['combined_new_forecast_expected_states'] = meter.states
        result['combined_prediction_filter_transitions'] = meter.transitions
        result['planner']['selection_cpu_seconds'] = sum(online.decision_seconds) if online else 0.0
        result['expected_planner']['selection_cpu_seconds'] = sum(expected.decision_seconds) if expected else 0.0
        result['cache_entries'] = {'online': online.cache_sizes() if online else {},
                                   'exact_prior': expected.cache_sizes() if expected else {}}
        result['process_cpu_seconds'] = time.process_time()-started
        result['process_wall_seconds'] = time.monotonic()-wall_started
        result['peak_rss_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024
        with output_path.open('x') as stream:
            json.dump(result, stream, sort_keys=True, indent=2)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
    if result['status'] != 'COMPLETE':
        sys.exit(1)


if __name__ == '__main__':
    main()
