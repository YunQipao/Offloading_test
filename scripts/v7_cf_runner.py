"""HELD source proposal: exact one-parent B CF runner, no general dispatch.

Only promoted scripts/v7_cf_runner.py can launch. No mutation/monkeypatching of
another runner's TARGETS. Shared stdlib helpers are covered by full source seal.
"""
import argparse
import datetime as dt
import fcntl
import importlib
import json
import os
from pathlib import Path
import resource
import signal
import sys
import time
from scripts.v7_learning_runner import require, digest, sha, utc, atomic, append, safe_path, source_manifest

OPERATION='b_counterfactual'
TARGET='scripts.v7_b_counterfactual'
FIELDS=('environment_steps','location_actions','upload_heads','upload_proposals','no_action_advances','actualphysicalticks')


def read_journal(path,run_id,max_cf,max_steps):
    """Charge valid-prefix attempted CF even if clone/fingerprint never succeeds."""
    parent=run_id+'/parent';registered=set();finished=set();ordinary=False
    attempts=completed=0;pending=None;counts=dict.fromkeys(FIELDS,0)
    per_world={};types={k:dict(attempts=0,completed=0) for k in ('parent','counterfactual')}
    final=None;error=None
    try:
        with path.open() as stream:
            for line in stream:
                row=json.loads(line);event=row.get('event')
                require(final is None,'journal events after FINAL')
                if event=='REGISTER':
                    ident=row['id']
                    if row['kind']=='ordinary':
                        require(ident==parent and not ordinary and attempts==0 and not registered,'parent registration order')
                        ordinary=True
                    elif row['kind']=='counterfactual':
                        require(ordinary and type(ident) is str and ident==run_id+'/cf/'+str(len(registered)+1),'CF identity/order')
                        # Count this durable attempt BEFORE rejecting an over-cap
                        # record; an actual allocation breach cannot be refunded.
                        registered.add(ident)
                        require(len(registered)<=max_cf,'CF allocation exceeded')
                    else:require(False,'unknown registration kind')
                elif event=='ADVANCE_REGISTER':
                    world=row['world_id'];require(ordinary and (world==parent or world in registered),'unregistered physical world')
                    require(pending is None and row['ordinal']==attempts+1,'advance register order')
                    attempts+=1;pending=world
                    kind='parent' if world==parent else 'counterfactual';types[kind]['attempts']+=1
                    per_world.setdefault(world,dict(attempts=0,completed=0));per_world[world]['attempts']+=1
                    require(attempts<=max_steps,'interaction allocation exceeded')
                elif event=='ADVANCE_COMPLETE':
                    world=row['world_id'];require(world==pending and row['learning_related_steps']==completed+1,'completed advance order')
                    next_counts=dict(environment_steps=completed+1,**{k:row[k] for k in FIELDS[1:]})
                    require(all(type(v) is int and v>=counts[k] for k,v in next_counts.items()),'invalid cumulative physical counters')
                    completed+=1;counts=next_counts;pending=None
                    kind='parent' if world==parent else 'counterfactual';types[kind]['completed']+=1;per_world[world]['completed']+=1
                elif event in ('COUNTERFACTUAL_COMPLETE','COUNTERFACTUAL_FAILED'):
                    ident=row['id'];require(ident in registered and ident not in finished,'unknown/duplicate branch settlement')
                    finished.add(ident)
                    if event=='COUNTERFACTUAL_COMPLETE':require(row['complete'] is True and row['unfinished_job_ids']==[],'incomplete CF called complete')
                elif event=='FINAL':
                    require(ordinary and row['parent_world_id']==parent,'final parent identity')
                    require(row['counterfactual_registered_attempts']==len(registered),'final CF count')
                    require(row['learning_related_steps']==attempts and row['environment_steps']==completed,'final attempt count')
                    require(all(row[k]==counts[k] for k in FIELDS),'final physical counters')
                    final=row
                else:require(False,'unsupported CF journal event: '+str(event))
    except BaseException as exc:error=dict(type=type(exc).__name__,message=str(exc))
    return dict(registered_cf_ids=sorted(registered),registered_cf_attempts=len(registered),settled_cf_ids=sorted(finished),
        ordinary_registered=ordinary,attempts=attempts,completed=completed,counts=counts,
        by_type=types,by_world=per_world,pending_world=pending,final=final,error=error)


