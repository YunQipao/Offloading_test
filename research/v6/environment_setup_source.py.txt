"""Project-only CPU package preparation; no model import, training or environment call."""
import datetime
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import resource
import subprocess
import sys
import time

ROOT=Path('/luot/luotao/Offloading_TMC_Research')
LOG=ROOT/'logs/v6'
wall0=time.monotonic();cpu0=time.process_time()
before=resource.getrusage(resource.RUSAGE_CHILDREN)
os.sched_setaffinity(0,{min(os.sched_getaffinity(0))})
resource.setrlimit(resource.RLIMIT_AS,(2*1024**3,2*1024**3))
resource.setrlimit(resource.RLIMIT_CPU,(600,600))
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
env=os.environ.copy()
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):env[key]='1'
env.update(CUDA_VISIBLE_DEVICES='',PYTHONNOUSERSITE='1',PIP_CONFIG_FILE='/dev/null',PIP_CACHE_DIR=str(ROOT/'.cache_v6_pip'),TMPDIR=str(ROOT/'.tmp_v6_pip'))
Path(env['TMPDIR']).mkdir(exist_ok=True)
venv=ROOT/'.venv_v6';error=None;commands=[]
try:
    assert not venv.exists(),'Refuse replacing an existing environment'
    commands=[[sys.executable,'-m','venv',str(venv)],
        [str(venv/'bin/python'),'-m','pip','install','--disable-pip-version-check','--only-binary=:all:','--index-url','https://pypi.org/simple','numpy'],
        [str(venv/'bin/python'),'-m','pip','install','--disable-pip-version-check','--only-binary=:all:','--index-url','https://download.pytorch.org/whl/cpu','torch']]
    for i,cmd in enumerate(commands):
        with (LOG/f'install_{i}.log').open('xb') as output:
            subprocess.run(cmd,cwd=ROOT,stdin=subprocess.DEVNULL,stdout=output,stderr=subprocess.STDOUT,env=env,check=True,timeout=900)
    site=venv/'lib'/f'python{sys.version_info.major}.{sys.version_info.minor}'/'site-packages'
    packages={d.metadata['Name']:d.version for d in importlib.metadata.distributions(path=[str(site)])}
    assert 'torch' in packages and '+cpu' in packages['torch'],packages
    assert not any(k.lower().startswith('nvidia') for k in packages)
    (LOG/'requirements-v6-lock.txt').write_text('\n'.join(f'{k}=={v}' for k,v in sorted(packages.items()))+'\n')
except BaseException as exc:
    error=type(exc).__name__+': '+str(exc);packages={}
finally:
    after=resource.getrusage(resource.RUSAGE_CHILDREN)
    result=dict(status='FAILED' if error else 'READY_CPU_ONLY',failure=error,
        ended_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),venv=str(venv),packages=packages,
        actual_model_imports=0,training_starts=0,normal_simulations=0,
        cpu_seconds=time.process_time()-cpu0+after.ru_utime+after.ru_stime-before.ru_utime-before.ru_stime,
        wall_seconds=time.monotonic()-wall0,peak_waited_child_rss_bytes=after.ru_maxrss*1024,
        scope='setup parent CPU delta after imports plus waited-child+descendant CPU once; SSH/editor/provider unmetered',
        affinity=list(os.sched_getaffinity(0)),memory_limit_bytes=2*1024**3,gpu=0,
        commands=commands)
    path=LOG/'environment_setup.json'
    with path.open('x') as handle:json.dump(result,handle,indent=2);handle.write('\n');handle.flush();os.fsync(handle.fileno())
    print(json.dumps(result),flush=True)
if error:sys.exit(1)
