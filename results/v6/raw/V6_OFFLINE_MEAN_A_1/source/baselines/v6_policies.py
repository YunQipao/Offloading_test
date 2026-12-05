"""V6 full-batch location controls sharing one causal scalar radio rule.

No Kernel/workload, latent state, RNG, training or V5 calendar import. SEPARATE
uses cheap arithmetic periodic-cap hypotheses from public law/delivered usage;
it is approximate, not a phase posterior or exact conditional expectation.
"""
import math
from methods.v6_features import FeatureBuilder, FEATURE_SCHEMA_HASH, ROUTE_FEATURE_SCHEMA_HASH
from baselines.v5_simple_controls import EPS

FAMILIES = ('ALL_LOCAL', 'AVG_EFT', 'CPU_ONLY', 'SEPARATE')


def _best(values, mask):
    choices = [(float(value), destination) for destination, value in enumerate(values) if mask[destination]]
    if not choices:
        raise ValueError('no legal destination')
    if any(not math.isfinite(value) for value, unused in choices):
        # An infeasible estimate is not a reason to fabricate a good value.
        finite = [(v, d) for v, d in choices if math.isfinite(v)]
        if finite:
            choices = finite
        else:
            raise ValueError('all legal destination scores nonfinite')
    best_value, best_destination = choices[0]
    for value, destination in choices[1:]:
        if value < best_value-EPS or (abs(value-best_value) <= EPS and destination < best_destination):
            best_value, best_destination = value, destination
    return best_destination


def _bucket_proxy(view, edge, phase, at):
    """Midpoint of broad possible residual interval, not an observed bucket.

    Uses only already-delivered cumulative-usage anchors, one-sided quantizer
    bounds and at-most-one CPU/ms. Unseen future service is bounded, never read.
    Uniform phase hypotheses are not filtered by silence or hidden counters.
    """
    law = view.law
    quota = law['edge_Q_ms'][edge-1]
    period = law['edge_P_ms'][edge-1]
    reset = max(0, phase+math.floor((at-phase)/period)*period)
    report = view.scalar.reports.get(('edge', edge))
    if at == 0:
        return float(quota)  # declared full cold bucket, independent of phase
    if report is None or reset >= report['snapshot_ms']:
        return (max(0, quota-(at-reset))+quota)/2
    anchor = report['snapshot_ms']
    usage = report['usage_cpu_ms']
    quantum = law['counter_quantum_ms']
    history = view.builder.usage_history.get(('edge', edge), [])
    if reset == 0:
        before, after = 0, 0
    else:
        lows = [u for t, u in history if t <= reset]
        highs = [u for t, u in history if t >= reset]
        before = lows[-1] if lows else 0
        after = highs[0]+quantum if highs else usage+quantum
    lower = max(0, quota-((usage+quantum)-before), quota-(anchor-reset))
    upper = min(quota, quota-max(0, usage-after))
    if lower > upper+EPS:
        # Broad physical bounds; do not pretend inconsistent approximations
        # disclosed the real phase. Counter remains visible in evidence.
        lower, upper = 0, quota
    lower = max(0, lower-(at-anchor))
    return max(0, min(quota, (lower+upper)/2))


def _finish_periodic(at, demand, quota, period, phase, bucket):
    """O(1) continuous service proxy, conservatively boundary-rounded."""
    if demand <= bucket+EPS:
        return math.ceil(at+demand-EPS)
    remaining = demand-bucket
    next_reset = phase+(math.floor((at-phase)/period)+1)*period
    whole_periods = max(0, math.ceil(remaining/quota)-1)
    return math.ceil(next_reset+whole_periods*period+(remaining-whole_periods*quota)-EPS)


def temporal_eft(view, job_id, destination):
    """Full-result scalar path with phase-averaged periodic CPU finish proxy.

    Outstanding work remains mean/full reserved work; no actual attained work
    is exposed or refunded. Report waiting/transport debt remains paid. Before
    candidate input arrives, standing work decays at public average service;
    this and interval midpoints are declared approximations, not exact forecasts.
    """
    if destination == 0 or view.law['v6_cpu_mode'] == 'smooth':
        return view.average_eft(job_id, destination)
    helper, state, law = view.scalar, view.state, view.law
    job = helper.jobs[job_id]
    user = job['user']
    alpha, reverse, down = helper._capacities(state, True)
    key = ('edge', destination)
    fraction = state['f'][key]
    if min(alpha, reverse, down, fraction, law['forward_bytes_per_ms']) <= 0:
        return math.inf
    command = view.delay+(state['down_ready']+law['grant_bytes'])/down+law['radio_propagation_ms']
    ready = command+state['ack']/alpha+law['command_receipt_ack_bytes']/(view.rates[user]*alpha)+law['radio_propagation_ms']
    upload = max(ready, (state['up']+state['ack'])/alpha)+job['input_bytes']/(view.rates[user]*alpha)
    inp = max(upload, state['fwd']/law['forward_bytes_per_ms'])+job['input_bytes']/law['forward_bytes_per_ms']+law['fabric_propagation_ms']
    quota, period = law['edge_Q_ms'][destination-1], law['edge_P_ms'][destination-1]
    standing = max(0, state['D'][key]-fraction*inp)
    # Future telemetry occupancy tax is the same scalar allowance as AVG_EFT.
    demand = (standing+helper._mean_cpu(job_id, destination))*(quota/period)/fraction
    at = view.now+inp
    finishes = []
    for phase, probability in zip(law['phase_support_ms'], law['phase_probabilities']):
        bucket = _bucket_proxy(view, destination, phase, at)
        finishes.append(probability*_finish_periodic(at, demand, quota, period, phase, bucket))
    finish = sum(finishes)-view.now
    back = max(finish, state['rev']/reverse)+job['result_bytes']/reverse+law['fabric_propagation_ms']
    return max(back, (state['down_ready']+law['grant_bytes']+state['down_future'])/down)+job['result_bytes']/down+law['radio_propagation_ms']


