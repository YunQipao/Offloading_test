"""PROPOSED source only. Full explicit application public-law bridge.

Enumeration transcribed from existing GRAY cost recipe public_model and actual
application builder source; no private-config reconstruction or prefix matching.
"""
import hashlib
import json

PUBLIC_LAW_FIELDS = frozenset('''arrival_rule arrival_slots arrival_window_ms buffers
command_receipt_ack_bytes counter_quantum_ms decision_interval_ms declared_controller_cost_regime
delivery_ack_bytes delta_ms descriptor_bytes downlink_bytes_per_ms edge_P_ms edge_Q_ms
edge_speed edges fabric_propagation_ms feedback_ms finite_path_mean_caveat
fixed_reference_stage_budgets_ms forward_bytes_per_ms grant_bytes host_pi host_values
initialization jobs_per_user local_host local_speed mark_input_bytes mark_probabilities
mark_result_bytes mark_work_ms model_contract_sha256 persistence phase_probabilities
phase_support_ms progress_encoding progress_feedback_bytes radio_factors radio_mean_factor
radio_pi radio_propagation_ms reports_base_bytes reports_bytes_per_id reports_cpu_ms
reports_period_ms required_jobs reverse_bytes_per_ms simulation_cap_ms state_duration_ms
uplink_scale_bytes_per_ms users v6_cost_regime v6_cpu_mode v6_law_sha256 v6_radio_mode
v6_version v7_application v7_buffer_contract v7_exact_mark_weight_rule v7_horizon_contract
v7_mean_interarrival_ms v7_mean_local_service_ms v7_measurement_runs v7_measurement_scope
v7_model_sha256 v7_model_version v7_nominal_local_rho v7_radio_contract
v7_reference_batch_calls v7_reference_batch_cpu_ns v7_reference_host_multiplier
v7_scaling_contract v7_scaling_provenance v7_task_contract v7_work_unit version
work_multipliers work_probabilities'''.split())
PROTOCOL = PUBLIC_LAW_FIELDS  # compatibility for source-only fixture enumeration

def detached(x):
    return json.loads(json.dumps(x, allow_nan=False))

def _hash(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def validate_law(law):
    if set(law) != PUBLIC_LAW_FIELDS:
        raise ValueError('unknown/missing static public law fields')
    if law['v7_model_version'] != 'v7-application-referencehost-pairedmarks-v1':
        raise ValueError('application law only')
    content = {k:v for k,v in law.items() if k != 'v6_law_sha256'}
    if _hash(content) != law['v6_law_sha256']: raise ValueError('public law identity')
    core = {k:v for k,v in content.items() if k != 'v7_model_sha256'}
    if _hash(core) != law['v7_model_sha256']: raise ValueError('model law identity')

def public_view(observation):
    from simulator.v7_public_api import build_view
    view = build_view(observation)  # recursive hidden-key/non-wire rejection
    law = detached(observation['public_model'])
    validate_law(law)
    view['public_model'] = law  # exact identities, no projection pretending original hash
    return view

def as_legacy_observation(view):
    """Explicit V7->V5 wire adapter, without evaluator config or fake versions."""
    from simulator.v7_public_api import OBS_SCHEMA, FIELDS
    if view.get('schema') != OBS_SCHEMA: raise ValueError('V7 public view required')
    validate_law(view['public_model'])
    raw = dict(schema='v5-observation-v1',time_ms=view['time_ms'],
        public_model=view['public_model'],gateway_queues=view['gateway_queues'],
        previous_decision_delay_ms=view['previous_decision_delay_ms'])
    for name in FIELDS: raw[name] = view[name]  # fixed imported positive record names
    return detached(raw)
