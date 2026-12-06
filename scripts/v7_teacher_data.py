"""SOURCE PROPOSAL: one public teacher parent, no CF/fit/training launches.

CLI is unconditionally held. Only a separately reviewed, metered runner may
call collect_one after verifying this source and its complete dependency seal.
No source proposal or boolean below grants execution authority.
"""
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path

GENERATOR_SHA = 'dcd9f9f312627738b878b6ceaaec173741d38ce96358e37b9cc03848cf9906a8'
SCHEMA = 'v7-public-teacher-parent-v1-proposal'
POOL_PATHS = {
    'MOBILENET': 'research/v7/train_validation_seed_pools.json',
    'GRAY': 'research/v7/train_validation_gray_amendment.json',
}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'),
                                    allow_nan=False).encode()).hexdigest()


def append(path, value):
    with path.open('a', encoding='utf-8') as stream:
        stream.write(json.dumps(value, sort_keys=True, allow_nan=False)+'\n')
        stream.flush(); os.fsync(stream.fileno())


def exclusive(path, value):
    # Link a fully fsynced exclusive temp into the final name atomically;
    # unlike replace(), link() cannot overwrite an earlier result.
    temporary = path.with_name('.'+path.name+'.tmp')
    with temporary.open('x', encoding='utf-8') as stream:
        json.dump(value, stream, sort_keys=True, allow_nan=False)
        stream.write('\n'); stream.flush(); os.fsync(stream.fileno())
    os.link(temporary, path)
    temporary.unlink()
    fd = os.open(path.parent, os.O_RDONLY)
    try: os.fsync(fd)
    finally: os.close(fd)


def rational(value):
    return dict(numerator=value.numerator, denominator=value.denominator)


@dataclass(frozen=True)
class Permit:
    launch_gate: bool = False
    exact_source_manifest: str = ''
    exact_spec_sha256: str = ''
    source_review_A: str = ''
    source_review_B: str = ''
    resource_receipt: str = ''
    runner_run_id: str = ''
    learning_related_steps_available: int = 0

    def require(self, spec):
        if not self.launch_gate: raise PermissionError('teacher collection held')
        if not all((self.exact_source_manifest, self.exact_spec_sha256,
                    self.source_review_A, self.source_review_B,
                    self.resource_receipt, self.runner_run_id)):
            raise PermissionError('external exact approval references missing')
        if (self.exact_spec_sha256 != digest(spec) or
            self.exact_source_manifest != spec['source_sha256'] or
            self.runner_run_id != spec['run_id']):
            raise PermissionError('exact source/spec/run mismatch')
        if (type(self.learning_related_steps_available) is not int or
            self.learning_related_steps_available < spec['max_learning_related_steps']):
            raise PermissionError('insufficient separately reserved step capacity')


