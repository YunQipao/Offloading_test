"""Plot already completed raw learning records; no model or simulator execution."""
import time,resource,os,json,hashlib,datetime
from pathlib import Path
start=time.process_time(); cs=resource.getrusage(resource.RUSAGE_CHILDREN)
candidates=[x for x in Path(__file__).resolve().parents if (x/'TRAINING_BUDGET.json').is_file()]
R=candidates[0] if candidates else Path(__file__).resolve().parents[2]/'outputs/Offloading_TMC_Research'
B=R.parents[1]
os.environ['MPLCONFIGDIR']=str(R/'logs/v6/.matplotlib_cache')
for k in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','NUMEXPR_NUM_THREADS'):os.environ[k]='1'
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
raw=R/'results/v6/raw';files=[];curves=[]
for k in (1,2,3):
 p=raw/f'V6_PPO_FULL_INIT_{k}'/'result.json';f=p.parent/'final_record.json'
 assert json.loads(f.read_text())['status']=='SUCCEEDED'
 e=json.loads(p.read_text())['evidence'];assert len(e['curve'])==80 and e['trainer_counters']['complete_episodes']==80
 curves.append(e['curve']);files.append(dict(path=str(p.relative_to(R)),sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
p=raw/'V6_SUPERVISED_MLP_FIT_INIT_1/result_artifacts/fit/manifest.json';m=json.loads(p.read_text());assert m['status']=='trained' and len(m['losses'])==20
files.append(dict(path=str(p.relative_to(R)),sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
fig,axes=plt.subplots(2,1,figsize=(8,7),constrained_layout=True)
for k,(curve,color) in enumerate(zip(curves,['#0072B2','#D55E00','#009E73']),1):
 y=[1000*x['mean_flow_seconds'] for x in curve];axes[0].plot(range(1,81),y,'.',color=color,alpha=.25,ms=3)
 by=[sum(y[i:i+4])/4 for i in range(0,80,4)];axes[0].plot([i+2.5 for i in range(0,80,4)],by,color=color,label=f'Training replicate {k}')
axes[0].set(xlabel='Complete episode (A–D repeat)',ylabel='Mean task flow (model ms)',title='Masked PPO: raw episodes and 4-episode block means')
axes[0].legend(frameon=False);axes[0].grid(alpha=.2)
axes[1].plot([x['epoch'] for x in m['losses']],[x['mse_standardized_log'] for x in m['losses']],'-o',color='#0072B2',ms=3)
axes[1].set(xlabel='Fixed training epoch',ylabel='Standardized log-target MSE',title='MLP: 320 TRAIN observations, no validation checkpoint selection');axes[1].grid(alpha=.2)
fig.suptitle('Synthetic training records — not held-out performance',fontsize=12)
out=R/'figures/v6';out.mkdir(parents=True,exist_ok=True)
for ext in ('png','svg','pdf'):fig.savefig(out/('learning_curves.'+ext),dpi=180)
plt.close(fig)
manifest=dict(schema='v6-derived-learning-figure-v1',analysis_code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),matplotlib_version=matplotlib.__version__,inputs=files,description='All3PPO80rawtrainingcurves andfixed20epochMLPcurve; no bestcheckpointselect or eval; blockmean4balancesA-Dcycle; replicatejointlyvariesinitializationandtrainingworlds',artifacts={str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in out.glob('learning_curves.*')})
(R/'results/v6/processed').mkdir(parents=True,exist_ok=True)
(R/'results/v6/processed/learning_figure_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
ce=resource.getrusage(resource.RUSAGE_CHILDREN)
receipt=dict(id='V6_LEARNING_FIGURES_1',cpu_seconds=time.process_time()-start+(ce.ru_utime+ce.ru_stime-cs.ru_utime-cs.ru_stime),measurement='timed_project_administration',scope='local stdlib-started scope plus importedmatplotlib/render/export andwaitedchildren; finalreceiptwrite/editor/provider unmetered; no model/physical eval',self_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
with (R/'results/v6/processed/learning_figure_cpu_receipt.json').open('x') as f:json.dump(receipt,f,indent=2)
print(json.dumps(receipt))
