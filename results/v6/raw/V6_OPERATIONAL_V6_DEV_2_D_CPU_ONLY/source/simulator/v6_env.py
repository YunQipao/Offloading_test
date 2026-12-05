"""Resumable V6 driver over immutable V5 physical methods. SOURCE ONLY.

step(callable_policy) times snapshot -> policy/features/inference/shared radio ->
JSON schema inside inherited _invoke BEFORE physical progress. Passing an
already computed action as step input is deliberately unsupported. The policy
receives only inherited observation(), never reward/info/evaluator state.
"""
from fractions import Fraction as F
from simulator.v5_kernel import Kernel, plain
from simulator.v6_workload import validate_public_law


class V6Stepper(Kernel):
    """Only driver/accounting/commit instrumentation differ from V5 Kernel.

    _boundary, _serve_cpu, _serve_network, _prepare, _validate, observation,
    _invariants and _invoke's actual two-stage timing are inherited unchanged.
    No private evaluator clone/branch or source physics edit is performed.
    """
    def __init__(self, config, seed=None):
        validate_public_law(config['public_model'])
        if config.get('v6_law_sha256') != config['public_model']['v6_law_sha256']:
            raise ValueError('config/public V6 law identity mismatch')
        if config['service'] != config['public_model']['v6_cpu_mode']:
            raise ValueError('config/public CPU regime mismatch')
        regime = config['public_model']['v6_cost_regime']
        stages = [config.get('fixed_decision_latency_ms'), config.get('fixed_late_validation_latency_ms', 0)]
        if stages != ([4, 1] if regime == 'FIXED_5MS' else [None, 0]):
            raise ValueError('V6 timing metadata disagrees with physical clock')
        if config['delta_ms'] != 1 or config['decision_interval_ms'] != 10:
            raise ValueError('unreviewed V6 step/tick grid')
        super().__init__(config, seed)
        self.boundary_finalized = False
        self.terminated = False
        self.truncated = False
        self.environment_steps = 0
        self.physical_ticks = 0
        self.controller_invocations = 0
        self.location_heads = 0
        self.committed_location_heads = 0
        self.commit_count = 0
        self.driver_phase = 'NEW'

    def start_episode(self):
        if self.started:
            raise RuntimeError('one physical episode per V6Stepper')
        self.started = True
        self.physical_entry_count += 1
        self.driver_phase = 'BEFORE_BOUNDARY'
        self._finalize_boundary()

    def run(self, policy):
        raise RuntimeError('V6 uses start_episode/advance; Kernel.run cannot be replayed')

    def _finalize_boundary(self):
        if not self.boundary_finalized:
            self._boundary()
            self._invariants()
            self.boundary_finalized = True
            self.driver_phase = 'BOUNDARY_FINALIZED'
        complete = all(j['usable_ms'] is not None for j in self.jobs.values())
        self.terminated = bool(self.t >= self.cfg['arrival_window_ms'] and complete)
        self.truncated = bool(not self.terminated and self.t >= self.cfg['simulation_cap_ms'])
        if self.terminated or self.truncated:
            self.driver_phase = 'STOPPED_AT_BOUNDARY'

    def _commit(self, action):
        super()._commit(action)
        self.commit_count += 1
        self.committed_location_heads += len(action['assignments'])
        # _invoke appends its record before physical commit, including zero
        # latency. A scheduled timestamp alone is never called a commitment.
        record = self.decisions[-1]
        record['committed'] = True
        record['committed_ms'] = self.t
        record['invocation_id'] = len(self.decisions)

    def _invoke(self, policy):
        before = len(self.decisions)
        super()._invoke(policy)
        for index in range(before, len(self.decisions)):
            record = self.decisions[index]
            record.setdefault('committed', False)
            record.setdefault('committed_ms', None)
            record['invocation_id'] = index + 1
            self.location_heads += len(record['proposed_action']['assignments'])
        self.controller_invocations += len(self.decisions) - before

    def advance(self, policy):
        """Advance one public control interval, including skipped/no-op ticks.

        The ending boundary is finalized once but its control handling belongs
        to the NEXT call. Thus termination at that boundary precedes any pending
        commit, exactly as in V5. Internal nonpublic pending/late stages run via
        inherited _invoke; no extra actor is invoked at those boundaries.
        """
        if not self.started:
            raise RuntimeError('episode must be started explicitly')
        if not callable(policy):
            raise TypeError('step needs a pure observation->full-action callable')
        self._finalize_boundary()
        if self.terminated or self.truncated:
            raise RuntimeError('cannot step a stopped episode')
        if self.t % self.cfg['decision_interval_ms']:
            raise RuntimeError('step must begin at a public control boundary')
        target = min(self.t + self.cfg['decision_interval_ms'], self.cfg['simulation_cap_ms'])
        old_holding = self.holding
        start = self.t
        old_invocations = self.controller_invocations
        old_heads = self.location_heads
        old_ticks = self.physical_ticks
        while True:
            self._finalize_boundary()
            if self.terminated or self.truncated or self.t >= target:
                break
            self._invoke(policy)
            self.driver_phase = 'AFTER_CONTROL'
            self.holding += self.d * sum(j['release_ms'] <= self.t and j['usable_ms'] is None
                                         for j in self.jobs.values())
            self._serve_cpu()
            self._serve_network()
            self._invariants()
            self.driver_phase = 'SLOT_SERVED'
            self.t += self.d
            self.physical_ticks += 1
            self.boundary_finalized = False
        self.environment_steps += 1
        return dict(reward=-F(self.holding-old_holding, len(self.jobs)),
            start_ms=start, end_ms=self.t, elapsed_ms=self.t-start,
            physical_ticks=self.physical_ticks-old_ticks,
            controller_invocations=self.controller_invocations-old_invocations,
            location_heads=self.location_heads-old_heads,
            terminated=self.terminated, truncated=self.truncated)

    def episode_result(self):
        """Read-only legacy-compatible summary; never calls run or transitions."""
        if not self.started or not self.boundary_finalized:
            raise RuntimeError('result requires a valid finalized episode boundary')
        flows = {jid: (j['usable_ms'] if j['usable_ms'] is not None else self.t)-j['release_ms']
                 for jid, j in self.jobs.items() if j['release_ms'] <= self.t}
        closed = self.t >= self.cfg['arrival_window_ms']
        if closed:
            assert sum(flows.values()) == self.holding
        if self.terminated:
            status = 'COMPLETE'
        elif self.truncated:
            status = 'CENSORED' if closed else 'INCOMPLETE_WORKLOAD'
        else:
            status = 'RUNNING'
        per_job = [dict(job_id=jid, user=j['user'], release_ms=j['release_ms'], destination=j['destination'],
            usable_ms=j['usable_ms'], cpu_complete_ms=j['cpu_complete_ms'], edge_ready_ms=j['edge_ready_ms'],
            cpu_start_ms=j['cpu_start_ms'], cpu_consumed_ms=j['consumed_cpu'], actual_work_ms=j['actual_work_ms'],
            first_payload_ms=j['first_payload_ms'], last_payload_end_ms=j['last_payload_end_ms'],
            payload_positive_slots=j['positive_sequence'], uploaded_bytes=j['upload'],
            local_ready_ms=j['local_ready_ms'], flow_ms=flows.get(jid), state=j['owner'])
            for jid, j in sorted(self.jobs.items())]
        workers = [dict(worker_kind=k[0], worker_id=k[1], usage_cpu_ms=w['usage'], job_cpu_ms=w['job_cpu'],
            report_cpu_ms=w['report_cpu'], quantization_waste_ms=w['waste'], own_throttle_ms=w['throttle_ms'],
            app_occupied_slots=w['app_occupied_slots'], report_occupied_slots=w['report_occupied_slots'],
            app_positive_cpu_slots=w['app_positive_cpu_slots'], report_positive_cpu_slots=w['report_positive_cpu_slots'],
            app_quantization_waste_ms=w['app_waste'], report_quantization_waste_ms=w['report_waste'],
            reset_discarded_cpu_ms=w['reset_discarded_cpu'], own_throttle_count=w['throttle_count'],
            completed_period_cpu_ms=w['completed_periods']) for k, w in sorted(self.workers.items())]
        unfinished = [dict(job_id=jid, released=j['release_ms'] <= self.t,
            restricted_age_ms=(self.t-j['release_ms'] if j['release_ms'] <= self.t else None),
            state=j['owner'], destination=j['destination'])
            for jid, j in sorted(self.jobs.items()) if j['usable_ms'] is None]
        return plain(dict(status=status, end_ms=self.t, required_jobs=len(self.jobs), holding_job_ms=self.holding,
            mean_flow_ms=F(self.holding, len(self.jobs)) if self.terminated else None,
            restricted_mean_lower_bound_ms=F(self.holding, len(self.jobs)) if closed else None,
            per_job=per_job, workers=workers, report_snapshots=self.reports,
            bytes_created=self.bytes_created, bytes_serialized=self.bytes_served,
            resource_airtime_ms=self.airtime, decisions=self.decisions, trace=self.trace,
            public_opportunities=self.public_opportunities, skipped_public_opportunities=self.skipped_public_opportunities,
            unfinished_job_ids=[r['job_id'] for r in unfinished], unfinished_jobs=unfinished,
            pending_action=(None if self.pending_action is None else dict(
                ready_ms=self.pending_action['ready_ms'], prepared=self.pending_action['prepared'] is not None,
                invocation_id=self.pending_action['record']['invocation_id'])),
            timing_definition='inherited V5 separately rounded snapshot/policy/schema and fresh-state validity; fixed4+1 is declared contract only',
            fixed_reference_stage_budgets_ms=[self.cfg.get('fixed_decision_latency_ms'), self.cfg.get('fixed_late_validation_latency_ms', 0)],
            v6_law_sha256=self.cfg['v6_law_sha256'],
            invariants=dict(exact_fraction_arithmetic=True, conservation_checked_each_boundary=True,
                holding_identity_checked=closed, observation_allowlist=True),
            execution_contract=dict(physical_evaluation_count=self.physical_entry_count,
                environment_reset_count=1, reset_count=1, branch_replays=0,
                model_contract_sha256=self.cfg['model_contract_sha256'],
                kernel_internal_planning_transitions=0, environment_steps=self.environment_steps,
                internal_physical_ticks=self.physical_ticks, controller_invocations=self.controller_invocations,
                location_heads=self.location_heads, committed_location_heads=self.committed_location_heads,
                physical_commits=self.commit_count, driver_phase=self.driver_phase,
                action_contract='full-batch autoregressive oldest-first; scripted full-schema replay supported',
                reward_contract='all required released-live holding/N; trainer-only, excluded from policy input')))


