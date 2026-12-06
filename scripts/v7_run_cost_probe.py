"""Single-use V7 cost-only runner. No launch without Director exact manifest seal.

Linux only; stdlib administration. This program intentionally serializes the whole
invocation. It is not a generic training launcher and does not import model code.
"""
import datetime as dt
import fcntl
import hashlib
import json
import os
from pathlib import Path
import resource
import signal
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
RUN_ID = 'V7_COST_LOCAL_MEDIUM_1'
CODE_DIRS = ('simulator', 'baselines', 'methods', 'scripts')
SELF_STARTED = time.process_time()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def atomic(path, value):
    tmp = path.with_name(path.name + '.tmp.' + str(os.getpid()))
    with tmp.open('x') as f:
        json.dump(value, f, indent=2, sort_keys=True)
        f.write('\n'); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, path)
    fd = os.open(str(path.parent), os.O_RDONLY)
    try: os.fsync(fd)
    finally: os.close(fd)


def append(path, value):
    with path.open('a') as f:
        f.write(json.dumps(value, sort_keys=True) + '\n')
        f.flush(); os.fsync(f.fileno())


def fail(message):
    raise RuntimeError(message)


def main():
    if sys.platform != 'linux': fail('Linux required; no target allocated')
    os.chdir(ROOT)
    (ROOT / 'experiments/v7').mkdir(parents=True, exist_ok=True)
    lock = (ROOT / 'experiments/v7/COST_RUNNER.lock').open('a')
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    budget_path = ROOT / 'TRAINING_BUDGET_V7.json'
    registry = ROOT / 'experiments/v7/REGISTRY.jsonl'
    b = json.loads(budget_path.read_text())
    e, u, limits, reserve = b['execution'], b['usage'], b['limits'], b['confirmation_reserve']
    if b.get('phase') != 'V7': fail('Wrong budget phase')
    if e['hold']: fail('EXECUTION_HELD; no target allocated')
    approval = e.get('run_approvals', {}).get(RUN_ID)
    if not approval: fail('No exact per-run approval; no target allocated')
    if dt.datetime.now(dt.timezone.utc) >= dt.datetime.fromisoformat(b['deadline_utc']): fail('Phase deadline passed')
    if u['active_run_ids']: fail('Active or unresolved runs require reconciliation')
    if u.get('blocking_records'): fail('Blocked accounting records')
    for rel, digest in b['legacy_hashes'].items():
        if sha(ROOT / rel) != digest: fail('Legacy hash mismatch: ' + rel)
    manifest = {str(p.relative_to(ROOT)): sha(p) for name in CODE_DIRS
                for p in sorted((ROOT / name).rglob('*.py')) if not p.name.startswith('._')}
    manifest['requirements-v6-lock.txt'] = sha(ROOT / 'requirements-v6-lock.txt')
    manifest_sha = hashlib.sha256(json.dumps(manifest, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    if manifest != approval['source_manifest']: fail('Source manifest mismatch')
    if manifest_sha != approval['source_sha256']: fail('Source seal mismatch')
    if manifest_sha not in e['approved_code_hashes']: fail('Source not approved')
    config_path = ROOT / 'configs/v7/cost_probe.json'
    config_hash = sha(config_path)
    c = json.loads(config_path.read_text())
    if config_hash != approval['config_sha256'] or config_hash not in e['approved_config_hashes']: fail('Config not approved')
    expected = {'run_id': RUN_ID, 'phase': 'V7', 'seed': 710001, 'ordinary_units': 1,
                'counterfactual_branches': 0, 'training_starts': 0, 'training_steps': 0,
                'users': 20, 'jobs_per_user': 10, 'policy': 'ALL_LOCAL', 'clock': 'FIXED_5MS',
                'wall_limit_seconds': 120, 'cpu_limit_seconds': 90, 'memory_mib': 1024,
                'logical_cpus': 1, 'launch_authorized': True}
    if any(c.get(k) != v for k, v in expected.items()): fail('Unexpected cost-probe contract')
    if approval['seed'] != c['seed']: fail('Seed not approved')
    out = ROOT / 'results/v7/raw' / RUN_ID
    if out.exists(): fail('Single-use output exists; refuse rerun')
    if registry.exists():
        for line in registry.read_text().splitlines():
            if json.loads(line).get('run_id') == RUN_ID: fail('Run ID already registered')
    if u['ordinary_evaluations'] + 1 > limits['ordinary_evaluations'] - reserve['ordinary_evaluations']: fail('Ordinary reserve protected')
    cpu_reservation = 130.0
    measured = u['measured_experiment_cpu_seconds'] + u.get('measured_runner_cpu_seconds', 0.0)
    if measured + u.get('cpu_reserved_seconds', 0.0) + cpu_reservation > limits['cpu_seconds'] - reserve['cpu_seconds']: fail('CPU reserve protected')
    allowed = sorted(os.sched_getaffinity(0))
    if not allowed: fail('No CPU affinity available')
    mem = {x.split(':')[0]: int(x.split()[1]) * 1024 for x in Path('/proc/meminfo').read_text().splitlines() if x.startswith(('MemAvailable:', 'MemTotal:'))}
    stat = os.statvfs(ROOT)
    free_disk = stat.f_bavail * stat.f_frsize
    if mem['MemAvailable'] < 2 * 1024**3 or free_disk < 1024**3: fail('Fresh resource preflight failed')
    preflight = {'at_utc': now(), 'available_memory_bytes': mem['MemAvailable'], 'available_disk_bytes': free_disk,
                 'allowed_cpu_count': len(allowed), 'chosen_cpu': allowed[0], 'loadavg': list(os.getloadavg()),
                 'note': 'load observed, not a promise of exclusive host CPU; serialized project target'}
    out.mkdir(parents=True, exist_ok=False)
    target = out / 'target'
    command = [sys.executable, '-m', 'scripts.v7_cost_probe', str(config_path), str(target)]
    record = {'run_id': RUN_ID, 'kind': 'ordinary_cost_probe', 'status': 'STARTED', 'at_utc': now(),
              'seed': c['seed'], 'ordinary_units': 1, 'code_sha256': manifest_sha, 'source_manifest': manifest,
              'config_sha256': config_hash, 'code_version': approval.get('code_version', 'manifest-sealed-uncommitted'),
              'command': command, 'output': str(out.relative_to(ROOT)), 'preflight': preflight,
              'cpu_reservation_seconds': cpu_reservation, 'runner_pid': os.getpid()}
    atomic(out / 'registration.json', record)
    u['ordinary_evaluations'] += 1
    u['active_run_ids'] = [RUN_ID]
    u['cpu_reserved_seconds'] = u.get('cpu_reserved_seconds', 0.0) + cpu_reservation
    atomic(budget_path, b)
    append(registry, record)
    start = time.monotonic(); pid = None; ru = None; status = None; error = None; timed_out = False
    try:
        pid = os.fork()
        if pid == 0:
            try:
                lock.close()
                os.sched_setaffinity(0, {allowed[0]})
                resource.setrlimit(resource.RLIMIT_CPU, (90, 90))
                resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
                for name in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
                    os.environ[name] = '1'
                os.environ['CUDA_VISIBLE_DEVICES'] = ''
                os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
                os.environ['PYTHONHASHSEED'] = '0'
                os.environ.pop('PYTHONPATH', None)
                fd = os.open(str(out / 'target.log'), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
                os.dup2(fd, 1); os.dup2(fd, 2); os.close(fd)
                os.execv(sys.executable, command)
            except BaseException as ex:
                os.write(2, ('Child launch failed: ' + repr(ex) + '\n').encode())
                os._exit(125)
        atomic(out / 'pid.json', {'pid': pid, 'runner_pid': os.getpid(), 'at_utc': now()})
        while True:
            done, status, ru = os.wait4(pid, os.WNOHANG)
            if done: break
            if time.monotonic() - start >= 120:
                timed_out = True
                os.kill(pid, signal.SIGKILL)
                _, status, ru = os.wait4(pid, 0)
                break
            time.sleep(0.05)
    except BaseException as ex:
        error = repr(ex)
        if pid and ru is None:
            try:
                os.kill(pid, signal.SIGKILL)
                _, status, ru = os.wait4(pid, 0)
            except (ChildProcessError, ProcessLookupError): pass
    wall = time.monotonic() - start
    runner_cpu = time.process_time() - SELF_STARTED
    target_cpu = None if ru is None else ru.ru_utime + ru.ru_stime
    exit_code = None if status is None else os.waitstatus_to_exitcode(status)
    success = ru is not None and exit_code == 0 and not timed_out and error is None and (target / 'result.json').is_file()
    final = dict(record, status='SUCCEEDED' if success else 'FAILED', finished_at_utc=now(), pid=pid,
                 exit_code=exit_code, timed_out=timed_out, error=error, wall_seconds=wall,
                 measured_target_cpu_seconds=target_cpu, measured_runner_cpu_seconds=runner_cpu,
                 peak_rss_bytes=None if ru is None else ru.ru_maxrss * 1024,
                 resource_scope='wait4 child plus its waited descendants once; runner process_time separate; Linux RSS bytes',
                 tail_reservation_note='10s runner post-sample/write reserve is NOT measured CPU; reconcile with outer administration receipt',
                 disk_bytes=sum(p.stat().st_size for p in out.rglob('*') if p.is_file()))
    atomic(out / 'receipt.json', final)
    append(registry, final)
    u['measured_runner_cpu_seconds'] = u.get('measured_runner_cpu_seconds', 0.0) + runner_cpu
    if target_cpu is not None:
        u['measured_experiment_cpu_seconds'] += target_cpu
        u['cpu_reserved_seconds'] -= cpu_reservation
        u['cpu_reserved_seconds'] += 10.0
        u['active_run_ids'] = []
    else:
        u.setdefault('blocking_records', []).append(RUN_ID + ':unknown target CPU; reservation retained')
    e['hold'] = True
    e['approved_code_hashes'] = []; e['approved_config_hashes'] = []; e['run_approvals'] = {}
    atomic(budget_path, b)
    print(json.dumps(final, sort_keys=True))
    return 0 if success else 1


if __name__ == '__main__':
    sys.exit(main())
