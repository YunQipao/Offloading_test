"""Route A initial source, UNEXECUTED; requires exact shared-source gate.

One placement sweep / one upload front move, no physical simulator dependency.
Public-only scalar construction is owned by ActorOnlyBaseline.begin_view.
No import or test of this file has been performed by its author.
"""
from copy import copy, deepcopy
import math

SEALED_DESIGN_SHA256 = 'f6bc0e48d02dfdc2d3ef8256dbb8ae077a71ec11f8b21f766a2a734dd627f93f'


def _finite_positive(x):
    return isinstance(x, (int, float)) and math.isfinite(x) and x > 0


def _order(scalar, jid):
    return scalar.jobs[jid]['release_ms'], jid


def _planning_copy(view):
    """Copy numerical planning state, not estimator history or an environment."""
    out = copy(view)
    out.state = deepcopy(view.state)
    out.assignments = []
    out.head_records = []
    out.position = 0
    out.radio_summary = None
    out._finished = None
    # Shared estimator is read-only while planning. Counters use a private copy.
    out.scalar = copy(view.scalar)
    out.scalar.count = dict(view.scalar.count)
    out.builder = copy(view.builder)
    out.builder.scalar = out.scalar
    return out


class VisibleRecurrence:
    """Reduced mean-service recurrence; NOT a physical rollout or bound.

    Every job has one current stage class. Completed evidence dominates queues.
    Only unfinished mean CPU is retained; no service inferred from CPU_start.
    """
    def __init__(self, view, public):
        self.view, self.public = view, public
        self.s, self.law, self.now = copy(view.scalar), view.law, view.now
        self.s.count = dict(view.scalar.count)
        self.new_ids = tuple(view.unbound_job_ids)
        self.bound = {j: c['destination'] for j, c in self.s.commands.items()}
        self.jobs = tuple(sorted((j for j in self.s.jobs if j not in self.s.usable),
                                 key=lambda j: _order(self.s, j)))
        self.calls = 0
        self.last_classes = {}
        # Only these two queues exist in the guarded public wire schema.
        self.visible = {}
        self.forward_order = []
        for resource in ('forward', 'downlink'):
            for row in public['gateway_queues'].get(resource, []):
                jid, kind = row.get('job_id'), row['kind']
                identity = resource, kind, jid
                if jid is None or kind not in ('input', 'result', 'command'):
                    continue  # aggregate generic control is already in AVG debt
                amount = row['bytes_remaining']
                if identity in self.visible:
                    raise ValueError('duplicate unique public stage record')
                self.visible[identity] = amount
                if resource == 'forward' and kind == 'input':
                    self.forward_order.append(jid)
        self.ready_stamp = {}
        for key, report in self.s.reports.items():
            for jid in set(report['waiting_job_ids']) | set(report['started_job_ids']):
                self.ready_stamp[jid] = report['snapshot_ms']
            if report['running_job_id'] is not None:
                self.ready_stamp[report['running_job_id']] = report['snapshot_ms']

    def state_for(self, destinations):
        """Rebuild only virtual reservation scalars from the same ingested base."""
        state = deepcopy(self.view.state)
        for jid in self.new_ids:
            d = destinations[jid]
            if not self.s._feasible(jid, d, state):
                return None
            self.s._commit_virtual(jid, d, state, self.view.rates,
                                   self.view.later_rates)
            j = self.s.jobs[jid]
            state['stage'][jid] = dict(cpu=self.s._mean_cpu(jid, d),
                up_bytes=j['input_bytes'] if d else 0,
                fwd=j['input_bytes'] if d else 0,
                rev=j['result_bytes'] if d else 0,
                down_future=j['result_bytes'] if d else 0,
                key=('edge', d) if d else ('local', j['user']))
        return state

    def initial_order(self, destinations):
        state = self.state_for(destinations)
        if state is None:
            raise ValueError('AVG incumbent reservation infeasible')
        return [j for j in self.jobs if destinations[j] and
                state['stage'][j]['up_bytes'] > 0]

    def _command_and_ack(self, jid, state, alpha, down):
        """Absolute delivery/selection forecasts using AVG debt and legal grid.

        New/pending ACK cannot grant an action in this invocation. Grid formula
        is relative to global time zero; forecast only, never extends mask.
        """
        law, s, t = self.law, self.s, self.now
        j = s.jobs[jid]
        c = s.commands.get(jid)
        g = s.status.get(jid, {})
        if c is not None and c.get('device_receipt_ms') is not None:
            command = t  # already-delivered command, do not charge it twice
        else:
            grant = self.visible.get(('downlink', 'command', jid),
                0 if g.get('command_serialized_ms') is not None else law['grant_bytes'])
            command = t + self.view.delay + (state['down_ready'] + grant)/down
            command += law['radio_propagation_ms']
        if c is not None and c.get('ack_received_ms') is not None:
            return command, t
        ack = command + state['ack']/alpha
        ack += law['command_receipt_ack_bytes']/(self.view.rates[j['user']]*alpha)
        ack += law['radio_propagation_ms']
        grid = law['decision_interval_ms']
        upload_choice = grid*math.ceil(ack/grid) + self.view.delay
        return command, upload_choice

    def evaluate(self, destinations, pi, pause=False):
        self.calls += 1
        state = self.state_for(destinations)
        if state is None:
            return math.inf, {}
        alpha, reverse, down = self.s._capacities(state)
        forward = self.law['forward_bytes_per_ms']
        if not all(_finite_positive(x) for x in (alpha, reverse, down, forward)):
            return math.inf, {}
        if any(not _finite_positive(state['f'][k]) for k in state['f']):
            return math.inf, {}
        t, law, s = self.now, self.law, self.s
        grid = law['decision_interval_ms']
        rp, fp = law['radio_propagation_ms'], law['fabric_propagation_ms']
        # Report-only initial CPU debt: subtract every unfinished application
        # exactly once, including apps not yet input-ready. Future apps enter
        # their predicted arrival queue below, not this initial worker debt.
        report_debt = dict(state['D'])
        for jid, stage in state['stage'].items():
            report_debt[stage['key']] -= stage['cpu']
        for key in report_debt:
            if report_debt[key] < -1e-7:
                raise ValueError('negative report-only debt: duplicate CPU stage')
            report_debt[key] = max(0., report_debt[key])
        finish = {k: t + report_debt[k]/state['f'][k] for k in state['f']}
        cpu_finish, classes, ready, pending_forward = {}, {}, {}, {}
        background = {k: [] for k in state['f']}
        for jid in self.jobs:
            d = destinations[jid]
            stage = state['stage'][jid]
            c = s.commands.get(jid, {})
            if jid in s.cpu_done:
                classes[jid] = 'CPU_DONE_RETURN_PENDING'
                cpu_finish[jid] = t
            elif jid in s.cpu_ready:
                classes[jid] = 'CPU_BACKGROUND'
                background[stage['key']].append(jid)
            elif d == 0:
                classes[jid] = 'LOCAL_COMMAND_PENDING'
                # Alpha is needed only for remote ACK; no payload fabricated.
                ready[jid] = self._command_and_ack(jid, state, alpha, down)[0]
            elif stage['up_bytes'] > 0:
                classes[jid] = 'UPLOAD_PENDING'
            elif stage['fwd'] > 0:
                classes[jid] = 'FORWARD_PENDING'
                pending_forward[jid] = t
            else:
                classes[jid] = 'FORWARD_IN_TRANSIT'
                g = s.status.get(jid, {})
                stamp = g.get('forward_serialized_ms')
                ready[jid] = max(t, stamp + fp) if stamp is not None else t+fp
        # Delivered report queue precedence is fixed in the surrogate. Unknown
        # ready members follow it deterministically. No completed member repeats.
        for key, members in background.items():
            report = s.reports.get(key, {})
            preferred = [report.get('running_job_id')] + report.get('waiting_job_ids', [])
            ordered, seen = [], set()
            for jid in preferred:
                if jid in members and jid not in seen:
                    ordered.append(jid); seen.add(jid)
            ordered += sorted((j for j in members if j not in seen), key=lambda j:
                (self.ready_stamp.get(j, t),) + _order(s, j))
            for jid in ordered:
                finish[key] += state['stage'][jid]['cpu']/state['f'][key]
                cpu_finish[jid] = finish[key]
        # One continuous shared upload sequence; stale byte evidence is retained.
        expected = {j for j in self.jobs if classes[j] == 'UPLOAD_PENDING'}
        if len(pi) != len(set(pi)) or set(pi) != expected:
            raise ValueError('forecast upload order must cover each pending job once')
        uplink_end = t + state['ack']/alpha + (grid if pause else 0)
        for jid in pi:
            release = self._command_and_ack(jid, state, alpha, down)[1]
            rate = self.view.rates[s.jobs[jid]['user']]*alpha
            if not _finite_positive(rate):
                return math.inf, {}
            uplink_end = max(uplink_end, release) + state['stage'][jid]['up_bytes']/rate
            pending_forward[jid] = uplink_end + rp
        # Preserve delivered forward FIFO, then sort future predicted arrivals.
        fixed = [j for j in self.forward_order if j in pending_forward]
        fixed_set = set(fixed)
        future = sorted((j for j in pending_forward if j not in fixed_set),
                        key=lambda j: (pending_forward[j],) + _order(s, j))
        forward_end = t
        # Generic already-visible forward control bytes are AVG initial debt;
        # app input bytes are accounted individually and never charged twice.
        generic_fwd = state['fwd'] - sum(stage['fwd'] for stage in state['stage'].values())
        if generic_fwd < -1e-7:
            raise ValueError('forward stage double accounting')
        forward_end += max(0., generic_fwd)/forward
        for jid in fixed + future:
            forward_end = max(forward_end, pending_forward[jid])
            forward_end += state['stage'][jid]['fwd']/forward
            ready[jid] = forward_end + fp
        byworker = {k: [] for k in state['f']}
        for jid, arrival in ready.items():
            byworker[state['stage'][jid]['key']].append((arrival, jid))
        for key, rows in byworker.items():
            for arrival, jid in sorted(rows, key=lambda x: (x[0],) + _order(s, x[1])):
                finish[key] = max(arrival, finish[key])
                finish[key] += state['stage'][jid]['cpu']/state['f'][key]
                cpu_finish[jid] = finish[key]
        gate = t + (state['down_ready'] + state['down_future'])/down
        completion = {}
        for jid in self.jobs:
            if jid not in cpu_finish:
                raise ValueError('visible job lacks unique CPU/return stage')
            if not destinations[jid]:
                completion[jid] = cpu_finish[jid]
                continue
            stage = state['stage'][jid]
            # No duplicate reverse/result stage if positive downstream evidence.
            revbytes = stage['rev']
            serialized = s.status.get(jid, {}).get('result_serialized_ms')
            if serialized is not None:
                completion[jid] = max(t, serialized+rp)
                continue
            downbytes = self.visible.get(('downlink', 'result', jid), stage['down_future'])
            back = cpu_finish[jid] + revbytes/reverse + (fp if revbytes else 0)
            completion[jid] = max(back, gate) + downbytes/down + rp
        self.last_classes = classes
        return math.fsum(completion.values()), completion


