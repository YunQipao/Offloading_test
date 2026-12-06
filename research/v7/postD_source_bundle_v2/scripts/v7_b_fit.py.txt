"""HELD source proposal: one B Ridge, fixed MLP OR mature CELL fitting start.

No author imports/tests/fits. Requires complete paired-CF evidence from the
20 globally grouped parents; selected-route320 labels are not accepted.
Deployment imports only frozen B inference classes, no torch/optimizer.
"""
from fractions import Fraction
import gzip
import hashlib
import json
import math
import os
from pathlib import Path
import random

SCHEMA='v7-B-joint-residual-85-rev1'
ARTIFACT_SCHEMA='v7-B-frozen-inference-v2'
BITS=frozenset([9,10,18,20]+list(range(26,33))+[33,44,45,56,57,65,73])

def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def append(path,row):
    with path.open('a') as f:
        f.write(json.dumps(row,sort_keys=True,allow_nan=False)+'\n');f.flush();os.fsync(f.fileno())

def exclusive(path,row):
    with path.open('x') as f:
        json.dump(row,f,sort_keys=True,allow_nan=False);f.write('\n');f.flush();os.fsync(f.fileno())

def rational(row):return Fraction(row['numerator'],row['denominator'])

def logical_config(method):
    base=dict(schema=SCHEMA,method=method,normalization='TRAIN-only equalparent/state/action signed-log85; bitsraw',
        support_min_distinct_fitting_parents=3,objective='paired residual MSE equalparent then equalstate',
        fit_parent_count=12,signal_parent_count=8,seed=None)
    if method=='CELL':base.update(normalization='none; six-field public support-key fixed effects',l2=0.,intercept=False,cell_key='public_support_key_6',solver='weighted minimum-norm least squares',identification='same TRAIN pairgraph component and both keys support>=3',selection='none; TRAIN-only pair-incidence solve')
    elif method=='RIDGE':base.update(l2=1.,intercept=False)
    elif method=='MLP':base.update(widths=[85,32,16,1],activation='ReLU',optimizer='Adam',lr=.001,
        weight_decay=.0001,batch_states=32,max_epochs=100,initialization_seeds=[31001,31002,31003],selection='earliest tied epoch by grouped heldout paired-realization regret')
    else:raise ValueError('one declared Ridge, MLP or mature CELL only')
    return base

class Reader:
    def __init__(self,root,hashes):self.root,self.hashes=Path(root),hashes
    def raw(self,relative):
        p=Path(relative)
        if p.is_absolute() or '..' in p.parts or any('sealed' in s or 'reserved_confirmation' in s for s in p.parts):raise ValueError('unsafe/nonpublic input')
        if relative not in self.hashes:raise ValueError('unsealed fit input '+relative)
        raw=(self.root/p).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=self.hashes[relative]:raise ValueError('fit input hash mismatch '+relative)
        return raw
    def json(self,relative):return json.loads(self.raw(relative))

def support_tuple(values):
    if len(values)!=6 or values[2] not in (0,1,2) or values[3] not in (0,1,2) or values[4] not in (-1,0,1,2,3) or values[5] not in ('M0','SRPT','DOWNSTREAM','PAUSE'):raise ValueError('support schema')
    return tuple(values)

