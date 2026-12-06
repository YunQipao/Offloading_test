"""Review-only Route D source. CLI cannot launch; exact reviewed runner required.

ONE config/ONE model seed per run_one call. No automatic multi-seed execution.
No reward shaping, clone, selected-route Q labels or sealed input support.
"""
import argparse
import copy
from dataclasses import asdict, dataclass
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import random
import time

import torch
from torch import nn
from torch.distributions import Categorical

from methods.v7_route_d_model import JointActor, PublicCritic, PublicFeatures, SCHEMA_HASH

CELLS = tuple((app,rho) for app in ('MOBILENET','GRAY') for rho in (.2,.6,.9))


def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()


@dataclass(frozen=True)
class Config:
    family: str = 'C3_BC_JOINT_PPO_VALUE_SECONDS'
    max_episodes: int = 240
    bc_epochs: int = 10
    bc_batch: int = 256
    ppo_epochs: int = 4
    ppo_batch: int = 128
    lr: float = 3e-4
    clip: float = .2
    value_coefficient: float = .5
    entropy_coefficient: float = .005
    grad_norm: float = .5
    gamma: float = 1.
    gae_lambda: float = 1.
    value_unit_ms: int = 1000
    schema_hash: str = SCHEMA_HASH
    def validate(self):
        if self.family not in ('C3_BC_JOINT_PPO_VALUE_SECONDS','C4_SCRATCH_JOINT_PPO_VALUE_SECONDS'): raise ValueError('family')
        if type(self.value_unit_ms) is not int or self.value_unit_ms!=1000: raise ValueError('fixed SI milliseconds per second only')
        fixed=Config(family=self.family)
        if self != fixed: raise ValueError('changed logical configuration requires new review')
    @property
    def identity(self): return digest(asdict(self))


@dataclass(frozen=True)
class Permit:
    launch_gate: bool = False
    learning_ready: bool = False
    exact_source_manifest: str = ''
    config_hash: str = ''
    source_review_A: str = ''
    source_review_B: str = ''
    resource_receipt: str = ''
    runner_run_id: str = ''
    steps_available: int = 0
    cpu_seconds_available: float = 0
    def require(self,cfg):
        if not (self.launch_gate and self.learning_ready): raise PermissionError('training held')
        if self.config_hash != cfg.identity: raise PermissionError('config not sealed')
        if not all((self.exact_source_manifest,self.source_review_A,self.source_review_B,
                    self.resource_receipt,self.runner_run_id)): raise PermissionError('missing exact external gates')
        if self.steps_available<=0 or self.cpu_seconds_available<=0: raise PermissionError('budget')
        # These references are NOT approvals this module can issue. External
        # charged runner verifies actual hashes, locks, CPU/RSS, starts and ledger.


class Journal:
    """Run-owned append-only evidence; no record is an approval or receipt."""
    def __init__(self,path): self.path=Path(path)
    def append(self,event,**fields):
        line=json.dumps(dict(event=event,**fields),sort_keys=True,allow_nan=False)+'\n'
        with self.path.open('a',encoding='utf-8') as f:
            f.write(line);f.flush();os.fsync(f.fileno())


