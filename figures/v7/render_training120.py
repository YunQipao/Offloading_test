"""Readonly training-return plot, not a new model evaluation or learning claim."""
from pathlib import Path
from fractions import Fraction
import hashlib,json,os,resource,sys,time
ROOT=Path(__file__).resolve().parents[2]
os.environ['MPLCONFIGDIR']=str(ROOT/'logs/v7/matplotlib')
start=time.perf_counter();cpu0=time.process_time()
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

runs=('V7_D_C3_PREFIX12_SEED1','V7_D_C3_TO100_SEED1','V7_D_C3_TO120_SEED1')
points=[];inputs={};costs=[]
for run in runs:
 base=ROOT/'results/v7/raw'/run;rp=base/'receipt.json';r=json.loads(rp.read_text())
 assert r['status']=='SUCCEEDED' and r['source_sha256']=='538157a477bdf8f1a025b2e3d73578625ea07a7295f0de465518efc74461a081'
 path=base/'target/progress.jsonl';enrollment=None
 for p in (rp,path):inputs[str(p.relative_to(ROOT))]=hashlib.sha256(p.read_bytes()).hexdigest()
 for line in path.open():
  row=json.loads(line)
  if row['event']=='episode_started':enrollment=row['enrollment']
  elif row['event']=='episode_complete':
   assert enrollment is not None and row['completed']==len(points)+1
   points.append(dict(episode=row['completed'],application=enrollment['application'],rho=enrollment['rho'],environment_seed=enrollment['seed'],realized_training_mean_flow_model_ms=float(-Fraction(row['exact_reward_num'],row['exact_reward_den'])),cumulative_counters=row['counters'],run_id=run))
 costs.append(dict(run_id=run,target_cpu_s=r['measured_target_cpu_seconds'],runner_cpu_s=r['measured_runner_cpu_seconds'],wall_s=r['wall_seconds'],peak_rss_bytes=r['peak_rss_bytes']))
assert len(points)==120 and points[-1]['cumulative_counters']['public_advances']==196857 and points[-1]['cumulative_counters']['ppo_actor_updates']==6388
assert len({p['environment_seed'] for p in points})==120
fig,axes=plt.subplots(2,3,figsize=(12,6.8),layout='constrained',sharex=True,sharey='row')
for row,app in enumerate(('MOBILENET','GRAY')):
 for col,rho in enumerate((.2,.6,.9)):
  ax=axes[row,col];q=[p for p in points if (p['application'],p['rho'])==(app,rho)]
  ax.scatter([p['episode'] for p in q],[p['realized_training_mean_flow_model_ms'] for p in q],s=20,color='#2563a6' if row==0 else '#cf7226')
  ax.axvline(12,ls=':',lw=1,color='#777777');ax.axvline(100,ls=':',lw=1,color='#777777')
  ax.set_title(f'{app}, nominal load {rho:.1f}',fontsize=10)
  ax.grid(alpha=.2);ax.set_xlim(0,124)
  if col==0:ax.set_ylabel('Training mean flow (model ms)')
  if row==1:ax.set_xlabel('Cumulative completed episode')
fig.suptitle('Joint PPO: actual stochastic training returns through episode 120',fontsize=13)
fig.supxlabel('One model seed; different environment seed at every point. No smoothing, CI, or convergence claim.\nDotted lines mark resource chunks, not policy resets. Greedy development evaluation is separate.',fontsize=9)
out=ROOT/'figures/v7';png=out/'d_training120.png';svg=out/'d_training120.svg'
fig.savefig(png,dpi=160);fig.savefig(svg);plt.close(fig)
payload=dict(kind='DESCRIPTIVE_STOCHASTIC_TRAINING_NOT_DEPLOYED_EFFICACY',model_seed=7308101,principal_horizon=240,inputs_sha256=inputs,points=points,actual_training_costs=costs,figure_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (png,svg)},partial_render_cpu_seconds=time.process_time()-cpu0,wall_afterimports_seconds=time.perf_counter()-start,peak_rss_raw=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,peak_rss_unit='bytes' if sys.platform=='darwin' else 'KiB',scope='after stdlib imports through raw parse/render; finalJSONwrite/interpreter/tool/provider unmetered',ordinary_evaluations=0,training_starts=0,environment_steps=0)
(out/'d_training120_data.json').write_text(json.dumps(payload,indent=2)+'\n')
print(json.dumps({k:v for k,v in payload.items() if k not in ('points','inputs_sha256')}))
