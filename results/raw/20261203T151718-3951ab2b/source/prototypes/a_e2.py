#!/usr/bin/env python3
"""Review-only bounded E2 proxy. No execution approval; pure-stdlib single process.
Planner accepts a JSON value only; actual physical engine never passed to planner.
"""
import argparse
import copy
from functools import lru_cache
import hashlib
import heapq
import json
import math
import os
from pathlib import Path
import random
import sys
import time

EPS = 1e-10
PARAMS = dict(capacities=[.8e9, 1e9, 1e9], heartbeat=.01,
              decision_delay=.0001, header=128, feedback=256, down_rate=4e6,
              prop_low=.01, prop_high=.04, rate_low=2e6, rate_high=6e6,
              rate_period=.1, rate_stay=.9, candidate_cap=3, score_cap=2000)
STREAMS = ('task_arrival', 'input_size', 'cpu_estimate', 'cpu_error',
           'physical_rate', 'data_propagation')
SCENARIOS = ((2e6, .01, -1), (2e6, .04, 1),
             (6e6, .01, 1), (6e6, .04, -1))


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':')).encode()


def digest(obj):
    return hashlib.sha256(canonical(obj)).hexdigest()


def objective(jobs, done):
    return (sum(done[j['id']] > j['deadline'] + EPS for j in jobs),
            round(sum(done[j['id']] - j['release'] for j in jobs), 12))


def average(values):
    return tuple(sum(v[k] for v in values) / len(values) for k in (0, 1))


@lru_cache(maxsize=8192)
def point_upload_end(start, nbytes, anchor, fixed_rate=None):
    """Exact expected isolated serialization hitting time at a POINT start.
    Integrate the two-state Markov chain conditional on last public rate state;
    this is not the expected joint calendar of a stochastic queue.
    """
    if fixed_rate is not None:
        return start + nbytes * 8 / fixed_rate
    observed_clock, observed_rate = anchor
    first_tick = int(math.floor((start + EPS) / .1))
    observed_tick = int(math.floor((observed_clock + EPS) / .1))
    k = max(0, first_tick - observed_tick)
    same = .5 + .5 * (.8 ** k)
    low_probability = same if observed_rate == 2e6 else 1 - same
    @lru_cache(maxsize=128)
    def expected(t, remaining, rate):
        tick = int(math.floor((t + EPS) / .1))
        boundary = (tick + 1) * .1
        amount = (boundary - t) * rate / 8
        if remaining <= amount + EPS:
            return t + remaining * 8 / rate
        left = remaining - amount
        return .9 * expected(boundary, left, rate) + .1 * expected(boundary, left, 8e6 - rate)
    return low_probability * expected(start, nbytes, 2e6) + (1 - low_probability) * expected(start, nbytes, 6e6)


