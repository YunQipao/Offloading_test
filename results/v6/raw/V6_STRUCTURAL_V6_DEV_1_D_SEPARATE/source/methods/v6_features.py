"""V6 public-only feature/action interface. No evaluator or learning dependency.

The legacy scalar helper consumes delivered JSON only. Its version string is
an API compatibility tag; V6 law/version/hash/regime stay explicit in that JSON.
No exact phase/bucket/remaining-service inference is claimed.
"""
from collections import deque
import hashlib
import json
import math
from baselines.v5_simple_controls import SimpleController, SimpleSchemaError, EPS

ROUTE_FEATURE_NAMES = (
    'input_mb', 'result_mb', 'estimated_work_80ms', 'job_age_1000ms',
    'user_fraction', 'destination_fraction', 'is_local', 'radio_rate_7500',
    'upload_airtime_500ms', 'worker_debt_1000ms', 'application_fraction',
    'quota_100ms', 'period_100ms', 'report_age_1000ms', 'report_present',
    'report_usage_5000ms', 'report_waiting_40', 'report_started_40',
    'report_completed_40', 'own_throttle_1000ms', 'gateway_reserved_32mib',
    'edge_reserved_32mib', 'visible_forward_32mib', 'decision_delay_100ms')
GLOBAL_FEATURE_NAMES = (
    'time_60000ms', 'known_jobs_40', 'unbound_40', 'confirmed_40',
    'positive_done_40', 'gateway_reserved_32mib', 'edge_reserved_96mib',
    'payload_airtime_1000ms', 'control_airtime_1000ms', 'forward_32mib',
    'reverse_8mib', 'down_ready_8mib', 'down_future_8mib', 'pending_uploads_40',
    'decision_delay_100ms', 'oldest_report_age_1000ms')
ROUTE_FEATURE_DIM = len(ROUTE_FEATURE_NAMES)
GLOBAL_FEATURE_DIM = len(GLOBAL_FEATURE_NAMES)
HEAD_FEATURE_DIM = GLOBAL_FEATURE_DIM + 4 * ROUTE_FEATURE_DIM


def _hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()


ROUTE_FEATURE_SCHEMA = dict(version='v6-route-features-v1', names=list(ROUTE_FEATURE_NAMES),
    values='finite Python float, divide by name scale then clip [0,10]',
    phase='unknown; Q/P is configured upper allowance, not current residual',
    history='delivered observations and preceding same-batch virtual choices only')
ROUTE_FEATURE_SCHEMA_HASH = _hash(ROUTE_FEATURE_SCHEMA)
FEATURE_SCHEMA = dict(version='v6-head-features-v1', route_schema=ROUTE_FEATURE_SCHEMA,
    global_names=list(GLOBAL_FEATURE_NAMES), order='global then destination0,1,2,3 route vectors',
    action='full batch oldest (release_ms,id) first; no new observation within batch')
FEATURE_SCHEMA_HASH = _hash(FEATURE_SCHEMA)


def _bounded(value):
    if not isinstance(value, (int, float)) or not math.isfinite(value):
        raise SimpleSchemaError('nonfinite V6 feature')
    return float(min(10, max(0, value)))


class FeatureBuilder:
    """One instance per policy episode; never share history between resets."""
    def __init__(self):
        self.scalar = SimpleController('AVG_QUEUE_EFT')
        self.usage_history = {}
        self.report_versions = {}
        self.last_time = None
        self.last_law_hash = None
        self.invocations = 0
        self.location_heads = 0
        self.radio_decisions = 0

    def begin(self, observation):
        law = observation['public_model']
        if law.get('v6_version') != 'v6-host1-burst-markov-v1' or law.get('v6_fixture'):
            raise SimpleSchemaError('V6 features require the representative V6 law, not scripted fixtures')
        if law['edges'] != 3 or law['users'] != 20 or law['required_jobs'] != 40:
            raise SimpleSchemaError('unreviewed V6 feature dimensions')
        content = {k: v for k, v in law.items() if k != 'v6_law_sha256'}
        if _hash(content) != law.get('v6_law_sha256'):
            raise SimpleSchemaError('V6 public-law identity mismatch')
        now = observation['time_ms']
        if self.last_time is not None and now <= self.last_time:
            raise SimpleSchemaError('one public feature snapshot per increasing invocation time')
        if self.last_law_hash is not None and self.last_law_hash != law['v6_law_sha256']:
            raise SimpleSchemaError('public law changed during episode')
        self.scalar._ingest(observation)
        for report in observation['reports']:
            key = (report['worker_kind'], report['worker_id'])
            if self.report_versions.get(key) != report['sequence']:
                self.usage_history.setdefault(key, deque(maxlen=16)).append(
                    (report['snapshot_ms'], report['usage_cpu_ms']))
                self.report_versions[key] = report['sequence']
        self.last_time = now
        self.last_law_hash = law['v6_law_sha256']
        self.invocations += 1
        return DecisionView(self, observation)

    build = begin

    def evidence(self):
        return dict(feature_schema_hash=FEATURE_SCHEMA_HASH,
            route_feature_schema_hash=ROUTE_FEATURE_SCHEMA_HASH, invocations=self.invocations,
            location_heads=self.location_heads, radio_decisions=self.radio_decisions,
            scalar_counters=dict(self.scalar.count), phase_is_observed=False,
            histories='public delivered evidence only; per-episode bounded usage anchors')


