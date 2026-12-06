"""V7 single-job learning runner PROPOSAL; promotion and exact review required.

No target at import. Only Linux scripts/v7_learning_runner.py --run RUN_ID can
execute; this work/ proposal cannot launch. One lock, one child, no batch loops.
"""
import argparse
import datetime as dt
import fcntl
import hashlib
import importlib
import json
import os
from pathlib import Path
import resource
import signal
import sys
import time

SCHEMA = 'v7-learning-runner-v1'
TARGETS = {'teacher_data': 'scripts.v7_teacher_data', 'train': 'scripts.v7_route_d_entry', 'candidate_eval': 'scripts.v7_candidate_entry', 'model_check': 'scripts.v7_d_model_check', 'public_replay': 'scripts.v7_public_replay', 'b_fit': 'scripts.v7_b_fit_entry'}
FIELDS = ('environment_steps', 'location_actions', 'upload_heads', 'upload_proposals', 'no_action_advances')


def require(ok, message):
    if not ok: raise RuntimeError(message)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()


def utc(): return dt.datetime.now(dt.timezone.utc)


def atomic(path, value):
    temporary = path.with_name(path.name+'.tmp.'+str(os.getpid()))
    with temporary.open('x') as stream:
        json.dump(value, stream, sort_keys=True, indent=2, allow_nan=False)
        stream.write('\n'); stream.flush(); os.fsync(stream.fileno())
    os.replace(temporary, path)
    fd = os.open(path.parent, os.O_RDONLY)
    try: os.fsync(fd)
    finally: os.close(fd)


def append(path, value):
    with path.open('a') as stream:
        stream.write(json.dumps(value, sort_keys=True, allow_nan=False)+'\n')
        stream.flush(); os.fsync(stream.fileno())


def safe_path(root, name):
    p = Path(name)
    require(not p.is_absolute() and '..' not in p.parts, 'unsafe relative path')
    require(not any('sealed' in x or 'reserved_confirmation' in x for x in p.parts), 'confirmation inputs forbidden')
    p = (root/p).resolve()
    require(p.is_relative_to(root), 'input outside project')
    return p


def source_manifest(root):
    result = {str(p.relative_to(root)): sha(p) for d in ('simulator', 'baselines', 'methods', 'scripts')
              for p in sorted((root/d).rglob('*.py')) if not p.name.startswith('._')}
    result['requirements-v6-lock.txt'] = sha(root/'requirements-v6-lock.txt')
    return result


def counters_from_journal(path, allowance):
    """Register-before-step means killed in-flight attempts remain charged.

    A valid prefix is evidence, not proof that a truncated tail contains no
    further work. A malformed/missing final journal retains unresolved capacity.
    """
    attempts = completed = 0
    counts = dict.fromkeys(FIELDS, 0)
    complete = False; error = None
    if not path.exists():
        return dict(attempts=0, completed=0, counts=counts, final=False, error='missing journal')
    try:
        with path.open() as stream:
            for line in stream:
                row = json.loads(line)
                event = row.get('event')
                if event == 'ADVANCE_REGISTER':
                    require(row['ordinal'] == attempts+1, 'nonmonotonic attempted interaction')
                    attempts += 1
                    require(attempts <= allowance, 'step allocation exceeded')
                elif event == 'ADVANCE_COMPLETE':
                    require(row.get('learning_related_steps',row.get('environment_steps')) == completed+1 <= attempts, 'completed advance order')
                    completed += 1
                    aliases = {'location_actions':'location_choices','upload_heads':'upload_heads','upload_proposals':'upload_choices','no_action_advances':'noop_advances'}
                    next_counts = {'environment_steps': completed, **{k:row[k] if k in row else row[aliases[k]] for k in FIELDS[1:]}}
                    require(all(type(v) is int and v >= counts[k] for k, v in next_counts.items()), 'invalid interaction counters')
                    counts = next_counts
                elif event == 'FINAL':
                    require(not complete, 'duplicate final')
                    complete = True
    except BaseException as exc:
        error = type(exc).__name__+': '+str(exc)
    return dict(attempts=attempts, completed=completed, counts=counts, final=complete, error=error)


