"""SOURCE ONLY: one composite paid public-trace model audit, no physics.

Optimizer updates use explicitly synthetic audit advantages; outputs are never
trained research candidates or performance evidence. Exact parent approval is
required, including one ordinary + one training start + C1 logical config.
"""
import hashlib
import importlib
import json
import os
from pathlib import Path
import random


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()


def require(ok,message):
    if not ok:raise AssertionError(message)


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path,value):
    with path.open('x') as stream:
        json.dump(value,stream,sort_keys=True,allow_nan=False);stream.write('\n');stream.flush();os.fsync(stream.fileno())
    fd=os.open(path.parent,os.O_RDONLY)
    try:os.fsync(fd)
    finally:os.close(fd)


def append(path,value):
    with path.open('a') as stream:
        stream.write(json.dumps(value,sort_keys=True,allow_nan=False)+'\n');stream.flush();os.fsync(stream.fileno())


def checked(root,spec,relative):
    p=Path(relative)
    require(not p.is_absolute() and '..' not in p.parts and not any('sealed' in x or 'reserved_confirmation' in x for x in p.parts),'nonpublic audit input')
    p=(root/p).resolve();require(p.is_relative_to(root),'outsideproject')
    require(relative in spec['source_inputs'] and sha(p)==spec['source_inputs'][relative],'inputseal: '+relative)
    return p


