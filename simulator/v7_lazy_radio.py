"""V7 evaluator-only lazy radio. Promoted for pending equivalence review; NOT executed or approved.

No workload/physics import on module load; no public actor integration.
Replace eager radio construction only AFTER equivalent template builder and
serialization audits, not by building/discarding eager paths first.
"""
import copy
import hashlib
import json
from fractions import Fraction as F

SCHEMA='v7-lazy-keyed-radio-recipe-v1'
PRIVATE_SCHEMA='v7-private-config-recipe-v1'

def _hash(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def _sha_string(x):
    if not isinstance(x,str) or len(x)!=64 or any(c not in '0123456789abcdef' for c in x):
        raise ValueError('expected actual lowercase source SHA256')

class LazyKeyedRadio:
    """Exact old Markov law, prefix-cached and indexed by physical time.

    Not a policy input. Seed and latent states remain evaluator-only. Cache is
    a performance choice; keyed transitions depend only on seed/tag/user/index.
    Advancing another branch or taking a different action cannot change draws.
    Construction is O(1); indexing k computes its missing prefix, O(k-cache).
    """
    def __init__(self,*,seed,tag,ident,count,values,pi,persistence,scale,
                 generator_source_sha256,mode='variable'):
        if type(count) is not int or count<1:raise ValueError('positive path count')
        if type(ident) is not int or ident<0:raise ValueError('nonnegative user ID')
        if not isinstance(tag,str) or mode not in ('constant','variable'):raise ValueError('tag/mode')
        _sha_string(generator_source_sha256)
        if len(values)!=len(pi) or not values:raise ValueError('support/probabilities')
        if sum((F(str(p)) for p in pi),F())!=1 or any(F(str(p))<0 for p in pi):raise ValueError('probability law')
        if not 0<=F(str(persistence))<=1:raise ValueError('persistence')
        if F(str(scale))<=0:raise ValueError('positive scale')
        self._parameters=dict(seed=seed,tag=tag,ident=ident,count=count,values=list(values),pi=list(pi),persistence=persistence,scale=scale,generator_source_sha256=generator_source_sha256,mode=mode)
        self._states=[];self._rates=[]
    def __len__(self):return self._parameters['count']
    def _extend(self,index):
        # Same helper as original markov_path. It uses stateless tagged_uniform;
        # imports are deferred, and this function executes only in evaluator.
        from simulator.v5_workload import choose
        p=self._parameters
        while len(self._rates)<=index:
            k=len(self._rates)
            if p['mode']=='constant':
                # Original v7 constant path was [Fraction(17,25)]*count,
                # then float(F(str(value))*scale), NOT decimal approximation.
                value=F(17,25);state=None
            else:
                if k==0:
                    state=choose(p['seed'],p['tag']+'-initial',p['ident'],0,list(range(len(p['values']))),p['pi'])
                else:
                    old=self._states[-1]
                    probs=[(F(str(p['persistence'])) if z==old else F(0))+(1-F(str(p['persistence'])))*F(str(q)) for z,q in enumerate(p['pi'])]
                    state=choose(p['seed'],p['tag']+'-transition',p['ident'],k,list(range(len(p['values']))),probs)
                value=p['values'][state]
            self._states.append(state)
            self._rates.append(float(F(str(value))*p['scale']))
    def __getitem__(self,index):
        if isinstance(index,slice):
            return [self[k] for k in range(*index.indices(len(self)))]
        if type(index) is not int:raise TypeError('integer or slice index required')
        if index<0:index+=len(self)
        if index<0 or index>=len(self):raise IndexError('radio path exhausted')
        self._extend(index);return self._rates[index]
    def __deepcopy__(self,memo):
        # Independent cache; same keyed future. Do not use constructor generation
        # or share mutable prefix between physical counterfactual branches.
        new=type(self)(**copy.deepcopy(self._parameters,memo));memo[id(self)]=new
        new._states=list(self._states);new._rates=list(self._rates)
        return new
    def recipe(self):
        data=dict(schema=SCHEMA,parameters=copy.deepcopy(self._parameters),
            semantics='old choose/tagged_uniform Markov chain; physical-index keyed, cache omitted',
            fully_materialized=False)
        data['recipe_sha256']=_hash(data)
        return data
    @classmethod
    def from_recipe(cls,recipe,expected_generator_source_sha256):
        if set(recipe)!= {'schema','parameters','semantics','fully_materialized','recipe_sha256'} or recipe['schema']!=SCHEMA or recipe['fully_materialized'] is not False:
            raise ValueError('unsupported lazy recipe')
        data={k:v for k,v in recipe.items() if k!='recipe_sha256'}
        if _hash(data)!=recipe['recipe_sha256']:raise ValueError('recipe checksum')
        if recipe['parameters']['generator_source_sha256']!=expected_generator_source_sha256:raise ValueError('generator source mismatch')
        return cls(**recipe['parameters'])

def attach_radio_to_template(template,*,seed,generator_source_sha256):
    """Template must already equal final V7 cfg EXCEPT hidden radio arrays.

    Does NOT call build_v7/build_main (which eagerly generate discarded paths).
    The separate reviewed V7 lazy template builder supplies this prerequisite.
    All job arrivals, physical cap, phases, reports and rates stay unchanged.
    """
    cfg=copy.deepcopy(template);law=cfg['public_model']
    mode=law['v6_radio_mode'];cap=cfg['simulation_cap_ms']
    if mode not in ('constant','variable') or cfg['network']['uplink_step_ms']!=20:raise ValueError('unreviewed radio law')
    if law['persistence']!=.8:raise ValueError('unreviewed V7 persistence')
    if mode=='variable' and (law['radio_factors']!=[.2,.6,1] or law['radio_pi']!=[.2,.4,.4]):raise ValueError('unreviewed V7 Markov law')
    cfg['network']['uplink_series']={str(u):LazyKeyedRadio(seed=seed,tag='v7-radio',ident=u,count=cap//20+1,values=[.2,.6,1],pi=[.2,.4,.4],persistence=.8,scale=law['uplink_scale_bytes_per_ms'][u],generator_source_sha256=generator_source_sha256,mode=mode) for u in range(cfg['users'])}
    # No seed, recipe, cache, future array or hidden phase added to public law.
    return cfg

def serialize_private_config(cfg,*,generator_source_sha256):
    """Lossless reproducibility recipe, explicitly NOT full pre-generated path.

    For approved primitive JSON config plus lazy radio objects only. Full cfg is
    evaluator-private. Do not publish this JSON as the Public Observation API.
    """
    _sha_string(generator_source_sha256)
    def walk(value,in_public=False):
        if isinstance(value,LazyKeyedRadio):
            if in_public:raise ValueError('latent radio cannot be public')
            if value._parameters['generator_source_sha256']!=generator_source_sha256:raise ValueError('mixed generator source')
            return {'__v7_lazy_radio__':value.recipe()}
        if isinstance(value,dict):return {k:walk(v,in_public or k=='public_model') for k,v in value.items()}
        if isinstance(value,list):return [walk(v,in_public) for v in value]
        if value is None or type(value) in (str,int,float,bool):return value
        raise TypeError('private config contains unreviewed non-JSON object')
    record=dict(schema=PRIVATE_SCHEMA,generator_source_sha256=generator_source_sha256,
        path_encoding='recipe, not eager realization',physical_config=walk(cfg),public_model_sha256=_hash(cfg['public_model']))
    record['private_recipe_sha256']=_hash(record)
    return record

def restore_private_config(record,*,expected_generator_source_sha256):
    if record.get('schema')!=PRIVATE_SCHEMA:raise ValueError('private format')
    if _hash({k:v for k,v in record.items() if k!='private_recipe_sha256'})!=record.get('private_recipe_sha256'):raise ValueError('private recipe checksum')
    if record['generator_source_sha256']!=expected_generator_source_sha256:raise ValueError('generator mismatch')
    def walk(value,in_public=False):
        if isinstance(value,dict):
            if set(value)=={'__v7_lazy_radio__'}:
                if in_public:raise ValueError('latent recipe cannot be public')
                return LazyKeyedRadio.from_recipe(value['__v7_lazy_radio__'],expected_generator_source_sha256)
            return {k:walk(v,in_public or k=='public_model') for k,v in value.items()}
        if isinstance(value,list):return [walk(v,in_public) for v in value]
        return value
    cfg=walk(record['physical_config'])
    if _hash(cfg['public_model'])!=record['public_model_sha256']:raise ValueError('public law changed')
    return cfg