class MeteredEpisode:
    """D adapter wraps each JointEpisode; global meter owns run-wide counters.

    This helper exposes only the original step return to trainer. Actor still
    sees the unchanged public callback. Private state never enters journal.
    """
    def __init__(self, episode, meter): self.episode, self.meter = episode, meter
    def step(self, actor):
        self.meter.before()
        before = dict(self.episode.counts)
        outcome = self.episode.step(actor)
        after = self.episode.counts
        self.meter.after(location_actions=after['location_choices']-before['location_choices'],
            upload_heads=after['upload_heads']-before['upload_heads'],
            upload_proposals=after['upload_choices']-before['upload_choices'],
            no_action_advances=after['noop_advances']-before['noop_advances'])
        return outcome


class StepMeter:
    """One meter per run, shared across all declared training episodes."""
    def __init__(self, path, allowance, deadline):
        self.path,self.allowance,self.deadline = Path(path),allowance,deadline
        self.attempts = self.completed = 0; self.counts = dict.fromkeys(FIELDS, 0)
        with self.path.open('x') as stream: stream.flush(); os.fsync(stream.fileno())
    def before(self):
        require(self.attempts == self.completed, 'unsettled earlier interaction')
        require(self.attempts < self.allowance and utc() < self.deadline, 'step/deadline ceiling')
        append(self.path, dict(event='ADVANCE_REGISTER', ordinal=self.attempts+1))
        self.attempts += 1
    def after(self, **deltas):
        require(self.attempts == self.completed+1, 'advance without registration')
        require(set(deltas) == set(FIELDS[1:]), 'counter schema')
        require(all(type(v) is int and v >= 0 for v in deltas.values()), 'counter increments')
        self.completed += 1; self.counts['environment_steps'] = self.completed
        for key,value in deltas.items(): self.counts[key] += value
        append(self.path, dict(event='ADVANCE_COMPLETE', learning_related_steps=self.completed,
                              **{k:self.counts[k] for k in FIELDS[1:]}))
    def finish(self, status):
        append(self.path, dict(event='FINAL', status=status, attempted_environment_interactions=self.attempts,
                              learning_related_steps=self.attempts, **self.counts))