# MODEL ONLY: deterministic mathematical forecasts, no Engine/RNG/seed reference.
def reconstruct(obs, scene, point=False):
    """FCFS reconstruction using positive feedback, never lack of feedback.
    Finished observations fix completion; starts fix start. Missing timestamps
    use sent history + scene endpoint and estimated service, even if this puts
    their unconfirmed finish in the past. That is intentional no-silence use.
    """
    p, now = obs['params'], obs['clock']
    rate, prop, sign = scene
    anchor = (now, obs['link_history'][-1]['rate'])
    jobs = {j['id']: j for j in obs['jobs']}
    msgs = {}
    for m in obs['messages']:
        msgs.setdefault(m['id'], {})[m['kind']] = m['generated']
    records = []
    link_free = now
    for b in obs['bindings']:
        j, r = jobs[b['id']], b['destination']
        known = msgs.get(b['id'], {})
        if r:
            if b.get('tx_end') is not None:
                tx_end = b['tx_end']
            else:
                tx_end = point_upload_end(now, b['remaining_bytes'], anchor, obs.get('fixed_rate')) if point else now + b['remaining_bytes'] * 8 / rate
                link_free = max(link_free, tx_end)
            ready = known.get('ready', tx_end + prop)
        else:
            ready = b['commit']
        records.append((r, ready, b['id'], known))
    free, done, calendars = [0.] * 3, {}, []
    for r, ready, i, known in sorted(records, key=lambda x: (x[0], x[1], x[2])):
        work = jobs[i]['cpu_estimate'] * (1 + sign * obs['error'])
        start = known.get('start', max(ready, free[r]))
        finish = known.get('finish', start + work / p['capacities'][r])
        if start + EPS < ready or start + EPS < free[r] or finish + EPS < start:
            raise RuntimeError('MODEL_INCONSISTENT: positive timestamp/FCFS conflict')
        done[i], free[r] = finish, finish
        calendars.append(dict(id=i, destination=r, ready=ready, start=start, finish=finish,
                              observed=sorted(known)))
    return dict(t=now, link_free=link_free, free=free, done=done,
                remaining={j['id']: j for j in obs['jobs'] if j['id'] not in done},
                rate=rate, prop=prop, multiplier=1 + sign * obs['error'],
                params=p, calendars=calendars, point=point, anchor=anchor, fixed_rate=obs.get('fixed_rate'))


def actions(states):
    s = states[0]
    candidates = sorted(s['remaining'], key=lambda i: (s['remaining'][i]['deadline'], i))[:3]
    aa = [(0, i, 0) for i in candidates]  # submit_local, any candidate ID
    if all(x['link_free'] <= x['t'] + EPS for x in states):
        aa.extend((1, i, r) for i in candidates for r in (1, 2))
    aa.append((2, -1, -1))  # wait until next public/heartbeat, forecast next heartbeat
    return sorted(aa)


def clone(s):
    return dict(s, free=list(s['free']), done=dict(s['done']), remaining=dict(s['remaining']))


def apply_model(s, action, allow_queue=False):
    z = clone(s)
    typ, i, r = action
    p = z['params']
    if typ == 2:
        next_hb = (math.floor((z['t'] + EPS) / p['heartbeat']) + 1) * p['heartbeat']
        z['t'] = min(next_hb, z['link_free']) if z['link_free'] > z['t'] + EPS else next_hb
        return z
    j = z['remaining'].pop(i)
    if r and z['link_free'] > z['t'] + EPS:
        if not allow_queue:
            raise ValueError('illegal model action')
        z['t'] = z['link_free']
    commit = z['t'] + p['decision_delay']
    ready = commit
    if r:
        end = point_upload_end(commit, j['bytes'] + p['header'], z['anchor'], z['fixed_rate']) if z['point'] else commit + (j['bytes'] + p['header']) * 8 / z['rate']
        z['link_free'], ready = end, end + z['prop']
    start = max(ready, z['free'][r])
    z['free'][r] = start + j['cpu_estimate'] * z['multiplier'] / p['capacities'][r]
    z['done'][i] = z['free'][r]
    # A real next decision occurs at commit (a buffered public event) or a
    # heartbeat/tx end. Commit itself is not a public decision trigger: next HB.
    hb = (math.floor((commit + EPS) / p['heartbeat']) + 1) * p['heartbeat']
    z['t'] = min(hb, z['link_free']) if z['link_free'] > commit + EPS else hb
    return z


def tail(states, stats):
    """Common EDF tail; one shared route per ID, chosen by mean individual cost.
    No scenario-dependent route clairvoyance, even in the tail.
    """
    zz = states
    for i in sorted(zz[0]['remaining'], key=lambda i: (zz[0]['remaining'][i]['deadline'], i)):
        options = []
        for r in range(3):
            a = (int(r != 0), i, r)
            forecast = [apply_model(s, a, allow_queue=True) for s in zz]
            j = zz[0]['remaining'][i]
            val = average([(int(s['done'][i] > j['deadline'] + EPS), round(s['done'][i] - j['release'], 12)) for s in forecast])
            stats['tail_route_calculations'] += len(zz)
            options.append((val, a, forecast))
        zz = min(options, key=lambda row: (row[0], row[1]))[2]
    return zz


