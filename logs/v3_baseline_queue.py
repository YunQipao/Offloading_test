from pathlib import Path
import subprocess,json,os,sys,datetime
p=Path('/luot/luotao/Offloading_TMC_Research')
configs=['configs/v3_mature_baselines/C1-DENSE-1-calendar_individual_completion.json', 'configs/v3_mature_baselines/C1-DENSE-1-queue_expected_sum_lists.json', 'configs/v3_mature_baselines/C2-DENSE-2-calendar_individual_completion.json', 'configs/v3_mature_baselines/C2-DENSE-2-queue_expected_sum_lists.json', 'configs/v3_mature_baselines/C3-GAP-1-calendar_individual_completion.json', 'configs/v3_mature_baselines/C3-GAP-1-queue_expected_sum_lists.json', 'configs/v3_mature_baselines/C4-NOLOSS-calendar_individual_completion.json', 'configs/v3_mature_baselines/C4-NOLOSS-queue_expected_sum_lists.json']
log=p/'logs/v3_baseline_queue.log'
with log.open('a') as out:
 out.write(json.dumps({'queue_pid':os.getpid(),'configs':configs,'started':datetime.datetime.now(datetime.timezone.utc).isoformat()})+'\n');out.flush();os.fsync(out.fileno())
 for cfg in configs:
  result=subprocess.run([str(p/'.venv/bin/python'),str(p/'scripts/run_experiment.py'),str(p/cfg)],cwd=p,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
  out.write(cfg+'\n'+result.stdout);out.flush();os.fsync(out.fileno());print(result.stdout,flush=True)
  if result.returncode:sys.exit(result.returncode)
