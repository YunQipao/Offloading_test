"""Route D candidate SOURCE ONLY; not compiled, imported, fitted or certified.

Actor-only __call__ never calls critic, optimizers or trajectory recording.
Same full-batch behavior class as mature controls, not full M1 optimum.
Platform imports are deferred to policy construction, not source inspection.
"""
import hashlib
import json
import math
from collections import deque

import torch
from torch import nn
from torch.distributions import Categorical

SCHEMA_VERSION = 'v7-joint-set-v1-source2-own-associations'
# Explicit names are normative; variable candidate counts have NO padded rows.
JOB = 'input result work age bound ack uploaded progress_present progress_age selected command_age upload_received result_received result_usable'.split()
USER = 'known unbound bound outstanding_local remote_bytes peak_rate progress_rate progress_present progress_age'.split()
WORKER = 'local speed allowance report_present snapshot_age receipt_age waiting running started completed debt usage_slope usage_present throttle_delta throttle_count_delta'.split()
GLOBAL = 'known unbound completed eligible forward downlink gateway_reserved edge_reserved elapsed window delay report_cpu report_period control_bytes'.split()
CANDIDATE_BASE = 'none local input result work age remaining airtime cpu forward reverse down command feedback debt allowance snapshot_age report_present gateway_reserved edge_reserved virtual_work virtual_bytes selected progress_age'.split()
# Preserve action-to-own-user and action-to-destination-worker associations.
# The same public rows already exist in the pooled context; no new information.
CANDIDATE = CANDIDATE_BASE + ['own_user_'+k for k in USER] + ['destination_worker_'+k for k in WORKER]
SCHEMA = dict(version=SCHEMA_VERSION,job=JOB,user=USER,worker=WORKER,global_fields=GLOBAL,
              candidate=CANDIDATE,
              association='candidate base + exact owning-user row + destination-worker row; None zero tails',
              hidden_width=32,bindings='all known unbound release/id order',
              ages='log1p(x/T0)',padding='none; exact variable rows',reward='negative whole holding /200')
SCHEMA_HASH = hashlib.sha256(json.dumps(SCHEMA,sort_keys=True).encode()).hexdigest()


def row(names, **values):
    if set(names) != set(values): raise ValueError('feature names differ from schema')
    out = [float(values[k]) for k in names]
    if not all(math.isfinite(x) for x in out): raise ValueError('nonfinite feature')
    return out


class PublicFeatures:
    """Per-episode public history. Never takes env, seed, reward or private config."""
    def __init__(self):
        from simulator.v7_platform.actor_only_baseline import ActorOnlyBaseline
        self.common = ActorOnlyBaseline('AVG_EFT','M0_COMMON')
        self.previous = None
        self.report_history = {}
        self.progress_history = {}

    def begin(self, public):
        # Shared bridge already detached/validated public; begin_view validates law.
        view = self.common.begin_view(public)
        if public['location_job_order'] != list(view.unbound_job_ids): raise ValueError('order')
        return Snapshot(public, view, self)