def load_dataset(reader,manifest):
    enrolled=reader.json('research/v7/shared_teacher_enrollment.json');expected={p['run_id']:p for p in enrolled['parents']}
    entries=manifest['parents']
    if len(entries)!=20 or len({p['source_parent_run_id'] for p in entries})!=20 or {p['source_parent_run_id'] for p in entries}!=set(expected):raise ValueError('exact20wholeparent groups required')
    groups={'fitting':[],'heldout_signal':[]};seen_states=set();cf_total=0
    for entry in entries:
        source=expected[entry['source_parent_run_id']];directory=entry['directory'];p=lambda n:str(Path(directory)/n)
        receipt=reader.json(p('receipt.json'));spec=reader.json(p('target/spec.json'));result=reader.json(p('target/result.json'));parent=reader.json(p('target/parent_result.json'))
        if receipt['status']!='SUCCEEDED' or result['status']!='COMPLETE' or not result['labels_usable'] or not result['parent_complete'] or result['required_jobs']!=200 or parent['status']!='COMPLETE':raise ValueError('incomplete/unverified CF parent')
        if spec['source_parent_run_id']!=source['run_id'] or spec['parent_group']!=source['parent_group'] or result['parent_group']!=source['parent_group']:raise ValueError('group lineage')
        for k in ('application','rho','seed'):
            if spec[k]!=source[k]:raise ValueError('parent config lineage '+k)
        recipe=reader.json(p('target/private_parent_recipe.json'));law=recipe['physical_config']['public_model']
        delta=Fraction(str(law['delta_ms']))
        if delta!=1 or (law['v7_application'],law['v7_nominal_local_rho'],law['required_jobs'])!=(source['application'],source['rho'],200):raise ValueError('frozen law/units')
        selected=result['selected_states']
        if not 1<=selected<=25 or parent['same_action_identity_checked']!=selected:raise ValueError('state/anchor identity incomplete')
        states=[];seen_cf=set()
        for index in range(1,selected+1):
            state=reader.json(p('target/state_'+str(index)+'.json'));labels=reader.json(p('target/labels_'+str(index)+'.json'))
            if state['id'] in seen_states or labels['state_id']!=state['id'] or state['parent_group']!=source['parent_group']:raise ValueError('state identity/group')
            seen_states.add(state['id']);actions=state['actions'];ids=labels['branch_ids']
            if not 1<=len(actions)<=4 or len(ids)!=len(actions) or not actions[0]['anchor'] or sum(bool(a['anchor']) for a in actions)!=1:raise ValueError('finite anchored class')
            costs=[];prefix=[]
            for ai,(action,ident) in enumerate(zip(actions,ids)):
                if ident in seen_cf or not ident.startswith(spec['run_id']+'/cf/'):raise ValueError('duplicate/mismatched branch')
                seen_cf.add(ident);ordinal=int(ident.rsplit('/',1)[1]);cf=reader.json(p('target/cf_'+str(ordinal)+'.json'))
                if (cf['id'],cf['state_id'],cf['action_index'],cf['action_sha256'])!=(ident,state['id'],ai,digest(action['action'])):raise ValueError('branch action identity')
                if not cf['complete'] or cf['required_jobs']!=200 or cf['unfinished_job_ids'] or cf['public_snapshot_sha256']!=state['public_sha256'] or cf['private_snapshot_sha256']!=state['private_snapshot_sha256']:raise ValueError('incomplete/mismatched branch')
                raw=reader.raw(p('target/cf_'+str(ordinal)+'.physical.json.gz'))
                if hashlib.sha256(raw).hexdigest()!=cf['physical_artifact']['compressed_sha256']:raise ValueError('physical archive identity')
                physical_bytes=gzip.decompress(raw)
                if hashlib.sha256(physical_bytes).hexdigest()!=cf['physical_projection_sha256'] or hashlib.sha256(physical_bytes).hexdigest()!=cf['physical_artifact']['uncompressed_sha256']:raise ValueError('physical projection digest')
                physical=json.loads(physical_bytes)
                if physical['status']!='COMPLETE' or physical['required_jobs']!=200 or physical['unfinished_job_ids']:raise ValueError('physical allrequired completion')
                # All action differences can be independently reconstructed
                # from final whole holding because inherited prefix cancels.
                full=Fraction(physical['holding_job_ms'],200);remaining=rational(cf['remaining_mean_flow']);prefix.append(full-remaining);costs.append(full)
                x=action['transformed85']
                if len(x)!=85 or not all(math.isfinite(float(v)) for v in x) or not math.isfinite(action['nominal_q']):raise ValueError('finite causal feature schema')
                support_tuple(action['support_key'])
            if len(set(prefix))!=1 or prefix[0]<0:raise ValueError('branches do not share exact prefix')
            if len(labels['pairs'])!=len(actions)*(len(actions)-1)//2:raise ValueError('pair coverage')
            keys=set()
            if spec['clock']!='FIXED_5MS' or spec['generator_source_sha256']!=manifest['generator_source_sha256']:raise ValueError('law/source')
            for pair in labels['pairs']:
                i,j=pair['a'],pair['b'];keys.add((i,j))
                if not 0<=j<i<len(actions) or rational(pair['realized_advantage_ms'])!=costs[i]-costs[j]:raise ValueError('paired realized target')
                residual=(costs[i]-costs[j]-(Fraction(str(actions[i]['nominal_q']))-Fraction(str(actions[j]['nominal_q']))))/delta
                if not math.isclose(pair['residual_target'],float(residual),rel_tol=1e-12,abs_tol=1e-12):raise ValueError('residual label formula')
            if len(keys)!=len(labels['pairs']):raise ValueError('duplicate pair')
            states.append(dict(id=state['id'],parent=source['run_id'],actions=actions,costs=[float(c-costs[0]) for c in costs],pairs=labels['pairs'],delta_ms=float(delta)))
        if len(seen_cf)!=result['counterfactual_registered_attempts']:raise ValueError('unrepresented failed/extra CF attempts')
        cf_total+=len(seen_cf);groups[source['parent_group']].append(dict(id=source['run_id'],states=states))
    if len(groups['fitting'])!=12 or len(groups['heldout_signal'])!=8 or cf_total>2000:raise ValueError('group counts/CF cap')
    return groups,cf_total

