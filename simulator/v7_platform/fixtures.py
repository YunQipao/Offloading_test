"""PROPOSED repeatable fixtures, NEVER executed during source drafting.

Caller is reviewed charged runner. register(kind,case) must durably allocate an
ordinary/CF ID BEFORE construction/propagation. No fallback/no hidden episodes.
Each case starts exactly ONE ordinary episode; replay additionally uses TWO CF.
Actor factory must return fresh stateful public-only causal policy objects.
"""
import copy
import random
from fractions import Fraction
from .stepping import JointEpisode
from .private_clone import safe_clone, physical_projection
from .public_bridge import public_view, PROTOCOL
from .clock_config import with_clock

def run_case(case, config, actor_factory, register):
    if config['public_model']['v6_cost_regime'] != 'FIXED_5MS':
        raise ValueError('fixtures require frozen fixed clock')
    if case not in ('public_boundary','fixed_step','clone_replay','lazy_clone','clock_metadata'):
        raise ValueError('unknown bounded case')
    ordinary_id = register('ordinary', case)
    if not ordinary_id: raise RuntimeError('durable registration required')
    episode = JointEpisode(config)
    register.attach(ordinary_id,episode)
    actor = actor_factory()
    if case == 'public_boundary':
        raw = episode._env.observation()
        view = public_view(raw)
        from .public_bridge import as_legacy_observation
        assert as_legacy_observation(view) == raw
        assert all(view['public_model'][k] == raw['public_model'][k] for k in PROTOCOL)
        for key,value in (('unknown_static_constant',1),('v6_law_sha256','0'*64)):
            invalid = copy.deepcopy(raw); invalid['public_model'][key] = value
            try: public_view(invalid)
            except ValueError: pass
            else: raise AssertionError('unknown/corrupt law accepted')
        guard = episode._env.public_policy_guard
        def mutate_mask(actor_view):
            actor_view['upload_choices'].append(999999)
            return dict(assignments=[],uplink_job_id=999999)
        guard.policy = mutate_mask
        try:
            try: guard(raw)
            except ValueError: pass
            else: raise AssertionError('actor mutation changed protected legality')
        finally: guard.policy = None
        poisoned = copy.deepcopy(raw); poisoned['public_model']['bucket_ms'] = 17
        try: public_view(poisoned)
        except ValueError: pass
        else: raise AssertionError('private key accepted')
        # Different evaluator-only values cannot affect identical delivered raw.
        changed, teacher = safe_clone(episode, actor)
        for worker in changed._env.workers.values(): worker['bucket'] = Fraction(0)
        assert public_view(changed._env.observation()) == view
        assert actor(copy.deepcopy(view)) == teacher(copy.deepcopy(view))
    elif case == 'fixed_step':
        old = episode._env.holding
        ticks = episode._env.physical_ticks
        reward, done, truncated, info = episode.step(actor)
        assert reward == -Fraction(episode._env.holding-old,len(episode._env.jobs))
        assert info['physical_ticks'] == episode._env.physical_ticks-ticks
        assert episode.counts['advances'] == 1
        assert episode.counts['upload_heads'] == info['controller_invocations']
        # Trainer/eval use exactly the SAME step implementation and callback.
        # Paired whole-episode equality is the clone_replay case, not this case.
    elif case in ('clone_replay','lazy_clone'):
        episode.step(actor)  # FIXED commit at5 completed before boundary10
        rng = random.getstate()
        left_id = register('counterfactual',case+'/left')
        if not left_id: raise RuntimeError('left CF registration required before clone')
        left, lp = safe_clone(episode, actor)
        right_id = register('counterfactual',case+'/right')
        if not right_id or right_id == left_id: raise RuntimeError('unique right CF registration required before clone')
        right, rp = safe_clone(episode, actor)
        assert random.getstate() == rng
        if case == 'lazy_clone':
            original = episode._env.cfg['network']['uplink_series']['0']
            branch = left._env.cfg['network']['uplink_series']['0']
            before = len(original._rates)
            index = min(len(branch)-1, before+2)
            value = branch[index]
            assert len(original._rates) == before
            assert value == right._env.cfg['network']['uplink_series']['0'][index]
        ids = [left_id,right_id]
        rewards = [Fraction(),Fraction()]
        # Exactly two physical branches, identical inherited keyed future.
        for index,(branch,policy) in enumerate(((left,lp),(right,rp))):
            register.attach(ids[index],branch)
            while not (branch._env.terminated or branch._env.truncated):
                reward,_,_,_ = branch.step(policy); rewards[index] += reward
                register.progress()
        assert rewards[0] == rewards[1]
        assert physical_projection(left) == physical_projection(right)
        # Teacher objects may contain unequal-by-identity helper instances;
        # paired proposed actions are checked in the complete physical projection.
    else:
        fixed = with_clock(config)
        actual = with_clock(config,'ACTUAL_WALL')
        assert fixed['public_model'] == config['public_model']
        timing = {'public_model','fixed_decision_latency_ms','fixed_late_validation_latency_ms',
                  'v6_law_sha256','v7_model_sha256'}
        for key in config.keys()-timing:
            if key != 'network': assert actual[key] == config[key]
        assert actual['jobs'] == config['jobs'] and actual['edges'] == config['edges']
        # All network paths/recipes match without materializing a sampled stream.
        for user,path in config['network']['uplink_series'].items():
            assert path.recipe() == actual['network']['uplink_series'][user].recipe()
    return dict(case=case,ordinary_id=ordinary_id,status='PASS',
                ordinary_count=1,counterfactual_count=2 if case in ('clone_replay','lazy_clone') else 0)


