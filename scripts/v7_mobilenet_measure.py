"""Source proposal only. One synthetic JPEG album classification CPU case.

Warm task: decode + official V2 preprocess + forward + softmax + 4000B encode.
Encoding occurs before release; no claims of deployment data or mobile speed.
Outer reviewed runner enforces actual CPU/memory/wall and all-process accounting.
"""
import os
for _key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[_key]='1'
os.environ['CUDA_VISIBLE_DEVICES']=''
import hashlib
import io
import json
import math
import platform
import resource
import statistics
import sys
import time
from pathlib import Path
import numpy as np
import torch
import torchvision
from PIL import Image, __version__ as pillow_version
from torchvision.models import mobilenet_v2, MobileNet_V2_Weights

WEIGHT_SHA='7ebf99e03e254b273379b23edca7ec0da9f48273b23a332b93c1c99d49e86e8f'
CASES=('smooth','mixed','noise')

def sha(data):return hashlib.sha256(data).hexdigest()

def durable_json(path,value):
    with path.open('w') as f:
        json.dump(value,f,indent=2,allow_nan=False);f.write('\n');f.flush();os.fsync(f.fileno())

def summary(values):
    s=sorted(values)
    return {'count':len(s),'mean_ns':statistics.mean(s),'median_ns':statistics.median(s),
            'p95_nearest_rank_ns':s[math.ceil(.95*len(s))-1],'min_ns':s[0],'max_ns':s[-1],'sum_ns':sum(s)}

