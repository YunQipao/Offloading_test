"""V5 boundary-quantized shared physical kernel. Stdlib only; no import side effects.

Units: milliseconds, bytes, reference-work milliseconds. Fraction arithmetic is
normative (zero numerical tolerance); all causal readiness is boundary rounded.
This module is a physical evaluator, never an internal policy lookahead engine.
One instance may be run once. Do not clone/replay it inside a controller.
"""
from collections import deque
from fractions import Fraction as F
import copy
import hashlib
import heapq
import json
import math
import time

MODEL_SHA256 = '3e5857aebb934ae67fe9aab3eebabc2a5fabb431ad840b81a2b67f5b13ecdc9e'
RANK = {'result': 0, 'delivery_ack': 0, 'descriptor': 1, 'command': 1,
        'command_ack': 1, 'input': 1, 'payload': 1, 'progress': 1, 'report': 2}

def rational(value):
    return F(str(value))

def plain(value):
    if isinstance(value, F):
        return int(value) if value.denominator == 1 else float(value)
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple, deque)):
        return [plain(v) for v in value]
    return value


def tagged_uniform(seed, tag, stable_id, physical_index):
    """Stateless exogenous draw; no action/event/packet counter enters this key."""
    raw = json.dumps([str(seed), tag, stable_id, physical_index], separators=(',', ':')).encode()
    return F(int.from_bytes(hashlib.sha256(raw).digest()[:8], 'big'), 2**64)