def support_counts(fitting):
    parents={}
    for parent in fitting:
        for state in parent['states']:
            for a in state['actions']:parents.setdefault(support_tuple(a['support_key']),set()).add(parent['id'])
    return {k:len(v) for k,v in parents.items()}

def coverage_gate(groups,support):
    fit_informative=sum(any(len(s['actions'])>1 for s in p['states']) for p in groups['fitting'])
    signal_supported=sum(any(any(not a['anchor'] and support.get(support_tuple(a['support_key']),0)>=3 for a in s['actions']) for s in p['states']) for p in groups['heldout_signal'])
    return dict(fitting_parents=12,heldout_signal_parents=8,informative_fitting_parents=fit_informative,
        supported_signal_parents=signal_supported,required_min_informative_fit_parents=3,
        required_min_supported_signal_parents=2,pass_gate=fit_informative>=3 and signal_supported>=2)

def normalization(fitting):
    mean=[0.]*85;second=[0.]*85
    for parent in fitting:
        for state in parent['states']:
            w=1/(len(fitting)*len(parent['states'])*len(state['actions']))
            for a in state['actions']:
                for i,x in enumerate(a['transformed85']):mean[i]+=w*x;second[i]+=w*x*x
    std=[max(1e-6,math.sqrt(max(0,s-m*m))) for m,s in zip(mean,second)]
    for i in BITS:mean[i]=0.;std[i]=1.
    return mean,std

def normalize(x,mean,std):return [v if i in BITS else (v-mean[i])/std[i] for i,v in enumerate(x)]

class Zero:
    def predict(self,x):return 0.

def cell_structure(fitting):
    """TRAIN-only pair graph; no target magnitudes or signal labels used."""
    keys=sorted({support_tuple(a['support_key']) for p in fitting for s in p['states'] for a in s['actions']},key=repr)
    positions={k:i for i,k in enumerate(keys)};roots=list(range(len(keys)))
    def find(i):
        while roots[i]!=i:
            roots[i]=roots[roots[i]];i=roots[i]
        return i
    for parent in fitting:
        for state in parent['states']:
            for pair in state['pairs']:
                i=positions[support_tuple(state['actions'][pair['a']]['support_key'])]
                j=positions[support_tuple(state['actions'][pair['b']]['support_key'])]
                a,b=find(i),find(j)
                if a!=b:roots[max(a,b)]=min(a,b)
    labels={};components=[]
    for i in range(len(keys)):
        root=find(i)
        if root not in labels:labels[root]=len(labels)
        components.append(labels[root])
    return keys,components


