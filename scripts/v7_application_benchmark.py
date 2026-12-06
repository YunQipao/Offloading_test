"""Application cost/panel target and scalar adapter; promoted for review, UNEXECUTED.

Single-spec CLI only; no scheduling, live-runner edits, training, CF, or automatic84.
Import and invocation require later source/config/reproducibility review and
existing charged runner gates. Gate metadata here cannot grant authorization.
"""
from collections import deque
import copy
import hashlib
import json
from fractions import Fraction as F

VERSION = 'v7-application-referencehost-pairedmarks-v1'
POLICIES = (
    ('ALL_LOCAL', 'M0_COMMON'),
    ('AVG_EFT', 'M0_COMMON'), ('AVG_EFT', 'M1_REMAINING_AIRTIME'),
    ('CPU_ONLY', 'M0_COMMON'), ('CPU_ONLY', 'M1_REMAINING_AIRTIME'),
    ('SEPARATE', 'M0_COMMON'), ('SEPARATE', 'M1_REMAINING_AIRTIME'),
)


def _hash(x):
    return hashlib.sha256(json.dumps(x, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def _validate_application_law(law):
    """Explicit app/dimensions/hashes; never fake S/L or call V6 begin."""
    if law.get('v7_model_version') != VERSION or law.get('v7_application') not in ('MOBILENET','GRAY'):
        raise ValueError('not the prospective application law')
    if law.get('v6_version') != 'v6-host1-burst-markov-v1' or law.get('v6_fixture'):
        raise ValueError('unsupported inherited interface')
    if any(type(law.get(k)) is not int for k in ('users','jobs_per_user','required_jobs','edges')):
        raise ValueError('explicit integer public dimensions required')
    if (law['users'], law['jobs_per_user'], law['required_jobs'], law['edges']) != (20,10,200,3):
        raise ValueError('unreviewed application dimensions')
    if law.get('v7_nominal_local_rho') not in (.2,.6,.9):
        raise ValueError('unreviewed load')
    if (law.get('local_speed'),law.get('edge_speed'),law.get('edge_Q_ms'),law.get('edge_P_ms')) != (.25,[.625,1.,1.5],[50]*3,[100]*3):
        raise ValueError('unreviewed speed/cap law')
    if (law.get('v6_cpu_mode'), law.get('v6_radio_mode'), law.get('v6_cost_regime')) != ('ideal_bucket','variable','FIXED_5MS'):
        raise ValueError('unreviewed physical regime')
    content = {k:v for k,v in law.items() if k != 'v6_law_sha256'}
    if _hash(content) != law.get('v6_law_sha256'):
        raise ValueError('public law identity mismatch')
    core = {k:v for k,v in content.items() if k != 'v7_model_sha256'}
    if _hash(core) != law.get('v7_model_sha256'):
        raise ValueError('application model identity mismatch')


def make_application_policy(family, upload_rule):
    # Deferred imports: source drafting is not an import/correctness test.
    from methods.v6_features import FeatureBuilder, DecisionView
    from baselines.v7_policies import V7BaselinePolicy
    from simulator.v7_public_api import build_view

    class ApplicationFeatures(FeatureBuilder):
        def begin(self, observation):
            law = observation['public_model']
            _validate_application_law(law)
            now = observation['time_ms']
            if self.last_time is not None and now <= self.last_time:
                raise ValueError('nonincreasing observation')
            if self.last_law_hash is not None and self.last_law_hash != law['v6_law_sha256']:
                raise ValueError('public law changed within episode')
            self.scalar._ingest(observation)
            for report in observation['reports']:
                key = (report['worker_kind'], report['worker_id'])
                if self.report_versions.get(key) != report['sequence']:
                    self.usage_history.setdefault(key,deque(maxlen=16)).append((report['snapshot_ms'],report['usage_cpu_ms']))
                    self.report_versions[key] = report['sequence']
            self.last_time = now
            self.last_law_hash = law['v6_law_sha256']
            self.invocations += 1
            return DecisionView(self, observation)
        build = begin

    class ApplicationBaseline(V7BaselinePolicy):
        def __init__(self):
            super().__init__(family, upload_rule)
            self.features = ApplicationFeatures()
            self.public_policy_trace = []
            self.eligible_upload_decisions = 0
            self.single_candidate_upload_decisions = 0
            self.true_competition_upload_decisions = 0
        def __call__(self, observation):
            public = build_view(observation)
            action = super().__call__(observation)
            candidates = sum(jid is not None for jid in public['upload_choices'])
            self.eligible_upload_decisions += int(candidates >= 1)
            self.single_candidate_upload_decisions += int(candidates == 1)
            self.true_competition_upload_decisions += int(candidates >= 2)
            # Retrospective evidence only; never fed into scalar scoring.
            # Cost is inside timed invocation and thus identical accounting for
            # all seven policies. Raw physical config/seed never enters policy.
            self.public_policy_trace.append(dict(time_ms=public['time_ms'],
                eligible_upload_candidates=candidates, public_choices=copy.deepcopy(public['upload_choices']),
                location_scores=copy.deepcopy(self.last_scores),
                location_heads=copy.deepcopy(self.last_batch),
                upload=copy.deepcopy(self.last_radio), action=copy.deepcopy(action)))
            return action
        def evidence(self):
            evidence = super().evidence()
            evidence.pop('upload_nontrivial_heads', None)  # misleading inherited label
            evidence.update(interface='v7-application-traditional-public-only-proposal-v1',
                eligible_upload_decisions=self.eligible_upload_decisions,
                single_candidate_upload_decisions=self.single_candidate_upload_decisions,
                true_competition_upload_decisions=self.true_competition_upload_decisions,
                upload_counter_definition='eligible>=1 nonNone; single==1; truecompetition>=2; None is pause',
                public_policy_trace=self.public_policy_trace,
                cost_contract='same timed shared guard, feature/scalar/upload/action/log work; fixed4+1 all policies; actual wall/CPU retained',
                learned_components=False, novelty_claim=False)
            return evidence
    if (family, upload_rule) not in POLICIES:
        raise ValueError('not one of seven unique mature controls')
    return ApplicationBaseline()


def prospective_first_panel(paired_development_seeds):
    """Return specs only: two seeds must be fresh assigned development streams.

    Two app-cost calls are a separate prerequisite. 28 calls are diagnostic,
    not confirmation. All policies share the same seed/config for each app.
    """
    seeds = list(paired_development_seeds)
    if len(seeds) != 2 or any(type(s) is not int for s in seeds) or len(set(seeds)) != 2:
        raise ValueError('exactly two distinct integer paired development seeds')
    return [dict(app=app, rho=.6, users=20, jobs_per_user=10, seed=seed,
                 family=family, upload_rule=rule, cost_only=False)
            for app in ('MOBILENET','GRAY') for seed in seeds for family,rule in POLICIES]


def run_target(spec, *, generator_source_sha256, persist_private_evidence):
    """ONE charged target, callable only after external execution gates open.

    No budget/lock/cgroup/thread changes here. Existing runner must preflight,
    reserve one ordinary unit and immutable source/config manifest, cap resources,
    save failures and account wait4. persist_private_evidence must append/fsync
    in run-owned evidence storage. This function does not approve those gates.
    """
    from simulator.v7_application_workload import build_application, private_config_to_wire
    from simulator.v7_joint_env import V7JointStepper
    if not callable(persist_private_evidence):
        raise ValueError('durable evidence writer required')
    expected = {'app','rho','users','jobs_per_user','seed','family','upload_rule','cost_only'}
    if set(spec) != expected or type(spec['cost_only']) is not bool:
        raise ValueError('explicit one-target spec required')
    if spec['rho'] not in (.2, .6, .9):
        raise ValueError('outside prospectively frozen light/medium/heavy load set')
    if spec['cost_only'] and (spec['family'],spec['upload_rule']) != ('ALL_LOCAL','M0_COMMON'):
        raise ValueError('cost-only uses deduplicated ALL_LOCAL')
    cfg = build_application(spec['seed'], spec['app'], spec['rho'], spec['users'],
        spec['jobs_per_user'], record_trace=True, generator_source_sha256=generator_source_sha256)
    _validate_application_law(cfg['public_model'])
    recipe = private_config_to_wire(cfg,generator_source_sha256=generator_source_sha256)
    persist_private_evidence('physical_config_recipe', recipe)
    persist_private_evidence('target_spec', dict(spec))
    actor = make_application_policy(spec['family'], spec['upload_rule'])
    env = V7JointStepper(cfg, seed=spec['seed'])  # identical invocation guard for ALL_LOCAL
    try:
        env.start_episode()
        total_reward = F(0)
        advance_calls = 0
        advances_without_controller_invocation = 0
        payload_intervals = []  # evaluator-only, NEVER a policy input
        previous_upload = {jid:j['upload'] for jid,j in env.jobs.items()}
        while not (env.terminated or env.truncated):
            start = env.t
            outcome = env.advance(actor)  # evaluator rewards never reach actor
            total_reward += outcome['reward']
            advance_calls += 1
            advances_without_controller_invocation += int(outcome['controller_invocations'] == 0)
            delta = {str(jid):float(j['upload']-previous_upload[jid])
                     for jid,j in env.jobs.items() if j['upload'] != previous_upload[jid]}
            if delta:
                payload_intervals.append(dict(start_ms=start,end_ms=env.t,uploaded_bytes_delta=delta))
            previous_upload = {jid:j['upload'] for jid,j in env.jobs.items()}
        result = env.episode_result()
        if -total_reward * len(env.jobs) != env.holding:
            raise AssertionError('advance reward/whole holding identity')
        if result['required_jobs'] != 200:
            raise AssertionError('required jobs mismatch')
        # Holding integral equals sum of all released ages at closed workload;
        # CENSORED remains censored with mean_flow None, never terminal zero.
        if result['end_ms'] >= cfg['arrival_window_ms']:
            if sum(j['flow_ms'] for j in result['per_job']) != result['holding_job_ms']:
                raise AssertionError('all-job flow identity')
        if result['status'] != 'COMPLETE' and result['mean_flow_ms'] is not None:
            raise AssertionError('censored completed mean is illegal')
        transitions = []
        selected = None
        seen_selected = set()
        for decision in result['decisions']:
            if not decision.get('committed'):
                continue
            current = decision['validated_action']['uplink_job_id']
            if current != selected:
                kind = ('pause' if current is None else
                        ('switch' if selected is not None else
                         ('resume' if current in seen_selected else 'start')))
                transitions.append(dict(time_ms=decision['committed_ms'],kind=kind,
                    previous_job_id=selected,selected_job_id=current))
            if current is not None:
                seen_selected.add(current)
            selected = current
        result['committed_upload_selection_transitions'] = transitions
        result['actual_payload_intervals'] = payload_intervals
        result['upload_transition_limit'] = 'committed selection transitions, not proof of positive payload; correlate with actual_payload_intervals (10ms windows) and full physical trace'
        result['policy_evidence'] = actor.evidence()
        result['proposal_scope'] = 'cost/correctness' if spec['cost_only'] else 'paired development diagnostic'
        # Original decisions show proposal, fresh validation and commit. The
        # full physics trace preserves payload slots; effective pause/resume/
        # switching is adjudicated against these records, never proposal counts.
        result['upload_evidence_contract'] = 'public policy trace + decisions(proposed/validated/committed) + complete physics trace; actual payload competition not inferred from mask alone'
        execution = result['execution_contract']
        summary = dict(status=result['status'], required_jobs=result['required_jobs'],
            ordinary_units=1, physical_episodes=1, counterfactual_branches=0,
            training_starts=0, training_steps=0,
            holding_job_ms=result['holding_job_ms'], mean_flow_ms=result['mean_flow_ms'],
            restricted_mean_lower_bound_ms=result['restricted_mean_lower_bound_ms'],
            reward_sum_exact=dict(numerator=total_reward.numerator,denominator=total_reward.denominator),
            reward_holding_identity_checked=True, environment_advance_calls=advance_calls,
            environment_steps=execution['environment_steps'],
            physical_ticks=execution['internal_physical_ticks'],
            controller_invocations=execution['controller_invocations'],
            location_heads=execution['location_heads'],
            location_actions=execution['location_heads'],
            committed_location_heads=execution['committed_location_heads'],
            upload_policy_invocations=actor.upload_heads,
            upload_proposals=sum(d['proposed_action']['uplink_job_id'] is not None for d in result['decisions']),
            eligible_upload_decisions=actor.eligible_upload_decisions,
            single_candidate_upload_decisions=actor.single_candidate_upload_decisions,
            true_competition_upload_decisions=actor.true_competition_upload_decisions,
            advances_without_controller_invocation=advances_without_controller_invocation,
            no_action_advances=advances_without_controller_invocation,
            physical_commits=execution['physical_commits'],
            control_clock='FIXED_5MS common4+1; actual timing recorded only, no actual-clock performance claim',
            learned_components=False, novelty_claim=False)
        persist_private_evidence('full_result', result)
        persist_private_evidence('result', summary)
        return result
    except BaseException as error:
        persist_private_evidence('failed_target', dict(error_type=type(error).__name__,
            error=str(error), time_ms=env.t, policy_evidence=actor.evidence(),
            decisions=copy.deepcopy(env.decisions), trace=copy.deepcopy(env.trace)))
        raise


GENERATOR_FILES = (
    'simulator/v7_application_workload.py', 'simulator/v7_lazy_radio.py',
    'simulator/v5_kernel.py', 'simulator/v5_workload.py', 'simulator/v6_workload.py',
)


def verify_source_manifest(spec, root):
    """Real file bytes; generator digest is canonical path->SHA mapping."""
    from pathlib import Path
    root = Path(root).resolve()
    def actual(relative):
        path = (root / relative).resolve()
        if not path.is_relative_to(root) or path.is_symlink():
            raise ValueError('source dependency must be inside project')
        return hashlib.sha256(path.read_bytes()).hexdigest()
    declared = spec['generator_dependencies']
    if set(declared) != set(GENERATOR_FILES):
        raise ValueError('exact generator dependency set required')
    observed = {relative:actual(relative) for relative in GENERATOR_FILES}
    if declared != observed or _hash(observed) != spec['generator_source_sha256']:
        raise ValueError('actual generator dependency identity mismatch')
    mandatory = set(GENERATOR_FILES) | {
        'scripts/v7_application_benchmark.py','baselines/v7_policies.py',
        'baselines/v6_policies.py','baselines/v5_simple_controls.py',
        'methods/v6_features.py','simulator/v6_env.py','simulator/v7_joint_env.py',
        'simulator/v7_public_api.py','simulator/v7_fast.py',
    }
    if not mandatory <= set(spec['source_inputs']):
        raise ValueError('missing full controller/physics source identities')
    for relative, expected in spec['source_inputs'].items():
        if actual(relative) != expected:
            raise ValueError('source/calibration identity mismatch: '+relative)
    return observed


class DurableEvidenceWriter:
    """Exclusive run-owned directory and exclusive fsynced JSON records."""
    def __init__(self, out):
        import os
        from pathlib import Path
        self.out = Path(out)
        self.out.mkdir(exist_ok=False)
        self._sync_directory(self.out.parent)
    @staticmethod
    def _sync_directory(directory):
        import os
        fd = os.open(directory, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
    def __call__(self, name, value):
        import os
        if name not in {'physical_config_recipe','target_spec','full_result','result','failed_target','source_manifest','run_spec'}:
            raise ValueError('unrecognized evidence filename')
        with (self.out/(name+'.json')).open('x', encoding='utf-8') as stream:
            json.dump(value,stream,sort_keys=True,indent=2,allow_nan=False)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
        self._sync_directory(self.out)


def main():
    import argparse
    from pathlib import Path
    if not __debug__:
        raise RuntimeError('optimized Python disables required simulator invariants')
    parser = argparse.ArgumentParser(description='One gated V7 application physical episode')
    parser.add_argument('spec', type=Path)
    parser.add_argument('out', type=Path)
    args = parser.parse_args()
    spec = json.loads(args.spec.read_text())
    if spec.get('launch_authorized') is not True:
        raise RuntimeError('SOURCE ONLY: launch is held pending independent exact reviews and runner gates')
    if (spec.get('phase'),spec.get('operation')) != ('V7','application_benchmark'):
        raise ValueError('wrong target operation')
    for key,value in {'physical_episodes':1,'ordinary_units':1,'counterfactual_branches':0,'training_starts':0,'training_steps':0}.items():
        if type(spec.get(key)) is not int or spec[key] != value:
            raise ValueError('one physical episode accounting required: '+key)
    if (spec.get('cpu_limit_seconds'),spec.get('wall_limit_seconds'),spec.get('memory_mib'),spec.get('logical_cpus')) != (180,240,1024,1):
        raise ValueError('unreviewed resource protection limits')
    if spec['target']['cost_only'] is not True and spec.get('panel_authorized') is not True:
        raise RuntimeError('paired panel requires separate explicit approval')
    root = Path(__file__).resolve().parents[1]
    verify_source_manifest(spec,root)
    # Outer runner owns lock, fresh admission, affinity/rlimits/timeout and
    # cumulative accounting. CLI flags cannot stand in for those safeguards.
    writer = DurableEvidenceWriter(args.out)
    writer('run_spec',spec)
    writer('source_manifest',dict(generator_dependencies=spec['generator_dependencies'],
        generator_source_sha256=spec['generator_source_sha256'],source_inputs=spec['source_inputs']))
    run_target(spec['target'],generator_source_sha256=spec['generator_source_sha256'],
        persist_private_evidence=writer)


if __name__ == '__main__':
    main()
