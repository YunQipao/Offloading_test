import pathlib,json,hashlib,fcntl,os,datetime,resource
r=pathlib.Path('/luot/luotao/Offloading_TMC_Research');p=r/'TRAINING_BUDGET_V7.json';lock=(r/'experiments/v7/COST_RUNNER.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
b=json.loads(p.read_text());u=b['usage'];assert not u['active_run_ids'] and not u.get('blocking_records') and b['execution']['hold'] and not b['execution']['run_approvals'];assert u['ordinary_evaluations']==368 and u['training_starts']==11 and u['training_configurations']==5
assert b['confirmation_reserve']=={'ordinary_evaluations':180,'cpu_seconds':43200,'training_environment_steps':750000}
for q,h in b['legacy_hashes'].items():assert hashlib.sha256((r/q).read_bytes()).hexdigest()==h
assert datetime.datetime.now(datetime.timezone.utc)<datetime.datetime.fromisoformat(b['deadline_utc'])
measured=sum(u[k] for k in ('measured_experiment_cpu_seconds','measured_runner_cpu_seconds','measured_administration_cpu_seconds'))
assert measured+u['cpu_reserved_seconds']+82*360<=b['limits']['cpu_seconds']-43200
assert u['learning_related_environment_steps']+u['learning_steps_reserved']+405000<=b['limits']['training_environment_steps']-750000
receipt={'decision':'ROOT_PROSPECTIVE_RESERVE_REALLOCATION_ONLY_NO_EXECUTION','at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'ordinary_before':180,'ordinary_after':150,'cpu_unchanged':43200,'steps_unchanged':750000,'used_ordinary':368,'remaining_development_maximum':82,'ledger':'C audit1+main67+extra Ccandidate1+optional boundary12+optional concrete fixture1; optional scopes not launch permissions','authority':'V7 user floor150; frozen clock tradeoff A/B review + actual artifact/ZERO verification + current resource review','old_budget_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'execution_hold_unchanged':True}
b['confirmation_reserve']['ordinary_evaluations']=150
cpu=resource.getrusage(resource.RUSAGE_SELF);part=cpu.ru_utime+cpu.ru_stime
u['measured_administration_cpu_seconds']+=part;b['administration'].append({'id':'V7_ROOT_RESERVE150_RELEASE_SELF','measured_partial_cpu_seconds':part,'scope':'self throughprewrite; finalserialization/exit/SSH unmetered','ordinary_evaluations':0,'training_starts':0})
q=p.with_suffix('.reserve150.tmp')
with q.open('x') as f:json.dump(b,f,indent=2,sort_keys=True);f.write('\n');f.flush();os.fsync(f.fileno())
os.replace(q,p);fd=os.open(p.parent,os.O_RDONLY);os.fsync(fd);os.close(fd)
receipt['partial_own_cpu_seconds']=part
with (r/'logs/v7/reserve150_root_decision.json').open('x') as f:json.dump(receipt,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps(receipt))
