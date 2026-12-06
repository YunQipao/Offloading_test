"""One source-sealed V7 platform correctness case; execution NOT authorized here.

Outer runner owns approval, lock, resource enforcement and root budget. This
entrypoint writes ONLY fresh run-owned out files, registering each physical
world/branch durably before construction/propagation. Never train/fit/critic.
"""
import argparse
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path: sys.path.insert(0,str(ROOT))
GENERATOR_SHA = 'dcd9f9f312627738b878b6ceaaec173741d38ce96358e37b9cc03848cf9906a8'
CASES = {'public_boundary':0,'fixed_step':0,'clone_replay':2,'lazy_clone':2,
         'clock_metadata':0,'direct_driver':1,'thin_legacy':0,'actual_clock_run':0}
PAIRS = {('ALL_LOCAL','M0_COMMON')} | {(f,u) for f in ('AVG_EFT','CPU_ONLY','SEPARATE')
    for u in ('M0_COMMON','M1_REMAINING_AIRTIME')}
MODULES = ('__init__','public_bridge','stepping','private_clone','features','clock_config','fixtures','actor_only_baseline')
CALIBRATION = {
 'results/v7/raw/V7_RGB_GRAY_BATCH_1/target/result.json',
 *('results/v7/raw/V7_MOBILENET_CPU_'+mark+'_1/target/'+name+'.json'
   for mark in ('SMOOTH','MIXED','NOISE') for name in ('batch','result'))}

def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def write_json(path,value):
    with path.open('x') as stream:
        json.dump(value,stream,sort_keys=True,allow_nan=False)
        stream.write('\n'); stream.flush(); os.fsync(stream.fileno())

