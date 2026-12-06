"""SOURCE-ONLY thin adapter for ONE metered Route D training start.

No target execution from this CLI. No hidden teacher collection/CF/evaluations.
Promotion expects reviewed methods/v7_route_d_{model,training}.py, with training
importing methods.v7_route_d_model; that mechanical package adaptation also needs source review.
"""
from fractions import Fraction
import hashlib
import importlib
import json
import os
from pathlib import Path
import time

GENERATOR_SHA='dcd9f9f312627738b878b6ceaaec173741d38ce96358e37b9cc03848cf9906a8'
PUBLIC_POOLS=('research/v7/train_validation_seed_pools.json','research/v7/train_validation_gray_amendment.json')
ENROLLMENT='research/v7/shared_teacher_enrollment.json'


def require(ok,message):
    if not ok: raise RuntimeError(message)


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()


def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()


def exclusive(path,value):
    with path.open('x') as stream:
        json.dump(value,stream,sort_keys=True,allow_nan=False);stream.write('\n');stream.flush();os.fsync(stream.fileno())
    fd=os.open(path.parent,os.O_RDONLY)
    try:os.fsync(fd)
    finally:os.close(fd)


def path(root,relative):
    p=Path(relative)
    require(not p.is_absolute() and '..' not in p.parts and not any('sealed' in x or 'reserved_confirmation' in x for x in p.parts),'nonpublic path')
    p=(root/p).resolve();require(p.is_relative_to(root),'outside project');return p


def checked_json(root,relative,inputs):
    p=path(root,relative);require(relative in inputs and sha(p)==inputs[relative],'unsealed input: '+relative)
    return json.loads(p.read_text())


def load_teacher(root,spec,training,model,enrollment,output):
    """Offline public trajectory->tensor transform. No environment construction."""
    import torch
    inputs=spec['source_inputs']
    shared=checked_json(root,ENROLLMENT,inputs)
    fitting=[r for r in shared['parents'] if r['parent_group']=='fitting']
    require(len(fitting)==12 and len({r['run_id'] for r in fitting})==12,'12 distinct fit parents')
    paths=spec['teacher_parent_paths'];require(len(paths)==12 and len(set(paths))==12,'explicit12teacherpaths')
    scheduled=enrollment.teacher_schedule()
    require({(r['application'],r['rho'],r['seed']) for r in fitting}=={(r['application'],r['rho'],r['seed']) for r in scheduled},'frozenteacher enrollment differs')
    by_id={r['run_id']:r for r in fitting};seen=set();records=[];lineage=[]
    # Weights are never a teacher or label. decide(forced) materializes only
    # public feature/mask/teacher-index tensors used by the existing BC API.
    with torch.random.fork_rng(devices=[]):
        torch.manual_seed(spec['model_seed']);actor=model.JointActor()
    for relative in paths:
        directory=path(root,relative);require(directory.parent==root/'results/v7/raw','teacher output namespace')
        ident=directory.name;require(ident in by_id and ident not in seen,'not an enrolled fitting parent');seen.add(ident)
        recipe=by_id[ident]
        names=[relative+'/receipt.json']+[relative+'/target/'+name for name in ('provenance.json','result.json')]
        receipt,provenance,result=(checked_json(root,n,inputs) for n in names)
        require(receipt['status']=='SUCCEEDED' and receipt['run_id']==ident,'teacher not successful')
        require(provenance['run_id']==ident and provenance['parent_group']=='fitting' and provenance['split']=='training','heldout teacher forbidden')
        require((provenance['application'],provenance['rho'],provenance['environment_seed'])==(recipe['application'],recipe['rho'],recipe['seed']),'teacher lineage mismatch')
        require(provenance['teacher']=='AVG_EFT/M0_COMMON' and provenance['clock']=='FIXED_5MS','differentteacher/clock')
        require(provenance['global_enrollment_sha256']==inputs[ENROLLMENT],'changedglobalenrollment')
        require(result['status']=='COMPLETE' and result['completed_parent_episode'] and result['required_jobs']==200 and not result['unfinished_job_ids'],'incompleteparent')
        relative_stream=relative+'/target/public_stream.jsonl';stream_path=path(root,relative_stream)
        require(relative_stream in inputs and sha(stream_path)==inputs[relative_stream],'publicstreamseal')
        features=model.PublicFeatures();ordinal=0
        with stream_path.open() as stream:
            for line in stream:
                row=json.loads(line);ordinal+=1
                require(row['invocation_ordinal']==ordinal and row['public_sha256']==digest(row['public']) and row['action_sha256']==digest(row['teacher_action']),'public row integrity')
                training.fixed_public(row['public'])
                with torch.no_grad():
                    action,trace,_,_,_,_=actor.decide(row['public'],features,forced=row['teacher_action'],record=True)
                require(action==row['teacher_action'],'teacher transform changed action')
                records.append(trace)
        require(ordinal==result['upload_heads'],'teacher invocation count')
        lineage.append(dict(run_id=ident,public_stream_sha256=inputs[relative_stream],macro_rows=ordinal))
    payload=dict(schema_hash=model.SCHEMA_HASH,enrollment_hash=enrollment.identity,teacher='AVG_EFT/M0_COMMON',
                 completed_parent_episodes=12,source_manifest=spec['source_sha256'],records=records)
    training.atomic_torch_save(payload,output/'teacher_tensors.pt')
    exclusive(output/'teacher_transform.json',dict(physical_episodes=0,counterfactual_branches=0,new_labels=0,
        teacher_parent_lineage=lineage,total_macro_rows=len(records),enrollment_hash=enrollment.identity,
        schema_hash=model.SCHEMA_HASH,source_sha256=spec['source_sha256'],
        scope='offline public feature/action transform, CPU charged to this training start; no optimizer or environment'))
    return payload


