#!/usr/bin/env python3
"""PRIVATE exact C2 cost triage. Author source; no review or run approval.

One shared exact Bellman kernel; modes change ONLY action set/value memo key.
No physical/model calls at import. Immutable D0 is the sole transition/executor.
"""
import argparse
from fractions import Fraction
import hashlib
from itertools import permutations
import json
import os
from pathlib import Path
import resource
import sys
import time

import recovery_b_rev2 as b

BASE_SHA256 = 'd0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee'
MODES = ('exact_full', 'exact_action_only', 'exact_joint_quotient')
STATE_CAP = 150000
TRANSITION_CAP = 500000
ACTION_CAP = 500000
KEY_CAP = 1000000
GROUP = tuple(tuple(p) + (3, 4, 5) for p in permutations((0, 1, 2)))
WRAPPER_FIELDS = frozenset(('kind', 'idea_id', 'hypothesis_id', 'label', 'entry',
    'single_process_reviewed', 'data_version', 'data_files', 'seed',
    'budget_run_units', 'cpu_limit_seconds', 'wall_limit_seconds', 'memory_mib',
    'gpu', 'payload'))
PAYLOAD_FIELDS = frozenset(('idea', 'case', 'policy', 'cpu', 'deadlines',
    'loss_scenarios', 'realized_scenario', 'opportunities', 'feedback_delay',
    'object_packets', 'horizon', 'reference_state_cap'))


