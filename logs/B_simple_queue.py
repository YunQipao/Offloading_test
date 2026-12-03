from pathlib import Path
import subprocess,json,os,sys,datetime
p=Path('/luot/luotao/Offloading_TMC_Research')
configs=['configs/recovery_b_simple/R2-D1-expected_remaining_cpu_srpt.json', 'configs/recovery_b_simple/R2-D1-expected_remaining_total_work.json', 'configs/recovery_b_simple/R2-D2-expected_remaining_cpu_srpt.json', 'configs/recovery_b_simple/R2-D2-expected_remaining_total_work.json', 'configs/recovery_b_simple/R2-N0-expected_remaining_cpu_srpt.json', 'configs/recovery_b_simple/R2-N0-expected_remaining_total_work.json']
log=p/'logs/B_simple_queue.log'
with log.open('a') as out:
 out.write(json.dumps({'queue_pid':os.getpid(),'configs':configs,'started':datetime.datetime.now(datetime.timezone.utc).isoformat()})+'\n');out.flush();os.fsync(out.fileno())
 for cfg in configs:
  result=subprocess.run([str(p/'.venv/bin/python'),str(p/'scripts/run_experiment.py'),str(p/cfg)],cwd=p,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
  out.write(cfg+'\n'+result.stdout);out.flush();os.fsync(out.fileno());print(result.stdout,flush=True)
  if result.returncode:sys.exit(result.returncode)
