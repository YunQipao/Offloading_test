"""Unexecuted NEW batch CPU protocol. Preserve prior 100-operation raw record.

Same NumPy kernel/input/seed/anchors; 1000 contiguous calls, ONE ordinary unit.
No claim of 1000 independent tasks/environments or precise mobile cycle counts.
"""
import os
for _name in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[_name]='1'
import hashlib
import json
import resource
import sys
import time
from pathlib import Path
import numpy as np

def gray(rgb):
    x=rgb.astype(np.uint32)
    return ((77*x[:,:,0]+150*x[:,:,1]+29*x[:,:,2])>>8).astype(np.uint8)

def digest(x):return hashlib.sha256(x.tobytes(order='C')).hexdigest()

def main():
    if not __debug__:raise RuntimeError("Python optimization forbidden")
    if not __debug__:raise RuntimeError('Python optimization forbidden')
    spec=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=False)
    assert spec['run_id']=='V7_RGB_GRAY_BATCH_1' and spec['seed']==710003
    assert spec['warmup_operations']==1 and spec['batch_operations']==1000
    rng=np.random.default_rng(spec['seed']);rgb=rng.integers(0,256,size=(480,640,3),dtype=np.uint8)
    anchors=[([0,0,0],0),([255,255,255],255),([255,0,0],76),([0,255,0],149),([0,0,255],28)]
    for index,(pixel,_) in enumerate(anchors):rgb[0,index,:]=pixel
    expected=gray(rgb)
    assert rgb.nbytes==921600 and expected.nbytes==307200 and expected.shape==(480,640)
    for index,(_,value) in enumerate(anchors):assert int(expected[0,index])==value
    input_hash=digest(rgb);reference_hash=digest(expected)
    u0=resource.getrusage(resource.RUSAGE_SELF);c0=time.process_time_ns();w0=time.perf_counter_ns()
    for _ in range(1000):result=gray(rgb)
    batch_wall_ns=time.perf_counter_ns()-w0;batch_cpu_ns=time.process_time_ns()-c0;u1=resource.getrusage(resource.RUSAGE_SELF)
    # No hash, logging, individual clock or validation inside the measured loop.
    batch_user_s=u1.ru_utime-u0.ru_utime;batch_system_s=u1.ru_stime-u0.ru_stime
    assert result.dtype==np.uint8 and result.shape==(480,640) and digest(result)==reference_hash
    receipt={'status':'PASS','protocol':'new contiguous batch, previous short per-call protocol preserved',
        'seed':710003,'input_bytes':921600,'output_bytes':307200,'input_sha256':input_hash,'output_sha256':reference_hash,
        'numpy_version':np.__version__,'warmup_operations':1,'batch_operations':1000,'total_kernel_operations':1001,
        'ordinary_evaluations':1,'independent_environment_replicates':1,'training_steps':0,
        'batch_wall_ns':batch_wall_ns,'batch_process_cpu_ns':batch_cpu_ns,
        'batch_rusage_user_seconds':batch_user_s,'batch_rusage_system_seconds':batch_system_s,
        'batch_rusage_cpu_seconds':batch_user_s+batch_system_s,
        'mean_wall_ns_per_operation':batch_wall_ns/1000,'mean_process_cpu_ns_per_operation':batch_cpu_ns/1000,
        'mean_rusage_cpu_ns_per_operation':(batch_user_s+batch_system_s)*1e9/1000,
        'clock_metadata':{'wall':vars(time.get_clock_info('perf_counter')),'cpu':vars(time.get_clock_info('process_time'))},
        'limitations':['batch ratio mean only, no per-task CPU distribution or P95','clock brackets include timer/loop overhead and differ slightly across counters','short CPU zero values are resolution artifacts, not zero work','full process cost from outer wait4, do not add self rusage twice','single reference host, not phone/cgroup/network/cycle calibration','does not change frozen S/L rates or evaluation criteria']}
    with (out/'result.json').open('x') as f:
        json.dump(receipt,f,indent=2,allow_nan=False);f.write('\n');f.flush();os.fsync(f.fileno())
if __name__=='__main__':main()
