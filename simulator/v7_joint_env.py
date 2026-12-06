"""V7 invocation-time public legality boundary; physical core unchanged."""
from simulator.v7_fast import V7BufferAggregatedStepper
from simulator.v7_public_api import build_view,validate_action

class PublicPolicyGuard:
    def __init__(self):self.policy=None
    def __call__(self,observation):
        # Detach legality BEFORE a controller can mutate its input. This check
        # runs inside inherited snapshot/policy/schema timing for every policy.
        view=build_view(observation)
        return validate_action(view,self.policy(observation))

class V7JointStepper(V7BufferAggregatedStepper):
    def __init__(self,*args,**kwargs):
        self.public_policy_guard=PublicPolicyGuard()
        super().__init__(*args,**kwargs)
    def _invoke(self,policy):
        self.public_policy_guard.policy=policy
        try:return super()._invoke(self.public_policy_guard)
        finally:self.public_policy_guard.policy=None