def decide(obs, policy):
    """Only this standalone function and helpers are policy code."""
    cpu0, wall0 = time.process_time(), time.monotonic()
    point_upload_end.cache_clear()
    stats = dict(schedule_scores=0, tail_route_calculations=0)
    scenes = SCENARIOS if policy in ('S', 'I') else ((4e6, .025, 0),)
    if obs.get('degenerate'):
        scenes = ((4e6, .025, 0),) * (4 if policy in ('S', 'I') else 1)
    states = [reconstruct(obs, scene, point=policy in ('G', 'P')) for scene in scenes]
    root_actions = actions(states)
    # First real action must be executable now under physical sender status.
    if not obs['uplink_idle']:
        root_actions = [a for a in root_actions if a[0] != 1]
    choices = []
    jobs = obs['jobs']
    if policy == 'G':
        # G chooses a binding; optional wait has no standalone completion.
        for a in root_actions:
            if a[0] == 2:
                continue
            z = apply_model(states[0], a)
            j = next(j for j in jobs if j['id'] == a[1])
            val = (int(z['done'][a[1]] > j['deadline'] + EPS), round(z['done'][a[1]], 12))
            choices.append((val, a))
            stats['schedule_scores'] += 1
        best_action = min(choices)[1] if choices else (2, -1, -1)
        selected = None
    else:
        for a in root_actions:
            first = [apply_model(s, a) for s in states]
            for b in actions(first):
                second = [apply_model(s, b) for s in first]
                final = tail(second, stats)
                vals = [objective(jobs, s['done']) for s in final]
                stats['schedule_scores'] += len(vals)
                if stats['schedule_scores'] > obs['params']['score_cap']:
                    raise RuntimeError('PARTIAL_CAP: candidate scores')
                mean = average(vals)
                key = (max(vals), mean, a, b) if policy == 'I' else (mean, a, b)
                choices.append((key, a, b, vals))
        winner = min(choices, key=lambda row: row[0])
        best_action, selected = winner[1], dict(second=winner[2], scenario_objectives=winner[3])
    stats.update(cpu_seconds=time.process_time() - cpu0, wall_seconds=time.monotonic() - wall0,
                 point_upload_cache_hits=point_upload_end.cache_info().hits,
                 point_upload_cache_misses=point_upload_end.cache_info().misses)
    return best_action, dict(stats=stats, selected=selected,
                             projection=states[0]['calendars'], scene_count=len(states))