def unique_object(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError('duplicate JSON object key')
        out[key] = value
    return out


def validate(wrapper):
    """Exact C2-only whitelist, including scalar types (no bool/int aliases)."""
    if type(wrapper) is not dict or set(wrapper) != WRAPPER_FIELDS:
        raise ValueError('unexpected wrapper fields')
    p = wrapper['payload']
    if type(p) is not dict or set(p) != PAYLOAD_FIELDS or p.get('policy') not in MODES:
        raise ValueError('unexpected payload fields/mode')
    expected = {'idea': 'B2-B2-rev2', 'case': 'C2-DENSE-2', 'policy': p['policy'],
        'cpu': [3, 4, 4, 4], 'deadlines': [30, 30], 'feedback_delay': 4,
        'loss_scenarios': [[], [0, 1]], 'realized_scenario': 1,
        'object_packets': [3, 1, 1, 1], 'opportunities': list(range(20)),
        'horizon': 48, 'reference_state_cap': STATE_CAP}
    # Canonical JSON equality enforces nested scalar types, list shape and values.
    if b.canonical(p) != b.canonical(expected):
        raise ValueError('unregistered C2 science or scalar type')
    expected_wrapper = {'kind': 'experiment', 'idea_id': 'B2-B2',
        'hypothesis_id': 'C2-DENSE-2', 'label': 'C2-DENSE-2-' + p['policy'],
        'entry': 'prototypes/v3_exact_quotient.py', 'single_process_reviewed': True,
        'data_version': 'none', 'data_files': [], 'seed': 0, 'budget_run_units': 1,
        'cpu_limit_seconds': 60, 'wall_limit_seconds': 75, 'memory_mib': 1024,
        'gpu': False, 'payload': expected}
    if b.canonical(wrapper) != b.canonical(expected_wrapper):
        raise ValueError('unregistered resources/metadata or missing Director review attestation')


def rational(value):
    value = Fraction(value)
    return {'numerator': value.numerator, 'denominator': value.denominator, 'value': float(value)}


def stats_template():
    return {'states': {'reference': 0, 'rollout': 0, 'selector': 0},
        'model_transitions': {'reference': 0, 'belief_filter': 0},
        'physical_tick_transitions': 0, 'actual_decision_cpu_seconds': 0.0,
        'key_calls': 0, 'canonical_permutations': 0, 'action_evaluations': 0,
        'cache_hits': 0, 'cache_misses': 0,
        'hit_kind': {'identical_labeled_belief': 0, 'suffix_atom_merge': 0, 'common_packet_orbit': 0},
        'unmerged_atoms_keyed': 0, 'merged_atoms_keyed': 0,
        'key_cpu_seconds': 0.0, 'canonicalization_cpu_seconds': 0.0,
        'rational_branch_cpu_seconds': 0.0, 'transition_cpu_seconds': 0.0,
        'belief_filter_cpu_seconds': 0.0,
        'state_cap': STATE_CAP, 'transition_cap': TRANSITION_CAP,
        'action_cap': ACTION_CAP, 'key_cap': KEY_CAP}


def permute_state(state, permutation):
    """old packet ID -> new ID; absolute clock, CPU and app identity stay fixed."""
    tr, rx = [0]*6, [0]*6
    for old, new in enumerate(permutation):
        tr[new], rx[new] = state[1][old], state[2][old]
    pending = tuple(sorted((when, permutation[packet], status)
                           for when, packet, status in state[6]))
    return (state[0], tuple(tr), tuple(rx), state[3], state[4], state[5],
            pending, state[7], state[8])


class Planner(b.Planner):
    """Original-ID D0 beliefs at interfaces; ONLY memo values use the quotient.

    The finite original scenarios have equal prior mass and deterministic
    observations. Retaining those atoms in the transition interface is an exact
    expansion of the normalized weighted measure; canonical keys sum fractions.
    There are no cached actions and no independent per-atom permutations.
    """
    def __init__(self, model, stats):
        super().__init__(model, stats)
        self.mode = model['policy']
        self.values = {}
        self.witnesses = {}  # audit only, never used to choose/lift an action
        self.decision_seconds = []
        self.decision_audit = []

    def key(self, belief):
        started = time.process_time()
        try:
            if self.stats['key_calls'] >= KEY_CAP:
                raise b.Incomplete('key cap reached; no replacement value')
            self.stats['key_calls'] += 1
            if self.mode != 'exact_joint_quotient':
                return belief, None
            canonical_started = time.process_time()
            try:
                weights = {}
                mass = Fraction(1, len(belief))
                for scenario, state in belief:
                    suffix = tuple(t for t in self.model['loss_scenarios'][scenario]
                                   if t >= state[0])
                    atom = (state, suffix)
                    weights[atom] = weights.get(atom, Fraction(0)) + mass
                # Full weighted JOINT atoms, retaining every full D0 state field.
                identity = tuple(sorted((state, suffix, w.numerator, w.denominator)
                                        for (state, suffix), w in weights.items()))
                self.stats['unmerged_atoms_keyed'] += len(belief)
                self.stats['merged_atoms_keyed'] += len(identity)
                candidates = []
                for permutation in GROUP:
                    # SAME permutation for all atoms; suffix and weights unchanged.
                    candidates.append(tuple(sorted((permute_state(state, permutation),
                        suffix, num, den) for state, suffix, num, den in identity)))
                    self.stats['canonical_permutations'] += 1
                return min(candidates), identity
            finally:
                self.stats['canonicalization_cpu_seconds'] += time.process_time()-canonical_started
        finally:
            self.stats['key_cpu_seconds'] += time.process_time()-started

    def eligible(self, obs):
        legal = b.actions(obs, self.model)
        if self.mode == 'exact_full' or legal == (-1,):
            return legal
        representatives = {}
        for packet in legal:
            klass = (b.PACKET_OBJECT[packet], obs[1][packet])
            representatives.setdefault(klass, packet)  # D0 legal IDs ascending
        return tuple(sorted(representatives.values()))

    def branches(self, belief, action, purpose):
        started = time.process_time()
        groups, charge = {}, Fraction(0)
        try:
            mass = Fraction(1, len(belief))
            for scenario, state in belief:
                if sum(self.stats['model_transitions'].values()) >= TRANSITION_CAP:
                    raise b.Incomplete('combined model/filter transition cap reached')
                self.stats['model_transitions'][purpose] += 1
                transition_started = time.process_time()
                try:
                    nxt, cost = b.transition(state, action,
                        self.model['loss_scenarios'][scenario], self.model)
                finally:
                    self.stats['transition_cpu_seconds'] += time.process_time()-transition_started
                rational_started = time.process_time()
                charge += mass * cost
                self.stats['rational_branch_cpu_seconds'] += time.process_time()-rational_started
                # Crucially: partition ORIGINAL observations BEFORE any value key.
                groups.setdefault(b.observation(nxt), []).append((scenario, nxt))
            return charge, tuple(tuple(group) for group in groups.values())
        finally:
            if purpose == 'belief_filter':
                self.stats['belief_filter_cpu_seconds'] += time.process_time()-started

    def q(self, belief, action):
        if self.stats['action_evaluations'] >= ACTION_CAP:
            raise b.Incomplete('action cap reached')
        self.stats['action_evaluations'] += 1
        immediate, groups = self.branches(belief, action, 'reference')
        result = immediate
        for group in groups:
            future = self.value(group)
            started = time.process_time()
            result += Fraction(len(group), len(belief)) * future
            self.stats['rational_branch_cpu_seconds'] += time.process_time()-started
        return result

    def value(self, belief):
        obs = self.obs(belief)  # D0 common observation + horizon checks even on hits
        key, suffix_identity = self.key(belief)
        if key in self.values:
            self.stats['cache_hits'] += 1
            old_belief, old_suffix = self.witnesses[key]
            kind = ('identical_labeled_belief' if old_belief == belief else
                    'suffix_atom_merge' if old_suffix == suffix_identity else 'common_packet_orbit')
            self.stats['hit_kind'][kind] += 1
            return self.values[key]
        self.stats['cache_misses'] += 1
        if self.stats['states']['reference'] >= STATE_CAP:
            raise b.Incomplete('state cap reached; no truncated answer')
        self.stats['states']['reference'] += 1  # includes terminal, all three modes
        value = Fraction(0) if b.terminal(obs) else min(
            self.q(belief, action) for action in self.eligible(obs))
        self.values[key] = value  # VALUES ONLY. No original-ID action memo.
        self.witnesses[key] = (belief, suffix_identity)
        return value

    def choose(self, belief):
        started = time.process_time()
        try:
            obs = self.obs(belief)
            self.stats['states']['selector'] += 1
            if b.terminal(obs):
                return -1, ()
            scores = tuple((action, self.q(belief, action)) for action in self.eligible(obs))
            # Re-score original legal representatives through value memo; never
            # replay canonical-label actions. Exact Fraction ties use original IDs.
            chosen, value = min(scores, key=lambda pair: (pair[1], pair[0]))
            if chosen not in b.actions(obs, self.model):
                raise ValueError('illegal original-ID lift')
            self.decision_audit.append({'tick': obs[0], 'action': chosen,
                'representative_scores': [{'action': a, 'value': rational(v)} for a, v in scores],
                'legal_original_ids': list(b.actions(obs, self.model)),
                'joint_posterior': [{'scenario': k, 'weight': rational(Fraction(1, len(belief)))}
                                    for k, _ in belief]})
            # D0 JSON event field uses numeric scores; exact scores retained above.
            return chosen, tuple((a, float(v)) for a, v in scores)
        finally:
            self.decision_seconds.append(time.process_time()-started)

    def expected(self, belief):
        raise RuntimeError('separate expected-policy solve prohibited; reuse root value')


def resource_evidence():
    if not sys.platform.startswith('linux') or not hasattr(os, 'sched_getaffinity'):
        raise ValueError('Linux affinity/rlimit enforcement required')
    affinity = sorted(os.sched_getaffinity(0))
    cpu, address = resource.getrlimit(resource.RLIMIT_CPU), resource.getrlimit(resource.RLIMIT_AS)
    if len(affinity) != 1 or any(v <= 0 or v > 60 for v in cpu) \
            or any(v <= 0 or v > 1024**3 for v in address):
        raise ValueError('unverified one-core/CPU60/address-space1GiB enforcement')
    threads = {name: os.environ.get(name) for name in
        ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS')}
    if any(v != '1' for v in threads.values()) or os.environ.get('CUDA_VISIBLE_DEVICES') != '':
        raise ValueError('thread/GPU environment caps not verified')
    return {'affinity': affinity, 'rlimit_cpu': cpu, 'rlimit_as': address,
            'thread_environment': threads, 'gpu_visible': '', 'pid': os.getpid()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    config, output = Path(args.config), Path(args.output)
    if not config.is_absolute() or not output.is_absolute() or output.exists() \
            or output == config or output.is_symlink():
        raise ValueError('absolute config and fresh distinct output required')
    started, wall_started = time.process_time(), time.monotonic()
    result = {'schema': 'v3-exact-cost-triage-v1', 'status': 'PARTIAL', 'events': [],
        'actual_evaluation_calls': 0, 'solver_instantiations': 0, 'cold_root_solve_calls': 0,
        'charged_solver_units': 1, 'planner': stats_template(),
        'ordering': 'one cold exact root solve; reuse its value; at most one physical D0 execution',
        'expected_policy_evaluation_calls': 0}
    planner = None
    try:
        base_path = Path(b.__file__).resolve()
        if base_path != Path(__file__).resolve().with_name('recovery_b_rev2.py') \
                or b.sha(base_path.read_bytes()) != BASE_SHA256:
            raise ValueError('immutable sibling D0 location/hash mismatch')
        raw = config.read_bytes()
        wrapper = json.loads(raw, object_pairs_hook=unique_object)
        validate(wrapper)
        result['resource_enforcement'] = resource_evidence()
        payload = wrapper['payload']
        source_hash = b.sha(Path(__file__).read_bytes())
        identity = {'adapter': source_hash, 'D0': BASE_SHA256}
        result.update({'config_sha256': b.sha(raw), 'input_sha256': b.sha(b.canonical(payload)),
            'code_sha256': source_hash, 'base_code_sha256': BASE_SHA256, 'code_identity': identity,
            'case': payload['case'], 'policy': payload['policy'], 'idea': payload['idea'],
            'evaluation_identity': b.sha(b.canonical({'code': identity, 'payload': payload})),
            'evidence_level': 'seen C2 synthetic development cost triage; no novelty/deployment claim'})
        model = {k: v for k, v in payload.items() if k != 'realized_scenario'}
        planner = Planner(model, result['planner'])
        result['solver_instantiations'] += 1
        root_started = time.process_time()
        result['cold_root_solve_calls'] += 1
        try:
            value = planner.value(planner.root())
        finally:
            result['cold_root_cpu_seconds'] = time.process_time()-root_started
            result['cold_root_counters'] = json.loads(json.dumps(result['planner']))
            result['cold_root_cache_entries'] = len(planner.values)
        result['prior_expected_sum_completion_exact'] = rational(value)
        result['prior_expected_sum_completion'] = float(value)
        result['historical_C2_exact_reference'] = rational(Fraction(57, 2))
        if value != Fraction(57, 2):
            raise ValueError('QUALITY MISMATCH: exact complete root value differs from 28.5')
        # This is the only physical environment call site; same solver/cache.
        b.execute(model, payload['loss_scenarios'][payload['realized_scenario']], result, planner)
        if result['actual_evaluation_calls'] != 1:
            raise ValueError('completed unit must have exactly one physical execution')
        result['decision_audit'] = planner.decision_audit
        result['online_selection_cpu_seconds'] = sum(planner.decision_seconds)
        result['online_first_decision_is_cold'] = False
        result['physical_last_completion'] = max(result['completion'])
        result['cpu_idle_through_physical_completion'] = max(result['completion'])-result['cpu_service']
        result['application_feedback_drain_ticks'] = result['horizon']-max(result['completion'])
        result['cpu_idle_through_public_termination'] = result.pop('cpu_idle')
        result['full_calendar_unused_capacity'] = result.pop('opportunities_idle')
        result['status'] = 'COMPLETE'
    except b.Incomplete as exc:
        result['status'], result['error'] = 'INCOMPLETE', type(exc).__name__ + ': ' + str(exc)
    except BaseException as exc:
        result['status'], result['error'] = 'FAILED', type(exc).__name__ + ': ' + str(exc)
    finally:
        result['value_cache_entries'] = len(planner.values) if planner else 0
        result['decision_audit'] = planner.decision_audit if planner else []
        result['online_decision_cpu_seconds'] = planner.decision_seconds if planner else []
        result['online_selection_cpu_seconds'] = sum(planner.decision_seconds) if planner else 0.0
        result['process_cpu_seconds'] = time.process_time()-started
        result['process_wall_seconds'] = time.monotonic()-wall_started
        usage = resource.getrusage(resource.RUSAGE_SELF)
        result['peak_rss_bytes'] = usage.ru_maxrss if sys.platform == 'darwin' else usage.ru_maxrss*1024
        result['timing_note'] = 'root includes key/canon/rational/transition CPU; sub-timers overlap; physical selection reuses root cache'
        with output.open('x') as stream:
            json.dump(result, stream, sort_keys=True, indent=2)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
    if result['status'] != 'COMPLETE':
        sys.exit(1)


if __name__ == '__main__':
    main()
