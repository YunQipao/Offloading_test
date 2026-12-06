"""ONE separately gated physical API fixture. Source proposal; not executed.

Final destination scripts/v7_physical_audit.py, with project root on PYTHONPATH.
Actor reads public observation only. Evaluator-only tracing is never fed back.
"""
import json
import sys
from pathlib import Path
from fractions import Fraction
from simulator.v5_kernel import plain
from simulator.v6_workload import build_fixture_path, canonical_hash
from simulator.v6_env import V6Stepper
from simulator.v7_public_api import build_view, validate_action

class TracedStepper(V6Stepper):
    def _serve_network(self):
        before={jid:j['upload'] for jid,j in self.jobs.items()}
        active=self.active_payload
        super()._serve_network()
        self._audit('v7_payload_transition',active_payload=active,
            uploaded_before=plain(before),
            uploaded_after=plain({jid:j['upload'] for jid,j in self.jobs.items()}))

class PublicSwitchPolicy:
    def __init__(self):
        self.public_records=[];self.paused_job=None;self.pause_done=False
        self.resume_done=False;self.last_selected=None;self.observed_progress={}
    def __call__(self,obs):
        v=build_view(obs)
        for r in v['progress']:
            jid=r['job_id'];value=r['uploaded_bytes']
            if value<self.observed_progress.get(jid,0):raise AssertionError('delivered progress regressed')
            self.observed_progress[jid]=value
        sizes={r['id']:r['input_bytes'] for r in v['descriptors']}
        eligible=[j for j in v['upload_choices'] if j is not None]
        phase='ROUND_ROBIN'
        partial=[j for j in eligible if 0<self.observed_progress.get(j,0)<sizes[j]]
        if not self.pause_done and partial:
            self.paused_job=partial[0];self.pause_done=True;chosen=None;phase='EXPLICIT_PAUSE'
        elif self.pause_done and not self.resume_done and self.paused_job in eligible:
            chosen=self.paused_job;self.resume_done=True;phase='EXPLICIT_RESUME'
        elif eligible:
            later=[j for j in eligible if self.last_selected is None or j>self.last_selected]
            chosen=(later or eligible)[0]
        else:chosen=None
        if chosen is not None:self.last_selected=chosen
        a={'assignments':[{'job_id':j,'destination':1+j%2} for j in v['location_job_order']],
           'uplink_job_id':chosen}
        result=validate_action(v,a)
        self.public_records.append({'time_ms':v['time_ms'],'phase':phase,
            'progress':v['progress'],'upload_choices':v['upload_choices'],
            'upload_reasons':v['upload_reasons'],'proposed_action':result})
        return result

def main():
    spec=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=False)
    assert spec['run_id']=='V7_PHYSICAL_API_PAUSE_1'
    c=build_fixture_path('FIXED_5MS')
    for j in c['jobs']:j['input_bytes']=50000
    c['simulation_cap_ms']=1000
    law=c['public_model'];law.pop('v6_law_sha256')
    law.update(mark_input_bytes=[50000]*3,simulation_cap_ms=1000,
        fixture_work_rule='unchanged three path tasks with 50000-byte input; API pause/resume audit only')
    # Inherited caps exceed all finite payload bytes; preserve them identically.
    law['buffers']=dict(c['buffers'])
    law['v6_law_sha256']=canonical_hash(law);c['v6_law_sha256']=law['v6_law_sha256']
    (out/'physical_config.json').write_text(json.dumps(c,indent=2)+'\n')
    policy=PublicSwitchPolicy();env=TracedStepper(c,spec['seed']);env.start_episode();reward=Fraction(0);no_action_advances=0
    try:
        while not(env.terminated or env.truncated):
            step=env.advance(policy);reward+=step['reward'];no_action_advances+=int(step['controller_invocations']==0)
    finally:
        # Save available physical state/trace before any scientific assertions.
        (out/'public_records.json').write_text(json.dumps(policy.public_records,indent=2)+'\n')
        (out/'raw_trace.json').write_text(json.dumps(plain(env.trace),indent=2)+'\n')
    result=env.episode_result()
    (out/'full_result.json').write_text(json.dumps(result,indent=2)+'\n')
    assert result['status']=='COMPLETE' and len(result['per_job'])==3
    assert -reward*3==env.holding==sum(j['flow_ms'] for j in result['per_job'])
    assert all(j['uploaded_bytes']==50000 for j in result['per_job'])
    assert policy.pause_done and policy.resume_done
    records=policy.public_records
    pause=next(r for r in records if r['phase']=='EXPLICIT_PAUSE')
    resume=next(r for r in records if r['phase']=='EXPLICIT_RESUME')
    decisions=result['decisions']
    pd=next(d for d in decisions if d['start_ms']==pause['time_ms'])
    rd=next(d for d in decisions if d['start_ms']==resume['time_ms'])
    assert pd['committed'] and rd['committed']
    assert pd['validated_action']['uplink_job_id'] is None
    jid=policy.paused_job
    assert rd['validated_action']['uplink_job_id']==jid
    events=[r for r in result['trace'] if r['event']=='v7_payload_transition']
    # Raw physical evidence at every network service slot, not mask inference.
    paused=[r for r in events if pd['committed_ms']<=r['time_ms']<rd['committed_ms']]
    assert paused and all(r['active_payload'] is None for r in paused)
    before=paused[0]['uploaded_before'][str(jid)]
    assert 0<before<50000
    assert all(r['uploaded_before'][str(jid)]==before and r['uploaded_after'][str(jid)]==before for r in paused)
    resumed=[r for r in events if r['time_ms']>=rd['committed_ms'] and r['active_payload']==jid]
    assert resumed and resumed[0]['uploaded_before'][str(jid)]==before
    assert any(r['uploaded_after'][str(jid)]>before for r in resumed)
    selected=[d['validated_action']['uplink_job_id'] for d in decisions if d.get('committed') and d.get('validated_action',{}).get('uplink_job_id') is not None]
    assert len(set(selected))>=2
    differences=[{'start_ms':d['start_ms'],'proposed':d['proposed_action'],
        'late_validated':d.get('validated_action'),'committed_ms':d.get('committed_ms')}
        for d in decisions]
    (out/'result.json').write_text(json.dumps({'status':'PASS','purpose':'physical API correctness only; no headroom/performance claim',
        'completed':3,'pause_job':jid,'retained_bytes_during_pause':before,
        'pause_commit_ms':pd['committed_ms'],'resume_commit_ms':rd['committed_ms'],
        'reward_identity':True,'physical_trace_evidence':True,'public_late_differences':differences,
        'environment_steps':env.environment_steps,'location_heads':env.location_heads,'location_actions':env.location_heads,'upload_proposals':sum(d['proposed_action']['uplink_job_id'] is not None for d in decisions),'no_action_advances':no_action_advances,
        'physical_ticks':env.physical_ticks},indent=2)+'\n')
if __name__=='__main__':main()
