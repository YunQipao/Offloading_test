#!/usr/bin/env python3
"""Review-only finite E1. No launch authorization. Stdlib/single-process/output-only."""
import argparse
import hashlib
import itertools
import json
import os
from pathlib import Path
import sys
import time


def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(',', ':')).encode()


def sha(x):
    return hashlib.sha256(x).hexdigest()


def a_cost(tasks, background, routes, order):
    """Algebraic calendar, not a physical environment evaluation."""
    finish = list(background)
    completion = [0] * len(tasks)
    upload = 0
    for i, route in enumerate(routes):
        if route == 0:
            finish[0] += tasks[i]['cpu']
            completion[i] = finish[0]
    for i in order:
        route = routes[i]
        upload += tasks[i]['bytes']
        finish[route] = max(upload, finish[route]) + tasks[i]['cpu']
        completion[i] = finish[route]
    return (sum(c > j['deadline'] for c, j in zip(completion, tasks)), sum(completion))


def a_plan(p):
    tasks, bg = p['tasks'], p['background']
    n, policy = len(tasks), p['policy']
    candidates = 0
    if policy == 'scalar_history':
        debt, routes = list(bg), []
        for job in tasks:
            route = min(range(3), key=lambda r: (debt[r] + job['cpu'] + (job['bytes'] if r else 0), r))
            routes.append(route)
            debt[route] += job['cpu']
        order = tuple(i for i in range(n) if routes[i])
        candidates = 3 * n
    elif policy == 'arrival_greedy':
        routes, order, remaining, finish, upload = [-1] * n, [], set(range(n)), list(bg), 0
        while remaining:
            choices = []
            for i in sorted(remaining):
                for r in range(3):
                    if r == 0 and i != min(remaining):
                        continue
                    arrival = upload + tasks[i]['bytes'] if r else 0
                    done = max(arrival, finish[r]) + tasks[i]['cpu']
                    choices.append(((int(done > tasks[i]['deadline']), done, i, r), i, r, done))
                    candidates += 1
            _, i, r, done = min(choices)
            routes[i], finish[r] = r, done
            if r:
                order.append(i)
                upload += tasks[i]['bytes']
            remaining.remove(i)
    elif policy in ('calendar_route', 'batch_exact'):
        best = None
        for rr in itertools.product(range(3), repeat=n):
            remote = tuple(i for i in range(n) if rr[i])
            orders = (tuple(sorted(remote, key=lambda i: (tasks[i]['deadline'], i))),) if policy == 'calendar_route' else itertools.permutations(remote)
            for oo in orders:
                candidates += 1
                key = (a_cost(tasks, bg, rr, oo), rr, oo)
                if best is None or key < best:
                    best = key
        _, routes, order = best
    else:
        raise ValueError('unknown A policy')
    return tuple(routes), tuple(order), candidates


def a_execute(p, result):
    tasks, bg = p['tasks'], p['background']
    routes, order, candidates = a_plan(p)
    finish, upload = list(bg), 0
    completion, service = [None] * len(tasks), [0] * 3
    events = result['events']
    for r, until in enumerate(bg):
        if until:
            events.append({'kind': 'background_cpu', 'resource': r, 'start': 0, 'finish': until})
    for i in list(i for i in range(len(tasks)) if routes[i] == 0) + list(order):
        job, r = tasks[i], routes[i]
        arrival = 0
        if r:
            start = upload
            upload += job['bytes']
            arrival = upload
            events.append({'kind': 'packet_object', 'task': job['id'], 'resource': 'uplink', 'start': start, 'receiver_ready': arrival, 'bytes': job['bytes'], 'destination': r})
        start = max(arrival, finish[r])
        finish[r] = start + job['cpu']
        completion[i] = finish[r]
        service[r] += job['cpu']
        events.append({'kind': 'cpu', 'task': job['id'], 'resource': r, 'arrival': arrival, 'start': start, 'finish': finish[r], 'service': job['cpu']})
    horizon = max(finish)
    result.update({'plan': {'routes': routes, 'upload_order': order}, 'completion': completion,
                   'sum_completion': sum(completion), 'miss': sum(c > t['deadline'] for c, t in zip(completion, tasks)),
                   'data_bytes': upload, 'unique_delivered_bytes': upload, 'control_bytes': 0,
                   'cpu_service': service, 'background_service': bg, 'horizon': horizon,
                   'cpu_idle': [horizon - bg[r] - service[r] for r in range(3)],
                   'uplink_busy': upload, 'uplink_idle': horizon - upload,
                   'planner': {'candidate_costs': candidates, 'physical_evaluation_calls': 1}})


