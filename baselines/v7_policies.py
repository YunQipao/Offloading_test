"""V7 mature traditional baselines, promoted for review; UNEXECUTED.

Not a novel method, not a port of failed enhanced-calendar search. No physical
state, workload, seed, evaluator, future sample, model fit or training import.
Promoted source still requires independent exact source/config review before execution.
"""
from collections import deque
import math
from methods.v6_features import FeatureBuilder,DecisionView,_hash
from baselines.v6_policies import BaselinePolicy
from baselines.v5_simple_controls import SimpleSchemaError
from simulator.v7_public_api import build_view,validate_action

FAMILIES=('ALL_LOCAL','AVG_EFT','CPU_ONLY','SEPARATE')
UPLOAD_RULES=('M0_COMMON','M1_REMAINING_AIRTIME')

class V7FeatureBuilder(FeatureBuilder):
    """Explicit widened dimensions; law is never relabeled users20/jobs40.

    Only traditional scalar control uses this adapter. Inherited V6 feature
    normalizers are diagnostic compatibility vectors, NOT a V7 learning schema.
    Future learning must separately freeze per-user/job/scale normalization.
    """
    def begin(self,observation):
        law=observation['public_model']
        if law.get('v6_version')!='v6-host1-burst-markov-v1' or law.get('v6_fixture'):
            raise SimpleSchemaError('unsupported inherited physical interface')
        if law.get('v7_model_version')!='v7-SL-e2-coupledmarks-staggered-v1':
            raise SimpleSchemaError('not reviewed V7 proposal law')
        users,jobs,edges=law['users'],law['required_jobs'],law['edges']
        per_user=law.get('jobs_per_user')
        if (type(users) is not int or not 1<=users<=50 or type(per_user) is not int or not 1<=per_user<=30
            or type(jobs) is not int or jobs!=users*per_user or edges!=3):
            raise SimpleSchemaError('V7 finite dimension envelope')
        content={k:v for k,v in law.items() if k!='v6_law_sha256'}
        if _hash(content)!=law.get('v6_law_sha256'):
            raise SimpleSchemaError('inherited public-law identity mismatch')
        core={k:v for k,v in content.items() if k!='v7_model_sha256'}
        if _hash(core)!=law.get('v7_model_sha256'):
            raise SimpleSchemaError('V7 public-law identity mismatch')
        if law.get('v7_family') not in ('S','L') or law.get('v7_nominal_local_rho') not in (.2,.6,.9):
            raise SimpleSchemaError('unreviewed family/load')
        now=observation['time_ms']
        if self.last_time is not None and now<=self.last_time:
            raise SimpleSchemaError('nonincreasing public snapshot time')
        if self.last_law_hash is not None and self.last_law_hash!=law['v6_law_sha256']:
            raise SimpleSchemaError('public law changed within episode')
        self.scalar._ingest(observation)
        for report in observation['reports']:
            key=(report['worker_kind'],report['worker_id'])
            if self.report_versions.get(key)!=report['sequence']:
                self.usage_history.setdefault(key,deque(maxlen=16)).append((report['snapshot_ms'],report['usage_cpu_ms']))
                self.report_versions[key]=report['sequence']
        self.last_time=now;self.last_law_hash=law['v6_law_sha256'];self.invocations+=1
        return DecisionView(self,observation)
    build=begin

class V7BaselinePolicy(BaselinePolicy):
    """Four inherited location rules + same legal upload authority.

    M0_COMMON uses inherited commonradioaction (including its possible idle).
    M1_REMAINING_AIRTIME uses ordinary SRPT on publicly estimated remaining
    input airtime, with common report-derived radio estimator; no CPU calendar
    search. Every rule may choose only the same public upload mask, incl PAUSE.
    New assignments become upload-eligible only after paid ACK, never in-batch.
    """
    def __init__(self,family='AVG_EFT',upload_rule='M0_COMMON'):
        if family not in FAMILIES or upload_rule not in UPLOAD_RULES:
            raise ValueError('unreviewed baseline rule')
        super().__init__(family)
        self.features=V7FeatureBuilder()
        self.upload_rule=upload_rule
        self.upload_heads=0;self.upload_nontrivial_heads=0
        self.public_mask_filtered_common=0;self.last_public_mask=None
        self.last_upload_scores=[]
    def __call__(self,observation):
        # Validate wire, positive public fields and observed mask BEFORE using
        # inherited helper. Preserve original full PUBLIC law for its declared
        # grant/telemetry/phase constants, never fake dimensions or sampled state.
        public=build_view(observation)
        view=self.features.begin(observation)
        self.last_scores=[]
        if list(view.unbound_job_ids)!=public['location_job_order']:
            raise SimpleSchemaError('location mask/helper disagreement')
        while not view.done:
            head=view.current()
            destination=self.select_destination(view,head)
            view.virtual_commit(head['job_id'],destination)
        common=view.finish()
        mask=public['upload_choices'];self.last_public_mask=list(mask)
        self.last_upload_scores=[]
        if self.upload_rule=='M0_COMMON':
            chosen=common['uplink_job_id']
            if chosen not in mask:
                chosen=None;self.public_mask_filtered_common+=1
        else:
            byjob={j['id']:j for j in public['descriptors']}
            progress={j['job_id']:j for j in public['progress']}
            candidates=[]
            for jid in mask:
                if jid is None:continue
                j=byjob[jid]
                remaining=max(0,j['input_bytes']-progress.get(jid,{}).get('uploaded_bytes',0))
                rate=view.rates[j['user']]
                if not isinstance(rate,(float,int)) or not math.isfinite(rate) or rate<=0:
                    raise SimpleSchemaError('public estimated radio rate must be positive')
                score=remaining/rate
                candidates.append((score,j['release_ms'],jid))
                self.last_upload_scores.append(dict(job_id=jid,estimated_remaining_bytes=remaining,estimated_airtime_ms=score))
            chosen=min(candidates)[2] if candidates else None
        action=dict(assignments=common['assignments'],uplink_job_id=chosen)
        action=validate_action(public,action)
        self.invocations+=1;self.heads+=len(view.head_records)
        self.upload_heads+=1;self.upload_nontrivial_heads+=int(len(mask)>1)
        self.last_batch=view.head_records
        self.last_radio=dict(rule=self.upload_rule,public_choices=list(mask),selected_job_id=chosen,
            scores=list(self.last_upload_scores),mask_semantics=public['mask_semantics'])
        return action
    def evidence(self):
        out=super().evidence()
        out.update(interface='v7-traditional-location-upload-proposal-v1',upload_rule=self.upload_rule,
            same_common_radio=self.upload_rule=='M0_COMMON',upload_heads=self.upload_heads,
            upload_nontrivial_heads=self.upload_nontrivial_heads,
            public_mask_filtered_common=self.public_mask_filtered_common,
            control_scope='same public assignments/upload/pause permissions; deterministic algorithms differ only in choice',
            learned_components=False,novelty_claim=False,
            compatibility_feature_vectors='legacy V6 clipping/scales logged only; no V7 learning validity claim',
            location_method_reuse='ALL_LOCAL/AVG_EFT/CPU_ONLY/SEPARATE inherited unchanged scalar scoring, SEPARATE100phase arithmetic proxy not exact phase inference')
        return out
