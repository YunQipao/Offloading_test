"""HELD C3-only affected audit, ordinary1/start1/C3config, physics/steps0.

Not a relabeled C1 audit. One paid public prefix; tiny synthetic derivative and
checkpoint/observer bookkeeping explicitly never represent training episodes.
"""
import ast
import copy
import hashlib
import importlib
import importlib.machinery
import importlib.util
import json
import math
import os
from pathlib import Path
import random
from fractions import Fraction
from types import SimpleNamespace

OLD_MODEL_SHA='8be5456c5fc7ef74d636f9cfb73f3c560cd4b85b93eac0b8661ccd3ca7609ad6'


def require(ok,message):
    if not ok:raise AssertionError(message)


def digest(value):return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def checked(root,spec,relative):
    p=Path(relative)
    require(not p.is_absolute() and '..' not in p.parts and not any('sealed' in x or 'reserved_confirmation' in x for x in p.parts),'unsafe audit path')
    p=(root/p).resolve();require(p.is_relative_to(root),'outside project')
    require(relative in spec['source_inputs'] and sha(p)==spec['source_inputs'][relative],'unsealed input '+relative)
    return p


def write(path,value):
    with path.open('x') as f:
        json.dump(value,f,sort_keys=True,allow_nan=False);f.write('\n');f.flush();os.fsync(f.fileno())
    fd=os.open(path.parent,os.O_RDONLY)
    try:os.fsync(fd)
    finally:os.close(fd)


def append(path,value):
    with path.open('a') as f:f.write(json.dumps(value,sort_keys=True,allow_nan=False)+'\n');f.flush();os.fsync(f.fileno())


def snapshot(module):return {k:v.detach().clone() for k,v in module.state_dict().items()}

def assert_state_equal(torch,module,before):
    require(set(module.state_dict())==set(before),'state keys')
    require(all(torch.equal(v,before[k]) for k,v in module.state_dict().items()),'parameter/buffer mutation')


