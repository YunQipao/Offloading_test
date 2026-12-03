from pathlib import Path
import subprocess,json,os,sys,datetime
p=Path('/luot/luotao/Offloading_TMC_Research')
configs=['configs/recovery_online/A_E2_H1-G.json', 'configs/recovery_online/A_E2_H1-I.json', 'configs/recovery_online/A_E2_H1-P.json', 'configs/recovery_online/A_E2_H1-S.json', 'configs/recovery_online/A_E2_H2-G.json', 'configs/recovery_online/A_E2_H2-I.json', 'configs/recovery_online/A_E2_H2-P.json', 'configs/recovery_online/A_E2_H2-S.json']
log=p/'logs/online_H_queue.log'
with log.open('a') as out:
 out.write(json.dumps({'queue_pid':os.getpid(),'configs':configs,'started':datetime.datetime.now(datetime.timezone.utc).isoformat()})+'\n');out.flush();os.fsync(out.fileno())
 for cfg in configs:
  result=subprocess.run([str(p/'.venv/bin/python'),str(p/'scripts/run_experiment.py'),str(p/cfg)],cwd=p,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
  out.write(cfg+'\n'+result.stdout);out.flush();os.fsync(out.fileno());print(result.stdout,flush=True)
  if result.returncode:sys.exit(result.returncode)