def validate_spec(root, spec):
    if spec.get('launch_authorized') is not True: raise PermissionError('spec remains held')
    if (spec.get('phase'), spec.get('operation'), spec.get('clock')) != ('V7', 'teacher_data', 'FIXED_5MS'):
        raise ValueError('single V7 fixed-clock teacher operation required')
    if (spec.get('physical_episodes'), spec.get('ordinary_units'),
        spec.get('counterfactual_branches'), spec.get('training_starts')) != (1, 1, 0, 0):
        raise ValueError('one ordinary parent only; no CF or fit launch')
    if spec.get('teacher') != 'AVG_EFT/M0_COMMON': raise ValueError('frozen teacher only')
    if (spec.get('users'), spec.get('jobs_per_user')) != (20, 10): raise ValueError('frozen dimensions')
    if type(spec.get('max_learning_related_steps')) is not int or spec['max_learning_related_steps'] <= 0:
        raise ValueError('finite explicit interaction cap required')
    if spec.get('application') not in POOL_PATHS or spec.get('rho') not in (.2, .6, .9):
        raise ValueError('application/load')
    if type(spec.get('seed')) is not int or not isinstance(spec.get('run_id'), str) or not spec['run_id']:
        raise ValueError('explicit run identity and environment seed')
    if spec.get('split') not in ('training', 'validation'):
        raise ValueError('PUBLIC train/validation only, never confirmation')
    allowed_groups = {'training': ('fitting', 'heldout_signal'), 'validation': ('validation',)}
    if spec.get('parent_group') not in allowed_groups[spec['split']]: raise ValueError('parent grouping')
    if spec.get('generator_source_sha256') != GENERATOR_SHA: raise ValueError('frozen generator identity')
    inputs = spec['source_inputs']
    collector = spec.get('collector_source_path')
    if collector not in ('work/v7_learning_proposals/v7_teacher_data.py', 'scripts/v7_teacher_data.py'):
        raise ValueError('explicit collector source path')
    required = {collector, 'simulator/v7_application_workload.py',
        'simulator/v7_platform/stepping.py', 'simulator/v7_platform/public_bridge.py',
        'simulator/v7_platform/actor_only_baseline.py'}
    if not required <= set(inputs): raise ValueError('core source identities missing')
    if hashlib.sha256(Path(__file__).read_bytes()).hexdigest() != inputs[collector]:
        raise ValueError('invoked collector differs from sealed source')
    if digest(inputs) != spec['source_sha256']: raise ValueError('input seal identity')
    # Explicit reviewed input paths only; never discover/read confirmation trees.
    for relative, expected in inputs.items():
        path = Path(relative)
        if path.is_absolute() or '..' in path.parts or any('sealed' in p or 'reserved_confirmation' in p for p in path.parts):
            raise ValueError('unsafe/nonpublic source input')
        if hashlib.sha256((root/path).read_bytes()).hexdigest() != expected:
            raise ValueError('source/input content mismatch: '+relative)
    pool_path = POOL_PATHS[spec['application']]
    if pool_path not in inputs: raise ValueError('explicit public enrollment file must be sealed')
    pool = json.loads((root/pool_path).read_text())
    if not pool.get('status', '').startswith('PUBLIC_'): raise ValueError('nonpublic enrollment')
    matching = [entry for entry in pool[spec['split']]
                if (entry['application'], entry['rho'], entry['seed']) ==
                   (spec['application'], spec['rho'], spec['seed'])]
    if len(matching) != 1: raise ValueError('seed absent/duplicated in exact public split')
    # Root must freeze a global exclusion registry before granting the permit;
    # heldout_signal parents cannot also enter BC, PPO or residual fitting.
    enrollment_path = 'research/v7/shared_teacher_enrollment.json'
    if spec.get('global_enrollment_path') != enrollment_path or enrollment_path not in inputs:
        raise ValueError('explicit sealed global enrollment required')
    if spec.get('global_enrollment_sha256') != inputs[enrollment_path]:
        raise ValueError('enrollment hash mismatch')
    enrollment = json.loads((root/enrollment_path).read_text())
    if enrollment.get('status') != 'PUBLIC_FROZEN_SHARED_TEACHER_ENROLLMENT':
        raise ValueError('global enrollment not frozen')
    selected = [r for r in enrollment['parents'] if r['run_id'] == spec['run_id']]
    if len(selected) != 1 or any(selected[0][k] != spec[k] for k in
            ('application', 'rho', 'seed', 'split', 'parent_group')):
        raise ValueError('parent not enrolled in exact global group')


class PublicTeacherRecorder:
    """Actor gets public only; all provenance/rewards remain evaluator-side."""
    def __init__(self, output, teacher):
        self.output, self.teacher, self.ordinal = output, teacher, 0
        self.location_actions = self.upload_heads = self.nonNone_uploads = 0

    def __call__(self, public):
        from simulator.v7_platform.public_bridge import detached
        from simulator.v7_public_api import validate_action
        snapshot = detached(public)
        action = self.teacher(detached(public))
        # Independent validation against the pre-actor detached public mask.
        action = validate_action(snapshot, action)
        self.ordinal += 1
        self.location_actions += len(action['assignments'])
        self.upload_heads += 1
        self.nonNone_uploads += int(action['uplink_job_id'] is not None)
        append(self.output/'public_stream.jsonl', dict(schema=SCHEMA,
            invocation_ordinal=self.ordinal, public=snapshot, teacher_action=action,
            public_sha256=digest(snapshot), action_sha256=digest(action)))
        return action