class DecisionView:
    """A single delivered snapshot plus virtual capacity/debt for its full batch.

    Public API: unbound_job_ids, target, legal_mask(job_id=None),
    route_features(job_id,destination), global_features(), current(),
    virtual_commit(job_id,destination), commonradioaction(), finish().
    Every virtual_commit must bind the oldest remaining target. It performs no
    physical transition and reveals no intermediate report or reward.
    """
    def __init__(self, builder, observation):
        self.builder = builder
        self.scalar = builder.scalar
        self.observation = observation
        self.law = observation['public_model']
        self.now = observation['time_ms']
        self.rates = self.scalar._rates(self.now)
        self.later_rates = self.scalar._rates(self.now + self.law['decision_interval_ms'])
        self.state = self.scalar._build(observation, self.rates, self.later_rates)
        self.unbound_job_ids = tuple(sorted((j for j in self.scalar.jobs if j not in self.scalar.commands),
            key=lambda jid: (self.scalar.jobs[jid]['release_ms'], jid)))
        self.position = 0
        self.assignments = []
        self.head_records = []
        self.radio_summary = None
        self._finished = None
        delay = observation.get('previous_decision_delay_ms')
        if self.law.get('declared_controller_cost_regime') == 'COMMON_FIXED_5MS':
            if self.law.get('fixed_reference_stage_budgets_ms') != [4, 1]:
                raise SimpleSchemaError('unreviewed fixed V6 timing')
            delay = 5
        self.delay = self.law['decision_interval_ms'] if delay is None else delay

    @property
    def target(self):
        return self.unbound_job_ids[self.position] if self.position < len(self.unbound_job_ids) else None

    @property
    def done(self):
        return self.target is None

    def legal_mask(self, job_id=None):
        jid = self.target if job_id is None else job_id
        if jid is None:
            return [False] * 4
        if jid not in self.unbound_job_ids[self.position:]:
            raise SimpleSchemaError('mask requested for non-unbound job')
        return [bool(self.scalar._feasible(jid, dest, self.state)) for dest in range(4)]

    def route_features(self, job_id, destination):
        if type(destination) is not int or not 0 <= destination <= 3:
            raise SimpleSchemaError('invalid route feature destination')
        if job_id not in self.unbound_job_ids[self.position:]:
            raise SimpleSchemaError('features requested for non-unbound job')
        j = self.scalar.jobs[job_id]
        key = ('local', j['user']) if destination == 0 else ('edge', destination)
        report = self.scalar.reports.get(key)
        age = 0 if report is None else self.now - report['snapshot_ms']
        quota = 0 if destination == 0 else self.law['edge_Q_ms'][destination-1]
        period = 0 if destination == 0 else self.law['edge_P_ms'][destination-1]
        values = [j['input_bytes']/1000000, j['result_bytes']/1000000,
            j['estimated_work_ms']/80, (self.now-j['release_ms'])/1000,
            j['user']/19, destination/3, float(destination == 0), self.rates[j['user']]/7500,
            j['input_bytes']/self.rates[j['user']]/500, self.state['D'][key]/1000,
            self.state['f'][key], quota/100, period/100, age/1000, float(report is not None),
            (0 if report is None else report['usage_cpu_ms'])/5000,
            (0 if report is None else len(report['waiting_job_ids']))/40,
            (0 if report is None else len(report['started_job_ids']))/40,
            (0 if report is None else len(report['completed_job_ids']))/40,
            (0 if report is None else report['own_throttle_ms'])/1000,
            self.state['gateway_reserved']/33554432,
            (0 if destination == 0 else self.state['edge_reserved'][destination])/33554432,
            self.state['fwd']/33554432, self.delay/100]
        return [_bounded(v) for v in values]

    def global_features(self):
        ages = [self.now-r['snapshot_ms'] for r in self.scalar.reports.values()]
        values = [self.now/60000, len(self.scalar.jobs)/40,
            (len(self.unbound_job_ids)-self.position)/40, len(self.scalar.commands)/40,
            len(self.scalar.cpu_done)/40, self.state['gateway_reserved']/33554432,
            sum(self.state['edge_reserved'].values())/100663296,
            self.state['up']/1000, self.state['ack']/1000, self.state['fwd']/33554432,
            self.state['rev']/8388608, self.state['down_ready']/8388608,
            self.state['down_future']/8388608, self.state['K']/40, self.delay/100,
            (max(ages) if ages else 0)/1000]
        return [_bounded(v) for v in values]

    def current(self):
        if self.target is None:
            return None
        routes = [self.route_features(self.target, d) for d in range(4)]
        globals_ = self.global_features()
        return dict(job_id=self.target, snapshot_ms=self.now, mask=self.legal_mask(),
            route_features=routes, global_features=globals_,
            features=globals_+[v for row in routes for v in row],
            feature_schema_hash=FEATURE_SCHEMA_HASH, route_feature_schema_hash=ROUTE_FEATURE_SCHEMA_HASH)

    def virtual_commit(self, job_id, destination=None):
        # Also accept virtual_commit(destination) for convenient actor adapters.
        if destination is None:
            destination, job_id = job_id, self.target
        if self._finished is not None or job_id != self.target:
            raise SimpleSchemaError('virtual choices must follow oldest-unbound order')
        if type(destination) is not int or not 0 <= destination < 4 or not self.legal_mask()[destination]:
            raise SimpleSchemaError('masked V6 destination')
        head = self.current()
        self.scalar._commit_virtual(job_id, destination, self.state, self.rates, self.later_rates)
        row = dict(job_id=job_id, destination=destination)
        self.assignments.append(row)
        self.head_records.append(dict(head, destination=destination,
            selected_route_features=head['route_features'][destination]))
        self.position += 1
        self.builder.location_heads += 1
        return dict(row)

    def commonradioaction(self):
        if not self.done:
            raise SimpleSchemaError('radio selection follows all batch location choices')
        if self.radio_summary is not None:
            return self.radio_summary['selected_job_id']
        eligible = [jid for jid, command in self.scalar.commands.items()
            if command['destination'] != 0 and command.get('ack_received_ms') is not None
            and jid in self.state['stage'] and self.state['stage'][jid]['up_bytes'] > 0]
        eligible.sort(key=lambda jid: (self.scalar.jobs[jid]['release_ms'], jid))
        capacities = self.scalar._capacities(self.state)
        best, scores = self.scalar._radio_best(eligible, self.state, self.rates, capacities)
        chosen = None if best is None or not math.isfinite(best[0]) else best[3]
        idle_score = None
        if chosen is not None:
            idle = self.scalar._idle(self.state, capacities)
            ibest, unused = self.scalar._radio_best(eligible, idle, self.later_rates, self.scalar._capacities(idle))
            if ibest is not None:
                idle_score = ibest[0] + self.state['K'] * self.law['decision_interval_ms']
                if idle_score < best[0] - EPS:
                    chosen = None
        self.radio_summary = dict(selected_job_id=chosen, eligible=list(eligible),
            scores=scores, idle_score_ms=idle_score,
            definition='shared scalar full-result/marginal waiting proxy plus one-interval idle',
            proposed_bindings_enter_virtual_costs=True, proposed_uploads_immediately_eligible=False)
        self.builder.radio_decisions += 1
        return chosen

    common_radio_action = commonradioaction

    def finish(self):
        if not self.done:
            raise SimpleSchemaError('full-batch location contract cannot leave a descriptor unbound')
        if self._finished is None:
            self._finished = dict(assignments=[dict(row) for row in self.assignments],
                                  uplink_job_id=self.commonradioaction())
        return dict(assignments=[dict(row) for row in self._finished['assignments']],
                    uplink_job_id=self._finished['uplink_job_id'])

    def average_eft(self, job_id, destination):
        cap = self.scalar._capacities(self.state, destination != 0)
        return self.scalar._route(job_id, destination, self.state, self.rates, cap, self.delay)

    def cpu_only_eft(self, job_id, destination):
        key = self.scalar._worker(job_id, destination)
        fraction = self.state['f'][key]
        if fraction <= 0:
            return math.inf
        return max(self.delay, self.state['D'][key]/fraction) + self.scalar._mean_cpu(job_id, destination)/fraction
