#!/usr/bin/env python3
"""Independent fail-closed V6 runner. Linux only; no import-time launch.

Reviewed single-process target, not a hostile-code sandbox. Never writes legacy
STATE/registry/source. Source approval, data/venv receipt and every launch gate
are Root-owned TRAINING_BUDGET.execution fields. Shared legacy project lock
serializes targets. Only TRAINING_BUDGET.usage is refreshed automatically.
"""
import argparse
import datetime as dt
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import re
import resource
import shutil
import signal
import subprocess
import sys
import time
import uuid
from v6_budget_accounting import (COUNTER_NAMES, account, canonical_hash, latest_records,
    read_registry, training_configuration_hash, validate_counters)

ROOT = Path(__file__).resolve().parents[1]
BUDGET = ROOT/'TRAINING_BUDGET.json'
REGISTRY = ROOT/'experiments/v6/REGISTRY.jsonl'
HARD_DEADLINE = dt.datetime(2026, 12, 7, 12, 53, 5, tzinfo=dt.timezone.utc)
TOKEN = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_.-]{0,119}$')
HARD_LIMITS = dict(cpu_seconds=86400, ordinary_evaluations=160,
    training_configurations=6, training_starts=18, training_environment_steps=1000000)
RESERVES = dict(cpu_seconds=21600, ordinary_evaluations=40,
    training_starts=5, training_environment_steps=250000)
TRAINING_OPERATIONS = {'fit', 'probe_fit', 'train_ppo', 'probe_ppo'}
NORMAL_OPERATIONS = {'correctness', 'profile', 'dataset', 'offline_eval', 'eval'}
PARENT_CPU_RESERVATION_SECONDS = 7204


class ParentCPUCeiling(RuntimeError):
    pass


def install_parent_cpu_guard():
    """One runner process/call; never raise an inherited hard CPU limit."""
    current = time.process_time()
    unused_soft, inherited_hard = resource.getrlimit(resource.RLIMIT_CPU)
    desired_soft = math.ceil(current)+7200
    desired_hard = desired_soft+2
    hard = desired_hard if inherited_hard == resource.RLIM_INFINITY else min(desired_hard, inherited_hard)
    soft = min(desired_soft, hard-1)
    if soft <= current+1:
        raise RuntimeError('WAITING_RESOURCE: insufficient inherited parent CPU allowance')
    def parent_cpu_signal(unused_signal, unused_frame):
        raise ParentCPUCeiling('parent CPU soft ceiling reached; hard ceiling remains enforced')
    signal.signal(signal.SIGXCPU, parent_cpu_signal)
    resource.setrlimit(resource.RLIMIT_CPU, (soft, hard))
    observed = resource.getrlimit(resource.RLIMIT_CPU)
    if observed != (soft, hard):
        raise RuntimeError('parent CPU readback mismatch')
    return dict(start_process_cpu_seconds=current, soft_absolute_seconds=soft,
        hard_absolute_seconds=hard, reserved_cpu_seconds=PARENT_CPU_RESERVATION_SECONDS,
        scope='all parent parsing/hash/staging/watching/publication CPU; existing hard never raised')


def phase_deadline(budget):
    return min(dt.datetime.fromisoformat(budget['deadline_utc'].replace('Z', '+00:00')), HARD_DEADLINE)


def require_launch_time(wall_seconds):
    deadline = phase_deadline(json.loads(BUDGET.read_text()))
    if dt.datetime.now(dt.timezone.utc)+dt.timedelta(seconds=wall_seconds) > deadline:
        raise RuntimeError('BUDGET_EXHAUSTED: fresh post-staging launch would exceed V6 deadline')
    return deadline


def bounded_bytes(path, maximum):
    with Path(path).open('rb') as handle:
        data = handle.read(maximum+1)
    if len(data) > maximum:
        raise RuntimeError('RECOVERY_REQUIRED: bounded parent-admission read limit exceeded')
    return data


def admit_parent_cpu(config_path, inspect=False):
    """No hashing/staging/full-ledger parsing before this cached-use gate.

    Cached accounting must match a bounded registry byte hash, otherwise Root
    must refresh/reconcile it separately. Failed admission gets only a measured
    administrative refusal receipt, never a7204 STARTED capacity allocation.
    """
    budget = json.loads(bounded_bytes(BUDGET, 1024**2))
    execution = budget.get('execution', {})
    if execution.get('hold', True) and not inspect:
        raise RuntimeError('EXECUTION_HELD: no heavy parent work admitted')
    usage = budget.get('usage', {})
    if REGISTRY.exists():
        raw_registry = bounded_bytes(REGISTRY, 64*1024**2)
        if usage.get('registry_sha256') != hashlib.sha256(raw_registry).hexdigest():
            raise RuntimeError('RECOVERY_REQUIRED: cached CPU usage not matched to current registry')
    cfg = json.loads(bounded_bytes(config_path, 1024**2))
    confirmation = cfg.get('budget_class') == 'confirmation' and execution.get('confirmation_open') is True
    reserve = 0 if confirmation else max(21600, budget.get('confirmation_reserve', {}).get('cpu_seconds', 21600))
    pending = sum(row['reserved_cpu_seconds'] for row in budget.get('pending_administration', []))
    cached_cpu = usage.get('cpu_seconds', 0)+max(0, pending-usage.get('pending_administration_cpu_seconds', 0))
    measured_admin = sum(row['cpu_seconds'] for row in budget.get('administration', []))
    cached_cpu += max(0, measured_admin-usage.get('administration_measured_cpu_seconds', 0))
    if (not isinstance(cached_cpu, (int, float)) or not math.isfinite(cached_cpu) or cached_cpu < 0
        or cached_cpu+PARENT_CPU_RESERVATION_SECONDS > min(86400, budget['limits']['cpu_seconds'])-reserve):
        raise RuntimeError('BUDGET_EXHAUSTED_OR_RESERVED: parent7204CPU admission')
    return dict(cached_cpu_seconds=cached_cpu, parent_cpu_reservation_seconds=PARENT_CPU_RESERVATION_SECONDS,
                confirmation_reserve_seconds=reserve, admission='bounded cached-use/registry-hash check')