class Enrollment:
    """Read only explicitly PUBLIC enrollment files, never glob confirmation."""
    def __init__(self,mobilenet_path,gray_path):
        expected=('train_validation_seed_pools.json','train_validation_gray_amendment.json')
        self.hashes=[]; self.groups={split:{cell:[] for cell in CELLS} for split in ('training','validation')}
        all_seeds=set()
        for path,name,app in zip((mobilenet_path,gray_path),expected,('MOBILENET','GRAY')):
            path=Path(path)
            if path.name!=name: raise ValueError('explicit PUBLIC pool paths only')
            content=path.read_bytes(); data=json.loads(content)
            if not data.get('status','').startswith('PUBLIC_'): raise ValueError('nonpublic pool')
            self.hashes.append(hashlib.sha256(content).hexdigest())
            for split in self.groups:
                for entry in data[split]:
                    cell=(entry['application'],entry['rho']); seed=entry['seed']
                    if cell not in CELLS or cell[0]!=app or type(seed) is not int or seed in all_seeds:
                        raise ValueError('pool membership/disjointness')
                    all_seeds.add(seed);self.groups[split][cell].append(dict(entry))
        if any(len(v)<162 for v in self.groups['training'].values()): raise ValueError('insufficient disjoint training streams')
        if any(not v for v in self.groups['validation'].values()): raise ValueError('missing validation cell')

    @property
    def identity(self): return digest(self.hashes)
    def teacher_schedule(self):
        return [dict(self.groups['training'][cell][i]) for i in range(2) for cell in CELLS]
    def schedule(self,replica):
        if replica not in range(4): raise ValueError('three candidates plus one scratch diagnostic')
        # First two worlds/cell reserved for teacher; 40 distinct worlds/cell/replica.
        offset=2+40*replica
        return [dict(self.groups['training'][cell][offset+i]) for i in range(40) for cell in CELLS]


def fixed_public(public):
    law=public['public_model']
    if law['v6_cost_regime']!='FIXED_5MS' or law['fixed_reference_stage_budgets_ms']!=[4,1]:
        raise ValueError('training collector forbidden under ACTUAL_CLOCK')
    # Public contains no seed or private config; helper deliberately accepts no info.


class SampleCollector:
    """TRAIN-ONLY callback; all evaluator rewards enter after callback returns."""
    def __init__(self,actor,critic,generator):
        self.actor,self.critic,self.generator=actor,critic,generator
        self.features=PublicFeatures();self.records=[];self.previous=None;self.seen=set()
    def __call__(self,public):
        fixed_public(public)
        with torch.no_grad():
            action,trace,lp,entropy,valid,context=self.actor.decide(public,self.features,
                greedy=False,generator=self.generator,record=True)
            value=float(self.critic(context).item())
        selected=action['uplink_job_id']
        transition=('noop' if selected==self.previous else 'pause' if selected is None else
                    'switch' if self.previous is not None else 'resume' if selected in self.seen else 'start')
        self.records.append(dict(trace=trace,old_logp=float(lp.item()),old_value=value,
                                 proposed_upload=selected,proposal_transition=transition,
                                 valid_heads=valid,reward=Fraction(0),elapsed=0,
                                 proposed_action=copy.deepcopy(action),public_time_ms=public['time_ms'],
                                 old_entropy=float(entropy.item())))
        if selected is not None: self.seen.add(selected)
        self.previous=selected
        return action


def run_training_episode(episode,collector,budget_tick):
    """Exact reward aggregation; complete episodes only, no censoring bootstrap."""
    total,prefix=Fraction(0),Fraction(0); elapsed=0; advances=0; ticks=0; noops=0
    while True:
        before=len(collector.records)
        reward,terminated,truncated,info=episode.step(collector)
        if not isinstance(reward,Fraction): raise TypeError('exact whole-holding reward required')
        new=len(collector.records)-before
        if new>1: raise ValueError('platform advance invoked multiple actors; attribution review required')
        total+=reward;advances+=1;ticks+=info['physical_ticks'];noops+=int(new==0)
        elapsed+=info['elapsed_ms']
        if collector.records:
            record=collector.records[-1]
            record['reward']+=reward+prefix;prefix=Fraction(0);record['elapsed']+=info['elapsed_ms']
        else: prefix+=reward
        budget_tick(1)  # every public advance, even no-invocation/no-action
        if truncated: raise RuntimeError('CENSORED: preserve partial holding; no terminal-zero PPO update')
        if terminated: break
    running=Fraction(0)
    for record in reversed(collector.records):
        running+=record['reward'];record['return']=float(running)
    if collector.records and running!=total: raise AssertionError('macro reward identity')
    counts=dict(public_advances=advances,physical_ticks=ticks,noop_advances=noops,
                macro_invocations=len(collector.records),elapsed_ms=elapsed,
                proposed_upload_none=sum(r['proposed_upload'] is None for r in collector.records),
                proposed_upload_changes=sum(r['proposal_transition']!='noop' for r in collector.records),
                proposed_pauses=sum(r['proposal_transition']=='pause' for r in collector.records),
                proposed_resumes=sum(r['proposal_transition']=='resume' for r in collector.records),
                location_heads=sum(h['kind']=='route' for r in collector.records for h in r['trace']['heads']),
                upload_heads=sum(h['kind']=='upload' for r in collector.records for h in r['trace']['heads']),
                forced_heads=sum(h['forced'] for r in collector.records for h in r['trace']['heads']),
                actor_valid_transitions=sum(r['valid_heads']>0 for r in collector.records),
                nonforced_heads=sum(r['valid_heads'] for r in collector.records),
                eligible_job_competition=sum(h['kind']=='upload' and len(h['mask'])>=3 for r in collector.records for h in r['trace']['heads']))
    return collector.records,counts,total


