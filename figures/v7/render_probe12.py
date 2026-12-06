"""Read-only raw training summary; no model/physics execution."""
from pathlib import Path
import os,time,json,hashlib,resource,sys
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[2]
os.environ['MPLCONFIGDIR']=str(ROOT/'logs/v7/matplotlib')
cpu0=time.process_time();wall0=time.perf_counter()
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
source=ROOT/'results/v7/raw/V7_D_C3_PREFIX12_SEED1/target/progress.jsonl'
points=[];entry=None
for line in source.open():
 r=json.loads(line)
 if r.get('event')=='episode_started':entry=r['enrollment']
 elif r.get('event')=='episode_complete':
  assert entry is not None
  points.append(dict(episode=r['completed'],application=entry['application'],rho=entry['rho'],environment_seed=entry['seed'],mean_flow_model_ms=float(-Fraction(r['exact_reward_num'],r['exact_reward_den'])),advances=r['counters']['public_advances'],actor_updates=r['counters']['ppo_actor_updates'],critic_updates=r['counters']['critic_updates'],partial_training_cpu_s=r['local_partial_cpu_seconds']))
assert len(points)==12 and points[-1]['advances']==20754 and points[-1]['actor_updates']==676
out=ROOT/'figures/v7';fig,axes=plt.subplots(1,2,figsize=(12,4.7),layout='constrained')
colors=plt.get_cmap('tab10').colors
for index,(app,rho) in enumerate((a,r) for a in ['MOBILENET','GRAY'] for r in [.2,.6,.9]):
 q=[p for p in points if (p['application'],p['rho'])==(app,rho)]
 axes[0].scatter([p['episode'] for p in q],[p['mean_flow_model_ms'] for p in q],s=48,color=colors[index],marker='o' if app=='MOBILENET' else '^',label=f'{app}, rho={rho}')
axes[0].set(yscale='log',xlabel='Completed training episode',ylabel='Realized mean flow (model ms)',title='Training returns by condition')
axes[0].legend(fontsize=8,ncol=2,loc='center');axes[0].grid(alpha=.2)
axes[1].plot([p['advances'] for p in points],[p['actor_updates'] for p in points],'o-',color=colors[0],label='Actor updates')
axes[1].plot([p['advances'] for p in points],[p['critic_updates'] for p in points],'x--',color=colors[3],label='Critic updates')
axes[1].set(xlabel='Cumulative actual environment advances',ylabel='Cumulative optimizer updates',title='Actual optimization occurred')
axes[1].legend();axes[1].grid(alpha=.2)
fig.suptitle('Joint PPO probe: 12 complete episodes, one model seed\nExploratory training, not greedy policy evaluation',fontsize=12)
fig.supxlabel('Different environment worlds across points; no causal learning trend or generalization claim.',fontsize=9)
png=out/'d_rev1_probe12.png';fig.savefig(png,dpi=160);plt.close(fig)
data=dict(evidence='synthetic training under FIXED_5MS; no physical deployment timing',model_seed=7308101,source=str(source.relative_to(ROOT)),source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),points=points,figure=str(png.relative_to(ROOT)),figure_sha256=hashlib.sha256(png.read_bytes()).hexdigest(),matplotlib_version=matplotlib.__version__,partial_analysis_cpu_seconds=time.process_time()-cpu0,wall_seconds=time.perf_counter()-wall0,peak_rss_raw=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,peak_rss_unit='bytes' if sys.platform=='darwin' else 'KiB',measurement_scope='afterstdlibimports through parse/render; finalJSONwrite/interpreter/tool/provider not fully measured',ordinary_evaluations=0,physical_episodes=0,training_starts=0)
(out/'d_rev1_probe12_data.json').write_text(json.dumps(data,indent=2)+'\n');print(json.dumps({k:v for k,v in data.items() if k not in ['points']}))