class Kernel:
    """Private evaluator; only observation() output crosses the policy boundary."""
    def __init__(self, config, seed=None):
        self.cfg = copy.deepcopy(config)
        self.seed = seed
        if self.cfg['model_contract_sha256'] != MODEL_SHA256:
            raise ValueError('model contract identity mismatch')
        self.d = int(self.cfg['delta_ms'])
        fixed_late = self.cfg.get('fixed_late_validation_latency_ms', 0)
        fixed_first = self.cfg.get('fixed_decision_latency_ms')
        if type(fixed_late) is not int or fixed_late < 0 or fixed_late % self.d:
            raise ValueError('fixed late-validation budget must be a nonnegative grid integer')
        if fixed_late and (type(fixed_first) is not int or fixed_first <= 0 or fixed_first % self.d):
            raise ValueError('positive fixed late budget requires positive fixed first stage')
        self.users = int(self.cfg['users'])
        self.t = 0
        self.started = False
        self.physical_entry_count = 0
        self.messages = {}
        self.queues = {name: [] for name in ('uplink', 'forward', 'reverse', 'downlink')}
        self.events = []
        self.finalize = []
        self.serial = 0
        self.event_count = 0
        self.trace = []
        self.reports = []
        self.decisions = []
        self.public_opportunities = 0
        self.skipped_public_opportunities = 0
        self.history = deque(maxlen=4096)
        self.delivered = deque(maxlen=4096)
        self.descriptors = {}
        self.latest_reports = {}
        self.progress = {}
        self.command_status = {}
        self.gateway_status = {}
        self.reservations = {}
        self.active_payload = None
        self.pending_action = None
        self.holding = 0
        self.bytes_created = {}
        self.bytes_served = {}
        self.airtime = {name: F(0) for name in ('uplink', 'forward', 'reverse', 'downlink')}
        self.workers = {}
        self.jobs = {}
        for spec in self.cfg['jobs']:
            j = copy.deepcopy(spec)
            j.update(destination=None, known=False, command_received=False, grant_ready=False,
                     upload=F(0), positive_sequence=0, consumed_cpu=F(0), work_remaining=rational(j['actual_work_ms']),
                     owner='unreleased', usable_ms=None, cpu_complete_ms=None,
                     cpu_start_ms=None, first_payload_ms=None,last_payload_end_ms=None,
                     edge_ready_ms=None, local_ready_ms=None)
            self.jobs[int(j['id'])] = j
        if not 0 < len(self.jobs) <= self.cfg['buffers']['jobs_max']:
            raise ValueError('invalid finite required job count')
        for i, spec in enumerate(self.cfg['edges'], 1):
            self._worker('edge', i, spec)
        for u in range(self.users):
            self._worker('local', u, self.cfg['local'])

    def _worker(self, kind, index, spec):
        key = (kind, index)
        w = copy.deepcopy(spec)
        w.update(kind=kind, id=index, queue=[], current=None, usage=F(0), job_cpu=F(0),
                 report_cpu=F(0), waste=F(0), throttle_ms=0, throttle_count=0,
                 app_occupied_slots=0, report_occupied_slots=0, app_positive_cpu_slots=0,
                 report_positive_cpu_slots=0, app_waste=F(0), report_waste=F(0), reset_discarded_cpu=F(0),
                 blocked=False, bucket=rational(spec.get('Q_ms', 0)), period_use=F(0),
                 completed_periods=[], starts=[], completions=[], report_seq=0)
        self.workers[key] = w

    def _next(self):
        self.serial += 1
        return self.serial

    def _audit(self, event_type, **fields):
        self.event_count += 1
        if self.event_count > self.cfg['event_cap']:
            raise RuntimeError('event cap reached')
        if self.cfg.get('record_trace', False):
            self.trace.append(plain(dict(time_ms=self.t, event=event_type, **fields)))

    def _enqueue(self, resource, kind, size, user=None, job=None, content=None):
        size = rational(size)
        if size < 0:
            raise ValueError('negative message size')
        mid = self._next()
        msg = dict(id=mid, kind=kind, size=size, remaining=size, user=user,
                   job=job, content=copy.deepcopy(content), resource=resource,
                   enqueued_ms=self.t, serialized_ms=None, delivered_ms=None)
        self.messages[mid] = msg
        self.bytes_created[kind] = self.bytes_created.get(kind, F(0)) + size
        heapq.heappush(self.queues[resource], (self.t, RANK[kind], mid))
        return mid

    def _due(self, at, kind, value):
        at = self.d * math.ceil(rational(at) / self.d)
        heapq.heappush(self.events, (at, RANK.get(kind, 1), self._next(), kind, value))

    def _cpu_enqueue(self, key, kind, ident):
        w = self.workers[key]
        rec = dict(kind=kind, id=ident, enqueued_ms=self.t,
                   remaining=(self.jobs[ident]['work_remaining'] if kind == 'app'
                              else rational(self.cfg['reports']['cpu_ms'])))
        heapq.heappush(w['queue'], (self.t, 0 if kind == 'app' else 1, ident, rec))

    def _release(self):
        for jid, j in sorted(self.jobs.items()):
            if j['release_ms'] == self.t:
                j['owner'] = 'device_input'
                self._enqueue('uplink', 'descriptor', self.cfg['encoding']['descriptor_bytes'],
                              j['user'], jid)
                self._audit('release', job_id=jid)
        if self.t % self.cfg['reports']['period_ms'] == 0:
            for key, w in sorted(self.workers.items()):
                w['report_seq'] += 1
                self._cpu_enqueue(key, 'report', w['report_seq'])
        for key, w in sorted(self.workers.items()):
            if key[0] == 'edge' and (self.t - w['phase_ms']) % w['P_ms'] == 0:
                if self.t > 0:
                    w['completed_periods'].append(w['period_use'])
                    w['reset_discarded_cpu'] += w['bucket']
                w['period_use'] = F(0)
                w['bucket'] = rational(w['Q_ms'])

    def _report(self, key, rec):
        w = self.workers[key]
        waiting = [item[3]['id'] for item in sorted(w['queue']) if item[3]['kind'] == 'app']
        running = None  # report owns the single worker until this completion
        snapshot = dict(worker_kind=key[0], worker_id=key[1],
                        generation_ms=rec['enqueued_ms'], snapshot_ms=self.t,
                        sequence=rec['id'], waiting_job_ids=waiting, running_job_id=running,
                        started_job_ids=list(w['starts']), completed_job_ids=list(w['completions']),
                        usage_cpu_ms=F(int(w['usage'] * 1000), 1000),
                        own_throttle_count=w['throttle_count'], own_throttle_ms=w['throttle_ms'])
        if key[0] == 'edge':
            snapshot.update(Q_ms=w['Q_ms'], P_ms=w['P_ms'])
        count = len(waiting) + len(w['starts']) + len(w['completions']) + int(running is not None)
        size = self.cfg['reports']['base_bytes'] + count * self.cfg['reports']['bytes_per_id']
        snapshot['encoded_bytes'] = size
        self.reports.append(copy.deepcopy(snapshot))
        w['starts'].clear()
        w['completions'].clear()
        self._enqueue('reverse' if key[0] == 'edge' else 'uplink', 'report', size,
                      user=key[1] if key[0] == 'local' else None, content=snapshot)
        self._audit('report_snapshot', **snapshot)

    def _finish_cpu(self, key, rec):
        w = self.workers[key]
        if rec['kind'] == 'report':
            self._report(key, rec)
        else:
            j = self.jobs[rec['id']]
            assert j['cpu_complete_ms'] is None
            j['cpu_complete_ms'] = self.t
            w['completions'].append(j['id'])
            if key[0] == 'local':
                self._usable(j)
            else:
                j['owner'] = 'edge_result'
                self._enqueue('reverse', 'result', j['result_bytes'], j['user'], j['id'])
            self._audit('cpu_complete', worker=key, job_id=j['id'])
        w['current'] = None

    def _usable(self, j):
        assert j['usable_ms'] is None
        j['usable_ms'] = self.t
        j['owner'] = 'device_result'
        self._enqueue('uplink', 'delivery_ack', self.cfg['encoding']['delivery_ack_bytes'],
                      j['user'], j['id'])
        self._audit('usable', job_id=j['id'])

    def _deliver(self, mid):
        msg = self.messages[mid]
        assert msg['serialized_ms'] is not None and msg['delivered_ms'] is None
        msg['delivered_ms'] = self.t
        k, jid = msg['kind'], msg['job']
        j = self.jobs[jid] if jid is not None else None
        if k == 'descriptor':
            j['known'] = True
            self.gateway_status[jid] = dict(job_id=jid)
            self.descriptors[jid] = {field: copy.deepcopy(j[field]) for field in
                                    ('id', 'user', 'release_ms', 'input_bytes', 'result_bytes',
                                     'class', 'estimated_work_ms')}
        elif k == 'command':
            j['command_received'] = True
            self.command_status[jid]['device_receipt_ms'] = None
            self._enqueue('uplink', 'command_ack', self.cfg['encoding']['command_receipt_ack_bytes'], j['user'], jid, dict(device_receipt_ms=self.t))
            if j['destination'] == 0:
                j['local_ready_ms'] = self.t
                self._cpu_enqueue(('local', j['user']), 'app', jid)
        elif k == 'command_ack':
            j['grant_ready'] = True
            self.command_status[jid]['device_receipt_ms'] = msg['content']['device_receipt_ms']
            self.command_status[jid]['ack_received_ms'] = self.t
        elif k == 'payload':
            j['owner'] = 'gateway_input'
            self.gateway_status[jid]['upload_received_ms'] = self.t
            self._enqueue('forward', 'input', j['input_bytes'], j['user'], jid)
        elif k == 'input':
            j['owner'] = 'edge_input'
            j['edge_ready_ms'] = self.t
            self.reservations[jid]['gateway_input'] = 0
            self._cpu_enqueue(('edge', j['destination']), 'app', jid)
        elif k == 'result':
            if msg['resource'] == 'reverse':
                j['owner'] = 'gateway_result'
                self.gateway_status[jid]['result_received_ms'] = self.t
                self.reservations[jid]['edge_input'] = 0
                self._enqueue('downlink', 'result', j['result_bytes'], j['user'], jid)
            else:
                self._usable(j)
        elif k == 'report':
            s = copy.deepcopy(msg['content'])
            assert s['snapshot_ms'] <= self.t
            s['received_ms'] = self.t
            self.latest_reports[(s['worker_kind'], s['worker_id'])] = s
            self.delivered.append(dict(kind='report', received_ms=self.t, report=s))
        elif k == 'progress':
            self._due(self.t + self.cfg['network']['feedback_ms'], 'feedback', msg['content'])
        elif k == 'delivery_ack':
            self.command_status[jid]['result_ack_ms'] = self.t
            self.gateway_status[jid]['usable_ack_received_ms'] = self.t
        self._audit('message_delivered', message_id=mid, kind=k, job_id=jid)

    def _boundary(self):
        pending, self.finalize = self.finalize, []
        # Finalize all CPU and serialization work before delivering any event.
        for item in pending:
            if item[0] == 'cpu':
                self._finish_cpu(item[1], item[2])
            else:
                msg = self.messages[item[1]]
                msg['serialized_ms'] = self.t
                if msg['kind'] == 'input':
                    self.gateway_status[msg['job']]['forward_serialized_ms'] = self.t
                elif msg['resource'] == 'downlink' and msg['kind'] in ('command', 'result'):
                    field = 'command_serialized_ms' if msg['kind'] == 'command' else 'result_serialized_ms'
                    self.gateway_status[msg['job']][field] = self.t
                prop = self.cfg['network']['fabric_propagation_ms'] if msg['resource'] in ('forward', 'reverse') else self.cfg['network']['radio_propagation_ms']
                self._due(self.t + prop, msg['kind'], msg['id'])
        while self.events and self.events[0][0] <= self.t:
            _, _, _, kind, value = heapq.heappop(self.events)
            if kind == 'feedback':
                self.progress[value['job_id']] = dict(value, received_ms=self.t)
            elif kind == 'payload_feedback':
                self._enqueue('downlink', 'progress', self.cfg['encoding']['progress_feedback_bytes'],
                              self.jobs[value['job_id']]['user'], value['job_id'], value)
            else:
                self._deliver(value)
        self._release()

    def _host(self, key, w):
        h = rational(w.get('host', 1))
        if 'host_series' in w:
            index = self.t // w['host_step_ms']
            if index >= len(w['host_series']):
                raise RuntimeError('evaluator host series exhausted')
            h = rational(w['host_series'][index])
        for start, stop, value in w.get('host_intervals', []):
            if start <= self.t < stop:
                h = rational(value)
        return h

    def _rate(self, direction, user):
        cfg = self.cfg['network']
        if direction + '_series' in cfg:
            index = self.t // cfg[direction + '_step_ms']
            series = cfg[direction + '_series'][str(user)]
            if index >= len(series):
                raise RuntimeError('evaluator radio series exhausted')
            return rational(series[index])
        return rational(cfg[direction + '_bytes_per_ms'])

    def _serve_cpu(self):
        for key, w in sorted(self.workers.items()):
            if w['current'] is None and w['queue']:
                w['current'] = heapq.heappop(w['queue'])[3]
                if w['current']['kind'] == 'app':
                    j = self.jobs[w['current']['id']]
                    ready = j['local_ready_ms'] if key[0] == 'local' else j['edge_ready_ms']
                    assert ready is not None and ready <= self.t
                    w['starts'].append(j['id'])
                    assert j['cpu_start_ms'] is None
                    j['cpu_start_ms'] = self.t
                    self._audit('cpu_start', worker=key, job_id=j['id'])
            rec = w['current']
            cap = self._host(key, w) * self.d
            blocked = bool(rec is not None and key[0] == 'edge' and
                           self.cfg['service'] == 'ideal_bucket' and w['bucket'] == 0)
            if blocked:
                w['throttle_ms'] += self.d
                if not w['blocked']:
                    w['throttle_count'] += 1
            w['blocked'] = blocked
            if key[0] == 'edge':
                if self.cfg['service'] == 'ideal_bucket':
                    cap = min(cap, w['bucket'])
                elif self.cfg['service'] == 'smooth':
                    cap *= rational(w['Q_ms']) / w['P_ms']
                elif self.cfg['service'] != 'no_cap':
                    raise ValueError('unknown service')
            consumed = F(0)
            if rec is not None:
                prefix = 'app' if rec['kind'] == 'app' else 'report'
                w[prefix + '_occupied_slots'] += 1
                speed = rational(w['speed']) if rec['kind'] == 'app' else F(1)
                consumed = min(cap, rec['remaining'] / speed)
                rec['remaining'] -= speed * consumed
                w['usage'] += consumed
                w['job_cpu' if rec['kind'] == 'app' else 'report_cpu'] += consumed
                w['waste'] += cap - consumed
                w[prefix + '_waste'] += cap - consumed
                if consumed > 0:
                    w[prefix + '_positive_cpu_slots'] += 1
                if key[0] == 'edge' and self.cfg['service'] == 'ideal_bucket':
                    w['bucket'] -= consumed
                    w['period_use'] += consumed
                if rec['kind'] == 'app':
                    self.jobs[rec['id']]['work_remaining'] = rec['remaining']
                    self.jobs[rec['id']]['consumed_cpu'] += consumed
                if rec['remaining'] == 0:
                    self.finalize.append(('cpu', key, rec))
            self._audit('cpu_slot', worker=key, consumed_ms=consumed,
                        bucket_ms=w['bucket'] if key[0] == 'edge' else None,
                        host=self._host(key, w), record=None if rec is None else rec['kind'])

    def _eligible(self, jid):
        if jid not in self.jobs:
            return False
        j = self.jobs[jid]
        return bool(j['known'] and j['destination'] not in (None, 0) and j['grant_ready']
                    and j['upload'] < j['input_bytes'])

    def _serialize(self, resource, available):
        used = F(0)
        while self.queues[resource] and used < available:
            _, _, mid = self.queues[resource][0]
            m = self.messages[mid]
            rate = (self._rate('uplink' if resource == 'uplink' else 'downlink', m['user'])
                    if resource in ('uplink', 'downlink') else rational(self.cfg['network'][resource + '_bytes_per_ms']))
            if rate == 0:
                break
            amount = min(m['remaining'], rate * (available - used))
            m['remaining'] -= amount
            used += amount / rate
            self.bytes_served[m['kind']] = self.bytes_served.get(m['kind'], F(0)) + amount
            if m['remaining'] == 0:
                heapq.heappop(self.queues[resource])
                self.finalize.append(('message', mid))
        return used

    def _serve_network(self):
        for name in ('forward', 'reverse', 'downlink'):
            used = self._serialize(name, F(self.d))
            self.airtime[name] += used
            self._audit('network_slot', resource=name, airtime_ms=used)
            assert 0 <= used <= self.d
        used = self._serialize('uplink', F(self.d))
        jid = self.active_payload
        if self._eligible(jid) and used < self.d:
            j = self.jobs[jid]
            rate = self._rate('uplink', j['user'])
            amount = min(F(j['input_bytes']) - j['upload'], rate * (self.d - used))
            if amount > 0:
                j['upload'] += amount
                j['positive_sequence'] += 1
                if j['first_payload_ms'] is None:j['first_payload_ms']=self.t
                j['last_payload_end_ms']=self.t+self.d
                used += amount / rate
                self.bytes_created['payload'] = self.bytes_created.get('payload', F(0)) + amount
                self.bytes_served['payload'] = self.bytes_served.get('payload', F(0)) + amount
                # Receiver-generated feedback is finalized at the slot end.
                self._due(self.t + self.d, 'payload_feedback', dict(job_id=jid, uploaded_bytes=j['upload'],
                    service_end_ms=self.t + self.d, positive_sequence=j['positive_sequence']))
                if j['upload'] == j['input_bytes']:
                    mid = self._next()
                    self.messages[mid] = dict(id=mid, kind='payload', size=F(j['input_bytes']), remaining=F(0),
                        user=j['user'], job=jid, content=None, resource='uplink', enqueued_ms=self.t,
                        serialized_ms=None, delivered_ms=None)
                    self.finalize.append(('message', mid))
        self.airtime['uplink'] += used
        self._audit('network_slot', resource='uplink', airtime_ms=used)
        assert 0 <= used <= self.d

    def _buffers(self):
        b = self.cfg['buffers']
        for u in range(self.users):
            assert sum(j['input_bytes'] for j in self.jobs.values() if j['user'] == u and
                       j['owner'] == 'device_input') <= b['device_input_bytes']
            assert sum(j['result_bytes'] for j in self.jobs.values() if j['user'] == u and
                       j['owner'] == 'device_result') <= b['device_result_bytes']
        assert sum(v['gateway_input'] for v in self.reservations.values()) <= b['gateway_input_bytes']
        assert sum(j['result_bytes'] for j in self.jobs.values() if j['owner'] == 'gateway_result') <= b['gateway_output_bytes']
        for edge in range(1, len(self.cfg['edges']) + 1):
            assert sum(v['edge_input'] for v in self.reservations.values() if v['destination'] == edge) <= b['edge_input_bytes']
            assert sum(j['result_bytes'] for j in self.jobs.values() if j['destination'] == edge and j['owner'] == 'edge_result') <= b['edge_result_bytes']

    def _invariants(self):
        self._buffers()
        for key, w in self.workers.items():
            assert w['usage'] == w['job_cpu'] + w['report_cpu']
            if key[0] == 'edge' and self.cfg['service'] == 'ideal_bucket':
                assert 0 <= w['bucket'] <= w['Q_ms']
                assert w['period_use'] <= w['Q_ms']
                assert all(x <= w['Q_ms'] for x in w['completed_periods'])
        ids = [mid for queue in self.queues.values() for _, _, mid in queue]
        assert len(ids) == len(set(ids))
        records = [x[3]['id'] for w in self.workers.values() for x in w['queue'] if x[3]['kind'] == 'app']
        records += [w['current']['id'] for w in self.workers.values() if w['current'] and w['current']['kind'] == 'app']
        assert len(records) == len(set(records))
        for j in self.jobs.values():
            assert 0 <= j['upload'] <= j['input_bytes'] and j['work_remaining'] >= 0
            if j['destination'] is not None:
                speed = (rational(self.cfg['local']['speed']) if j['destination'] == 0
                         else rational(self.cfg['edges'][j['destination'] - 1]['speed']))
                assert rational(j['actual_work_ms']) == j['work_remaining'] + speed * j['consumed_cpu']
            if j['cpu_complete_ms'] is not None:
                assert j['work_remaining'] == 0
        for kind, amount in self.bytes_served.items():
            assert 0 <= amount <= self.bytes_created[kind]

    def observation(self):
        """Construct positive allowlist from gateway-owned/delivered facts only."""
        obs = dict(schema='v5-observation-v1', time_ms=self.t,
                   public_model=copy.deepcopy(self.cfg['public_model']),
                   descriptors=[copy.deepcopy(v) for _, v in sorted(self.descriptors.items())],
                   commands=[dict(job_id=k, **copy.deepcopy(v)) for k, v in sorted(self.command_status.items())],
                   gateway_job_status=[copy.deepcopy(v) for _, v in sorted(self.gateway_status.items())],
                   previous_decision_delay_ms=(self.decisions[-1]['applied_delay_ms'] if self.decisions else None),
                   progress=[copy.deepcopy(v) for _, v in sorted(self.progress.items())],
                   reports=[copy.deepcopy(v) for _, v in sorted(self.latest_reports.items())],
                   reservations=[dict(job_id=k, **copy.deepcopy(v)) for k, v in sorted(self.reservations.items())],
                   gateway_queues={name: [dict(kind=self.messages[mid]['kind'],
                       job_id=self.messages[mid]['job'], bytes_remaining=self.messages[mid]['remaining'])
                       for _, _, mid in sorted(self.queues[name])]
                       for name in ('forward', 'downlink')})
        # This roundtrip eliminates aliases to evaluator dictionaries and Fractions.
        wire = json.dumps(plain(obs), sort_keys=True, allow_nan=False)
        if len(wire.encode()) > 64 * 1024 * 1024:
            raise RuntimeError('observation memory cap')
        return json.loads(wire)

    def _validate(self, action):
        # Structural validation uses only the public action schema.
        wire = json.dumps(action, sort_keys=True, allow_nan=False)
        if len(wire.encode()) > 1024 * 1024:
            raise ValueError('action size cap')
        a = json.loads(wire)
        if set(a) != {'assignments', 'uplink_job_id'} or not isinstance(a['assignments'], list):
            raise ValueError('invalid action schema')
        seen = set()
        for item in a['assignments']:
            if set(item) != {'job_id', 'destination'}:
                raise ValueError('invalid assignment schema')
            jid, destination = item['job_id'], item['destination']
            if type(jid) is not int or type(destination) is not int or jid in seen:
                raise ValueError('invalid stable ID')
            if not 0 <= destination <= len(self.cfg['edges']):
                raise ValueError('invalid destination')
            seen.add(jid)
        if a['uplink_job_id'] is not None and type(a['uplink_job_id']) is not int:
            raise ValueError('invalid uplink ID')
        return a

    def _prepare(self, a):
        """Paid late validity/serialization, with no simulator mutation or search."""
        accepted=[]
        b=self.cfg['buffers']
        gateway=sum(v['gateway_input'] for v in self.reservations.values())
        edge={d:sum(v['edge_input'] for v in self.reservations.values() if v['destination']==d)
              for d in range(1,len(self.cfg['edges'])+1)}
        for item in a['assignments']:
            jid,destination=item['job_id'],item['destination'];j=self.jobs.get(jid)
            if j is None or not j['known'] or j['destination'] is not None:continue
            if destination:
                size=j['input_bytes']
                if gateway+size>b['gateway_input_bytes'] or edge[destination]+size>b['edge_input_bytes']:continue
                gateway+=size;edge[destination]+=size
            accepted.append(item)
        prepared=dict(assignments=accepted,uplink_job_id=a['uplink_job_id'] if self._eligible(a['uplink_job_id']) else None)
        return self._validate(prepared)

    def _commit(self, a):
        """Fixed physical transition of already validated output, no new search.

        Between prepare and commit no other invocation can bind jobs or reserve
        buffers; older physical handoffs only release reservations. Final stale
        payload exhaustion is handled by the serializer's ordinary eligibility.
        """
        for item in a['assignments']:
            jid, destination = item['job_id'], item['destination']
            j = self.jobs.get(jid)
            assert j is not None and j['known'] and j['destination'] is None
            if destination:
                self.reservations[jid] = dict(destination=destination, gateway_input=j['input_bytes'], edge_input=j['input_bytes'])
            j['destination'] = destination
            self.command_status[jid] = dict(destination=destination, issued_ms=self.t,
                                            device_receipt_ms=None, ack_received_ms=None, result_ack_ms=None)
            self._enqueue('downlink', 'command', self.cfg['encoding']['grant_bytes'], j['user'], jid)
        self.active_payload = a['uplink_job_id']

    def _invoke(self, policy):
        public = self.t % self.cfg['decision_interval_ms'] == 0
        if public:self.public_opportunities += 1
        if self.pending_action is not None and self.pending_action['ready_ms'] <= self.t:
            pending=self.pending_action
            if pending['prepared'] is None:
                wall0,cpu0=time.monotonic_ns(),time.process_time_ns()
                pending['prepared']=self._prepare(pending['action'])
                late_wall_ns=time.monotonic_ns()-wall0
                late_cpu_ns=time.process_time_ns()-cpu0
                pending['record']['wall_ns']+=late_wall_ns
                pending['record']['cpu_ns']+=late_cpu_ns
                fixed=self.cfg.get('fixed_decision_latency_ms')
                if fixed is None:
                    # Fresh-state validity starts now; earlier rounding slack
                    # cannot prepay computation performed after this boundary.
                    late_delay=self.d*math.ceil(F(late_wall_ns,1000000)/self.d)
                    pending['record']['initial_rounded_delay_ms']=self.t-pending['record']['start_ms']
                    pending['record']['late_rounded_delay_ms']=late_delay
                    pending['ready_ms']=self.t+late_delay
                    delay=pending['ready_ms']-pending['record']['start_ms']
                else:
                    fixed_late=self.cfg.get('fixed_late_validation_latency_ms',0)
                    delay=fixed+fixed_late
                    pending['record']['initial_rounded_delay_ms']=fixed
                    pending['record']['late_rounded_delay_ms']=fixed_late
                    pending['ready_ms']=pending['record']['start_ms']+delay
                pending['record'].update(apply_ms=pending['ready_ms'],applied_delay_ms=delay,
                    late_validation_ms=self.t,late_validation_wall_ns=late_wall_ns,
                    late_validation_cpu_ns=late_cpu_ns,validated_action=pending['prepared'])
            if pending['ready_ms'] <= self.t:
                self._commit(pending['prepared']);self.pending_action=None
                if public:self.skipped_public_opportunities += 1
                return  # next invocation is at a strictly later public opportunity
        if self.pending_action is not None:
            if public:self.skipped_public_opportunities += 1
            return
        if not public:
            return
        wall0, cpu0 = time.monotonic_ns(), time.process_time_ns()
        obs = self.observation()
        action = self._validate(policy(obs))
        wall_ns, cpu_ns = time.monotonic_ns() - wall0, time.process_time_ns() - cpu0
        fixed = self.cfg.get('fixed_decision_latency_ms')
        delay = self.d * math.ceil(F(wall_ns, 1000000) / self.d) if fixed is None else fixed
        if delay % self.d:
            raise ValueError('decision latency off grid')
        record=dict(start_ms=self.t, apply_ms=self.t + delay, wall_ns=wall_ns,cpu_ns=cpu_ns,
                    applied_delay_ms=delay,proposed_action=action)
        self.decisions.append(record)
        # Controllers retain their own allowed bounded histories; no redundant
        # unbounded evaluator-side copy of every online snapshot is required.
        if delay == 0:
            wall0,cpu0=time.monotonic_ns(),time.process_time_ns()
            prepared=self._prepare(action)
            record['wall_ns']+=time.monotonic_ns()-wall0;record['cpu_ns']+=time.process_time_ns()-cpu0
            record['validated_action']=prepared
            self._commit(prepared)
        else:
            self.pending_action=dict(ready_ms=self.t+delay,action=action,prepared=None,record=record)

    def run(self, policy):
        if self.started:
            raise RuntimeError('one physical evaluation per Kernel instance')
        self.started = True
        self.physical_entry_count = 1
        cap = self.cfg['simulation_cap_ms']
        while self.t <= cap:
            self._boundary()
            self._invariants()
            complete = all(j['usable_ms'] is not None for j in self.jobs.values())
            if self.t >= self.cfg['arrival_window_ms'] and complete:
                break
            if self.t == cap:
                break
            self._invoke(policy)
            self.holding += self.d * sum(j['release_ms'] <= self.t and j['usable_ms'] is None for j in self.jobs.values())
            self._serve_cpu()
            self._serve_network()
            self._invariants()
            self.t += self.d
        flows = {jid: (j['usable_ms'] if j['usable_ms'] is not None else self.t) - j['release_ms']
                 for jid, j in self.jobs.items() if j['release_ms'] <= self.t}
        complete = all(j['usable_ms'] is not None for j in self.jobs.values())
        workload_closed = self.t >= self.cfg['arrival_window_ms']
        if workload_closed:
            assert sum(flows.values()) == self.holding
        return plain(dict(status='COMPLETE' if complete and workload_closed else ('CENSORED' if workload_closed else 'INCOMPLETE_WORKLOAD'),
            end_ms=self.t, required_jobs=len(self.jobs), holding_job_ms=self.holding,
            mean_flow_ms=F(self.holding, len(self.jobs)) if complete and workload_closed else None,
            restricted_mean_lower_bound_ms=F(self.holding, len(self.jobs)) if workload_closed else None,
            per_job=[dict(job_id=jid, user=j['user'], release_ms=j['release_ms'], destination=j['destination'],
                usable_ms=j['usable_ms'], cpu_complete_ms=j['cpu_complete_ms'], edge_ready_ms=j['edge_ready_ms'],
                cpu_start_ms=j['cpu_start_ms'],cpu_consumed_ms=j['consumed_cpu'],actual_work_ms=j['actual_work_ms'],
                first_payload_ms=j['first_payload_ms'],last_payload_end_ms=j['last_payload_end_ms'],
                payload_positive_slots=j['positive_sequence'],uploaded_bytes=j['upload'],
                local_ready_ms=j['local_ready_ms'], flow_ms=flows.get(jid), state=j['owner']) for jid, j in sorted(self.jobs.items())],
            workers=[dict(worker_kind=k[0], worker_id=k[1], usage_cpu_ms=w['usage'], job_cpu_ms=w['job_cpu'],
                report_cpu_ms=w['report_cpu'], quantization_waste_ms=w['waste'], own_throttle_ms=w['throttle_ms'],
                app_occupied_slots=w['app_occupied_slots'],report_occupied_slots=w['report_occupied_slots'],
                app_positive_cpu_slots=w['app_positive_cpu_slots'],report_positive_cpu_slots=w['report_positive_cpu_slots'],
                app_quantization_waste_ms=w['app_waste'],report_quantization_waste_ms=w['report_waste'],
                reset_discarded_cpu_ms=w['reset_discarded_cpu'],
                own_throttle_count=w['throttle_count'], completed_period_cpu_ms=w['completed_periods']) for k,w in sorted(self.workers.items())],
            report_snapshots=self.reports, bytes_created=self.bytes_created, bytes_serialized=self.bytes_served,
            resource_airtime_ms=self.airtime, decisions=self.decisions, trace=self.trace,
            public_opportunities=self.public_opportunities,skipped_public_opportunities=self.skipped_public_opportunities,
            timing_definition='practical: separately ceil snapshot/policy/schema and later fresh-state validity wall; fixed reference uses declared first+late nominal budgets, actual wall remains recorded; physical commit has no search',
            fixed_reference_stage_budgets_ms=[self.cfg.get('fixed_decision_latency_ms'),self.cfg.get('fixed_late_validation_latency_ms',0)],
            invariants=dict(exact_fraction_arithmetic=True, conservation_checked_each_boundary=True,
                            holding_identity_checked=workload_closed, observation_allowlist=True),
            execution_contract=dict(physical_evaluation_count=1, reset_count=0, branch_replays=0,
                model_contract_sha256=MODEL_SHA256, kernel_internal_planning_transitions=0)))