def collect_teacher_data(enrollment,episode_factory,actor,journal,permit,artifact_path):
    """Twelve ordinary parents, no CF or oracle. Caller reserves each ordinary ID.

    episode_factory(entry,purpose) is a reviewed runner adapter returning JointEpisode;
    it owns private config/seed and accounting, neither is passed to actor.
    Teacher is exactly fresh ActorOnlyBaseline('AVG_EFT','M0_COMMON').
    """
    permit.require(Config())  # external runner additionally reserves each ordinary parent
    from simulator.v7_platform.actor_only_baseline import ActorOnlyBaseline
    dataset=[]
    for ordinal,entry in enumerate(enrollment.teacher_schedule()):
        journal.append('teacher_started',ordinal=ordinal,enrollment=entry,ordinary_charge=1,counterfactual_charge=0)
        teacher,features=ActorOnlyBaseline('AVG_EFT','M0_COMMON'),PublicFeatures(); current=[]
        def callback(public):
            fixed_public(public); action=teacher(public)
            with torch.no_grad():
                _,trace,_,_,_,_=actor.decide(public,features,forced=action,record=True)
            current.append(trace)
            return action
        episode=episode_factory(entry,'ordinary_teacher_data')
        total=Fraction(0); advances=0
        try:
            while True:
                reward,done,truncated,info=episode.step(callback);total+=reward;advances+=1
                if truncated: raise RuntimeError('censored teacher data; no full-value label')
                if done: break
            dataset.extend(current)
            journal.append('teacher_complete',ordinal=ordinal,advances=advances,macro_rows=len(current),
                           reward_num=total.numerator,reward_den=total.denominator)
        except BaseException as exc:
            journal.append('teacher_failed',ordinal=ordinal,advances=advances,error=type(exc).__name__);raise
    payload=dict(schema_hash=SCHEMA_HASH,enrollment_hash=enrollment.identity,
                 teacher='AVG_EFT/M0_COMMON',completed_parent_episodes=12,
                 source_manifest=permit.exact_source_manifest,records=dataset)
    atomic_torch_save(payload,artifact_path)
    return payload


def behavior_clone(actor,dataset,optimizer,cfg,rng,counters):
    """Teacher action cross-entropy; separate route/upload normalization."""
    if not dataset: raise ValueError('empty BC data')
    for epoch in range(cfg.bc_epochs):
        order=list(range(len(dataset)));rng.shuffle(order)
        for start in range(0,len(order),cfg.bc_batch):
            route,upload=[],[]
            for idx in order[start:start+cfg.bc_batch]:
                trace=dataset[idx];ctx=actor.context(trace['base'])
                for h in trace['heads']:
                    if h['forced']: continue
                    dist=Categorical(logits=actor.logits(ctx,h['rows'],h['mask'],h['kind']))
                    loss=-dist.log_prob(torch.tensor(h['action']))
                    (route if h['kind']=='route' else upload).append(loss)
            groups=[torch.stack(xs).mean() for xs in (route,upload) if xs]
            if not groups: continue
            loss=torch.stack(groups).mean();optimizer.zero_grad(set_to_none=True);loss.backward()
            norm=nn.utils.clip_grad_norm_(actor.parameters(),cfg.grad_norm)
            if not torch.isfinite(norm): raise FloatingPointError('BC gradient')
            if float(norm)>0:
                optimizer.step();counters['bc_actor_updates']+=1
            counters['bc_nonforced_heads']+=len(route)+len(upload)


