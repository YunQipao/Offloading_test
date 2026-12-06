"""ISOLATED SOURCE PROPOSAL ONLY. No live registration or execution approval.

C0 static-offset support -> untouched SEPARATE temporal_eft via a scoring-only
view facade. No physical model, seed, evaluator labels, fit, or shadow policy.
"""
import math
from types import MappingProxyType

from methods.v7_route_c import (
    Contradiction, number, project_credit, current_projection,
)


class PhaseSupportHistory:
    """C0 sufficient state, omitting replay-only diagnostic computations.

    Projection/quantizer/chronology rules are the C0 rules; no new constraints.
    ``seen`` deliberately retains all distinct sequence IDs for the episode.
    No latest-only relaxation, forecasts, anchors, debt reconstruction or widths
    are computed here. Independent source conformance review remains required.
    """
    def __init__(self, quota, period, phases, quantum):
        self.quota, self.period, self.quantum = number(quota), period, number(quantum)
        self.intervals = {phi: (self.quota, self.quota) for phi in phases}
        self.last_snapshot = 0
        self.last_usage = number(0)
        self.last_sequence = 0
        self.last_throttle = number(0)
        self.last_throttle_count = 0
        self.seen = set()
        self.older_unseen = 0

    def ingest(self, report):
        sequence, at = report['sequence'], report['snapshot_ms']
        if type(sequence) is not int or sequence <= 0 or type(at) is not int:
            raise Contradiction('invalid public report identity/time')
        if sequence in self.seen:
            return 'DUPLICATE'
        self.seen.add(sequence)
        if at <= self.last_snapshot or sequence <= self.last_sequence:
            self.older_unseen += 1
            return 'OLDER_NOT_REWOUND'
        usage = number(report['usage_cpu_ms'])
        throttle = number(report['own_throttle_ms'])
        tc = report['own_throttle_count']
        if type(tc) is not int or tc < self.last_throttle_count:
            raise Contradiction('decreasing/invalid throttle count')
        dt = at - self.last_snapshot
        du = usage - self.last_usage
        dth = throttle - self.last_throttle
        if du < 0 or dth < 0 or dth > dt:
            raise Contradiction('decreasing or impossible public counters')
        low = max(number(0), du - (self.quantum if self.last_sequence else number(0)))
        high = du + self.quantum
        if low + dth > dt + self.quantum:
            raise Contradiction('usage+throttle exceeds elapsed time')
        next_intervals = {}
        for phase, interval in self.intervals.items():
            candidate = project_credit(
                interval, self.last_snapshot, at, phase,
                self.quota, self.period, low, high,
            )
            if candidate is not None:
                next_intervals[phase] = candidate
        if not next_intervals:
            raise Contradiction('all public-law phase hypotheses infeasible')
        self.intervals = next_intervals
        self.last_snapshot, self.last_usage, self.last_sequence = at, usage, sequence
        self.last_throttle, self.last_throttle_count = throttle, tc
        return 'INGESTED'

    def support(self, now, public_order):
        if now < self.last_snapshot:
            raise ValueError('future report')
        surviving = tuple(
            phase for phase in public_order
            if phase in self.intervals and current_projection(
                self.intervals[phase], self.last_snapshot, now, phase,
                self.quota, self.period,
            ) is not None
        )
        if not surviving:
            raise Contradiction('current projected support empty')
        return surviving


class _PhaseScoringView:
    """Read-only facade; every mutable state/method stays on the shared view.

    Only this local law overlay changes, never view.law or helper.scalar.law.
    It cannot escape into common finish()/M0 because callers retain base view.
    ``temporal_eft`` and its _bucket_proxy use this law only while scoring.
    """
    def __init__(self, base, survivors):
        self._base = base
        local_law = dict(base.law)
        local_law['phase_support_ms'] = survivors
        local_law['phase_probabilities'] = (1.0 / len(survivors),) * len(survivors)
        self.law = MappingProxyType(local_law)

    def __getattr__(self, name):
        return getattr(self._base, name)


def support_temporal_eft(view, job_id, destination, supports):
    """Only scorer injection: static phi lists/weights, original support order.

    Full support delegates EXACTLY to original function with the original view,
    original probabilities and summation; no reconstructed equal float weights.
    Partial support still calls that function, via a private law facade. No
    credit endpoints or interval midpoints from this filter reach the score.
    """
    from baselines.v6_policies import temporal_eft
    if destination == 0 or view.law['v6_cpu_mode'] == 'smooth':
        return temporal_eft(view, job_id, destination)
    survivors = supports[destination]
    full_support = tuple(view.law['phase_support_ms'])
    if survivors == full_support:
        return temporal_eft(view, job_id, destination)
    if not survivors or survivors != tuple(p for p in full_support if p in survivors):
        raise ValueError('invalid or unordered static support')
    return temporal_eft(_PhaseScoringView(view, survivors), job_id, destination)