class Journal:
    def __init__(self,out,run_id,case):
        self.out,self.run_id,self.case = out,run_id,case
        self.records=[]; self.attached={}; self.claimed=False; self.passive_actor_calls=0
        self.progress_calls=0
    def event(self,row):
        with (self.out/'registration_progress.jsonl').open('a') as stream:
            stream.write(json.dumps(row,sort_keys=True,allow_nan=False)+'\n')
            stream.flush(); os.fsync(stream.fileno())
    def preallocate(self):
        self.records.append(dict(id=self.run_id+'/ordinary',kind='ordinary',case=self.case))
        self.event(dict(event='REGISTER',**self.records[-1]))
        # Persist directory entry before any config generation or construction.
        fd=os.open(self.out,os.O_RDONLY)
        try: os.fsync(fd)
        finally: os.close(fd)
    def __call__(self,kind,label):
        if kind == 'ordinary':
            if self.claimed: raise RuntimeError('only one ordinary world permitted')
            self.claimed=True
            return self.records[0]['id']
        if kind != 'counterfactual': raise ValueError('registration kind')
        count=sum(r['kind']=='counterfactual' for r in self.records)
        if count >= CASES[self.case]: raise RuntimeError('CF case allowance exceeded')
        row=dict(id=self.run_id+'/cf/'+str(count+1),kind=kind,case=label)
        self.records.append(row); self.event(dict(event='REGISTER',**row))
        return row['id']
    def attach(self,ident,episode):
        if ident not in {r['id'] for r in self.records} or ident in self.attached:
            raise RuntimeError('unregistered/duplicate physical object')
        env=episode._env
        self.attached[ident]=dict(episode=episode,start_steps=env.environment_steps,
            start_ticks=env.physical_ticks,start_location=env.location_heads,
            start_decisions=len(env.decisions),start_holding=env.holding,
            seen_steps=env.environment_steps,seen_invocations=env.controller_invocations,noop=0)
        self.event(dict(event='ATTACH',id=ident,start_ms=env.t,
            inherited_environment_steps=env.environment_steps,inherited_ticks=env.physical_ticks))
    def sample(self):
        rows=[]
        for ident,item in self.attached.items():
            env=item['episode']._env
            steps=env.environment_steps-item['seen_steps']
            if steps and env.controller_invocations == item['seen_invocations']: item['noop']+=steps
            item['seen_steps']=env.environment_steps; item['seen_invocations']=env.controller_invocations
            decisions=env.decisions[item['start_decisions']:]
            ticks=env.physical_ticks-item['start_ticks']
            # Failure can occur between finalized boundaries. Never transition
            # or call episode_result merely to salvage accounting in finally.
            closed=env.t >= env.cfg['arrival_window_ms']
            physical_status='COMPLETE' if env.terminated else 'CENSORED' if env.truncated and closed else 'INCOMPLETE_WORKLOAD' if env.truncated else 'RUNNING'
            continuation_reward = -Fraction(env.holding-item['start_holding'], len(env.jobs))
            rows.append(dict(id=ident,environment_steps=env.environment_steps-item['start_steps'],
                location_actions=env.location_heads-item['start_location'],
                upload_heads=len(decisions),
                upload_proposals=sum(d['proposed_action']['uplink_job_id'] is not None for d in decisions),
                nonNone_upload_proposals=sum(d['proposed_action']['uplink_job_id'] is not None for d in decisions),
                no_action_advances=item['noop'],actualphysicalticks=ticks,
                propagated=bool(ticks),status=physical_status,complete=env.terminated,censored=env.truncated,
                all_required_jobs=len(env.jobs),holding_job_ms=float(env.holding),
                mean_flow_ms=float(env.holding/len(env.jobs)) if env.terminated else None,
                restricted_mean_lower_bound_ms=float(env.holding/len(env.jobs)) if closed else None,
                continuation_reward_numerator=continuation_reward.numerator,
                continuation_reward_denominator=continuation_reward.denominator,
                guard_policy_cleared=env.public_policy_guard.policy is None,
                unfinished_job_ids=[jid for jid,j in env.jobs.items() if j['usable_ms'] is None],
                boundary_finalized=env.boundary_finalized))
        return rows
    def summary(self):
        rows=self.sample()
        keys=('environment_steps','location_actions','upload_heads','upload_proposals','no_action_advances','actualphysicalticks')
        return dict(**{key:sum(r[key] for r in rows) for key in keys},
            ordinary_registered=1,counterfactual_registered_ids=[r['id'] for r in self.records if r['kind']=='counterfactual'],
            actualrollouts=sum(r['propagated'] for r in rows),physical_worlds_initialized=len(rows),
            passive_actor_comparisons=self.passive_actor_calls,physical_worlds=rows,
            completion_scope='per-world status; INITIALIZED/RUNNING is never COMPLETE',
            all_propagated_worlds_complete=any(r['propagated'] for r in rows) and all(r['complete'] for r in rows if r['propagated']))
    def progress(self):
        rows=self.sample(); self.progress_calls+=1
        if self.progress_calls % 128 == 0: self.event(dict(event='PROGRESS',worlds=rows))

