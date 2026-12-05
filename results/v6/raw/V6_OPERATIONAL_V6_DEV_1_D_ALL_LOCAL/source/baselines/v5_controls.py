"""Operational BC1 bounded mature searches; no training or new-method claim.

Only JSON observation enters. Predictions are known-frontier approximations,
not causal exact optima or calibrated expected full-workload objectives.
"""
import copy
import hashlib
import json
import math
import sys
from collections import OrderedDict
from baselines.v5_forecast import (Counters,ForecastLimit,PlanCalendar,RadioEvidence,WorkerCaches,EPS,retained_size,causal_key_value)

class SnapshotForecast:
    def __init__(self,controller,observation):
        self.owner=controller;self.obs=observation;self.law=observation['public_model']
        self.count=controller.count;self.radio=controller.radio;self.workers=controller.workers
        self.diag=controller.diag;self.service=controller.service
        self.commands={r['job_id']:r for r in observation['commands']}
        self.status={r['job_id']:r for r in observation['gateway_job_status']}
        self.progress={r['job_id']:r for r in observation['progress']}
        self.descriptors={r['id']:r for r in observation['descriptors']}
        self.delay=(observation['previous_decision_delay_ms'] if observation['previous_decision_delay_ms'] is not None
                    else self.law['decision_interval_ms'])
        if self.law.get('declared_controller_cost_regime') == 'COMMON_FIXED_5MS':
            stages = self.law.get('fixed_reference_stage_budgets_ms')
            if stages != [4, 1]:
                raise ValueError('unreviewed structural decision clock')
            self.delay = sum(stages)
        self.previous_payload=controller.previous_payload
        self.frontier={}
        for jid,j in self.descriptors.items():
            g=self.status.get(jid,{})
            done=(g.get('usable_ack_received_ms') is not None or
                ('result_serialized_ms' in g and g['result_serialized_ms']+self.law['radio_propagation_ms']<=observation['time_ms']))
            # Local usable evidence also arrives in a paid report's completed-ID list.
            if jid in self.workers.known_positive and self.commands.get(jid,{}).get('destination')==0:
                done=True
            if not done:self.frontier[jid]=dict(j)
        self.unbound=sorted([i for i in self.frontier if i not in self.commands],
            key=lambda i:(self.frontier[i]['release_ms'],i))
        self.pending=[i for i in self.frontier if (i not in self.commands or self.commands[i]['destination']!=0)
            and not any(k in self.status.get(i,{}) for k in ('upload_received_ms','forward_serialized_ms','result_received_ms','result_serialized_ms'))
            and i not in self.workers.known_positive]
        self.ready=sorted([i for i in self.pending if i in self.commands and self.commands[i]['destination']!=0
            and self.commands[i]['ack_received_ms'] is not None and 'upload_received_ms' not in self.status.get(i,{})
            and self.frontier[i]['input_bytes']>self.progress.get(i,{}).get('uploaded_bytes',0)])
        self.base_rank=sorted(self.pending,key=lambda i:(self.remaining_airtime(i),self.frontier[i]['release_ms'],i))
        self.wait_dest={i:0 for i in self.unbound}
        self.cache=OrderedDict();self.best_scenarios={};self.score_cache_bytes=0
        self.prefix_cache={};self.prefix_context=None;self.prefix_cache_bytes=0
        public_state=dict(observation=self.obs,delay=self.delay,previous_active=self.previous_payload,
            frontier=self.frontier,diag=self.diag,service=self.service,
            worker_states=self.workers.states,report_versions=self.workers.report_versions,
            usage_history=self.workers.usage_history,known_ready=self.workers.known_ready,
            known_positive=self.workers.known_positive,predicted_done=self.workers.predicted_done,
            pending_reports=self.workers.pending_reports,radio_anchor=self.radio.anchor,radio_last=self.radio.last)
        self.prefix_public_key=hashlib.sha256(json.dumps(causal_key_value(public_state),
            separators=(',',':'),allow_nan=False).encode()).hexdigest()
    def remaining_airtime(self,jid):
        j=self.frontier[jid]
        remaining=max(0,j['input_bytes']-self.progress.get(jid,{}).get('uploaded_bytes',0))
        return remaining/self.radio.rate(j['user'],self.obs['time_ms'],self.diag=='B_CPU')
    def feasible(self,bindings):
        b=self.law['buffers'];gateway=sum(r['gateway_input'] for r in self.obs['reservations'])
        edges={j:sum(r['edge_input'] for r in self.obs['reservations'] if r['destination']==j)
            for j in range(1,self.law['edges']+1)}
        for jid,dest in bindings.items():
            if dest<=0:continue
            size=self.frontier[jid]['input_bytes'];gateway+=size;edges[dest]+=size
        return gateway<=b['gateway_input_bytes'] and all(n<=b['edge_input_bytes'] for n in edges.values())
    def score(self,plan):
        self.count.add('score_calls')
        key=json.dumps(plan,sort_keys=True,separators=(',',':'))
        if key in self.cache:
            self.count.add('cache_hits');return self.cache[key]
        if not self.feasible(plan['bindings']):return (math.inf,math.inf,{},[])
        completions={i:[] for i in self.frontier};control=[]
        for s in range(4):
            self.count.add('quadrature_branches')
            perjob,paid=self.calendar_for_plan(s,plan).score()
            if perjob is None:
                value=(math.inf,math.inf,{},[]);break
            for i in completions:
                if i not in perjob:raise ForecastLimit('forecast omitted a known unfinished job')
                completions[i].append(perjob[i])
            control.append(paid)
        else:
            means={i:sum(v)/4 for i,v in completions.items()}
            value=(sum(means.values()),sum(control)/4,means,completions)
        size=retained_size((key,value))
        self.cache[key]=value;self.score_cache_bytes+=size
        self.trim_forecast_memory()
        return value
    def trim_forecast_memory(self):
        if self.prefix_cache_bytes>32*1024*1024:
            raise ForecastLimit('shared prefix alone exceeds existing forecast memory cap')
        while len(self.cache)>4096 or self.score_cache_bytes+self.prefix_cache_bytes>32*1024*1024:
            old,v=self.cache.popitem(last=False)
            self.score_cache_bytes-=retained_size((old,v))
    def calendar_for_plan(self,scenario,plan):
        # WAIT continuation context is conservatively part of the key even
        # though the strict prefix cannot read it. No cache crosses snapshots.
        context=json.dumps(self.wait_dest,sort_keys=True,separators=(',',':'))
        if context!=self.prefix_context:
            self.prefix_cache.clear();self.prefix_cache_bytes=0;self.prefix_context=context
            self.count.add('prefix_contexts')
        key=(self.prefix_public_key,context,scenario)
        metrics=('explicit_world_slots','calendar_events','terminal_events','calendar_terminal_events',
                 'generated_messages','generated_reports','positive_evidence_corrections')
        if key not in self.prefix_cache:
            before={name:self.count.values.get(name,0) for name in metrics}
            prefix=PlanCalendar(self,scenario,plan)
            prefix.explicit(prefix.apply_at,finalize_boundary=False)
            prefix.plan=None  # unused before apply; never retain a candidate plan in the shared cache
            # Cached templates need no owner references; clones inject the same
            # live F/law/counters. Avoid an F->prefix->F retention cycle.
            prefix.F=None;prefix.law=None;prefix.count=None
            delta={name:self.count.values.get(name,0)-before[name] for name in metrics}
            self.prefix_cache[key]=dict(calendar=prefix,work=delta,uses=0)
            self.count.add('prefix_builds')
            for name,n in delta.items():self.count.add('prefix_actual_'+name,n)
            # Exclude shared F/law/counters/plan from storage accounting to avoid
            # traversing their owner cycle; include all owned cached objects.
            storage={cache_key:dict(work=item['work'],uses=item['uses'],calendar={k:v
                for k,v in item['calendar'].__dict__.items() if k not in ('F','law','count')})
                for cache_key,item in self.prefix_cache.items()}
            # Includes keys/work/uses/wrapper dictionaries, retained rank and all
            # owned state. Extra actual object/__dict__ overhead is conservatively
            # added; common F/law/counters are already present in the 64MiB scope.
            self.prefix_cache_bytes=retained_size(storage)+sum(sys.getsizeof(item['calendar'])+
                sys.getsizeof(item['calendar'].__dict__) for item in self.prefix_cache.values())
            self.trim_forecast_memory()
        cached=self.prefix_cache[key]
        self.count.add('prefix_clones')
        for name,n in cached['work'].items():
            self.count.add('prefix_reference_equivalent_'+name,n)
            if cached['uses']:self.count.add('prefix_reused_'+name,n)
        cached['uses']+=1
        return cached['calendar'].clone_for_plan(self,plan)
    def encoding(self,plan):
        # Binding ties: paid bytes precede lexicographic WAIT/local/edge action.
        binding=tuple((i,plan['bindings'].get(i,-1)) for i in sorted(plan['bindings']))
        # Real idle ties after every real payload; future rank is a deterministic final tie.
        active=math.inf if plan['active'] is None else plan['active']
        return binding,active,tuple(plan['rank'])
    def better(self,p,q,own=None):
        pv=self.score(p);qv=self.score(q)
        ps=pv[0] if own is None else pv[2].get(own,math.inf)
        qs=qv[0] if own is None else qv[2].get(own,math.inf)
        if ps<qs-EPS:return True
        if qs<ps-EPS:return False
        if pv[1]!=qv[1]:return pv[1]<qv[1]
        return self.encoding(p)<self.encoding(q)
    def select(self,candidates,own=None):
        best=None
        for p in candidates:
            if best is None or self.better(p,best,own):best=p
        if best is None or not math.isfinite(self.score(best)[0]):
            raise ForecastLimit('no finite complete known-frontier plan')
        return best
    def bind_options(self,plan,jid):
        for dest in [-1]+list(range(self.law['edges']+1)):
            p=copy.deepcopy(plan);p['bindings'][jid]=dest
            if self.feasible(p['bindings']):yield p
    def provisional(self):
        p=dict(bindings={i:0 for i in self.unbound},rank=list(self.base_rank),active=None)
        for i in self.unbound:
            # Provisional own-EFT sweep excludes WAIT as specified in BC1 initialization.
            candidates=[]
            for dest in range(self.law['edges']+1):
                trial=copy.deepcopy(p);trial['bindings'][i]=dest
                if self.feasible(trial['bindings']):candidates.append(trial)
            p=self.select(candidates,own=i)
            self.wait_dest[i]=p['bindings'][i]
        # Scores with WAIT depend on frozen wait_dest; none were cached before this point.
        self.cache.clear();self.score_cache_bytes=0
        return p
    def association(self,plan,full_sum):
        p=plan
        for i in self.unbound:p=self.select(self.bind_options(p,i),None if full_sum else i)
        return p
    def dispatch(self,plan):
        candidates=[]
        for jid in self.ready+[None]:
            p=copy.deepcopy(plan);p['active']=jid;candidates.append(p)
        return self.select(candidates)
    def search(self,family):
        p=self.provisional()
        if family=='ACTION_CONDITIONED_PREDICTOR_ZF':
            p=self.association(p,True);p=self.dispatch(p)
        else:
            p=self.association(p,False);p=self.dispatch(p)
            if family=='MATURE_CALENDAR':
                p=self.association(p,True)
                for jid in sorted(self.pending,key=lambda i:(self.frontier[i]['release_ms'],i)):
                    rank=[i for i in p['rank'] if i!=jid];candidates=[]
                    for at in range(len(rank)+1):
                        trial=copy.deepcopy(p);trial['rank']=rank[:at]+[jid]+rank[at:];candidates.append(trial)
                    p=self.select(candidates)
                p=self.dispatch(p)
        value=self.score(p)
        self.best_scenarios=value[3]
        return p,value