# B state is (tick, transport-status, receiver-bits, cpu-stage-state,
# running-stage, finish-tick, pending-transport, pending-app, public-app).
# Transport 0 unsent/1 in flight/2 ACKed/3 declared lost. Stage 0/1/2.
# Loss vectors live in planner scenarios or evaluator only, never observations.
def b_initial():
    return (0, (0,)*4, (0,)*4, (0,)*4, -1, -1, (), (), (0,)*4)


def b_observation(s):
    return (s[0], s[1], s[8])


def b_actions(s):
    choices = tuple(i for i, status in enumerate(s[1]) if status in (0, 3))
    return choices or (-1,)


def b_advance(s, action, loss_ticks, durations, record=None):
    """One unit-duration upload interval, then normalized boundary events.

    State at t has processed all arrivals/CPU finishes/feedback through t,
    and any newly ready CPU stage has already started at t. Sending now
    occupies [t,t+1); receipt first occurs at t+1, never at send start.
    """
    t, transport, received, stages, running, end, pending, app_pending, public = s
    tr, rx, st, pub = list(transport), list(received), list(stages), list(public)
    pending, app_pending = list(pending), list(app_pending)
    def emit(kind, **kw):
        if record is not None:
            record.append(dict(kind=kind, tick=t, **kw))
    # Policy acts on the normalized public observation at t. The evaluator
    # alone resolves this interval's loss. Neither receiver bits nor CPU
    # readiness change until the positive-duration upload finishes at t+1.
    incoming = -1
    if action != -1:
        if tr[action] not in (0, 3) or t >= 12:
            raise ValueError('illegal send')
        recovery = tr[action] == 3
        lost = (not recovery) and t in loss_ticks
        tr[action] = 1
        pending.append((t+2, action, 3 if lost else 2))
        incoming = -1 if lost else action
        emit('packet', packet=action, recovery=recovery, lost=lost,
             start=t, finish=t+1, byte_units=1,
             receiver_receipt_at=None if lost else t+1)
    else:
        emit('opportunity_idle' if t < 12 else 'drain_tick')

    # Existing CPU work runs across [t,t+1). At the next boundary it may
    # finish, and the just-sent successful input may then arrive. Both
    # events precede selecting the next CPU stage, so there is no extra
    # artificial CPU gap and no use of a byte before upload completion.
    t += 1
    reward = 0
    if running != -1 and end == t:
        st[running] = 2
        app_pending.append((t+2, running, 2))
        emit('cpu_finish', stage=running)
        if running % 2:
            reward += t
        running, end = -1, -1
    if incoming != -1:
        rx[incoming] = 1
        emit('receiver_object_ready', object=incoming)

    # Transport ACK/loss is still send-start+2. Application notifications
    # always refer to the actual receiver CPU start/finish plus two ticks.
    remain = []
    for when, packet, status in pending:
        if when == t:
            tr[packet] = status
            emit('loss' if status == 3 else 'ack', packet=packet)
        else:
            remain.append((when, packet, status))
    apps = []
    for when, stage, status in app_pending:
        if when == t:
            pub[stage] = max(pub[stage], status)
            emit('application_feedback', stage=stage, status=status)
        else:
            apps.append((when, stage, status))

    ready = [i for i in range(4) if st[i] == 0 and rx[i]
             and (i % 2 == 0 or st[i-1] == 2)]
    if record is not None:
        for stage in ready:
            if not any(e['kind'] == 'receiver_stage_ready' and e['stage'] == stage for e in record):
                emit('receiver_stage_ready', stage=stage)
    if running == -1 and ready:
        running = min(ready)
        st[running] = 1
        end = t + durations[running]
        apps.append((t+2, running, 1))
        emit('cpu_start', stage=running, finish=end)
    return (t, tuple(tr), tuple(rx), tuple(st), running, end,
            tuple(sorted(remain)), tuple(sorted(apps)), tuple(pub)), reward