def main():
    if not __debug__: raise RuntimeError('invariants require nonoptimized Python')
    parser=argparse.ArgumentParser(); parser.add_argument('spec',type=Path); parser.add_argument('out',type=Path)
    args=parser.parse_args(); spec=json.loads(args.spec.read_text())
    if spec.get('launch_authorized') is not True: raise RuntimeError('execution gate closed')
    if (spec.get('phase'),spec.get('operation')) != ('V7','platform_check'): raise ValueError('operation')
    case=spec['case']
    if case not in CASES: raise ValueError('case whitelist')
    if (spec.get('physical_episodes'),spec.get('ordinary_units'),spec.get('counterfactual_branches'),spec.get('training_starts'),spec.get('training_steps')) != (1,1,CASES[case],0,0): raise ValueError('case allocation')
    if (spec.get('cpu_limit_seconds'),spec.get('wall_limit_seconds'),spec.get('memory_mib'),spec.get('logical_cpus')) != (90,120,1024,1): raise ValueError('outer resource ceilings')
    if type(spec['seed']) is not int or not 710301 <= spec['seed'] <= 710314: raise ValueError('development-only seed range')
    pair=(spec['family'],spec['upload_rule'])
    if pair not in PAIRS: raise ValueError('one of seven baseline pairs required')
    if case == 'actual_clock_run' and pair not in {('ALL_LOCAL','M0_COMMON'),('AVG_EFT','M0_COMMON')}: raise ValueError('actual actor scope')
    from scripts.v7_application_benchmark import verify_source_manifest
    verify_source_manifest(spec,ROOT)
    required={'scripts/v7_platform_check.py'} | {'simulator/v7_platform/'+m+'.py' for m in MODULES} | CALIBRATION
    if not required <= set(spec['source_inputs']): raise ValueError('platform/calibration source seal incomplete')
    if spec['generator_source_sha256'] != GENERATOR_SHA: raise ValueError('frozen five-dependency generator required')
    if digest(spec['source_inputs']) != spec['source_sha256']: raise ValueError('complete source seal')
    args.out.mkdir(parents=True,exist_ok=False)
    write_json(args.out/'run_spec.json',spec)
    journal=Journal(args.out,spec['run_id'],case); journal.preallocate()
    status='FAILED'; detail=None
    try:
        from simulator.v7_application_workload import build_application,private_config_to_wire
        from simulator.v7_platform.actor_only_baseline import ActorOnlyBaseline
        from simulator.v7_platform.clock_config import with_clock
        from simulator.v7_platform.stepping import JointEpisode
        from simulator.v7_platform.fixtures import run_case,direct_driver_equivalence,baseline_public_stream_equivalence
        # Registration already fsynced; no metadata changes to the frozen FIXED generator.
        config=build_application(spec['seed'],'MOBILENET',.6,20,10,record_trace=True,generator_source_sha256=GENERATOR_SHA)
        write_json(args.out/'physical_config_recipe.json',private_config_to_wire(config,generator_source_sha256=GENERATOR_SHA))
        factory=lambda: ActorOnlyBaseline(*pair)
        if case == 'direct_driver': detail=direct_driver_equivalence(config,factory,journal)
        elif case == 'thin_legacy': detail=baseline_public_stream_equivalence(config,*pair,journal)
        elif case == 'actual_clock_run':
            ident=journal('ordinary',case)
            actual=with_clock(config,'ACTUAL_WALL')
            write_json(args.out/'actual_config_recipe.json',private_config_to_wire(actual,generator_source_sha256=GENERATOR_SHA))
            episode=JointEpisode(actual); journal.attach(ident,episode); actor=factory()
            while not (episode._env.terminated or episode._env.truncated):
                episode.step(actor); journal.progress()
            if not episode._env.terminated: raise AssertionError('actual-clock run censored; full-completion check failed')
            detail=dict(interface_only=True,net_gain_claim=False,result=episode._env.episode_result())
        else: detail=run_case(case,config,factory,journal)
        status='PASS'
    except BaseException as error:
        detail=dict(error_type=type(error).__name__,error=str(error))
        raise
    finally:
        try:
            summary=journal.summary()
        except BaseException as accounting_error:
            # Preserve both errors without fabricating absent counters. If the
            # case already failed, its pending exception must remain primary.
            failure=dict(status='FAILED',case=case,detail=detail,
                accounting_error=dict(error_type=type(accounting_error).__name__,
                    error=str(accounting_error)),execution_status='UNKNOWN_ACCOUNTING_FAILURE')
            journal.event(dict(event='FINAL_ACCOUNTING_FAILED',**failure))
            write_json(args.out/'result.json',failure)
            if status == 'PASS': raise
        else:
            journal.event(dict(event='FINAL',status=status,summary=summary))
            write_json(args.out/'result.json',dict(status=status,case=case,detail=detail,execution=summary,
                **{k:summary[k] for k in ('environment_steps','location_actions','upload_heads','upload_proposals','no_action_advances','actualphysicalticks','counterfactual_registered_ids','actualrollouts')}))

if __name__ == '__main__': main()