def ppo_update(actor,critic,records,actor_optimizer,critic_optimizer,cfg,rng,counters):
    if getattr(critic,'value_unit_ms',None)!=cfg.value_unit_ms or cfg.value_unit_ms!=1000:
        raise ValueError('critic/config unit mismatch; legacy raw-ms critic forbidden')
    if not records: return
    valid=[r for r in records if r['valid_heads']>0]
    advantages=[r['return']-r['old_value'] for r in valid]
    mean=sum(advantages)/len(advantages) if advantages else 0
    variance=sum((a-mean)**2 for a in advantages)/len(advantages) if advantages else 0
    scale=max(math_sqrt(variance),1e-8)
    order=list(range(len(records)))
    for epoch in range(cfg.ppo_epochs):
        rng.shuffle(order)
        for start in range(0,len(order),cfg.ppo_batch):
            policy_losses,value_losses,entropies=[],[],[]
            for idx in order[start:start+cfg.ppo_batch]:
                r=records[idx];ctx=actor.context(r['trace']['base'])
                prediction=critic(ctx)  # critic detaches encoder; no critic-only actor updates
                value_losses.append((prediction-r['return']).square()/(cfg.value_unit_ms**2))
                if not r['valid_heads']: continue
                lp,entropy,n=actor.evaluate(r['trace'])
                if n!=r['valid_heads']: raise AssertionError('forced-head count drift')
                logratio=lp-r['old_logp'];ratio=torch.exp(logratio)
                if not torch.isfinite(ratio): raise FloatingPointError('joint PPO ratio overflow')
                advantage=(r['return']-r['old_value']-mean)/scale
                policy_losses.append(-torch.minimum(ratio*advantage,ratio.clamp(1-cfg.clip,1+cfg.clip)*advantage))
                entropies.append(entropy)
                counters['ppo_clip_observations']+=int(abs(float(ratio.detach())-1)>cfg.clip)
                counters['ppo_ratio_observations']+=1
                counters['ppo_joint_kl_sum']+=float(((ratio-1)-logratio).detach())
            if policy_losses:
                objective=torch.stack(policy_losses).mean()-cfg.entropy_coefficient*torch.stack(entropies).mean()
                actor_optimizer.zero_grad(set_to_none=True);objective.backward()
                norm=nn.utils.clip_grad_norm_(actor.parameters(),cfg.grad_norm)
                if not torch.isfinite(norm): raise FloatingPointError('Actor gradient')
                if float(norm)>0:
                    actor_optimizer.step();counters['ppo_actor_updates']+=1
            if value_losses:
                objective=cfg.value_coefficient*torch.stack(value_losses).mean()
                critic_optimizer.zero_grad(set_to_none=True);objective.backward()
                norm=nn.utils.clip_grad_norm_(critic.parameters(),cfg.grad_norm)
                if not torch.isfinite(norm): raise FloatingPointError('Critic gradient')
                critic_optimizer.step();counters['critic_updates']+=1


def math_sqrt(x): return x**.5


def atomic_torch_save(payload,path):
    path=Path(path);tmp=path.with_name(path.name+'.pending')
    with tmp.open('wb') as f:
        torch.save(payload,f);f.flush();os.fsync(f.fileno())
    os.replace(tmp,path)
    fd=os.open(str(path.parent),os.O_RDONLY)
    try: os.fsync(fd)
    finally: os.close(fd)