class LocationPolicy:
    """Reusable actor adapter: actor(current_head_dict)->destination int.

    All actor calls use one delivered snapshot and successively updated public
    virtual reservations/debts. No fresh observations/rewards between heads.
    Actor weights must remain fixed throughout an episode; learning lives in
    the trainer. last_batch contains public features/actions only for labels.
    """
    def __init__(self, actor, family='EXTERNAL_LOCATION_ACTOR'):
        if not callable(actor):
            raise TypeError('actor must be callable')
        self.actor = actor
        self.family = family
        self.features = FeatureBuilder()
        self.last_batch = []
        self.last_radio = None
        self.invocations = 0
        self.heads = 0

    def select_destination(self, view, head):
        return self.actor(head)

    def __call__(self, observation):
        view = self.features.begin(observation)
        while not view.done:
            head = view.current()
            destination = self.select_destination(view, head)
            view.virtual_commit(head['job_id'], destination)
        action = view.finish()
        self.last_batch = view.head_records
        self.last_radio = view.radio_summary
        self.invocations += 1
        self.heads += len(self.last_batch)
        return action

    def evidence(self):
        return dict(family=self.family, interface='v6-full-batch-location-v1',
            feature_schema_hash=FEATURE_SCHEMA_HASH, route_feature_schema_hash=ROUTE_FEATURE_SCHEMA_HASH,
            invocations=self.invocations, location_heads=self.heads,
            full_batch=True, in_batch_new_observations=False,
            same_common_radio=True, teacher_private_information=False,
            feature_builder=self.features.evidence(),
            limitations=['scalar shared-path/mean-work reservations approximate',
                         'paid reports are stale; cap is a maximum, not measured current residual'])


class BaselinePolicy(LocationPolicy):
    def __init__(self, family='AVG_EFT'):
        if family not in FAMILIES:
            raise ValueError('unknown V6 baseline family')
        super().__init__(lambda head: 0, family)
        self.temporal_phase_hypotheses = 0
        self.last_scores = []

    def select_destination(self, view, head):
        job_id, mask = head['job_id'], head['mask']
        if self.family == 'ALL_LOCAL':
            return 0
        score = (view.cpu_only_eft if self.family == 'CPU_ONLY' else
                 (lambda jid, destination: temporal_eft(view, jid, destination))
                 if self.family == 'SEPARATE' else view.average_eft)
        values = [score(job_id, d) if mask[d] else math.inf for d in range(4)]
        if self.family == 'SEPARATE' and view.law['v6_cpu_mode'] == 'ideal_bucket':
            self.temporal_phase_hypotheses += sum(mask[1:])*len(view.law['phase_support_ms'])
        self.last_scores.append(dict(job_id=job_id, scores_ms=[v if math.isfinite(v) else None for v in values]))
        return _best(values, mask)

    def __call__(self, observation):
        self.last_scores = []
        return super().__call__(observation)

    def evidence(self):
        result = super().evidence()
        result.update(temporal_phase_hypotheses=self.temporal_phase_hypotheses,
            phase_prior='uniform public law, no posterior/exact phase claim',
            forecast=('mean scalar full-result EFT' if self.family == 'AVG_EFT' else
                'temporal periodic-cap interval-midpoint/full-result approximation' if self.family == 'SEPARATE' else
                'CPU-only location ablation; physical network remains paid' if self.family == 'CPU_ONLY' else
                'paid local commands and local FCFS/report service'))
        return result


class PredictivePolicy(LocationPolicy):
    """MLP duration predictor adapter with the SAME shared radio and masks."""
    def __init__(self, predictor, family='MLP_EFT'):
        self.predictor = predictor
        super().__init__(self._predict_destination, family)

    def _predict_destination(self, head):
        values = self.predictor.predict(head['route_features'], schema_hash=ROUTE_FEATURE_SCHEMA_HASH,
                                        destinations=[0, 1, 2, 3])
        if len(values) != 4 or any(not math.isfinite(float(v)) for v in values):
            raise ValueError('predictor must return four finite route durations')
        return _best(values, head['mask'])


def make_policy(family='AVG_EFT'):
    return BaselinePolicy(family)
