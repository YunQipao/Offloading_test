import datetime,hashlib,importlib.metadata,json,os,resource,subprocess,time,shutil
from pathlib import Path
p=Path('/luot/luotao/Offloading_TMC_Research');log=p/'logs/v6';log.mkdir(exist_ok=True)
wall=time.monotonic();cpu=time.process_time();before=resource.getrusage(resource.RUSAGE_CHILDREN)
os.sched_setaffinity(0,{min(os.sched_getaffinity(0))});resource.setrlimit(resource.RLIMIT_CPU,(300,300));resource.setrlimit(resource.RLIMIT_AS,(2*1024**3,2*1024**3));resource.setrlimit(resource.RLIMIT_CORE,(0,0))
env=os.environ.copy()
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):env[k]='1'
env.update(CUDA_VISIBLE_DEVICES='',HIP_VISIBLE_DEVICES='',PYTHONNOUSERSITE='1',PIP_CONFIG_FILE='/dev/null',PIP_CACHE_DIR=str(p/'.cache_v6_pip'),TMPDIR=str(p/'.tmp_v6_pip'))
Path(env['TMPDIR']).mkdir(exist_ok=True);wheels=p/'wheels_v6';error=None;packages={};verification={}
try:
 mem={x.split(':')[0]:int(x.split()[1])*1024 for x in Path('/proc/meminfo').read_text().splitlines() if x.startswith(('MemAvailable:','MemTotal:'))}
 assert mem['MemAvailable']>4*1024**3 and shutil.disk_usage(p).free>2*1024**3
 manifest=json.loads((wheels/'manifest4.json').read_text())
 for name,h in manifest.items():assert hashlib.sha256((wheels/name).read_bytes()).hexdigest()==h,name
 assert not any('nvidia' in name.lower() or 'cuda' in name.lower() for name in manifest)
 python=str(p/'.venv_v6/bin/python');assert Path(python).exists()
 cmd=[python,'-m','pip','install','--disable-pip-version-check','--no-index','--find-links',str(wheels),'torch==2.7.1+cpu','numpy==2.2.6']
 with (log/'offline_install_4.log').open('xb') as f:subprocess.run(cmd,env=env,cwd=p,stdout=f,stderr=subprocess.STDOUT,check=True,timeout=600)
 code="import torch,numpy,json,importlib.metadata;torch.set_num_threads(1);torch.set_num_interop_threads(1);print(json.dumps(dict(torch=torch.__version__,numpy=numpy.__version__,cuda_available=torch.cuda.is_available(),compiled_cuda=torch.version.cuda,threads=torch.get_num_threads(),packages={d.metadata['Name']:d.version for d in importlib.metadata.distributions()})))"
 completed=subprocess.run([python,'-c',code],env=env,cwd=p,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,check=True,timeout=120)
 verification=json.loads(completed.stdout);packages=verification['packages']
 assert verification['torch']=='2.7.1+cpu' and verification['numpy']=='2.2.6' and not verification['cuda_available'] and verification['compiled_cuda'] is None and verification['threads']==1
 assert not any(k.lower().startswith('nvidia') for k in packages)
 lock=p/'requirements-v6-lock.txt'
 with lock.open('x') as f:f.write('\n'.join(f'{k}=={v}' for k,v in sorted(packages.items()))+'\n');f.flush();os.fsync(f.fileno())
 verified=dict(schema='v6-cpu-environment-v1',environment_python='.venv_v6/bin/python',cpu_only_verified=True,cuda_available=False,verification=verification,wheel_hashes=manifest,requirements_lock_sha256=hashlib.sha256(lock.read_bytes()).hexdigest(),scope='library imports/version/thread/CPU verification only; no project model, environment trajectory or training')
 with (log/'cpu_environment_verified_4.json').open('x') as f:json.dump(verified,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
except BaseException as e:error=type(e).__name__+': '+str(e)
after=resource.getrusage(resource.RUSAGE_CHILDREN)
r=dict(id='V6_OFFLINE_ENV_SETUP_4',status='FAILED' if error else 'READY_CPU_ONLY',failure=error,verification=verification,cpu_seconds=time.process_time()-cpu+after.ru_utime+after.ru_stime-before.ru_utime-before.ru_stime,wall_seconds=time.monotonic()-wall,peak_child_rss_bytes=after.ru_maxrss*1024,affinity=list(os.sched_getaffinity(0)),memory_limit_bytes=2*1024**3,scope='parent afterimports through hash/library verification plus waited descendants CPU once; final writing/SSH/provider unmetered',training_starts=0,physical_evaluations=0,at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
with (log/'offline_setup_4_receipt.json').open('x') as f:json.dump(r,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps(r),flush=True)
raise SystemExit(1 if error else 0)