# ENGINE ONLY: private exogenous streams and physical state, never a policy closure.
class Engine:
    def __init__(self, payload, seed, result):
        self.cfg, self.result = payload, result
        self.p = dict(PARAMS, **payload.get('params', {}))
        self.stream = {name: random.Random(int(hashlib.sha256((str(seed) + ':' + name).encode()).hexdigest(), 16)) for name in STREAMS}
        self.error = payload.get('error', 0.)
        self.rate_states = []
        self.rate_states.append(self.stream['physical_rate'].choice((2e6, 6e6)))
        self.tasks = []
        if 'tasks' in payload:
            # A micro fixture supplies exactly its one physical trace; it does
            # not first generate/evaluate a hidden stochastic episode.
            self.tasks = copy.deepcopy(payload['tasks'])
        else:
            release = 0.
            for i in range(payload['n_tasks']):
                if i:
                    release += self.stream['task_arrival'].expovariate(payload['arrival_rate'])
                b = self.stream['input_size'].randint(60, 120) * 1000
                c = self.stream['cpu_estimate'].randint(100, 1000) * 1000000
                factor = 1 + self.stream['cpu_error'].choice((-1, 1)) * self.error
                prop = self.stream['data_propagation'].choice((.01, .04))
                self.tasks.append(dict(id=i, release=release, bytes=b, cpu_estimate=c,
                                       deadline=release + 1., actual_cpu=c * factor, propagation=prop))
        self.queue, self.serial, self.clock = [], 0, 0.
        self.public_jobs, self.bindings, self.messages = [], [], []
        self.busy, self.waiters, self.done = [False] * 3, [[], [], []], {}
        self.active_tx, self.controller_busy, self.down_free = None, False, 0.
        self.timeline, self.decisions = result['events'], result['decisions']
        self.last_cpu = [0.] * 3
        self.cpu_service = [0.] * 3
        self.tx_busy = self.down_busy = 0.
        self.generated_feedback = self.received_feedback = 0
        self.heartbeat_skips = 0
        self.next_hb = 0.
        for j in self.tasks:
            self.push(j['release'], 'release', j['id'])
        for event in payload.get('script', []):
            self.push(event['at'], 'script', event['action'])
        self.push(0., 'heartbeat', None)

    def push(self, at, kind, data):
        self.serial += 1
        heapq.heappush(self.queue, (at, self.serial, kind, data))

    def emit(self, kind, **kw):
        self.timeline.append(dict(kind=kind, clock=self.clock, **kw))

    def rate(self, tick):
        if self.cfg.get('fixed_rate'):
            return self.cfg['fixed_rate']
        while len(self.rate_states) <= tick:
            old = self.rate_states[-1]
            self.rate_states.append(old if self.stream['physical_rate'].random() < self.p['rate_stay'] else 8e6 - old)
        return self.rate_states[tick]

    def bytes_between(self, start, end):
        total = 0.
        t = start
        while t < end - EPS:
            tick = int(math.floor((t + EPS) / self.p['rate_period']))
            nxt = min(end, (tick + 1) * self.p['rate_period'])
            total += (nxt - t) * self.rate(tick) / 8
            t = nxt
        return total

    def tx_finish(self, start, nbytes):
        t, remaining = start, float(nbytes)
        while remaining > EPS:
            tick = int(math.floor((t + EPS) / self.p['rate_period']))
            r = self.rate(tick)
            boundary = (tick + 1) * self.p['rate_period']
            available = (boundary - t) * r / 8
            if remaining <= available + EPS:
                return t + remaining * 8 / r
            remaining -= available
            t = boundary
        return t

    def feedback(self, i, kind):
        generated = self.clock
        start = max(generated, self.down_free)
        end = start + self.p['feedback'] * 8 / self.p['down_rate']
        self.down_free = end
        self.down_busy += end - start
        m = dict(id=i, kind=kind, generated=generated, down_start=start, down_end=end,
                 received=end + self.cfg.get('feedback_delay', .04), bytes=self.p['feedback'])
        self.generated_feedback += 1
        self.emit('feedback_generated', **{('status_kind' if k == 'kind' else k): v for k, v in m.items()})
        self.push(m['received'], 'message', m)

    def observation(self):
        # Build a fresh JSON-safe projection; NO engine object/method/private trace.
        binds = copy.deepcopy(self.bindings)
        for b in binds:
            if b['destination'] and b.get('tx_end') is None:
                start = b.get('tx_start')
                sent = self.bytes_between(start, self.clock) if start is not None else 0.
                b['remaining_bytes'] = max(0., b['bytes_total'] - sent)
        tick = int(math.floor((self.clock + EPS) / self.p['rate_period']))
        history = [dict(start=k * self.p['rate_period'], rate=self.rate(k)) for k in range(tick + 1)]
        return dict(clock=self.clock, params=copy.deepcopy(self.p), jobs=copy.deepcopy(self.public_jobs),
                    bindings=binds, messages=copy.deepcopy(self.messages), error=self.error,
                    uplink_idle=self.active_tx is None, link_history=history,
                    degenerate=self.cfg.get('degenerate', False), fixed_rate=self.cfg.get('fixed_rate'))

    def accept(self, a):
        typ, i, r = a
        if typ == 2:
            return
        if self.controller_busy or any(b['id'] == i for b in self.bindings):
            raise ValueError('illegal repeated/busy binding')
        if i not in {j['id'] for j in self.public_jobs} or (r and self.active_tx is not None):
            raise ValueError('illegal unavailable binding')
        self.controller_busy = True
        commit = self.clock + self.p['decision_delay']
        j = self.tasks[i]
        b = dict(id=i, destination=r, accepted=self.clock, commit=commit)
        if r:
            b.update(bytes_total=j['bytes'] + self.p['header'], tx_start=None, tx_end=None)
            # Reservation during controller delay prevents another sender action.
            self.active_tx = i
        self.bindings.append(b)
        self.emit('action_accepted', action=a, commit=commit)
        self.push(commit, 'commit', i)

    def run(self):
        if self.result['actual_evaluation_calls']:
            raise RuntimeError('duplicate environment call')
        self.result['actual_evaluation_calls'] = 1
        while self.queue:
            now = self.queue[0][0]
            if now > 1000.:
                raise RuntimeError('PARTIAL_CAP: physical horizon')
            self.clock = now
            public = False
            # All physical events at this clock before CPU dispatch and sender.
            while self.queue and abs(self.queue[0][0] - now) <= EPS:
                _, _, kind, data = heapq.heappop(self.queue)
                if kind == 'release':
                    j = self.tasks[data]
                    self.public_jobs.append({k: j[k] for k in ('id', 'release', 'bytes', 'cpu_estimate', 'deadline')})
                    self.emit('release', task=copy.deepcopy(j))
                    public = True
                elif kind == 'heartbeat':
                    public = True
                    self.next_hb = now + self.p['heartbeat']
                    self.push(self.next_hb, 'heartbeat', None)
                elif kind == 'script':
                    self.accept(tuple(data))
                elif kind == 'commit':
                    i = data
                    b = next(b for b in self.bindings if b['id'] == i)
                    self.controller_busy = False
                    if b['destination'] == 0:
                        heapq.heappush(self.waiters[0], (now, i))
                        self.emit('receiver_ready', id=i, destination=0)
                    else:
                        b['tx_start'] = now
                        end = self.tx_finish(now, b['bytes_total'])
                        self.tx_busy += end - now
                        self.emit('upload', id=i, destination=b['destination'], start=now,
                                  finish=end, bytes=b['bytes_total'], header=self.p['header'])
                        self.push(end, 'tx_end', i)
                elif kind == 'tx_end':
                    i = data
                    b = next(b for b in self.bindings if b['id'] == i)
                    b['tx_end'] = now
                    self.active_tx = None
                    self.push(now + self.tasks[i]['propagation'], 'ready', i)
                    self.emit('sender_upload_complete', id=i)
                    public = True
                elif kind == 'ready':
                    i = data
                    r = next(b['destination'] for b in self.bindings if b['id'] == i)
                    heapq.heappush(self.waiters[r], (now, i))
                    self.emit('receiver_ready', id=i, destination=r)
                    self.feedback(i, 'ready')
                elif kind == 'finish':
                    i, r = data
                    self.busy[r] = False
                    self.done[i] = now
                    self.emit('cpu_finish', id=i, destination=r)
                    if r:
                        self.feedback(i, 'finish')
                    else:
                        self.messages.append(dict(id=i, kind='finish', generated=now, received=now))
                        # Local CPU completion is public only through next permitted callback.
                elif kind == 'message':
                    self.messages.append(data)
                    self.received_feedback += 1
                    self.emit('feedback_received', **{('status_kind' if k == 'kind' else k): v for k, v in data.items()})
                    public = True
            for r in range(3):
                if not self.busy[r] and self.waiters[r]:
                    ready, i = heapq.heappop(self.waiters[r])
                    service = self.tasks[i]['actual_cpu'] / self.p['capacities'][r]
                    self.busy[r] = True
                    self.cpu_service[r] += service
                    self.emit('cpu_start', id=i, destination=r, ready=ready, start=now,
                              finish=now + service, service=service, cycles=self.tasks[i]['actual_cpu'])
                    self.push(now + service, 'finish', (i, r))
                    if r:
                        self.feedback(i, 'start')
                    else:
                        self.messages.append(dict(id=i, kind='start', generated=now, received=now))
            if public and not self.controller_busy:
                unbound = len(self.public_jobs) - len(self.bindings)
                if unbound and not self.cfg.get('script_mode') and now + EPS >= self.cfg.get('policy_after', 0.):
                    obs = self.observation()
                    # Serialization breaks accidental aliasing; decision takes no closure.
                    detached = json.loads(json.dumps(obs))
                    a, info = decide(detached, self.cfg['policy'])
                    self.decisions.append(dict(clock=now, observation=obs, observation_hash=digest(obs),
                                               action=a, action_hash=digest(a), **info))
                    if not self.result.get('first_public_prefix'):
                        self.result['first_public_prefix'] = dict(observation_hash=digest(obs), action_hash=digest(a), clock=now)
                    self.accept(a)
                else:
                    self.heartbeat_skips += 1
            if (len(self.done) == len(self.tasks) and self.received_feedback == self.generated_feedback
                    and len(self.bindings) == len(self.tasks)):
                break
        if len(self.done) != len(self.tasks):
            raise RuntimeError('incomplete episode')
        jobs = self.tasks
        horizon = self.clock
        self.result.update(completion=self.done, objective=objective(jobs, self.done),
                           mean_flow=sum(self.done[j['id']] - j['release'] for j in jobs) / len(jobs),
                           max_flow=max(self.done[j['id']] - j['release'] for j in jobs),
                           horizon=horizon, cpu_service=self.cpu_service,
                           cpu_idle=[horizon - v for v in self.cpu_service], uplink_busy=self.tx_busy,
                           uplink_idle=horizon - self.tx_busy, downlink_busy=self.down_busy,
                           downlink_idle=horizon - self.down_busy,
                           input_bytes=sum(j['bytes'] for j in jobs if next(b['destination'] for b in self.bindings if b['id'] == j['id'])),
                           uplink_header_bytes=self.p['header'] * sum(b['destination'] != 0 for b in self.bindings),
                           feedback_bytes=self.generated_feedback * self.p['feedback'],
                           controller_model_seconds=len(self.bindings) * self.p['decision_delay'],
                           heartbeat_without_planning=self.heartbeat_skips,
                           planner_cpu_seconds=sum(d['stats']['cpu_seconds'] for d in self.decisions),
                           planner_wall_seconds=sum(d['stats']['wall_seconds'] for d in self.decisions),
                           planner_schedule_scores=sum(d['stats']['schedule_scores'] for d in self.decisions),
                           exogenous_task_trace=jobs, exogenous_task_hash=digest(jobs),
                           exogenous_rate_history=self.rate_states,
                           bindings=self.bindings, generated_feedback=self.generated_feedback,
                           received_feedback=self.received_feedback)


