"""V6 public-law extension of immutable V5 physics; no calls at import time.

One host-availability value (1), either ideal buckets or smooth equal-nominal
CPU allowance, and variable Markov or constant equal-mean radio. Realized finite
Markov path averages need not equal their stationary means. All realizations
remain evaluator-private. No training/evaluation seed is defined in this file.
"""
import copy
import hashlib
import json
from fractions import Fraction as F
from simulator.v5_kernel import MODEL_SHA256, tagged_uniform
from simulator.v5_workload import main_public_law as v5_public_law, choose, markov_path

LAW_VERSION = 'v6-host1-burst-markov-v1'
COST_REGIMES = ('FIXED_5MS', 'ACTUAL_WALL')
CPU_MODES = ('ideal_bucket', 'smooth')
RADIO_MODES = ('variable', 'constant')


def canonical_hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'),
                                     allow_nan=False).encode()).hexdigest()


def public_law(cpu_mode='ideal_bucket', radio_mode='variable', cost_regime='FIXED_5MS'):
    if cpu_mode not in CPU_MODES or radio_mode not in RADIO_MODES or cost_regime not in COST_REGIMES:
        raise ValueError('unreviewed V6 regime')
    law = v5_public_law()
    # version remains the V5 scalar-helper API version, not a V5-law identity.
    law.update(v6_version=LAW_VERSION, v6_cpu_mode=cpu_mode, v6_radio_mode=radio_mode,
        v6_cost_regime=cost_regime, host_values=[1], host_pi=[1],
        first_release_support_ms=[0, 99], second_release_support_ms=[100, 4999],
        initialization='cold queues, full initial buckets, hidden uniform phase',
        arrival_rule='one first slot uniform 0..99 and one second slot uniform 100..4999 per user',
        radio_mean_factor=0.68, fixed_reference_stage_budgets_ms=([4, 1] if cost_regime == 'FIXED_5MS' else [None, 0]),
        declared_controller_cost_regime=('COMMON_FIXED_5MS' if cost_regime == 'FIXED_5MS' else 'ACTUAL_WALL'),
        finite_path_mean_caveat='constant is equal stationary nominal mean; finite Markov realizations differ')
    if radio_mode == 'constant':
        law.update(radio_factors=[0.68], radio_pi=[1])
    law['v6_law_sha256'] = canonical_hash(law)
    return law


def validate_public_law(law):
    if law.get('v6_version') != LAW_VERSION:
        raise ValueError('not the declared V6 public law')
    content = {k: v for k, v in law.items() if k != 'v6_law_sha256'}
    if law.get('v6_law_sha256') != canonical_hash(content):
        raise ValueError('V6 public-law hash mismatch')


def build_main(seed, cpu_mode='ideal_bucket', radio_mode='variable', cost_regime='FIXED_5MS',
               simulation_cap_ms=60000, record_trace=False):
    law = public_law(cpu_mode, radio_mode, cost_regime)
    if type(simulation_cap_ms) is not int or not 5000 <= simulation_cap_ms <= 60000:
        raise ValueError('V6 main cap outside declared path envelope')
    if simulation_cap_ms != law['simulation_cap_ms']:
        law.pop('v6_law_sha256')
        law['simulation_cap_ms'] = simulation_cap_ms
        law['v6_law_sha256'] = canonical_hash(law)
    count = simulation_cap_ms // law['state_duration_ms'] + 1
    jobs = []
    for user in range(law['users']):
        releases = [int(tagged_uniform(seed, 'v6-release-first', user, 0) * 100),
                    100 + int(tagged_uniform(seed, 'v6-release-second', user, 0) * 4900)]
        for ordinal, release in enumerate(releases):
            jid = 2 * user + ordinal
            cls = choose(seed, 'v6-job-class', jid, 0, [0, 1, 2], law['mark_probabilities'])
            multiplier = choose(seed, 'v6-job-work', jid, 0, law['work_multipliers'], law['work_probabilities'])
            jobs.append(dict(id=jid, user=user, release_ms=release,
                input_bytes=law['mark_input_bytes'][cls], result_bytes=law['mark_result_bytes'][cls],
                estimated_work_ms=law['mark_work_ms'][cls],
                actual_work_ms=float(F(law['mark_work_ms'][cls]) * F(str(multiplier))),
                **{'class': str(cls)}))
    edges = [dict(speed=law['edge_speed'][j], Q_ms=law['edge_Q_ms'][j],
        P_ms=law['edge_P_ms'][j], phase_ms=int(tagged_uniform(seed, 'v6-edge-phase', j, 0) * 100),
        host=1) for j in range(law['edges'])]
    rates = {}
    for user in range(law['users']):
        if radio_mode == 'variable':
            factors = markov_path(seed, 'v6-radio', user, count, law['radio_factors'],
                                  law['radio_pi'], law['persistence'])
        else:
            factors = [F(17, 25)] * count
        rates[str(user)] = [float(F(str(f)) * law['uplink_scale_bytes_per_ms'][user]) for f in factors]
    return dict(model_contract_sha256=MODEL_SHA256, v6_law_sha256=law['v6_law_sha256'],
        v6_version=LAW_VERSION, delta_ms=law['delta_ms'], decision_interval_ms=law['decision_interval_ms'],
        fixed_decision_latency_ms=(4 if cost_regime == 'FIXED_5MS' else None),
        fixed_late_validation_latency_ms=(1 if cost_regime == 'FIXED_5MS' else 0),
        users=law['users'], service=cpu_mode, arrival_window_ms=law['arrival_window_ms'],
        simulation_cap_ms=simulation_cap_ms, event_cap=2000000, record_trace=bool(record_trace),
        public_model=law, edges=edges, local=dict(speed=law['local_speed'], host=1), jobs=jobs,
        network=dict(uplink_bytes_per_ms=1, downlink_bytes_per_ms=law['downlink_bytes_per_ms'],
            uplink_series=rates, uplink_step_ms=law['state_duration_ms'],
            forward_bytes_per_ms=law['forward_bytes_per_ms'], reverse_bytes_per_ms=law['reverse_bytes_per_ms'],
            fabric_propagation_ms=law['fabric_propagation_ms'], radio_propagation_ms=law['radio_propagation_ms'],
            feedback_ms=law['feedback_ms']),
        encoding=dict(descriptor_bytes=law['descriptor_bytes'], grant_bytes=law['grant_bytes'],
            command_receipt_ack_bytes=law['command_receipt_ack_bytes'], delivery_ack_bytes=law['delivery_ack_bytes'],
            progress_feedback_bytes=law['progress_feedback_bytes']),
        reports=dict(cpu_ms=law['reports_cpu_ms'], period_ms=law['reports_period_ms'],
                     base_bytes=law['reports_base_bytes'], bytes_per_id=law['reports_bytes_per_id']),
        buffers=copy.deepcopy(law['buffers']))


