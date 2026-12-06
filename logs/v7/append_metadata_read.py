"""Persist a readonly metadata poll; never count sampled target CPU twice."""
import datetime,json,os,pathlib,resource,sys
r=json.loads(sys.argv[1]);r['poll_id']='V7_MONITOR_'+datetime.datetime.now(datetime.timezone.utc).isoformat()
u=resource.getrusage(resource.RUSAGE_SELF);r['local_logger_measured_cpu_preappend_seconds']=u.ru_utime+u.ru_stime
p=pathlib.Path(__file__).resolve().with_name('training_monitor_reads.jsonl')
with p.open('a') as f:f.write(json.dumps(r,sort_keys=True,allow_nan=False)+'\n');f.flush();os.fsync(f.fileno())
print(json.dumps({k:r.get(k) for k in ('poll_id','run_id','receipt_status','completed','actor_updates','reader_measured_cpu_seconds','local_logger_measured_cpu_preappend_seconds')}))