def checkpoint(actor,critic,actor_optimizer,critic_optimizer,cfg,model_seed,replica,
               enrollment,completed,counters,generator,rng,stage):
    return dict(schema_hash=SCHEMA_HASH,config=asdict(cfg),config_hash=cfg.identity,
        model_seed=model_seed,replica=replica,enrollment_hash=enrollment.identity,stage=stage,
        completed_episodes=completed,counters=dict(counters),value_unit_ms=cfg.value_unit_ms,
        critic_coordinate='seconds network; physical-ms forward and actor advantages',actor=actor.state_dict(),critic=critic.state_dict(),
        actor_optimizer=actor_optimizer.state_dict(),critic_optimizer=critic_optimizer.state_dict(),
        sampler_rng=generator.get_state(),shuffle_rng=rng.getstate(),torch_rng=torch.get_rng_state())


def _require_sha256(value,label):
    if not isinstance(value,str) or len(value)!=64 or any(c not in '0123456789abcdef' for c in value):
        raise ValueError('expected sealed SHA256: '+label)


def load_actor_only(path,*,expected_config_hash,expected_source_manifest,expected_artifact_sha256):
    """Trusted local actor only; caller supplies all independently sealed identities.

    File identity is checked before torch deserialization. No critic, optimizer
    or trainer state is constructed/loaded. A present hash is not authentication.
    """
    from methods.v7_route_d_model import ActorOnlyPolicy
    for value,label in ((expected_config_hash,'config'),(expected_source_manifest,'source'),
                        (expected_artifact_sha256,'artifact')):
        _require_sha256(value,label)
    path=Path(path)
    if hashlib.sha256(path.read_bytes()).hexdigest()!=expected_artifact_sha256:
        raise ValueError('actor artifact bytes differ from sealed identity')
    payload=torch.load(path,map_location='cpu',weights_only=True)
    if set(payload)!={'schema_hash','actor','config_hash','source_manifest'} or payload['schema_hash']!=SCHEMA_HASH:
        raise ValueError('actor export schema')
    if (payload['config_hash'],payload['source_manifest']) != (expected_config_hash,expected_source_manifest):
        raise ValueError('actor config/source lineage differs')
    actor=JointActor();actor.load_state_dict(payload['actor'],strict=True)
    return ActorOnlyPolicy(actor)


def export_actor(actor,cfg,path,*,source_manifest):
    _require_sha256(source_manifest,'source')
    atomic_torch_save(dict(schema_hash=SCHEMA_HASH,config_hash=cfg.identity,
        source_manifest=source_manifest,actor=actor.state_dict()),path)


