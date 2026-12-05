#!/usr/bin/env python3
"""Single gated V6 operation; the outer runner owns approvals and resources.

No import-time target work. Inputs are immutable hash-verified snapshot files.
This dispatcher never retries, chooses a best checkpoint, or starts a hidden
test. Failed starts and partial physical prefixes remain durable evidence.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import importlib
import json
import math
import os
from pathlib import Path
import random
import shutil
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
SCHEMA = 'v6-single-operation-v1'
REGIMES = {'A': ('smooth', 'constant'), 'B': ('smooth', 'variable'),
           'C': ('ideal_bucket', 'constant'), 'D': ('ideal_bucket', 'variable')}


def digest(path):
    value = hashlib.sha256()
    with Path(path).open('rb') as handle:
        for block in iter(lambda: handle.read(1048576), b''):
            value.update(block)
    return value.hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def durable_new(path, value):
    """Exclusive evidence publication; no overwrite/replay of earlier output."""
    path = Path(path)
    with path.open('xb') as handle:
        handle.write(canonical(value) + b'\n')
        handle.flush()
        os.fsync(handle.fileno())


def verified_inputs(path):
    manifest = json.loads(Path(path).read_text())
    if not isinstance(manifest, dict):
        raise ValueError('inputs must map logical names to snapshot records')
    result = {}
    for name, record in manifest.items():
        file = Path(record['path'])
        if not file.is_absolute() or not file.is_file() or digest(file) != record['sha256']:
            raise ValueError('immutable input hash/path mismatch: ' + name)
        result[name] = dict(record, path=str(file))
    return result


class Journal:
    def __init__(self, path, contract):
        self.path, self.contract, self.sequence = Path(path), contract, 0
        self.started_wall, self.started_cpu = time.perf_counter(), time.process_time()
        self.last_counters = {key:value for key,value in contract.items() if type(value) is int}
        # A previous progress file is a started launch requiring outer inspection.
        self.handle = self.path.open('x', encoding='utf-8')

    def emit(self, event, **fields):
        # Launch totals never reset at episode boundaries. Only explicitly
        # labelled episode_step fields are local to an episode.
        for key, previous in self.last_counters.items():
            current = self.contract[key]
            if type(current) is not int or current < previous:
                raise ValueError('cumulative execution counter regressed: '+key)
            self.last_counters[key] = current
        self.sequence += 1
        row = dict(schema=SCHEMA, sequence=self.sequence, event=event,
            wall_seconds=time.perf_counter()-self.started_wall,
            process_cpu_seconds=time.process_time()-self.started_cpu,
            execution_contract=dict(self.contract), **fields)
        self.handle.write(canonical(row).decode() + '\n')
        self.handle.flush()
        os.fsync(self.handle.fileno())


def initial_contract():
    return dict(normal_evaluations=0, training_starts=0, training_environment_steps=0,
        training_episodes=0, physical_evaluations=0, environment_reset_attempts=0,
        environment_resets=0, environment_step_attempts=0, environment_steps=0,
        physics_microticks=0, policy_invocations=0, policy_call_attempts=0,
        successful_policy_calls=0, location_heads=0,
        complete_episodes=0, truncated_episodes=0, gradient_steps=0,
        fits=0, checkpoint_writes=0, offline_evaluation_episodes=0, branch_replays=0)


class CountedFactory:
    """The ONLY V6Env construction site; successful work and failed tails count.

    PPO expects seconds whereas the physical environment reports objective ms.
    The adapter also supplies exact info aliases; it never calls the policy or
    reveals evaluator fields to it. Its raw environment is trainer-side only.
    """
    def __init__(self, cfg, contract, journal):
        self.cfg, self.contract, self.journal = cfg, contract, journal
        self.instances = []
        self.training_schedule = {}

    def episode_metadata(self, seed):
        if self.cfg['operation'] in {'train_ppo', 'probe_ppo'}:
            if seed not in self.training_schedule:
                raise ValueError('episode seed absent from validated public training schedule')
            return self.training_schedule[seed]
        return dict(regime=self.cfg['payload']['regime'])

    def make(self):
        from simulator.v6_env import V6Env
        env = CountedEnv(V6Env(), self)
        self.instances.append(env)
        return env

    def model(self, seed):
        from simulator.v6_workload import build_main
        payload = self.cfg['payload']
        cpu, radio = REGIMES[self.episode_metadata(seed)['regime']]
        return build_main(seed, cpu_mode=cpu, radio_mode=radio,
            cost_regime=payload['mode'], simulation_cap_ms=payload.get('simulation_cap_ms', 60000),
            record_trace=payload.get('record_trace', False))


class CountedEnv:
    def __init__(self, raw, factory):
        self.raw, self.factory = raw, factory
        self.seed = None
        self.episode_steps = 0
        self._seen_ticks = self._seen_calls = self._seen_heads = 0
        self._counted_physical = False
        self._tracked_kernel = None
        self.last_outcome = None
        self.last_policy = None

    def _sync(self):
        kernel, c = self.raw.kernel, self.factory.contract
        if kernel is None:
            return
        if kernel is not self._tracked_kernel:
            self._tracked_kernel = kernel
            self._seen_ticks = self._seen_calls = self._seen_heads = 0
            self._counted_physical = False
        if kernel.started and not self._counted_physical:
            c['physical_evaluations'] += kernel.physical_entry_count
            self._counted_physical = True
        for key, attr, seen in (('physics_microticks', 'physical_ticks', '_seen_ticks'),
                               ('policy_invocations', 'controller_invocations', '_seen_calls'),
                               ('location_heads', 'location_heads', '_seen_heads')):
            current = getattr(kernel, attr)
            c[key] += current-getattr(self, seen)
            setattr(self, seen, current)

    def reset(self, *, seed):
        c, j = self.factory.contract, self.factory.journal
        if type(seed) is not int:
            raise ValueError('explicit integer episode seed required')
        self.seed, self.episode_steps = seed, 0
        c['environment_reset_attempts'] += 1
        if self.factory.cfg['kind'] == 'training':
            c['training_episodes'] += 1
        else:
            c['normal_evaluations'] += 1
        public_schedule = self.factory.episode_metadata(seed)
        j.emit('reset_attempt', environment_seed=seed, schedule=public_schedule)
        try:
            result = self.raw.reset(seed=seed, options={'config': self.factory.model(seed),
                                                       'return_observation': False})
            c['environment_resets'] += 1
            return result
        finally:
            self._sync()
            j.emit('reset_observed', environment_seed=seed, schedule=public_schedule)

    def step(self, policy):
        c, j = self.factory.contract, self.factory.journal
        cap = self.factory.cfg['max_environment_steps']
        if c['environment_step_attempts'] >= cap:
            raise RuntimeError('declared environment step cap reached before complete drain')
        c['environment_step_attempts'] += 1
        self.last_policy = policy
        self.last_outcome = None
        if self.factory.cfg['kind'] == 'training':
            c['training_environment_steps'] += 1
        # Attempt is persisted before transition, bounding a crash tail to one
        # in-flight transition rather than fabricating a completed counter.
        j.emit('step_attempt', environment_seed=self.seed, episode_step=self.episode_steps+1)
        def counted_policy(observation):
            c['policy_call_attempts'] += 1
            action = policy(observation)
            c['successful_policy_calls'] += 1
            return action
        try:
            obs, reward_ms, terminal, truncated, info = self.raw.step(counted_policy, return_observation=False)
            c['environment_steps'] += 1
            self.episode_steps += 1
            self.last_outcome = dict(info)
            if terminal:
                c['complete_episodes'] += 1
            if truncated:
                c['truncated_episodes'] += 1
            info = dict(info, physics_microticks_delta=info['physical_ticks'],
                        all_jobs_completed=bool(terminal))
            return obs, reward_ms/1000.0, terminal, truncated, info
        finally:
            self._sync()
            j.emit('step_observed', environment_seed=self.seed, episode_step=self.episode_steps,
                   outcome=self.last_outcome)

    def episode_result(self):
        return self.raw.episode_result()

    def prefix(self):
        self._sync()
        kernel = self.raw.kernel
        if kernel is None:
            return dict(environment_seed=self.seed, status='NO_PHYSICAL_ENTRY', mean_flow_ms=None)
        prefix = dict(environment_seed=self.seed, status='UNFINISHED_PREFIX', time_ms=kernel.t,
            mean_flow_ms=None, holding_job_ms=float(kernel.holding),
            environment_steps=kernel.environment_steps, driver_phase=kernel.driver_phase,
            unfinished=[dict(job_id=jid, release_ms=row['release_ms'],
                released=row['release_ms'] <= kernel.t, state=row['owner'],
                destination=row['destination']) for jid, row in sorted(kernel.jobs.items())
                if row['usable_ms'] is None])
        if isinstance(self.last_policy, MixedBehavior):
            prefix['public_selected_proposals'] = self.last_policy.rows
        return prefix


def load_predictor(inputs, artifacts):
    from methods.v6_supervised import load
    from methods.v6_features import ROUTE_FEATURE_SCHEMA_HASH, ROUTE_FEATURE_DIM
    staged = artifacts/'resident_predictor'
    staged.mkdir()
    for logical, name in (('model_manifest', 'manifest.json'), ('model_weights', 'weights.npz')):
        shutil.copyfile(inputs[logical]['path'], staged/name)
        if digest(staged/name) != inputs[logical]['sha256']:
            raise ValueError('staged predictor hash mismatch')
    predictor = load(staged, expected_schema_hash=ROUTE_FEATURE_SCHEMA_HASH,
        expected_manifest_sha256=inputs['model_manifest']['sha256'],
        expected_checkpoint_sha256=inputs['model_weights']['sha256'])
    if predictor.manifest['feature_dimension'] != ROUTE_FEATURE_DIM:
        raise ValueError('predictor requires exact 24-route feature dimension')
    return predictor


def metadata(inputs):
    return json.loads(Path(inputs['metadata']['path']).read_text()) if 'metadata' in inputs else {}


def policy_for(cfg, inputs, artifacts):
    from baselines.v6_policies import BaselinePolicy
    from methods.v6_features import FeatureBuilder
    family = cfg['payload']['policy'].upper()
    if family in {'AL', 'ALL_LOCAL', 'AVG_EFT', 'CPU_ONLY', 'SEPARATE'}:
        return BaselinePolicy('ALL_LOCAL' if family == 'AL' else family)
    if family in {'HYBRID', 'MLP', 'RIDGE', 'MEAN', 'EWMA'}:
        from methods.v6_hybrid import HybridPolicy
        predictor = load_predictor(inputs, artifacts)
        if family != 'HYBRID' and predictor.manifest['config']['model'].upper() != family:
            raise ValueError('policy name disagrees with immutable predictor type')
        return HybridPolicy(predictor, FeatureBuilder())
    if family == 'PPO':
        from methods.v6_ppo import load_frozen_policy
        lineage = cfg.get('training_configuration', {}).get('expected_lineage', metadata(inputs).get('lineage'))
        if not isinstance(lineage, dict) or not lineage:
            raise ValueError('explicit frozen PPO lineage required')
        builder = FeatureBuilder()
        return load_frozen_policy(inputs['model']['path'], expected_sha256=inputs['model']['sha256'],
            expected_lineage=lineage, view_builder=builder.begin, evaluation_seed=cfg['seed'])
    raise ValueError('unknown frozen V6 policy')


class MixedBehavior:
    """Whole-episode fixed mixture rule with its own derived action stream.

    The environment seed is collection metadata, never a deployment feature.
    Labels are attached retrospectively after traffic stops, outside callback.
    """
    def __init__(self, seed, uniform_probability):
        from methods.v6_features import FeatureBuilder
        if not 0 <= uniform_probability <= 1:
            raise ValueError('uniform probability outside [0,1]')
        self.features = FeatureBuilder()
        self.rng = random.Random(seed)
        self.probability, self.rows = uniform_probability, []

    def __call__(self, observation):
        view = self.features.begin(observation)
        while not view.done:
            head = view.current()
            legal = [d for d in range(4) if head['mask'][d]]
            if not legal:
                raise ValueError('no legal collection action')
            destination = (self.rng.choice(legal) if self.rng.random() < self.probability else
                           min((view.average_eft(head['job_id'], d), d) for d in legal)[1])
            # _route/average_eft is already a duration from the snapshot: its
            # command/queue/transport terms contain no absolute self.now.
            zero_fit_remaining_ms = float(view.average_eft(head['job_id'], destination))
            if not math.isfinite(zero_fit_remaining_ms) or zero_fit_remaining_ms < 0:
                raise ValueError('nonfinite collection EFT')
            self.rows.append(dict(job_id=head['job_id'], destination=destination,
                decision_time_ms=head['snapshot_ms'], features=list(head['route_features'][destination]),
                mask=list(head['mask']), zero_fit_remaining_ms=zero_fit_remaining_ms,
                zero_fit_definition='AVG_EFT snapshot remaining duration; same precommit virtual prefix'))
            view.virtual_commit(head['job_id'], destination)
        return view.finish()

    def evidence(self):
        return dict(family='FIXED_UNIFORM_EFT_MIX', uniform_probability=self.probability,
                    selected_heads=len(self.rows), feature_builder=self.features.evidence())


def episode(env, policy):
    total = 0.0
    while True:
        _, reward, terminal, truncated, _ = env.step(policy)
        total += reward
        if terminal or truncated:
            result = env.episode_result()
            result['return_seconds'] = total if terminal else None
            if terminal and not math.isclose(-total*1000, float(result['mean_flow_ms']), abs_tol=1e-6):
                raise ValueError('complete reward/mean-flow identity failed')
            return result


def collect_dataset(cfg, inputs, artifacts, factory):
    from methods.v6_features import ROUTE_FEATURE_SCHEMA_HASH
    p = cfg['payload']
    if p['split'] not in {'train', 'accuracyval', 'offline_validation', 'devtest', 'confirmation'}:
        raise ValueError('explicit permitted data split required')
    behavior_seed = int.from_bytes(hashlib.sha256(
        ('v6-behavior/'+str(cfg['seed'])).encode()).digest()[:8], 'big') & ((1 << 63)-1)
    policy = MixedBehavior(behavior_seed, p.get('uniform_probability', 0.5))
    env = factory.make()
    env.reset(seed=cfg['seed'])
    result = episode(env, policy)
    jobs = {row['job_id']: row for row in result['per_job']}
    rows, coverage, excluded_proposals = [], {}, []
    decisions = {row['start_ms']: row for row in result['decisions']}
    labelled_jobs = set()
    for selected in policy.rows:
        job = jobs[selected['job_id']]
        decision = decisions[selected['decision_time_ms']]
        accepted = decision.get('validated_action', {}).get('assignments', [])
        committed = decision.get('committed') is True and dict(
            job_id=selected['job_id'], destination=selected['destination']) in accepted
        # A proposal rejected by fresh feasibility has no chosen-route outcome.
        # Preserve it separately rather than duplicate a later real job label.
        if not committed:
            excluded_proposals.append(dict(selected, reason='not_physically_committed'))
            continue
        if selected['job_id'] in labelled_jobs or job['destination'] != selected['destination']:
            raise ValueError('selected-route commitment identity inconsistent')
        labelled_jobs.add(selected['job_id'])
        completed = job['usable_ms'] is not None
        row = dict(selected, selected=True, split=p['split'], episode_id=p['episode_id'],
            environment_seed=cfg['seed'], feature_schema_sha256=ROUTE_FEATURE_SCHEMA_HASH,
            completed=completed, committed_same_route=committed,
            usable_completion_ms=job['usable_ms'] if completed else None,
            label_remaining_ms=(job['usable_ms']-selected['decision_time_ms'] if completed else None))
        rows.append(row)
        key = str(row['destination'])
        counts = coverage.setdefault(key, dict(selected=0, completed=0, censored=0))
        counts['selected'] += 1
        counts['completed' if completed else 'censored'] += 1
    file = artifacts/'dataset.jsonl'
    with file.open('x') as handle:
        for row in rows:
            handle.write(canonical(row).decode()+'\n')
        handle.flush()
        os.fsync(handle.fileno())
    details = dict(path=str(file), sha256=digest(file), rows=len(rows), coverage=coverage,
        behavior_seed=behavior_seed, episode_id=p['episode_id'], split=p['split'],
        behavior=policy.evidence(), selected_only=True,
        excluded_uncommitted_proposals=excluded_proposals,
        jobs_without_committed_label=sorted(set(jobs)-labelled_jobs),
        censoring='committed but uncompleted route is null, never zero; rejected proposals excluded',
        endogeneity='behavior route and subsequent contention determine chosen-route outcomes')
    durable_new(artifacts/'dataset_metadata.json', details)
    return dict(result=result, dataset=details, passed_execution=result['status']=='COMPLETE')


def offline_eval(cfg, inputs, artifacts, contract, journal):
    family = cfg['payload']['family'].upper()
    if family not in {'MLP', 'RIDGE', 'MEAN', 'EWMA', 'ZERO_FIT'}:
        raise ValueError('explicit one-of-five offline scorer family required')
    predictor = None if family == 'ZERO_FIT' else load_predictor(inputs, artifacts)
    if predictor is not None and predictor.manifest['config']['model'].upper() != family:
        raise ValueError('offline scorer family disagrees with frozen predictor')
    from methods.v6_features import ROUTE_FEATURE_SCHEMA_HASH, ROUTE_FEATURE_DIM
    requested = cfg['payload']['episode_ids']
    if not requested or len(requested) != len(set(str(e) for e in requested)) or cfg['normal_units'] != len(requested):
        raise ValueError('predeclared distinct offline episode list and matching charge required')
    train_seeds = (set(predictor.manifest['dataset_counts']['train_episode_seeds'])
                   if predictor is not None else set())
    grouped = {str(e): [] for e in requested}
    with Path(inputs['dataset']['path']).open() as handle:
        for line in handle:
            row = json.loads(line)
            if str(row['episode_id']) in grouped:
                grouped[str(row['episode_id'])].append(row)
    metrics, evaluated_seeds = [], set()
    for episode_id, rows in grouped.items():
        contract['normal_evaluations'] += 1
        contract['offline_evaluation_episodes'] += 1
        journal.emit('offline_episode_start', episode_id=episode_id)
        if not rows or len({str(r['environment_seed']) for r in rows}) != 1:
            raise ValueError('offline episode missing or seed inconsistent')
        if str(rows[0]['environment_seed']) in train_seeds:
            raise ValueError('offline evaluation seed overlaps fitted TRAIN data')
        if str(rows[0]['environment_seed']) in evaluated_seeds:
            raise ValueError('offline episode seed reused under another episode ID')
        evaluated_seeds.add(str(rows[0]['environment_seed']))
        errors, absolute, by_route, censored, jobs = [], [], {}, 0, set()
        for row in rows:
            if row['split'] not in {'accuracyval', 'offline_validation'} or row.get('selected', True) is not True:
                raise ValueError('offline evaluation only admits held-out selected-route accuracy split')
            if row['job_id'] in jobs:
                raise ValueError('duplicate selected-route job')
            jobs.add(row['job_id'])
            if row['feature_schema_sha256'] != ROUTE_FEATURE_SCHEMA_HASH or len(row['features']) != ROUTE_FEATURE_DIM:
                raise ValueError('offline feature schema/dimension mismatch')
            if any(type(v) not in (int, float) or not math.isfinite(v) for v in row['features']):
                raise ValueError('offline public route features must be finite numeric values')
            if type(row['destination']) is not int or row['destination'] not in range(4):
                raise ValueError('invalid chosen-route destination')
            if len(row['mask']) != 4 or any(type(value) is not bool for value in row['mask']):
                raise ValueError('exact four-route boolean snapshot mask required')
            if row.get('committed_same_route') is not True or not row['mask'][row['destination']]:
                raise ValueError('accuracy row must be a physically committed legal chosen route')
            if type(row['completed']) is not bool:
                raise ValueError('accuracy completed status must be explicit boolean')
            if not row['completed']:
                if row['label_remaining_ms'] is not None:
                    raise ValueError('censored accuracy target must be null')
                censored += 1
                continue
            target = float(row['label_remaining_ms'])
            if not math.isfinite(target) or target < 0:
                raise ValueError('invalid retrospective accuracy target')
            if not math.isclose(float(row['usable_completion_ms'])-float(row['decision_time_ms']),
                                target, abs_tol=1e-7):
                raise ValueError('accuracy target disagrees with chosen-route completion timestamp')
            prediction = (float(row['zero_fit_remaining_ms']) if predictor is None else
                float(predictor.predict([row['features']], schema_hash=ROUTE_FEATURE_SCHEMA_HASH,
                                       destinations=[row['destination']])[0]))
            if not math.isfinite(prediction) or prediction < 0:
                raise ValueError('accuracy prediction must be finite nonnegative remaining duration')
            error = prediction-target
            errors.append(error*error)
            absolute.append(abs(error))
            by_route.setdefault(str(row['destination']), []).append(abs(error))
        metrics.append(dict(episode_id=episode_id, environment_seed=rows[0]['environment_seed'],
            completed=len(errors), censored=censored,
            mae_ms=sum(absolute)/len(absolute) if absolute else None,
            rmse_ms=math.sqrt(sum(errors)/len(errors)) if errors else None,
            route_mae_ms={d:sum(v)/len(v) for d,v in by_route.items()},
            route_completed={d:len(v) for d,v in by_route.items()}))
        journal.emit('offline_episode_complete', metrics=metrics[-1])
    return dict(passed_execution=True, family=family, metrics=metrics, fitting_performed=False,
        limitation='chosen-route completed-only conditional accuracy; no counterfactual or downstream guarantee')


def public_training_schedule(cfg, inputs):
    """Validate an exact finite public namespace prefix, never hidden values."""
    record = inputs['training_seed_manifest']
    public = json.loads(Path(record['path']).read_text())
    if public.get('phase') != 'V6' or public.get('schema') != 'v6-training-initialization-namespaces-v1':
        raise ValueError('unrecognized designer public training namespace manifest')
    tc = cfg['training_configuration']
    identity = tc['initialization_id']
    matches = [row for row in public['initializations'] if row['initialization_id']==identity]
    spaces = [row for row in public['environment_namespaces'] if row['initialization_id']==identity]
    if len(matches) != 1 or len(spaces) != 1 or cfg['seed'] != matches[0]['seed']:
        raise ValueError('initialization identity/seed differs from public namespace manifest')
    if tc.get('training_seed_manifest_sha256', record['sha256']) != record['sha256']:
        raise ValueError('training namespace hash differs from immutable supplied manifest bytes')
    space = spaces[0]
    if space['formula'] != 'environment_seed = seed_base + episode_index' or space['regime_formula'] != 'A,B,C,D repeated by episode_index modulo 4':
        raise ValueError('unreviewed public training seed/regime rule')
    seeds, regimes = tc['environment_seeds'], tc['environment_regimes']
    if not seeds or len(seeds) != len(regimes) or any(type(seed) is not int for seed in seeds):
        raise ValueError('nonempty equal-length explicit seed/regime lists required')
    indices = list(range(len(seeds)))
    if any(i < space['episode_index_min'] or i >= space['episode_index_max_exclusive'] for i in indices):
        raise ValueError('finite training schedule exceeds public namespace')
    if seeds != [space['seed_base']+i for i in indices] or regimes != ['ABCD'[i%4] for i in indices]:
        raise ValueError('finite schedule must match public seed_base+index and A/B/C/D cycle')
    schedule = [dict(episode_index=i, environment_seed=seed, regime=regimes[i])
                for i,seed in enumerate(seeds)]
    return dict(initialization_id=identity, training_seed_manifest_sha256=record['sha256'],
                namespace=dict(space), episodes=schedule)


def fit_one(cfg, inputs, artifacts, contract, journal):
    from methods.v6_supervised import fit
    from methods.v6_features import ROUTE_FEATURE_SCHEMA_HASH, ROUTE_FEATURE_DIM
    tc = cfg['training_configuration']
    contract['training_starts'] += 1
    contract['fits'] += 1
    journal.emit('fitting_start')
    with Path(inputs['dataset']['path']).open() as handle:
        for line in handle:
            row = json.loads(line)
            if len(row['features']) != ROUTE_FEATURE_DIM or row['feature_schema_sha256'] != ROUTE_FEATURE_SCHEMA_HASH:
                raise ValueError('fit requires exact frozen 24-route feature schema')
    def progress(event):
        contract['gradient_steps'] = event['gradient_steps']
        contract['checkpoint_writes'] = event['checkpoint_writes']
        journal.emit('supervised_progress', fit_counters=event)
    config = dict(model=tc['model'], seed=cfg['seed'], run_id=cfg['run_id'],
        feature_schema_sha256=ROUTE_FEATURE_SCHEMA_HASH,
        data_generation_manifest_sha256=inputs['metadata']['sha256'],
        run_limits=cfg['run_limits'] if cfg['operation']=='probe_fit' else {})
    return dict(passed_execution=True,
        manifest=fit(inputs['dataset']['path'], config, artifacts/'fit', progress_callback=progress))


def ppo_one(cfg, inputs, artifacts, contract, journal, factory):
    if cfg['payload']['mode'] != 'FIXED_5MS':
        raise ValueError('PPO collection requires one fixed5 callback per control step')
    schedule = public_training_schedule(cfg, inputs)
    from methods.v6_ppo import PPOConfig, PPOTrainer
    from methods.v6_features import (FeatureBuilder, ROUTE_FEATURE_DIM, GLOBAL_FEATURE_DIM,
                                     FEATURE_SCHEMA_HASH)
    import torch
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    tc = cfg['training_configuration']
    seeds = tc['environment_seeds']
    factory.training_schedule = {row['environment_seed']:dict(row,
        initialization_id=schedule['initialization_id']) for row in schedule['episodes']}
    params = dict(tc.get('ppo', {}))
    if params.get('route_dim', ROUTE_FEATURE_DIM) != ROUTE_FEATURE_DIM or params.get('global_dim', GLOBAL_FEATURE_DIM) != GLOBAL_FEATURE_DIM:
        raise ValueError('PPO dimensions disagree with shared features')
    params.update(route_dim=ROUTE_FEATURE_DIM, global_dim=GLOBAL_FEATURE_DIM)
    config = PPOConfig(**params)
    # Derived identities avoid embedding a self-referential config hash in the
    # exact config file. Source/data identities remain predeclared runner inputs.
    lineage = dict(tc['lineage'], config_sha256=cfg['_config_sha256'],
                   feature_sha256=FEATURE_SCHEMA_HASH, run_id=cfg['run_id'],
                   initialization_id=schedule['initialization_id'],
                   training_seed_manifest_sha256=schedule['training_seed_manifest_sha256'],
                   environment_schedule_sha256=hashlib.sha256(canonical(schedule['episodes'])).hexdigest())
    schedule_hash = hashlib.sha256(canonical(seeds)).hexdigest()
    if lineage['seed_schedule_sha256'] != schedule_hash:
        raise ValueError('PPO lineage seed schedule hash mismatch')
    required = {'source_sha256', 'config_sha256', 'feature_sha256', 'data_sha256',
                'seed_schedule_sha256', 'run_id'}
    if not required <= set(lineage):
        raise ValueError('PPO lineage incomplete before training start')
    contract['training_starts'] += 1
    journal.emit('ppo_training_start', public_training_schedule=schedule)
    def sink(event):
        counters = event.get('counters', {})
        contract['gradient_steps'] = counters.get('optimizer_steps', contract['gradient_steps'])
        if event['kind'] == 'checkpoint_written':
            contract['checkpoint_writes'] += 1
        journal.emit('ppo_progress', trainer_event=event)
    trainer = PPOTrainer(config, cfg['seed'], sink)
    try:
        trainer.train(factory.make(), lambda: FeatureBuilder().begin, seeds,
            max_total_steps=cfg['max_environment_steps'],
            max_episode_steps=tc['max_episode_steps'])
        change = trainer.parameter_change_evidence()
        if trainer.counters.optimizer_steps < 1 or not change['finite_nonzero_change']:
            raise ValueError('completed PPO start lacks actual optimizer steps and finite nonzero parameter movement')
        checkpoint = artifacts/('probe_checkpoint.pt' if cfg['operation']=='probe_ppo' else 'checkpoint.pt')
        # Probe checkpoints are evidence-only and never evaluable final weights.
        probe = cfg['operation']=='probe_ppo'
        checksum = trainer.save_checkpoint(checkpoint, lineage, final=not probe, evidence_only=probe)
        return dict(passed_execution=True, checkpoint=dict(path=str(checkpoint), sha256=checksum,
            cost_probe_only=probe), curve=trainer.curve, trainer_counters=asdict(trainer.counters),
            parameter_change=change, public_training_schedule=schedule)
    except BaseException as error:
        try:
            trainer.save_checkpoint(artifacts/'interruption_evidence.pt', lineage,
                                    final=False, evidence_only=True)
        except BaseException as checkpoint_error:
            journal.emit('interruption_checkpoint_failed',
                original_error=type(error).__name__+': '+str(error),
                checkpoint_error=type(checkpoint_error).__name__+': '+str(checkpoint_error))
        raise


def dispatch(cfg, inputs, artifacts, contract, journal, factory):
    operation = cfg['operation']
    if operation in {'correctness', 'profile'}:
        # Independently authored helper owns its legacy/stepper single-world
        # construction and assertions. Map cumulative actual counters once.
        helper = importlib.import_module('scripts.v6_checks')
        def progress(event):
            source = event.get('counters', event)
            names = {'ordinary_evaluations':'normal_evaluations',
                'physical_evaluations':'physical_evaluations',
                'environment_resets':'environment_resets',
                'environment_steps':'environment_step_attempts',
                'environment_steps_completed':'environment_steps',
                'internal_physical_ticks':'physics_microticks',
                'controller_invocations':'policy_invocations', 'location_heads':'location_heads'}
            for src, dst in names.items():
                if src in source:
                    value = source[src]
                    if type(value) is not int or value < contract[dst]:
                        raise ValueError('helper counter regressed or malformed: '+src)
                    contract[dst] = value
            journal.emit('helper_progress', helper_event=event)
        value = helper.execute(operation, cfg['payload'], cfg['seed'], str(artifacts),
                               progress_callback=progress)
        progress(value.get('counters', {}))
        return dict(passed_execution=value.get('passed_execution', value['status']=='SUCCEEDED'), helper=value)
    if operation == 'dataset':
        return collect_dataset(cfg, inputs, artifacts, factory)
    if operation == 'offline_eval':
        return offline_eval(cfg, inputs, artifacts, contract, journal)
    if operation in {'fit', 'probe_fit'}:
        return fit_one(cfg, inputs, artifacts, contract, journal)
    if operation in {'train_ppo', 'probe_ppo'}:
        return ppo_one(cfg, inputs, artifacts, contract, journal, factory)
    if operation == 'eval':
        wall, cpu = time.perf_counter(), time.process_time()
        policy = policy_for(cfg, inputs, artifacts)
        startup = dict(wall_seconds=time.perf_counter()-wall, cpu_seconds=time.process_time()-cpu,
            scope='resident policy/model load before traffic epoch; online callback still fully timed')
        journal.emit('resident_policy_ready', startup=startup)
        env = factory.make()
        env.reset(seed=cfg['seed'])
        result = episode(env, policy)
        evidence = policy.evidence() if callable(getattr(policy, 'evidence', None)) else dict(
            family='PPO', policy_invocations=policy.calls, stochastic_evaluation=True)
        return dict(passed_execution=result['status']=='COMPLETE', result=result,
                    controller=evidence, resident_startup=startup)
    raise ValueError('unknown V6 operation')


def validate(cfg):
    if cfg['phase'] != 'V6' or cfg['kind'] not in {'normal', 'training'}:
        raise ValueError('invalid V6 launch kind')
    if type(cfg['seed']) is not int or not 0 <= cfg['seed'] < 2**63:
        raise ValueError('explicit launch seed required')
    training = cfg['operation'] in {'fit', 'probe_fit', 'train_ppo', 'probe_ppo'}
    if (cfg['kind']=='training') != training:
        raise ValueError('operation/kind mismatch')
    units = cfg['normal_units']
    if type(units) is not int or units != (0 if training else len(cfg['payload']['episode_ids'])
                                         if cfg['operation']=='offline_eval' else 1):
        raise ValueError('ordinary evaluation reservation mismatch')
    if type(cfg['max_environment_steps']) is not int or cfg['max_environment_steps'] < 0:
        raise ValueError('explicit nonnegative aggregate interaction cap required')
    if cfg['operation'] not in {'fit', 'probe_fit', 'offline_eval', 'correctness', 'profile'}:
        pooled_training = cfg['operation'] in {'train_ppo', 'probe_ppo'}
        if ((not pooled_training and cfg['payload']['regime'] not in REGIMES)
                or cfg['payload']['mode'] not in {'FIXED_5MS','ACTUAL_WALL'}):
            raise ValueError('unreviewed four-cell/timing regime')


def main():
    parser = argparse.ArgumentParser()
    for name in ('config', 'output', 'progress', 'inputs'):
        parser.add_argument('--'+name, required=True)
    args = parser.parse_args()
    contract = initial_contract()
    journal = Journal(args.progress, contract)
    factory = None
    document = dict(schema=SCHEMA, execution_contract=contract, evidence={}, passed_execution=False)
    try:
        raw = Path(args.config).read_bytes()
        cfg = json.loads(raw)
        contract['config_sha256'] = hashlib.sha256(raw).hexdigest()
        cfg['_config_sha256'] = contract['config_sha256']
        validate(cfg)
        inputs = verified_inputs(args.inputs)  # BEFORE any model import/load/fit
        contract['inputs_manifest_sha256'] = digest(args.inputs)
        contract['input_hashes'] = {name:r['sha256'] for name,r in inputs.items()}
        artifacts = Path(args.output).with_name(Path(args.output).stem+'_artifacts')
        artifacts.mkdir()  # exclusive launch-owned directory
        factory = CountedFactory(cfg, contract, journal)
        journal.emit('operation_start', operation=cfg['operation'], seed=cfg['seed'])
        evidence = dispatch(cfg, inputs, artifacts, contract, journal, factory)
        for name, record in inputs.items():
            if digest(record['path']) != record['sha256']:
                raise ValueError('immutable input changed during operation: '+name)
        if cfg['kind']=='normal' and contract['normal_evaluations'] != cfg['normal_units']:
            raise ValueError('actual ordinary evaluation count differs from reservation')
        document.update(evidence=evidence, passed_execution=evidence.get('passed_execution') is True)
    except BaseException as error:
        document['failure'] = dict(type=type(error).__name__, message=str(error))
        if factory is not None:
            document['unfinished_prefixes'] = [env.prefix() for env in factory.instances]
    finally:
        journal.emit('operation_finished', passed_execution=document['passed_execution'],
                     failure=document.get('failure'))
        durable_new(args.output, document)
        journal.handle.close()
    return 0 if document['passed_execution'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
