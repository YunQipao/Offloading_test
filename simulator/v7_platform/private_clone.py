"""PROPOSED evaluator-only exact deepcopy, no actor-facing snapshot API.

No reconstruction from observation, no suffix resampling, no global RNG use.
A branch registrar MUST allocate a CF ID before constructing each CF clone.
Only FIXED5 deterministic AVG_EFT/M0 ActorOnlyBaseline is in review scope.
"""
import copy
import random

def safe_clone(episode, causal_teacher):
    from .actor_only_baseline import ActorOnlyBaseline
    env = episode._env
    if (env.cfg['public_model']['v6_cost_regime'] != 'FIXED_5MS' or
        env.cfg.get('fixed_decision_latency_ms') != 4 or
        env.cfg.get('fixed_late_validation_latency_ms') != 1 or
        env.terminated or env.truncated or env.pending_action is not None):
        raise RuntimeError('clone requires live FIXED4+1 boundary without pending_action')
    if (type(causal_teacher) is not ActorOnlyBaseline or
        causal_teacher.family != 'AVG_EFT' or causal_teacher.upload_rule != 'M0_COMMON'):
        raise TypeError('only exact deterministic ActorOnlyBaseline AVG_EFT/M0 teacher reviewed')
    if (not env.started or not env.boundary_finalized or
        env.t % env.cfg['decision_interval_ms'] or
        env.public_policy_guard.policy is not None):
        raise RuntimeError('clone only at finalized public boundary outside callback')
    # One memo preserves config/radio caches, latent state, teacher history and
    # physical aliases. Pending-control, ACTUAL and arbitrary/RL RNG cloning
    # are rejected/unreviewed; Python random check is no Torch RNG guarantee.
    if not hasattr(causal_teacher, '__dict__'):
        raise TypeError('teacher must be an explicit stateful object')
    global_state = random.getstate()
    pair = copy.deepcopy((episode, causal_teacher))
    if random.getstate() != global_state:
        raise RuntimeError('deepcopy unexpectedly consumed process-global RNG')
    if pair[0]._env.public_policy_guard.policy is not None:
        raise RuntimeError('copied callback leakage')
    return pair

def physical_projection(episode):
    """Evaluator comparison: exclude measured wall/CPU only, keep all physics."""
    env = episode._env
    def clean(x):
        if isinstance(x, dict):
            return {k: clean(v) for k,v in x.items()
                    if k not in ('wall_ns','cpu_ns','late_validation_wall_ns','late_validation_cpu_ns')}
        if isinstance(x, list): return [clean(v) for v in x]
        return x
    return clean(env.episode_result())
