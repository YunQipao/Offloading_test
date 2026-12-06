"""Read-only project-owned training telemetry. No imports from project/model.

Not an execution permit; never modifies a process, source, raw data or ledger.
Only reader selfCPU is administration. Target /proc CPU is an in-flight sample,
never added to settled wait4 CPU. No model/physics/training evaluation occurs.
"""
import argparse,json,os,resource,time
from pathlib import Path
start=time.perf_counter()
a=argparse.ArgumentParser();a.add_argument('--run',required=True,choices=['V7_D_C3_TO100_SEED1','V7_D_C3_TO120_SEED1','V7_D_C3_TO200_SEED1','V7_D_C3_TO240_SEED1']);a.add_argument('--pid',type=int);a.add_argument('--parent',type=int);s=a.parse_args()
root=Path(__file__).resolve().parents[2];d=root/'results/v7/raw'/s.run
raw=(d/'target/progress.jsonl').read_text();lines=raw.splitlines();partial=not raw.endswith('\n');lines=lines[:-1] if partial else lines
rows=[json.loads(x) for x in lines];done=[r for r in rows if r['event']=='episode_complete'];r=done[-1] if done else None
receipt=json.loads((d/'receipt.json').read_text()) if (d/'receipt.json').exists() else None
out={'run_id':s.run,'receipt_status':receipt.get('status') if receipt else None,'last_event':rows[-1]['event'],'partial_unterminated_progress_line':partial}
if r:
 c=r['counters'];out.update(completed=r['completed'],model_training_advances=c['public_advances'],actor_updates=c['ppo_actor_updates'],critic_updates=c['critic_updates'],BC_updates=c['bc_actor_updates'],no_effective_choice_macros=c['macro_invocations']-c['actor_valid_transitions'],last_clean_partial_target_cpu_seconds=r['local_partial_cpu_seconds'])
out['target_sample']=None
if not receipt and s.pid and s.parent:
 p=Path('/proc')/str(s.pid)
 try:
  fields=(p/'stat').read_text().rsplit(')',1)[1].split()
  own=int(fields[1])==s.parent and (p/'cwd').resolve()==root and s.run.encode() in (p/'cmdline').read_bytes().split(b'\0')
  if own:
   st={x.split(':',1)[0]:x.split(':',1)[1].strip() for x in (p/'status').read_text().splitlines() if ':' in x}
   out['target_sample']={'pid':s.pid,'parent':s.parent,'cpu_seconds':(int(fields[11])+int(fields[12]))/os.sysconf('SC_CLK_TCK'),'rss_kib':int(st['VmRSS'].split()[0]),'peak_rss_so_far_kib':int(st['VmHWM'].split()[0]),'threads':int(st['Threads']),'scope':'own-project PID/parent/cwd/run-argv checked; in-flight OS sample, not finalwait4'}
  else:out['process_identity']='NOT_MATCHED_NO_TARGET_SAMPLE'
 except (FileNotFoundError,ProcessLookupError):out['process_identity']='ABSENT_OR_EXIT_RACE_NO_FAILURE_INFERENCE'
ru=resource.getrusage(resource.RUSAGE_SELF)
out.update(reader_measured_cpu_seconds=ru.ru_utime+ru.ru_stime,reader_wall_afterimports_seconds=time.perf_counter()-start,reader_peak_rss_kib=ru.ru_maxrss,reader_scope='self rusage throughpreprint includesstartup/imports; serialization/exit/SSH/tool/provider excluded, no children or targetCPU recounted')
print(json.dumps(out,sort_keys=True))