def gate_ready(value,name):
    return value in (True,'READY',name) or isinstance(value,str) and value.startswith('SCOPED_')


def prior_B_count(registry):
    """Only this named sampler family, never old B2-B2 or other V7 CFs."""
    seen={}
    for line in registry.read_text().splitlines():
        row=json.loads(line)
        if row.get('config',{}).get('operation')!=OPERATION:continue
        if row.get('status') in ('SUCCEEDED','FAILED'):
            require(row['run_id'] not in seen,'duplicate prior CF receipt')
            seen[row['run_id']]=row['counterfactual_registered_attempts']
    return sum(seen.values())


def validate(root,run_id,b):
    e,u,l,reserve=(b[k] for k in ('execution','usage','limits','confirmation_reserve'))
    require(b['phase']=='V7' and not e['hold'] and not u['active_run_ids'] and not u.get('blocking_records'),'held/active/unresolved')
    require(utc()<dt.datetime.fromisoformat(b['deadline_utc']),'deadline')
    require(gate_ready(b['gates']['MODEL-READY'],'MODEL-READY') and gate_ready(b['gates']['BENCHMARK-READY'],'BENCHMARK-READY'),'model/benchmark gate')
    path=root/'configs/v7'/(run_id+'.json');c=json.loads(path.read_text());a=e['run_approvals'][run_id]
    require(c['run_id']==run_id and c['phase']=='V7' and c['operation']==OPERATION and c['launch_authorized'] is True,'identity/gate')
    require(sha(path)==a['config_sha256'] in e['approved_config_hashes'],'outer seal')
    manifest=source_manifest(root);mh=digest(manifest)
    require(manifest==a['source_manifest'] and mh==a['source_sha256'] in e['approved_code_hashes'],'source seal')
    require(c['target_module']==TARGET and TARGET.replace('.','/')+'.py' in manifest,'only named sampler')
    for relative,expected in b['legacy_hashes'].items():require(sha(safe_path(root,relative))==expected,'legacy changed')
    inner_path=safe_path(root,c['target_spec']);require(inner_path==root/'configs/v7'/('cf_target_'+run_id+'.json'),'target spec namespace')
    require(c['target_spec'] in c['inputs_sha256'],'inner unsealed')
    for relative,expected in c['inputs_sha256'].items():require(sha(safe_path(root,relative))==expected,'outer input mismatch')
    spec=json.loads(inner_path.read_text())
    require((spec['run_id'],spec['phase'],spec['operation'],spec['launch_authorized'])==(run_id,'V7',OPERATION,True),'inner identity')
    require(digest(spec['source_inputs'])==spec['source_sha256'],'inner source/data seal')
    for relative,expected in spec['source_inputs'].items():
        require(sha(safe_path(root,relative))==expected,'inner dependency changed')
        if relative.endswith('.py'):require(manifest.get(relative)==expected,'inner code outside source seal')
        else:require(c['inputs_sha256'].get(relative)==expected,'inner data outside outer seal')
    for item in ('source_review_A','source_review_B'):
        relative=a[item];require(relative in c['inputs_sha256'] and safe_path(root,relative).is_file(),'review missing/unsealed')
    require((c['ordinary_units'],c['training_starts'],c['training_configurations'])==(1,0,0),'no fit/train charge')
    require((spec['ordinary_units'],spec['training_starts'])==(1,0),'inner no fit/train')
    cf=c['counterfactual_branches'];steps=c['max_learning_related_steps']
    require(type(cf) is int and 1<=cf<=100 and cf==spec['counterfactual_branches']==spec['max_counterfactual_branches'],'branch cap')
    require(type(steps) is int and steps>0 and steps==spec['max_learning_related_steps'],'step cap')
    require(spec['total_B_branch_ceiling']==2000,'B family hard ceiling')
    require(u['ordinary_evaluations']+1<=l['ordinary_evaluations']-reserve['ordinary_evaluations'],'ordinary reserve')
    require(u['counterfactual_branches']+u.get('counterfactual_reserved_branches',0)+cf<=l['counterfactual_branches']-1250,'global CF reserve')
    aggregate=u.get('learning_related_environment_steps',u['training_environment_steps'])
    require(aggregate+u.get('learning_steps_reserved',0)+steps<=l['training_environment_steps']-reserve['training_environment_steps'],'step reserve')
    registry=root/'experiments/v7/REGISTRY.jsonl';B_prior=prior_B_count(registry)
    require(u.get('route_B_counterfactual_branches',0)==B_prior,'B family count requires reconciliation')
    B_reserved=u.get('route_B_cf_reserved_branches',0)
    require(type(B_reserved) is int and B_reserved>=0 and B_prior+B_reserved+cf<=2000,'B2000CF limit incl failed dependency')
    stage=c['collection_stage'];require(stage==spec['collection_stage'] and stage in ('dependency_gate','labels'),'explicit stage')
    if stage=='dependency_gate':
        require(not e.get('route_B_cf_gate_passed',False),'dependency already closed; no repeated gate tests')
        require(u.get('route_B_dependency_parent_attempts',0)+1<=3,'final once-repaired cap3 parent attempts INCLUDING original charged failure')
        require(u.get('route_B_dependency_cf_attempts',0)+u.get('route_B_dependency_cf_reserved',0)+cf<=12,'final once-repaired cap12 CF INCLUDING original failed attempts')
        require(spec['max_states']==1 and cf<=4,'one state/max4actions dependency parent')
        require(spec['source_parent_run_id'] in ('V7_TEACHER_FIT_01','V7_TEACHER_FIT_02'),'same two frozen dependency worlds only; no third world')
        require(c['cpu_limit_seconds']==240 and c['wall_limit_seconds']==360,'whole dependency task240CPU/360wall unchanged')
    else:
        require(e.get('route_B_cf_gate_passed') is True,'CF dependency gate absent')
        for key in ('route_B_cf_gate_review_A','route_B_cf_gate_review_B'):
            relative=e[key];require(relative in c['inputs_sha256'] and safe_path(root,relative).is_file(),'CF gate review unsealed')
    cpu_cap,wall_cap=c['cpu_limit_seconds'],c['wall_limit_seconds']
    require(type(cpu_cap) is int and 1<=cpu_cap<=3600 and type(wall_cap) is int and cpu_cap<=wall_cap<=5400,'finite CPU/wall allocation')
    require(c['logical_cpus']==1 and c['memory_mib']==2048,'oneCPU2GiB')
    cpu_reservation=cpu_cap+60
    measured=sum(u.get(k,0) for k in ('measured_experiment_cpu_seconds','measured_runner_cpu_seconds','measured_administration_cpu_seconds'))
    require(measured+u.get('cpu_reserved_seconds',0)+cpu_reservation<=l['cpu_seconds']-reserve['cpu_seconds'],'CPU reserve')
    out=root/'results/v7/raw'/run_id;require(not out.exists(),'fresh run only')
    require(all(json.loads(line).get('run_id')!=run_id for line in registry.read_text().splitlines()),'duplicate ID')
    return c,spec,a,out,manifest,mh,cpu_reservation,B_prior+B_reserved+cf