def collect_one(*, root, spec, output, permit):
    """Runner-only source proposal. Exactly one registered physical parent.

    No clone hook is invoked or exposed. Safe evaluator boundaries are logged
    before advance for later separately reviewed online CF collection; full
    private state is deliberately not serialized in this public data artifact.
    """
    root, output = Path(root).resolve(), Path(output)
    permit.require(spec); validate_spec(root, spec)
    output.mkdir(parents=True, exist_ok=False)
    for name in ('public_stream.jsonl', 'transitions.jsonl', 'registration_progress.jsonl'):
        with (output/name).open('x') as stream:
            stream.flush(); os.fsync(stream.fileno())
    exclusive(output/'provenance.json', dict(schema=SCHEMA, run_id=spec['run_id'],
        parent_world_id=spec['run_id']+'/parent', application=spec['application'],
        rho=spec['rho'], environment_seed=spec['seed'], split=spec['split'],
        parent_group=spec['parent_group'], teacher=spec['teacher'], clock=spec['clock'],
        source_sha256=spec['source_sha256'], generator_source_sha256=GENERATOR_SHA,
        global_enrollment_sha256=spec['global_enrollment_sha256'],
        dataset_role='public trajectory and causal teacher actions; no action-value labels',
        grouping='all rows/variants/branches of this parent remain in one split',
        actor_inputs='public_stream.public only; no provenance, reward, config, seed or counters'))
    append(output/'registration_progress.jsonl', dict(event='REGISTER', kind='ordinary',
        id=spec['run_id']+'/parent', ordinary_units=1, counterfactual_branches=0))
    fd=os.open(output, os.O_RDONLY)
    try: os.fsync(fd)
    finally: os.close(fd)
    episode = recorder = None
    reward_total = Fraction()
    advances = attempts = no_action = 0
    status, error = 'FAILED', None
    try:
        from simulator.v7_application_workload import build_application
        from simulator.v7_platform.stepping import JointEpisode
        from simulator.v7_platform.actor_only_baseline import ActorOnlyBaseline
        config = build_application(spec['seed'], spec['application'], spec['rho'], 20, 10,
            record_trace=False, generator_source_sha256=GENERATOR_SHA)
        if config['public_model']['v6_cost_regime'] != 'FIXED_5MS': raise ValueError('physical clock mismatch')
        episode = JointEpisode(config)
        recorder = PublicTeacherRecorder(output, ActorOnlyBaseline('AVG_EFT', 'M0_COMMON'))
        while not (episode._env.terminated or episode._env.truncated):
            if attempts >= spec['max_learning_related_steps']: raise RuntimeError('learning-related step cap reached')
            env = episode._env
            boundary = bool(env.started and env.boundary_finalized and
                env.pending_action is None and env.t % env.cfg['decision_interval_ms'] == 0 and
                env.public_policy_guard.policy is None)
            # Boundary marker is trainer-only, not a saved state or clone permission.
            append(output/'registration_progress.jsonl', dict(event='ADVANCE_REGISTER',
                ordinal=advances+1, prior_learning_related_steps=advances,
                evaluator_clone_boundary=boundary, clones_created=0))
            attempts += 1  # charge attempted interaction, even if advance fails mid-tick
            before = recorder.ordinal
            reward, done, truncated, info = episode.step(recorder)
            advances += 1; reward_total += reward
            no_action += int(recorder.ordinal == before)
            append(output/'transitions.jsonl', dict(advance_ordinal=advances,
                first_invocation_ordinal=before+1 if recorder.ordinal > before else None,
                last_invocation_ordinal=recorder.ordinal if recorder.ordinal > before else None,
                elapsed_ms=info['elapsed_ms'], reward=rational(reward),
                terminated=done, truncated=truncated, no_actor_invocation=recorder.ordinal == before,
                learning_related_steps=1))
            append(output/'registration_progress.jsonl', dict(event='ADVANCE_COMPLETE',
                learning_related_steps=advances, location_actions=recorder.location_actions,
                upload_heads=recorder.upload_heads, upload_proposals=recorder.nonNone_uploads,
                no_action_advances=no_action))
        if not episode._env.terminated: raise RuntimeError('unfinished/censored parent; no complete dataset claim')
        if len(episode._env.jobs) != 200: raise AssertionError('all-required job count')
        if reward_total != -Fraction(episode._env.holding, 200): raise AssertionError('full holding/reward identity')
        if episode.counts['advances'] != advances or episode.counts['noop_advances'] != no_action:
            raise AssertionError('step accounting disagreement')
        if (episode.counts['location_choices'], episode.counts['upload_heads'], episode.counts['upload_choices']) != (recorder.location_actions, recorder.upload_heads, recorder.nonNone_uploads):
            raise AssertionError('action accounting disagreement')
        status = 'COMPLETE'
    except BaseException as exc:
        error = dict(type=type(exc).__name__, message=str(exc))
        raise
    finally:
        env = episode._env if episode is not None else None
        complete = bool(env is not None and env.terminated)
        # Failed in-flight advance can have partial physical propagation beyond
        # completed-step records; never report it as zero or silently drop it.
        incomplete_advance = bool(attempts != advances or
            (env is not None and env.environment_steps != advances))
        counts = dict(environment_steps=advances, learning_related_steps=attempts,
            attempted_environment_interactions=attempts,
            location_actions=recorder.location_actions if recorder else 0,
            upload_heads=recorder.upload_heads if recorder else 0,
            upload_proposals=recorder.nonNone_uploads if recorder else 0,
            no_action_advances=no_action, training_starts=0, counterfactual_branches=0)
        result=dict(schema=SCHEMA, status=status, error=error, **counts,
            exact_reward_sum=rational(reward_total), completed_parent_episode=status == 'COMPLETE',
            physical_terminated=complete, incomplete_advance_accounting=incomplete_advance,
            required_jobs=len(env.jobs) if env else None,
            unfinished_job_ids=[jid for jid,j in env.jobs.items() if j['usable_ms'] is None] if env else None,
            mean_flow_ms=float(env.holding/200) if status == 'COMPLETE' else None,
            holding_job_ms=env.holding if env else None,
            limitation='No CF clone, counterfactual labels, BC transform, fit, training or readiness certified')
        exclusive(output/'result.json', result)
        append(output/'registration_progress.jsonl', dict(event='FINAL', status=status,
            learning_related_steps=attempts, incomplete_advance_accounting=incomplete_advance))
    return result


if __name__ == '__main__':
    raise SystemExit('HELD SOURCE PROPOSAL: external exact reviewed metered runner only')
