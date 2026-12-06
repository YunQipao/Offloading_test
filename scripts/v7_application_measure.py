"""Unexecuted proposal: one synthetic RGB8->GRAY8 NumPy microbenchmark.

Not OpenCV bit-exact; not mobile performance, Linux quota or network evidence.
Resource/affinity limits MUST be applied by separately reviewed outer runner.
"""
import os
# Only this future benchmark process; no system/global setting is modified.
for _name in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[_name]='1'
import hashlib
import json
import math
import statistics
import sys
import time
from pathlib import Path
import numpy as np

KERNEL='((77*R+150*G+29*B)>>8).astype(uint8); channels uint32; v1'

def gray(rgb):
    # uint32 avoids overflow: maximum accumulator 256*255 = 65280.
    # Conversion/allocation are part of this implementation's measured kernel.
    x=rgb.astype(np.uint32)
    return ((77*x[:,:,0]+150*x[:,:,1]+29*x[:,:,2])>>8).astype(np.uint8)

def digest(array):
    return hashlib.sha256(array.tobytes(order='C')).hexdigest()

def percentile_nearest_rank(values,p):
    return sorted(values)[max(0,math.ceil(p*len(values))-1)]

def main():
    spec=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=False)
    assert spec['run_id']=='V7_RGB_GRAY_CPU_1'
    assert spec['operations']==100 and spec['warmup_operations']==1
    rng=np.random.default_rng(spec['seed'])
    rgb=rng.integers(0,256,size=(480,640,3),dtype=np.uint8)
    # Five hand-computable anchors are part of the disclosed synthetic input.
    anchors=[([0,0,0],0),([255,255,255],255),([255,0,0],76),([0,255,0],149),([0,0,255],28)]
    for index,(pixel,_) in enumerate(anchors):rgb[0,index,:]=pixel
    assert rgb.nbytes==921600 and rgb.flags['C_CONTIGUOUS']
    expected=gray(rgb)  # sole warmup operation, counted explicitly
    assert expected.dtype==np.uint8 and expected.shape==(480,640) and expected.nbytes==307200
    for index,(_,value) in enumerate(anchors):assert int(expected[0,index])==value
    reference_hash=digest(expected)
    records=[]
    # Imports, generation, warmup, hash checks and writing are separately outside
    # per-operation kernel timings; full target CPU/wall remain outer receipt.
    for op in range(100):
        wall0=time.perf_counter_ns();cpu0=time.process_time_ns()
        result=gray(rgb)
        cpu_ns=time.process_time_ns()-cpu0;wall_ns=time.perf_counter_ns()-wall0
        output_hash=digest(result)
        record={'operation_index':op,'wall_ns':wall_ns,'cpu_ns':cpu_ns,
                'shape':list(result.shape),'dtype':str(result.dtype),'output_sha256':output_hash}
        records.append(record)
        # Append results durably, retaining earlier timings if a later assertion fails.
        with (out/'operations.jsonl').open('a') as f:
            f.write(json.dumps(record)+'\n');f.flush();os.fsync(f.fileno())
        assert result.shape==(480,640) and result.dtype==np.uint8 and output_hash==reference_hash
    wall=[r['wall_ns'] for r in records];cpu=[r['cpu_ns'] for r in records]
    def summary(x):
        return {'mean_ns':statistics.mean(x),'median_ns':statistics.median(x),
                'p95_nearest_rank_ns':percentile_nearest_rank(x,.95),'total_ns':sum(x),
                'minimum_ns':min(x),'maximum_ns':max(x)}
    receipt={'status':'PASS','purpose':'one NumPy application kernel reference microbenchmark only',
        'input_seed':spec['seed'],'input_shape':[480,640,3],'input_dtype':'uint8',
        'input_bytes':921600,'output_bytes':307200,'input_sha256':digest(rgb),
        'output_sha256':reference_hash,'kernel':KERNEL,'numpy_version':np.__version__,
        'warmup_operations':1,'timed_operations':100,'total_kernel_operations':101,
        'ordinary_evaluations':1,'independent_environment_replicates':1,
        'wall_kernel_summary':summary(wall),'cpu_kernel_summary':summary(cpu),
        'clock_metadata':{'wall':vars(time.get_clock_info('perf_counter')),'cpu':vars(time.get_clock_info('process_time'))},
        'timing_scope':'gray() allocations, uint32 conversion, arithmetic, uint8 conversion; no hashes/fsync/imports/generation; clock-call overhead retained',
        'implementation_limitations':['NumPy vectorized allocation-based implementation','not OpenCV bit-exact','one reference host, not mobile hardware','no quota/cgroup or radio calibration','no mapping observed seconds to mobile CPU cycles','not 100 independent workloads'],
        'thread_environment':{k:os.environ[k] for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS')}}
    (out/'result.json').write_text(json.dumps(receipt,indent=2)+'\n')
if __name__=='__main__':main()