def release_reservation(usage,key,allocated,unresolved,run_id):
    """Never turn inconsistent or breached allocations into negative capacity."""
    current=usage.get(key,0)
    if not isinstance(current,(int,float)) or current<allocated or unresolved<0:
        usage.setdefault('blocking_records',[]).append(dict(run_id=run_id,reason='reservation inconsistency',key=key,current=current,allocated=allocated,unresolved=unresolved))
        # Preserve existing finite capacity and at least the unsettled remainder;
        # the blocking record requires explicit reconciliation before any run.
        usage[key]=max(current if isinstance(current,(int,float)) and current>=0 else 0,unresolved,0)
    else:usage[key]=current-allocated+unresolved


def run(root,run_id):
    require(__debug__ and sys.platform=='linux','nonoptimized Linux only');start_cpu=time.process_time();os.chdir(root)
    lock=(root/'experiments/v7/COST_RUNNER.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    bp=root/'TRAINING_BUDGET_V7.json';reg=root/'experiments/v7/REGISTRY.jsonl';b=json.loads(bp.read_text())
    c,spec,a,out,manifest,mh,cpu_reservation,B_capacity=validate(root,run_id,b);u,e=b['usage'],b['execution']
    cpu=min(os.sched_getaffinity(0));os.sched_setaffinity(0,{cpu})
    mem=int(next(x for x in Path('/proc/meminfo').read_text().splitlines() if x.startswith('MemAvailable:')).split()[1])*1024
    disk=os.statvfs(root);free=disk.f_bavail*disk.f_frsize
    require(mem>=3*1024**3 and free>=2*1024**3,'WAITING_RESOURCE; no target allocated')
    require(utc()<dt.datetime.fromisoformat(b['deadline_utc']),'deadline recheck')
    out.mkdir(parents=True,exist_ok=False)
    record=dict(schema='v7-one-parent-B-CF-runner-v1',run_id=run_id,status='STARTED',at_utc=utc().isoformat(),config=c,
        config_sha256=a['config_sha256'],source_sha256=mh,source_manifest=manifest,output=str(out.relative_to(root)),
        runner_pid=os.getpid(),preflight=dict(cpu=cpu,mem_available_bytes=mem,disk_available_bytes=free,loadavg=os.getloadavg()))
    atomic(out/'registration.json',record);u['ordinary_evaluations']+=1;u['active_run_ids']=[run_id]
    cf=c['counterfactual_branches'];steps=c['max_learning_related_steps']
    u['cpu_reserved_seconds']=u.get('cpu_reserved_seconds',0)+cpu_reservation
    u['counterfactual_reserved_branches']=u.get('counterfactual_reserved_branches',0)+cf
    u['route_B_cf_reserved_branches']=u.get('route_B_cf_reserved_branches',0)+cf
    u['learning_steps_reserved']=u.get('learning_steps_reserved',0)+steps
    if c['collection_stage']=='dependency_gate':
        u['route_B_dependency_parent_attempts']=u.get('route_B_dependency_parent_attempts',0)+1
        u['route_B_dependency_cf_reserved']=u.get('route_B_dependency_cf_reserved',0)+cf
    atomic(bp,b);append(reg,record)
    permit=dict(launch_gate=True,run_id=run_id,spec_identity=digest(spec),source_sha256=mh,
        reserved_cf_for_this_run=cf,B_used_plus_reserved=B_capacity,steps_available=steps,
        deadline_utc=b['deadline_utc'],source_review_A=a['source_review_A'],source_review_B=a['source_review_B'])
    atomic(out/'runner_permit.json',permit)
    argv=[str(root/'.venv_v7/bin/python'),'-m','scripts.v7_cf_runner','--child',run_id]
    wall0=time.monotonic();pid=None;ru=None;status=None;timeout=False;parent_error=None
    try:
        pid=os.fork()
        if pid==0:
            try:
                lock.close();os.sched_setaffinity(0,{cpu})
                resource.setrlimit(resource.RLIMIT_CPU,(c['cpu_limit_seconds'],c['cpu_limit_seconds']))
                resource.setrlimit(resource.RLIMIT_AS,(2048*1024**2,2048*1024**2))
                os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',VECLIB_MAXIMUM_THREADS='1',CUDA_VISIBLE_DEVICES='',PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='0')
                os.environ.pop('PYTHONPATH',None);os.environ.pop('PYTHONOPTIMIZE',None)
                cache=root/'logs/v7/cf_cache';cache.mkdir(exist_ok=True);(cache/'tmp').mkdir(exist_ok=True)
                os.environ.update(TORCH_HOME=str(cache),TMPDIR=str(cache/'tmp'),XDG_CACHE_HOME=str(cache))
                fd=os.open(out/'target.log',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600);os.dup2(fd,1);os.dup2(fd,2);os.close(fd);os.execv(argv[0],argv)
            except BaseException as exc:os.write(2,('owned child setup failure: '+repr(exc)+'\n').encode());os._exit(125)
        atomic(out/'pid.json',dict(pid=pid,runner_pid=os.getpid(),at_utc=utc().isoformat()))
        while True:
            done,status,ru=os.wait4(pid,os.WNOHANG)
            if done:break
            if time.monotonic()-wall0>=c['wall_limit_seconds'] or time.process_time()-start_cpu>=50 or utc()>=dt.datetime.fromisoformat(b['deadline_utc']):
                timeout=True;os.kill(pid,signal.SIGKILL);_,status,ru=os.wait4(pid,0);break
            time.sleep(.1)
    except BaseException as exc:
        parent_error=repr(exc)
        if pid and ru is None:
            try:os.kill(pid,signal.SIGKILL);_,status,ru=os.wait4(pid,0)
            except (ChildProcessError,ProcessLookupError):pass
    target_cpu=None if ru is None else ru.ru_utime+ru.ru_stime;exit_code=None if status is None else os.waitstatus_to_exitcode(status)
    audit=read_journal(out/'target/registration_progress.jsonl',run_id,cf,steps)
    known_cf=audit['registered_cf_attempts'];known_steps=audit['attempts']
    incomplete=audit['attempts']!=audit['completed'];unknown=audit['error'] is not None or audit['final'] is None
    unresolved_cf=max(0,cf-known_cf) if unknown else 0;unresolved_steps=max(0,steps-known_steps) if unknown else 0
    result_error=None
    try:
        result=json.loads((out/'target/result.json').read_text())
        require(audit['final']==dict(event='FINAL',**result),'result/journal FINAL mismatch')
        require(result['status']=='COMPLETE' and result['parent_complete'] is True and result['labels_usable'] is True,'not completed label collection')
        require(result['counterfactual_registered_attempts']==known_cf and result['learning_related_steps']==known_steps,'attempt mismatch')
        require(all(result[k]==audit['counts'][k] for k in FIELDS),'counters differ')
        require(set(audit['registered_cf_ids'])==set(audit['settled_cf_ids']),'unsettled registered branch')
    except BaseException as exc:result_error=repr(exc)
    u['counterfactual_branches']+=known_cf
    u['route_B_counterfactual_branches']=u.get('route_B_counterfactual_branches',0)+known_cf
    release_reservation(u,'counterfactual_reserved_branches',cf,unresolved_cf,run_id)
    release_reservation(u,'route_B_cf_reserved_branches',cf,unresolved_cf,run_id)
    if c['collection_stage']=='dependency_gate':
        u['route_B_dependency_cf_attempts']=u.get('route_B_dependency_cf_attempts',0)+known_cf
        release_reservation(u,'route_B_dependency_cf_reserved',cf,unresolved_cf,run_id)
    u['learning_related_environment_steps']=u.get('learning_related_environment_steps',u['training_environment_steps'])+known_steps
    u['counterfactual_parent_environment_steps']=u.get('counterfactual_parent_environment_steps',0)+audit['by_type']['parent']['attempts']
    u['counterfactual_branch_environment_steps']=u.get('counterfactual_branch_environment_steps',0)+audit['by_type']['counterfactual']['attempts']
    release_reservation(u,'learning_steps_reserved',steps,unresolved_steps,run_id)
    for key,value in audit['counts'].items():u['learning_completed_'+key]=u.get('learning_completed_'+key,0)+value
    if unknown or incomplete:u.setdefault('blocking_records',[]).append(dict(run_id=run_id,reason='unknown CF/interaction tail or in-flight physical counters',unresolved_cf=unresolved_cf,unresolved_steps=unresolved_steps,audit=audit))
    if known_cf>cf or known_steps>steps:u.setdefault('blocking_records',[]).append(dict(run_id=run_id,reason='observed allocation breach',CF_attempts=known_cf,step_attempts=known_steps))
    success=exit_code==0 and not timeout and parent_error is None and result_error is None and not unknown and not incomplete and not u.get('blocking_records')
    runner_cpu=time.process_time()-start_cpu
    final=dict(record,status='SUCCEEDED' if success else 'FAILED',finished_at_utc=utc().isoformat(),pid=pid,exit_code=exit_code,timed_out=timeout,
        parent_error=parent_error,result_error=result_error,measured_target_cpu_seconds=target_cpu,measured_runner_cpu_seconds=runner_cpu,
        wall_seconds=time.monotonic()-wall0,peak_rss_bytes=None if ru is None else ru.ru_maxrss*1024,
        counterfactual_registered_attempts=known_cf,interaction_accounting=audit,unresolved_cf_capacity=unresolved_cf,
        unresolved_step_capacity=unresolved_steps,partial_counter_unknown=incomplete,
        disk_bytes=sum(p.stat().st_size for p in out.rglob('*') if p.is_file()),
        cpu_scope='wait4 owned child including waited descendants once; partial own process CPU separate; tool/provider/startup/finalwrite unmeasured')
    atomic(out/'receipt.json',final);append(reg,final);u['measured_runner_cpu_seconds']=u.get('measured_runner_cpu_seconds',0)+runner_cpu
    if target_cpu is None:u.setdefault('blocking_records',[]).append(dict(run_id=run_id,reason='unknown target CPU; full reservation/active status retained'))
    else:
        u['measured_experiment_cpu_seconds']+=target_cpu;release_reservation(u,'cpu_reserved_seconds',cpu_reservation,10,run_id)
        u.setdefault('runner_tail_reservations',[]).append(dict(run_id=run_id,seconds=10,measurement='UNMEASURED_UPPER_BOUND_NOT_ACTUAL'));u['active_run_ids']=[]
    e['run_approvals'].pop(run_id);e['hold']=not bool(e['run_approvals']) or not success or bool(u.get('blocking_records'))
    atomic(bp,b);print(json.dumps({k:v for k,v in final.items() if k not in ('config','source_manifest')}));return 0 if success else 1


def child(root,run_id):
    out=root/'results/v7/raw'/run_id;handoff=time.monotonic()+5
    while not (out/'pid.json').exists() and time.monotonic()<handoff:time.sleep(.01)
    pids=json.loads((out/'pid.json').read_text());b=json.loads((root/'TRAINING_BUDGET_V7.json').read_text())
    require(pids['pid']==os.getpid() and pids['runner_pid']==os.getppid() and b['usage']['active_run_ids']==[run_id],'not registered owned child')
    c=json.loads((root/'configs/v7'/(run_id+'.json')).read_text());permit=json.loads((out/'runner_permit.json').read_text())
    require(c['operation']==OPERATION and c['target_module']==TARGET,'only CF sampler')
    require(digest(source_manifest(root))==permit['source_sha256'],'child source changed')
    for relative,expected in c['inputs_sha256'].items():require(sha(safe_path(root,relative))==expected,'child input changed')
    spec=json.loads(safe_path(root,c['target_spec']).read_text());require(digest(spec)==permit['spec_identity'],'child spec changed')
    module=importlib.import_module(TARGET)
    module.collect_one(root=root,spec=spec,output=out/'target',permit=permit)
    return 0  # sys.exit(dict) would falsely signal failure after complete target


def main():
    parser=argparse.ArgumentParser();g=parser.add_mutually_exclusive_group(required=True);g.add_argument('--run');g.add_argument('--child');args=parser.parse_args()
    f=Path(__file__).resolve();root=f.parents[1]
    require(f==root/'scripts/v7_cf_runner.py' and __debug__ and sys.platform=='linux','unpromoted/optimized/nonLinux cannot launch')
    for ident in (args.run,args.child):require(ident is None or ident.replace('_','').isalnum(),'runID')
    return run(root,args.run) if args.run else child(root,args.child)


if __name__=='__main__':sys.exit(main())
