"""UNEXECUTED proposal: isolated project .venv_v7 CPU application environment.

No model construction/forward/training. Exact source/assets need independent
approval; parent ledger mutations below apply ONLY if Director releases script.
"""
import datetime as dt
import fcntl
import hashlib
import json
import os
import resource
import signal
import subprocess
import sys
import time
from pathlib import Path

ID='V7_APP_ENV_SETUP_1'
RESERVE=1200
TAIL=10

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()

def atomic(p,value):
    temp=p.with_name(p.name+'.tmp.'+str(os.getpid()))
    with temp.open('x') as f:
        json.dump(value,f,indent=2,allow_nan=False);f.write('\n');f.flush();os.fsync(f.fileno())
    os.replace(temp,p)
    fd=os.open(p.parent,os.O_RDONLY|os.O_DIRECTORY)
    try:os.fsync(fd)
    finally:os.close(fd)

def main():
    cpu0=time.process_time();children0=resource.getrusage(resource.RUSAGE_CHILDREN)
    wall0=time.monotonic();R=Path('/luot/luotao/Offloading_TMC_Research')
    bp=R/'TRAINING_BUDGET_V7.json';out=None;lock=None;allocated=False
    steps=[];failure=None;complete=False;start={'id':ID,'purpose':'CPU application dependency preparation; no models/physical evaluations/training'}
    before_old=None;after_old=None
    fallback=R/'logs/v7'/('app_env_setup_preflight_'+str(os.getpid())+'_'+str(time.time_ns())+'.json')
    def alarm(_s,_f):raise TimeoutError('project setup parent 600s wall bound')
    try:
        if Path.cwd().resolve()!=R:raise RuntimeError('wrong project cwd')
        if not __debug__:raise RuntimeError('Python optimization forbidden')
        if sys.platform!='linux':raise RuntimeError('Linux required')
        cpu=sorted(os.sched_getaffinity(0))[0];os.sched_setaffinity(0,{cpu})
        resource.setrlimit(resource.RLIMIT_CPU,(180,180));resource.setrlimit(resource.RLIMIT_AS,(2*1024**3,2*1024**3))
        signal.signal(signal.SIGALRM,alarm);signal.alarm(600)
        lock=(R/'experiments/v7/COST_RUNNER.lock').open('a')
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        bp=R/'TRAINING_BUDGET_V7.json';b=json.loads(bp.read_text());u=b['usage']
        assert b['execution']['hold'] and not u['active_run_ids'] and not u.get('blocking_records')
        assert dt.datetime.now(dt.timezone.utc)<dt.datetime.fromisoformat(b['deadline_utc'])
        old=R/'.venv_v6';new=R/'.venv_v7'
        assert old.is_dir() and not old.is_symlink() and not new.exists()
        assert (old/'bin/python').exists()
        assert not (R/'logs/v7/app_env_setup_1').exists()
        pending=b.setdefault('pending_administration',[]);assert not pending
        measured=sum(u.get(k,0) for k in ('measured_experiment_cpu_seconds','measured_runner_cpu_seconds','measured_administration_cpu_seconds'))
        assert measured+u.get('cpu_reserved_seconds',0)+RESERVE<=b['limits']['cpu_seconds']-b['confirmation_reserve']['cpu_seconds']
        available=int(next(x for x in Path('/proc/meminfo').read_text().splitlines() if x.startswith('MemAvailable:')).split()[1])*1024
        disk=os.statvfs(R);assert available>=3*1024**3 and disk.f_bavail*disk.f_frsize>=3*1024**3
        assets=json.loads((R/'logs/v7/app_assets_download.json').read_text());assert assets['status']=='DOWNLOADED_NOT_EXECUTED'
        files={x['name']:x for x in assets['files']}
        for x in files.values():
            p=(R/x['path']).resolve();assert p.is_relative_to(R/'data/v7/app_assets') and p.is_file() and sha(p)==x['sha256']
        assert files['torchvision_cpu']['sha256']=='b5fa7044bd82c6358e8229351c98070cf3a7bf4a6e89ea46352ae6c65745ef94'
        assert files['pillow']['sha256']=='42d63be3af4f9b951b199b0a9d23365d37ab14687e6d77b74940432c8515c4ca'
        src=old/'lib/python3.12/site-packages';assert src.is_dir()
        # Reject before mutation any copy entry traversing outside the old isolated env.
        for p in src.rglob('*'):
            if p.is_symlink():
                assert p.resolve().is_relative_to(old.resolve()) and not p.is_dir(),str(p)
        before_old={str(p.relative_to(src)):sha(p) for p in src.rglob('*') if p.is_file() and not p.is_symlink()}
        candidate=R/'logs/v7/app_env_setup_1';candidate.mkdir(exist_ok=False);out=candidate
        env=dict(os.environ)
        for k in ('PYTHONPATH','PYTHONHOME','PYTHONOPTIMIZE'):env.pop(k,None)
        for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):env[k]='1'
        for name in ('tmp','pip-cache','torch-cache','xdg-cache'):(out/name).mkdir()
        env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONNOUSERSITE='1',PIP_CONFIG_FILE='/dev/null',
            PIP_DISABLE_PIP_VERSION_CHECK='1',PIP_NO_INDEX='1',CUDA_VISIBLE_DEVICES='',
            TMPDIR=str(out/'tmp'),PIP_CACHE_DIR=str(out/'pip-cache'),TORCH_HOME=str(out/'torch-cache'),XDG_CACHE_HOME=str(out/'xdg-cache'))
        # Parent also avoids later accidental cache creation in inherited environments.
        os.environ['PYTHONDONTWRITEBYTECODE']='1'
        start={'id':ID,'status':'STARTED','purpose':'isolated CPU application dependency setup only; zero models/evals/training',
            'reserved_cpu_seconds':RESERVE,'measurement_status':'CAPACITY_RESERVATION_NOT_MEASURED',
            'at_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'pid':os.getpid(),
            'receipt':'logs/v7/app_env_setup_1/receipt.json','assets_manifest_sha256':sha(R/'logs/v7/app_assets_download.json')}
        u['cpu_reserved_seconds']=u.get('cpu_reserved_seconds',0)+RESERVE;pending.append(start)
        atomic(out/'registration.json',start);atomic(bp,b);allocated=True
        def child(name,argv,timeout):
            def caps():
                os.sched_setaffinity(0,{cpu});resource.setrlimit(resource.RLIMIT_CPU,(180,180));resource.setrlimit(resource.RLIMIT_AS,(2*1024**3,2*1024**3))
            t=time.monotonic()
            with (out/(name+'.log')).open('xb') as f:
                process=subprocess.Popen(argv,cwd=R,env=env,stdout=f,stderr=subprocess.STDOUT,
                    start_new_session=True,preexec_fn=caps)
                try:
                    atomic(out/(name+'.pid.json'),{'pid':process.pid,'parent_pid':os.getpid(),'command':argv})
                    code=process.wait(timeout=timeout)
                except BaseException:
                    # Only the newly created project process group, never a broad match.
                    try:os.killpg(process.pid,signal.SIGKILL)
                    except ProcessLookupError:pass
                    process.wait();raise
            steps.append({'name':name,'exit_code':code,'wall_seconds':time.monotonic()-t})
            if code:raise RuntimeError(name+' failed '+str(code))
        child('create',[str(old/'bin/python'),'-m','venv',str(new)],90)
        copy_and_install=r'''
import json,pathlib,shutil,subprocess,sys
R=pathlib.Path.cwd().resolve();old=R/'.venv_v6';new=R/'.venv_v7'
assert pathlib.Path(sys.prefix).resolve()==new.resolve()
src=old/'lib/python3.12/site-packages';dst=new/'lib/python3.12/site-packages'
# Preserve newly bootstrapped pip/tooling and scripts; copy dependency content,
# never .venv_v6/bin or its interpreter/pip shebangs. Dereference safe links.
for p in src.iterdir():
 if p.name in ('__pycache__','distutils-precedence.pth') or p.name.startswith(('pip','setuptools','_distutils_hack','pkg_resources')):continue
 if p.is_symlink():assert p.resolve().is_relative_to(old.resolve())
 target=dst/p.name
 if p.is_dir():shutil.copytree(p,target,symlinks=False,dirs_exist_ok=True)
 else:shutil.copy2(p,target)
manifest=json.loads((R/'logs/v7/app_assets_download.json').read_text());by={x['name']:x for x in manifest['files']}
args=[sys.executable,'-m','pip','--disable-pip-version-check','--cache-dir',str(R/'logs/v7/app_env_setup_1/pip-cache'),'install','--no-index','--no-deps','--no-compile',str(R/by['torchvision_cpu']['path']),str(R/by['pillow']['path'])]
subprocess.run(args,check=True,timeout=170)
'''
        child('copy_install',[str(new/'bin/python'),'-c',copy_and_install],180)
        verify=r'''
import hashlib,json,pathlib,sys,torch,torchvision,PIL,numpy
R=pathlib.Path.cwd().resolve();assert pathlib.Path(sys.prefix).resolve()==R/'.venv_v7'
assert not any(pathlib.Path(p).resolve().is_relative_to(R/'.venv_v6') for p in sys.path if p)
assert torch.__version__.split('+')[0]=='2.7.1' and torchvision.__version__=='0.22.1+cpu'
assert PIL.__version__=='13.0.0' and numpy.__version__=='2.2.6'
assert torch.version.cuda is None and not torch.cuda.is_available()
torch.set_num_threads(1);torch.set_num_interop_threads(1)
assert torch.get_num_threads()==1 and torch.get_num_interop_threads()==1
for module in (torch,torchvision,PIL,numpy):assert pathlib.Path(module.__file__).resolve().is_relative_to(R/'.venv_v7')
receipt={'status':'CPU_ENV_VERIFIED_NO_MODEL','python':sys.version,'prefix':sys.prefix,'torch':torch.__version__,'torchvision':torchvision.__version__,'pillow':PIL.__version__,'numpy':numpy.__version__,'cuda_compiled':torch.version.cuda,'cuda_available':False,'threads':1,'model_constructed':False,'forward_calls':0,'training_calls':0,'copied_dependencies_from':'.venv_v6/site-packages, read-only source; no read-through imports'}
p=R/'logs/v7/app_env_setup_1/cpu_environment_verified.json';p.write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
'''
        child('verify',[str(new/'bin/python'),'-c',verify],90)
        after_old={str(p.relative_to(src)):sha(p) for p in src.rglob('*') if p.is_file() and not p.is_symlink()}
        assert before_old==after_old,'old environment changed'
        complete=True
    except BaseException as e:
        failure={'exception':type(e).__name__,'reason':str(e)}
    finally:
        signal.alarm(0)
        childru=resource.getrusage(resource.RUSAGE_CHILDREN);selfru=resource.getrusage(resource.RUSAGE_SELF)
        pc=time.process_time()-cpu0;cc=(childru.ru_utime+childru.ru_stime)-(children0.ru_utime+children0.ru_stime)
        actual=pc+cc
        final=dict(start,status='SUCCEEDED' if complete else 'FAILED',steps=steps,failure=failure,
            measured_parent_cpu_seconds=pc,measured_waited_children_cpu_seconds=cc,measured_total_cpu_seconds=actual,
            wall_seconds=time.monotonic()-wall0,self_peak_rss_bytes=selfru.ru_maxrss*1024,
            children_peak_rss_bytes=childru.ru_maxrss*1024,
            scope='whole main() parent process_time afterstdlibimports + once waitedchildren rusage delta; startup/finalwriting/tool/provider unmetered',
            old_environment_content_unchanged=(before_old==after_old if complete else None),
            no_automatic_retry=True,ordinary_evaluations=0,training_starts=0,training_steps=0,
            capacity_reserved=allocated,ledger_reconciled=False)
        receipt=(out/'receipt.json') if out is not None and out.is_dir() else fallback
        if complete:final['cpu_environment_receipt_sha256']=sha(out/'cpu_environment_verified.json')
        # Always preserve measured preflight/setup CPU before trying ledger writes.
        # If preflight refused an active target, its budget is never touched.
        atomic(receipt,final)
        if allocated:
            current=json.loads(bp.read_text());usage=current['usage']
            assert len(current['pending_administration'])==1 and current['pending_administration'][0]['id']==ID
            usage['cpu_reserved_seconds']-=RESERVE;usage['cpu_reserved_seconds']+=TAIL
            usage['measured_administration_cpu_seconds']=usage.get('measured_administration_cpu_seconds',0)+actual
            entry=dict(final,ledger_reconciled=True)
            current.setdefault('administration',[]).append(entry);current['pending_administration']=[]
            usage.setdefault('administration_tail_reservations',[]).append({'id':ID,'seconds':TAIL,'measurement':'UNMEASURED_UPPER_BOUND_NOT_ACTUAL'})
            atomic(bp,current);final['ledger_reconciled']=True;atomic(receipt,final)
        else:
            final['reconciliation_required']='Director must merge this measured admin CPU once after any active target ends; no capacity was allocated and this script did not mutate budget'
            atomic(receipt,final)
        print(json.dumps({'id':ID,'status':final['status'],'measured_cpu_seconds':actual,'tail_upper_seconds':TAIL if allocated else None,'receipt':str(receipt),'ledger_reconciled':final['ledger_reconciled']}))
    return 0 if complete else 1
if __name__=='__main__':sys.exit(main())
