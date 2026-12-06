"""Plot previously paid/verified84mature synthetic episodes; no experiment/model."""
from pathlib import Path
import os,time,json,hashlib
ROOT=Path(__file__).resolve().parents[2]
os.environ['MPLCONFIGDIR']=str(ROOT/'logs/v7/matplotlib')
t0=time.process_time();w0=time.perf_counter()
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
source=ROOT/'results/v7/processed/application_load_summary.json'
data=json.loads(source.read_text());rows=data['combined84']['rows']
assert len(rows)==84 and data['combined84']['unique_complete200']
policies=[('ALL_LOCAL','M0_COMMON','All local'),('AVG_EFT','M0_COMMON','Average EFT / common upload'),('AVG_EFT','M1_REMAINING_AIRTIME','Average EFT / SRPT upload'),('CPU_ONLY','M0_COMMON','CPU only / common upload'),('CPU_ONLY','M1_REMAINING_AIRTIME','CPU only / SRPT upload'),('SEPARATE','M0_COMMON','Separate / common upload'),('SEPARATE','M1_REMAINING_AIRTIME','Separate / SRPT upload')]
actual_rules=sorted({r['upload_rule'] for r in rows});print('rules',actual_rules)
# Exact producer names are sealed by the input report; fail rather than guess.
assert set(actual_rules)=={p[1] for p in policies}
fig,axes=plt.subplots(1,2,figsize=(12,6.4))
colors=['#222222','#0072B2','#0072B2','#D55E00','#D55E00','#009E73','#009E73']
points=[]
for ax,app in zip(axes,['MOBILENET','GRAY']):
 for k,(family,rule,label) in enumerate(policies):
  means=[]
  for rho in [.2,.6,.9]:
   rs=[r for r in rows if r['app']==app and r.get('rho',.6)==rho and r['family']==family and r['upload_rule']==rule]
   assert len(rs)==2 and {r['seed'] for r in rs}=={710201,710202}
   vals=[r['J_ms'] for r in sorted(rs,key=lambda r:r['seed'])];means.append(sum(vals)/2)
   ax.scatter([rho-.007,rho+.007],vals,s=15,color=colors[k],alpha=.65,marker='x' if rule.startswith('M1') else 'o')
   points.extend({'run_id':r['run_id'],'app':app,'rho':rho,'seed':r['seed'],'policy':label,'J_model_ms':r['J_ms']} for r in rs)
  ax.plot([.2,.6,.9],means,color=colors[k],linestyle='--' if rule.startswith('M1') else '-',marker=None,label=label,linewidth=1.5)
 ax.set(title=app,xlabel='Nominal local offered load',xticks=[.2,.6,.9],ylabel='Mean flow of all 200 required tasks (model ms)');ax.grid(alpha=.2)
axes[1].set_yscale('log')
handles,labels=axes[0].get_legend_handles_labels();fig.subplots_adjust(bottom=.30,top=.84,wspace=.23)
fig.legend(handles,labels,loc='lower center',bbox_to_anchor=(.5,.055),ncol=2,fontsize=9)
fig.suptitle('Mature policy panel: 84 complete synthetic evaluations\nTwo paired development worlds per application/load/policy; not confirmation',fontsize=12)
fig.text(.5,.02,'Lines: two-world arithmetic means. Dots: individual worlds, not confidence intervals. Fixed 4+1 model-ms control clock.',ha='center',fontsize=9)
out=ROOT/'figures/v7';png=out/'mature84.png';svg=out/'mature84.svg';fig.savefig(png,dpi=160);fig.savefig(svg);plt.close(fig)
record={'source':str(source.relative_to(ROOT)),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'points':points,'figure_sha256':hashlib.sha256(png.read_bytes()).hexdigest(),'svg_sha256':hashlib.sha256(svg.read_bytes()).hexdigest(),'partial_cpu_seconds':time.process_time()-t0,'wall_seconds':time.perf_counter()-w0,'scope':'afterstdlibimports through actual parse/render; excludes finalJSONwrite/tool/provider; zero new physical/model/fit runs','matplotlib':matplotlib.__version__}
(out/'mature84_data.json').write_text(json.dumps(record,indent=2)+'\n');print({k:v for k,v in record.items() if k!='points'})
