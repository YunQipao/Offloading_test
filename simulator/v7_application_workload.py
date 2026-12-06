"""Application-grounded synthetic E2 source, promoted for review; UNEXECUTED.

One work_ms is one measured reference-host warm process-CPU millisecond.
Rates are synthetic multipliers of that host. They are NOT GHz/cycle/IPC
calibration or measured phone/edge speeds. S/L source and laws are untouched.
All simulator imports are deferred until separately approved promotion/use.
"""
import copy
import math
from fractions import Fraction as F

VERSION = 'v7-application-referencehost-pairedmarks-v1'
APPS = ('MOBILENET', 'GRAY')
# Exact batch process CPU totals / calls; never int-truncate warm demand.
MEASURED = {
    'MOBILENET': dict(names=['smooth', 'mixed', 'noise'],
        inputs=[13439, 123121, 232962], outputs=[4000, 4000, 4000],
        cpu_ns=[944289362, 1014840637, 1072433514], calls=[50, 50, 50],
        runs=['V7_MOBILENET_CPU_SMOOTH_1', 'V7_MOBILENET_CPU_MIXED_1', 'V7_MOBILENET_CPU_NOISE_1']),
    'GRAY': dict(names=['rgb640x480'], inputs=[921600], outputs=[307200],
        cpu_ns=[1181673758], calls=[1000], runs=['V7_RGB_GRAY_BATCH_1']),
}
LOCAL = F(1, 4)
EDGE = [F(5, 8), F(1), F(3, 2)]


