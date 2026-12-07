"""Root exact one-run observational activation; no retries or scientific changes."""
import datetime,fcntl,hashlib,json,os,pathlib,resource,subprocess,time,sys
root=pathlib.Path('/luot/luotao/Offloading_TMC_Research');os.chdir(root)
assert __debug__ and sys.platform=='linux'
rid='V7_DIAG_B_RIDGE_MN06_FIXED_PUBLIC_PREFIX300_1';MF='073fbac99e9517449be8b5736ab8b03fba32a8dca34b9e8d89a71504c921b461'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def atomic(p,x):
 q=p.with_name(p.name+'.oneprefix.tmp')
 with q.open('x') as f:json.dump(x,f,sort_keys=True,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
 os.replace(q,p);fd=os.open(p.parent,os.O_RDONLY);os.fsync(fd);os.close(fd)
os.sched_setaffinity(0,{min(os.sched_getaffinity(0))})
sp=root/'logs/v7/final_prefix_dispatch_state.json';assert not sp.exists()
permitpath=root/'logs/v7/failure_trace_final_director_execution_permit.json'
assert sha(permitpath)=='b22e91fd112e240f42f2c2b8ea0f3c05f7cfcc18a8d38fd60984b287f77f176d'
permit=json.loads(permitpath.read_text());assert permit['launch_authorized'] is True and permit['run_id']==rid and permit['source_manifest']==MF
for n,h in permit['files_sha256'].items():assert sha(root/n)==h,n
lock=(root/'experiments/v7/COST_RUNNER.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
bp=root/'TRAINING_BUDGET_V7.json';b=json.loads(bp.read_text());u=b['usage'];e=b['execution'];res=b['confirmation_reserve'];lim=b['limits']
assert sha(bp)=='c94b064fa6d9a0b6edb8c33f3e25c077b25cefbd63de7aa2ce035a198b7b36f8'
assert e['hold'] and not e['run_approvals'] and not u['active_run_ids'] and not u.get('blocking_records') and u.get('learning_steps_reserved',0)==0
assert u['ordinary_evaluations']==437 and u['training_starts']==11 and u['training_configurations']==5
assert res==dict(ordinary_evaluations=150,cpu_seconds=43200,training_environment_steps=750000)
assert lim['ordinary_evaluations']==600 and lim['cpu_seconds']==172800 and lim['training_environment_steps']==3000000 and lim['gpu_seconds']==u['gpu_seconds']==0
assert b['deadline_utc']=='2026-12-09T07:02:01+00:00' and datetime.datetime.now(datetime.timezone.utc)<datetime.datetime.fromisoformat(b['deadline_utc'])
assert u['ordinary_evaluations']+1<=450 and u['learning_related_environment_steps']+300<=2250000
assert sum(u[k] for k in ('measured_experiment_cpu_seconds','measured_runner_cpu_seconds','measured_administration_cpu_seconds'))+u['cpu_reserved_seconds']+120<=129600
for n,h in b['legacy_hashes'].items():assert sha(root/n)==h
manifest={str(p.relative_to(root)):sha(p) for d in ('simulator','baselines','methods','scripts') for p in sorted((root/d).rglob('*.py')) if not p.name.startswith('._')};manifest['requirements-v6-lock.txt']=sha(root/'requirements-v6-lock.txt');assert len(manifest)==80 and digest(manifest)==MF
cfg=root/'configs/v7'/f'{rid}.json';assert sha(cfg)=='26a7db585d91acc8750aba286b0d5253514875f75c727f615b3a94725d94d04a'
c=json.loads(cfg.read_text());assert c['launch_authorized'] and c['ordinary_units']==1 and c['training_starts']==c['counterfactual_branches']==0 and c['max_learning_related_steps']==300 and c['cpu_limit_seconds']==60 and c['wall_limit_seconds']==180 and c['logical_cpus']==1 and c['memory_mib']==2048
for n,h in c['inputs_sha256'].items():assert not pathlib.Path(n).is_absolute() and '..' not in pathlib.Path(n).parts and not any(x in n for x in ('sealed','reserved_confirmation')) and sha(root/n)==h,n
inner=json.loads((root/c['target_spec']).read_text());assert digest(inner['source_inputs'])==inner['source_sha256']
assert not (root/'results/v7/raw'/rid).exists()
assert all(json.loads(s).get('run_id')!=rid for s in (root/'experiments/v7/REGISTRY.jsonl').read_text().splitlines())
mem=int(next(x for x in pathlib.Path('/proc/meminfo').read_text().splitlines() if x.startswith('MemAvailable:')).split()[1])*1024;v=os.statvfs(root);disk=v.f_bavail*v.f_frsize;assert mem>=3*1024**3 and disk>=2*1024**3
approval=dict(source_manifest=manifest,source_sha256=MF,config_sha256=sha(cfg),source_review_A=c['source_review_A'],source_review_B=c['source_review_B'])
e['run_approvals']={rid:approval};e['hold']=False
if MF not in e['approved_code_hashes']:e['approved_code_hashes'].append(MF)
if sha(cfg) not in e['approved_config_hashes']:e['approved_config_hashes'].append(sha(cfg))
state=dict(status='EXACT_SINGLE_RUN_ACTIVE',run_id=rid,pid=os.getpid(),resource_preflight=dict(available_memory_bytes=mem,available_disk_bytes=disk,affinity=list(os.sched_getaffinity(0)),loadavg=os.getloadavg()),root_permit_sha256=sha(permitpath),no_retry=True,at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
atomic(sp,state);atomic(bp,b);lock.close()
env=os.environ.copy();env.pop('PYTHONPATH',None);env.pop('PYTHONOPTIMIZE',None)
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS','TORCH_NUM_THREADS'):env[k]='1'
env['CUDA_VISIBLE_DEVICES']='';env['PYTHONDONTWRITEBYTECODE']='1';start=time.monotonic()
with (root/'logs/v7/final_prefix_runner.log').open('xb') as log:
 p=subprocess.Popen([str(root/'.venv_v7/bin/python'),'-m','scripts.v7_learning_runner','--run',rid],cwd=root,env=env,stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,start_new_session=True);state['runner_pid']=p.pid;atomic(sp,state);rc=p.wait()
state['runner_exit_code']=rc;state['wall_seconds']=time.monotonic()-start
lock=(root/'experiments/v7/COST_RUNNER.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
b=json.loads(bp.read_text());assert set(b['execution']['run_approvals']).issubset({rid})
b['execution']['hold']=True;b['execution']['run_approvals']={};atomic(bp,b)
rp=root/'results/v7/raw'/rid/'receipt.json';state['receipt_status']=json.loads(rp.read_text())['status'] if rp.exists() else 'MISSING';state['status']='ONE_ATTEMPT_TERMINAL_PRESERVED' if rp.exists() and not b['usage']['active_run_ids'] else 'HOLD_INSPECT_UNRESOLVED'
state['usage_after']=b['usage'];ru=resource.getrusage(resource.RUSAGE_SELF);state['measured_partial_dispatch_self_cpu_seconds']=ru.ru_utime+ru.ru_stime;state['scope']='own dispatcher only; runner and target measured separately once; startup/final write/SSH/tool/provider unmetered';atomic(sp,state);print(json.dumps(state))
