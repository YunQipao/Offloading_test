"""PROPOSED minimal traditional baseline; same scalar decisions, no vectors/trace.

No policy candidate, NN, calendar rescue, hidden state or physical rollout.
Imports are deferred until separately authorized execution.
"""
import math
from collections import deque
from .public_bridge import as_legacy_observation, validate_law

def _thin_view_class():
    from methods.v6_features import DecisionView
    class ThinDecisionView(DecisionView):
        def current(self):
            return None if self.target is None else dict(job_id=self.target,mask=self.legal_mask())
        def virtual_commit(self, job_id, destination=None):
            if destination is None: destination,job_id = job_id,self.target
            if self._finished is not None or job_id != self.target:
                raise ValueError('oldest-first virtual binding required')
            if type(destination) is not int or not 0 <= destination < 4 or not self.legal_mask()[destination]:
                raise ValueError('masked destination')
            self.scalar._commit_virtual(job_id,destination,self.state,self.rates,self.later_rates)
            row = dict(job_id=job_id,destination=destination)
            self.assignments.append(row)
            self.position += 1
            self.builder.location_heads += 1
            return dict(row)
    return ThinDecisionView

class ActorOnlyBaseline:
    def __init__(self, family='AVG_EFT', upload_rule='M0_COMMON'):
        from methods.v6_features import FeatureBuilder
        if family not in ('ALL_LOCAL','AVG_EFT','CPU_ONLY','SEPARATE') or upload_rule not in ('M0_COMMON','M1_REMAINING_AIRTIME'):
            raise ValueError('reviewed scalar baseline family/rule required')
        self.family,self.upload_rule = family,upload_rule
        self.builder = FeatureBuilder()
        self.view_class = _thin_view_class()

    def begin_view(self, public):
        """Ingest ONCE, return public scalar state before any virtual action.

        Common reusable preprocessing for every controller. No baseline action
        is computed here. The caller owns subsequent virtual commits and must
        not call this twice for the same invocation (time guard rejects that).
        All bridge/preprocessing cost remains inside the online callback.
        """
        raw = as_legacy_observation(public)
        law = raw['public_model']; validate_law(law)
        if (law['users'],law['jobs_per_user'],law['required_jobs'],law['edges']) != (20,10,200,3):
            raise ValueError('unreviewed dimensions')
        if law['v7_application'] not in ('GRAY','MOBILENET') or law['v7_nominal_local_rho'] not in (.2,.6,.9):
            raise ValueError('unreviewed application/load')
        if (law['local_speed'],law['edge_speed'],law['edge_Q_ms'],law['edge_P_ms']) != (.25,[.625,1.,1.5],[50]*3,[100]*3):
            raise ValueError('unreviewed physical law')
        if (law['v6_version'],law['v6_cpu_mode'],law['v6_radio_mode']) != ('v6-host1-burst-markov-v1','ideal_bucket','variable'):
            raise ValueError('unreviewed physical regime')
        expected = {'FIXED_5MS':('COMMON_FIXED_5MS',[4,1]),'ACTUAL_WALL':('ACTUAL_WALL',[None,0])}
        if law['v6_cost_regime'] not in expected or (law['declared_controller_cost_regime'],law['fixed_reference_stage_budgets_ms']) != expected[law['v6_cost_regime']]:
            raise ValueError('clock metadata')
        b = self.builder; now = raw['time_ms']
        if b.last_time is not None and now <= b.last_time: raise ValueError('nonincreasing observation')
        if b.last_law_hash is not None and b.last_law_hash != law['v6_law_sha256']: raise ValueError('law changed')
        b.scalar._ingest(raw)
        for r in raw['reports']:
            key = (r['worker_kind'],r['worker_id'])
            if b.report_versions.get(key) != r['sequence']:
                b.usage_history.setdefault(key,deque(maxlen=16)).append((r['snapshot_ms'],r['usage_cpu_ms']))
                b.report_versions[key] = r['sequence']
        b.last_time,b.last_law_hash = now,law['v6_law_sha256']; b.invocations += 1
        view = self.view_class(b,raw)
        if list(view.unbound_job_ids) != public['location_job_order']: raise ValueError('mask disagreement')
        return view

    def __call__(self, public):
        from baselines.v6_policies import _best, temporal_eft
        view = self.begin_view(public)
        while not view.done:
            head = view.current(); jid,mask = head['job_id'],head['mask']
            if self.family == 'ALL_LOCAL': destination = 0
            else:
                score = view.cpu_only_eft if self.family == 'CPU_ONLY' else (lambda j,d: temporal_eft(view,j,d)) if self.family == 'SEPARATE' else view.average_eft
                destination = _best([score(jid,d) if mask[d] else math.inf for d in range(4)],mask)
            view.virtual_commit(jid,destination)
        common = view.finish()  # exact inherited commonradioaction incl possible idle
        mask = public['upload_choices']
        if self.upload_rule == 'M0_COMMON':
            chosen = common['uplink_job_id'] if common['uplink_job_id'] in mask else None
        else:
            jobs = {j['id']:j for j in public['descriptors']}
            progress = {r['job_id']:r for r in public['progress']}
            candidates = []
            for jid in mask:
                if jid is None: continue
                j = jobs[jid]; rate = view.rates[j['user']]
                if not isinstance(rate,(int,float)) or not math.isfinite(rate) or rate <= 0: raise ValueError('radio rate')
                remaining = max(0,j['input_bytes']-progress.get(jid,{}).get('uploaded_bytes',0))
                candidates.append((remaining/rate,j['release_ms'],jid))
            chosen = min(candidates)[2] if candidates else None
        # Common shared guard owns detached legality validation once after return.
        return dict(assignments=common['assignments'],uplink_job_id=chosen)