def check_fixture(payload, result):
    """Analytical assertions over ONE already executed trace; no simulator call."""
    expected = payload.get('expected', {})
    checks = []
    for k, v in expected.get('completion', {}).items():
        actual = result['completion'][int(k)]
        checks.append(dict(name='completion_' + k, expected=v, actual=actual, passed=abs(actual - v) < 1e-8))
    for key in ('uplink_header_bytes', 'feedback_bytes', 'controller_model_seconds'):
        if key in expected:
            checks.append(dict(name=key, expected=expected[key], actual=result[key], passed=abs(result[key] - expected[key]) < 1e-8))
    for kind, values in expected.get('feedback_received', {}).items():
        actual = [e['received'] for e in result['events'] if e['kind'] == 'feedback_received' and e['status_kind'] == kind]
        checks.append(dict(name='feedback_' + kind, expected=values, actual=actual,
                           passed=len(actual) == len(values) and all(abs(a - b) < 1e-8 for a, b in zip(actual, values))))
    if 'selected_objectives' in expected:
        actual = result['decisions'][0]['selected']['scenario_objectives']
        wanted = expected['selected_objectives']
        checks.append(dict(name='selected_objectives', expected=wanted, actual=actual,
                           passed=len(actual) == len(wanted) and all(abs(a[k] - b[k]) < 1e-8 for a, b in zip(actual, wanted) for k in (0, 1))))
    if 'first_action' in expected:
        actual = list(result['decisions'][0]['action'])
        checks.append(dict(name='first_action', expected=expected['first_action'], actual=actual,
                           passed=actual == expected['first_action']))
    result['fixture_checks'] = checks
    if not checks or not all(c['passed'] for c in checks):
        raise RuntimeError('MICRO_EXPECTATION_FAILED')


