"""One preregistered V7 synthetic ALL_LOCAL cost probe, not a model certificate."""
import hashlib,json,sys,time
from pathlib import Path
from simulator.v6_workload import build_main,canonical_hash
from simulator.v6_env import V6Stepper
from baselines.v5_simple_controls import SimpleController

def main():
    spec=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=False)
    started=time.perf_counter();c=build_main(spec['seed'],cost_regime='FIXED_5MS')
    template=c['jobs'];jobs=[]
    for u in range(20):
        for k in range(10):
            j=dict(template[2*u+k%2]);j.update(id=10*u+k,release_ms=k*278+u,estimated_work_ms=50,actual_work_ms=50,input_bytes=250000,result_bytes=5000);jobs.append(j)
    c['jobs']=jobs;c['arrival_window_ms']=2800;c['buffers']['jobs_max']=200
    law=c['public_model'];law.pop('v6_law_sha256');law.update(required_jobs=200,jobs_per_user=10,arrival_window_ms=2800,arrival_rule='V7 cost-only deterministic staggered 278ms,20 users; synthetic nominal local rho approx0.6; not application-calibrated')
    law.pop('first_release_support_ms',None);law.pop('second_release_support_ms',None)
    law.update(mark_input_bytes=[250000]*3,mark_result_bytes=[5000]*3,mark_work_ms=[50]*3,work_multipliers=[1],work_probabilities=[1],initialization='cost-only deterministic jobs; inherited cold queues/full initial edge buckets/hidden phase, ALL_LOCAL')
    law['buffers']['jobs_max']=200;law['v6_law_sha256']=canonical_hash(law);c['v6_law_sha256']=law['v6_law_sha256']
    (out/'physical_config.json').write_text(json.dumps(c,indent=2)+'\n')
    env=V6Stepper(c,spec['seed']);p=SimpleController('ALL_LOCAL');env.start_episode();reward=0
    while not (env.terminated or env.truncated):reward+=env.advance(p)['reward']
    result=env.episode_result();(out/'full_result.json').write_text(json.dumps(result,indent=2)+'\n');assert result['status']=='COMPLETE';assert -reward*200==env.holding;assert len(result['per_job'])==200
    (out/'result.json').write_text(json.dumps({'purpose':'cost feasibility only; not headroom/modelvalidation','wall_seconds':time.perf_counter()-started,'mean_flow_model_ms':result['mean_flow_ms'],'completed':200,'environment_steps':env.environment_steps,'location_heads':env.location_heads,'physical_ticks':env.physical_ticks,'reward_identity':True},indent=2)+'\n')
if __name__=='__main__':main()