def run_from_runner(*,root,spec,output,permit,meter_class,episode_wrapper):
    """Exactly one C1/C2 seed, optional same-config prefix12 or clean resume."""
    root,output=Path(root).resolve(),Path(output)
    require(spec.get('launch_authorized') is True and permit.get('learning_ready') is True,'externallearninggate')
    require((spec.get('phase'),spec.get('operation'),spec.get('clock'))==('V7','train','FIXED_5MS'),'trainingcontract')
    require((spec.get('ordinary_units'),spec.get('training_starts'),spec.get('counterfactual_branches'))==(0,1,0),'singletraininglaunch')
    require(spec.get('model_source_dir')=='methods','reviewedsourcepackageonly')
    require(spec.get('generator_source_sha256')==GENERATOR_SHA,'frozengenerator')
    require(spec['run_id']==permit['run_id'] and digest(spec)==permit['target_spec_sha256'],'exactspec')
    require(type(spec['model_seed']) is int and type(spec['replica']) is int,'singleseedreplica')
    require(spec['max_learning_related_steps']==permit['steps_available'],'stepcapacity')
    inputs=spec['source_inputs'];require(digest(inputs)==spec['source_sha256'],'innerinputseal')
    for relative,expected in inputs.items():require(sha(path(root,relative))==expected,'inputchanged: '+relative)
    for required in (*PUBLIC_POOLS,ENROLLMENT,'methods/v7_route_d_model.py','methods/v7_route_d_training.py'):
        require(required in inputs,'requiredinputunsealed: '+required)
    require(not output.exists(),'freshoutputonly');output.mkdir(parents=True)
    meter=meter_class(output/'registration_progress.jsonl',spec['max_learning_related_steps'],
        __import__('datetime').datetime.fromisoformat(permit['deadline_utc']))
    status='FAILED';result=None;error=None
    try:
        import torch
        torch.set_num_threads(1);torch.set_num_interop_threads(1)
        model=importlib.import_module('methods.v7_route_d_model')
        training=importlib.import_module('methods.v7_route_d_training')
        require(training.SCHEMA_HASH==model.SCHEMA_HASH,'modulefeatureidentity')
        cfg=training.Config(**spec['logical_configuration']);cfg.validate()
        require(cfg.identity==digest(spec['logical_configuration']),'logicalconfigcanonicalidentity')
        enrollment=training.Enrollment(*(root/n for n in PUBLIC_POOLS))
        shared=checked_json(root,ENROLLMENT,inputs)
        require(shared['status']=='PUBLIC_FROZEN_SHARED_TEACHER_ENROLLMENT' and shared['confirmation_open'] is False,'sharedsplitsnotfrozen')
        excluded=set(shared['training_excluded_seeds'])
        require(excluded=={r['seed'] for r in shared['parents'] if r['parent_group']=='heldout_signal'},'exclusionidentity')
        schedule=enrollment.schedule(spec['replica'])
        require(len(schedule)==240 and not excluded.intersection(r['seed'] for r in schedule),'heldout signal in PPO')
        require(not excluded.intersection(r['seed'] for r in enrollment.teacher_schedule()),'heldout signal in BC')
        require(spec['model_seed'] not in excluded,'model and reserved env seeds coincide')
        teacher=load_teacher(root,spec,training,model,enrollment,output) if cfg.family=='C1_BC_JOINT_PPO' else None
        from simulator.v7_application_workload import build_application
        from simulator.v7_platform.stepping import JointEpisode
        def episode_factory(entry,purpose):
            require(purpose=='training' and entry in schedule,'undeclaredphysicalepisode')
            require(entry['seed'] not in excluded,'excludedtrainingseed')
            config=build_application(entry['seed'],entry['application'],entry['rho'],20,10,
                record_trace=False,generator_source_sha256=GENERATOR_SHA)
            return episode_wrapper(JointEpisode(config),meter)
        # A resumed run must explicitly seal the OWN earlier clean checkpoint;
        # failed partial episodes cannot be silently replayed by this adapter.
        resume=None
        if spec.get('resume_checkpoint'):
            resume=path(root,spec['resume_checkpoint']);require(spec['resume_checkpoint'] in inputs,'resumenotsealed')
            previous=checked_json(root,spec['resume_receipt'],inputs)
            require(previous['status']=='SUCCEEDED','onlysuccessfullycompletedprefixresumable')
            require(previous['config']['operation']=='train','resumetype')
            require(previous['config']['logical_configuration_sha256']==cfg.identity,'resumeconfig')
            require(previous['source_sha256']==permit['source_sha256'],'resume training source changed')
        require(spec.get('prefix_episodes') in (None,12),'predeclaredprefixonly')
        child_permit=training.Permit(launch_gate=True,learning_ready=True,
            exact_source_manifest=permit['source_sha256'],config_hash=cfg.identity,
            source_review_A=permit['source_review_A'],source_review_B=permit['source_review_B'],
            resource_receipt=permit['resource_receipt'],runner_run_id=spec['run_id'],
            steps_available=permit['steps_available'],cpu_seconds_available=permit['cpu_seconds_available'])
        outcome=training.run_one(cfg=cfg,permit=child_permit,model_seed=spec['model_seed'],replica=spec['replica'],
            enrollment=enrollment,teacher_data=teacher,episode_factory=episode_factory,output_dir=output,
            resume=resume,prefix_episodes=spec.get('prefix_episodes'))
        status='PREFIX_COMPLETE' if spec.get('prefix_episodes') else 'COMPLETE'
        result=dict(outcome=outcome,logical_configuration_sha256=cfg.identity,model_seed=spec['model_seed'],
            replica=spec['replica'],trained_episodes_total=outcome['completed'],
            offline_teacher_transform=teacher is not None,ordinary_evaluations=0,counterfactual_branches=0,training_starts=1)
    except BaseException as exc:
        error=dict(type=type(exc).__name__,message=str(exc));raise
    finally:
        # Even a failed partial step keeps ADVANCE_REGISTER. No final-zero
        # bootstrap or failed-episode replay is authorized by this adapter.
        meter.finish(status)
        summary=dict(status=status,error=error,learning_related_steps=meter.attempts,
            attempted_environment_interactions=meter.attempts,**meter.counts,
            incomplete_advance_accounting=meter.attempts!=meter.completed,
            outcome=result,scope='one paid train start; no evaluation or CF, actor and critic updates in original training source')
        exclusive(output/'result.json',summary)
    return summary


if __name__=='__main__':raise SystemExit('HELD SOURCE PROPOSAL: exact metered parent runner only')