class RouteA:
    """Single candidate; component flags are preregistered factorial ablations."""
    def __init__(self, *, placement=True, upload=True, public_frontend=None):
        if type(placement) is not bool or type(upload) is not bool:
            raise TypeError('ablation switches must be bool')
        if public_frontend is None:
            # Declared shared API; dependency has not been imported/tested here.
            from simulator.v7_platform.actor_only_baseline import ActorOnlyBaseline
            public_frontend = ActorOnlyBaseline('AVG_EFT', 'M0_COMMON')
        self.frontend = public_frontend
        self.placement, self.upload = placement, upload
        self.last_evidence = None

    def __call__(self, public):
        view = self.frontend.begin_view(public)  # once: no whole baseline call
        plan = _planning_copy(view)
        while not plan.done:
            jid = plan.target
            mask = plan.legal_mask()
            options = [(plan.average_eft(jid, d), d) for d in range(4) if mask[d]]
            finite = [x for x in options if math.isfinite(x[0])]
            if not finite:
                # Existing simple controller's degenerate policy is the lowest
                # legal destination. Do not fabricate a positive service rate.
                finite = [(math.inf, min(d for unused, d in options))]
            best = finite[0]
            for item in finite[1:]:
                if item[0] < best[0]-1e-9 or (abs(item[0]-best[0]) <= 1e-9 and item[1] < best[1]):
                    best = item
            plan.virtual_commit(jid, best[1])
        common = plan.commonradioaction()
        if common not in public['upload_choices']:
            common = None
        recurrence = VisibleRecurrence(view, public)
        destinations = dict(recurrence.bound)
        destinations.update({r['job_id']: r['destination'] for r in plan.assignments})
        pi = recurrence.initial_order(destinations)
        evidence = dict(schema='route-A-evidence-v1', design_sha256=SEALED_DESIGN_SHA256,
            placement_enabled=self.placement, upload_enabled=self.upload,
            common_upload=common, placement_changes=[], upload_options=[],
            source_status='UNEXECUTED_REQUIRES_FINAL_SOURCE_GATE')
        initial_score, unused = recurrence.evaluate(destinations, pi)
        if not math.isfinite(initial_score):
            evidence.update(fallback='NONPOSITIVE_OR_NONFINITE_SURROGATE_CAPACITY',
                            recurrence_evaluations=recurrence.calls)
            self.last_evidence = evidence
            return dict(assignments=[dict(r) for r in plan.assignments], uplink_job_id=common)
        if self.placement:
            for jid in recurrence.new_ids:
                old = destinations[jid]
                base_score, base_cs = recurrence.evaluate(destinations, pi)
                winner = (base_score, old, destinations, pi, base_cs)
                for d in range(4):
                    if d == old:
                        continue
                    proposed = dict(destinations); proposed[jid] = d
                    order = [j for j in pi if j != jid]
                    if d:
                        order.append(jid)
                    score, cs = recurrence.evaluate(proposed, order)
                    if score < winner[0]:  # exact tie retains incumbent
                        winner = score, d, proposed, order, cs
                if winner[1] != old:
                    own = winner[4][jid] - base_cs[jid]
                    evidence['placement_changes'].append(dict(job_id=jid, old=old,
                        new=winner[1], delta_sum=winner[0]-base_score, delta_own=own,
                        delta_others=winner[0]-base_score-own))
                destinations, pi = winner[2], winner[3]
        chosen = common
        if self.upload:
            choices = [common] + sorted((j for j in public['upload_choices']
                if j is not None and j != common), key=lambda j: _order(view.scalar, j))
            winner_score = math.inf
            base_score, base_cs = recurrence.evaluate(destinations, pi)
            for candidate in choices:
                # Report completion may obsolete a public-mask ID while byte
                # evidence remains stale. It is still an allowed action; its
                # forecast has no remaining upload stage, so no new stage is made.
                order = pi if candidate is None or candidate not in pi else [candidate] + [j for j in pi if j != candidate]
                score, cs = recurrence.evaluate(destinations, order, pause=candidate is None)
                own = 0 if candidate is None else cs.get(candidate, 0)-base_cs.get(candidate, 0)
                evidence['upload_options'].append(dict(job_id=candidate, score=score,
                    delta_sum=score-base_score, delta_own=own,
                    delta_others=score-base_score-own))
                if score < winner_score:  # common-first exact ties preserve common
                    winner_score, chosen = score, candidate
        evidence.update(recurrence_evaluations=recurrence.calls,
            visible_jobs=len(recurrence.jobs), selected_upload=chosen,
            mechanism_no_placement_change=not evidence['placement_changes'],
            mechanism_no_upload_change=chosen == common,
            stage_classes=dict(recurrence.last_classes))
        self.last_evidence = evidence  # bounded last invocation only; no timed audit IO
        return dict(assignments=[dict(job_id=j, destination=destinations[j])
            for j in recurrence.new_ids], uplink_job_id=chosen)

    def evidence(self):
        return deepcopy(self.last_evidence)