class SupportCellArtifact:
    """Mature identified public-key fixed effects; no85vector at inference."""
    def __init__(self,keys,values,components):
        if len(keys)!=len(values) or len(components)!=len(keys) or len({support_tuple(k) for k in keys})!=len(keys):raise ValueError('cell artifact dimensions/duplicates')
        if not all(math.isfinite(float(v)) for v in values) or any(type(c) is not int or c<0 for c in components):raise ValueError('invalid cell coefficient/component')
        self.values={support_tuple(k):float(v) for k,v in zip(keys,values)}
        self.components={support_tuple(k):c for k,c in zip(keys,components)}
    def predict_key(self,key):return self.values.get(support_tuple(key),0.)
    def component(self,key):return self.components.get(support_tuple(key))
    def zero(self):
        keys=list(self.values)
        return SupportCellArtifact(keys,[0.]*len(keys),[self.components[k] for k in keys])


def cell_actor(lookup,support):
    """Independent mature baseline; frozen original B.Actor is unmodified.

    Same helpers/action class, with explicit cell-identifiability restriction.
    Arbitrary minimum-norm constants never compare disconnected components.
    No85features/throttle-history are constructed when not needed by lookup.
    """
    from methods import v7_route_b as B
    class CellActor(B.Actor):
        def __init__(self):super().__init__(residual=None,support=support)
        def __call__(self,public):
            base=self.common.begin_view(public)
            a0,items=B.candidates(public,base);self.last_fallback=None
            try:
                anchor=next(c for c in items if c['anchor']);anchor_key=B.support_key(public,anchor)
                component=lookup.component(anchor_key)
                if component is None or self.support.get(anchor_key,0)<B.SUPPORT_MIN_PARENTS:
                    self.last_fallback='cell_anchor_not_identified';return a0
                q0=B.nominal_parent(public,anchor)
                eligible=[c for c in items if c['anchor'] or (self.support.get(B.support_key(public,c),0)>=B.SUPPORT_MIN_PARENTS and lookup.component(B.support_key(public,c))==component)]
                ga=lookup.predict_key(anchor_key);ranked=[]
                for c in eligible:
                    q=B.nominal_parent(public,c)
                    value=q-q0+public['public_model']['delta_ms']*(lookup.predict_key(B.support_key(public,c))-ga)
                    if not math.isfinite(value):raise ValueError('nonfinite cell potential')
                    ranked.append((value,not c['anchor'],B._action_key(c['action']),c['action']))
                return min(ranked,key=lambda item:item[:3])[3]
            except (ValueError,ArithmeticError):
                self.last_fallback='nominal_or_predictor_unavailable';return a0
    return CellActor()


def grouped_metrics(parents,predictor,support):
    reports=[]
    for parent in parents:
        regrets=[];anchor_gains=[];rank_correct=[];fallback=0;eligible_total=0;component_exclusions=0;unidentified_anchor=0
        for state in parent['states']:
            actions=state['actions'];eligible=[i for i,a in enumerate(actions) if a['anchor'] or support.get(support_tuple(a['support_key']),0)>=3]
            if isinstance(predictor,SupportCellArtifact):
                key=support_tuple(actions[0]['support_key']);component=predictor.component(key)
                if component is None or support.get(key,0)<3:
                    component_exclusions+=len(eligible)-1;eligible=[0];unidentified_anchor+=1
                else:
                    kept=[i for i in eligible if i==0 or predictor.component(actions[i]['support_key'])==component]
                    component_exclusions+=len(eligible)-len(kept);eligible=kept
            eligible_total+=len(eligible);fallback+=int(len(eligible)==1)
            q0=actions[0]['nominal_q']
            if isinstance(predictor,SupportCellArtifact):
                ga=predictor.predict_key(actions[0]['support_key'])
                potentials={i:predictor.predict_key(actions[i]['support_key']) for i in eligible}
            else:
                ga=predictor.predict(actions[0]['transformed85'])
                potentials={i:predictor.predict(actions[i]['transformed85']) for i in eligible}
            def action_key(action):
                return (tuple((r['job_id'],r['destination']) for r in action['assignments']),-1 if action['uplink_job_id'] is None else action['uplink_job_id'])
            scores=[(actions[i]['nominal_q']-q0+state['delta_ms']*(potentials[i]-ga),not actions[i]['anchor'],action_key(actions[i]['action']),i) for i in eligible]
            chosen=min(scores)[3];best=min(state['costs'][i] for i in eligible);value=state['costs'][chosen]
            regrets.append(value-best);anchor_gains.append(state['costs'][0]-value)
            rank_correct.append(abs(value-best)<=1e-12)
        reports.append(dict(parent=parent['id'],states=len(parent['states']),mean_paired_realization_regret_ms=sum(regrets)/len(regrets),
            anchor_gain_ms=sum(anchor_gains)/len(anchor_gains),best_labeled_action_accuracy=sum(rank_correct)/len(rank_correct),
            anchor_only_states=fallback,eligible_actions=eligible_total,cell_component_excluded_actions=component_exclusions,cell_unidentified_anchor_states=unidentified_anchor))
    return dict(parent_reports=reports,mean_parent_regret_ms=sum(p['mean_paired_realization_regret_ms'] for p in reports)/len(reports),
        mean_parent_anchor_gain_ms=sum(p['anchor_gain_ms'] for p in reports)/len(reports),
        evidence_scope='paired original-future samples, clustered by parent; no causal-optimum or deployment netgain claim')