class Snapshot:
    def __init__(self, public, virtual, owner):
        self.p,self.v,self.owner = public,virtual,owner
        self.law,self.now = public['public_model'],public['time_ms']
        self.jobs = {j['id']:j for j in public['descriptors']}
        self.commands = {r['job_id']:r for r in public['commands']}
        self.progress = {r['job_id']:r for r in public['progress']}
        self.status = {r['job_id']:r for r in public['gateway_job_status']}
        self.reports = {(r['worker_kind'],r['worker_id']):r for r in public['reports']}
        self.w,self.b,self.o = (max(self.law[k]) for k in ('mark_work_ms','mark_input_bytes','mark_result_bytes'))
        peaks = self.law['uplink_scale_bytes_per_ms']
        self.t0 = max(1,max(self.law['edge_P_ms']),self.w/self.law['local_speed'],self.b/min(peaks))
        self.initial_debt = dict(virtual.state['D'])
        self.initial_gateway = virtual.state['gateway_reserved']
        self._observe_history()
        self.job_rows = [self.job(jid) for jid in sorted(self.jobs)]
        self.user_rows = [self.user(u) for u in range(20)]
        self.worker_keys = [('local',u) for u in range(20)]+[('edge',d) for d in range(1,4)]
        self.worker_rows = [self.worker(k) for k in self.worker_keys]
        self.global_row = self.global_features()

    def time(self,x):
        if x < 0: raise ValueError('negative duration')
        return math.log1p(float(x)/self.t0)

    def _observe_history(self):
        for key,r in self.reports.items():
            history = self.owner.report_history.setdefault(key,deque(maxlen=2))
            if not history or history[-1]['sequence'] != r.get('sequence'):
                history.append(dict(r))
        for jid,r in self.progress.items():
            h = self.owner.progress_history.setdefault(jid,deque(maxlen=2))
            if not h or h[-1]['service_end_ms'] != r['service_end_ms']:
                h.append(dict(r))

    def done(self,jid):
        c,g = self.commands.get(jid,{}),self.status.get(jid,{})
        return c.get('result_ack_ms') is not None or g.get('usable_ack_received_ms') is not None

    def job(self,jid):
        j,c,r,g = self.jobs[jid],self.commands.get(jid,{}),self.progress.get(jid,{}),self.status.get(jid,{})
        return row(JOB,input=j['input_bytes']/self.b,result=j['result_bytes']/self.o,
            work=j['estimated_work_ms']/self.w,age=self.time(self.now-j['release_ms']),
            bound=bool(c),ack=c.get('ack_received_ms') is not None,
            uploaded=r.get('uploaded_bytes',0)/j['input_bytes'],progress_present=bool(r),
            progress_age=self.time(self.now-r['received_ms']) if r else 0,
            selected=jid==self.owner.previous,
            command_age=self.time(self.now-c['issued_ms']) if c else 0,
            upload_received=g.get('upload_received_ms') is not None,
            result_received=g.get('result_received_ms') is not None,result_usable=self.done(jid))

    def user(self,u):
        ids = [jid for jid,j in self.jobs.items() if j['user']==u]
        local_work,remote = 0,0
        slopes,ages = [],[]
        for jid in ids:
            c,j = self.commands.get(jid),self.jobs[jid]
            if c and not self.done(jid):
                if c['destination']==0: local_work += j['estimated_work_ms']
                else: remote += max(0,j['input_bytes']-self.progress.get(jid,{}).get('uploaded_bytes',0))
            h = self.owner.progress_history.get(jid,())
            if len(h)==2 and h[-1]['service_end_ms']>h[0]['service_end_ms']:
                slopes.append((h[-1]['uploaded_bytes']-h[0]['uploaded_bytes'])/(h[-1]['service_end_ms']-h[0]['service_end_ms']))
                ages.append(self.now-h[-1]['received_ms'])
        peak = self.law['uplink_scale_bytes_per_ms'][u]
        return row(USER,known=len(ids)/10,unbound=sum(j not in self.commands for j in ids)/10,
            bound=sum(j in self.commands for j in ids)/10,outstanding_local=local_work/(10*self.w),
            remote_bytes=remote/(10*self.b),peak_rate=peak/max(self.law['uplink_scale_bytes_per_ms']),
            progress_rate=(sum(slopes)/len(slopes)/peak) if slopes else 0,
            progress_present=bool(slopes),progress_age=self.time(min(ages)) if ages else 0)

    def worker(self,key):
        r = self.reports.get(key); h = self.owner.report_history.get(key,())
        speed = self.law['local_speed'] if key[0]=='local' else self.law['edge_speed'][key[1]-1]
        allowance = 1 if key[0]=='local' else self.law['edge_Q_ms'][key[1]-1]/self.law['edge_P_ms'][key[1]-1]
        slope,td,tc,present = 0,0,0,False
        if len(h)==2 and h[-1]['snapshot_ms']>h[0]['snapshot_ms']:
            dt = h[-1]['snapshot_ms']-h[0]['snapshot_ms']; present=True
            slope = (h[-1].get('usage_cpu_ms',0)-h[0].get('usage_cpu_ms',0))/dt
            td = h[-1].get('own_throttle_ms',0)-h[0].get('own_throttle_ms',0)
            tc = h[-1].get('own_throttle_count',0)-h[0].get('own_throttle_count',0)
            if min(slope,td,tc)<0: raise ValueError('nonmonotone report counters')
        return row(WORKER,local=key[0]=='local',speed=speed/max(self.law['edge_speed']),allowance=allowance,
            report_present=r is not None,snapshot_age=self.time(self.now-r['snapshot_ms']) if r else 0,
            receipt_age=self.time(self.now-r['received_ms']) if r else 0,
            waiting=len(r.get('waiting_job_ids',[]))/200 if r else 0,
            running=float(r.get('running_job_id') is not None) if r else 0,
            started=len(r.get('started_job_ids',[]))/200 if r else 0,
            completed=len(r.get('completed_job_ids',[]))/200 if r else 0,
            debt=self.v.state['D'][key]/(200*self.t0),usage_slope=slope,usage_present=present,
            throttle_delta=self.time(td),throttle_count_delta=math.log1p(tc))

    def global_features(self):
        s,l = self.v.state,self.law
        return row(GLOBAL,known=len(self.jobs)/200,unbound=len(self.p['location_job_order'])/200,
            completed=sum(self.done(j) for j in self.jobs)/200,eligible=(len(self.p['upload_choices'])-1)/200,
            forward=s['fwd']/l['buffers']['gateway_input_bytes'],
            downlink=s['down_ready']/l['buffers']['gateway_output_bytes'],
            gateway_reserved=s['gateway_reserved']/l['buffers']['gateway_input_bytes'],
            edge_reserved=sum(s['edge_reserved'].values())/(3*l['buffers']['edge_input_bytes']),
            elapsed=self.time(self.now),window=math.log1p(self.now/max(1,l['arrival_window_ms'])),
            delay=self.time(self.p.get('previous_decision_delay_ms') or 0),
            report_cpu=self.time(l['reports_cpu_ms']),report_period=self.time(l['reports_period_ms']),
            control_bytes=(l['descriptor_bytes']+l['grant_bytes']+l['command_receipt_ack_bytes']+l['delivery_ack_bytes']+l['progress_feedback_bytes']+l['reports_base_bytes']+l['reports_bytes_per_id'])/self.b)

    def candidate(self,jid,d=None,upload=False):
        if jid is None: return row(CANDIDATE,**{k:float(k=='none') for k in CANDIDATE})
        j,l,s = self.jobs[jid],self.law,self.v.state
        if upload: d=self.commands[jid]['destination']
        key = ('local',j['user']) if d==0 else ('edge',d)
        r,p = self.reports.get(key),self.progress.get(jid)
        speed = l['local_speed'] if d==0 else l['edge_speed'][d-1]
        remaining=max(0,j['input_bytes']-(p or {}).get('uploaded_bytes',0))
        mean=l['uplink_scale_bytes_per_ms'][j['user']]*sum(a*b for a,b in zip(l['radio_pi'],l['radio_factors']))
        values=dict(none=0,local=d==0,input=j['input_bytes']/self.b,result=j['result_bytes']/self.o,
            work=j['estimated_work_ms']/self.w,age=self.time(self.now-j['release_ms']),remaining=remaining/self.b,
            airtime=self.time((remaining if upload else j['input_bytes'])/mean) if d else 0,
            cpu=self.time(j['estimated_work_ms']/speed),forward=self.time(j['input_bytes']/l['forward_bytes_per_ms']+l['fabric_propagation_ms']) if d else 0,
            reverse=self.time(j['result_bytes']/l['reverse_bytes_per_ms']+l['fabric_propagation_ms']) if d else 0,
            down=self.time(j['result_bytes']/l['downlink_bytes_per_ms']+l['radio_propagation_ms']) if d else 0,
            command=self.time(l['grant_bytes']/l['downlink_bytes_per_ms']+l['command_receipt_ack_bytes']/mean+2*l['radio_propagation_ms']),
            feedback=self.time(l['feedback_ms']+l['progress_feedback_bytes']/mean),debt=s['D'][key]/(200*self.t0),
            allowance=1 if d==0 else l['edge_Q_ms'][d-1]/l['edge_P_ms'][d-1],
            snapshot_age=self.time(self.now-r['snapshot_ms']) if r else 0,report_present=r is not None,
            gateway_reserved=s['gateway_reserved']/l['buffers']['gateway_input_bytes'],
            edge_reserved=0 if d==0 else s['edge_reserved'][d]/l['buffers']['edge_input_bytes'],
            virtual_work=max(0,s['D'][key]-self.initial_debt[key])/(200*self.t0),
            virtual_bytes=max(0,s['gateway_reserved']-self.initial_gateway)/(200*self.b),
            selected=jid==self.owner.previous,progress_age=self.time(self.now-p['received_ms']) if p else 0)
        # IDs are used only for public joins, never encoded numerically. The
        # owner row is the same causal snapshot row used in global pooling;
        # worker(row) additionally retains current virtual debt for this head.
        own_user = self.user_rows[j['user']]
        destination_worker = self.worker(key)
        values.update(('own_user_'+name,value) for name,value in zip(USER,own_user))
        values.update(('destination_worker_'+name,value) for name,value in zip(WORKER,destination_worker))
        return row(CANDIDATE,**values)