def make_rgb(case,seed):
    rng=np.random.default_rng(seed)
    y,x=np.indices((480,640),dtype=np.uint32)
    smooth=np.stack(((x*255//639),(y*255//479),((x+y)*255//1118)),axis=2).astype(np.uint8)
    if case=='smooth':return smooth
    noise=rng.integers(0,256,size=(480,640,3),dtype=np.uint8)
    if case=='noise':return noise
    # Fixed spatial mixture; not a photo or a learned data distribution.
    smooth[:,320:,:]=noise[:,320:,:]
    return smooth

def main():
    if not __debug__:raise RuntimeError("Python optimization forbidden")
    spec_path=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=False)
    spec=json.loads(spec_path.read_text());case=spec['case']
    assert case in CASES and spec['run_id']=='V7_MOBILENET_CPU_'+case.upper()+'_1'
    assert spec['warmup_operations']==1 and spec['timed_operations']==20 and spec['batch_operations']==50
    assert torch.__version__.split('+')[0]=='2.7.1' and torchvision.__version__.split('+')[0]=='0.22.1'
    assert not torch.cuda.is_available() and torch.version.cuda is None
    torch.set_num_threads(1);torch.set_num_interop_threads(1)
    assert torch.get_num_threads()==1 and torch.get_num_interop_threads()==1
    root=Path.cwd().resolve();weights=(root/spec['weight_path']).resolve()
    assert weights.is_relative_to(root/'data/v7/app_assets') and weights.is_file()
    blob=weights.read_bytes();assert sha(blob)==WEIGHT_SHA
    # No implicit HTTP: builder has weights=None; named enum supplies transforms
    # metadata only; serialized local state uses torch weights_only safety path.
    cold_wall=time.perf_counter_ns();cold_cpu=time.process_time_ns()
    torch.manual_seed(spec['seed'])
    model=mobilenet_v2(weights=None).to('cpu')
    state=torch.load(io.BytesIO(blob),map_location='cpu',weights_only=True)
    model.load_state_dict(state,strict=True);model.eval()
    preprocess=MobileNet_V2_Weights.IMAGENET1K_V2.transforms()
    initialization={'wall_ns':time.perf_counter_ns()-cold_wall,'cpu_ns':time.process_time_ns()-cold_cpu}
    del state,blob
    rgb=make_rgb(case,spec['seed']);assert rgb.shape==(480,640,3) and rgb.dtype==np.uint8
    preencode_wall=time.perf_counter_ns();preencode_cpu=time.process_time_ns()
    buf=io.BytesIO();Image.fromarray(rgb,'RGB').save(buf,format='JPEG',quality=85,subsampling=2,progressive=False,optimize=False)
    encoded=buf.getvalue()
    encoding={'wall_ns':time.perf_counter_ns()-preencode_wall,'cpu_ns':time.process_time_ns()-preencode_cpu}
    (out/'input.jpg').write_bytes(encoded)
    durable_json(out/'setup.json',{'run_id':spec['run_id'],'case':case,'seed':spec['seed'],
        'weight_sha256':WEIGHT_SHA,'weight_enum':'MobileNet_V2_Weights.IMAGENET1K_V2',
        'torch':torch.__version__,'torchvision':torchvision.__version__,'pillow':pillow_version,'numpy':np.__version__,
        'cpu_platform':platform.platform(),'torch_cpu_threads':torch.get_num_threads(),
        'input_wire_bytes':len(encoded),'input_sha256':sha(encoded),'rgb_sha256':sha(rgb.tobytes()),
        'jpeg':{'quality':85,'subsampling':2,'progressive':False,'optimize':False},
        'cold_initialization_excluding_imports_and_weight_read_hash':initialization,
        'pre_release_jpeg_encoding':encoding,'all_source_images':'synthetic smooth/mixed/noise, not natural photo distribution'})
    def task():
        # timers retain their own invocation overhead, no subtractive correction
        begin_wall=time.perf_counter_ns();begin_cpu=time.process_time_ns();segments={}
        def segment(name,fn):
            w=time.perf_counter_ns();c=time.process_time_ns();value=fn()
            segments[name]={'wall_ns':time.perf_counter_ns()-w,'cpu_ns':time.process_time_ns()-c}
            return value
        def decode():
            with Image.open(io.BytesIO(encoded)) as im:
                im.load();return im.convert('RGB')
        im=segment('decode',decode)
        tensor=segment('preprocess',lambda:preprocess(im).unsqueeze(0))
        assert tuple(tensor.shape)==(1,3,224,224) and tensor.device.type=='cpu' and tensor.dtype==torch.float32
        logits=segment('forward',lambda:model(tensor))
        probabilities=segment('softmax',lambda:torch.softmax(logits,dim=1))
        wire=segment('serialize',lambda:probabilities[0].detach().contiguous().numpy().astype('<f4',copy=False).tobytes(order='C'))
        total={'wall_ns':time.perf_counter_ns()-begin_wall,'cpu_ns':time.process_time_ns()-begin_cpu}
        # Checks and hash below are not silently included in task inference cost.
        assert tuple(logits.shape)==(1,1000) and len(wire)==4000
        values=np.frombuffer(wire,dtype='<f4')
        assert np.isfinite(values).all() and (values>=0).all()
        probsum=float(values.astype(np.float64).sum());assert abs(probsum-1)<1e-5
        return {'segments':segments,'end_to_end':total,'output_wire_bytes':4000,'output_sha256':sha(wire),
                'probability_sum':probsum,'top1_class_id':int(values.argmax()),
                'preprocessed_shape':[1,3,224,224],'classification_accuracy_evaluated':False}
    def uninstrumented_task():
        # SAME complete task pipeline; no transformed-input cache, hash, clocks
        # or per-operation logging in this separate contiguous batch.
        with Image.open(io.BytesIO(encoded)) as im:
            im.load();rgb_image=im.convert('RGB')
        tensor=preprocess(rgb_image).unsqueeze(0)
        logits=model(tensor)
        probabilities=torch.softmax(logits,dim=1)
        return probabilities[0].detach().contiguous().numpy().astype('<f4',copy=False).tobytes(order='C')
    records=[]
    with torch.inference_mode():
        warmup=task();durable_json(out/'warmup.json',warmup)
        for index in range(20):
            row=task();row['operation_index']=index
            assert row['output_sha256']==warmup['output_sha256']
            records.append(row)
            with (out/'operations.jsonl').open('a') as f:
                f.write(json.dumps(row,allow_nan=False)+'\n');f.flush();os.fsync(f.fileno())
        u0=resource.getrusage(resource.RUSAGE_SELF);cpu0=time.process_time_ns();wall0=time.perf_counter_ns()
        for _ in range(50):batch_wire=uninstrumented_task()
        batch_wall_ns=time.perf_counter_ns()-wall0;batch_cpu_ns=time.process_time_ns()-cpu0;u1=resource.getrusage(resource.RUSAGE_SELF)
        assert len(batch_wire)==4000 and sha(batch_wire)==warmup['output_sha256']
        batch_values=np.frombuffer(batch_wire,dtype='<f4')
        assert np.isfinite(batch_values).all() and abs(float(batch_values.astype(np.float64).sum())-1)<1e-5
        batch_rusage=(u1.ru_utime-u0.ru_utime)+(u1.ru_stime-u0.ru_stime)
        batch_record={'operations':50,'wall_ns':batch_wall_ns,'process_cpu_ns':batch_cpu_ns,
            'rusage_user_seconds':u1.ru_utime-u0.ru_utime,'rusage_system_seconds':u1.ru_stime-u0.ru_stime,
            'rusage_cpu_seconds':batch_rusage,'mean_wall_ns_per_task':batch_wall_ns/50,
            'mean_process_cpu_ns_per_task':batch_cpu_ns/50,'mean_rusage_cpu_ns_per_task':batch_rusage*1e9/50,
            'last_output_sha256':sha(batch_wire),'scope':'50 contiguous full decode-transform-forward-softmax-serialize calls; no per-call clocks/hash/logging; timer+loop overhead retained',
            'precision_limit':'batch mean is not independent sample distribution; short segmented CPU zeros are not zero work; rusage brackets differ slightly from CPU clock'}
        durable_json(out/'batch.json',batch_record)
    costs={}
    for name in ('decode','preprocess','forward','softmax','serialize','end_to_end'):
        timings=[r['end_to_end'] if name=='end_to_end' else r['segments'][name] for r in records]
        costs[name]={clock:summary([r[clock] for r in timings]) for clock in ('wall_ns','cpu_ns')}
    durable_json(out/'result.json',{'status':'PASS','run_id':spec['run_id'],'case':case,
        'ordinary_evaluations':1,'training_starts':0,'training_environment_steps':0,
        'warmup_operations':1,'timed_operations':20,'batch_operations':50,'total_task_calls':71,'batch_cpu_crosscheck':batch_record,'independent_environment_replicates':1,
        'input_wire_bytes':len(encoded),'input_sha256':sha(encoded),'output_wire_bytes':4000,
        'output_sha256':warmup['output_sha256'],'kernel_costs':costs,
        'timing_scope':'warm task includes decode/transform/forward/softmax/serialization and timer/assert overhead; excludes post-timer checks/hash, file IO, import/cold init/pre-release JPEG encoding. Outer wait4 counts whole process.',
        'limits':['short segment CPU precision limited; zero is not zero work; batch mean only, no independent P95','single reference host, not phone performance','not a cgroup experiment','synthetic image content, not measured photo distribution','no S/L CPU-rate or physical-ratio adjustment','no classification accuracy dataset or accuracy claim','weights private, not redistributed']})
if __name__=='__main__':main()