def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def file_hash(path):
    checksum = hashlib.sha256()
    with Path(path).open('rb') as handle:
        for block in iter(lambda: handle.read(1048576), b''):
            checksum.update(block)
    return checksum.hexdigest()


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def durable_new(path, value):
    with Path(path).open('xb') as handle:
        handle.write(canonical_bytes(value)+b'\n')
        handle.flush()
        os.fsync(handle.fileno())


def append_record(row):
    REGISTRY.parent.mkdir(parents=True, exist_ok=True)
    with REGISTRY.open('ab') as handle:
        handle.write(canonical_bytes(row)+b'\n')
        handle.flush()
        os.fsync(handle.fileno())


def refresh_usage():
    """Caller holds shared lock; reload latest gates and replace ONLY usage."""
    budget = json.loads(BUDGET.read_text())
    usage = account(read_registry(REGISTRY), budget)
    usage['registry_sha256'] = file_hash(REGISTRY) if REGISTRY.exists() else hashlib.sha256(b'').hexdigest()
    usage['updated_at_utc'] = utc()
    budget['usage'] = usage
    temporary = BUDGET.with_name('.TRAINING_BUDGET.usage-'+uuid.uuid4().hex+'.tmp')
    durable_new(temporary, budget)
    os.replace(temporary, BUDGET)
    directory_fd = os.open(str(BUDGET.parent), os.O_DIRECTORY)
    try:
        os.fsync(directory_fd)
    finally:
        os.close(directory_fd)
    return usage


def relative_file(relative, allow_python_symlink=False):
    if not isinstance(relative, str):
        raise ValueError('project file path must be a relative string')
    path = Path(relative)
    if path.is_absolute() or not path.parts or '..' in path.parts:
        raise ValueError('path must remain within own project')
    candidate = ROOT/path
    if not candidate.is_file():
        raise ValueError('missing project file: '+relative)
    if allow_python_symlink and not candidate.parent.resolve().is_relative_to(ROOT.resolve()):
        raise ValueError('approved venv directory must remain inside own project')
    if not allow_python_symlink and (candidate.is_symlink() or not candidate.resolve().is_relative_to(ROOT.resolve())):
        raise ValueError('symlink/external project artifact refused: '+relative)
    return candidate


def verified_record(record):
    if not isinstance(record, dict) or not isinstance(record.get('sha256'), str):
        raise ValueError('artifact requires path and SHA256')
    path = relative_file(record['path'])
    if not re.fullmatch('[0-9a-f]{64}', record['sha256']) or file_hash(path) != record['sha256']:
        raise ValueError('artifact hash mismatch: '+record['path'])
    return path


def code_manifest(requirements_record=None):
    result = {}
    for directory in ('scripts', 'simulator', 'baselines', 'methods', 'prototypes', 'tests'):
        for path in sorted((ROOT/directory).glob('*.py')):
            if path.is_symlink():
                raise ValueError('source symlink is outside approved flat manifest: '+str(path))
            if path.name.startswith('.'):
                continue
            result[str(path.relative_to(ROOT))] = file_hash(path)
    if requirements_record is not None:
        lock = verified_record(requirements_record)
        if not lock.name.startswith('requirements-v6-lock'):
            raise ValueError('requirements metadata must identify requirements-v6-lock file')
        result[requirements_record['path']] = requirements_record['sha256']
    return result


def needs_cpu_environment(cfg):
    return cfg['operation'] not in {'correctness', 'profile'}


def environment_gate(cfg, execution, budget):
    relative = cfg.get('environment_python', execution.get('environment_python', '.venv_v6/bin/python'))
    if relative != execution.get('environment_python', '.venv_v6/bin/python'):
        raise RuntimeError('GATE_CLOSED: environment interpreter differs from approved path')
    python = relative_file(relative, allow_python_symlink=True)
    if not os.access(python, os.X_OK):
        raise RuntimeError('WAITING_RESOURCE: approved interpreter is not executable')
    lock = execution.get('requirements_lock')
    receipt_record = execution.get('cpu_environment_receipt')
    metadata = dict(environment_python=relative, requirements_lock=lock,
                    cpu_environment_receipt=receipt_record, receipt_verified=False)
    if lock is not None:
        verified_record(lock)
    if receipt_record is not None:
        receipt_path = verified_record(receipt_record)
        receipt = json.loads(receipt_path.read_text())
        if (receipt.get('cpu_only_verified') is not True or receipt.get('cuda_available') is not False
            or receipt.get('environment_python') != relative):
            raise RuntimeError('GATE_CLOSED: CPU-only environment receipt incomplete')
        metadata['receipt_verified'] = True
    if needs_cpu_environment(cfg):
        if lock is None or not metadata['receipt_verified']:
            raise RuntimeError('GATE_CLOSED: hash-pinned requirements and CPU-only receipt required')
        if budget.get('pending_administration'):
            raise RuntimeError('RECOVERY_REQUIRED: unresolved environment administration before model/new-V6 work')
    return python, metadata


