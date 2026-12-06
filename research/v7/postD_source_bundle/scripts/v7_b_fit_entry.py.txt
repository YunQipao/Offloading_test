"""HELD one-start offline B Ridge/MLP/CELL adapter; no physical/data generation.

Original author fit outputs are nested under fit/, never rewritten. This entry
adds a separate runner_summary.json and canonical zero-interaction journal.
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


def exclusive(path,value):
    with path.open('x') as stream:
        json.dump(value,stream,sort_keys=True,allow_nan=False);stream.write('\n');stream.flush();os.fsync(stream.fileno())
    fd=os.open(path.parent,os.O_RDONLY)
    try:os.fsync(fd)
    finally:os.close(fd)


def append(path,value):
    with path.open('a') as stream:
        stream.write(json.dumps(value,sort_keys=True,allow_nan=False)+'\n');stream.flush();os.fsync(stream.fileno())


def run_one(*,root,spec,output,permit):
    root,output=Path(root).resolve(),Path(output)
    require(permit.get('launch_gate') is True and spec.get('launch_authorized') is True,'held')
    require(permit.get('residual_learning_ready') is True,'B-specific data/method LEARNING-READY absent')
    require(permit['spec_identity']==digest(spec) and permit['run_id']==spec['run_id'],'exactidentity')
    require((spec['phase'],spec['operation'],spec['ordinary_units'],spec['training_starts'],spec['counterfactual_branches'],spec['max_learning_related_steps'])==('V7','b_fit',0,1,0,0),'singleofflinefitstart')
    require(spec['method'] in ('RIDGE','MLP','CELL'),'finite method whitelist')
    require(digest(spec['source_inputs'])==spec['source_sha256'],'dependencyidentity')
    for relative,expected in spec['source_inputs'].items():
        p=Path(relative)
        require(not p.is_absolute() and '..' not in p.parts and not any('sealed' in x or 'reserved_confirmation' in x for x in p.parts),'nonpublicinput')
        p=(root/p).resolve();require(p.is_relative_to(root) and hashlib.sha256(p.read_bytes()).hexdigest()==expected,'inputchanged')
    require('scripts/v7_b_fit.py' in spec['source_inputs'],'exactauthorfitunsealed')
    require(not output.exists(),'freshoutput');output.mkdir(parents=True)
    journal=output/'registration_progress.jsonl';append(journal,dict(event='REGISTER',kind='offline_fit_start',training_starts=1,physical_worlds_created=0))
    status='FAILED';error=None;scientific='INCONCLUSIVE';model_available=False;author_result=None;coverage=None
    try:
        fit=importlib.import_module('scripts.v7_b_fit')
        configuration=fit.logical_config(spec['method'])
        require(spec['logical_configuration']==configuration and digest(configuration)==permit['logical_configuration_sha256'],'fixedlogicalconfiguration')
        if spec['method']=='MLP':
            require(configuration['seed'] is None and configuration.get('initialization_seeds')==[31001,31002,31003], 'fixed MLP replica family')
            require(type(spec.get('model_seed')) is int and spec['model_seed'] in configuration['initialization_seeds'], 'declared one MLP initialization')
        else: require(spec.get('model_seed') is None and configuration['seed'] is None,'deterministic Ridge/CELL seedNone')
        # Exact, documented alias for the author's sealed Reader interface.
        # No new variables, training settings, datasets or seed are selected.
        author_spec=dict(spec,inputs_sha256=spec['source_inputs'])
        exclusive(output/'called_fit_spec.json',author_spec)
        author_permit=dict(launch_gate=True,learning_ready=True,spec_identity=digest(author_spec),run_id=spec['run_id'],
            logical_configuration_sha256=digest(configuration),source_manifest_sha256=permit['source_sha256'])
        try:fit.fit_one(root=root,spec=author_spec,output=output/'fit',permit=author_permit)
        except RuntimeError as exc:
            # Only the author's explicit pre-fit DATA_SUPPORT outcome can be a
            # completed inconclusive task; arbitrary failures remain FAILED.
            if str(exc)!='INCONCLUSIVE_DATA_SUPPORT: no optimizer/fit rescue':raise
            coverage_path=output/'fit/coverage.json'
            require(coverage_path.is_file(),'missing actual coverage evidence')
            coverage=json.loads(coverage_path.read_text())
            require(coverage['pass_gate'] is False and not (output/'fit/artifact.json').exists() and not (output/'fit/training_curve.jsonl').exists(),'support failure not clean prefit')
            exclusive(output/'scientific_inconclusive.json',dict(reason='INCONCLUSIVE_DATA_SUPPORT',coverage=coverage,
                model_available=False,optimizer_updates=0,linear_solves=0,
                scope='actual coverage gate stopped before normalization/solve/optimizer; paid start/config retained'))
        else:
            author_result=json.loads((output/'fit/result.json').read_text())
            require(author_result['status']=='COMPLETE' and author_result['method']==spec['method'],'authorfitnotcomplete')
            require(author_result['logical_configuration_sha256']==digest(configuration),'fitconfigurationchanged')
            require(author_result['model_seed']==spec.get('model_seed'),'fit replica provenance changed')
            artifact=output/'fit/artifact.json'
            require(artifact.is_file() and hashlib.sha256(artifact.read_bytes()).hexdigest()==author_result['artifact_sha256'],'missingorinvalidartifact')
            require(json.loads(artifact.read_text())['model_seed']==spec.get('model_seed'),'artifact replica provenance changed')
            coverage=author_result['coverage'];model_available=True
            scientific='OFFLINE_FIT_ONLY_CLOSED_LOOP_INCONCLUSIVE'
        status='COMPLETE'
    except BaseException as exc:error=dict(type=type(exc).__name__,message=str(exc));raise
    finally:
        append(journal,dict(event='FINAL',status=status,learning_related_steps=0))
        exclusive(output/'runner_summary.json',dict(status=status,error=error,scientific_status=scientific,
            scientific_INCONCLUSIVE=True,model_available=model_available,deployment_allowed=False,model_seed=spec.get('model_seed'),
            author_result_path='fit/result.json' if author_result is not None else None,
            artifact_path='fit/artifact.json' if model_available else None,coverage=coverage,
            optimizer_updates=author_result['optimizer_updates'] if author_result is not None else 0,
            linear_solves=1 if model_available and spec['method'] in ('RIDGE','CELL') else 0,
            selected_epoch=author_result['selected_epoch'] if author_result is not None else None,
            ordinary_units=0,training_starts=1,training_configurations=1,counterfactual_branches_created=0,
            environment_steps=0,learning_related_steps=0,location_actions=0,upload_heads=0,upload_proposals=0,no_action_advances=0,
            lineage='12fitting worlds normalize/support/gradients;8signal worlds development epoch selection only, not unused independent confirmation',
            scope='offline fit and label diagnostic only; model absence forbids deployment; artifact use requires separate exact candidate evaluation approval'))
    return author_result


if __name__=='__main__':raise SystemExit('HELD: exact b_fit runner with B-specific readiness only')