def artifact_payload(method,mean,std,support,parameters,*,config,source_manifest,dataset_hash,model_seed):
    return dict(artifact_schema=ARTIFACT_SCHEMA,feature_schema=SCHEMA,method=method,mean=mean,std=std,
        support=[dict(key=list(k),distinct_fitting_parents=v) for k,v in sorted(support.items(),key=lambda kv:repr(kv[0]))],
        parameters=parameters,model_seed=model_seed,logical_configuration=config,logical_configuration_sha256=digest(config),
        training_source_manifest=source_manifest,dataset_manifest_sha256=dataset_hash,
        training_parent_count=12,heldout_signal_count=8,signal_role=('diagnostic only; no fitted coefficient/normalization/support/selection uses signal' if method=='CELL' else 'early epoch selection only, never fit normalization/support/gradients'))

def predictor_from_payload(payload):
    from methods.v7_route_b import LinearArtifact,MLPArtifact
    if payload['artifact_schema']!=ARTIFACT_SCHEMA or payload['feature_schema']!=SCHEMA:raise ValueError('artifact schema')
    params=payload['parameters']
    if payload['method']=='CELL':return SupportCellArtifact(params['keys'],params['values'],params['components'])
    if payload['method']=='RIDGE':return LinearArtifact(SCHEMA,payload['mean'],payload['std'],params['weights'])
    if payload['method']=='MLP':return MLPArtifact(SCHEMA,payload['mean'],payload['std'],params['mats'],params['biases'])
    raise ValueError('unknown fitted method')