class V6Env:
    """Gym-equivalent callback interface with measured inference in step.

    reset(seed=None, options=None) -> (public_observation, setup_info)
    step(policy, return_observation=True) -> (obs, reward, terminated, truncated, info)
    episode_result() -> retrospective evaluator evidence, NEVER actor input.

    Each reset creates one fresh Kernel. Policy/history must also be freshly
    created by the caller; model weights stay fixed throughout an episode. SGD,
    reward/label consumption and checkpoint selection are trainer-only duties.
    Low-overhead collectors may request return_observation=False: their actor
    still receives exactly one fresh timed snapshot at each actual invocation.
    Returned snapshots are trainer convenience copies and are not prepaid into
    the next invocation's online timer.
    """
    def __init__(self, config=None):
        self.config = config
        self.kernel = None
        self.reset_count = 0
        self.total_environment_steps = 0
        self.total_physical_ticks = 0

    def reset(self, seed=None, options=None):
        options = {} if options is None else dict(options)
        if self.kernel is not None and not (self.kernel.terminated or self.kernel.truncated):
            raise RuntimeError('cannot erase a live episode; continue or preserve failure evidence')
        config = options.get('config', self.config)
        if config is None:
            raise ValueError('reset requires a declared immutable physical config')
        self.reset_count += 1
        self.kernel = None
        self.kernel = V6Stepper(config, seed)
        self.kernel.start_episode()
        obs = self.kernel.observation() if options.get('return_observation', True) else None
        return obs, dict(environment_reset_count=self.reset_count, physical_entry_count=1,
            law_sha256=self.kernel.cfg['v6_law_sha256'], policy_input='only callable observation; never reward/info')

    def step(self, policy, return_observation=True):
        if self.kernel is None:
            raise RuntimeError('reset before step')
        outcome = self.kernel.advance(policy)
        self.total_environment_steps += 1
        self.total_physical_ticks += outcome['physical_ticks']
        observation = self.kernel.observation() if return_observation else None
        info = {k: v for k, v in outcome.items() if k != 'reward'}
        info.update(reward_scope='trainer-only retrospective holding label; not actor input',
            completed_mean_available=outcome['terminated'],
            timeout_is_terminal_zero=False, environment_reset_count=self.reset_count)
        return observation, float(outcome['reward']), outcome['terminated'], outcome['truncated'], info

    def episode_result(self):
        if self.kernel is None:
            raise RuntimeError('no episode')
        return self.kernel.episode_result()


Env = V6Env