def run_one(*,root,spec,output,permit):
    root,output=Path(root).resolve(),Path(output)
    require(permit.get('launch_gate') is True and spec.get('launch_authorized') is True,'held')
    require(permit['run_id']==spec['run_id'] and permit['spec_identity']==digest(spec),'exactspec')
    require((spec['phase'],spec['operation'],spec['ordinary_units'],spec['training_starts'],spec['counterfactual_branches'],spec['physical_episodes'],spec['max_learning_related_steps'])==('V7','model_check',1,1,0,0,0),'singlecompositeauditcontract')
    require(spec['logical_configuration']['family']=='C1_BC_JOINT_PPO','auditC1configuration')
    require(type(spec['model_seed']) is int and spec['max_public_rows']==256,'one fixed seed/prefix limit')
    require(digest(spec['source_inputs'])==spec['source_sha256'],'inner seal')
    for relative in spec['source_inputs']:checked(root,spec,relative)
    require(not output.exists(),'freshauditonly');output.mkdir(parents=True)
    journal=output/'registration_progress.jsonl'
    append(journal,dict(event='REGISTER',kind='composite_model_audit',ordinary_units=1,training_starts=1,physical_episodes=0,counterfactual_branches=0))
    assertions=[];counter={};status='FAILED';error=None
    def passed(name,**evidence):
        assertions.append(dict(check=name,status='PASS',**evidence));append(output/'assertions.jsonl',assertions[-1])
    try:
        import torch
        from torch.distributions import Categorical
        torch.set_num_threads(1);torch.set_num_interop_threads(1)
        model=importlib.import_module('methods.v7_route_d_model')
        training=importlib.import_module('methods.v7_route_d_training')
        from simulator.v7_public_api import validate_action
        cfg=training.Config(**spec['logical_configuration']);cfg.validate()
        require(cfg.identity==digest(spec['logical_configuration']),'C1logicalidentity')
        # Exact one previously paid parent; no environment import/construction.
        parent=spec['teacher_parent_path'];base=root/parent
        require(base.resolve().parent==root/'results/v7/raw','parentnamespace')
        receipt=json.loads(checked(root,spec,parent+'/receipt.json').read_text())
        provenance=json.loads(checked(root,spec,parent+'/target/provenance.json').read_text())
        result=json.loads(checked(root,spec,parent+'/target/result.json').read_text())
        require(receipt['status']=='SUCCEEDED' and result['status']=='COMPLETE' and result['completed_parent_episode'] and result['required_jobs']==200,'paidparentcomplete')
        require(provenance['parent_group']=='fitting' and provenance['split']=='training' and provenance['teacher']=='AVG_EFT/M0_COMMON','fit-onlyteacher')
        require(provenance['clock']=='FIXED_5MS','sameclock')
        stream=checked(root,spec,parent+'/target/public_stream.jsonl')
        with torch.random.fork_rng(devices=[]):
            torch.manual_seed(spec['model_seed']);actor=model.JointActor();critic=model.PublicCritic()
        features=model.PublicFeatures();associations=model.PublicFeatures();prefix=[];chosen=[];route_seen=upload_seen=False;forced_trace=None;association_heads=0
        with stream.open() as source:
            for line in source:
                row=json.loads(line);require(row['invocation_ordinal']==len(prefix)+1,'publicprefixorder')
                require(row['public_sha256']==digest(row['public']) and row['action_sha256']==digest(row['teacher_action']),'publicrowintegrity')
                public=row['public'];prefix.append(row)
                training.fixed_public(public)
                action,trace,lp,entropy,valid,_=actor.decide(public,features,forced=row['teacher_action'],record=True)
                require(validate_action(public,action)==action==row['teacher_action'],'legalteachertrace')
                snap=associations.begin(public)
                for assignment in row['teacher_action']['assignments']:
                    jid=assignment['job_id'];job=snap.jobs[jid]
                    for destination in range(4):
                        candidate=snap.candidate(jid,destination)
                        tail=candidate[len(model.CANDIDATE_BASE):]
                        key=('local',job['user']) if destination==0 else ('edge',destination)
                        require(tail[:len(model.USER)]==snap.user_rows[job['user']],'ownuserassociation')
                        require(tail[len(model.USER):]==snap.worker(key),'destinationassociation')
                        association_heads+=1
                    snap.v.virtual_commit(jid,assignment['destination'])
                for jid in public['upload_choices']:
                    candidate=snap.candidate(jid,upload=True)
                    if jid is None:require(all(x==0 for x in candidate[len(model.CANDIDATE_BASE):]),'Noneassociationtails')
                    else:
                        job=snap.jobs[jid];key=('edge',snap.commands[jid]['destination'])
                        tail=candidate[len(model.CANDIDATE_BASE):]
                        require(tail[:len(model.USER)]==snap.user_rows[job['user']] and tail[len(model.USER):]==snap.worker(key),'uploadassociations')
                        association_heads+=1
                associations.previous=action['uplink_job_id']
                for h in trace['heads']:
                    require(bool(h['mask'][h['action']]),'maskedaction')
                    if h['forced'] and forced_trace is None:forced_trace=dict(base=trace['base'],heads=[h])
                ctx=actor.context(trace['base']);terms=[]
                for h in trace['heads']:
                    logits=actor.logits(ctx,h['rows'],h['mask'],h['kind'])
                    require(bool(torch.isneginf(logits[~h['mask']]).all()),'invalidlogitsmasked')
                    if not h['forced']:terms.append(Categorical(logits=logits).log_prob(torch.tensor(h['action'])))
                expected=torch.stack(terms).sum() if terms else ctx.sum()*0
                require(torch.allclose(lp,expected,atol=1e-6,rtol=1e-6),'jointsumlogp')
                lp2,_,n=actor.evaluate(trace);require(n==valid and torch.allclose(torch.exp(lp2-lp.detach()),torch.ones(()),atol=1e-6,rtol=1e-6),'unupdatedratioone')
                has_route=any(h['kind']=='route' and not h['forced'] for h in trace['heads'])
                has_upload=any(h['kind']=='upload' and not h['forced'] for h in trace['heads'])
                if valid and ((has_route and not route_seen) or (has_upload and not upload_seen) or len(chosen)<2):chosen.append(trace)
                route_seen|=has_route;upload_seen|=has_upload
                if route_seen and upload_seen and len(chosen)>=2 and forced_trace is not None:break
                if len(prefix)>=spec['max_public_rows']:break
        require(route_seen and upload_seen and len(chosen)>=2 and forced_trace is not None,'oneparentprefixlacksrequiredheadcoverage')
        passed('public_causal_associations_and_masks',prefix_rows=len(prefix),association_heads=association_heads,selected_macros=len(chosen))
        passed('joint_log_probability_and_identity_ratio')
        actor.zero_grad(set_to_none=True);forced_lp,forced_entropy,forced_n=actor.evaluate(forced_trace)
        require(forced_n==0 and float(forced_lp.detach())==0 and float(forced_entropy.detach())==0,'forcedcontribution')
        forced_lp.backward();require(not any(p.grad is not None and bool(p.grad.ne(0).any()) for p in actor.parameters()),'forcedgradient')
        passed('forced_heads_no_policy_gradient')
        def snapshot(module):return {k:v.detach().clone() for k,v in module.state_dict().items()}
        def changed(module,before):return any(not torch.equal(v,before[k]) for k,v in module.state_dict().items())
        counter=dict(bc_actor_updates=0,bc_nonforced_heads=0,ppo_actor_updates=0,critic_updates=0,ppo_clip_observations=0,ppo_ratio_observations=0,ppo_joint_kl_sum=0.)
        before=snapshot(actor);optimizer=torch.optim.Adam(actor.parameters(),lr=cfg.lr)
        training.behavior_clone(actor,chosen,optimizer,cfg,random.Random(spec['model_seed']),counter)
        require(counter['bc_actor_updates']>0 and changed(actor,before),'BCnoeffectiveupdate')
        require(all(bool(torch.isfinite(p).all()) for p in actor.parameters()),'BCnonfinite')
        passed('actual_BC_backward_update',updates=counter['bc_actor_updates'])
        # Synthetic +/-1 advantage is exclusively a derivative audit, not an
        # environment return, policy-value label or research learning curve.
        records=[]
        route_trace=next(t for t in chosen if any(h['kind']=='route' and not h['forced'] for h in t['heads']))
        upload_trace=next(t for t in chosen if any(h['kind']=='upload' and not h['forced'] for h in t['heads']))
        if route_trace is upload_trace: upload_trace=next(t for t in chosen if t is not route_trace)
        for i,trace in enumerate((route_trace,upload_trace)):
            with torch.no_grad():
                old_lp,_,n=actor.evaluate(trace);value=float(critic(actor.context(trace['base'])).item())
            records.append(dict(trace=trace,old_logp=float(old_lp),old_value=value,valid_heads=n,**{'return':value+(-1 if i==0 else 1)}))
        before=snapshot(actor)
        training.ppo_update(actor,critic,records,torch.optim.Adam(actor.parameters(),lr=cfg.lr),
            torch.optim.Adam(critic.parameters(),lr=cfg.lr),cfg,random.Random(spec['model_seed']),counter)
        require(counter['ppo_actor_updates']>0 and counter['critic_updates']>0 and changed(actor,before),'PPOnoeffectiveupdate')
        require(all(bool(torch.isfinite(p).all()) for module in (actor,critic) for p in module.parameters()),'PPOnonfinite')
        passed('actual_PPO_backward_update',actor_updates=counter['ppo_actor_updates'],critic_updates=counter['critic_updates'],synthetic_audit_advantages=[-1,1])
        actor.zero_grad(set_to_none=True);before=snapshot(actor);critic_before=snapshot(critic)
        opt=torch.optim.Adam(critic.parameters(),lr=cfg.lr);prediction=critic(actor.context(chosen[0]['base']))
        target=prediction.detach()+1;loss=(prediction-target).square();opt.zero_grad();loss.backward();opt.step()
        require(not changed(actor,before) and changed(critic,critic_before),'critic-onlyactorleak')
        require(not any(p.grad is not None and bool(p.grad.ne(0).any()) for p in actor.parameters()),'critic-onlyactorgradient')
        passed('critic_only_update_preserves_actor')
        artifact=output/'AUDIT_ONLY_NOT_A_RESEARCH_MODEL.pt'
        training.export_actor(actor,cfg,artifact,source_manifest=permit['source_sha256'])
        artifact_hash=sha(artifact)
        original_critic_init=model.PublicCritic.__init__;original_adam=torch.optim.Adam
        def forbidden(*args,**kwargs):raise AssertionError('actor-onlyconstructedcriticoroptimizer')
        model.PublicCritic.__init__=forbidden;torch.optim.Adam=forbidden
        try:
            loaded=training.load_actor_only(artifact,expected_config_hash=cfg.identity,
                expected_source_manifest=permit['source_sha256'],expected_artifact_sha256=artifact_hash)
            direct=model.ActorOnlyPolicy(actor)
            with torch.inference_mode():
                for trace in chosen:
                    ctx=actor.context(trace['base']);ctx_loaded=loaded.actor.context(trace['base'])
                    for h in trace['heads']:
                        require(torch.equal(actor.logits(ctx,h['rows'],h['mask'],h['kind']),loaded.actor.logits(ctx_loaded,h['rows'],h['mask'],h['kind'])),'saveloadlogits')
                for row in prefix:
                    a=direct(row['public']);b=loaded(row['public'])
                    require(validate_action(row['public'],a)==a==b,'saveloadgreedyaction')
            require(not hasattr(loaded,'critic') and not hasattr(loaded,'optimizer'),'actoronlyextraobjects')
        finally:model.PublicCritic.__init__=original_critic_init;torch.optim.Adam=original_adam
        passed('actor_only_roundtrip_exact_logits_and_actions',artifact_sha256=artifact_hash)
        def wrong(h):return ('0' if h[0]!='0' else '1')+h[1:]
        for field in ('config','source','artifact'):
            args=dict(expected_config_hash=cfg.identity,expected_source_manifest=permit['source_sha256'],expected_artifact_sha256=artifact_hash)
            key={'config':'expected_config_hash','source':'expected_source_manifest','artifact':'expected_artifact_sha256'}[field];args[key]=wrong(args[key])
            rejected=False
            try:training.load_actor_only(artifact,**args)
            except ValueError:rejected=True
            require(rejected,'wrongidentityaccepted: '+field)
        passed('wrong_config_source_artifact_rejected')
        status='COMPLETE'
    except BaseException as exc:error=dict(type=type(exc).__name__,message=str(exc));raise
    finally:
        append(journal,dict(event='FINAL',status=status,learning_related_steps=0))
        write(output/'result.json',dict(status=status,error=error,assertions=assertions,optimizer_counters=counter,
            ordinary_evaluations=1,training_starts=1,physical_episodes=0,counterfactual_branches=0,
            learning_related_steps=0,environment_steps=0,location_actions=0,upload_heads=0,upload_proposals=0,no_action_advances=0,
            scope='one composite public-trace derivative/serialization audit; pseudo-updates are NOT trained research candidates or performance evidence'))
    return dict(status=status)


if __name__=='__main__':raise SystemExit('HELD SOURCE PROPOSAL: exact reviewed model_check runner only')