class CSupportEFT:
    """Proposed actor. Fresh instance per episode; no reset/recovery shortcut.

    Exactly one common begin_view/callback. Contradiction fallback is latched
    before any virtual binding. All other faults are terminal and re-raised;
    especially no restart after a partially mutated virtual batch.
    """
    def __init__(self):
        from simulator.v7_platform.actor_only_baseline import ActorOnlyBaseline
        self.common = ActorOnlyBaseline('SEPARATE', 'M0_COMMON')
        self.histories = None
        self.law_hash = None
        self.fallback_latched = False
        self.first_filter_fault = None
        self.terminal_fault = False
        self.invocations = 0
        self.last_supports = None

    def _validate_temporal_contract(self, law):
        # The common bridge separately validates the complete public-law hash,
        # dimensions, speeds, masks and clock metadata. This narrows to the
        # exact prospective two-arm probe and theory's producer assumptions.
        if (law['v7_application'], law['v7_nominal_local_rho'],
            law['v6_cost_regime']) != ('MOBILENET', .6, 'ACTUAL_WALL'):
            raise ValueError('isolated proposal is MN/.6 ACTUAL only')
        if law['host_values'] != [1] or law['host_pi'] != [1] or law['delta_ms'] != 1:
            raise ValueError('outer-coverage producer assumption mismatch')
        if law['phase_support_ms'] != list(range(100)) or law['phase_probabilities'] != [.01]*100:
            raise ValueError('frozen static phase law mismatch')
        if (law['counter_quantum_ms'], law['reports_cpu_ms'], law['initialization']) != (
            .001, .1,
            'cold queues/full ideal caps, hidden uniform phase0..99, host1; not Linux service guarantee',
        ):
            raise ValueError('quantizer/report/origin producer mismatch')
        if self.law_hash is not None and law['v6_law_sha256'] != self.law_hash:
            raise ValueError('public law changed')
        self.law_hash = law['v6_law_sha256']

    def _prepare_supports(self, public):
        law, now = public['public_model'], public['time_ms']
        if self.histories is None:
            self.histories = {
                edge: PhaseSupportHistory(
                    law['edge_Q_ms'][edge-1], law['edge_P_ms'][edge-1],
                    law['phase_support_ms'], law['counter_quantum_ms'],
                ) for edge in range(1, law['edges']+1)
            }
        reports = sorted(public['reports'], key=lambda r: (
            r['snapshot_ms'], r['worker_kind'], r['worker_id'], r['sequence'],
        ))
        for report in reports:
            if report['snapshot_ms'] > now or report['received_ms'] > now:
                raise ValueError('future public report')
            if report['worker_kind'] == 'edge':
                if report['worker_id'] not in self.histories:
                    raise ValueError('unknown edge identity')
                self.histories[report['worker_id']].ingest(report)
        return {
            edge: history.support(now, law['phase_support_ms'])
            for edge, history in self.histories.items()
        }

    def __call__(self, public):
        if self.terminal_fault:
            raise RuntimeError('terminal actor fault; new episode instance required')
        try:
            # No second begin_view in fallback or scoring. No shadow controller.
            view = self.common.begin_view(public)
            self.invocations += 1
            self._validate_temporal_contract(public['public_model'])
            self.last_supports = None
            if not self.fallback_latched:
                try:
                    self.last_supports = self._prepare_supports(public)
                except Contradiction as fault:
                    self.fallback_latched = True
                    self.first_filter_fault = dict(
                        invocation=self.invocations, time_ms=public['time_ms'],
                        reason=str(fault),
                    )
            from baselines.v6_policies import _best
            while not view.done:
                head = view.current()
                jid, mask = head['job_id'], head['mask']
                score = view.average_eft if self.fallback_latched else (
                    lambda j, d: support_temporal_eft(view, j, d, self.last_supports)
                )
                values = [score(jid, d) if mask[d] else math.inf for d in range(4)]
                # +inf is the existing legal infeasible-route sentinel. NaN or
                # -inf is a fault; _best retains its existing all-infinite stop.
                if any(math.isnan(v) or v == -math.inf for v in values):
                    raise ArithmeticError('invalid route score')
                destination = _best(values, mask)
                view.virtual_commit(jid, destination)
            common = view.finish()  # untouched common M0 including idle
            chosen = common['uplink_job_id']
            if chosen not in public['upload_choices']:
                chosen = None  # same existing M0 observed-choice guard
            return dict(assignments=common['assignments'], uplink_job_id=chosen)
        except Exception:
            self.terminal_fault = True
            raise  # preserve programming/schema/score error; never AVG restart

    def audit_status(self):
        """Pure public state only; runner decides separately gated logging cost.

        No score recomputation, history replay, file I/O or evaluator truth.
        These few values do not prove rank/flow attribution or containment.
        """
        return dict(
            fallback_latched=self.fallback_latched,
            first_filter_fault=self.first_filter_fault,
            terminal_fault=self.terminal_fault,
            mechanism_valid=not self.fallback_latched and not self.terminal_fault,
            invocations=self.invocations,
            static_supports=self.last_supports,
        )


def make_full_calendar():
    """Comparator is the existing actor, not a C actor forced to full support."""
    from simulator.v7_platform.actor_only_baseline import ActorOnlyBaseline
    return ActorOnlyBaseline('SEPARATE', 'M0_COMMON')


if __name__ == '__main__':
    raise SystemExit('HELD: isolated unreviewed proposal; no launch/test approval')
