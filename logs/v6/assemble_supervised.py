from pathlib import Path
import json,hashlib,time,datetime,os
R=Path('/luot/luotao/Offloading_TMC_Research');start=time.process_time()
out=R/'results/v6/derived/V6_SUPERVISED_TRAIN';out.mkdir(parents=True,exist_ok=True)
assert not (out/'dataset.jsonl').exists()
inputs=[];segments=[]
for regime in 'ABCD':
 for k in (1,2):
  rid=f'V6_TRAIN_{regime}_{k}_DATA';d=R/'results/v6/raw'/rid
  final=json.loads((d/'final_record.json').read_text());assert final['status']=='SUCCEEDED'
  f=d/'result_artifacts/dataset.jsonl';raw=f.read_bytes();rows=[json.loads(x) for x in raw.splitlines()]
  assert rows and all(x['split']=='train' for x in rows)
  inputs.append(dict(run_id=rid,config_sha256=hashlib.sha256((d/'config.json').read_bytes()).hexdigest(),source_sha256='99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0',dataset_path=str(f.relative_to(R)),dataset_sha256=hashlib.sha256(raw).hexdigest(),rows=len(rows),environment_seed=rows[0]['environment_seed'],episode_id=rows[0]['episode_id']))
  segments.append(raw)
data=b''.join(segments)
with (out/'dataset.jsonl').open('xb') as f:f.write(data);f.flush();os.fsync(f.fileno())
m=dict(schema='v6-train-only-concatenation-v1',order='A1,A2,B1,B2,C1,C2,D1,D2',inputs=inputs,dataset_sha256=hashlib.sha256(data).hexdigest(),rows=sum(x['rows'] for x in inputs),train_only=True,normalization_validation_excluded=True)
with (out/'assembly_manifest.json').open('x') as f:json.dump(m,f,indent=2)
receipt=dict(id='V6_TRAIN_DATA_ASSEMBLY_1',cpu_seconds=time.process_time()-start,measurement='process_time_after_imports_through_assembly',scope='stdlib actualrawbyte verification+train-onlyconcatenation; finalreceiptwrite/SSH/provider unmetered',at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
with (out/'assembly_cpu_receipt.json').open('x') as f:json.dump(receipt,f,indent=2)
print(json.dumps(dict(manifest=m,administration=receipt)))