def validate(root, run_id, budget):
    execution, usage, limits, reserve = (budget[k] for k in ('execution','usage','limits','confirmation_reserve'))
    require(budget['phase'] == 'V7' and not execution['hold'], 'wrong phase or held')
    require(not usage['active_run_ids'] and not usage.get('blocking_records'), 'active/unresolved run')
    require(utc() < dt.datetime.fromisoformat(budget['deadline_utc']), 'deadline')
    spec_path = root/'configs/v7'/(run_id+'.json')
    spec = json.loads(spec_path.read_text()); approval = execution['run_approvals'][run_id]
    require(spec['run_id'] == run_id and spec['phase'] == 'V7' and spec['launch_authorized'] is True, 'run identity/gate')
    require(sha(spec_path) == approval['config_sha256'] in execution['approved_config_hashes'], 'config seal')
    manifest = source_manifest(root); source_hash = digest(manifest)
    require(manifest == approval['source_manifest'] and source_hash == approval['source_sha256'] in execution['approved_code_hashes'], 'source seal')
    for path,expected in budget['legacy_hashes'].items(): require(sha(safe_path(root,path)) == expected, 'legacy changed')
    operation = spec['operation']; require(operation in TARGETS, 'operation whitelist')
    require(spec['target_module'] == TARGETS[operation], 'target whitelist')
    target_file = TARGETS[operation].replace('.', '/')+'.py'
    require(target_file in manifest, 'target adapter absent; cannot run a design')
    target_spec_path = safe_path(root,spec['target_spec'])
    require(target_spec_path == root/'configs/v7'/('learning_target_'+run_id+'.json'), 'exact target spec path')
    require(spec['target_spec'] in spec['inputs_sha256'], 'target not sealed')
    for path,expected in spec['inputs_sha256'].items(): require(sha(safe_path(root,path)) == expected, 'input hash mismatch')
    target_spec = json.loads(target_spec_path.read_text())
    require(target_spec['run_id'] == run_id and target_spec['operation'] == operation, 'inner identity')
    require(target_spec['launch_authorized'] is True, 'inner hold')
    require(digest(target_spec['source_inputs']) == target_spec['source_sha256'], 'inner dependency identity')
    for relative,expected in target_spec['source_inputs'].items():
        require(sha(safe_path(root,relative)) == expected, 'inner dependency content')
        if relative.endswith('.py'): require(manifest.get(relative) == expected, 'inner code outside full source seal')
        else: require(spec['inputs_sha256'].get(relative) == expected, 'inner data outside outer input seal')
    require(spec['counterfactual_branches'] == target_spec['counterfactual_branches'] == 0, 'CF not supported')
    ordinary = 0 if operation in ('train','b_fit') else 1; starts = int(operation in ('train','model_check','b_fit'))
    require(spec['ordinary_units'] == ordinary and spec['training_starts'] == starts, 'charging schema')
    require(target_spec['ordinary_units'] == ordinary and target_spec['training_starts'] == starts, 'inner charging schema')
    steps = spec['max_learning_related_steps']; require(type(steps) is int and ((steps == 0) if operation in ('model_check','public_replay','b_fit') else (steps > 0)), 'step allocation')
    require(steps == target_spec['max_learning_related_steps'], 'inner step limit')
    require(usage['ordinary_evaluations']+ordinary <= limits['ordinary_evaluations']-reserve['ordinary_evaluations'], 'ordinary reserve')
    require(usage['training_starts']+starts <= limits['training_starts'], 'training starts')
    # Count data-generation and failed interaction attempts conservatively within
    # the same 3m cap, while retaining true train-only/completed counts separately.
    aggregate = usage.get('learning_related_environment_steps',usage['training_environment_steps'])
    require(aggregate+usage.get('learning_steps_reserved',0)+steps <= limits['training_environment_steps']-reserve['training_environment_steps'], 'step reserve')
    identities = usage.get('logical_training_config_hashes',[])
    require(usage['training_configurations'] == len(identities), 'reconcile existing config identities before learning')
    config_hash = None
    if starts:
        if operation == 'train': require(execution.get('learning_ready') is True, 'LEARNING-READY absent')
        if operation == 'b_fit': require(execution.get('residual_learning_ready') is True, 'B residual LEARNING-READY absent')
        config_hash = digest(target_spec['logical_configuration'])
        require(config_hash == spec['logical_configuration_sha256'] == approval['logical_configuration_sha256'], 'logical config identity')
        require(usage['training_configurations']+int(config_hash not in identities) <= limits['training_configurations'], 'config cap')
        if operation == 'b_fit':
            method=target_spec['method'];configuration=target_spec['logical_configuration']
            require(method==configuration['method'] and method in ('RIDGE','CELL','MLP'),'B method/config identity')
            if method=='MLP':
                require(configuration['seed'] is None and configuration.get('initialization_seeds')==[31001,31002,31003], 'B one fixed MLP logical family')
                require(type(target_spec.get('model_seed')) is int and target_spec['model_seed'] in configuration['initialization_seeds'] and spec.get('model_seed')==target_spec['model_seed'], 'single separately metered B MLP initialization')
            else: require(target_spec.get('model_seed') is None and configuration['seed'] is None and spec.get('model_seed') is None, 'B deterministic Ridge/CELL seedNone')
        else: require(type(target_spec['model_seed']) is int and spec['model_seed'] == target_spec['model_seed'], 'single model seed')
    cpu_cap, wall_cap = spec['cpu_limit_seconds'], spec['wall_limit_seconds']
    require(type(cpu_cap) is int and 1 <= cpu_cap <= 14400 and type(wall_cap) is int and cpu_cap <= wall_cap <= 21600, 'finite resource ceilings')
    require(spec['logical_cpus'] == 1 and spec['memory_mib'] == 2048, 'one-core/2GiB contract')
    cpu_reservation = cpu_cap+60
    measured = sum(usage.get(k,0) for k in ('measured_experiment_cpu_seconds','measured_runner_cpu_seconds','measured_administration_cpu_seconds'))
    require(measured+usage.get('cpu_reserved_seconds',0)+cpu_reservation <= limits['cpu_seconds']-reserve['cpu_seconds'], 'CPU reserve')
    out = root/'results/v7/raw'/run_id
    require(not out.exists(), 'run output exists; never overwrite/retry')
    registry = root/'experiments/v7/REGISTRY.jsonl'
    require(all(json.loads(line).get('run_id') != run_id for line in registry.read_text().splitlines()), 'run already registered')
    for key in ('source_review_A','source_review_B'):
        review = safe_path(root,approval[key]); require(review.is_file(), 'missing independent review')
        require(str(review.relative_to(root)) in spec['inputs_sha256'], 'review not sealed')
    return spec, target_spec, approval, out, manifest, source_hash, config_hash, cpu_reservation