def actual_guard_checks(training_path,entry_path):
    """Verify actual controlled AST then evaluate only pure known expressions.

    This supplements source review, not an end-to-end100episode training run.
    No arbitrary source statement/function is executed here.
    """
    tree=ast.parse(training_path.read_text());run=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='run_one')
    expected={
        'boundary':"not completed < target <= cfg.max_episodes",
        'target':"stop_after_episode if stop_after_episode is not None else (12 if prefix_episodes is not None else cfg.max_episodes)",
        'unit':"payload.get('value_unit_ms')!=1000 or payload['config'].get('value_unit_ms')!=1000"}
    dumps={k:ast.dump(ast.parse(s,mode='eval').body,include_attributes=False) for k,s in expected.items()}
    actual={}
    for n in ast.walk(run):
        if isinstance(n,ast.If):
            d=ast.dump(n.test,include_attributes=False)
            for key in ('boundary','unit'):
                if d==dumps[key]:actual[key]=n.test
        if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='target' for t in n.targets):
            require(ast.dump(n.value,include_attributes=False)==dumps['target'],'absolute target assignment changed');actual['target']=n.value
    require(set(actual)==set(expected),'actual source guards absent')
    def evaluate(node,**values):
        # All expressions were matched exactly above; only dict/int/namespace
        # locals are supplied. No model, RNG, I/O or environment object.
        expression=ast.Expression(body=node);ast.fix_missing_locations(expression)
        return eval(compile(expression,'<fixed-audit-expression>','eval'),{'__builtins__':{}},values)
    cfg=SimpleNamespace(max_episodes=240)
    require(evaluate(actual['target'],stop_after_episode=100,prefix_episodes=None,cfg=cfg)==100,'absolute100 target')
    require(not evaluate(actual['boundary'],completed=12,target=100,cfg=cfg) and len(range(12,100))==88,'resume12to100 must mean88 remaining')
    for completed,target in ((12,12),(120,100),(240,240),(0,241)):
        require(evaluate(actual['boundary'],completed=completed,target=target,cfg=cfg),'invalid/nonadvancing target accepted')
    whitelist=next((n for n in ast.walk(run) if isinstance(n,ast.If) and isinstance(n.test,ast.Compare) and isinstance(n.test.left,ast.Name) and n.test.left.id=='stop_after_episode'),None)
    require(whitelist is not None and ast.literal_eval(whitelist.test.comparators[0])==(None,12,100,120,200,240),'resource endpoint whitelist')
    resume=next(n for n in ast.walk(run) if isinstance(n,ast.If) and isinstance(n.test,ast.Name) and n.test.id=='resume')
    calls=[n for b in resume.body for n in ast.walk(b) if isinstance(n,ast.Call)]
    require(not any(isinstance(n.func,ast.Name) and n.func.id=='behavior_clone' for n in calls),'BC repeated on resume')
    attributes=[n.func.attr for n in calls if isinstance(n.func,ast.Attribute)]
    require(attributes.count('load_state_dict')==4 and all(k in attributes for k in ('set_state','setstate','set_rng_state')),'optimizer/RNG restoration missing')
    for payload in ({},{'value_unit_ms':1,'config':{'value_unit_ms':1}}, {'value_unit_ms':1000,'config':{'value_unit_ms':1}}):
        require(evaluate(actual['unit'],payload=payload),'legacy/raw-ms unit accepted')
    require(not evaluate(actual['unit'],payload={'value_unit_ms':1000,'config':{'value_unit_ms':1000}}),'valid unit rejected')
    entry_tree=ast.parse(entry_path.read_text());requirements=[]
    for n in ast.walk(entry_tree):
        if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='require' and n.args:requirements.append(ast.dump(n.args[0],include_attributes=False))
    conditions=["previous['source_sha256']==permit['source_sha256']", "spec.get('runtime_source_certificate_path') is None",
        "resume.resolve()==(previous_receipt.parent/'target/checkpoint.pt').resolve()", "previous['status']=='SUCCEEDED'", "previous['config']['operation']=='train'"]
    for expression in conditions:require(ast.dump(ast.parse(expression,mode='eval').body,include_attributes=False) in requirements,'entry source/own-success guard missing: '+expression)
    stages=[n for n in ast.walk(run) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='save']
    require(any(n.args and isinstance(n.args[0],ast.IfExp) and isinstance(n.args[0].body,ast.Constant) and n.args[0].body.value=='prefix_complete' and isinstance(n.args[0].orelse,ast.Constant) and n.args[0].orelse.value=='complete' for n in stages),'prefix checkpoint stage absent')
    return dict(actual_source_guard_verified=True,synthetic_completed=12,absolute_stop=100,remaining_count=88,
        physical_episodes_executed=0,full_training_resume_executed=False,
        scope='literal AST checks and pure boundary expressions; real first chunk must verify actual saved state/progress')


