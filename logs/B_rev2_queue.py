from pathlib import Path
import subprocess,json,os,sys,datetime
p=Path('/luot/luotao/Offloading_TMC_Research')
configs=['configs/recovery_b_rev2/R2-D1-causal_reference.json', 'configs/recovery_b_rev2/R2-D1-causal_two_step.json', 'configs/recovery_b_rev2/R2-D1-criticality_recovery.json', 'configs/recovery_b_rev2/R2-D1-last_block_first.json', 'configs/recovery_b_rev2/R2-D2-causal_reference.json', 'configs/recovery_b_rev2/R2-D2-causal_two_step.json', 'configs/recovery_b_rev2/R2-D2-criticality_recovery.json', 'configs/recovery_b_rev2/R2-D2-last_block_first.json', 'configs/recovery_b_rev2/R2-N0-causal_reference.json', 'configs/recovery_b_rev2/R2-N0-causal_two_step.json', 'configs/recovery_b_rev2/R2-N0-criticality_recovery.json', 'configs/recovery_b_rev2/R2-N0-last_block_first.json']
log=p/'logs/B_rev2_queue.log'
with log.open('a') as out:
 out.write(json.dumps({'queue_pid':os.getpid(),'configs':configs,'started':datetime.datetime.now(datetime.timezone.utc).isoformat()})+'\n');out.flush();os.fsync(out.fileno())
 for cfg in configs:
  result=subprocess.run([str(p/'.venv/bin/python'),str(p/'scripts/run_experiment.py'),str(p/cfg)],cwd=p,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
  out.write(cfg+'\n'+result.stdout);out.flush();os.fsync(out.fileno());print(result.stdout,flush=True)
  if result.returncode:sys.exit(result.returncode)
