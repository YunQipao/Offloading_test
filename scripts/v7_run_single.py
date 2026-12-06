"""V7 explicit single-job audited runner; no automatic queue or replay."""
import datetime as dt,fcntl,hashlib,json,os,resource,signal,sys,time
from pathlib import Path
from scripts.v7_run_cost_probe import atomic,append,sha,now
R=Path(__file__).resolve().parents[1]

def main():
 if not __debug__:raise RuntimeError('Python optimization forbidden')
 start_cpu=time.process_time();os.chdir(R)
 run_id=sys.argv[1]; specpath=R/'configs/v7'/f'{run_id}.json'
 assert sys.platform=='linux'
 lock=(R/'experiments/v7/COST_RUNNER.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
 bp=R/'TRAINING_BUDGET_V7.json';b=json.loads(bp.read_text());e=b['execution'];u=b['usage'];l=b['limits'];reserve=b['confirmation_reserve']
 assert not e['hold'] and not u['active_run_ids'] and not u.get('blocking_records')
 assert dt.datetime.now(dt.timezone.utc)<dt.datetime.fromisoformat(b['deadline_utc'])
 a=e['run_approvals'][run_id];c=json.loads(specpath.read_text());assert c['run_id']==run_id and c['launch_authorized'] is True
 assert sha(specpath)==a['config_sha256'] and a['config_sha256'] in e['approved_config_hashes']
 m={str(p.relative_to(R)):sha(p) for d in ('simulator','baselines','methods','scripts') for p in sorted((R/d).rglob('*.py')) if not p.name.startswith('._')};m['requirements-v6-lock.txt']=sha(R/'requirements-v6-lock.txt');mh=hashlib.sha256(json.dumps(m,sort_keys=True,separators=(',',':')).encode()).hexdigest()
 assert m==a['source_manifest'] and mh==a['source_sha256'] and mh in e['approved_code_hashes']
 for n,h in b['legacy_hashes'].items():assert sha(R/n)==h
 assert c['operation'] in ('public_audit','exact_branch','physical_audit','workload_cost','application_measure','workload_scale_cost','fast_equiv','gray_batch','cnn_measure','matched_anchor','lazy_equivalence','application_benchmark','platform_check')
 platform_cf={'public_boundary':0,'fixed_step':0,'clone_replay':2,'lazy_clone':2,'clock_metadata':0,'direct_driver':1,'thin_legacy':0,'actual_clock_run':0}
 expected_cf=platform_cf[c['case_key']] if c['operation']=='platform_check' else (1 if c['operation']=='exact_branch' else 0)
 assert c['ordinary_units']==1 and c['counterfactual_branches']==expected_cf
 cpu_cap,wall_cap={'exact_branch':(30,60),'public_audit':(10,30),'physical_audit':(90,120),'workload_cost':(90,120),'application_measure':(30,60),'workload_scale_cost':(900,1200),'fast_equiv':(90,120),'gray_batch':(30,60),'cnn_measure':(60,120),'matched_anchor':(30,60),'lazy_equivalence':(90,120),'application_benchmark':(180,240),'platform_check':(90,120)}[c['operation']]
 cpu_reservation=cpu_cap+40
 mem_cap=2048 if c['operation']=='cnn_measure' else 1024
 assert c['cpu_limit_seconds']==cpu_cap and c['wall_limit_seconds']==wall_cap and c['memory_mib']==mem_cap
 if c['operation']=='platform_check':
  required='configs/v7/platform_check_'+run_id+'.json'
  assert c.get('target_spec')==required
 elif c['operation']=='application_benchmark':
  assert c['app'] in ('MOBILENET','GRAY')
  if c.get('panel') is True:
   required='configs/v7/app_panel_'+run_id+'.json'
   assert c.get('target_spec')==required
  else:required='configs/v7/app_cost_'+c['app']+'.json'
 elif c['operation']=='lazy_equivalence':
  assert c['case_key'] in ('VARIABLE','CONSTANT','S20','L3')
  required='configs/v7/lazy_equiv_'+c['case_key']+'.json'
 elif c['operation']=='cnn_measure':
  assert c['case_key'] in ('smooth','mixed','noise')
  required='configs/v7/mobilenet_'+c['case_key']+'.json'
 elif c['operation']=='fast_equiv':
  assert c['case_key'] in ('PATH','STALL','CENSORED','S20')
  required='configs/v7/fast_equiv_'+c['case_key']+'.json'
 elif c['operation']=='workload_cost':
  assert c['family'] in ('S','L')
  required='configs/v7/workload_cost_'+c['family']+'.json'
 else:required={'exact_branch':'configs/v7/exact_anchor.json','public_audit':'tests/v7_public_cases.json','physical_audit':'configs/v7/physical_audit.json','application_measure':'configs/v7/application_measure.json','workload_scale_cost':'configs/v7/workload_scale_L20.json','gray_batch':'configs/v7/gray_batch.json','matched_anchor':'configs/v7/matched_anchor.json'}[c['operation']]
 expected_inputs={required}
 if c['operation']=='platform_check':
  ss=json.loads((R/required).read_text())
  expected_inputs.update(n for n in ss['source_inputs'] if not n.endswith('.py'))
 if c['operation']=='application_benchmark':
  ss=json.loads((R/required).read_text())
  expected_inputs.update(n for n in ss['source_inputs'] if not n.endswith('.py'))
 if c['operation']=='lazy_equivalence':
  ss=json.loads((R/required).read_text())
  expected_inputs.add('tests/v7_public_cases.json')
  if 'reference' in ss:expected_inputs.update(ss['reference'][k]['path'] for k in ('physical_config','full_result','receipt'))
 if c['operation']=='cnn_measure':expected_inputs.update({'data/v7/app_assets/mobilenet_v2-7ebf99e0.pth','logs/v7/app_env_setup_1/cpu_environment_verified.json','requirements-v7-app-lock.txt'})
 if c['operation']=='fast_equiv':
  ss=json.loads((R/required).read_text())
  expected_inputs.update(ss[k] for k in ('physical_config','reference_result','reference_projection') if k in ss)
 assert set(c['inputs_sha256'])==expected_inputs
 for n,h in c['inputs_sha256'].items():
  assert (R/n).resolve().is_relative_to(R)
  assert sha(R/n)==h
 out=R/'results/v7/raw'/run_id;reg=R/'experiments/v7/REGISTRY.jsonl'
 assert not out.exists() and all(json.loads(x)['run_id']!=run_id for x in reg.read_text().splitlines())
 assert u['ordinary_evaluations']+1<=l['ordinary_evaluations']-reserve['ordinary_evaluations']
 assert u['counterfactual_branches']+u.get('counterfactual_reserved_branches',0)+c['counterfactual_branches']<=l['counterfactual_branches']-1250
 measured=u['measured_experiment_cpu_seconds']+u.get('measured_runner_cpu_seconds',0)+u.get('measured_administration_cpu_seconds',0)
 assert measured+u.get('cpu_reserved_seconds',0)+cpu_reservation<=l['cpu_seconds']-reserve['cpu_seconds']
 cpu=sorted(os.sched_getaffinity(0))[0];mem=int(next(x for x in Path('/proc/meminfo').read_text().splitlines() if x.startswith('MemAvailable:')).split()[1])*1024;v=os.statvfs(R);assert mem>=2*1024**3 and v.f_bavail*v.f_frsize>=1024**3
 out.mkdir(parents=True,exist_ok=False)
 if c['operation']=='public_audit':argv=[sys.executable,'-m','scripts.v7_public_audit','--case',c['case_id'],'--fixtures','tests/v7_public_cases.json']
 elif c['operation']=='platform_check':argv=[sys.executable,'-m','scripts.v7_platform_check',required,str(out/'target')]
 elif c['operation']=='application_benchmark':argv=[sys.executable,'-m','scripts.v7_application_benchmark',required,str(out/'target')]
 elif c['operation']=='lazy_equivalence':argv=[sys.executable,'-m','scripts.v7_lazy_equivalence',required,str(out/'target')]
 elif c['operation']=='matched_anchor':argv=[sys.executable,'-m','scripts.v7_matched_anchor',required,str(out/'target')]
 elif c['operation']=='gray_batch':argv=[sys.executable,'-m','scripts.v7_gray_batch',required,str(out/'target')]
 elif c['operation']=='cnn_measure':argv=[str(R/'.venv_v7/bin/python'),'-m','scripts.v7_mobilenet_measure',required,str(out/'target')]
 elif c['operation']=='fast_equiv':argv=[sys.executable,'-m','scripts.v7_fast_equivalence',required,str(out/'target')]
 elif c['operation']=='application_measure':argv=[sys.executable,'-m','scripts.v7_application_measure',required,str(out/'target')]
 elif c['operation'] in ('workload_cost','workload_scale_cost'):
  assert c['family'] in ('S','L')
  argv=[sys.executable,'-m','scripts.v7_workload_cost',required,str(out/'target')]
 elif c['operation']=='physical_audit':argv=[sys.executable,'-m','scripts.v7_physical_audit',required,str(out/'target')]
 else:
  assert type(c['index']) is int and 0<=c['index']<162
  assert run_id==f"V7_EXACT_ANCHOR_B{c['index']:03d}"
  argv=[sys.executable,'-m','simulator.v7_exact_reference','branch','--spec',required,'--out',str(out/'target'),'--index',str(c['index'])]
 rec={'run_id':run_id,'status':'STARTED','at_utc':now(),'config':c,'config_sha256':sha(specpath),'source_sha256':mh,'source_manifest':m,'command':argv,'preflight':{'cpu':cpu,'mem_available_bytes':mem,'disk_available_bytes':v.f_bavail*v.f_frsize,'load':os.getloadavg()},'output':str(out.relative_to(R))}
 atomic(out/'registration.json',rec);u['ordinary_evaluations']+=1
 if c['operation']=='platform_check':u['counterfactual_reserved_branches']=u.get('counterfactual_reserved_branches',0)+expected_cf
 else:u['counterfactual_branches']+=c['counterfactual_branches']
 u['active_run_ids']=[run_id];u['cpu_reserved_seconds']=u.get('cpu_reserved_seconds',0)+cpu_reservation;atomic(bp,b);append(reg,rec)
 t=time.monotonic();pid=os.fork()
 if pid==0:
  try:
   lock.close();os.sched_setaffinity(0,{cpu});resource.setrlimit(resource.RLIMIT_CPU,(cpu_cap,cpu_cap));resource.setrlimit(resource.RLIMIT_AS,(mem_cap*1024**2,mem_cap*1024**2));os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',CUDA_VISIBLE_DEVICES='',PYTHONDONTWRITEBYTECODE='1');os.environ.pop('PYTHONPATH',None);os.environ.pop('PYTHONOPTIMIZE',None);os.environ['PYTHONHASHSEED']='0'
   cache=R/'logs/v7/application_cache';(cache/'tmp').mkdir(parents=True,exist_ok=True);(cache/'xdg').mkdir(exist_ok=True);os.environ.update(TORCH_HOME=str(cache),TMPDIR=str(cache/'tmp'),XDG_CACHE_HOME=str(cache/'xdg'))
   fd=os.open(str(out/'target.log'),os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600);os.dup2(fd,1);os.dup2(fd,2);os.close(fd);os.execv(argv[0],argv)
  except BaseException:os._exit(125)
 atomic(out/'pid.json',{'pid':pid,'runner_pid':os.getpid()});timeout=False
 while True:
  done,status,ru=os.wait4(pid,os.WNOHANG)
  if done:break
  if time.monotonic()-t>=wall_cap:
   timeout=True;os.kill(pid,signal.SIGKILL);_,status,ru=os.wait4(pid,0);break
  time.sleep(.05)
 code=os.waitstatus_to_exitcode(status);pc=time.process_time()-start_cpu;tc=ru.ru_utime+ru.ru_stime
 counts={};postprocess_error=None;cf_registration_error=None;cf_attempts=None
 if c['operation']=='platform_check':
  ids=set();journal=out/'target/registration_progress.jsonl'
  if journal.exists():
   try:
    for line in journal.read_text().splitlines():
     row=json.loads(line)
     if row.get('event')=='REGISTER' and row.get('kind')=='counterfactual':
      ident=row['id']
      if not isinstance(ident,str) or not ident.startswith(run_id+'/cf/') or ident in ids:raise ValueError('invalid/duplicate CF registration')
      ids.add(ident)
   except Exception as ex:cf_registration_error={'type':type(ex).__name__,'message':str(ex),'scope':'valid-prefix attempts charged; unresolved planned remainder stays reserved'}
  cf_attempts=len(ids)
  if cf_attempts>expected_cf:cf_registration_error={'type':'CounterfactualApprovalExceeded','message':'registered attempts exceed case approval'}
  unresolved=max(0,expected_cf-cf_attempts) if cf_registration_error else 0
  u['counterfactual_branches']+=cf_attempts
  u['counterfactual_reserved_branches']-=expected_cf
  u['counterfactual_reserved_branches']+=unresolved
  if cf_registration_error:u.setdefault('blocking_records',[]).append({'run_id':run_id,'counterfactual_registration_error':cf_registration_error,'reserved_branches':unresolved})
 try:
  count_ops=('exact_branch','physical_audit','workload_cost','workload_scale_cost','fast_equiv','matched_anchor','lazy_equivalence','application_benchmark','platform_check')
  if c['operation'] in count_ops and (code==0 or c['operation']=='platform_check'):
   result_path=out/('target/branch_result.json' if c['operation']=='exact_branch' else 'target/result.json')
   br=json.loads(result_path.read_text());counts={k:br[k] for k in ('environment_steps','location_actions','upload_proposals','no_action_advances')}
   if not all(type(v) is int and v>=0 for v in counts.values()):raise ValueError('interaction counts must be nonnegative integers')
   if c['operation']=='platform_check' and code==0:
    if cf_attempts!=expected_cf or len(br['counterfactual_registered_ids'])!=cf_attempts:raise ValueError('successful fixture CF count mismatch')
   u['evaluation_environment_steps']=u.get('evaluation_environment_steps',0)+counts['environment_steps']
   u['evaluation_location_actions']=u.get('evaluation_location_actions',0)+counts['location_actions']
   u['evaluation_upload_proposals']=u.get('evaluation_upload_proposals',0)+counts['upload_proposals']
   u['evaluation_no_action_advances']=u.get('evaluation_no_action_advances',0)+counts['no_action_advances']
 except Exception as ex:
  postprocess_error={'type':type(ex).__name__,'message':str(ex),'scope':'target returned, result/interaction postprocessing failed; measured CPU still settled, counts unknown'}
  counts={'status':'UNKNOWN_POSTPROCESS_FAILURE'}
 final=dict(rec,status='SUCCEEDED' if code==0 and not timeout and postprocess_error is None and cf_registration_error is None else 'FAILED',finished_at_utc=now(),exit_code=code,timed_out=timeout,wall_seconds=time.monotonic()-t,measured_target_cpu_seconds=tc,measured_runner_cpu_seconds=pc,peak_rss_bytes=ru.ru_maxrss*1024,interaction_counts=counts,postprocess_error=postprocess_error,counterfactual_registered_attempts=cf_attempts,counterfactual_registration_error=cf_registration_error,tail_reservation_note='10s post-sample runner write tail, NOT measured; per-run addition separate from existing reservations')
 atomic(out/'receipt.json',final);append(reg,final);u['measured_experiment_cpu_seconds']+=tc;u['measured_runner_cpu_seconds']=u.get('measured_runner_cpu_seconds',0)+pc;u['cpu_reserved_seconds']-=cpu_reservation;u['cpu_reserved_seconds']+=10;u.setdefault('runner_tail_reservations',[]).append({'run_id':run_id,'seconds':10,'measurement':'UNMEASURED_UPPER_BOUND_NOT_ACTUAL'});u['active_run_ids']=[];e['run_approvals'].pop(run_id);e['hold']=not bool(e['run_approvals']) or final['status']!='SUCCEEDED';atomic(bp,b)
 print(json.dumps({k:v for k,v in final.items() if k not in ('source_manifest','config','preflight')}));return 0 if final['status']=='SUCCEEDED' else 1
if __name__=='__main__':sys.exit(main())