def run_one(*,cfg,permit,model_seed,replica,enrollment,teacher_data,episode_factory,
            output_dir,resume=None,prefix_episodes=None,stop_after_episode=None,rollout_observer=None):
    """One charged start. Caller enforces wait4/affinity/RSS, locks and fsynced ledger.

    prefix_episodes=12 is a runtime checkpoint boundary, not changed cfg/horizon.
    Resume is episode-boundary-only and itself another externally charged start.
    No validation runs, sealed inputs or next-seed loops are launched here.
    """
    cfg.validate();permit.require(cfg)
    if model_seed==7308001: raise ValueError('Drev1 requires fresh seed; archived D0 seed forbidden')
    if type(model_seed) is not int or model_seed in {x['seed'] for split in enrollment.groups.values() for v in split.values() for x in v}:
        raise ValueError('model initialization seed must be separate from environment seeds')
    if (cfg.family=='C3_BC_JOINT_PPO_VALUE_SECONDS' and replica not in (0,1,2)) or (cfg.family=='C4_SCRATCH_JOINT_PPO_VALUE_SECONDS' and replica!=3):
        raise ValueError('replica/family enrollment')
    if prefix_episodes not in (None,12): raise ValueError('only predeclared same-config prefix12')
    if prefix_episodes is not None and (replica!=0 or resume is not None): raise ValueError('prefix only initial C3seed0')
    if stop_after_episode not in (None,12,100,120,200,240): raise ValueError('finite resource stop boundaries only')
    if prefix_episodes is not None and stop_after_episode is not None: raise ValueError('one resource stop selector only')
    if rollout_observer is not None and not callable(rollout_observer): raise TypeError('observer must be callable')
    if cfg.family=='C3_BC_JOINT_PPO_VALUE_SECONDS':
        if not teacher_data or (teacher_data.get('schema_hash'),teacher_data.get('enrollment_hash'),
            teacher_data.get('teacher'),teacher_data.get('completed_parent_episodes')) != (SCHEMA_HASH,enrollment.identity,'AVG_EFT/M0_COMMON',12):
            raise ValueError('causal teacher data schema/lineage')
        if not teacher_data.get('source_manifest'): raise ValueError('missing teacher source identity')
    output_dir=Path(output_dir);output_dir.mkdir(parents=True,exist_ok=True)
    journal=Journal(output_dir/'progress.jsonl')
    journal.append('start',run_id=permit.runner_run_id,config_hash=cfg.identity,model_seed=model_seed,
                   replica=replica,enrollment_hash=enrollment.identity,resume=bool(resume),training_start_charge=1)
    with torch.random.fork_rng(devices=[]):
        torch.manual_seed(model_seed);actor,critic=JointActor(),PublicCritic()
    actor_optimizer=torch.optim.Adam(actor.parameters(),lr=cfg.lr)
    critic_optimizer=torch.optim.Adam(critic.parameters(),lr=cfg.lr)
    generator=torch.Generator(device='cpu').manual_seed(model_seed)
    rng=random.Random(model_seed)
    counters=dict(bc_actor_updates=0,bc_nonforced_heads=0,ppo_actor_updates=0,critic_updates=0,
                  ppo_clip_observations=0,ppo_ratio_observations=0,ppo_joint_kl_sum=0.,
                  public_advances=0,physical_ticks=0,noop_advances=0,macro_invocations=0,
                  location_heads=0,upload_heads=0,forced_heads=0,actor_valid_transitions=0,
                  nonforced_heads=0,eligible_job_competition=0,elapsed_ms=0,
                  proposed_upload_none=0,proposed_upload_changes=0,proposed_pauses=0,proposed_resumes=0)
    completed=0;cpu_start=time.process_time();local_steps=0
    def save(stage):
        payload=checkpoint(actor,critic,actor_optimizer,critic_optimizer,cfg,model_seed,replica,
                           enrollment,completed,counters,generator,rng,stage)
        atomic_torch_save(payload,output_dir/'checkpoint.pt')
    def tick(steps):
        nonlocal local_steps
        local_steps+=steps
        if local_steps>permit.steps_available or time.process_time()-cpu_start>permit.cpu_seconds_available:
            raise RuntimeError('local budget ceiling; external runner owns whole descendant accounting')
    try:
        if resume:
            payload=torch.load(resume,map_location='cpu',weights_only=False)  # trusted OWN checkpoint only
            if (payload['config_hash'],payload['schema_hash'],payload['model_seed'],payload['replica'],payload['enrollment_hash']) != (cfg.identity,SCHEMA_HASH,model_seed,replica,enrollment.identity):
                raise ValueError('checkpoint lineage differs')
            if payload.get('value_unit_ms')!=1000 or payload['config'].get('value_unit_ms')!=1000:
                raise ValueError('raw-ms/unknown-unit critic checkpoint cannot resume Drev1')
            if payload['stage'] not in ('episode_boundary','prefix_complete'): raise ValueError('not resumable boundary')
            actor.load_state_dict(payload['actor']);critic.load_state_dict(payload['critic'])
            actor_optimizer.load_state_dict(payload['actor_optimizer']);critic_optimizer.load_state_dict(payload['critic_optimizer'])
            generator.set_state(payload['sampler_rng']);rng.setstate(payload['shuffle_rng']);torch.set_rng_state(payload['torch_rng'])
            completed=payload['completed_episodes'];counters=payload['counters']
        else:
            if cfg.family=='C3_BC_JOINT_PPO_VALUE_SECONDS': behavior_clone(actor,teacher_data['records'],actor_optimizer,cfg,rng,counters)
            export_actor(actor,cfg,output_dir/'bc_only_actor.pt' if cfg.family=='C3_BC_JOINT_PPO_VALUE_SECONDS' else output_dir/'scratch_initial_actor.pt',source_manifest=permit.exact_source_manifest)
            # Keep PPO optimizer state identical in C1/C2: BC initializes weights only.
            actor_optimizer=torch.optim.Adam(actor.parameters(),lr=cfg.lr)
            save('episode_boundary')
        target=stop_after_episode if stop_after_episode is not None else (12 if prefix_episodes is not None else cfg.max_episodes)
        if not completed < target <= cfg.max_episodes: raise ValueError('resource boundary must advance clean episodes within unchanged240 horizon')
        schedule=enrollment.schedule(replica)
        while completed<target:
            entry=schedule[completed]
            journal.append('episode_started',episode_ordinal=completed,enrollment=entry,training_episode_charge=1)
            collector=SampleCollector(actor,critic,generator)
            # Only this injected runner-side factory sees the env seed/config.
            episode=episode_factory(entry,'training')
            records,counts,reward=run_training_episode(episode,collector,tick)
            if rollout_observer is not None:
                observer_evidence=rollout_observer(episode_ordinal=completed+1,entry=entry,records=records,
                    counts=counts,reward=reward,actor=actor,critic=critic,episode=episode)
                journal.append('rollout_persisted',episode_ordinal=completed+1,evidence=observer_evidence)
            ppo_update(actor,critic,records,actor_optimizer,critic_optimizer,cfg,rng,counters)
            for key,value in counts.items(): counters[key]+=value
            completed+=1;save('episode_boundary')
            journal.append('episode_complete',completed=completed,counters=counters,
                           exact_reward_num=reward.numerator,exact_reward_den=reward.denominator,
                           local_partial_cpu_seconds=time.process_time()-cpu_start)
        export_actor(actor,cfg,output_dir/'ppo_actor.pt',source_manifest=permit.exact_source_manifest)
        save('prefix_complete' if target<cfg.max_episodes else 'complete')
        journal.append('stop',status='PREFIX_COMPLETE' if target<cfg.max_episodes else 'COMPLETE',completed=completed,resource_stop_target=target,logical_horizon=cfg.max_episodes)
        return dict(completed=completed,config_hash=cfg.identity,counters=counters,resource_stop_target=target,logical_horizon=cfg.max_episodes)
    except BaseException as exc:
        # Do NOT overwrite last clean episode-boundary checkpoint with a partial
        # episode. Failed STARTED episode must be inspected; no silent replay.
        journal.append('failed',completed_clean_episodes=completed,local_steps_including_partial=local_steps,
                       error=type(exc).__name__,resume_requires_failed_episode_reconciliation=True)
        raise


def joint_episode_from_runner_config(config,*,seed):
    """Runner-side adapter only; private inputs never become actor fields."""
    from simulator.v7_platform.stepping import JointEpisode
    return JointEpisode(config,seed=seed)


def main():
    parser=argparse.ArgumentParser(description='Review-only Route D; no direct launch implementation')
    parser.add_argument('--launch-gate',action='store_true',default=False)
    args=parser.parse_args()
    if not args.launch_gate: raise SystemExit('HELD: launch_gate=false; no training or data generation')
    raise SystemExit('HELD: use exact independently reviewed charged runner with Permit; CLI cannot authorize itself')


if __name__=='__main__': main()