def run_one(*,root,spec,output,permit):
    root,output=Path(root).resolve(),Path(output)
    require(permit.get('launch_gate') is True and spec.get('launch_authorized') is True,'held')
    require(permit['run_id']==spec['run_id'] and permit['spec_identity']==digest(spec),'exact identity')
    require((spec['phase'],spec['operation'],spec['ordinary_units'],spec['training_starts'],spec['counterfactual_branches'],spec['physical_episodes'],spec['max_learning_related_steps'])==('V7','model_check',1,1,0,0,0),'one composite paid C3 audit')
    require(spec['logical_configuration']['family']=='C3_BC_JOINT_PPO_VALUE_SECONDS' and spec['logical_configuration']['value_unit_ms']==1000,'not old C1 audit')
    require(type(spec['model_seed']) is int and spec['model_seed']!=7308001 and spec['max_public_rows']==256,'single fresh audit seed/bounded prefix')
    require(digest(spec['source_inputs'])==spec['source_sha256'],'input map identity')
    for relative in spec['source_inputs']:checked(root,spec,relative)
    require(not output.exists(),'fresh output');output.mkdir(parents=True)
    journal=output/'registration_progress.jsonl';append(journal,dict(event='REGISTER',kind='C3_affected_composite_audit',ordinary_units=1,training_starts=1,physical_episodes=0))
    status='FAILED';error=None;assertions=[];counts=dict(autograd_checks=0,critic_optimizer_audit_steps=0,actor_optimizer_updates=0,synthetic_checkpoint_roundtrips=0)
    def passed(name,**details):
        row=dict(check=name,status='PASS',**details);assertions.append(row);append(output/'assertions.jsonl',row)
    try:
        import torch
        from torch import nn
        torch.set_num_threads(1);torch.set_num_interop_threads(1)
        model=importlib.import_module('methods.v7_route_d_model');training=importlib.import_module('methods.v7_route_d_training')
        runtime=importlib.import_module('scripts.v7_route_d_entry')
        cfg=training.Config(**spec['logical_configuration']);cfg.validate();require(cfg.identity==digest(spec['logical_configuration']),'C3 config identity')
        # Load exactly the known old actor/raw-ms critic reference, not arbitrary
        # input code. It imports no physical world on module load.
        old_path=checked(root,spec,spec['old_model_source_path']);require(sha(old_path)==OLD_MODEL_SHA,'wrong old reference source')
        loader=importlib.machinery.SourceFileLoader('_v7_D0_exact_model_audit',str(old_path))
        old_spec=importlib.util.spec_from_loader(loader.name,loader);old=importlib.util.module_from_spec(old_spec);loader.exec_module(old)
        with torch.random.fork_rng(devices=[]):
            torch.manual_seed(spec['model_seed']);old_actor,old_critic=old.JointActor(),old.PublicCritic();old_rng=torch.get_rng_state().clone()
        with torch.random.fork_rng(devices=[]):
            torch.manual_seed(spec['model_seed']);actor,critic=model.JointActor(),model.PublicCritic();new_rng=torch.get_rng_state().clone()
        require(torch.equal(old_rng,new_rng),'critic initialization consumed different draws')
        assert_state_equal(torch,actor,snapshot(old_actor));require(critic.value_unit_ms==1000,'critic scale')
        for key,value in critic.value.state_dict().items():
            expected=old_critic.value.state_dict()[key]/1000 if key.startswith('2.') else old_critic.value.state_dict()[key]
            require(torch.equal(value,expected),'initialization scaled more than final head')
        passed('matched_initial_draws_actor_state_and_head_only_scaling')
        parent=spec['teacher_parent_path'];require((root/parent).resolve().parent==root/'results/v7/raw','paid parent namespace')
        receipt=json.loads(checked(root,spec,parent+'/receipt.json').read_text());presult=json.loads(checked(root,spec,parent+'/target/result.json').read_text());provenance=json.loads(checked(root,spec,parent+'/target/provenance.json').read_text())
        require(receipt['status']=='SUCCEEDED' and presult['status']=='COMPLETE' and presult['completed_parent_episode'],'paid complete parent only')
        require(provenance['parent_group']=='fitting' and provenance['split']=='training' and provenance['teacher']=='AVG_EFT/M0_COMMON','only frozen fit trajectory')
        old_features,new_features,false_features=old.PublicFeatures(),model.PublicFeatures(),model.PublicFeatures()
        old_gen=torch.Generator().manual_seed(spec['model_seed']);new_gen=torch.Generator().manual_seed(spec['model_seed']);false_gen=torch.Generator().manual_seed(spec['model_seed'])
        prefix=[];traces=[];route=upload=False
        from simulator.v7_public_api import validate_action
        with checked(root,spec,parent+'/target/public_stream.jsonl').open() as stream:
            for line in stream:
                row=json.loads(line);require(row['invocation_ordinal']==len(prefix)+1 and row['public_sha256']==digest(row['public']),'prefix row integrity');prefix.append(row)
                public=row['public'];training.fixed_public(public)
                with torch.no_grad():
                    a0,t0,l0,e0,n0,c0=old_actor.decide(public,old_features,greedy=False,generator=old_gen,record=True)
                    a,t,l,e,n,c=actor.decide(public,new_features,greedy=False,generator=new_gen,record=True)
                    af=actor.decide(public,false_features,greedy=False,generator=false_gen,record=False)
                require(a0==a==af and validate_action(public,a)==a,'metadata changed stochastic action')
                require(torch.equal(old_gen.get_state(),new_gen.get_state()) and torch.equal(new_gen.get_state(),false_gen.get_state()),'record mode changed sampler draws')
                require(n0==n and torch.equal(l0,l) and torch.equal(e0,e),'metadata changed policy probability/entropy')
                require(all(torch.equal(t0['base'][k],t['base'][k]) for k in t['base']),'metadata changed input features')
                for j,(h0,h) in enumerate(zip(t0['heads'],t['heads'])):
                    require(h0['kind']==h['kind'] and h0['action']==h['action'] and h0['forced']==h['forced'] and torch.equal(h0['rows'],h['rows']) and torch.equal(h0['mask'],h['mask']),'head probabilities/input order changed')
                    if h['kind']=='route':
                        require(h['job_id']==public['location_job_order'][j] and h['choice_ids']==[0,1,2,3] and h['choice_ids'][h['action']]==a['assignments'][j]['destination'],'route metadata mapping')
                        route=True
                    else:
                        require(h['job_id'] is None and h['choice_ids']==public['upload_choices'] and h['choice_ids'][h['action']]==a['uplink_job_id'],'upload metadata mapping')
                        upload|=len(h['choice_ids'])>1
                require(len(t0['heads'])==len(t['heads']),'head count changed');traces.append(t)
                if route and upload:break
                if len(prefix)>=spec['max_public_rows']:break
        require(route and upload and traces,'prefix lacks affected route/upload coverage')
        passed('record_metadata_no_input_action_logit_or_sampler_change',public_rows=len(prefix),physical_episodes=0)
        context=actor.context(traces[0]['base']);initial_old=old_critic(context);initial_new=critic(context)
        require(torch.allclose(initial_old,initial_new,atol=1e-5,rtol=1e-5),'physical initial V not preserved within float32 tolerance')
        passed('initial_physical_value_roundoff',absolute_error_ms=float((initial_new-initial_old).abs().detach()),atol_ms=1e-5,rtol=1e-5)
        # Single synthetic derivative target, explicitly not a physical reward.
        target=torch.tensor(-12345.,dtype=torch.float32);S=cfg.value_unit_ms
        before_actor=snapshot(actor);actor.zero_grad(set_to_none=True)
        loss_ms=.5*(critic(context)-target).square()/(S*S)
        u=critic.value(context.detach()).squeeze(-1);loss_s=.5*(u-target/S).square()
        gradients_ms=torch.autograd.grad(loss_ms,tuple(critic.parameters()),retain_graph=True)
        gradients_s=torch.autograd.grad(loss_s,tuple(critic.parameters()),retain_graph=True)
        old_loss=.5*(old_critic(context)-target).square();old_gradients=torch.autograd.grad(old_loss,tuple(old_critic.parameters()))
        for index,(gm,gs,go) in enumerate(zip(gradients_ms,gradients_s,old_gradients)):
            require(bool(torch.isfinite(gm).all()) and torch.allclose(gm,gs,atol=1e-6,rtol=5e-5),'normalized-u gradient mismatch')
            factor=S if index>=2 else S*S
            require(torch.allclose(gm,go/factor,atol=1e-6,rtol=5e-5),'head/hidden chain-rule scale mismatch')
        counts['autograd_checks']+=3
        require(not any(p.grad is not None and bool(p.grad.ne(0).any()) for p in actor.parameters()),'critic gradient reached actor');assert_state_equal(torch,actor,before_actor)
        # Actual source formula is checked, not merely a parallel toy formula.
        training_tree=ast.parse(checked(root,spec,'methods/v7_route_d_training.py').read_text())
        ppo=next(n for n in training_tree.body if isinstance(n,ast.FunctionDef) and n.name=='ppo_update')
        loss_args=[n.args[0] for n in ast.walk(ppo) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and isinstance(n.func.value,ast.Name) and n.func.value.id=='value_losses' and n.func.attr=='append']
        require(len(loss_args)==1 and ast.dump(loss_args[0],include_attributes=False)==ast.dump(ast.parse("(prediction-r['return']).square()/(cfg.value_unit_ms**2)",mode='eval').body,include_attributes=False),'actual PPO critic loss differs')
        passed('normalized_loss_chain_rule_and_actor_detach',synthetic_target_ms=-12345.,head_gradient_factor=1000,hidden_gradient_factor=1000000,actor_updated=False)
        for changes in ({'family':'C1_BC_JOINT_PPO'},{'value_unit_ms':1},{'value_unit_ms':1000.0},{'schema_hash':'0'*64}):
            bad=dict(spec['logical_configuration'],**changes);rejected=False
            try:training.Config(**bad).validate()
            except ValueError:rejected=True
            require(rejected,'wrong family/unit/config accepted')
        passed('C3_family_integer_SI_unit_and_config_rejections')
        # Exercise real checkpoint helper with one tiny derivative-only Adam
        # step, then no more optimization. This is not a trained candidate.
        critic_optimizer=torch.optim.Adam(critic.parameters(),lr=cfg.lr);actor_optimizer=torch.optim.Adam(actor.parameters(),lr=cfg.lr)
        critic_optimizer.zero_grad(set_to_none=True);(.5*(critic(context)-target).square()/(S*S)).backward();critic_optimizer.step()
        counts['critic_optimizer_audit_steps']+=1;assert_state_equal(torch,actor,before_actor)
        generator=torch.Generator().manual_seed(spec['model_seed']);shuffle=random.Random(spec['model_seed'])
        counters=dict(AUDIT_SYNTHETIC_NOT_EPISODE_TRAINING=True,completed_counter=12)
        payload=training.checkpoint(actor,critic,actor_optimizer,critic_optimizer,cfg,spec['model_seed'],0,
            SimpleNamespace(identity=digest({'synthetic_checkpoint_audit':True})),12,counters,generator,shuffle,'prefix_complete')
        require(payload['value_unit_ms']==1000 and payload['config']['value_unit_ms']==1000,'checkpoint omitted unit')
        cp=output/'AUDIT_SYNTHETIC_NOT_A_TRAINING_CHECKPOINT.pt';training.atomic_torch_save(payload,cp);loaded=torch.load(cp,map_location='cpu',weights_only=True)
        require(loaded['counters']==counters and loaded['completed_episodes']==12 and loaded['stage']=='prefix_complete','checkpoint counter/stage roundtrip')
        require(loaded['critic_optimizer']['state'],'critic Adam state not exercised')
        restored_gen=torch.Generator();restored_gen.set_state(loaded['sampler_rng']);restored_shuffle=random.Random();restored_shuffle.setstate(loaded['shuffle_rng'])
        require(torch.equal(restored_gen.get_state(),generator.get_state()) and restored_shuffle.getstate()==shuffle.getstate(),'sampler/shuffle state roundtrip')
        require(torch.equal(loaded['torch_rng'],torch.get_rng_state()),'global RNG checkpoint roundtrip')
        for k,v in loaded['actor'].items():require(torch.equal(v,actor.state_dict()[k]),'actor checkpoint roundtrip')
        for k,v in loaded['critic'].items():require(torch.equal(v,critic.state_dict()[k]),'critic checkpoint roundtrip')
        counts['synthetic_checkpoint_roundtrips']+=1
        passed('synthetic_owned_checkpoint_optimizer_rng_counter_roundtrip',checkpoint_sha256=sha(cp),synthetic_bookkeeping_completed=12,actual_training_episodes=0)
        boundaries=actual_guard_checks(checked(root,spec,'methods/v7_route_d_training.py'),checked(root,spec,'scripts/v7_route_d_entry.py'))
        passed('absolute_resource_boundaries_and_actual_resume_guards',**boundaries)
        # Use real Collector and real Observer over the SAME paid public prefix,
        # with explicitly synthetic MC rewards and a nonphysical evaluator stub.
        collector=training.SampleCollector(actor,critic,torch.Generator().manual_seed(spec['model_seed']))
        decisions=[]
        for row in prefix:
            public=row['public'];action=collector(public)
            decisions.append(dict(start_ms=public['time_ms'],proposed_action=copy.deepcopy(action),committed=False,committed_ms=None,validated_action=None))
        running=Fraction()
        for i,r in enumerate(collector.records):r['reward']=-Fraction(i+1,8);r['elapsed']=10
        for r in reversed(collector.records):running+=r['reward'];r['return']=float(running)
        observer_output=output/'SYNTHETIC_OBSERVER_FIXTURE';observer_output.mkdir()
        visible_jobs={j['id']:dict(j) for j in prefix[-1]['public']['descriptors']}
        facade=SimpleNamespace(episode=SimpleNamespace(_env=SimpleNamespace(terminated=True,truncated=False,decisions=decisions,jobs=visible_jobs)))
        observer=runtime.RolloutObserver(observer_output,spec['run_id'],permit['source_sha256'],cfg.identity)
        saved_actor=snapshot(actor);saved_critic=snapshot(critic);torch_rng=torch.get_rng_state().clone();python_rng=random.getstate()
        evidence=observer(episode_ordinal=0,entry=dict(AUDIT_SYNTHETIC=True,source_parent=receipt['run_id'],not_a_physical_episode=True),
            records=collector.records,counts={'macro_invocations':len(collector.records)},reward=running,actor=actor,critic=critic,episode=facade)
        assert_state_equal(torch,actor,saved_actor);assert_state_equal(torch,critic,saved_critic)
        require(torch.equal(torch_rng,torch.get_rng_state()) and python_rng==random.getstate(),'observer affected RNG')
        import gzip
        with gzip.open(observer_output/evidence['path'],'rt') as stream:rows=[json.loads(line) for line in stream]
        require(rows[0]['event']=='EPISODE_METADATA' and rows[-1]['event']=='EPISODE_ROLLOUT_COMPLETE','synthetic observer footer missing')
        require(len(rows)==len(collector.records)+2 and rows[-1]['gradient_update_performed'] is False,'synthetic observer row/update count')
        for r,row in zip(collector.records,rows[1:-1]):
            require(row['proposed_action']==r['proposed_action'] and row['decision_start_ms']==r['public_time_ms'],'observer action/time mismatch')
            require(math.isclose(row['stored_joint_entropy'],r['old_entropy'],rel_tol=1e-6,abs_tol=1e-6),'observer entropy mismatch')
            require(row['raw_advantage']==r['return']-r['old_value'],'observer raw advantage not milliseconds')
            for h,rh in zip(r['trace']['heads'],row['heads']):require(rh['action_mapping']['choice_ids']==h['choice_ids'] and rh['mask']==h['mask'].tolist(),'observer metadata/mask mismatch')
        passed('synthetic_observer_full_metadata_probability_advantage_purity',macro_rows=len(collector.records),physical_episodes=0,
            fixture_scope='synthetic rewards/complete facade only; actual first complete C3episode still must verify real200task observer',evidence=evidence)
        status='COMPLETE'
    except BaseException as exc:error=dict(type=type(exc).__name__,message=str(exc));raise
    finally:
        append(journal,dict(event='FINAL',status=status,learning_related_steps=0))
        write(output/'result.json',dict(status=status,error=error,assertions=assertions,audit_counters=counts,
            ordinary_evaluations=1,training_starts=1,physical_episodes=0,training_episodes=0,counterfactual_branches=0,
            environment_steps=0,learning_related_steps=0,location_actions=0,upload_heads=0,upload_proposals=0,no_action_advances=0,
            candidate_model_available=False,scope='C3 affected composite audit only; derivative/test weights and synthetic checkpoint cannot serve as research candidate or real episode evidence'))
    return dict(status=status)


if __name__=='__main__':raise SystemExit('HELD: exact counted C3 affected model audit only')
