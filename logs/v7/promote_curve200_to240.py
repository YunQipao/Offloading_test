"""Root administrative promotion of four exact reviewed held packets; no execution."""
import hashlib,json,pathlib,resource
root=pathlib.Path(__file__).resolve().parents[2]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def digest(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def encoded(v):return (json.dumps(v,sort_keys=True,indent=2)+'\n').encode()
A='research/v7/c3_actual200_curve200_to240_value.md'
B='research/v7/c3_actual200_curve200_to240_reliability.md'
assert (root/A).is_file() and (root/B).is_file()
packets=list((root/'work/v7_learning_proposals/d_curve_configs/stage200.HELD').glob('V7_*/outer.HELD.json'))
packets.append(root/'work/v7_learning_proposals/d_next_chunks/200_to_240/outer.HELD.json')
assert len(packets)==4
rows=[]
for p in packets:
 outer=json.loads(p.read_text());inner=json.loads(p.with_name('inner.HELD.json').read_text())
 assert not outer['launch_authorized'] and not inner['launch_authorized']
 inner['launch_authorized']=True
 target=root/outer['target_spec'];assert not target.exists()
 with target.open('xb') as f:f.write(encoded(inner))
 outer.update(launch_authorized=True,source_review_A=A,source_review_B=B)
 outer['inputs_sha256'].update({A:sha(root/A),B:sha(root/B),outer['target_spec']:sha(target)})
 dest=root/'configs/v7'/f"{outer['run_id']}.json";assert not dest.exists()
 with dest.open('xb') as f:f.write(encoded(outer))
 rows.append(dict(run_id=outer['run_id'],config_sha256=sha(dest),target_spec_sha256=sha(target),source_sha256='538157a477bdf8f1a025b2e3d73578625ea07a7295f0de465518efc74461a081',source_review_A=A,source_review_B=B,logical_configuration_sha256=outer.get('logical_configuration_sha256')))
ru=resource.getrusage(resource.RUSAGE_SELF)
out=root/'logs/v7/curve200_to240_promoted_seals.json'
with out.open('x') as f:json.dump(dict(status='PROMOTED_NOT_LIVE_APPROVAL',rows=rows,review_hashes={A:sha(root/A),B:sha(root/B)},measured_partial_self_cpu_seconds=ru.ru_utime+ru.ru_stime),f,sort_keys=True,indent=2);f.write('\n')
print(json.dumps(rows))
