"""No child processes, no external access. Synthetic resource harness probes only."""
import argparse,json,time,os,resource
p=argparse.ArgumentParser();p.add_argument('--config');p.add_argument('--output');a=p.parse_args()
c=json.load(open(a.config));mode=c['mode']
if mode=='fail':raise RuntimeError('intentional infrastructure failure')
if mode=='timeout':time.sleep(2)
if mode=='memory':
 try:
  x=bytearray(256*1024**2)
 except MemoryError: pass
 else:raise AssertionError('address-space limit did not reject allocation')
if mode=='cpu':
 while True: pass
json.dump({'mode':mode,'affinity':sorted(os.sched_getaffinity(0)),
 'threads':len(os.listdir('/proc/self/task')),'as_limit':resource.getrlimit(resource.RLIMIT_AS),
 'cpu_limit':resource.getrlimit(resource.RLIMIT_CPU),'omp':os.environ.get('OMP_NUM_THREADS'),
 'gpu':os.environ.get('CUDA_VISIBLE_DEVICES'),'conclusion':'infrastructure only; no scientific performance evidence'},open(a.output,'w'),indent=2)