def run(root, run_id):
    require(__debug__ and sys.platform == 'linux', 'nonoptimized Linux only')
    started_cpu = time.process_time(); os.chdir(root)
    lock = (root/'experiments/v7/COST_RUNNER.lock').open('a')
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    budget_path = root/'TRAINING_BUDGET_V7.json'; registry = root/'experiments/v7/REGISTRY.jsonl'
    budget = json.loads(budget_path.read_text())
    spec,inner,approval,out,manifest,source_hash,config_hash,cpu_reservation = validate(root,run_id,budget)
    usage,execution = budget['usage'],budget['execution']; cpu = min(os.sched_getaffinity(0))
    os.sched_setaffinity(0,{cpu})  # also bound administrative work
    memory = int(next(x for x in Path('/proc/meminfo').read_text().splitlines() if x.startswith('MemAvailable:')).split()[1])*1024
    disk = os.statvfs(root); free = disk.f_bavail*disk.f_frsize
    require(memory >= 3*1024**3 and free >= 2*1024**3, 'WAITING_RESOURCE; no target allocated')
    require(utc() < dt.datetime.fromisoformat(budget['deadline_utc']), 'deadline recheck')
    out.mkdir(parents=True,exist_ok=False)
    record = dict(schema=SCHEMA,run_id=run_id,status='STARTED',at_utc=utc().isoformat(),config=spec,
        source_sha256=source_hash,source_manifest=manifest,config_sha256=approval['config_sha256'],
        preflight=dict(cpu=cpu,mem_available_bytes=memory,disk_available_bytes=free,loadavg=os.getloadavg()),
        output=str(out.relative_to(root)),runner_pid=os.getpid())
    atomic(out/'registration.json',record)
    usage['ordinary_evaluations'] += spec['ordinary_units']; usage['training_starts'] += spec['training_starts']
    if config_hash is not None:
        identities = usage.setdefault('logical_training_config_hashes',[])
        if config_hash not in identities: identities.append(config_hash); usage['training_configurations'] += 1
    usage['active_run_ids'] = [run_id]
    usage['cpu_reserved_seconds'] = usage.get('cpu_reserved_seconds',0)+cpu_reservation
    usage['learning_steps_reserved'] = usage.get('learning_steps_reserved',0)+spec['max_learning_related_steps']
    atomic(budget_path,budget); append(registry,record)
    permit = dict(run_id=run_id,operation=spec['operation'],source_sha256=source_hash,
        source_review_A=approval['source_review_A'],source_review_B=approval['source_review_B'],
        target_spec_sha256=digest(inner),steps_available=spec['max_learning_related_steps'],
        cpu_seconds_available=spec['cpu_limit_seconds'],deadline_utc=budget['deadline_utc'],
        resource_receipt=str((out/'registration.json').relative_to(root)),learning_ready=execution.get('learning_ready') is True,
        residual_learning_ready=execution.get('residual_learning_ready') is True,
        logical_configuration_sha256=config_hash)
    atomic(out/'runner_permit.json',permit)
    command = [str(root/'.venv_v7/bin/python'),'-m','scripts.v7_learning_runner','--child',run_id]
    started_wall = time.monotonic(); child = None; waited = None; status = None; timed_out = False; parent_error = None
    try:
        child = os.fork()
        if child == 0:
            try:
                lock.close(); os.sched_setaffinity(0,{cpu})
                resource.setrlimit(resource.RLIMIT_CPU,(spec['cpu_limit_seconds'],spec['cpu_limit_seconds']))
                resource.setrlimit(resource.RLIMIT_AS,(2048*1024**2,2048*1024**2))
                os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',
                    VECLIB_MAXIMUM_THREADS='1',CUDA_VISIBLE_DEVICES='',PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='0')
                os.environ.pop('PYTHONPATH',None); os.environ.pop('PYTHONOPTIMIZE',None)
                cache=root/'logs/v7/learning_cache'; cache.mkdir(exist_ok=True); (cache/'tmp').mkdir(exist_ok=True)
                os.environ.update(TORCH_HOME=str(cache),TMPDIR=str(cache/'tmp'),XDG_CACHE_HOME=str(cache))
                fd=os.open(out/'target.log',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
                os.dup2(fd,1);os.dup2(fd,2);os.close(fd);os.execv(command[0],command)
            except BaseException as exc:
                os.write(2,('child setup failure: '+repr(exc)+'\n').encode());os._exit(125)
        atomic(out/'pid.json',dict(pid=child,runner_pid=os.getpid(),at_utc=utc().isoformat()))
        while True:
            done,status,waited = os.wait4(child,os.WNOHANG)
            if done: break
            if (time.monotonic()-started_wall >= spec['wall_limit_seconds'] or
                time.process_time()-started_cpu >= 50 or utc() >= dt.datetime.fromisoformat(budget['deadline_utc'])):
                timed_out=True;os.kill(child,signal.SIGKILL);_,status,waited=os.wait4(child,0);break
            time.sleep(.1)
    except BaseException as exc:
        parent_error=repr(exc)
        if child and waited is None:
            try: os.kill(child,signal.SIGKILL);_,status,waited=os.wait4(child,0)
            except (ChildProcessError,ProcessLookupError): pass
    target_cpu = None if waited is None else waited.ru_utime+waited.ru_stime
    target_exit = None if status is None else os.waitstatus_to_exitcode(status)
    accounting = counters_from_journal(out/'target/registration_progress.jsonl',spec['max_learning_related_steps'])
    result = None; result_error = None
    try:
        summary_name='runner_summary.json' if spec['operation'] in ('public_replay','b_fit') else 'result.json'
        result=json.loads((out/'target'/summary_name).read_text())
        require(result['status'] in ('COMPLETE','PREFIX_COMPLETE'), 'target did not finish its declared stage')
        require(result['learning_related_steps'] == accounting['attempts'], 'result/journal attempt mismatch')
        require(result['environment_steps'] == accounting['completed'], 'result/journal completed mismatch')
        require(all(result[k] == accounting['counts'][k] for k in FIELDS), 'result counter mismatch')
    except BaseException as exc: result_error=repr(exc)
    unknown = accounting['error'] is not None or not accounting['final']
    actual_attempts=accounting['attempts']; unresolved=max(0,spec['max_learning_related_steps']-actual_attempts) if unknown else 0
    partial_counter_unknown = accounting['attempts'] != accounting['completed']
    usage['learning_related_environment_steps'] = usage.get('learning_related_environment_steps',usage['training_environment_steps'])+actual_attempts
    if spec['operation']=='train': usage['training_environment_steps'] += actual_attempts
    elif spec['operation']=='teacher_data': usage['data_generation_environment_steps'] = usage.get('data_generation_environment_steps',0)+actual_attempts
    else: usage['learning_evaluation_environment_steps'] = usage.get('learning_evaluation_environment_steps',0)+actual_attempts
    for key,value in accounting['counts'].items(): usage['learning_completed_'+key] = usage.get('learning_completed_'+key,0)+value
    usage['learning_steps_reserved'] -= spec['max_learning_related_steps']; usage['learning_steps_reserved'] += unresolved
    if unknown: usage.setdefault('blocking_records',[]).append(dict(run_id=run_id,reason='unresolved step journal',reserved_steps=unresolved,accounting=accounting))
    if partial_counter_unknown:
        usage.setdefault('blocking_records',[]).append(dict(run_id=run_id,reason='in-flight attempted interaction has incomplete action/physical counters',reserved_steps=0,attempted=actual_attempts,completed=accounting['completed']))
    runner_cpu=time.process_time()-started_cpu
    success=target_exit==0 and not timed_out and parent_error is None and result_error is None and not unknown and not partial_counter_unknown
    final=dict(record,status='SUCCEEDED' if success else 'FAILED',finished_at_utc=utc().isoformat(),pid=child,
        exit_code=target_exit,timed_out=timed_out,parent_error=parent_error,result_error=result_error,
        wall_seconds=time.monotonic()-started_wall,measured_target_cpu_seconds=target_cpu,
        measured_runner_cpu_seconds=runner_cpu,peak_rss_bytes=None if waited is None else waited.ru_maxrss*1024,
        interaction_accounting=accounting,unresolved_step_capacity=unresolved,partial_counter_unknown=partial_counter_unknown,
        disk_bytes=sum(p.stat().st_size for p in out.rglob('*') if p.is_file()),
        cpu_scope='wait4 target including waited descendants once; own runner process_time afterimports only; finalwrite/startup/tool/provider unmetered')
    atomic(out/'receipt.json',final);append(registry,final)
    usage['measured_runner_cpu_seconds']=usage.get('measured_runner_cpu_seconds',0)+runner_cpu
    if target_cpu is None:
        usage.setdefault('blocking_records',[]).append(dict(run_id=run_id,reason='unknown target CPU; capacity retained'))
    else:
        usage['measured_experiment_cpu_seconds'] += target_cpu
        usage['cpu_reserved_seconds'] -= cpu_reservation; usage['cpu_reserved_seconds'] += 10
        usage.setdefault('runner_tail_reservations',[]).append(dict(run_id=run_id,seconds=10,measurement='UNMEASURED_UPPER_BOUND_NOT_ACTUAL'))
        usage['active_run_ids']=[]
    execution['run_approvals'].pop(run_id);execution['hold'] = not bool(execution['run_approvals']) or not success
    atomic(budget_path,budget);print(json.dumps({k:v for k,v in final.items() if k not in ('config','source_manifest')}))
    return 0 if success else 1


def child(root, run_id):
    """No standalone authority: parent must already own lock/registered active ID."""
    out=root/'results/v7/raw'/run_id
    permit=json.loads((out/'runner_permit.json').read_text());budget=json.loads((root/'TRAINING_BUDGET_V7.json').read_text())
    require(budget['usage']['active_run_ids']==[run_id], 'child not registered active')
    # Parent publishes PID immediately after fork. Wait only for that bounded
    # administrative handoff, never for missing target readiness or resources.
    handoff=time.monotonic()+5
    while not (out/'pid.json').exists() and time.monotonic()<handoff: time.sleep(.01)
    pids=json.loads((out/'pid.json').read_text())
    require(pids['pid']==os.getpid() and pids['runner_pid']==os.getppid(), 'not the parent registered child')
    spec=json.loads((root/'configs/v7'/(run_id+'.json')).read_text());inner=json.loads(safe_path(root,spec['target_spec']).read_text())
    require(digest(inner)==permit['target_spec_sha256'], 'child inner seal changed')
    require(digest(source_manifest(root))==permit['source_sha256'], 'child source changed')
    for relative,expected in spec['inputs_sha256'].items(): require(sha(safe_path(root,relative))==expected,'child input changed')
    module=importlib.import_module(TARGETS[spec['operation']])
    if spec['operation']=='teacher_data':
        teacher_permit=module.Permit(launch_gate=True,exact_source_manifest=inner['source_sha256'],
            exact_spec_sha256=digest(inner),source_review_A=permit['source_review_A'],source_review_B=permit['source_review_B'],
            resource_receipt=permit['resource_receipt'],runner_run_id=run_id,
            learning_related_steps_available=permit['steps_available'])
        module.collect_one(root=root,spec=inner,output=out/'target',permit=teacher_permit)
    elif spec['operation'] in ('candidate_eval','model_check','public_replay','b_fit'):
        if spec['operation']=='b_fit': require(permit['residual_learning_ready'] is True, 'B residual data/method gate absent')
        module.run_one(root=root,spec=inner,output=out/'target',permit=dict(permit,
            launch_gate=True,spec_identity=digest(inner)))
    else:
        require(permit['learning_ready'] is True, 'training gate absent')
        # Adapter source must be present in the exact source seal. It exposes
        # run_from_runner and uses StepMeter/MeteredEpisode on EVERY advance;
        # it must finalize journal and result even on target exceptions.
        module.run_from_runner(root=root,spec=inner,output=out/'target',permit=permit,
            meter_class=StepMeter,episode_wrapper=MeteredEpisode)


def main():
    parser=argparse.ArgumentParser();group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--run');group.add_argument('--child');args=parser.parse_args()
    file=Path(__file__).resolve();root=file.parents[1]
    require(file==root/'scripts/v7_learning_runner.py', 'source proposal is unpromoted and cannot execute')
    require(__debug__ and sys.platform=='linux', 'nonoptimized Linux required')
    require(args.run is None or args.run.replace('_','').isalnum(), 'run ID')
    require(args.child is None or args.child.replace('_','').isalnum(), 'child ID')
    return run(root,args.run) if args.run else child(root,args.child)


if __name__=='__main__':sys.exit(main())
