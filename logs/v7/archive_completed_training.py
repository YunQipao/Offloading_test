"""Private backup of one settled owned training prefix; stdlib only, no models."""
import argparse,datetime,fcntl,hashlib,json,os,pathlib,resource,sys,tarfile,time
if not __debug__ or sys.platform!='linux':raise RuntimeError('nonoptimized Linux only')
p=argparse.ArgumentParser();p.add_argument('--run',required=True,choices=['V7_D_C3_TO120_SEED1','V7_D_C3_TO200_SEED1','V7_D_C3_TO240_SEED1']);a=p.parse_args()
root=pathlib.Path('/luot/luotao/Offloading_TMC_Research');os.chdir(root);os.umask(0o077)
lock=(root/'experiments/v7/COST_RUNNER.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
b=json.loads((root/'TRAINING_BUDGET_V7.json').read_text());u=b['usage']
assert not u['active_run_ids'] and not u.get('blocking_records')
assert sum(u.get(k,0) for k in ('measured_experiment_cpu_seconds','measured_runner_cpu_seconds','measured_administration_cpu_seconds'))+u['cpu_reserved_seconds']+300<=b['limits']['cpu_seconds']-b['confirmation_reserve']['cpu_seconds']
assert not (root/'logs/v7'/(a.run+'.archive_receipt.json')).exists()
base=root/'results/v7/raw'/a.run;r=json.loads((base/'receipt.json').read_text())
assert r['run_id']==a.run and r['status']=='SUCCEEDED' and r['exit_code']==0 and not r['timed_out'] and not r['partial_counter_unknown'] and r['unresolved_step_capacity']==0
assert base.resolve().parent==root/'results/v7/raw'
for q in base.rglob('*'):assert not q.is_symlink() and (q.is_file() or q.is_dir())
mem={k:int(v.strip().split()[0])*1024 for k,v in (x.split(':',1) for x in pathlib.Path('/proc/meminfo').read_text().splitlines())};assert mem['MemAvailable']>=2*1024**3
fs=os.statvfs(root);free=fs.f_bavail*fs.f_frsize;disk=sum(q.stat().st_size for q in base.rglob('*') if q.is_file());assert free>disk+1024**3
cpu=min(os.sched_getaffinity(0));os.sched_setaffinity(0,{cpu});resource.setrlimit(resource.RLIMIT_CPU,(300,300));resource.setrlimit(resource.RLIMIT_AS,(2*1024**3,2*1024**3))
home=root/'logs/v7/transfers';assert home.is_dir();os.chmod(home,0o700)
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ');dest=home/(a.run+'.archive_'+stamp+'.tar.gz');start=time.monotonic()
with tarfile.open(dest,'x:gz') as t:t.add(base,arcname=str(base.relative_to(root)),recursive=True)
h=hashlib.sha256()
with dest.open('rb') as f:
 for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
ru=resource.getrusage(resource.RUSAGE_SELF)
out=dict(id='V7_'+a.run+'_RAW_ARCHIVE_'+stamp,status='SUCCEEDED',run_id=a.run,archive=str(dest.relative_to(root)),archive_sha256=h.hexdigest(),archive_bytes=dest.stat().st_size,measured_self_cpu_seconds=ru.ru_utime+ru.ru_stime,wall_after_setup_seconds=time.monotonic()-start,peak_rss_bytes=ru.ru_maxrss*1024,resource_cap_seconds=300,cap_is_live_ledger_reservation=False,scope='stdlib archive+hash self throughprewrite only; no target/runner/children CPU recounted; finalreceipt/exit/SSH unmetered',preflight=dict(mem_available_bytes=mem['MemAvailable'],disk_available_bytes=free,cpu=cpu))
receipt=root/'logs/v7'/(a.run+'.archive_receipt.json')
with receipt.open('x') as f:json.dump(out,f,sort_keys=True,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps(out))