def fit_one(*,root,spec,output,permit):
    root,output=Path(root).resolve(),Path(output)
    if not permit.get('launch_gate') or not permit.get('learning_ready') or not spec.get('launch_authorized'):raise PermissionError('HELD')
    if permit.get('spec_identity')!=digest(spec) or permit.get('run_id')!=spec['run_id']:raise PermissionError('exact fit identity')
    config=logical_config(spec['method'])
    model_seed=spec.get('model_seed')
    if spec['method']=='MLP':
        if config['seed'] is not None or config['initialization_seeds']!=[31001,31002,31003] or type(model_seed) is not int or model_seed not in config['initialization_seeds']:
            raise ValueError('one independently metered MLP replica from fixed initialization allowlist')
    elif model_seed is not None or config['seed'] is not None:
        raise ValueError('deterministic Ridge/CELL has no initialization seed')
    if spec['logical_configuration']!=config or spec['logical_configuration_sha256']!=digest(config) or permit.get('logical_configuration_sha256')!=digest(config):raise ValueError('one fixed declared config')
    identity=permit.get('source_manifest_sha256','')
    if type(identity) is not str or len(identity)!=64 or any(c not in '0123456789abcdef' for c in identity):raise ValueError('actual exact training source identity')
    if (spec['phase'],spec['operation'],spec['ordinary_units'],spec['training_starts'],spec['counterfactual_branches'],spec['max_learning_related_steps'])!=('V7','b_fit',0,1,0,0):raise ValueError('one offline training start; no newphysics/CF')
    reader=Reader(root,spec['inputs_sha256']);manifest_path=spec['dataset_manifest_path'];manifest=reader.json(manifest_path)
    groups,cf_total=load_dataset(reader,manifest);support=support_counts(groups['fitting']);coverage=coverage_gate(groups,support)
    output.mkdir(parents=True,exist_ok=False);exclusive(output/'coverage.json',coverage)
    if not coverage['pass_gate']:raise RuntimeError('INCONCLUSIVE_DATA_SUPPORT: no optimizer/fit rescue')
    mean,std=([0.]*85,[1.]*85) if spec['method']=='CELL' else normalization(groups['fitting'])
    if spec['method']=='CELL':
        cell_keys,cell_components=cell_structure(groups['fitting'])
        zero_predictor=SupportCellArtifact(cell_keys,[0.]*len(cell_keys),cell_components)
    else:zero_predictor=Zero()
    zero=grouped_metrics(groups['heldout_signal'],zero_predictor,support)
    append(output/'training_curve.jsonl',dict(stage='before_fit',model_seed=model_seed,logical_configuration_sha256=digest(config),support_matched_zero=zero))
    if spec['method']=='CELL':
        import numpy as np
        keys,components=cell_keys,cell_components;positions={k:i for i,k in enumerate(keys)}
        rows=[];targets=[];within_cell_pairs=0;within_cell_weighted_constant_loss=0.;fitted_pairs=0
        for parent in groups['fitting']:
            for state in parent['states']:
                if not state['pairs']:continue
                weight=1/(12*len(parent['states'])*len(state['pairs']))
                for pair in state['pairs']:
                    ki=support_tuple(state['actions'][pair['a']]['support_key'])
                    kj=support_tuple(state['actions'][pair['b']]['support_key'])
                    dx=np.zeros(len(keys),dtype=np.float64)
                    dx[positions[ki]]+=1.;dx[positions[kj]]-=1.
                    y=pair['residual_target'];rows.append(math.sqrt(weight)*dx);targets.append(math.sqrt(weight)*y)
                    fitted_pairs+=1
                    if ki==kj:
                        within_cell_pairs+=1;within_cell_weighted_constant_loss+=weight*y*y
        design=np.stack(rows);response=np.asarray(targets,dtype=np.float64)
        coefficients,_,rank,singular=np.linalg.lstsq(design,response,rcond=None)
        expected_rank=len(keys)-len(set(components))
        if int(rank)!=expected_rank:raise ArithmeticError('cell pairgraph numerical rank unresolved')
        # Lstsq supplies minimum norm; remove tiny roundoff in the component
        # mean without changing any identifiable within-component difference.
        for component in sorted(set(components)):
            indices=[i for i,c in enumerate(components) if c==component]
            offset=float(coefficients[indices].mean());coefficients[indices]-=offset
        parameters=dict(keys=[list(k) for k in keys],values=coefficients.tolist(),components=components)
        payload=artifact_payload('CELL',mean,std,support,parameters,config=config,source_manifest=permit['source_manifest_sha256'],dataset_hash=reader.hashes[manifest_path],model_seed=model_seed)
        fitted=predictor_from_payload(payload);metrics=grouped_metrics(groups['heldout_signal'],fitted,support)
        append(output/'training_curve.jsonl',dict(stage='cell_minimum_norm_weighted_ls',linear_solves=1,optimizer_updates=0,
            cells=len(keys),components=len(set(components)),rank=int(rank),expected_rank=expected_rank,pairs=fitted_pairs,
            within_cell_pairs=within_cell_pairs,within_cell_weighted_constant_loss=within_cell_weighted_constant_loss,
            regularization=0.,signal=metrics))
        selected_epoch=None;updates=0
    elif spec['method']=='RIDGE':
        import numpy as np
        matrix=np.eye(85,dtype=np.float64);rhs=np.zeros(85,dtype=np.float64)
        for parent in groups['fitting']:
            for state in parent['states']:
                if not state['pairs']:continue
                weight=1/(12*len(parent['states'])*len(state['pairs']))
                values=[np.asarray(normalize(a['transformed85'],mean,std),dtype=np.float64) for a in state['actions']]
                for pair in state['pairs']:
                    dx=values[pair['a']]-values[pair['b']];y=pair['residual_target']
                    matrix+=weight*np.outer(dx,dx);rhs+=weight*dx*y
        weights=np.linalg.solve(matrix,rhs).tolist();parameters=dict(weights=weights)
        payload=artifact_payload('RIDGE',mean,std,support,parameters,config=config,source_manifest=permit['source_manifest_sha256'],dataset_hash=reader.hashes[manifest_path],model_seed=model_seed)
        fitted=predictor_from_payload(payload);metrics=grouped_metrics(groups['heldout_signal'],fitted,support)
        append(output/'training_curve.jsonl',dict(stage='ridge_solved',linear_solves=1,optimizer_updates=0,signal=metrics))
        selected_epoch=None;updates=0
    else:
        import torch
        from torch import nn
        torch.set_num_threads(1);torch.set_num_interop_threads(1)
        with torch.random.fork_rng(devices=[]):
            torch.manual_seed(model_seed);model=nn.Sequential(nn.Linear(85,32),nn.ReLU(),nn.Linear(32,16),nn.ReLU(),nn.Linear(16,1)).double()
        optimizer=torch.optim.Adam(model.parameters(),lr=.001,weight_decay=.0001);rng=random.Random(model_seed)
        states=[]
        for parent in groups['fitting']:
            for state in parent['states']:
                if not state['pairs']:continue
                states.append((state,1/(12*len(parent['states']))))
        updates=0;best=float('inf');selected_epoch=None;payload=None
        for epoch in range(1,101):
            order=list(range(len(states)));rng.shuffle(order);losses=[]
            for start in range(0,len(order),32):
                batch=[states[i] for i in order[start:start+32]];terms=[]
                for state,weight in batch:
                    x=torch.tensor([normalize(a['transformed85'],mean,std) for a in state['actions']],dtype=torch.float64)
                    predictions=model(x).squeeze(-1)
                    pairloss=torch.stack([(predictions[p['a']]-predictions[p['b']]-p['residual_target']).square() for p in state['pairs']]).mean()
                    terms.append(weight*len(states)*pairloss)
                loss=torch.stack(terms).mean();optimizer.zero_grad(set_to_none=True);loss.backward()
                if not torch.isfinite(loss) or any(p.grad is not None and not torch.isfinite(p.grad).all() for p in model.parameters()):raise FloatingPointError('MLP gradient/loss')
                optimizer.step();updates+=1;losses.append(float(loss.detach()))
            parameters=dict(mats=[model[i].weight.detach().tolist() for i in (0,2,4)],biases=[model[i].bias.detach().tolist() for i in (0,2,4)])
            current=artifact_payload('MLP',mean,std,support,parameters,config=config,source_manifest=permit['source_manifest_sha256'],dataset_hash=reader.hashes[manifest_path],model_seed=model_seed)
            fitted=predictor_from_payload(current);metrics=grouped_metrics(groups['heldout_signal'],fitted,support)
            score=metrics['mean_parent_regret_ms']
            if score<best:best=score;selected_epoch=epoch;payload=current
            append(output/'training_curve.jsonl',dict(epoch=epoch,optimizer_updates=updates,mean_training_batch_loss=sum(losses)/len(losses),signal=metrics,best_epoch=selected_epoch))
        if payload is None:raise RuntimeError('no complete MLP epoch')
        fitted=predictor_from_payload(payload);metrics=grouped_metrics(groups['heldout_signal'],fitted,support)
        # Verify actual trained tensor inference against exported pure-Python
        # weights at the SELECTED epoch, not the final model if it differs.
        layers=(0,2,4)
        with torch.no_grad():
            for layer,matrix,bias in zip(layers,payload['parameters']['mats'],payload['parameters']['biases']):
                model[layer].weight.copy_(torch.tensor(matrix,dtype=torch.float64));model[layer].bias.copy_(torch.tensor(bias,dtype=torch.float64))
            probes=[a['transformed85'] for pp in groups['heldout_signal'] for ss in pp['states'] for a in ss['actions']][:32]
            tensor_values=model(torch.tensor([normalize(x,mean,std) for x in probes],dtype=torch.float64)).squeeze(-1).tolist()
        errors=[abs(v-fitted.predict(x)) for v,x in zip(tensor_values,probes)]
        if any(error>1e-9*(1+abs(v)) for error,v in zip(errors,tensor_values)):raise AssertionError('tensor/pure-Python export mismatch')
        append(output/'training_curve.jsonl',dict(stage='selected_tensor_export_identity',probe_rows=len(probes),max_absolute_error=max(errors)))
    exclusive(output/'artifact.json',payload)
    # Model payload roundtrip identity is necessary, not deployment validation.
    loaded=predictor_from_payload(json.loads((output/'artifact.json').read_text()))
    samples=[a['transformed85'] for p in groups['heldout_signal'] for s in p['states'] for a in s['actions']][:32]
    if spec['method']=='CELL':
        if any(fitted.predict_key(k)!=loaded.predict_key(k) for k in support):raise AssertionError('JSON cell lookup roundtrip')
    elif any(fitted.predict(x)!=loaded.predict(x) for x in samples):raise AssertionError('JSON predictor roundtrip')
    exclusive(output/'result.json',dict(status='COMPLETE',method=spec['method'],model_seed=model_seed,training_starts=1,training_configurations=1,
        environment_steps=0,counterfactual_branches_created=0,cf_label_branches=cf_total,optimizer_updates=updates,
        selected_epoch=selected_epoch,coverage=coverage,signal=metrics,support_matched_zero=zero,
        artifact_sha256=hashlib.sha256((output/'artifact.json').read_bytes()).hexdigest(),
        logical_configuration_sha256=digest(config),all_signal_parents_excluded_from_gradients=True,
        performance_scope='offline labeled-action diagnostic only; no closed-loop/independent confirmation claim'))
    return payload

