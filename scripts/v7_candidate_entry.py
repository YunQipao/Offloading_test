"""Proposed one-parent candidate evaluation; requires exact external runner.

No training, CF, parameter sweep, future-state actor input, or self-approval.
"""
from fractions import Fraction
from pathlib import Path
import json, os, math, hashlib

def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def append(path,row):
    with path.open('a') as f:
        f.write(json.dumps(row,sort_keys=True,allow_nan=False)+'\n');f.flush();os.fsync(f.fileno())

def exclusive(path,row):
    with path.open('x') as f:
        json.dump(row,f,sort_keys=True,allow_nan=False);f.write('\n');f.flush();os.fsync(f.fileno())

def finite_evidence(x):
    if isinstance(x,float) and not math.isfinite(x):return {'nonfinite':str(x)}
    if isinstance(x,dict):return {str(k):finite_evidence(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [finite_evidence(v) for v in x]
    return x

# SOURCE-ONLY OPTIONAL OBSERVER PROPOSAL; not launch permission.
FAILURE_TRACE_RUN_ID = 'V7_DIAG_B_RIDGE_MN06_FIXED_PUBLIC_PREFIX300_1'

def failure_trace_guard(spec):
    enabled = spec.get('failure_trace_probe', False)
    if type(enabled) is not bool: raise ValueError('diagnostic flag must be bool')
    if not enabled: return False
    expected = dict(run_id=FAILURE_TRACE_RUN_ID, policy='ROUTE_B', b_variant='RIDGE',
        application='MOBILENET', rho=.6, clock='FIXED_5MS', seed=783974200425960,
        split='validation', public_pool_path='research/v7/train_validation_seed_pools.json',
        artifact_path='results/v7/raw/V7_B_FULL20_RIDGE_1/target/fit/artifact.json',
        artifact_sha256='1b9e8dcf85d543b351805b6f58692f03c308ab7e3f44e7a9c0e73c46110555c3',
        training_config_hash='2036c6218c728442574ac51c514627e00bbd727e1e49baa5d844f2c80f282365',
        training_source_hash='550b9bf2473b151a56dadb3b0d33f5bc1bc3682a2e2248e0c384a01bf6e17256',
        training_model_seed=None, max_learning_related_steps=300,
        physical_episodes=1, ordinary_units=1, counterfactual_branches=0, training_starts=0,
        generator_source_sha256='dcd9f9f312627738b878b6ceaaec173741d38ce96358e37b9cc03848cf9906a8')
    if any(k not in spec or type(spec[k]) is not type(v) or spec[k] != v for k,v in expected.items()):
        raise ValueError('unreviewed diagnostic identity')
    return True

class PublicFailureTrace:
    """One unchanged actor call; only the actual public argument and return.

    No actor input reconstruction, replay, predictor call or physics access.
    Errors propagate; failed telemetry is not silently complete evidence.
    """
    def __init__(self, actor, output):
        self.actor=actor; self.path=output/'public_failure_trace.jsonl'
        self.advance=0; self.calls=0; self.returned=0
    def __call__(self, public):
        if not 1 <= self.advance <= 300: raise RuntimeError('diagnostic prefix guard')
        self.calls+=1
        # Synchronously serialize before actor can mutate its own detached view.
        append(self.path,dict(event='PUBLIC_INPUT',advance=self.advance,
            callback=self.calls,public=public))
        action=self.actor(public)
        append(self.path,dict(event='ACTOR_RETURN',advance=self.advance,
            callback=self.calls,action=action,last_fallback=self.actor.last_fallback))
        self.returned+=1
        return action  # exact object returned once to the unchanged SharedGuard

class MinimalLocal:
    """Constant all-local control without unused predictor/history construction."""
    def __call__(self,public):
        return dict(assignments=[dict(job_id=j,destination=0) for j in public['location_job_order']],uplink_job_id=None)

class FrozenPriorSelector:
    """Development-tuned causal challenger, fixed before public validation.

    Uses only declared application/rho, not per-world outcomes or future.
    This is a baseline, never a novel learned policy or an ex-post oracle.
    """
    def __init__(self): self.avg=None;self.identity=None
    def __call__(self,public):
        law=public['public_model'];identity=(law['v7_application'],law['v7_nominal_local_rho'])
        if self.identity is not None and self.identity!=identity:raise ValueError('prior changed within world')
        self.identity=identity
        app,rho=identity
        if app not in ('MOBILENET','GRAY') or rho not in (.2,.6,.9):raise ValueError('unreviewed prior cell')
        if app=='GRAY' or rho==.9:return MinimalLocal()(public)
        if self.avg is None:
            from simulator.v7_platform.actor_only_baseline import ActorOnlyBaseline
            self.avg=ActorOnlyBaseline('AVG_EFT','M0_COMMON')
        return self.avg(public)

def actor_from_spec(root,spec):
    policy=spec['policy']
    if policy=='ALL_LOCAL':return MinimalLocal()
    if policy=='DEV_PRIOR_SELECTOR':return FrozenPriorSelector()
    if policy in ('AVG_EFT','CPU_ONLY','SEPARATE'):
        from simulator.v7_platform.actor_only_baseline import ActorOnlyBaseline
        return ActorOnlyBaseline(policy,spec['upload_rule'])
    if policy=='ROUTE_A':
        from methods.v7_route_a import RouteA
        if type(spec['placement']) is not bool or type(spec['upload']) is not bool:raise ValueError('ablation')
        return RouteA(placement=spec['placement'],upload=spec['upload'])
    if policy=='ROUTE_B':
        from scripts.v7_b_fit import load_policy
        variant=spec['b_variant']
        if variant not in ('RIDGE','MLP','CELL','SUPPORT_ZERO'):raise ValueError('unreviewed B variant')
        relative=Path(spec['artifact_path'])
        if relative.is_absolute() or '..' in relative.parts:raise ValueError('B artifact path')
        artifact=root/relative;raw=artifact.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=spec['artifact_sha256']:raise ValueError('B artifact identity')
        payload=json.loads(raw)
        if variant!='SUPPORT_ZERO' and payload['method']!=variant:raise ValueError('B model variant/artifact mismatch')
        if variant=='SUPPORT_ZERO':
            expected_scope='CELL_COMPONENT_AND_SUPPORT' if payload['method']=='CELL' else 'SUPPORT_ONLY'
            if spec.get('b_zero_scope')!=expected_scope:raise ValueError('explicit zero comparator mask scope required')
        return load_policy(artifact,expected_artifact_sha256=spec['artifact_sha256'],
            expected_config_sha256=spec['training_config_hash'],expected_training_source_sha256=spec['training_source_hash'],
            expected_model_seed=spec['training_model_seed'],support_matched_zero=variant=='SUPPORT_ZERO')
    if policy=='ROUTE_C':
        # The actor independently validates the fixed public producer law.
        if (spec['application'],spec['rho'],spec['clock'],spec['upload_rule'])!=('MOBILENET',.6,'ACTUAL_WALL','M0_COMMON'):
            raise ValueError('C support EFT requires MN/.6 ACTUAL/M0')
        from methods.v7_c_support_eft import CSupportEFT
        return CSupportEFT()
    if policy=='ROUTE_D':
        from methods.v7_route_d_training import load_actor_only
        artifact=root/spec['artifact_path']
        if hashlib.sha256(artifact.read_bytes()).hexdigest()!=spec['artifact_sha256']:raise ValueError('artifact identity')
        return load_actor_only(artifact,expected_config_hash=spec['training_config_hash'],expected_source_manifest=spec['training_source_hash'],expected_artifact_sha256=spec['artifact_sha256'])
    raise ValueError('unreviewed policy')

def run_one(*,root,spec,output,permit):
    root,output=Path(root).resolve(),Path(output)
    # External runner must verify actual manifest/input hashes, lock and budget.
    if not permit.get('launch_gate') or not spec.get('launch_authorized'):raise PermissionError('held')
    if permit.get('spec_identity')!=digest(spec) or permit.get('run_id')!=spec['run_id']:raise PermissionError('identity')
    if (spec['phase'],spec['operation'],spec['ordinary_units'],spec['training_starts'],spec['counterfactual_branches'])!=('V7','candidate_eval',1,0,0):raise ValueError('one ordinary only')
    if (spec['users'],spec['jobs_per_user'])!=(20,10):raise ValueError('frozen dimensions')
    if spec['clock'] not in ('FIXED_5MS','ACTUAL_WALL'):raise ValueError('clock')
    failure_trace_enabled=failure_trace_guard(spec)
    pool=spec['public_pool_path']
    if pool not in ('research/v7/train_validation_seed_pools.json','research/v7/train_validation_gray_amendment.json'):raise ValueError('public pool only')
    data=json.loads((root/pool).read_text())
    matches=[e for e in data[spec['split']] if (e['application'],e['rho'],e['seed'])==(spec['application'],spec['rho'],spec['seed'])]
    if spec['split'] not in ('training','validation') or len(matches)!=1:raise ValueError('enrollment')
    output.mkdir(parents=True,exist_ok=False)
    exclusive(output/'spec.json',spec)
    append(output/'registration_progress.jsonl',dict(event='REGISTER',kind='ordinary',id=spec['run_id']+'/parent'))
    from simulator.v7_application_workload import build_application,private_config_to_wire
    from simulator.v7_platform.stepping import JointEpisode
    from simulator.v7_platform.clock_config import with_clock
    config=build_application(spec['seed'],spec['application'],spec['rho'],20,10,record_trace=True,generator_source_sha256=spec['generator_source_sha256'])
    if spec['clock']=='ACTUAL_WALL':config=with_clock(config,'ACTUAL_WALL')
    exclusive(output/'physical_config_recipe.json',private_config_to_wire(config,generator_source_sha256=spec['generator_source_sha256']))
    actor=actor_from_spec(root,spec);episode=JointEpisode(config)
    trace_actor=PublicFailureTrace(actor,output) if failure_trace_enabled else None
    total=Fraction();attempts=completed=0;status='FAILED';error=None
    last_c_logged_invocations=0  # C telemetry only; no actor state update
    c_logging_errors=[]  # diagnostic failures never replace physical outcome
    try:
        while not (episode._env.terminated or episode._env.truncated):
            if attempts>=spec['max_learning_related_steps']:
                if failure_trace_enabled:raise RuntimeError('CENSORED intentional diagnostic prefix; required tasks remain')
                raise RuntimeError('step cap')
            attempts+=1
            append(output/'registration_progress.jsonl',dict(event='ADVANCE_REGISTER',ordinal=attempts))
            if failure_trace_enabled:trace_actor.advance=attempts
            reward,done,truncated,info=episode.step(trace_actor if failure_trace_enabled else actor);completed+=1;total+=reward
            if spec['policy']=='ROUTE_C':
                # Public bookkeeping read after step; no rescore/filter replay.
                # JSON supports these bool/str/int/None/dict/tuple values and
                # integer edge keys directly; no default=str/nonfinite repair.
                try:
                    c_status=actor.audit_status()
                    append(output/'mechanism.jsonl',dict(advance=completed,
                        invocations=c_status['invocations'],kind='public_status_snapshot',
                        new_callback_invocation=c_status['invocations']!=last_c_logged_invocations,
                        evidence=c_status))
                    last_c_logged_invocations=c_status['invocations']
                except Exception as logging_exc:
                    c_logging_errors.append(dict(stage='post_step',advance=completed,
                        type=type(logging_exc).__name__,message=str(logging_exc)))
            elif hasattr(actor,'evidence'):append(output/'mechanism.jsonl',dict(advance=completed,evidence=finite_evidence(actor.evidence())))
            append(output/'registration_progress.jsonl',dict(event='ADVANCE_COMPLETE',environment_steps=completed,learning_related_steps=completed,location_actions=episode.counts['location_choices'],upload_heads=episode.counts['upload_heads'],upload_proposals=episode.counts['upload_choices'],no_action_advances=episode.counts['noop_advances']))
        if not episode._env.terminated:raise RuntimeError('CENSORED all-required episode')
        if total!=-Fraction(episode._env.holding,len(episode._env.jobs)):raise AssertionError('reward identity')
        status='COMPLETE'
    except BaseException as exc:
        error=dict(type=type(exc).__name__,message=str(exc));raise
    finally:
        if spec['policy']=='ROUTE_C':
            # Retain terminal/fallback flags even when callback/step raised.
            # Snapshot/serialization failure is telemetry error, never a new
            # physical outcome or a reason to hide the original exception.
            c_final=dict(physical_status=status,attempted_advance=attempts,
                completed_advance=completed,kind='public_status_snapshot',
                audit_status=None,mechanism_valid=None,logging_error=None,
                logging_errors=c_logging_errors)
            try:
                c_final['audit_status']=actor.audit_status()
                c_final['mechanism_valid']=c_final['audit_status']['mechanism_valid'] if not c_logging_errors else None
                json.dumps(c_final,sort_keys=True,allow_nan=False)
            except Exception as logging_exc:
                c_logging_errors.append(dict(stage='final_status_read_or_serialization',
                    type=type(logging_exc).__name__,message=str(logging_exc)))
                c_final.update(audit_status=None,mechanism_valid=None,
                    logging_error=dict(type=type(logging_exc).__name__,message=str(logging_exc)))
            try:
                exclusive(output/'mechanism_final.json',c_final)
            except Exception as logging_exc:
                c_logging_errors.append(dict(stage='final_status_write',
                    type=type(logging_exc).__name__,message=str(logging_exc)))
                c_final['mechanism_valid']=None  # result.json retains the diagnostic error
        env=episode._env
        if status=='COMPLETE':exclusive(output/'physical_result.json',env.episode_result())
        exclusive(output/'result.json',dict(status=status,error=error,environment_steps=completed,attempted_environment_steps=attempts,learning_related_steps=attempts,
            location_actions=episode.counts['location_choices'],upload_heads=episode.counts['upload_heads'],upload_proposals=episode.counts['upload_choices'],
            no_action_advances=episode.counts['noop_advances'],reward_numerator=total.numerator,reward_denominator=total.denominator,
            required_jobs=len(env.jobs),unfinished_job_ids=[j for j,v in env.jobs.items() if v['usable_ms'] is None],
            mean_flow_ms=float(env.holding/len(env.jobs)) if status=='COMPLETE' else None,clock=spec['clock'],
            incomplete_advance_accounting=attempts!=completed,
            **(dict(diagnostic_prefix=True,observer_calls=trace_actor.calls,
                observer_returns=trace_actor.returned,diagnostic_cap=300)
                if failure_trace_enabled else {}),
            **(dict(mechanism_logging_errors=c_logging_errors,
                mechanism_evidence_complete=not c_logging_errors,
                mechanism_valid=c_final['mechanism_valid'] if not c_logging_errors else None)
                if spec['policy']=='ROUTE_C' else {})))
        append(output/'registration_progress.jsonl',dict(event='FINAL',status=status,learning_related_steps=attempts,incomplete_advance_accounting=attempts!=completed))
    return dict(status=status,environment_steps=completed)

if __name__=='__main__':raise SystemExit('HELD: exact external runner child adapter required')
