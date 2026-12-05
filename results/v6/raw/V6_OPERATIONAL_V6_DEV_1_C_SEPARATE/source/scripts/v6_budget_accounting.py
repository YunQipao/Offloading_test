"""Pure V6 registry accounting; no experiment imports, legacy reads or execution.

Usage distinguishes measured CPU/steps from conservative crash/active/pending
reservations. These counters are independent of the immutable legacy ledger.
"""
import hashlib
import json
import math

COUNTER_NAMES = ('normal_evaluations', 'training_starts', 'training_environment_steps',
    'training_episodes', 'physical_evaluations', 'environment_reset_attempts',
    'environment_resets', 'environment_step_attempts', 'environment_steps',
    'physics_microticks', 'policy_invocations', 'policy_call_attempts',
    'successful_policy_calls', 'location_heads', 'complete_episodes',
    'truncated_episodes', 'gradient_steps', 'fits', 'checkpoint_writes',
    'offline_evaluation_episodes', 'branch_replays')
BAD_STATUSES = {'INVALID_EVIDENCE', 'BUDGET_CONTRACT_FAILED', 'UNRECONCILED_COUNTS'}


def canonical_hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'),
                                     allow_nan=False).encode()).hexdigest()


def _nonnegative(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        raise ValueError('invalid nonnegative '+name)
    return value


def _integer(value, name):
    if type(value) is not int or value < 0:
        raise ValueError('invalid integer '+name)
    return value


def training_configuration_payload(configuration):
    """Logical fitting config excludes launch seed/limits/derived identities.

    Exact launch approvals still include every actual seed and schedule. Three
    derived seed lists do not become three algorithm configurations. Schedule
    length remains a configuration field; full schedule is in launch identity.
    """
    if not isinstance(configuration, dict):
        raise ValueError('training_configuration must be an object')
    excluded = {'seed', 'training_seed', 'run_limits', 'run_id', 'config_sha256',
        'seed_schedule_sha256', 'training_configuration_id', 'initialization_id',
        'initialization_seed', 'initialization_namespace_id', 'initialization_namespace'}
    def project(value, path=()):
        if isinstance(value, dict):
            local_excluded = excluded | ({'seed_base', 'namespace_id'}
                if path in ((), ('lineage',), ('initialization',), ('seed_namespace',)) else set())
            result = {k: project(v, path+(k,)) for k, v in value.items()
                      if k not in local_excluded and k != 'environment_seeds'}
            if 'environment_seeds' in value:
                seeds = value['environment_seeds']
                if not isinstance(seeds, list) or not all(type(s) is int for s in seeds):
                    raise ValueError('malformed declared training environment schedule')
                result['environment_seed_count'] = len(seeds)
                result['environment_seed_rule'] = value.get('environment_seed_rule', 'public namespace base+episode_index')
            return result
        if isinstance(value, list):
            return [project(v, path) for v in value]
        return value
    return project(configuration)


def training_configuration_hash(configuration):
    return canonical_hash(training_configuration_payload(configuration))


def read_registry(path):
    if not path.exists():
        return []
    rows = []
    with path.open() as handle:
        for line_number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except Exception as error:
                raise ValueError('corrupt registry line '+str(line_number)) from error
            if not isinstance(row, dict) or not isinstance(row.get('run_id'), str):
                raise ValueError('invalid registry record')
            rows.append(row)
    return rows


def latest_records(rows):
    latest, immutable = {}, {}
    for row in rows:
        run_id = row['run_id']
        fixed = {key: row.get(key) for key in ('identity', 'kind', 'operation', 'seed',
            'config_hash', 'code_hash', 'training_configuration_id', 'reservation')}
        if run_id in immutable and fixed != immutable[run_id]:
            raise ValueError('immutable registry identity/reservation changed: '+run_id)
        immutable[run_id] = fixed
        latest[run_id] = row
    return latest


def validate_counters(contract):
    if not isinstance(contract, dict):
        raise ValueError('execution_contract must be an object')
    return {name: _integer(contract.get(name), name) for name in COUNTER_NAMES}


def _reconciliation(row, execution):
    receipt = execution.get('reconciliations', {}).get(row['run_id'])
    if receipt is None:
        return None
    if (not isinstance(receipt, dict) or receipt.get('approved') is not True
        or not receipt.get('reason') or receipt.get('record_sha256') != canonical_hash(row)):
        raise ValueError('invalid SHA-linked reconciliation: '+row['run_id'])
    return receipt


def account(rows, budget):
    latest = latest_records(rows)
    execution = budget.get('execution', {})
    usage = dict(cpu_seconds=0.0, gpu_seconds=0, ordinary_evaluations=0,
        training_configuration_ids=[], training_starts=0, training_environment_steps=0,
        training_episodes=0, measured_cpu_seconds=0.0, measured_target_cpu_seconds=0.0,
        measured_runner_cpu_seconds=0.0, administration_measured_cpu_seconds=0.0,
        cpu_upper_reservations_seconds=0.0, pending_administration_cpu_seconds=0.0,
        observed_training_environment_steps=0, training_steps_upper_reservation=0,
        registered_attempts=len(latest), physical_evaluations=0, physics_microticks=0,
        fits=0, gradient_steps=0, checkpoint_writes=0)
    blocks, active, configurations, unknown_steps, unknown_cpu, unknown_runner = [], [], set(), [], [], []
    admin_ids = set()
    administration = budget.get('administration', [])
    if not isinstance(administration, list):
        raise ValueError('administration must be a list of measured receipts')
    for receipt in administration:
        ident = receipt['id']
        if ident in admin_ids:
            raise ValueError('duplicate administration receipt')
        admin_ids.add(ident)
        cpu = _nonnegative(receipt.get('cpu_seconds'), 'administration CPU')
        if receipt.get('measurement') not in ('wait4', 'process_rusage', 'timed_project_administration'):
            raise ValueError('administration CPU needs explicit measurement scope')
        usage['administration_measured_cpu_seconds'] += cpu
    for pending in budget.get('pending_administration', []):
        ident = pending['id']
        if ident in admin_ids:
            raise ValueError('administration measured/pending overlap')
        admin_ids.add(ident)
        reserved = _nonnegative(pending['reserved_cpu_seconds'], 'pending administration reservation')
        usage['pending_administration_cpu_seconds'] += reserved
    for run_id, row in latest.items():
        reserve = row['reservation']
        normal = _integer(reserve['ordinary_evaluations'], 'reserved normal calls')
        starts = _integer(reserve['training_starts'], 'reserved starts')
        steps = _integer(reserve['training_environment_steps'], 'reserved training steps')
        if row.get('prelaunch_cancelled') is True:
            if (row.get('status') != 'PRELAUNCH_ABORTED' or row.get('popen_attempted') is not False
                or not row.get('counts_complete') or any(row.get('observed_counters', {}).values())):
                raise ValueError('unverified prelaunch cancellation')
            normal, starts, steps = 0, 0, 0
        cpu_reserve = _nonnegative(reserve['cpu_seconds'], 'reserved target CPU')
        runner_reserve = _nonnegative(reserve.get('runner_cpu_seconds', 0), 'reserved runner CPU')
        observed = row.get('observed_counters', {})
        for name, value in observed.items():
            if name in COUNTER_NAMES:
                _integer(value, name)
        usage['ordinary_evaluations'] += max(normal, observed.get('normal_evaluations', 0))
        usage['training_starts'] += max(starts, observed.get('training_starts', 0))
        if starts:
            ident = row.get('training_configuration_id')
            if not isinstance(ident, str) or not ident:
                raise ValueError('training attempt lacks configuration identity')
            configurations.add(ident)
        status = row['status']
        reconciliation = _reconciliation(row, execution)
        if status == 'STARTED' and (reconciliation is None or reconciliation.get('process_verified_stopped') is not True):
            active.append(run_id)
            blocks.append(dict(run_id=run_id, reason='unreconciled STARTED; inspect PID/host, never silent replay'))
        if status in BAD_STATUSES and reconciliation is None:
            blocks.append(dict(run_id=run_id, reason=status))
        cpu = row.get('resources', {}).get('cpu_seconds')
        runner_cpu = row.get('runner_cpu_seconds')
        if cpu is None:
            charge = cpu_reserve
            unknown_cpu.append(run_id)
            if status != 'STARTED' and reconciliation is None:
                blocks.append(dict(run_id=run_id, reason='unknown actual target CPU'))
            if reconciliation is not None and 'cpu_seconds_upper_bound' in reconciliation:
                charge = _nonnegative(reconciliation['cpu_seconds_upper_bound'], 'reconciled CPU bound')
                if charge > cpu_reserve:
                    raise ValueError('reconciliation CPU bound exceeds reservation; record explicit overrun instead')
            usage['cpu_upper_reservations_seconds'] += charge
        else:
            cpu = _nonnegative(cpu, 'measured target CPU')
            usage['measured_target_cpu_seconds'] += cpu
        if runner_cpu is None:
            usage['cpu_upper_reservations_seconds'] += runner_reserve
            if runner_reserve:
                unknown_runner.append(run_id)
                if status != 'STARTED' and reconciliation is None:
                    blocks.append(dict(run_id=run_id, reason='unknown actual parent CPU; retain hard-guard reservation'))
        else:
            usage['measured_runner_cpu_seconds'] += _nonnegative(runner_cpu, 'measured runner CPU')
            usage['cpu_upper_reservations_seconds'] += _nonnegative(
                row.get('runner_cpu_tail_upper_seconds', 0), 'bounded unmeasured parent publication tail')
        lower_steps = observed.get('training_environment_steps', 0)
        usage['observed_training_environment_steps'] += lower_steps
        if starts and not row.get('counts_complete', False):
            charge_steps = max(steps, lower_steps)
            unknown_steps.append(run_id)
            if reconciliation is None:
                blocks.append(dict(run_id=run_id, reason='unknown crash tail; declared max steps retained as UPPER RESERVATION'))
            elif 'training_steps_upper_bound' in reconciliation:
                charge_steps = _integer(reconciliation['training_steps_upper_bound'], 'reconciled step bound')
                if not lower_steps <= charge_steps <= max(steps, lower_steps):
                    raise ValueError('reconciled step bound does not contain observed lower count')
            usage['training_steps_upper_reservation'] += max(0, charge_steps-lower_steps)
            usage['training_environment_steps'] += charge_steps
        else:
            usage['training_environment_steps'] += lower_steps
        for source, dest in (('training_episodes', 'training_episodes'), ('physical_evaluations', 'physical_evaluations'),
            ('physics_microticks', 'physics_microticks'), ('fits', 'fits'), ('gradient_steps', 'gradient_steps'),
            ('checkpoint_writes', 'checkpoint_writes')):
            usage[dest] += observed.get(source, 0)
    usage['training_configuration_ids'] = sorted(configurations)
    usage['training_configurations'] = len(configurations)
    usage['measured_cpu_seconds'] = (usage['measured_target_cpu_seconds']+usage['measured_runner_cpu_seconds']
                                     +usage['administration_measured_cpu_seconds'])
    usage['cpu_seconds'] = (usage['measured_cpu_seconds']+usage['cpu_upper_reservations_seconds']
                            +usage['pending_administration_cpu_seconds'])
    usage['unknown_actual_cpu_run_ids'] = unknown_cpu
    usage['unknown_runner_cpu_run_ids'] = unknown_runner
    usage['unknown_training_step_tail_run_ids'] = unknown_steps
    usage['active_run_ids'] = active
    usage['blocking_records'] = blocks
    usage['accounting_scope'] = ('V6 waited target CPU + measured runner/administration scopes + explicitly labelled '
        'active/crash/pending upper reservations; unobserved provider/editor/startup scopes are not measured zero')
    return usage