def load_policy(path,*,expected_artifact_sha256,expected_config_sha256,expected_training_source_sha256,expected_model_seed,support_matched_zero=False):
    """Pure-Python deployment; no torch/numpy/labels/trainer optimizer needed."""
    raw=Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=expected_artifact_sha256:raise ValueError('artifact identity')
    payload=json.loads(raw)
    if payload['logical_configuration_sha256']!=expected_config_sha256 or digest(payload['logical_configuration'])!=expected_config_sha256 or payload['training_source_manifest']!=expected_training_source_sha256:raise ValueError('training lineage')
    if payload['artifact_schema']!=ARTIFACT_SCHEMA or payload['feature_schema']!=SCHEMA:raise ValueError('B v2 artifact/feature schema')
    method=payload['method'];actual_seed=payload['model_seed'];configuration=payload['logical_configuration']
    if method not in ('RIDGE','MLP','CELL') or configuration!=logical_config(method):raise ValueError('B fixed logical family')
    if method=='MLP':
        if configuration['seed'] is not None or configuration['initialization_seeds']!=[31001,31002,31003] or type(actual_seed) is not int or type(expected_model_seed) is not int or actual_seed not in configuration['initialization_seeds'] or actual_seed!=expected_model_seed:
            raise ValueError('B MLP replica seed mismatch or outside fixed allowlist')
    elif actual_seed is not None or expected_model_seed is not None or configuration['seed'] is not None:
        raise ValueError('B deterministic Ridge/CELL seed must be None')
    from methods.v7_route_b import Actor
    if any(type(r['distinct_fitting_parents']) is not int or not 1<=r['distinct_fitting_parents']<=12 for r in payload['support']):raise ValueError('support parent counts')
    support={support_tuple(r['key']):r['distinct_fitting_parents'] for r in payload['support']}
    if support_matched_zero:
        if payload['method']=='CELL':return cell_actor(predictor_from_payload(payload).zero(),support)
        return Actor(residual=None,support=support)
    predictor=predictor_from_payload(payload)
    if payload['method']=='CELL':return cell_actor(predictor,support)
    return Actor(residual=predictor,support=support)

if __name__=='__main__':raise SystemExit('HELD: exact one-config/one-start offline fitting runner required')
