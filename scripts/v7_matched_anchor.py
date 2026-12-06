"""One PublicAPI-M1 deterministic oracle certificate, not a general optimum."""
import json,math,sys
from pathlib import Path
from fractions import Fraction as F
from simulator.v6_workload import build_fixture_path
from simulator.v7_joint_env import V7JointStepper
from simulator.v7_public_api import build_view,validate_action,PublicContractError

def immediate_local(obs):
    view=build_view(obs)
    return {'assignments':[{'job_id':j,'destination':0} for j in view['location_job_order']], 'uplink_job_id':None}

def bounds(c):
    n=c['network'];enc=c['encoding'];d=c['delta_ms'];grid=c['decision_interval_ms'];delay=c['fixed_decision_latency_ms']+c['fixed_late_validation_latency_ms']
    slot=lambda size,rate:d*math.ceil(F(str(size))/F(str(rate))/d)
    ctrl=lambda t:grid*math.ceil(F(t)/grid)+delay
    rows=[]
    assert not n.get('uplink_series') and c['service']=='ideal_bucket'
    for j in c['jobs']:
        r=j['release_ms'];known=r+slot(enc['descriptor_bytes'],n['uplink_bytes_per_ms'])+n['radio_propagation_ms']
        cmd=ctrl(known)+slot(enc['grant_bytes'],n['downlink_bytes_per_ms'])+n['radio_propagation_ms']
        local=cmd+slot(j['actual_work_ms'],c['local']['speed'])-r
        ack=cmd+slot(enc['command_receipt_ack_bytes'],n['uplink_bytes_per_ms'])+n['radio_propagation_ms']
        remote=[]
        for e in c['edges']:
            ready=ctrl(ack)+slot(j['input_bytes'],n['uplink_bytes_per_ms'])+n['radio_propagation_ms']+slot(j['input_bytes'],n['forward_bytes_per_ms'])+n['fabric_propagation_ms']
            finish=ready+slot(j['actual_work_ms'],e['speed'])+slot(j['result_bytes'],n['reverse_bytes_per_ms'])+n['fabric_propagation_ms']+slot(j['result_bytes'],n['downlink_bytes_per_ms'])+n['radio_propagation_ms']
            remote.append(finish-r)
        rows.append({'job_id':j['id'],'local_flow_bound_ms':local,'remote_flow_bound_ms':min(remote)})
    return rows

def main():
    if not __debug__:raise RuntimeError('optimization forbidden')
    s=json.loads(Path(sys.argv[1]).read_text());o=Path(sys.argv[2]);o.mkdir(exist_ok=False)
    assert s['run_id']=='V7_MATCHED_ANCHOR_1' and s['launch_authorized']
    c=build_fixture_path('FIXED_5MS');lb=bounds(c);(o/'physical_config.json').write_text(json.dumps(c,indent=2)+'\n')
    e=V7JointStepper(c,0);e.start_episode();reward=F();no_calls=0
    initial=build_view(e.observation());assert initial['location_job_order']==[]
    try:validate_action(initial,{'assignments':[{'job_id':0,'destination':0}],'uplink_job_id':None})
    except PublicContractError:rejected=True
    else:rejected=False
    assert rejected,'unknown-ID early prebinding must be illegal at invocation'
    while not(e.terminated or e.truncated):
        row=e.advance(immediate_local);reward+=row['reward'];no_calls+=int(row['controller_invocations']==0)
    result=e.episode_result();(o/'full_result.json').write_text(json.dumps(result,indent=2)+'\n')
    assert result['status']=='COMPLETE' and -reward*3==e.holding
    assert [x['flow_ms'] for x in result['per_job']]==[25,27,29]
    assert [x['local_flow_bound_ms'] for x in lb]==[25,27,29]
    assert [x['remote_flow_bound_ms'] for x in lb]==[37,38,39]
    assert e.holding==sum(min(x['local_flow_bound_ms'],x['remote_flow_bound_ms']) for x in lb)
    (o/'result.json').write_text(json.dumps(dict(status='PASS',certificate='PUBLIC_API_INVOCATION_LEGAL_M1_OPTIMUM_FIXED_DETERMINISTIC_ONLY',mean_flow_model_ms=result['mean_flow_ms'],lower_bound=lb,early_unknown_binding_rejected=rejected,physical_evaluations=1,environment_steps=e.environment_steps,location_actions=e.location_heads,upload_proposals=0,no_action_advances=no_calls,physical_ticks=e.physical_ticks,scope='API-at-invocation domain only; NOT unrestricted raw Kernel wire actions or S/L global optimality'),indent=2)+'\n')
if __name__=='__main__':main()