def integer(value, name, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError('invalid integer '+name)
    return value


def validate_config(cfg):
    if cfg.get('phase') != 'V6' or cfg.get('kind') not in ('normal', 'training'):
        raise ValueError('phase V6 and kind normal/training required')
    training = cfg['kind'] == 'training'
    if cfg.get('operation') not in (TRAINING_OPERATIONS if training else NORMAL_OPERATIONS):
        raise ValueError('operation/kind mismatch')
    integer(cfg.get('seed'), 'seed')
    if cfg['seed'] >= 2**63:
        raise ValueError('launch seed out of range')
    if not isinstance(cfg.get('run_id'), str) or not TOKEN.fullmatch(cfg['run_id']):
        raise ValueError('explicit safe run_id required')
    units = integer(cfg.get('normal_units'), 'normal_units')
    if (training and units != 0) or (not training and not 1 <= units <= 160):
        raise ValueError('normal_units must be0 for training,1..160 for normal')
    integer(cfg.get('max_environment_steps'), 'max_environment_steps')
    if cfg['max_environment_steps'] > 1000000:
        raise ValueError('interaction reservation exceeds phase ceiling')
    if training:
        training_configuration_hash(cfg.get('training_configuration'))
    if not isinstance(cfg.get('payload'), dict) or not isinstance(cfg.get('inputs', {}), dict):
        raise ValueError('payload/inputs must be objects')
    if cfg.get('gpu', 0) not in (0, False):
        raise ValueError('GPU forbidden')
    if cfg.get('single_process_reviewed') is not True:
        raise ValueError('reviewed single-process attestation required')
    if cfg.get('budget_class', 'exploration') not in ('exploration', 'confirmation'):
        raise ValueError('unknown budget class')
    cpu = integer(cfg.get('cpu_limit_seconds', 600 if not training else 7200), 'CPU limit', 1)
    wall = cfg.get('wall_limit_seconds', 600 if not training else 10800)
    if isinstance(wall, bool) or not isinstance(wall, (int, float)) or not math.isfinite(wall) or wall <= 0:
        raise ValueError('invalid wall limit')
    if cpu > (7200 if training else 600) or wall > (10800 if training else 600):
        raise ValueError('per-call CPU/wall ceiling exceeded')
    memory_mib = integer(cfg.get('memory_mib', 2048 if needs_cpu_environment(cfg) else 1024), 'memory MiB', 64)
    if memory_mib > 2048:
        raise ValueError('unreviewed per-call memory above2GiB')
    file_mib = integer(cfg.get('file_limit_mib', 512 if training else 128), 'file MiB', 1)
    if file_mib > 1024:
        raise ValueError('file ceiling above1GiB')
    runner_cpu = integer(cfg.get('runner_cpu_reservation_seconds', 30), 'runner CPU reservation', 1)
    if runner_cpu > 300:
        raise ValueError('runner administration reservation above300s')
    return dict(cpu_seconds=cpu, wall_seconds=float(wall), memory_bytes=memory_mib*1024**2,
                file_bytes=file_mib*1024**2, runner_cpu_seconds=runner_cpu,
                logical_cpus=1, gpu=0)


def audit_limits(cfg):
    training = cfg['kind'] == 'training'
    operation = cfg['operation']
    episodes = cfg.get('max_training_episodes', len(cfg.get('training_configuration', {}).get('environment_seeds', [])))
    integer(episodes, 'max_training_episodes')
    if operation in ('train_ppo', 'probe_ppo') and episodes == 0:
        raise ValueError('PPO needs explicit positive max_training_episodes/schedule')
    return dict(normal_evaluations=cfg['normal_units'], training_starts=1 if training else 0,
        training_environment_steps=cfg['max_environment_steps'] if training else 0,
        environment_step_attempts=cfg['max_environment_steps'],
        training_episodes=episodes if training else 0,
        fits=1 if operation in ('fit', 'probe_fit') else 0,
        checkpoint_writes=integer(cfg.get('max_checkpoint_writes', 2 if training else 0), 'max_checkpoint_writes'),
        offline_evaluation_episodes=cfg['normal_units'] if operation == 'offline_eval' else 0,
        branch_replays=0)


def audit_contract(cfg, contract, final=False, succeeded=False, previous=None):
    counters = validate_counters(contract)
    errors = []
    for name, maximum in audit_limits(cfg).items():
        if counters[name] > maximum:
            errors.append(name+' exceeds reservation '+str(maximum))
    if previous is not None:
        for name in COUNTER_NAMES:
            if counters[name] < previous.get(name, 0):
                errors.append(name+' regressed')
    if counters['environment_resets'] > counters['environment_reset_attempts']:
        # Legacy/stepper correctness helper currently exposes successful resets
        # but not reset attempts separately. The exact helper operation is the
        # only reviewed exception; one reset still remains a normal call.
        if cfg['operation'] != 'correctness':
            errors.append('resets exceed reset attempts')
    if counters['environment_steps'] > counters['environment_step_attempts']:
        errors.append('completed steps exceed attempts')
    if cfg['kind'] == 'training':
        if counters['normal_evaluations'] or counters['offline_evaluation_episodes']:
            errors.append('independent evaluation hidden in training')
        if counters['physical_evaluations'] > counters['training_episodes']:
            errors.append('physical training entries exceed declared episodes')
        if counters['training_environment_steps'] != counters['environment_step_attempts']:
            errors.append('training interaction currencies differ')
    elif counters['physical_evaluations'] > cfg['normal_units']:
        errors.append('extra physical evaluations in normal call')
    if final and succeeded:
        if counters['normal_evaluations'] != cfg['normal_units']:
            errors.append('successful ordinary count differs from reservation')
        if counters['training_starts'] != (1 if cfg['kind'] == 'training' else 0):
            errors.append('successful training-start count differs from reservation')
    if errors:
        raise ValueError('; '.join(errors))
    return counters


def preflight(limits, input_bytes):
    if platform.system() != 'Linux' or not hasattr(os, 'sched_setaffinity'):
        raise RuntimeError('WAITING_RESOURCE: verified Linux enforcement required; no Mac fallback')
    mem = {}
    for line in Path('/proc/meminfo').read_text().splitlines():
        name, value = line.split(':', 1)
        mem[name] = int(value.strip().split()[0])*1024
    affinity = sorted(os.sched_getaffinity(0))
    if not affinity:
        raise RuntimeError('WAITING_RESOURCE: empty CPU affinity')
    if mem['MemAvailable'] < limits['memory_bytes']+2*1024**3:
        raise RuntimeError('WAITING_RESOURCE: insufficient fresh memory headroom')
    disk = shutil.disk_usage(ROOT)
    required_disk = max(1024**3, 2*input_bytes+2*limits['file_bytes'])
    if disk.free < required_disk:
        raise RuntimeError('WAITING_RESOURCE: insufficient fresh disk headroom')
    return dict(timestamp=utc(), host=platform.node(), platform=platform.platform(),
        python_runner=sys.version, available_affinity=affinity, selected_cpu=affinity[0],
        memory_available_bytes=mem['MemAvailable'], disk_free_bytes=disk.free,
        disk_required_headroom_bytes=required_disk, loadavg=os.getloadavg(),
        enforcement='Linux affinity+rlimits+one-thread CPU-only reviewed single process')


class ProgressReader:
    def __init__(self, path, cfg):
        self.path, self.cfg = path, cfg
        self.offset, self.pending, self.sequence = 0, b'', 0
        self.counters = {name: 0 for name in COUNTER_NAMES}
        self.error = None

    def poll(self):
        if not self.path.exists():
            return
        with self.path.open('rb') as handle:
            handle.seek(self.offset)
            data = handle.read()
            self.offset = handle.tell()
        data = self.pending+data
        lines = data.split(b'\n')
        self.pending = lines.pop()
        if len(self.pending) > 2*1024**2:
            raise ValueError('progress partial record exceeds2MiB')
        for line in lines:
            if not line.strip():
                continue
            row = json.loads(line)
            sequence = integer(row.get('sequence'), 'progress sequence', 1)
            if sequence != self.sequence+1:
                raise ValueError('progress sequence discontinuity')
            self.sequence = sequence
            contract = row['execution_contract']
            # Preserve known overrun maxima even if validation blocks launch.
            for name in COUNTER_NAMES:
                value = contract.get(name)
                if type(value) is int and value >= 0:
                    old = self.counters[name]
                    if value < old:
                        raise ValueError('progress counter regressed: '+name)
                    self.counters[name] = max(old, value)
            audit_contract(self.cfg, contract, previous=self.counters)


def copied_file(source, target, expected):
    target.parent.mkdir(parents=True, exist_ok=True)
    with source.open('rb') as incoming, target.open('xb') as outgoing:
        shutil.copyfileobj(incoming, outgoing)
        outgoing.flush()
        os.fsync(outgoing.fileno())
    if file_hash(target) != expected:
        raise RuntimeError('artifact changed during immutable snapshot')
    target.chmod(0o444)


def snapshot_manifest_valid(snapshot, manifest):
    return all((snapshot/relative).is_file() and not (snapshot/relative).is_symlink()
               and file_hash(snapshot/relative) == checksum for relative, checksum in manifest.items())


def check_budget(cfg, limits, usage, budget, configuration_id):
    execution = budget['execution']
    if execution.get('hold', True):
        raise RuntimeError('EXECUTION_HELD: Root exact V6 gate remains closed')
    if usage['blocking_records']:
        raise RuntimeError('RECOVERY_REQUIRED: unresolved registry/counter/CPU records')
    confirmation = cfg.get('budget_class', 'exploration') == 'confirmation'
    if confirmation and execution.get('confirmation_open') is not True:
        raise RuntimeError('GATE_CLOSED: independent confirmation not released')
    charges = dict(ordinary_evaluations=cfg['normal_units'],
        training_starts=1 if cfg['kind'] == 'training' else 0,
        training_environment_steps=cfg['max_environment_steps'] if cfg['kind'] == 'training' else 0,
        training_configurations=int(configuration_id is not None and configuration_id not in usage['training_configuration_ids']),
        cpu_seconds=limits['cpu_seconds']+1+limits['runner_cpu_seconds'])
    for currency, hard_maximum in HARD_LIMITS.items():
        maximum = min(budget['limits'].get(currency, hard_maximum), hard_maximum)
        reserve = 0 if confirmation else max(RESERVES.get(currency, 0), budget.get('confirmation_reserve', {}).get(currency, 0))
        current = usage.get(currency, len(usage['training_configuration_ids']) if currency == 'training_configurations' else 0)
        if current+charges[currency] > maximum-reserve:
            raise RuntimeError('BUDGET_EXHAUSTED_OR_RESERVED: '+currency)
    deadline = min(dt.datetime.fromisoformat(budget['deadline_utc'].replace('Z', '+00:00')), HARD_DEADLINE)
    now = dt.datetime.now(dt.timezone.utc)
    if now+dt.timedelta(seconds=limits['wall_seconds']) > deadline:
        raise RuntimeError('BUDGET_EXHAUSTED: call could exceed V6 deadline')
    return charges, now


def run_locked(config_path, inspect=False, administration_id=None, parent_guard=None):
    administration_start = time.process_time()
    cfg_bytes = config_path.read_bytes()
    cfg = json.loads(cfg_bytes)
    budget = json.loads(BUDGET.read_text())
    usage = account(read_registry(REGISTRY), budget)
    # Own administration reservation is already included in CPU usage. Other
    # active records still block; only this process's administration is exempt.
    if administration_id is not None:
        usage['blocking_records'] = [r for r in usage['blocking_records'] if r['run_id'] != administration_id]
    if inspect:
        return dict(status='INSPECT_ONLY', usage=usage)
    limits = validate_config(cfg)
    limits['configured_runner_cpu_seconds'] = limits['runner_cpu_seconds']
    limits['runner_cpu_seconds'] = 0  # allocated once in separate parent administration record
    limits['parent_cpu_guard'] = parent_guard
    if parent_guard is None or limits['cpu_seconds'] > parent_guard['hard_absolute_seconds']:
        raise RuntimeError('WAITING_RESOURCE: child hard CPU limit cannot be inherited/lowered safely')
    audit_limits(cfg)
    config_hash = canonical_hash({k: v for k, v in cfg.items() if k != 'label'})
    execution = budget['execution']
    if config_hash not in execution.get('approved_config_hashes', []):
        raise RuntimeError('GATE_CLOSED: exact V6 config hash not approved')
    configuration_id = training_configuration_hash(cfg['training_configuration']) if cfg['kind'] == 'training' else None
    charges, now = check_budget(cfg, limits, usage, budget, configuration_id)
    python, environment = environment_gate(cfg, execution, budget)
    manifest = code_manifest(environment['requirements_lock'])
    code_hash = canonical_hash(manifest)
    if code_hash not in execution.get('approved_code_hashes', []):
        raise RuntimeError('GATE_CLOSED: complete current source+requirements manifest unapproved')
    entry_relative = cfg.get('entry', 'scripts/v6_entry.py')
    if entry_relative != 'scripts/v6_entry.py' or entry_relative not in manifest:
        raise ValueError('only the reviewed V6 entry is supported')
    inputs = {}
    input_bytes = 0
    for name, record in cfg.get('inputs', {}).items():
        if not TOKEN.fullmatch(name):
            raise ValueError('unsafe logical input name')
        source = verified_record(record)
        inputs[name] = (source, record)
        input_bytes += source.stat().st_size
    ident_cfg = {k: v for k, v in cfg.items() if k not in ('label', 'run_id', 'retry_of',
        'cpu_limit_seconds', 'wall_limit_seconds', 'memory_mib', 'file_limit_mib', 'runner_cpu_reservation_seconds')}
    identity = canonical_hash(dict(config=ident_cfg, code_hash=code_hash,
        input_hashes={name: record['sha256'] for name, (unused, record) in inputs.items()},
        environment=environment))
    latest = latest_records(read_registry(REGISTRY))
    duplicates = [row for row in latest.values() if row.get('identity') == identity]
    if any(row['status'] == 'SUCCEEDED' for row in duplicates):
        return dict(status='DUPLICATE_REFUSED', identity=identity)
    if duplicates:
        retry_of = cfg.get('retry_of')
        if not any(row['run_id'] == retry_of and row['status'] != 'STARTED' and row['status'] != 'SUCCEEDED' for row in duplicates):
            raise RuntimeError('RECOVERY_REQUIRED: failed duplicate needs exact explicit retry_of')
    if cfg['run_id'] in latest:
        raise RuntimeError('run_id already exists; no automatic replay')
    pf = preflight(limits, input_bytes)
    raw = ROOT/'results/v6/raw'/cfg['run_id']
    raw.mkdir(parents=True, exist_ok=False)
    snapshot = raw/'source'
    snapshot.mkdir()
    with (raw/'config.json').open('xb') as handle:
        handle.write(cfg_bytes)
        handle.flush()
        os.fsync(handle.fileno())
    (raw/'config.json').chmod(0o444)
    durable_new(raw/'code_manifest.json', manifest)
    durable_new(raw/'environment_metadata.json', environment)
    for relative, checksum in manifest.items():
        copied_file(ROOT/relative, snapshot/relative, checksum)
    staged_inputs = {}
    for name, (source, record) in inputs.items():
        target = raw/'inputs'/name/source.name
        copied_file(source, target, record['sha256'])
        staged_inputs[name] = dict(path=str(target), sha256=record['sha256'],
                                  original_relative_path=record['path'])
    durable_new(raw/'inputs.json', staged_inputs)
    (raw/'inputs.json').chmod(0o444)
    if environment['cpu_environment_receipt'] is not None:
        receipt = environment['cpu_environment_receipt']
        copied_file(ROOT/receipt['path'], raw/'metadata/cpu_environment_receipt.json', receipt['sha256'])
    require_launch_time(limits['wall_seconds'])  # fresh after all heavy staging
    command = [str(python), str(snapshot/entry_relative), '--config', str(raw/'config.json'),
        '--output', str(raw/'result.json'), '--progress', str(raw/'progress.jsonl'), '--inputs', str(raw/'inputs.json')]
    record = dict(schema='v6-run-record-v1', phase='V6', run_id=cfg['run_id'], kind=cfg['kind'],
        operation=cfg['operation'], seed=cfg['seed'], identity=identity, config_hash=config_hash,
        config_file_sha256=hashlib.sha256(cfg_bytes).hexdigest(), code_hash=code_hash,
        training_configuration_id=configuration_id, input_hashes={k: r['sha256'] for k, r in staged_inputs.items()},
        status='STARTED', started_at_utc=utc(), raw_path=str(raw.relative_to(ROOT)), command=command,
        limits=limits, preflight=pf, environment_metadata=environment,
        reservation=dict(ordinary_evaluations=charges['ordinary_evaluations'],
            training_starts=charges['training_starts'], training_environment_steps=charges['training_environment_steps'],
            cpu_seconds=limits['cpu_seconds']+1, runner_cpu_seconds=limits['runner_cpu_seconds']),
        observed_counters={name: 0 for name in COUNTER_NAMES}, counts_complete=False,
        parent_administration_run_id=administration_id,
        resource_scope='reviewed single process and its threads, one affinity CPU; no experiment subprocesses allowed')
    append_record(record)  # fsynced reservation BEFORE Popen
    refresh_usage()
    progress = ProgressReader(raw/'progress.jsonl', cfg)
    proc = None
    popen_attempted = False
    waited_usage = None
    termination_status = 'LAUNCH_FAILED'
    forced_reason = None
    started_wall = time.monotonic()
    child_before = resource.getrusage(resource.RUSAGE_CHILDREN)
    def enforce():
        os.setsid()
        os.sched_setaffinity(0, {pf['selected_cpu']})
        resource.setrlimit(resource.RLIMIT_AS, (limits['memory_bytes'], limits['memory_bytes']))
        resource.setrlimit(resource.RLIMIT_CPU, (limits['cpu_seconds'], limits['cpu_seconds']))
        resource.setrlimit(resource.RLIMIT_FSIZE, (limits['file_bytes'], limits['file_bytes']))
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        expected = dict(RLIMIT_AS=[limits['memory_bytes']]*2,
            RLIMIT_CPU=[limits['cpu_seconds']]*2, RLIMIT_FSIZE=[limits['file_bytes']]*2,
            RLIMIT_CORE=[0, 0])
        actual = {name: list(resource.getrlimit(getattr(resource, name))) for name in expected}
        affinity = sorted(os.sched_getaffinity(0))
        if actual != expected or affinity != [pf['selected_cpu']]:
            raise RuntimeError('child affinity/rlimit readback mismatch before exec')
        durable_new(raw/'child_resource_attestation.json', dict(pid=os.getpid(),
            requested=expected, observed=actual, requested_affinity=[pf['selected_cpu']],
            observed_affinity=affinity, verified_before_exec=True,
            scope='child preexec before Python entry/lazy target imports'))
    env = os.environ.copy()
    for name in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
                 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS', 'BLIS_NUM_THREADS'):
        env[name] = '1'
    env.update(PYTHONPATH=str(snapshot), PYTHONHASHSEED='0', PYTHONDONTWRITEBYTECODE='1',
        PYTHONNOUSERSITE='1', CUDA_VISIBLE_DEVICES='', HIP_VISIBLE_DEVICES='',
        NVIDIA_VISIBLE_DEVICES='void', MPLBACKEND='Agg')
    try:
        with (raw/'stdout.log').open('xb') as stdout, (raw/'stderr.log').open('xb') as stderr:
            absolute_deadline = require_launch_time(limits['wall_seconds'])  # immediately before Popen
            popen_attempted = True
            proc = subprocess.Popen(command, cwd=snapshot, env=env, preexec_fn=enforce,
                                    stdout=stdout, stderr=stderr)
            record['pid'] = proc.pid
            record['process_group'] = proc.pid
            append_record(record)
            while True:
                pid, status, candidate_usage = os.wait4(proc.pid, os.WNOHANG)
                if pid:
                    waited_usage = candidate_usage
                    proc.returncode = os.waitstatus_to_exitcode(status)
                    termination_status = 'SUCCEEDED' if proc.returncode == 0 else 'FAILED'
                    break
                try:
                    progress.poll()
                except Exception as error:
                    forced_reason = 'progress/counter audit: '+type(error).__name__+': '+str(error)
                    os.killpg(proc.pid, signal.SIGKILL)
                    unused, status, waited_usage = os.wait4(proc.pid, 0)
                    proc.returncode = os.waitstatus_to_exitcode(status)
                    termination_status = 'BUDGET_CONTRACT_FAILED'
                    break
                if (time.monotonic()-started_wall > limits['wall_seconds']
                    or dt.datetime.now(dt.timezone.utc) >= absolute_deadline):
                    os.killpg(proc.pid, signal.SIGKILL)
                    unused, status, waited_usage = os.wait4(proc.pid, 0)
                    proc.returncode = os.waitstatus_to_exitcode(status)
                    termination_status = 'TIMEOUT'
                    break
                time.sleep(0.1)
    except BaseException as error:
        forced_reason = type(error).__name__+': '+str(error)
        termination_status = 'INTERRUPTED' if isinstance(error, (KeyboardInterrupt, SystemExit)) else 'LAUNCH_FAILED'
        if proc is not None and waited_usage is None:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            try:
                unused, status, waited_usage = os.wait4(proc.pid, 0)
                proc.returncode = os.waitstatus_to_exitcode(status)
            except (ChildProcessError, ProcessLookupError):
                pass
    record['termination_status'] = termination_status
    record['status'] = termination_status
    record['popen_attempted'] = popen_attempted
    if not popen_attempted:
        record['status'] = 'PRELAUNCH_ABORTED'
        record['prelaunch_cancelled'] = True
    record['returncode'] = None if proc is None else proc.returncode
    record['ended_at_utc'] = utc()
    record['failure_reason'] = forced_reason
    try:
        progress.poll()
    except Exception as error:
        record['status'] = 'INVALID_EVIDENCE'
        record['progress_audit_error'] = type(error).__name__+': '+str(error)
    record['observed_counters'] = dict(progress.counters)
    record['progress_sequence'] = progress.sequence
    record['progress_partial_tail_bytes'] = len(progress.pending)
    result_path = raw/'result.json'
    if result_path.exists():
        try:
            document = json.loads(result_path.read_text())
            contract = document['execution_contract']
            for name in COUNTER_NAMES:
                value = contract.get(name)
                if type(value) is int and value >= 0:
                    record['observed_counters'][name] = max(record['observed_counters'][name], value)
            final = audit_contract(cfg, contract, final=True,
                succeeded=termination_status == 'SUCCEEDED' and document.get('passed_execution') is True,
                previous=progress.counters)
            record['observed_counters'] = final
            record['execution_contract'] = contract
            if contract.get('config_sha256') != record['config_file_sha256']:
                raise ValueError('entry config-byte hash mismatch')
            if contract.get('inputs_manifest_sha256') != file_hash(raw/'inputs.json'):
                raise ValueError('entry immutable-input manifest hash mismatch')
            if contract.get('input_hashes') != record['input_hashes']:
                raise ValueError('entry input artifact hashes differ')
            record['counts_complete'] = True
            if termination_status == 'SUCCEEDED' and document.get('passed_execution') is not True:
                record['status'] = 'FAILED'
                record['failure_reason'] = 'entry exited0 without passed_execution'
        except Exception as error:
            record['status'] = 'INVALID_EVIDENCE'
            record['audit_error'] = type(error).__name__+': '+str(error)
    elif proc is None:
        # Popen/preexec/exec failure never entered the Python entry. The failed
        # attempt still retains ordinary/start reservations; no model replay.
        record['counts_complete'] = True
    else:
        record['status'] = 'UNRECONCILED_COUNTS' if cfg['kind'] == 'training' else 'INVALID_EVIDENCE'
        record['audit_error'] = 'missing final contract; progress is only a lower count; declared training max retained as UPPER RESERVATION'
    child_after = resource.getrusage(resource.RUSAGE_CHILDREN)
    cpu = None
    if waited_usage is not None:
        cpu = waited_usage.ru_utime+waited_usage.ru_stime
        measurement = 'wait4 whole target process, imports and threads included once'
    elif proc is None:
        cpu = (child_after.ru_utime+child_after.ru_stime-child_before.ru_utime-child_before.ru_stime)
        measurement = 'RUSAGE_CHILDREN delta for failed Popen/exec only; no other children launched by runner'
    else:
        measurement = 'unknown actual CPU; retain declared upper reservation, block recovery'
    record['resources'] = dict(cpu_seconds=cpu, wall_seconds=time.monotonic()-started_wall,
        peak_rss_bytes=None if waited_usage is None else waited_usage.ru_maxrss*1024,
        gpu_seconds=0, cpu_measurement=measurement)
    attestation = raw/'child_resource_attestation.json'
    if proc is not None:
        try:
            proof = json.loads(attestation.read_text())
            if (proof.get('pid') != proc.pid or proof.get('verified_before_exec') is not True
                or proof.get('requested') != proof.get('observed')
                or proof.get('observed_affinity') != [pf['selected_cpu']]):
                raise ValueError('invalid preexec resource readback')
            record['child_resource_attestation_sha256'] = file_hash(attestation)
        except Exception as error:
            record['status'] = 'INVALID_EVIDENCE'
            record['counts_complete'] = False
            record['resource_attestation_error'] = type(error).__name__+': '+str(error)
    try:
        record['snapshot_source_hashes_unchanged'] = snapshot_manifest_valid(snapshot, manifest)
        record['snapshot_inputs_unchanged'] = all(file_hash(Path(r['path'])) == r['sha256'] for r in staged_inputs.values())
        record['config_snapshot_unchanged'] = file_hash(raw/'config.json') == record['config_file_sha256']
    except Exception as error:
        record['snapshot_source_hashes_unchanged'] = False
        record['snapshot_inputs_unchanged'] = False
        record['config_snapshot_unchanged'] = False
        record['snapshot_audit_error'] = type(error).__name__+': '+str(error)
    try:
        record['root_source_hashes_unchanged'] = code_manifest(environment['requirements_lock']) == manifest
    except Exception as error:
        record['root_source_hashes_unchanged'] = False
        record['root_source_change_note'] = type(error).__name__+': '+str(error)
    record['root_source_scope'] = 'informative only; added/changed author files do not alter immutable executed snapshot'
    if not all(record[key] for key in ('snapshot_source_hashes_unchanged', 'snapshot_inputs_unchanged', 'config_snapshot_unchanged')):
        record['status'] = 'INVALID_EVIDENCE'
        record['counts_complete'] = False
        record['audit_error'] = 'immutable executed source/input/config snapshot changed'
    record['raw_hashes'] = {str(path.relative_to(raw)): file_hash(path) for path in raw.rglob('*')
                            if path.is_file() and not path.is_symlink()}
    record['resources']['disk_bytes_before_final_record'] = sum(path.stat().st_size for path in raw.rglob('*')
                                                               if path.is_file() and not path.is_symlink())
    record['runner_cpu_seconds'] = None
    record['runner_cpu_scope'] = 'allocated once to parent_administration_run_id; not a claim of zero parent CPU'
    durable_new(raw/'final_record.json', record)
    append_record(record)
    refresh_usage()
    return dict(run_id=record['run_id'], status=record['status'], raw_path=record['raw_path'],
                resources=record['resources'], observed_counters=record['observed_counters'])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('config')
    parser.add_argument('--inspect', action='store_true')
    args = parser.parse_args()
    # This branch is intentionally before any target/source snapshot writes.
    if platform.system() != 'Linux' or not hasattr(os, 'sched_setaffinity'):
        raise RuntimeError('WAITING_RESOURCE: Linux only; Mac fallback has not been admitted')
    lockdir = ROOT/'locks'
    lockdir.mkdir(exist_ok=True)
    with (lockdir/'registry.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        administration_start = time.process_time()
        guard = install_parent_cpu_guard()  # BEFORE config parsing, registry audit, hashing or staging
        admin_id = 'ADMIN-'+dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%S')+'-'+uuid.uuid4().hex[:8]
        administration = dict(schema='v6-run-record-v1', phase='V6', run_id=admin_id,
            kind='administration', operation='runner_preflight_and_parent', seed=None,
            identity=admin_id, config_hash=None, code_hash=None, training_configuration_id=None,
            status='STARTED', started_at_utc=utc(), parent_cpu_guard=guard,
            reservation=dict(ordinary_evaluations=0, training_starts=0, training_environment_steps=0,
                cpu_seconds=0, runner_cpu_seconds=PARENT_CPU_RESERVATION_SECONDS),
            resources=dict(cpu_seconds=0, scope='no target CPU allocated to this administration record'),
            runner_cpu_seconds=None, observed_counters={name: 0 for name in COUNTER_NAMES},
            counts_complete=True, pid=os.getpid(), host=platform.node())
        administration_registered = False
        try:
            administration['parent_budget_admission'] = admit_parent_cpu(Path(args.config).resolve(), args.inspect)
            append_record(administration)
            administration_registered = True
            result = run_locked(Path(args.config).resolve(), inspect=args.inspect,
                                administration_id=admin_id, parent_guard=guard)
            administration['status'] = 'ADMINISTRATION_COMPLETE'
        except BaseException as error:
            administration['status'] = 'ADMINISTRATION_FAILED'
            administration['failure_reason'] = type(error).__name__+': '+str(error)
            result = dict(status='REFUSED_OR_FAILED', reason=administration['failure_reason'])
        finally:
            if not administration_registered:
                administration['reservation']['runner_cpu_seconds'] = 0
                administration['administration_scope'] = 'bounded admission refusal only; no parent7204 STARTED reservation or scientific attempt'
            # Publication has its OWN <=2-second hard allowance plus1 second
            # of conservative CPU-limit rounding margin (<3 seconds total).
            # is retained as a reservation, never labelled measured zero.
            current_cpu = time.process_time()
            unused_soft, current_hard = resource.getrlimit(resource.RLIMIT_CPU)
            publication_hard = min(current_hard, math.ceil(current_cpu)+1)
            resource.setrlimit(resource.RLIMIT_CPU, (publication_hard, publication_hard))
            administration['runner_cpu_seconds'] = current_cpu-administration_start
            administration['runner_cpu_tail_upper_seconds'] = max(0, publication_hard-current_cpu)+1
            administration['ended_at_utc'] = utc()
            administration['runner_cpu_scope'] = 'measured process_time from main locked scope through child/audit; separately bounded publication tail'
            receipt_dir = ROOT/'experiments/v6/administration'
            receipt_dir.mkdir(parents=True, exist_ok=True)
            durable_new(receipt_dir/(admin_id+'.json'), administration)
            append_record(administration)
            published_usage = refresh_usage()
            if result.get('status') == 'INSPECT_ONLY':
                result['usage'] = published_usage
    print(json.dumps(result, sort_keys=True, allow_nan=False))
    return 0 if result['status'] in ('SUCCEEDED', 'DUPLICATE_REFUSED', 'INSPECT_ONLY') else 1


if __name__ == '__main__':
    signal.signal(signal.SIGTERM, lambda unused_signal, unused_frame: (_ for _ in ()).throw(KeyboardInterrupt()))
    raise SystemExit(main())
