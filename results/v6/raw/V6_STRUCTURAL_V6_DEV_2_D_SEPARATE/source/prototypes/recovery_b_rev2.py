#!/usr/bin/env python3
"""B2-B2 rev2 review artifact. No execution authorization; stdlib, one process.

One executor call produces one realized trajectory. All other transitions are
pure predictions under the common public model, with separately counted work.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import time


OBJECTS = ((0, 1, 2), (3,), (4,), (5,))
PACKET_OBJECT = (0, 0, 0, 1, 2, 3)
POLICIES = ('criticality_recovery', 'last_block_first',
            'causal_two_step', 'causal_reference')
HORIZON = 48
REFERENCE_CAP = 150000


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':')).encode()


def sha(value):
    return hashlib.sha256(value).hexdigest()


class Incomplete(RuntimeError):
    """Resource/model horizon stop: never a finite substitute objective."""


# State: t, transport[6], receipt[6], CPU-status[4], running-stage,
# end-tick, pending-transport, pending-app, public-app[4].
# Transport: 0 unsent, 1 flight, 2 ACK, 3 declared loss.
# CPU/public-app: 0 not started/unreported, 1 started, 2 completed.
def initial():
    return (0, (0,) * 6, (0,) * 6, (0,) * 4, -1, -1, (), (), (0,) * 4)


def observation(state):
    # Every public feedback event also has its deterministic tick. Its order
    # within a boundary is irrelevant; transport/app status is monotone except
    # declared loss -> flight on our own known retry action.
    return (state[0], state[1], state[8])


def actions(obs, model):
    if obs[0] not in model['opportunities']:
        return (-1,)
    legal = tuple(i for i, status in enumerate(obs[1]) if status in (0, 3))
    return legal or (-1,)


def terminal(obs):
    return obs[2][1] == 2 and obs[2][3] == 2


def transition(state, action, loss_ticks, model, record=None):
    """Pure interval [t,t+1), followed by boundary normalization.

    Physical caller supplies its private loss vector. Planning callers supply
    only a hypothetical vector from the shared prior. No policy receives state.
    """
    t, transport, received, stages, running, end, pending, app_pending, public = state
    if action not in actions(observation(state), model):
        raise ValueError('illegal action or non-work-conserving idle')
    tr, rx, st, pub = map(list, (transport, received, stages, public))
    pending, app_pending = list(pending), list(app_pending)

    def emit(kind, **fields):
        if record is not None:
            record.append(dict(kind=kind, tick=t, **fields))

    incoming = -1
    if action != -1:
        retry = tr[action] == 3
        lost = not retry and t in loss_ticks
        tr[action] = 1
        pending.append((t + model['feedback_delay'], action, 3 if lost else 2))
        incoming = -1 if lost else action
        emit('packet', packet=action, object=PACKET_OBJECT[action],
             recovery=retry, lost=lost, start=t, finish=t+1, byte_units=1,
             receiver_receipt_at=None if lost else t+1)
    else:
        emit('opportunity_idle' if t in model['opportunities'] else 'no_opportunity_tick')

    t += 1
    completion_cost = 0
    if running != -1 and end == t:
        st[running] = 2
        app_pending.append((t+2, running, 2))
        emit('cpu_finish', stage=running)
        if running in (1, 3):
            completion_cost = t
        running, end = -1, -1
    if incoming != -1:
        rx[incoming] = 1
        obj = PACKET_OBJECT[incoming]
        emit('receiver_packet', packet=incoming, object=obj)
        if all(rx[packet] for packet in OBJECTS[obj]):
            emit('receiver_object_ready', object=obj)

    remaining_transport = []
    for when, packet, status in pending:
        if when == t:
            tr[packet] = status
            emit('loss' if status == 3 else 'ack', packet=packet)
        else:
            remaining_transport.append((when, packet, status))
    remaining_app = []
    for when, stage, status in app_pending:
        if when == t:
            pub[stage] = max(pub[stage], status)
            emit('application_feedback', stage=stage, status=status)
        else:
            remaining_app.append((when, stage, status))

    ready = [stage for stage in range(4) if st[stage] == 0
             and all(rx[packet] for packet in OBJECTS[stage])
             and (stage % 2 == 0 or st[stage-1] == 2)]
    if running == -1 and ready:
        running = min(ready)
        st[running] = 1
        end = t + model['cpu'][running]
        remaining_app.append((t+2, running, 1))
        emit('cpu_start', stage=running, finish=end)
    return (t, tuple(tr), tuple(rx), tuple(st), running, end,
            tuple(sorted(remaining_transport)), tuple(sorted(remaining_app)),
            tuple(pub)), completion_cost


def normal_action(obs, model, last_block=False):
    legal = actions(obs, model)
    if legal == (-1,):
        return -1

    def key(packet):
        obj = PACKET_OBJECT[packet]
        first = (obj // 2) * 2
        critical = sum(model['cpu'][stage] for stage in (first, first+1)
                       if obs[2][stage] != 2)
        retry = obs[1][packet] == 3
        last = retry and all(obs[1][other] == 2
                             for other in OBJECTS[obj] if other != packet)
        tier = (0 if last else 1 if retry else 2) if last_block else int(not retry)
        return (tier, -critical, packet)
    return min(legal, key=key)


class Planner:
    """Belief work only; contains no actual scenario or receiver state.

    Equal prior scenarios remain equally weighted after deterministic filtering.
    Beliefs are tuples of (prior-scenario-index, predicted-state). Each child
    grouping refines ONE parent's full public history; branches never rejoin
    just because their current observation matches. Memo merging identical
    sufficient beliefs does not reveal hidden information.
    """
    def __init__(self, model, stats):
        self.model, self.stats = model, stats
        self.reference_memo, self.rollout_memo = {}, {}
        self.expected_memo, self.choice_memo = {}, {}
        self.reference_scores = {}

    def root(self):
        return tuple((k, initial()) for k in range(len(self.model['loss_scenarios'])))

    def obs(self, belief):
        if not belief:
            raise ValueError('empty belief')
        obs = observation(belief[0][1])
        if any(observation(state) != obs for _, state in belief):
            raise ValueError('inhomogeneous public observation')
        if not terminal(obs) and obs[0] >= HORIZON:
            raise Incomplete('horizon 48 reached before public completion')
        return obs

    def branches(self, belief, action, purpose):
        groups, immediate = {}, 0
        for scenario, state in belief:
            nxt, cost = transition(state, action,
                                   self.model['loss_scenarios'][scenario], self.model)
            self.stats['model_transitions'][purpose] += 1
            immediate += cost
            groups.setdefault(observation(nxt), []).append((scenario, nxt))
        return immediate / len(belief), tuple(tuple(group) for group in groups.values())

    def q(self, belief, action, continuation, purpose):
        immediate, groups = self.branches(belief, action, purpose)
        return immediate + sum(len(group) / len(belief) * continuation(group)
                               for group in groups)

    def reference(self, belief):
        if belief in self.reference_memo:
            return self.reference_memo[belief]
        obs = self.obs(belief)
        self.stats['states']['reference'] += 1
        if self.stats['states']['reference'] > REFERENCE_CAP:
            raise Incomplete('reference cap 150000 exceeded; no truncated value')
        if terminal(obs):
            self.reference_memo[belief] = (0.0, -1)
            return self.reference_memo[belief]
        candidates = [(self.q(belief, action, lambda group: self.reference(group)[0],
                              'reference'), action)
                      for action in actions(obs, self.model)]
        result = min(candidates)
        self.reference_memo[belief] = result
        self.reference_scores[belief] = tuple((action, value) for value, action in candidates)
        return result

    def rollout(self, belief, remaining):
        key = (belief, remaining)
        if key in self.rollout_memo:
            return self.rollout_memo[key]
        obs = self.obs(belief)
        self.stats['states']['rollout'] += 1
        if terminal(obs):
            self.rollout_memo[key] = (0.0, -1)
            return self.rollout_memo[key]
        legal = actions(obs, self.model)
        # A forced drain tick is not a sending decision. The recursion still
        # groups observations at EVERY tick, including gaps and feedback ticks.
        choices = legal if remaining > 0 else (normal_action(obs, self.model),)
        candidates = []
        for action in choices:
            next_depth = remaining - int(action != -1 and remaining > 0)
            value = self.q(belief, action,
                           lambda group: self.rollout(group, next_depth)[0], 'rollout')
            candidates.append((value, action))
        result = min(candidates)
        self.rollout_memo[key] = result
        return result

    def choose(self, belief):
        if belief in self.choice_memo:
            return self.choice_memo[belief]
        obs = self.obs(belief)
        self.stats['states']['selector'] += 1
        policy = self.model['policy']
        if terminal(obs) or actions(obs, self.model) == (-1,):
            result = (-1, ())
        elif policy in ('criticality_recovery', 'last_block_first'):
            result = (normal_action(obs, self.model, policy == 'last_block_first'), ())
        elif policy == 'causal_reference':
            value, action = self.reference(belief)
            result = (action, self.reference_scores[belief])
        elif policy == 'causal_two_step':
            values = tuple((action, self.q(belief, action,
                                  lambda group: self.rollout(group, 1)[0], 'rollout'))
                           for action in actions(obs, self.model))
            result = (min(values, key=lambda pair: (pair[1], pair[0]))[0], values)
        else:
            raise ValueError('unrecognized policy')
        self.choice_memo[belief] = result
        return result

    def expected(self, belief):
        """Expected cost of this SAME frozen closed-loop selector, not rollout value.

        In particular the two-step method replans at every future opportunity;
        its forecast tail is not substituted for its eventual closed-loop rule.
        """
        if belief in self.expected_memo:
            return self.expected_memo[belief]
        obs = self.obs(belief)
        self.stats['states']['fixed_policy_expectation'] += 1
        if terminal(obs):
            self.expected_memo[belief] = 0.0
            return 0.0
        action, _ = self.choose(belief)
        value = self.q(belief, action, self.expected, 'fixed_policy_expectation')
        self.expected_memo[belief] = value
        return value


def execute(model, realized_loss, result, planner):
    """The only physical environment invocation; never called by Planner."""
    result['actual_evaluation_calls'] += 1
    if result['actual_evaluation_calls'] != 1:
        raise ValueError('multiple executor invocations forbidden')
    events, stats = result['events'], result['planner']
    belief, state = planner.root(), initial()
    completion, busy, sent, retries = [None, None], 0, 0, 0
    public_history = [observation(state)]
    while not terminal(observation(state)):
        if state[0] >= HORIZON:
            raise Incomplete('actual trajectory horizon 48 exhausted')
        started = time.process_time()
        action, scores = planner.choose(belief)
        stats['actual_decision_cpu_seconds'] += time.process_time() - started
        events.append({'kind': 'decision', 'tick': state[0],
                       'public_history': list(public_history),
                       'observation': observation(state), 'action': action,
                       'posterior': [{'scenario': k, 'weight': 1/len(belief)}
                                     for k, _ in belief],
                       'candidate_remaining_completion_costs': list(scores)})
        if action != -1:
            sent += 1
            retries += int(observation(state)[1][action] == 3)
        before = len(events)
        nxt, _ = transition(state, action, realized_loss, model, events)
        stats['physical_tick_transitions'] += 1
        for event in events[before:]:
            if event['kind'] == 'cpu_start':
                busy += model['cpu'][event['stage']]
            elif event['kind'] == 'cpu_finish' and event['stage'] in (1, 3):
                completion[event['stage']//2] = event['tick']
        _, groups = planner.branches(belief, action, 'belief_filter')
        matches = [group for group in groups if observation(group[0][1]) == observation(nxt)]
        if len(matches) != 1:
            raise ValueError('actual public history has no unique predicted group')
        belief, state = matches[0], nxt
        public_history.append(observation(state))
    if any(value is None for value in completion):
        raise ValueError('public completion without physical final-stage finish')
    result.update({'completion': completion, 'sum_completion': sum(completion),
                   'miss': sum(c > d for c, d in zip(completion, model['deadlines'])),
                   'data_bytes': sent, 'unique_delivered_bytes': sum(state[2]),
                   'retransmission_bytes': retries, 'control_bytes': 0,
                   'cpu_service': busy, 'horizon': state[0], 'cpu_idle': state[0]-busy,
                   'opportunity_capacity': len(model['opportunities']),
                   'opportunities_used': sent,
                   'opportunities_idle': len(model['opportunities'])-sent,
                   'final_received': state[2], 'final_sender_transport': state[1]})


def validate(payload):
    required = {'idea', 'case', 'policy', 'cpu', 'deadlines', 'loss_scenarios',
                'realized_scenario', 'opportunities', 'feedback_delay', 'object_packets',
                'horizon', 'reference_state_cap'}
    if set(payload) != required or payload['idea'] != 'B2-B2-rev2':
        raise ValueError('unexpected rev2 payload schema')
    if payload['policy'] not in POLICIES:
        raise ValueError('unrecognized policy')
    frozen = {
        'R2-D1': ([4, 1, 1, 2], list(range(16)), 2, [[], [1]], 1),
        'R2-D2': ([1, 4, 3, 1], [0, 1, 2, 3] + list(range(8, 20)), 4, [[], [0, 1, 3]], 1),
        'R2-N0': ([1, 1, 1, 1], list(range(16)), 2, [[]], 0),
    }
    if payload['case'] not in frozen:
        raise ValueError('unregistered case')
    expected = frozen[payload['case']]
    actual = tuple(payload[k] for k in ('cpu', 'opportunities', 'feedback_delay',
                                       'loss_scenarios', 'realized_scenario'))
    if actual != expected or payload['deadlines'] != [30, 30]:
        raise ValueError('frozen configuration mismatch')
    if payload['object_packets'] != [3, 1, 1, 1] or payload['horizon'] != HORIZON \
            or payload['reference_state_cap'] != REFERENCE_CAP:
        raise ValueError('unregistered object structure or planner bound')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    config_path, output_path = Path(args.config), Path(args.output)
    if not config_path.is_absolute() or not output_path.is_absolute():
        raise ValueError('absolute paths required')
    if output_path.exists() or output_path == config_path or output_path.is_symlink():
        raise ValueError('output must be new and distinct')
    result = {'schema': 'recovery-b-rev2-v1', 'status': 'PARTIAL', 'events': [],
              'actual_evaluation_calls': 0,
              'planner': {'states': {'reference': 0, 'rollout': 0,
                                     'fixed_policy_expectation': 0, 'selector': 0},
                          'model_transitions': dict.fromkeys(('reference', 'rollout',
                              'fixed_policy_expectation', 'belief_filter'), 0),
                          'physical_tick_transitions': 0,
                          'prior_prediction_cpu_seconds': 0.0,
                          'actual_decision_cpu_seconds': 0.0,
                          'reference_state_cap': REFERENCE_CAP, 'horizon_cap': HORIZON}}
    started = time.process_time()
    try:
        raw = config_path.read_bytes()
        wrapper = json.loads(raw)
        payload = wrapper['payload']
        if wrapper.get('budget_run_units') != 1 or wrapper.get('seed') != 0:
            raise ValueError('one unit and seed0 required')
        validate(payload)
        source_hash = sha(Path(__file__).read_bytes())
        result.update({'config_sha256': sha(raw), 'input_sha256': sha(canonical(payload)),
                       'code_sha256': source_hash, 'idea': payload['idea'],
                       'case': payload['case'], 'policy': payload['policy'],
                       'evaluation_identity': sha(canonical({'payload': payload, 'code': source_hash})),
                       'evidence_level': 'dimensionless deterministic structural model; no deployment claim'})
        # Model passed into ALL selectors excludes the actual-branch indicator.
        model = {k: value for k, value in payload.items() if k != 'realized_scenario'}
        planner = Planner(model, result['planner'])
        prediction_started = time.process_time()
        try:
            result['prior_expected_sum_completion'] = planner.expected(planner.root())
        finally:
            result['planner']['prior_prediction_cpu_seconds'] = time.process_time() - prediction_started
        execute(model, payload['loss_scenarios'][payload['realized_scenario']], result, planner)
        result['status'] = 'COMPLETE'
    except BaseException as exc:
        result['error'] = type(exc).__name__ + ': ' + str(exc)
    finally:
        result['process_cpu_seconds'] = time.process_time() - started
        with output_path.open('x') as stream:
            json.dump(result, stream, sort_keys=True, indent=2)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
    if result['status'] != 'COMPLETE':
        sys.exit(1)


if __name__ == '__main__':
    main()