def direct_driver_equivalence(config, actor_factory, register):
    """ONE ordinary wrapper + ONE separately registered CF direct-reference.

    Same policy/public rights and frozen clock; no old saved full observations
    assumed. Original driver reference is a real additional physical branch.
    """
    from simulator.v7_joint_env import V7JointStepper
    ordinary_id = register('ordinary','direct_driver_equivalence')
    if not ordinary_id: raise RuntimeError('ordinary registration required')
    wrapper = JointEpisode(config)
    register.attach(ordinary_id,wrapper)
    branch_id = register('counterfactual','direct_driver_equivalence/original')
    if not branch_id: raise RuntimeError('CF registration required')
    original = V7JointStepper(config)
    original.start_episode()
    reference_holder = copy.copy(wrapper); reference_holder._env = original
    register.attach(branch_id,reference_holder)
    actor, reference_actor = actor_factory(),actor_factory()
    rewards = [Fraction(),Fraction()]
    while not (wrapper._env.terminated or wrapper._env.truncated):
        reward,_,_,_ = wrapper.step(actor); rewards[0] += reward
        register.progress()
    while not (original.terminated or original.truncated):
        outcome = original.advance(lambda raw: reference_actor(public_view(raw)))
        rewards[1] += outcome['reward']
        register.progress()
    reference_holder = copy.copy(wrapper); reference_holder._env = original
    assert rewards[0] == rewards[1]
    assert physical_projection(wrapper) == physical_projection(reference_holder)
    return dict(status='PASS',ordinary_id=ordinary_id,branch_id=branch_id,
                ordinary_count=1,counterfactual_count=1)


def baseline_public_stream_equivalence(config, family, upload_rule, register):
    """ONE ordinary, no physical CF; compare causal actors on actual stream.

    Run once per declared family/rule pair. Matching every invocation action
    under this shared stream is tested, including report-history accumulation.
    No hypothetical saved full public observations claimed.
    """
    from scripts.v7_application_benchmark import make_application_policy
    from .actor_only_baseline import ActorOnlyBaseline
    from .public_bridge import as_legacy_observation
    ordinary_id = register('ordinary','thin_legacy/'+family+'/'+upload_rule)
    if not ordinary_id: raise RuntimeError('ordinary registration required')
    episode = JointEpisode(config)
    register.attach(ordinary_id,episode)
    thin = ActorOnlyBaseline(family,upload_rule)
    legacy = make_application_policy(family,upload_rule)
    calls = 0
    def compare(view):
        nonlocal calls
        thin_action = thin(copy.deepcopy(view))
        legacy_action = legacy(as_legacy_observation(view))
        assert thin_action == legacy_action
        calls += 1
        return thin_action
    while not (episode._env.terminated or episode._env.truncated):
        episode.step(compare)
        register.passive_actor_calls = calls
        register.progress()
    return dict(status='PASS',ordinary_id=ordinary_id,invocations=calls,
                ordinary_count=1,counterfactual_count=0)
