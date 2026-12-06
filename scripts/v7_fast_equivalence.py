"""One affected equivalence case, reference outputs never replayed."""
import json,hashlib,sys
from pathlib import Path
from fractions import Fraction
from simulator.v7_fast import V7BufferAggregatedStepper
from simulator.v7_workload import build_v7
from scripts.v6_checks import ScriptedCausalPolicy,_projection
from baselines.v5_simple_controls import SimpleController
DROP={'wall_ns','cpu_ns','late_validation_wall_ns','late_validation_cpu_ns'}
def norm(x):
 if isinstance(x,dict):return {k:norm(v) for k,v in x.items() if k not in DROP}
 if isinstance(x,list):return [norm(v) for v in x]
 return x
def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)
def main():
 s=json.loads(Path(sys.argv[1]).read_text());o=Path(sys.argv[2]);o.mkdir(exist_ok=False)
 if s['case'] in ('PATH','STALL','CENSORED'):
  c=json.loads(Path(s['physical_config']).read_text());p=ScriptedCausalPolicy()
 else:
  assert s['case']=='S20';c=build_v7(710010,family='S',rho=.6,users=20,jobs_per_user=10);p=SimpleController('ALL_LOCAL')
 e=V7BufferAggregatedStepper(c,s['seed']);e.start_episode();reward=Fraction();no_calls=0
 while not(e.terminated or e.truncated):
  step=e.advance(p);reward+=step['reward'];no_calls+=int(step['controller_invocations']==0)
 result=e.episode_result();(o/'full_result.json').write_text(json.dumps(result,indent=2)+'\n')
 assert -reward*len(c['jobs'])==e.holding
 if s['case']=='S20':actual=norm(result);expected=norm(json.loads(Path(s['reference_result']).read_text()))
 else:actual=_projection(e,result,p);expected=json.loads(Path(s['reference_projection']).read_text())
 (o/'actual_projection.json').write_text(json.dumps(actual,sort_keys=True)+'\n')
 ah=hashlib.sha256(wire(actual).encode()).hexdigest();eh=hashlib.sha256(wire(expected).encode()).hexdigest();assert ah==eh,(ah,eh)
 (o/'result.json').write_text(json.dumps(dict(status='PASS',case=s['case'],actual_sha256=ah,reference_sha256=eh,comparison='fixed-clock normative data; only four real timing keys removed in S20; inherited canonical full-state projection in fixtures',environment_steps=e.environment_steps,location_actions=e.location_heads,upload_proposals=sum(d['proposed_action']['uplink_job_id'] is not None for d in result['decisions']),no_action_advances=no_calls,physical_ticks=e.physical_ticks),indent=2)+'\n')
if __name__=='__main__':main()