class BC1Controller:
    def __init__(self,family='MATURE_CALENDAR',service='ideal_bucket'):
        valid=('SEPARATE','MATURE_CALENDAR','ACTION_CONDITIONED_PREDICTOR_ZF','A_NETWORK','B_CPU')
        if family not in valid:raise ValueError('unimplemented policy family')
        self.family=family;self.service=service;self.diag=family if family in ('A_NETWORK','B_CPU') else None
        self.count=Counters();self.radio=None;self.workers=None;self.previous_payload=None
        self.actions=[];self.summaries=[]
    def __call__(self,observation):
        law=observation['public_model']
        if law['version']!='main-law-v1':
            raise ForecastLimit('E1 exact finite-world history filter is not implemented; no proxy substitution')
        if self.radio is None:
            self.radio=RadioEvidence(law,self.count);self.workers=WorkerCaches(law,self.count,self.diag,self.service)
        self.radio.update(observation)
        descriptors={j['id']:j for j in observation['descriptors']}
        commands={j['job_id']:j for j in observation['commands']}
        status={j['job_id']:j for j in observation['gateway_job_status']}
        self.workers.update(observation,descriptors,commands,status)
        F=SnapshotForecast(self,observation)
        if not F.frontier:
            action=dict(assignments=[],uplink_job_id=None)
            self.previous_payload=None
            return action
        before=dict(self.count.values)
        plan,value=F.search('SEPARATE' if self.diag else self.family)
        action=dict(assignments=[dict(job_id=i,destination=d) for i,d in sorted(plan['bindings'].items()) if d>=0],
                    uplink_job_id=plan['active'])
        self.previous_payload=plan['active']
        self.actions.append(dict(snapshot_ms=observation['time_ms'],action=action))
        del self.actions[:-4096]
        self.summaries.append(dict(snapshot_ms=observation['time_ms'],known_frontier=len(F.frontier),
            known_unbound=len(F.unbound),known_ready=len(F.ready),forecast_sum_remaining_ms=value[0],
            projected_mean_ms=value[2],uncalibrated_p90_ms={str(i):sorted(v)[3] for i,v in value[3].items()},
            applied_delay_forecast_ms=F.delay,search_counts={k:self.count.values[k]-before.get(k,0) for k in self.count.values}))
        del self.summaries[:-4096]
        size=retained_size((self.__dict__,F.cache,F.prefix_cache,observation))
        self.count.values['history_bytes']=size
        if size>64*1024*1024:raise ForecastLimit('controller history memory cap reached')
        return action
    def evidence(self):
        return dict(family=self.family,definition='BC1',approximate_known_frontier=True,
            calibrated_posterior=False,exact_optimum=False,fitted_artifacts=False,
            counters=self.count.values,decision_summaries=self.summaries,
            limitations=['four correlated quadrature atoms','stationary mean host',
                'known-frontier only','report-anchored remote queue reconstruction',
                'finite explicit horizon and fluid terminal approximation'])