def b_terminal(s):
    # Policy stopping uses delayed public completion, not receiver truth.
    return s[8][1] == 2 and s[8][3] == 2


def b_solver(p, stats):
    """Two-scenario exact belief recursion. Group next states by observations."""
    scenarios, durations = p['loss_scenarios'], p['cpu']
    memo = {}
    def solve(belief):
        if belief in memo:
            return memo[belief]
        stats['belief_states'] += 1
        if stats['belief_states'] > 150000:
            raise RuntimeError('planner state cap; partial, no unregistered retry')
        states = [s for _, s in belief]
        if len({b_observation(s) for s in states}) != 1:
            raise ValueError('mixed observations in belief')
        if all(b_terminal(s) for s in states):
            return (0, -1)
        if states[0][0] >= 24:
            return (10000, -1)
        choices = b_actions(states[0]) if states[0][0] < 12 else (-1,)
        best = None
        for action in choices:
            groups, immediate = {}, 0
            for scenario, state in belief:
                nxt, cost = b_advance(state, action, scenarios[scenario], durations)
                stats['transition_calculations'] += 1
                immediate += cost
                groups.setdefault(b_observation(nxt), []).append((scenario, nxt))
            value = immediate / len(belief)
            for group in groups.values():
                value += len(group) / len(belief) * solve(tuple(group))[0]
            candidate = (value, action)
            if best is None or candidate < best:
                best = candidate
        memo[belief] = best
        return best
    return solve