def build_application(seed, app='MOBILENET', rho=.6, users=20, jobs_per_user=10,
                      record_trace=True, *, generator_source_sha256):
    """Prospective private config; caller must satisfy all execution gates.

    Same bounded stagger/jitter, keyed Markov radio and hidden phase laws as
    frozen S/L; a unique application law and work unit. No eager old workload.
    This is a finite planning envelope, never a promise that any policy drains.
    """
    from simulator.v6_workload import public_law, canonical_hash
    from simulator.v5_kernel import MODEL_SHA256, tagged_uniform
    from simulator.v5_workload import choose
    from simulator.v7_lazy_radio import LazyKeyedRadio, _sha_string
    _sha_string(generator_source_sha256)
    if app not in APPS or F(str(rho)) not in (F(1, 5), F(3, 5), F(9, 10)):
        raise ValueError('unreviewed application/load')
    # Target-size cost and first panel fixed at the same physical dimensions.
    if type(seed) is not int or type(users) is not int or type(jobs_per_user) is not int:
        raise ValueError('integer seed/dimensions required')
    if (users, jobs_per_user) != (20, 10):
        raise ValueError('new scale requires a new reviewed law version')
    m = MEASURED[app]
    works = [F(ns, n * 1000000) for ns, n in zip(m['cpu_ns'], m['calls'])]
    probabilities = [F(1, len(works))] * len(works)
    mean_work = sum((w*p for w, p in zip(works, probabilities)), F())
    mean_local = mean_work / LOCAL
    ia = mean_local / F(str(rho))
    law = public_law('ideal_bucket', 'variable', 'FIXED_5MS')
    law.pop('v6_law_sha256')
    law.pop('first_release_support_ms', None)
    law.pop('second_release_support_ms', None)
    jobs = []
    for user in range(users):
        stagger = ia * tagged_uniform(seed, 'v7-release-stagger', user, 0)
        for ordinal in range(jobs_per_user):
            jid = user * jobs_per_user + ordinal
            jitter = ia * (F(-1, 20) + F(1, 10)*tagged_uniform(seed, 'v7-release-jitter', jid, 0))
            release = max(0, math.floor(stagger + ordinal*ia + jitter))
            mark = choose(seed, 'v7-application-mark', jid, 0, list(range(len(works))), probabilities)
            # JSON float canonical decimal is the normative physical value.
            # Kernel rational(str(float)) preserves that value; exact batch
            # numerator/denominator provenance is also retained in public law.
            work = float(works[mark])
            jobs.append(dict(id=jid, user=user, release_ms=release,
                input_bytes=m['inputs'][mark], result_bytes=m['outputs'][mark],
                estimated_work_ms=work, actual_work_ms=work, **{'class': m['names'][mark]}))
    arrival_window = math.ceil((F(jobs_per_user)+F(1, 20))*ia)+1
    n = len(jobs)
    max_input, max_output = max(m['inputs']), max(m['outputs'])
    buffers = dict(jobs_max=n, device_input_bytes=jobs_per_user*max_input,
        device_result_bytes=jobs_per_user*max_output,
        gateway_input_bytes=n*max_input, gateway_output_bytes=n*max_output,
        edge_input_bytes=n*max_input, edge_result_bytes=n*max_output)
    # Support-only envelope includes slowest route at nominal Q/P, both payload
    # directions, ACKs/reports headroom and whole quota-period waits. It remains
    # a conservative *planning* cap: arbitrary idle can still cause censoring.
    slow_rate = min(LOCAL, *(speed/2 for speed in EDGE))
    cpu = F(str(max(float(w) for w in works))) / slow_rate
    path = F(max_input, 1000) + F(max_output, 12500) + F(max_input+max_output, 125000)
    drain = math.ceil(n*(cpu + path + 2*100 + 100))
    cap = 10*math.ceil((arrival_window + 2*drain + 10000)/10)
    if cap > 3000000:
        raise ValueError('planning cap exceeds envelope; do not silently shorten/censor')
    scales = [5000 if u % 2 == 0 else 7500 for u in range(users)]
    law.update(users=users, edges=3, required_jobs=n, jobs_per_user=jobs_per_user,
        arrival_window_ms=arrival_window, arrival_slots=arrival_window, simulation_cap_ms=cap,
        local_speed=float(LOCAL), edge_speed=[float(s) for s in EDGE],
        edge_Q_ms=[50]*3, edge_P_ms=[100]*3, host_values=[1], host_pi=[1],
        mark_input_bytes=list(m['inputs']), mark_result_bytes=list(m['outputs']),
        mark_work_ms=[float(w) for w in works], mark_probabilities=[float(p) for p in probabilities],
        work_multipliers=[1], work_probabilities=[1], uplink_scale_bytes_per_ms=scales,
        radio_factors=[.2, .6, 1], radio_pi=[.2, .4, .4], persistence=.8,
        state_duration_ms=20, downlink_bytes_per_ms=12500,
        forward_bytes_per_ms=125000, reverse_bytes_per_ms=125000, buffers=copy.deepcopy(buffers),
        v7_model_version=VERSION, v7_application=app, v7_nominal_local_rho=float(F(str(rho))),
        v7_work_unit='measured reference-host warm process CPU millisecond; no cycles/GHz mapping',
        v7_reference_host_multiplier=1, v7_reference_batch_cpu_ns=list(m['cpu_ns']),
        v7_reference_batch_calls=list(m['calls']), v7_measurement_runs=list(m['runs']),
        v7_exact_mark_weight_rule=('uniform 1/3 synthetic, not measured frequency' if app == 'MOBILENET' else 'fixed single measured pair'),
        v7_mean_local_service_ms=float(mean_local), v7_mean_interarrival_ms=float(ia),
        v7_scaling_contract='local .25; edge .625/1/1.5 referencehost multipliers; synthetic cross-literature range choice, not measured devices',
        v7_scaling_provenance='SITOff p12 local2; Hybrid TableI edge5/8/12; peak edge/local ratios2.5/4/6; idealcap50/100 nominal supply/local1.25/2/3 before reports; no same-study reproduction',
        v7_task_contract=('existing encoded JPEG -> decode/transform/forward/full1000float32LE softmax4000B; warm resident model, pre-release encoding excluded' if app == 'MOBILENET' else 'existing raw RGB8 640x480 -> GRAY8 307200B; warm implementation'),
        v7_radio_contract='shared airtime, per-user nominal40/60Mbps; frozen S/L Markov law; synthetic',
        initialization='cold queues/full ideal caps, hidden uniform phase0..99, host1; not Linux service guarantee',
        arrival_rule='per-user k*meanIA plus keyed bounded jitter +/-5% and keyed uniform stagger; future releases evaluator-only',
        v7_horizon_contract='support-only planning envelope includes actual result bytes; not a guaranteed drain bound; retain censored lower bounds',
        v7_buffer_contract='finite workload capacity bounds using exact input and actual output maxima; not preallocated memory',
        v7_measurement_scope='one reference host, synthetic image content; no phone, frequency, GHz, per-task P95 or deployment claim')
    law['v7_model_sha256'] = canonical_hash(law)
    law['v6_law_sha256'] = canonical_hash(law)
    cfg = dict(model_contract_sha256=MODEL_SHA256, v6_version=law['v6_version'],
        v6_law_sha256=law['v6_law_sha256'], v7_model_version=VERSION,
        v7_model_sha256=law['v7_model_sha256'], delta_ms=1, decision_interval_ms=10,
        fixed_decision_latency_ms=4, fixed_late_validation_latency_ms=1,
        users=users, service='ideal_bucket', arrival_window_ms=arrival_window,
        simulation_cap_ms=cap, event_cap=cap*(users+3+16)+n*100,
        record_trace=bool(record_trace), public_model=law, jobs=jobs,
        local=dict(speed=float(LOCAL), host=1), buffers=copy.deepcopy(buffers),
        edges=[dict(speed=float(speed), Q_ms=50, P_ms=100,
            phase_ms=int(tagged_uniform(seed, 'v7-edge-phase', edge, 0)*100), host=1)
            for edge, speed in enumerate(EDGE)],
        network=dict(uplink_bytes_per_ms=1, uplink_step_ms=20,
            downlink_bytes_per_ms=12500, forward_bytes_per_ms=125000,
            reverse_bytes_per_ms=125000, fabric_propagation_ms=law['fabric_propagation_ms'],
            radio_propagation_ms=law['radio_propagation_ms'], feedback_ms=law['feedback_ms']),
        encoding={k:law[k] for k in ('descriptor_bytes','grant_bytes','command_receipt_ack_bytes','delivery_ack_bytes','progress_feedback_bytes')},
        reports=dict(cpu_ms=law['reports_cpu_ms'], period_ms=law['reports_period_ms'],
            base_bytes=law['reports_base_bytes'], bytes_per_id=law['reports_bytes_per_id']))
    cfg['network']['uplink_series'] = {str(user): LazyKeyedRadio(seed=seed, tag='v7-radio', ident=user,
        count=cap//20+1, values=[.2,.6,1], pi=[.2,.4,.4], persistence=.8,
        scale=scales[user], generator_source_sha256=generator_source_sha256, mode='variable')
        for user in range(users)}
    return cfg


def private_config_to_wire(config, *, generator_source_sha256):
    from simulator.v7_lazy_radio import serialize_private_config
    return serialize_private_config(config, generator_source_sha256=generator_source_sha256)


def private_config_from_wire(record, *, expected_generator_source_sha256):
    from simulator.v7_lazy_radio import restore_private_config
    return restore_private_config(record, expected_generator_source_sha256=expected_generator_source_sha256)
