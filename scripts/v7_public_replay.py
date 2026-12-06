"""HELD offline-only interfaces for two explicitly charged public-data tasks.

No simulator/world/CF/fit creation. One C parent OR one20stream metadata pass,
never both in one run. Imported only by exact independently reviewed runner.
"""
import hashlib
import importlib
import json
import os
from pathlib import Path


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()


def require(ok,message):
    if not ok:raise RuntimeError(message)


def checked(root,spec,relative):
    p=Path(relative)
    require(not p.is_absolute() and '..' not in p.parts and not any('sealed' in x or 'reserved_confirmation' in x for x in p.parts),'nonpublic path')
    p=(root/p).resolve();require(p.is_relative_to(root),'outside project')
    require(relative in spec['source_inputs'] and hashlib.sha256(p.read_bytes()).hexdigest()==spec['source_inputs'][relative],'input identity '+relative)
    return p


def exclusive(path,value):
    with path.open('x') as stream:
        json.dump(value,stream,sort_keys=True,allow_nan=False);stream.write('\n');stream.flush();os.fsync(stream.fileno())
    fd=os.open(path.parent,os.O_RDONLY)
    try:os.fsync(fd)
    finally:os.close(fd)


def append(path,row):
    with path.open('a') as stream:
        stream.write(json.dumps(row,sort_keys=True,allow_nan=False)+'\n');stream.flush();os.fsync(stream.fileno())


def run_one(*,root,spec,output,permit):
    root,output=Path(root).resolve(),Path(output)
    require(permit.get('launch_gate') is True and spec.get('launch_authorized') is True,'held')
    require(permit['spec_identity']==digest(spec) and permit['run_id']==spec['run_id'],'exact run/spec')
    require((spec['phase'],spec['operation'],spec['ordinary_units'],spec['training_starts'],spec['counterfactual_branches'],spec['max_learning_related_steps'])==('V7','public_replay',1,0,0,0),'oneofflineordinary')
    require(spec['mode'] in ('C_HISTORY_REPLAY','B_SAMPLING_PLAN'),'finite mode whitelist')
    require(digest(spec['source_inputs'])==spec['source_sha256'],'dependency identity')
    for relative in spec['source_inputs']:checked(root,spec,relative)
    require(not output.exists(),'fresh output');output.mkdir(parents=True)
    journal=output/'registration_progress.jsonl'
    append(journal,dict(event='REGISTER',kind='offline_public_processing',mode=spec['mode'],ordinary_units=1,physical_worlds_created=0))
    status='FAILED';error=None;evidence=None;scientific='INCONCLUSIVE';rows=0
    try:
        if spec['mode']=='C_HISTORY_REPLAY':
            require('methods/v7_route_c.py' in spec['source_inputs'],'C source unsealed')
            C=importlib.import_module('methods.v7_route_c')
            parent=spec['parent_path'];directory=(root/parent).resolve()
            require(directory.parent==root/'results/v7/raw','onepaidparentnamespace')
            receipt=json.loads(checked(root,spec,parent+'/receipt.json').read_text())
            provenance=json.loads(checked(root,spec,parent+'/target/provenance.json').read_text())
            result=json.loads(checked(root,spec,parent+'/target/result.json').read_text())
            require(receipt['status']=='SUCCEEDED' and result['status']=='COMPLETE' and result['completed_parent_episode'] and result['required_jobs']==200,'parentnotcomplete')
            require(provenance['teacher']=='AVG_EFT/M0_COMMON' and provenance['clock']=='FIXED_5MS','teacherclock')
            require(provenance['parent_group'] in ('fitting','heldout_signal') and provenance['split']=='training','explicitexistingpublicparent')
            replay=C.PublicTemporalReplay();contradiction=None
            with checked(root,spec,parent+'/target/public_stream.jsonl').open() as stream:
                for line in stream:
                    row=json.loads(line)
                    require(row['invocation_ordinal']==rows+1 and row['public_sha256']==digest(row['public']),'publicrowintegrity')
                    try:diagnostics=replay.ingest(row['public'])
                    except C.Contradiction as exc:
                        contradiction=dict(invocation_ordinal=rows+1,public_sha256=row['public_sha256'],reason=str(exc))
                        exclusive(output/'public_model_contradiction.json',contradiction);break
                    rows+=1;append(output/'history_diagnostics.jsonl',diagnostics)
            if contradiction is None:require(rows==result['upload_heads'],'completepublicstreamrows')
            evidence=dict(parent_run_id=receipt['run_id'],rows_processed=rows,contraction_invocations=replay.contractions,
                public_model_contradiction=contradiction,decision_witness=None,coverage=None,
                scope='public feasibility intervals/prequential counter prediction only; no actor/ranking/net flow-time claim')
        else:
            require('scripts/v7_b_sampling.py' in spec['source_inputs'],'sampler source unsealed')
            sampler=importlib.import_module('scripts.v7_b_sampling')
            author_spec=dict(operation='b_public_sampling_plan',sampling_seed=spec['sampling_seed'],
                launch_authorized=True,inputs_sha256=spec['source_inputs'],parents=spec['parents'])
            require(len(spec['parents'])==20,'one frozen20stream processing task')
            exclusive(output/'called_sampling_spec.json',author_spec)
            index=sampler.prepare(root=root,spec=author_spec,output=output/'plans',
                permit=dict(processing_gate=True,spec_identity=digest(author_spec)))
            evidence=dict(plans=len(index),physical_worlds_created=0,counterfactual_branches_created=0,
                manifest='plans/manifest.json',scope='public-only sampling plans; no clone or label-value evidence')
        exclusive(output/'offline_evidence.json',evidence);status='COMPLETE'
    except BaseException as exc:error=dict(type=type(exc).__name__,message=str(exc));raise
    finally:
        append(journal,dict(event='FINAL',status=status,learning_related_steps=0))
        exclusive(output/'runner_summary.json',dict(status=status,error=error,scientific_status=scientific,
            scientific_INCONCLUSIVE=True,model_available=False,deployment_allowed=False,mode=spec['mode'],evidence=evidence,
            environment_steps=0,learning_related_steps=0,location_actions=0,upload_heads=0,upload_proposals=0,no_action_advances=0,
            ordinary_units=1,training_starts=0,physical_worlds_created=0,counterfactual_branches_created=0,
            optimizer_updates=0,scope='one charged offline replay/metadata processing; recorded rows are not new physical interactions'))
    return evidence


if __name__=='__main__':raise SystemExit('HELD: exact public_replay runner only')
