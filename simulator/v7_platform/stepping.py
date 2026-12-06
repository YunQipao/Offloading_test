"""PROPOSED callback interface. Actor never gets trainer reward/info or env."""
from fractions import Fraction
from .public_bridge import public_view

def _shared_stepper_class():
    from simulator.v7_joint_env import V7JointStepper
    from simulator.v7_fast import V7BufferAggregatedStepper
    from simulator.v7_public_api import validate_action
    from .public_bridge import detached
    class SharedGuard:
        def __init__(self): self.policy = None
        def __call__(self, raw):
            protected = public_view(raw)
            # Actor can mutate its own view, never the guard's legality facts.
            return validate_action(protected,self.policy(detached(protected)))
    class SharedStepper(V7JointStepper):
        def __init__(self,*args,**kwargs):
            super().__init__(*args,**kwargs)
            self.public_policy_guard = SharedGuard()
        def _invoke(self,policy):
            self.public_policy_guard.policy = policy
            try:
                # Reuse unchanged physical/accounting parent with ONE common
                # public bridge+guard, replacing only V7's old guard adapter.
                return V7BufferAggregatedStepper._invoke(self,self.public_policy_guard)
            finally: self.public_policy_guard.policy = None
    return SharedStepper

class JointEpisode:
    def __init__(self, config, *, seed=None):
        self._env = _shared_stepper_class()(config, seed)
        self._env.start_episode()
        self.counts = dict(advances=0, location_choices=0, upload_heads=0,
                           upload_choices=0, pauses=0, noop_advances=0)

    def step(self, actor):
        """Callback executes inside inherited paid snapshot/guard/schema timer.

        Full batch OR ordered subset is legal; no artificial forced bindings.
        Return reward as exact Fraction, only to trainer. No actor update here.
        """
        env = self._env
        first = len(env.decisions)
        holding = env.holding
        outcome = env.advance(actor)
        decisions = env.decisions[first:]
        assignments = sum(len(r['proposed_action']['assignments']) for r in decisions)
        choices = sum(r['proposed_action']['uplink_job_id'] is not None for r in decisions)
        self.counts['advances'] += 1
        self.counts['location_choices'] += assignments
        self.counts['upload_heads'] += len(decisions)
        self.counts['upload_choices'] += choices
        self.counts['pauses'] += len(decisions)-choices
        self.counts['noop_advances'] += int(not decisions)
        reward = -Fraction(env.holding-holding, len(env.jobs))
        assert reward == outcome['reward']
        return reward, outcome['terminated'], outcome['truncated'], dict(outcome,
            counters=dict(self.counts))  # TRAINER ONLY; do not call actor with this