def mlp(n,out=32): return nn.Sequential(nn.Linear(n,32),nn.Tanh(),nn.Linear(32,out),nn.Tanh())


class JointActor(nn.Module):
    def __init__(self):
        super().__init__()
        self.job=mlp(len(JOB)); self.user=mlp(len(USER)); self.worker=mlp(len(WORKER)); self.global_net=mlp(len(GLOBAL))
        self.route=mlp(len(CANDIDATE)); self.upload=mlp(len(CANDIDATE))
        self.route_score=nn.Sequential(nn.Linear(160,32),nn.Tanh(),nn.Linear(32,1))
        self.upload_score=nn.Sequential(nn.Linear(160,32),nn.Tanh(),nn.Linear(32,1))

    def context(self,base):
        def pool(net,x): return net(x).mean(0) if x.shape[0] else x.new_zeros(32)
        return torch.cat((pool(self.job,base['job']),pool(self.user,base['user']),
                          pool(self.worker,base['worker']),self.global_net(base['global'])))

    def logits(self,context,rows,mask,kind):
        enc,score = (self.route,self.route_score) if kind=='route' else (self.upload,self.upload_score)
        z=enc(rows); out=score(torch.cat((context.expand(z.shape[0],-1),z),dim=1)).squeeze(-1)
        if not bool(mask.any()): raise ValueError('empty action support')
        return out.masked_fill(~mask,-torch.inf)

    def decide(self,public,features,*,greedy=True,generator=None,record=False,forced=None):
        snap=features.begin(public)
        base={k:torch.tensor(v,dtype=torch.float32).reshape(-1,len(names)) for k,v,names in
              [('job',snap.job_rows,JOB),('user',snap.user_rows,USER),('worker',snap.worker_rows,WORKER)]}
        base['global']=torch.tensor(snap.global_row,dtype=torch.float32)
        context=self.context(base)
        # Head records are trainer-only; actor-only path constructs none.
        heads=[] if record else None
        if forced is not None:
            order=[r['job_id'] for r in forced['assignments']]
            if order != public['location_job_order']: raise ValueError('teacher must share full-batch class')
        def choose(kind,rows,mask,target=None):
            x=torch.tensor(rows,dtype=torch.float32); m=torch.tensor(mask,dtype=torch.bool)
            logits=self.logits(context,x,m,kind)
            if target is not None: a=int(target)
            elif greedy: a=int(torch.argmax(logits).item())
            else: a=int(torch.multinomial(torch.softmax(logits,dim=-1),1,generator=generator).item())
            if not 0<=a<len(mask) or not mask[a]: raise ValueError('masked/invalid teacher action')
            if record: heads.append(dict(kind=kind,rows=x,mask=m,action=a,forced=sum(mask)==1))
            return a
        for i,jid in enumerate(public['location_job_order']):
            d=choose('route',[snap.candidate(jid,d) for d in range(4)],snap.v.legal_mask(jid),
                     forced['assignments'][i]['destination'] if forced is not None else None)
            if record: heads[-1].update(job_id=jid,choice_ids=list(range(4)))
            snap.v.virtual_commit(jid,d)
        choices=public['upload_choices']
        target=choices.index(forced['uplink_job_id']) if forced is not None else None
        u=choices[choose('upload',[snap.candidate(j,upload=True) for j in choices],[True]*len(choices),target)]
        if record: heads[-1].update(job_id=None,choice_ids=list(choices))
        action=dict(assignments=[dict(r) for r in snap.v.assignments],uplink_job_id=u)
        features.previous=u
        if not record: return action
        trace=dict(base=base,heads=heads)
        logp,entropy,valid=self.evaluate(trace)
        return action,trace,logp,entropy,valid,context

    def evaluate(self,trace):
        ctx=self.context(trace['base']); zero=ctx.sum()*0
        lp,entropy,valid=zero,zero,0
        for h in trace['heads']:
            if h['forced']: continue  # no padding/forced-action policy gradient
            dist=Categorical(logits=self.logits(ctx,h['rows'],h['mask'],h['kind']))
            lp=lp+dist.log_prob(torch.tensor(h['action'])); entropy=entropy+dist.entropy(); valid+=1
        return lp,entropy,valid


class PublicCritic(nn.Module):
    # Fixed SI conversion, not fitted/tuned from workload scores. Network's
    # scalar coordinate is seconds; public forward remains physical model ms.
    value_unit_ms = 1000
    def __init__(self):
        super().__init__(); self.value=nn.Sequential(nn.Linear(128,32),nn.Tanh(),nn.Linear(32,1))
        # Preserve the original physical initial V at matched draws in real
        # arithmetic; float32 division/multiplication can have roundoff.
        with torch.no_grad():
            self.value[-1].weight.div_(self.value_unit_ms)
            self.value[-1].bias.div_(self.value_unit_ms)
    def forward(self,public_context):
        return self.value_unit_ms*self.value(public_context.detach()).squeeze(-1)


class ActorOnlyPolicy:
    """One instance per episode. No critic reference, optimizer, logs or sampler."""
    def __init__(self,actor):
        self.actor=actor.eval(); self.features=PublicFeatures()
    def __call__(self,public):
        with torch.inference_mode(): return self.actor.decide(public,self.features,greedy=True,record=False)