def b_choose(p, s, belief, solver):
    actions = b_actions(s) if s[0] < 12 else (-1,)
    if actions == (-1,):
        return -1
    cpu = p['cpu']
    def critical(i):
        # Downstream CPU, with identical delayed application feedback.
        return sum(cpu[j] for j in range((i//2)*2, (i//2)*2+2) if s[8][j] != 2)
    if p['policy'] == 'criticality_recovery':
        return min(actions, key=lambda i: (s[1][i] != 3, -critical(i), i))
    if p['policy'] == 'last_block_first':
        # Every object has exactly one packet in this intentionally tiny E1.
        return min(actions, key=lambda i: (s[1][i] != 3, -critical(i), i))
    if p['policy'] == 'causal_one_step':
        def score(i):
            expected_success = sum(s[1][i] == 3 or s[0] not in p['loss_scenarios'][k] for k, _ in belief) / len(belief)
            # Observable predecessor consumption gates immediate unlock value;
            # if it is not yet confirmed complete, use its downstream work.
            unlock = cpu[i] if i % 2 == 0 or s[8][i-1] == 2 else 0
            return (-expected_success * (unlock + critical(i)), s[1][i] != 3, i)
        return min(actions, key=score)
    if p['policy'] == 'causal_reference':
        return solver(belief)[1]
    raise ValueError('unknown B policy')


def b_execute(p, result):
    stats = {'belief_states': 0, 'transition_calculations': 0, 'physical_evaluation_calls': 1}
    result['planner'] = stats
    public_model = {k: v for k, v in p.items() if k != 'realized_scenario'}
    solver = b_solver(public_model, stats) if p['policy'] == 'causal_reference' else None
    belief = tuple((k, b_initial()) for k in range(len(p['loss_scenarios'])))
    s, completion, busy, sent, recoveries = b_initial(), [None, None], 0, 0, 0
    if solver:
        result['prior_expected_sum_completion'] = solver(belief)[0]
    for _ in range(24):
        if b_terminal(s):
            break
        action = b_choose(public_model, (s[0], s[1], (), (), -1, -1, (), (), s[8]), belief, solver)
        result['events'].append({'kind': 'decision', 'tick': s[0], 'observation': b_observation(s), 'action': action, 'posterior_scenarios': [k for k, _ in belief]})
        if action != -1:
            sent += 1
            recoveries += int(s[1][action] == 3)
        before = len(result['events'])
        nxt, _ = b_advance(s, action, p['loss_scenarios'][p['realized_scenario']], p['cpu'], result['events'])
        for event in result['events'][before:]:
            if event['kind'] == 'cpu_start':
                busy += p['cpu'][event['stage']]
            if event['kind'] == 'cpu_finish' and event['stage'] % 2:
                completion[event['stage']//2] = event['tick']
        new_belief = []
        for k, state in belief:
            projected, _ = b_advance(state, action, p['loss_scenarios'][k], p['cpu'])
            stats['transition_calculations'] += 1
            if b_observation(projected) == b_observation(nxt):
                new_belief.append((k, projected))
        if not new_belief:
            raise ValueError('impossible observation')
        belief, s = tuple(new_belief), nxt
    if not b_terminal(s):
        raise RuntimeError('horizon exhausted')
    result.update({'completion': completion, 'sum_completion': sum(completion),
                   'miss': sum(c > d for c, d in zip(completion, p['deadlines'])),
                   'data_bytes': sent, 'unique_delivered_bytes': sum(s[2]), 'retransmission_bytes': recoveries,
                   'control_bytes': 0, 'cpu_service': busy, 'horizon': s[0], 'cpu_idle': s[0]-busy,
                   'opportunity_capacity': 12, 'opportunities_used': sent, 'opportunities_idle': 12-sent,
                   'planner': stats, 'final_received': s[2], 'final_sender_transport': s[1]})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ap.add_argument('--output', required=True)
    args = ap.parse_args()
    config_path, output_path = Path(args.config), Path(args.output)
    if not config_path.is_absolute() or not output_path.is_absolute():
        raise ValueError('absolute paths required')
    if output_path.exists() or output_path == config_path or output_path.is_symlink():
        raise ValueError('output must be new and distinct')
    result = {'schema': 'recovery-e1-v0', 'status': 'PARTIAL', 'events': [], 'actual_evaluation_calls': 0}
    started = time.process_time()
    code_bytes = Path(__file__).read_bytes()
    try:
        raw = config_path.read_bytes()
        wrapper = json.loads(raw)
        p = wrapper.get('payload', wrapper)
        result.update({'config_sha256': sha(raw), 'input_sha256': sha(canonical(p)), 'code_sha256': sha(code_bytes),
                       'case': p['case'], 'policy': p['policy'], 'idea': p['idea'],
                       'evaluation_identity': sha(canonical({'payload': p, 'code': sha(code_bytes)})),
                       'evidence_level': 'dimensionless deterministic E1; no deployment claim'})
        if wrapper.get('budget_run_units', 1) != 1:
            raise ValueError('exactly one evaluation per invocation')
        result['actual_evaluation_calls'] = 1
        if p['idea'] == 'I0-A':
            a_execute(p, result)
        elif p['idea'] == 'B2-B2':
            b_execute(p, result)
        else:
            raise ValueError('unknown idea')
        result['status'] = 'COMPLETE'
    except BaseException as exc:
        result['error'] = type(exc).__name__ + ': ' + str(exc)
    finally:
        result['process_cpu_seconds'] = time.process_time() - started
        # Exclusive creation prevents overwriting any existing raw output.
        with output_path.open('x') as stream:
            json.dump(result, stream, indent=2, sort_keys=True)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
    if result['status'] != 'COMPLETE':
        sys.exit(1)


if __name__ == '__main__':
    main()
