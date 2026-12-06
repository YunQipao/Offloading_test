"""One reviewed workload feasibility episode; no algorithm ranking."""
import json,sys
from pathlib import Path
from simulator.v7_workload import build_v7
from simulator.v6_env import V6Stepper
from baselines.v5_simple_controls import SimpleController
from fractions import Fraction
def main():
 c=json.loads(Path(sys.argv[1]).read_text());o=Path(sys.argv[2]);o.mkdir(exist_ok=False)
 assert c['launch_authorized'] and c['family'] in ('S','L') and c['rho']==.6
 physical=build_v7(c['seed'],family=c['family'],rho=c['rho'],users=c['users'],jobs_per_user=c['jobs_per_user'],radio_mode='variable',cost_regime='FIXED_5MS',record_trace=False)
 (o/'physical_config.json').write_text(json.dumps(physical,indent=2)+'\n')
 e=V6Stepper(physical,c['seed']);p=SimpleController('ALL_LOCAL');e.start_episode();reward=Fraction();no_calls=0
 while not(e.terminated or e.truncated):
  step=e.advance(p);reward+=step['reward'];no_calls+=int(step['controller_invocations']==0)
 result=e.episode_result();(o/'full_result.json').write_text(json.dumps(result,indent=2)+'\n')
 n=c['users']*c['jobs_per_user'];assert result['status']=='COMPLETE' and len(result['per_job'])==n and -reward*n==e.holding
 (o/'result.json').write_text(json.dumps(dict(status='PASS',purpose='ALL_LOCAL workload cost only,not headroom',family=c['family'],completed=n,environment_steps=e.environment_steps,location_actions=e.location_heads,upload_proposals=0,no_action_advances=no_calls,physical_ticks=e.physical_ticks,mean_flow_model_ms=result['mean_flow_ms']),indent=2)+'\n')
if __name__=='__main__':main()
