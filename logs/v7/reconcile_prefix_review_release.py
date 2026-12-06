"""Root-only administrative ledger reconciliation; stdin supplies pending records."""
import argparse, datetime, fcntl, hashlib, json, os, pathlib, resource, sys
a=argparse.ArgumentParser();a.add_argument("--boundary",type=int,choices=(120,200,240),required=True);stage=str(a.parse_args().boundary)+"_reviews"
if not __debug__ or sys.platform!="linux":raise RuntimeError("nonoptimized Linux required")
root=pathlib.Path('/luot/luotao/Offloading_TMC_Research')
pending=json.load(sys.stdin)
lock=(root/'experiments/v7/COST_RUNNER.lock').open('a')
fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
p=root/'TRAINING_BUDGET_V7.json';old=p.read_bytes();b=json.loads(old);u=b['usage']
assert not (root/f'logs/v7/after{stage}_admin_reconciliation.json').exists()
assert not u['active_run_ids'] and not u.get('blocking_records')
for n,h in b['legacy_hashes'].items(): assert hashlib.sha256((root/n).read_bytes()).hexdigest()==h
assert b['confirmation_reserve']['ordinary_evaluations']==180
seen={r['id'] for r in b['administration']};added=[];capacity=[]
for r in pending['entries']:
 if r['id'] in seen:continue
 assert r['cpu_seconds']>=0
 entry=dict(r,measured_partial_cpu_seconds=r['cpu_seconds'],ordinary_evaluations=0,training_starts=0)
 b['administration'].append(entry);u['measured_administration_cpu_seconds']+=r['cpu_seconds'];seen.add(r['id']);added.append(r['id'])
for r in pending['unmeasured_capacity_records']:
 if r['id'] in seen:continue
 assert r['measured_cpu_seconds'] is None
 b['administration'].append(r);u['cpu_reserved_seconds']+=r['capacity_reserved_seconds']
 u['administration_failure_reservations'].append(dict(id=r['id'],seconds=r['capacity_reserved_seconds'],measurement='UNMEASURED_CAPACITY_NOT_ACTUAL'))
 seen.add(r['id']);capacity.append(r['id'])
own=resource.getrusage(resource.RUSAGE_SELF);cpu=own.ru_utime+own.ru_stime
admin_id=f'V7_AFTER{stage}_RECONCILIATION_SELF_PARTIAL'
assert admin_id not in seen
b['administration'].append(dict(id=admin_id,measured_partial_cpu_seconds=cpu,scope='selfrusage through prewrite; final serialization/write/exit/SSH unmetered',ordinary_evaluations=0,training_starts=0))
u['measured_administration_cpu_seconds']+=cpu
new=(json.dumps(b,sort_keys=True,indent=2)+'\n').encode();tmp=p.with_suffix('.reconcile.tmp')
with tmp.open('xb') as f:f.write(new);f.flush();os.fsync(f.fileno())
os.replace(tmp,p)
fd=os.open(p.parent,os.O_RDONLY)
try:os.fsync(fd)
finally:os.close(fd)
receipt=dict(id=f'V7_AFTER{stage}_ADMIN_RECONCILIATION',at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),before_sha256=hashlib.sha256(old).hexdigest(),after_sha256=hashlib.sha256(new).hexdigest(),added_ids=added,capacity_added_ids=capacity,usage=u,partial_own_cpu_seconds=cpu,no_target_cpu_doublecharge=True)
out=root/f'logs/v7/after{stage}_admin_reconciliation.json'
with out.open('x') as f:json.dump(receipt,f,sort_keys=True,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({k:receipt[k] for k in ('id','after_sha256','partial_own_cpu_seconds','capacity_added_ids')}))
