"""Root scoped activation and serial dispatcher; one sealed run ID only."""
import datetime,fcntl,hashlib,json,os,pathlib,resource,subprocess,time,sys
if not __debug__ or sys.platform != "linux":raise RuntimeError("nonoptimized Linux required")
root=pathlib.Path('/luot/luotao/Offloading_TMC_Research');os.chdir(root)
IDS=['V7_C_SUPPORT_AUDIT_FIT02']
MF='550b9bf2473b151a56dadb3b0d33f5bc1bc3682a2e2248e0c384a01bf6e17256'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def digest(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def atomic(p,v):
 q=p.with_name(p.name+'.activate.tmp')
 with q.open('x') as f:json.dump(v,f,sort_keys=True,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
 os.replace(q,p)
 fd=os.open(p.parent,os.O_RDONLY)
 try:os.fsync(fd)
 finally:os.close(fd)
seals=json.loads((root/'logs/v7/c_affected_promoted_seals.json').read_text());rows={r['run_id']:r for r in seals['rows']}
assert set(rows)==set(IDS)
lock=(root/'experiments/v7/COST_RUNNER.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
bp=root/'TRAINING_BUDGET_V7.json';b=json.loads(bp.read_text());u=b['usage'];e=b['execution'];limits=b['limits'];reserve=b['confirmation_reserve']
assert not u['active_run_ids'] and not u.get('blocking_records') and not e['run_approvals']
for prior in ('V7_B_FULL20_RIDGE_1','V7_B_FULL20_CELL_1','V7_B_FULL20_MLP_SEED31001'):
 prior_receipt=json.loads((root/'results/v7/raw'/prior/'receipt.json').read_text())
 assert prior_receipt['status']=='SUCCEEDED' and prior_receipt['exit_code']==0 and not prior_receipt['partial_counter_unknown'] and prior_receipt['unresolved_step_capacity']==0
assert datetime.datetime.now(datetime.timezone.utc)<datetime.datetime.fromisoformat(b['deadline_utc'])
assert reserve['ordinary_evaluations']==180 and reserve['cpu_seconds']==43200 and reserve['training_environment_steps']==750000
manifest={str(p.relative_to(root)):sha(p) for d in ('simulator','baselines','methods','scripts') for p in sorted((root/d).rglob('*.py')) if not p.name.startswith('._')}
manifest['requirements-v6-lock.txt']=sha(root/'requirements-v6-lock.txt');assert digest(manifest)==MF
for p,h in b['legacy_hashes'].items():assert sha(root/p)==h
assert u['ordinary_evaluations']+1<=limits['ordinary_evaluations']-reserve['ordinary_evaluations']
assert u['training_starts']+0<=limits['training_starts'] and u['training_configurations']==5
assert u['learning_related_environment_steps']+u.get('learning_steps_reserved',0)+0<=limits['training_environment_steps']-reserve['training_environment_steps']
measured=sum(u[k] for k in ('measured_experiment_cpu_seconds','measured_runner_cpu_seconds','measured_administration_cpu_seconds'))
assert measured+u['cpu_reserved_seconds']+360<=limits['cpu_seconds']-reserve['cpu_seconds']
for run in IDS:
 r=rows[run];p=root/'configs/v7'/f'{run}.json';assert sha(p)==r['config_sha256']
 c=json.loads(p.read_text());assert c['launch_authorized'] is True and not (root/'results/v7/raw'/run).exists()
 for relative,h in c['inputs_sha256'].items():
  assert '..' not in pathlib.Path(relative).parts and not pathlib.Path(relative).is_absolute()
  assert not any('sealed' in x or 'reserved_confirmation' in x for x in pathlib.Path(relative).parts)
  assert sha(root/relative)==h,relative
 inner=json.loads((root/c['target_spec']).read_text());assert inner['launch_authorized'] is True
 assert digest(inner['source_inputs'])==inner['source_sha256']
 for relative,h in inner['source_inputs'].items():assert sha(root/relative)==h,relative
 approval=dict(r,source_manifest=manifest)
 e['run_approvals'][run]=approval
 if r['config_sha256'] not in e['approved_config_hashes']:e['approved_config_hashes'].append(r['config_sha256'])
if MF not in e['approved_code_hashes']:e['approved_code_hashes'].append(MF)
e['hold']=False;e['audit_ready_scope']='Exactly C_SUPPORT_AUDIT_FIT02 data-only audit; no C physical pair, model training, deployment or confirmation'
b['gates']['C-AFFECTED-EXACT']='ONE_DATA_ONLY_AUDIT_NOT_SCIENTIFIC_PASS'
atomic(bp,b);lock.close()
env=os.environ.copy()
env.pop('PYTHONOPTIMIZE',None);env.pop('PYTHONPATH',None)
for n in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS','TORCH_NUM_THREADS'):env[n]='1'
env['CUDA_VISIBLE_DEVICES']=''
state=dict(status='ACTIVE',ordered_run_ids=IDS,completed=[],current=None,started_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),pid=os.getpid())
sp=root/'logs/v7/c_affected_dispatch_state.json'
p=None
try:
 for run in IDS:
  state['current']=run;atomic(sp,state)
  with (root/'logs/v7'/f'{run}.runner.log').open('xb') as log:
   p=subprocess.Popen([str(root/'.venv_v7/bin/python'),'-m','scripts.v7_learning_runner','--run',run],cwd=root,env=env,stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
   state['runner_pid']=p.pid;atomic(sp,state);rc=p.wait()
  receipt=root/'results/v7/raw'/run/'receipt.json'
  status=json.loads(receipt.read_text())['status'] if receipt.exists() else 'NO_RECEIPT'
  state['completed'].append(dict(run_id=run,exit_code=rc,status=status))
  if rc or status!='SUCCEEDED':raise RuntimeError('Stopped after failed attempt '+run)
 state['status']='SUCCEEDED';state['current']=None
except BaseException as ex:
 state['status']='RUNNER_STILL_ACTIVE' if p is not None and p.poll() is None else 'STOPPED'
 state['error']=type(ex).__name__+': '+str(ex)
 state['recovery']='inspect named PID, current raw receipt and live ledger before any new dispatch; never kill/relaunch automatically'
finally:
 ru=resource.getrusage(resource.RUSAGE_SELF);state['measured_partial_dispatch_self_cpu_seconds']=ru.ru_utime+ru.ru_stime
 state['measurement_scope']='self only; waited runner/target CPU not counted again; finalwrite/exit/SSH unmetered'
 atomic(sp,state)
print(json.dumps(state))
