"""One-call V6 correctness/profile helper; import has no target execution.

Root's separately reviewed entry/runner owns allocation, limits and ledger.
execute never runs both implementations, retries, trains or opens test payloads.
"""
import cProfile
import hashlib
import json
from pathlib import Path
import pstats
from fractions import Fraction as F
from simulator.v5_kernel import Kernel, plain, rational
from simulator.v5_workload import build_main as build_v5_main
from simulator.v6_workload import build_fixture
from simulator.v6_env import V6Env
from baselines.v5_controls import BC1Controller

PROFILE_DEVELOPMENT_SEED = 3819525115838345977


def _canonical(value):
    """Exact rational private-state projection for cross-call comparison."""
    if isinstance(value, F):
        return {'fraction_numerator': value.numerator, 'fraction_denominator': value.denominator}
    if isinstance(value, dict):
        return {str(k): _canonical(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(v) for v in value]
    if isinstance(value, (set, frozenset)):
        return [_canonical(v) for v in sorted(value)]
    return value


def _wire(value):
    return json.dumps(_canonical(value), sort_keys=True, separators=(',', ':'), allow_nan=False)


def _write_json(path, value):
    # An existing raw filename is never silently replaced.
    with path.open('x') as handle:
        handle.write(json.dumps(plain(value), sort_keys=True, indent=2, allow_nan=False)+'\n')


class ScriptedCausalPolicy:
    """Pure delivered-history script, identical for LEGACY and STEPPER.

    user0->edge1, user1->local, user2->edge2; all delivered unbound jobs bind in
    (release,id) order. Only already ACK-eligible uploads compete; oldest wins.
    No timeline, evaluator, realized rate, work, phase, owner or seed is read.
    """
    def __init__(self):
        self.actions = []
        self.observation_hashes = []
        self.invocations = 0
        self.location_heads = 0

    def __call__(self, observation):
        descriptors = {r['id']: r for r in observation['descriptors']}
        commands = {r['job_id']: r for r in observation['commands']}
        status = {r['job_id']: r for r in observation['gateway_job_status']}
        progress = {r['job_id']: r for r in observation['progress']}
        unbound = sorted((jid for jid in descriptors if jid not in commands),
                         key=lambda jid: (descriptors[jid]['release_ms'], jid))
        assignments = [dict(job_id=jid, destination=(1, 0, 2)[descriptors[jid]['user']]) for jid in unbound]
        eligible = []
        for jid, command in commands.items():
            if command['destination'] == 0 or command.get('ack_received_ms') is None:
                continue
            gateway = status.get(jid, {})
            if any(gateway.get(field) is not None for field in
                   ('upload_received_ms', 'forward_serialized_ms', 'result_received_ms',
                    'result_serialized_ms', 'usable_ack_received_ms')):
                continue
            if progress.get(jid, {}).get('uploaded_bytes', 0) >= descriptors[jid]['input_bytes']:
                continue
            eligible.append(jid)
        eligible.sort(key=lambda jid: (descriptors[jid]['release_ms'], jid))
        action = dict(assignments=assignments, uplink_job_id=eligible[0] if eligible else None)
        self.invocations += 1
        self.location_heads += len(assignments)
        self.actions.append(dict(time_ms=observation['time_ms'], action=action))
        self.observation_hashes.append(hashlib.sha256(_wire(observation).encode()).hexdigest())
        return action


def _projection(kernel, result, policy):
    # Retrospective evidence only: never enters ScriptedCausalPolicy.
    decisions = [{name: row[name] for name in
        ('start_ms', 'apply_ms', 'applied_delay_ms', 'initial_rounded_delay_ms',
         'late_rounded_delay_ms', 'late_validation_ms', 'proposed_action', 'validated_action')
        if name in row} for row in result['decisions']]
    names = ('status', 'end_ms', 'required_jobs', 'holding_job_ms', 'mean_flow_ms',
        'restricted_mean_lower_bound_ms', 'per_job', 'workers', 'report_snapshots',
        'bytes_created', 'bytes_serialized', 'resource_airtime_ms', 'trace',
        'public_opportunities', 'skipped_public_opportunities', 'fixed_reference_stage_budgets_ms')
    state_names = ('jobs', 'workers', 'messages', 'queues', 'events', 'finalize',
        'reservations', 'active_payload', 'progress', 'gateway_status', 'command_status',
        'descriptors', 'latest_reports', 'serial', 'event_count', 'holding')
    pending = kernel.pending_action
    return _canonical(dict(schema='v6-legacy-stepper-projection-v1',
        result={name: result[name] for name in names}, decisions=decisions,
        final_physical_state={name: getattr(kernel, name) for name in state_names},
        pending_action=(None if pending is None else dict(ready_ms=pending['ready_ms'],
            action=pending['action'], prepared=pending['prepared'])),
        policy_actions=policy.actions, public_observation_sha256=policy.observation_hashes,
        excludes=['real wall/CPU timing', 'implementation-specific invocation/commit/reset/step metadata'] ))


def _qualitative_checks(kernel, result, fixture, implementation, reward_total):
    rows = result['per_job']
    assert len(rows) == 3 and {row['job_id'] for row in rows} == {0, 1, 2}
    assert result['end_ms'] >= kernel.cfg['arrival_window_ms']
    assert sum(row['flow_ms'] for row in rows) == result['holding_job_ms']
    assert all(row['destination'] == (1, 0, 2)[row['user']] for row in rows)
    assert result['trace'], 'full event trace required for cross-call comparison'
    assert result['report_snapshots'], 'paid report snapshots required'
    for job in kernel.jobs.values():
        destination = job['destination']
        speed = rational(kernel.cfg['local']['speed'] if destination == 0 else kernel.cfg['edges'][destination-1]['speed'])
        assert rational(job['actual_work_ms']) == job['work_remaining']+speed*job['consumed_cpu']
        if job['cpu_start_ms'] is not None:
            ready = job['local_ready_ms'] if destination == 0 else job['edge_ready_ms']
            assert ready is not None and job['cpu_start_ms'] >= ready
        if job['usable_ms'] is not None:
            assert job['cpu_complete_ms'] is not None and job['usable_ms'] >= job['cpu_complete_ms']
    for report in result['report_snapshots']:
        assert report['generation_ms'] <= report['snapshot_ms'] <= result['end_ms']
        assert report['encoded_bytes'] >= kernel.cfg['reports']['base_bytes']
    assert any(event['event'] == 'message_delivered' and event['kind'] == 'command_ack'
               for event in result['trace'])
    assert any(event['event'] == 'network_slot' and event['resource'] == 'uplink'
               for event in result['trace'])
    if fixture == 'censored':
        assert result['status'] == 'CENSORED'
        assert result['mean_flow_ms'] is None
        assert any(row['usable_ms'] is None for row in rows)
        assert result['restricted_mean_lower_bound_ms'] is not None
    else:
        assert result['status'] == 'COMPLETE'
        assert all(row['usable_ms'] is not None for row in rows)
        assert result['mean_flow_ms'] == result['holding_job_ms']/3
    if fixture == 'stall':
        assert any(event['event'] == 'cpu_slot' and event['worker'] == ['edge', 1]
                   and event['host'] == 0 and event['consumed_ms'] == 0 for event in result['trace'])
        # No payload is created/served while the full uplink rate is zero.
        assert all(event['airtime_ms'] == 0 for event in result['trace']
                   if event['event'] == 'network_slot' and event['resource'] == 'uplink'
                   and 5 <= event['time_ms'] < 15)
    if implementation == 'STEPPER':
        assert abs(reward_total+result['holding_job_ms']/3) <= 1e-9
        assert kernel.terminated == (result['status'] == 'COMPLETE')
        assert kernel.truncated == (result['status'] == 'CENSORED')
        assert kernel.physical_ticks == result['end_ms']//kernel.d
        # Endpoint pending actions cannot be counted as committed afterwards.
        assert all(not row.get('committed') or row['committed_ms'] < result['end_ms']
                   for row in result['decisions'])
    return dict(holding_identity=True, all_required_jobs_retained=True,
        CPU_work_conservation=True, readiness_order=True, paid_reports_and_ACKs=True,
        expected_status='CENSORED' if fixture == 'censored' else 'COMPLETE',
        reward_identity_checked=implementation == 'STEPPER',
        numeric_endpoint_expectations='not guessed; paired projections and future hand review are separate')


def _category(filename, function):
    name = filename.replace('\\', '/')
    if '/copy.py' in name or function in ('deepcopy', '_deepcopy_dict', '_deepcopy_list', '_deepcopy_tuple'):
        return 'copy'
    if '/json/' in name or function in ('dumps', 'loads'):
        return 'JSON_and_wire_conversion'
    if 'v5_kernel.py' in name:
        if function in ('observation', 'plain'):
            return 'snapshot_projection'
        if function in ('_validate', '_prepare'):
            return 'schema_and_late_validation'
        if function == '_invoke':
            return 'controller_timing_driver_exclusive'
        return 'physical_kernel_exclusive'
    if 'v5_controls.py' in name:
        if function == 'calendar_for_plan':
            return 'forecast_prefix_and_clone_control'
        if function == 'score':
            return 'candidate_score_cache_exclusive'
        return 'search_and_public_forecast_setup'
    if 'v5_forecast.py' in name:
        if function in ('clone_for_plan', '_construct', 'causal_key_value'):
            return 'forecast_construction_and_clone_exclusive'
        if function == 'explicit':
            return 'forecast_explicit_branch_exclusive'
        if function == 'drain':
            return 'forecast_fluid_terminal_exclusive'
        if function == 'retained_size':
            return 'retained_history_size_accounting'
        return 'forecast_arithmetic_and_event_helpers'
    return 'other_and_builtins'


def _profile_summary(profiler):
    rows, totals = [], {}
    stats = pstats.Stats(profiler)
    for (filename, line, function), (primitive, calls, exclusive, cumulative, callers) in sorted(stats.stats.items()):
        category = _category(filename, function)
        totals[category] = totals.get(category, 0.0)+exclusive
        rows.append(dict(filename=filename, line=line, function=function, primitive_calls=primitive,
            calls=calls, exclusive_seconds=exclusive, cumulative_seconds=cumulative, category=category))
    return dict(schema='v6-profile-exclusive-v1', category_exclusive_seconds=totals,
        summed_exclusive_seconds=sum(totals.values()), functions=rows,
        nesting_caveat='ONLY exclusive self times are summed; cumulative times overlap and are never added',
        allocation_caveat='copy/JSON/builtin categories span all callers; not a causal per-call allocation',
        clock_caveat='profiled fixed4+1ms contract, not actual-cost latency or a practical speedup')


def _failure_prefix(kernel):
    if kernel is None:
        return None
    return plain(dict(time_ms=kernel.t, holding_job_ms=kernel.holding,
        physical_entry_count=kernel.physical_entry_count,
        mean_flow_ms=None, restricted_mean_lower_bound_ms=None,
        caveat='failure can occur inside unfinished slot; no certified mean/lower-bound imputation',
        jobs=[dict(job_id=jid, state=j['owner'], usable_ms=j['usable_ms'], destination=j['destination'])
              for jid, j in sorted(kernel.jobs.items())], decisions=kernel.decisions))


def execute(operation, payload, seed, output_dir, progress_callback=None):
    """One charged ordinary attempt; return evidence/counters even on failure.

    correctness: payload fixture=path|stall|censored, implementation=LEGACY|STEPPER
    profile: the one declared seen V5 development seed; fixed4+1 only.
    progress_callback receives a COPY of actual cumulative counter dictionary.
    No callback is passed to the causal script or used to choose its actions.
    """
    counters = dict(ordinary_evaluations=1, physical_evaluations=0,
        environment_steps=0, environment_steps_completed=0, environment_resets=0, internal_physical_ticks=0,
        controller_invocations=0, location_heads=0, branch_replays=0,
        training_starts=0, gradient_updates=0, checkpoint_evaluations=0)
    out = dict(schema='v6-check-one-call-v1', operation=operation, status='FAILED',
               counters=counters, evidence={}, artifacts={})
    kernel, env, policy, profiler, result = None, None, None, None, None
    reward_total = 0.0
    directory = Path(output_dir)

    def notify():
        if progress_callback is not None:
            progress_callback(dict(counters))

    def sync():
        active = kernel if kernel is not None else (None if env is None else env.kernel)
        counters['physical_evaluations'] = 0 if active is None else active.physical_entry_count
        if env is not None:
            counters['environment_resets'] = env.reset_count
            counters['environment_steps_completed'] = 0 if active is None else active.environment_steps
            counters['internal_physical_ticks'] = 0 if active is None else active.physical_ticks
        elif active is not None:
            counters['internal_physical_ticks'] = active.t//active.d
        if policy is not None:
            counters['controller_invocations'] = (policy.invocations if isinstance(policy, ScriptedCausalPolicy)
                                                   else len(active.decisions) if active is not None else 0)
            counters['location_heads'] = (policy.location_heads if isinstance(policy, ScriptedCausalPolicy)
                else sum(len(r['proposed_action']['assignments']) for r in active.decisions) if active is not None else 0)

    try:
        if operation not in ('correctness', 'profile') or not isinstance(payload, dict) or type(seed) is not int:
            raise ValueError('invalid check operation/payload/seed')
        directory.mkdir(parents=True, exist_ok=True)
        notify()
        if operation == 'correctness':
            fixture, implementation = payload.get('fixture'), payload.get('implementation')
            if fixture not in ('path', 'stall', 'censored') or implementation not in ('LEGACY', 'STEPPER'):
                raise ValueError('exactly one supported fixture/implementation required')
            model = build_fixture(fixture, cost_regime='FIXED_5MS')
            _write_json(directory/'physical_config.json', model)
            policy = ScriptedCausalPolicy()
            if implementation == 'LEGACY':
                kernel = Kernel(model, seed)
                result = kernel.run(policy)  # exactly one entered legacy physical evaluation
            else:
                env = V6Env(model)
                env.reset(seed, options={'return_observation': False})  # exactly one physical entry/reset
                kernel = env.kernel
                sync()
                notify()
                while not (kernel.terminated or kernel.truncated):
                    counters['environment_steps'] += 1
                    unused, reward, terminated, truncated, info = env.step(policy, return_observation=False)
                    reward_total += reward
                    sync()
                    notify()
                result = env.episode_result()  # summary only, never a second run
            sync()
            _write_json(directory/'correctness_result.json', result)
            out['artifacts']['raw_result'] = 'correctness_result.json'
            projection = _projection(kernel, result, policy)
            wire = _wire(projection)
            with (directory/'correctness_projection.json').open('x') as handle:
                handle.write(wire+'\n')
            out['artifacts']['canonical_projection'] = 'correctness_projection.json'
            out['evidence'].update(fixture=fixture, implementation=implementation,
                projection_sha256=hashlib.sha256(wire.encode()).hexdigest(),
                comparison_scope='one implementation only; Root compares separate paid calls',
                trainer_reward_total=reward_total if implementation == 'STEPPER' else None)
            out['evidence']['checks'] = _qualitative_checks(kernel, result, fixture, implementation, reward_total)
        else:
            if seed != PROFILE_DEVELOPMENT_SEED:
                raise ValueError('profile restricted to the declared already-seen V5 development seed')
            if any(key in payload and payload[key] != value for key, value in
                   (('policy', 'MATURE_CALENDAR'), ('cost_regime', 'FIXED_5MS'), ('service', 'ideal_bucket'))):
                raise ValueError('profile policy/clock/service immutable')
            model = build_v5_main(seed, service='ideal_bucket')
            model.update(fixed_decision_latency_ms=4, fixed_late_validation_latency_ms=1, record_trace=True)
            model['public_model'].update(declared_controller_cost_regime='COMMON_FIXED_5MS',
                                         fixed_reference_stage_budgets_ms=[4, 1])
            _write_json(directory/'physical_config.json', model)
            kernel = Kernel(model, seed)
            policy = BC1Controller('MATURE_CALENDAR', 'ideal_bucket')
            profiler = cProfile.Profile()
            profile_path = directory/'profile.pstats'
            if profile_path.exists():
                raise FileExistsError('profile artifact already exists')
            try:
                result = profiler.runcall(kernel.run, policy)  # sole profiled physical evaluation
            finally:
                profiler.dump_stats(str(profile_path))
                out['artifacts']['pstats'] = 'profile.pstats'
                _write_json(directory/'profile_exclusive.json', _profile_summary(profiler))
                out['artifacts']['exclusive_summary'] = 'profile_exclusive.json'
            _write_json(directory/'profile_result.json', result)
            out['artifacts']['raw_result'] = 'profile_result.json'
            out['evidence'].update(policy='MATURE_CALENDAR', seed_scope='seen development only',
                cost_regime='FIXED_5MS', controller=policy.evidence(),
                claim='one instrumented cost diagnostic only; no rescue/comparative speedup',
                full_trace=True, physical_status=result['status'])
            if result['status'] != 'COMPLETE':
                raise RuntimeError('profile physical workload did not complete')
        out['status'] = 'SUCCEEDED'
    except Exception as error:
        out['failure'] = type(error).__name__+': '+str(error)
        out['partial_prefix'] = _failure_prefix(kernel if kernel is not None else (None if env is None else env.kernel))
    finally:
        sync()
        out['execution_contract'] = dict(ordinary_evaluations=counters['ordinary_evaluations'],
            physical_evaluation_count=counters['physical_evaluations'],
            physical_evaluations=([dict(seed=seed, purpose=operation,
                policy=('SCRIPTED_CAUSAL_FIXTURE' if operation == 'correctness' else 'MATURE_CALENDAR'))]
                if counters['physical_evaluations'] else []),
            environment_reset_count=counters['environment_resets'], environment_steps=counters['environment_steps'],
            internal_physical_ticks=counters['internal_physical_ticks'],
            controller_invocations=counters['controller_invocations'], location_heads=counters['location_heads'],
            branch_replays=0, training_starts=0, gradient_updates=0, checkpoint_evaluations=0)
        # Counts alias is explicit for integration; both contain the same actual
        # values, not separate charges. Whole process CPU remains runner-owned.
        out['counts'] = dict(counters)
        try:
            notify()
        except Exception as callback_error:
            out['status'] = 'FAILED'
            out['progress_failure'] = type(callback_error).__name__+': '+str(callback_error)
        if directory.exists():
            try:
                out['artifacts']['helper_result'] = 'check_result.json'
                _write_json(directory/'check_result.json', out)
            except Exception as write_error:
                out['status'] = 'FAILED'
                out['artifact_failure'] = type(write_error).__name__+': '+str(write_error)
    return out