build_v6 = build_main


def build_fixture(name, cost_regime='FIXED_5MS'):
    """Deterministic NEW regression definitions, not executed certificates.

    A Root-owned config supplies a scripted full-schema action timeline and
    exact hand assertions. No policy may use fixture realization fields.
    """
    if name not in ('path', 'stall', 'censored') or cost_regime not in COST_REGIMES:
        raise ValueError('unknown V6 fixture')
    law = public_law('ideal_bucket', 'constant', cost_regime)
    law.pop('v6_law_sha256')
    law.update(v6_fixture=name, users=3, edges=2, required_jobs=3, arrival_window_ms=25,
        uplink_scale_bytes_per_ms=[1000, 1000, 1000], radio_factors=[1], radio_pi=[1],
        edge_speed=[1, 1], edge_Q_ms=[3, 4], edge_P_ms=[20, 20], local_speed=0.5,
        reports_period_ms=10, reports_cpu_ms=0.1, phase_support_ms=[0], phase_probabilities=[1],
        downlink_bytes_per_ms=1000, forward_bytes_per_ms=1000, reverse_bytes_per_ms=1000,
        jobs_per_user=1, mark_input_bytes=[1000, 1000, 1000], mark_result_bytes=[1000, 1000, 1000],
        mark_work_ms=[4, 5, 6], mark_probabilities=[1/3, 1/3, 1/3],
        work_multipliers=[1], work_probabilities=[1],
        arrival_rule='deterministic fixture releases 0,10,20; not representative data',
        first_release_support_ms=None, second_release_support_ms=None)
    jobs = [dict(id=i, user=i, release_ms=10*i, input_bytes=1000, result_bytes=1000,
                 estimated_work_ms=4+i, actual_work_ms=4+i, **{'class': 'fixture'}) for i in range(3)]
    edges = [dict(speed=1, Q_ms=q, P_ms=20, phase_ms=0, host=1) for q in (3, 4)]
    cap = 40 if name == 'censored' else 200
    law['simulation_cap_ms'] = cap
    law['fixture_work_rule'] = 'job i has estimated=actual work 4+i, not a sampled mark distribution'
    network = dict(uplink_bytes_per_ms=1000, downlink_bytes_per_ms=1000,
        forward_bytes_per_ms=1000, reverse_bytes_per_ms=1000,
        fabric_propagation_ms=1, radio_propagation_ms=1, feedback_ms=1)
    if name == 'stall':
        edges[0]['host_intervals'] = [[0, 12, 0]]
        law['fixture_host_override'] = dict(edge1=[[0, 12, 0]])
        law['fixture_radio_outage_ms'] = [5, 15]
        # Zero radio is a physical fixture; scalar positive-rate helpers are
        # not used as its scripted policy. Their support remains positive.
        network.update(uplink_series={str(u): [0 if 5 <= t < 15 else 1000 for t in range(cap+1)]
                                      for u in range(3)}, uplink_step_ms=1)
    law['v6_law_sha256'] = canonical_hash(law)
    return dict(model_contract_sha256=MODEL_SHA256, v6_version=LAW_VERSION,
        v6_law_sha256=law['v6_law_sha256'], v6_fixture=name,
        delta_ms=1, decision_interval_ms=10, users=3, service='ideal_bucket',
        arrival_window_ms=25, simulation_cap_ms=cap, event_cap=2000000, record_trace=True,
        fixed_decision_latency_ms=4 if cost_regime == 'FIXED_5MS' else None,
        fixed_late_validation_latency_ms=1 if cost_regime == 'FIXED_5MS' else 0,
        public_model=law, jobs=jobs, edges=edges, local=dict(speed=0.5, host=1), network=network,
        encoding=dict(descriptor_bytes=128, grant_bytes=64, command_receipt_ack_bytes=32,
                      delivery_ack_bytes=32, progress_feedback_bytes=32),
        reports=dict(cpu_ms=0.1, period_ms=10, base_bytes=128, bytes_per_id=8),
        buffers=copy.deepcopy(law['buffers']))


def build_fixture_path(cost_regime='FIXED_5MS'):
    return build_fixture('path', cost_regime)


def build_fixture_stall(cost_regime='FIXED_5MS'):
    return build_fixture('stall', cost_regime)


def build_fixture_censored(cost_regime='FIXED_5MS'):
    return build_fixture('censored', cost_regime)
