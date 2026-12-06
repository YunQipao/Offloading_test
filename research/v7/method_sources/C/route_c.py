"""SOURCE ONLY Route C stage1 public replay; not a deployed scheduler/PBQ.

No physical environment, private recipe, RNG, model fit or file access here.
Caller owns exact source gates, charged replay accounting and stream integrity.
"""
from collections import deque
from fractions import Fraction as F


class Contradiction(ValueError):
    pass


def number(value):
    if type(value) not in (int, float): raise ValueError('finite public number required')
    return F(str(value))


def reset_span(a, b, phase, period):
    """Source snapshot convention: resets at a<=r<b, NOT reset at b.

    Kernel boundary finalizes report snapshot at b before _release resets at b.
    The previously sampled snapshot at a was likewise before its boundary reset.
    """
    if any(type(v) is not int for v in (a, b, phase, period)) or b < a or period <= 0:
        raise ValueError('integer ordered boundaries')
    first = phase + ((a-phase+period-1)//period)*period
    first = max(phase, first)
    if first >= b: return None
    last = phase + ((b-1-phase)//period)*period
    return first, last, (last-first)//period+1


def project_credit(interval, a, b, phase, quota, period, usage_low, usage_high):
    """Conservative interval relaxation with arbitrary idling, exact rationals.

    Returns None only when the declared consumption/time/credit constraints are
    infeasible. This is not a phase likelihood or reconstructed resident queue.
    """
    lo, hi = interval
    if not (0 <= lo <= hi <= quota): raise ValueError('incoming credit interval')
    dl, dh = max(F(0), usage_low), min(usage_high, F(b-a))
    if dh < dl: return None
    resets = reset_span(a, b, phase, period)
    if resets is None:
        if dl > min(hi, F(b-a)): return None
        lower, upper = max(F(0), lo-dh), min(quota, hi-dl)
    else:
        first, last, count = resets
        # Maximum service strictly before final reset: initial credit + complete
        # intervening quota periods. The last segment starts from fresh quota.
        before_last = min(F(first-a), hi) + (count-1)*min(F(period), quota)
        final_low = max(F(0), dl-before_last)
        final_high = min(dh, F(b-last), quota)
        if final_low > final_high: return None
        lower, upper = quota-final_high, quota-final_low
    return (lower, upper) if lower <= upper else None


def current_projection(interval, snapshot, now, phase, quota, period):
    """From pre-reset report snapshot to AFTER current boundary reset.

    No usage observation is invented. First project unknown idle/service over
    [snapshot,now); if now itself resets, current credit is exactly fresh Q.
    """
    result = project_credit(interval, snapshot, now, phase, quota, period, F(0), F(now-snapshot))
    if result is not None and now >= phase and (now-phase) % period == 0:
        return quota, quota
    return result


class FixedEWMA:
    """Fixed public next-counter extrapolation, no fit/tuning/hidden target."""
    def __init__(self, alpha):
        self.alpha = number(alpha)
        if not 0 < self.alpha <= 1: raise ValueError('fixed alpha')
        self.slope = None
        self.absolute_error = F(0)
        self.forecasts = 0

    def update(self, a, old_usage, b, new_usage):
        if b <= a: raise ValueError('positive observed interval')
        if self.slope is not None:
            self.absolute_error += abs(old_usage+self.slope*(b-a)-new_usage)
            self.forecasts += 1
        observed = min(F(1), max(F(0), (new_usage-old_usage)/(b-a)))
        self.slope = observed if self.slope is None else self.alpha*observed+(1-self.alpha)*self.slope

    def evidence(self):
        return dict(alpha=float(self.alpha), slope=float(self.slope) if self.slope is not None else None,
            prequential_counter_mae_ms=float(self.absolute_error/self.forecasts) if self.forecasts else None,
            forecasts=self.forecasts, target='next delivered cumulative CPU counter; not task flow')


class CreditHistory:
    """One edge's pre-reset snapshot intervals under the frozen ideal model."""
    def __init__(self, quota, period, phases, quantum):
        self.quota, self.period, self.quantum = number(quota), period, number(quantum)
        self.initial = {phi:(self.quota,self.quota) for phi in phases}
        self.intervals = dict(self.initial)
        self.last_snapshot = 0
        self.last_usage = F(0)
        self.last_sequence = 0
        self.last_throttle = F(0)
        self.last_throttle_count = 0
        self.anchors = deque(maxlen=16)
        self.older_unseen = 0
        self.seen = set()
        self.light = [FixedEWMA(.2), FixedEWMA(.6)]
        self.latest_only = dict(self.initial)

    def ingest(self, report):
        sequence, at = report['sequence'], report['snapshot_ms']
        if type(sequence) is not int or sequence <= 0 or type(at) is not int:
            raise Contradiction('invalid public report identity/time')
        if sequence in self.seen: return 'DUPLICATE'
        self.seen.add(sequence)
        if at <= self.last_snapshot or sequence <= self.last_sequence:
            # Preserve audit, but do not rewind/replace newer causal constraints.
            self.older_unseen += 1
            return 'OLDER_NOT_REWOUND'
        usage = number(report['usage_cpu_ms'])
        throttle = number(report['own_throttle_ms'])
        tc = report['own_throttle_count']
        if type(tc) is not int or tc < self.last_throttle_count:
            raise Contradiction('decreasing/invalid throttle count')
        dt, du, dth = at-self.last_snapshot, usage-self.last_usage, throttle-self.last_throttle
        if du < 0 or dth < 0 or dth > dt:
            raise Contradiction('decreasing or impossible public counters')
        # Synthetic origin usage is exactly0; subsequent snapshots are floored.
        low = max(F(0), du-(self.quantum if self.last_sequence else F(0)))
        high = du+self.quantum
        if low+dth > dt+self.quantum: raise Contradiction('usage+throttle exceeds elapsed time')
        next_intervals = {}
        for phase, interval in self.intervals.items():
            candidate = project_credit(interval, self.last_snapshot, at, phase,
                self.quota, self.period, low, high)
            if candidate is not None: next_intervals[phase] = candidate
        if not next_intervals: raise Contradiction('all public-law phase hypotheses infeasible')
        newest = {}
        for phase, interval in self.initial.items():
            candidate = project_credit(interval, 0, at, phase, self.quota,
                self.period, usage, usage+self.quantum)
            if candidate is not None: newest[phase] = candidate
        if not newest: raise Contradiction('latest-only phase set infeasible')
        for forecast in self.light:
            forecast.update(self.last_snapshot,self.last_usage,at,usage)
        self.intervals, self.latest_only = next_intervals, newest
        self.anchors.append(dict(report))
        self.last_snapshot, self.last_usage, self.last_sequence = at, usage, sequence
        self.last_throttle, self.last_throttle_count = throttle, tc
        return 'INGESTED'

    def projection(self, now, latest_only=False):
        source = self.latest_only if latest_only else self.intervals
        result = {p:current_projection(i,self.last_snapshot,now,p,self.quota,self.period)
                  for p,i in source.items()}
        return {p:i for p,i in result.items() if i is not None}

    def evidence(self, now):
        if now < self.last_snapshot: raise ValueError('future report')
        history, latest = self.projection(now), self.projection(now,True)
        if not history or not latest: raise Contradiction('current projected support empty')
        def summary(values):
            widths = [hi-lo for lo,hi in values.values()]
            return dict(phase_count=len(values),mean_credit_width_ms=float(sum(widths)/len(widths)),
                min_credit_ms=float(min(lo for lo,hi in values.values())),
                max_credit_ms=float(max(hi for lo,hi in values.values())))
        contracted = len(history) < len(latest) or any(
            p in latest and hi-lo < latest[p][1]-latest[p][0] for p,(lo,hi) in history.items())
        return dict(history=summary(history), latest_only=summary(latest),
            chronology_contracts=contracted, report_age_ms=now-self.last_snapshot,
            latest_sequence=self.last_sequence, retained_anchors=len(self.anchors),
            older_unseen_not_rewound=self.older_unseen,
            lightweight_forecasts=[f.evidence() for f in self.light],
            coverage=None, coverage_reason='no evaluator hidden credit/phase labels admitted',
            decision_witness=None, decision_reason='same-G/PBQ arrival and service contract remains open')


def committed_app_debt(public, report):
    """Conditional total committed app CPU interval, NOT resident/ready debt."""
    law = public['public_model']
    key = report['worker_kind'], report['worker_id']
    if key[0] not in ('local','edge'): raise ValueError('worker kind')
    speed = number(law['local_speed'] if key[0]=='local' else law['edge_speed'][key[1]-1])
    jobs = {j['id']:j for j in public['descriptors']}
    total = F(0)
    for command in public['commands']:
        if command['issued_ms'] > report['snapshot_ms']: continue
        jid, dest = command['job_id'],command['destination']
        if jid not in jobs: raise Contradiction('bound task description absent')
        worker = ('local',jobs[jid]['user']) if dest == 0 else ('edge',dest)
        if worker == key: total += number(jobs[jid]['estimated_work_ms'])/speed
    used = number(report['usage_cpu_ms'])-report['sequence']*number(law['reports_cpu_ms'])
    quantum = number(law['counter_quantum_ms'])
    if used+quantum < 0 or used > total+quantum:
        raise Contradiction('report/application conservation inconsistent with known binding history')
    used_lo, used_hi = max(F(0),used), max(F(0),used+quantum)
    return dict(committed_app_cpu_ms=float(total), consumed_app_cpu_interval_ms=[float(used_lo),float(used_hi)],
        remaining_committed_app_cpu_interval_ms=[float(max(F(0),total-used_hi)),float(max(F(0),total-used_lo))],
        resident_ready_interpretation=False,
        condition='all prior committed app descriptions/issued actions known; fixed ordered report CPU; no other consumers')


class PublicTemporalReplay:
    """Public causal stream ingestion only. NEVER a callable deployment actor."""
    def __init__(self):
        self.law_hash = None
        self.last_time = None
        self.edges = None
        self.rows = 0
        self.contractions = 0

    def ingest(self, public):
        from simulator.v7_platform.public_bridge import validate_law
        validate_law(public['public_model'])
        law, now = public['public_model'],public['time_ms']
        if law['host_values'] != [1] or law['host_pi'] != [1] or law['v6_cpu_mode'] != 'ideal_bucket':
            raise ValueError('frozen host1 ideal credit law only, not Linux service')
        if self.last_time is not None and now <= self.last_time: raise ValueError('nonincreasing public callback stream')
        if self.law_hash is not None and law['v6_law_sha256'] != self.law_hash: raise ValueError('law changed')
        if self.edges is None:
            self.edges = {edge:CreditHistory(law['edge_Q_ms'][edge-1],law['edge_P_ms'][edge-1],
                law['phase_support_ms'],law['counter_quantum_ms']) for edge in range(1,law['edges']+1)}
        self.law_hash,self.last_time = law['v6_law_sha256'],now
        reports = sorted(public['reports'],key=lambda r:(r['snapshot_ms'],r['worker_kind'],r['worker_id'],r['sequence']))
        conservation = []
        for report in reports:
            if report['snapshot_ms'] > now or report['received_ms'] > now: raise ValueError('future public report')
            conservation.append(dict(worker_kind=report['worker_kind'],worker_id=report['worker_id'],
                sequence=report['sequence'],debt=committed_app_debt(public,report)))
            if report['worker_kind']=='edge': self.edges[report['worker_id']].ingest(report)
        diagnostics = {edge:history.evidence(now) for edge,history in self.edges.items()}
        self.rows += 1
        self.contractions += int(any(r['chronology_contracts'] for r in diagnostics.values()))
        return dict(public_time_ms=now,invocation_ordinal=self.rows,edges=diagnostics,
            conservation=conservation,contraction_invocations=self.contractions,
            class_status='REPLAY_ONLY_NO_CLOSED_LOOP_ACTIONS',
            estimator_status='set-valued outer constraints; equal-phase posterior NOT claimed')


if __name__ == '__main__':
    raise SystemExit('HELD: public replay is a charged experiment requiring exact external review/runner')