def validate(payload):
    if payload['policy'] not in ('G', 'P', 'S', 'I'):
        raise ValueError('unknown policy')
    if payload.get('params'):
        raise ValueError('physical constants frozen; no parameter overrides')
    if payload.get('n_tasks', 30) > 30 or payload.get('error', 0.) not in (0., .25):
        raise ValueError('task/error bound')
    if payload['evidence_level'] == 'E2':
        if any(k in payload for k in ('tasks', 'script', 'script_mode', 'policy_after', 'degenerate', 'fixed_rate')):
            raise ValueError('micro-only field in science config')
        if payload.get('n_tasks') != 30:
            raise ValueError('E2 requires exactly 30 tasks')
    if 'tasks' in payload:
        tt = payload['tasks']
        if not 1 <= len(tt) <= 30 or [j['id'] for j in tt] != list(range(len(tt))):
            raise ValueError('fixture IDs/tasks')
        for j in tt:
            if not 60000 <= j['bytes'] <= 120000 or not .01 <= j['propagation'] <= .04:
                raise ValueError('ready-order invariant violated')
            if not 0 < j['actual_cpu'] or not 0 < j['cpu_estimate']:
                raise ValueError('positive service required')
    if payload.get('fixed_rate', 4e6) > 6e6 or payload.get('fixed_rate', 4e6) < 2e6:
        raise ValueError('rate-order invariant violated')
    if not 0 <= payload.get('feedback_delay', .04) <= .2:
        raise ValueError('fixed FIFO feedback delay bound')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ap.add_argument('--output', required=True)
    args = ap.parse_args()
    config, output = Path(args.config), Path(args.output)
    if not config.is_absolute() or not output.is_absolute() or output.exists() or output.is_symlink():
        raise ValueError('new absolute output and absolute config required')
    result = dict(schema='A-e2-review-v1', status='PARTIAL', actual_evaluation_calls=0,
                  events=[], decisions=[])
    start = time.process_time()
    try:
        raw = config.read_bytes()
        wrapper = json.loads(raw)
        p = wrapper['payload']
        if wrapper['budget_run_units'] != 1:
            raise ValueError('exactly one unit required')
        result.update(config_sha256=hashlib.sha256(raw).hexdigest(), payload_sha256=digest(p),
                      source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                      case=p['case'], policy=p['policy'], seed=wrapper['seed'],
                      evidence_level=p['evidence_level'])
        validate(p)
        # Exactly one actual call. Prediction helpers never instantiate Engine.
        Engine(p, wrapper['seed'], result).run()
        if p['evidence_level'] == 'E1':
            check_fixture(p, result)
        result['status'] = 'COMPLETE'
    except BaseException as exc:
        result['error'] = type(exc).__name__ + ': ' + str(exc)
    finally:
        result['process_cpu_seconds'] = time.process_time() - start
        with output.open('x') as f:
            json.dump(result, f, indent=2, sort_keys=True)
            f.write('\n')
            f.flush()
            os.fsync(f.fileno())
    if result['status'] != 'COMPLETE':
        sys.exit(1)


if __name__ == '__main__':
    main()
