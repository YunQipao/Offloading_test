"""BC1 deterministic arithmetic forecasts. No evaluator dependency or RNG.

This module owns approximate forecast objects constructed from delivered JSON.
It never imports or calls Kernel, an experiment runner, an environment or a
physical workload generator. Predicted reports are not real observations.
"""
import copy
import heapq
import math
import sys
from collections import OrderedDict

EPS = 1e-9  # milliseconds = preregistered 1e-12 seconds
RANK = {'result':0,'delivery_ack':0,'command':1,'command_ack':1,'input':1,'progress':1,'report':2}

class ForecastLimit(RuntimeError):
    pass

def retained_size(value,seen=None):
    """Bound retained Python storage, including container/object overhead."""
    if seen is None:seen=set()
    ident=id(value)
    if ident in seen:return 0
    seen.add(ident);size=sys.getsizeof(value)
    if isinstance(value,dict):
        size+=sum(retained_size(k,seen)+retained_size(v,seen) for k,v in value.items())
    elif isinstance(value,(list,tuple,set)):
        size+=sum(retained_size(v,seen) for v in value)
    elif hasattr(value,'__dict__'):
        size+=retained_size(value.__dict__,seen)
    return size

class Counters:
    def __init__(self):
        self.values=dict(score_calls=0,cache_hits=0,quadrature_branches=0,explicit_world_slots=0,
            terminal_events=0,generated_messages=0,generated_reports=0,filter_updates=0,
            inconsistent_anchors=0,positive_evidence_corrections=0,stale_measurements=0,
            radio_inconsistencies=0,worker_rebuilds=0,history_bytes=0)
    def add(self,name,n=1):
        self.values[name]=self.values.get(name,0)+n
        if name in ('calendar_events','terminal_events'):
            self.values['calendar_terminal_events']=self.values.get('calendar_terminal_events',0)+n
            if self.values['calendar_terminal_events']>20000000:
                raise ForecastLimit('combined calendar/terminal event ceiling reached')
        ceiling={'score_calls':2000000,'explicit_world_slots':20000000,'terminal_events':20000000}.get(name)
        if ceiling is not None and self.values[name]>ceiling:
            raise ForecastLimit(name+' ceiling reached')


def inverse(values, probabilities, quantile):
    c=0.0
    for value,p in zip(values,probabilities):
        c+=p
        if quantile <= c+1e-15:
            return value
    return values[-1]


def weights_after(weights, pi, persistence, transitions):
    keep=persistence**max(0,transitions)
    return [keep*w+(1-keep)*p for w,p in zip(weights,pi)]

class RadioEvidence:
    def __init__(self,law,counters):
        self.law=law
        self.counters=counters
        self.anchor={u:(0,list(law['radio_pi'])) for u in range(law['users'])}
        self.last={}
    def update(self,observation):
        for row in sorted(observation['progress'],key=lambda r:(r.get('service_end_ms',-1),r['job_id'])):
            if not all(k in row for k in ('service_end_ms','positive_sequence','uploaded_bytes')):
                continue
            jid=row['job_id']; old=self.last.get(jid)
            if old is not None and row['positive_sequence']<=old['positive_sequence']:
                continue
            self.last[jid]=dict(row)
            descriptor=next((j for j in observation['descriptors'] if j['id']==jid),None)
            if descriptor is None:
                continue
            u=descriptor['user']; at=row['service_end_ms']-self.law['delta_ms']
            anchor,weights=self.anchor[u]
            consecutive=(row['positive_sequence']==1 if old is None else
                         row['positive_sequence']==old['positive_sequence']+1)
            if not consecutive:
                continue
            if at<anchor:
                self.counters.add('stale_measurements');continue
            step=self.law['state_duration_ms']
            weights=weights_after(weights,self.law['radio_pi'],self.law['persistence'],at//step-anchor//step)
            increment=row['uploaded_bytes']-(0 if old is None else old['uploaded_bytes'])
            scale=self.law['uplink_scale_bytes_per_ms'][u]
            compatible=[w if scale*f*self.law['delta_ms']+1>=increment else 0
                        for w,f in zip(weights,self.law['radio_factors'])]
            mass=sum(compatible)
            if mass<=0:
                compatible=list(self.law['radio_pi']);mass=1
                self.counters.add('radio_inconsistencies')
            self.anchor[u]=(at,[v/mass for v in compatible]);self.counters.add('filter_updates')
    def rate(self,u,t,fixed_prior=False):
        at,w=self.anchor[u]
        if fixed_prior:
            w=self.law['radio_pi'];at=0
        step=self.law['state_duration_ms']
        w=weights_after(w,self.law['radio_pi'],self.law['persistence'],t//step-at//step)
        rates=[self.law['uplink_scale_bytes_per_ms'][u]*f for f in self.law['radio_factors']]
        if any(r<=0 for r in rates):
            raise ForecastLimit('zero supported radio state requires reviewed hitting-time law')
        return 1/sum(p/r for p,r in zip(w,rates))

class CPU:
    def __init__(self,key,phase,bucket,speed,quota,period,host):
        self.key=key;self.phase=phase;self.bucket=bucket;self.speed=speed
        self.quota=quota;self.period=period;self.host=host
        self.queue=[];self.current=None;self.completed=set();self.pending=set()
        self.starts=[];self.finishes=[];self.last_report_size=128
        self.next_report=0;self.time=0
    def put(self,t,kind,ident,remaining,order=None):
        if kind=='app' and (ident in self.pending or ident in self.completed):
            return
        if kind=='app':self.pending.add(ident)
        heapq.heappush(self.queue,(t,0 if kind=='app' else 1,ident if order is None else order,
            dict(kind=kind,id=ident,remaining=float(remaining))))
    def select(self,t):
        if self.current is None and self.queue and self.queue[0][0]<=t+EPS:
            self.current=heapq.heappop(self.queue)[3]
            if self.current['kind']=='app':self.starts.append(self.current['id'])
    def consume(self,amount):
        record=self.current
        if record is None:return
        speed=self.speed if record['kind']=='app' else 1
        record['remaining']=max(0,record['remaining']-amount*speed)
    def finish(self):
        record=self.current;self.current=None
        if record['kind']=='app':
            self.completed.add(record['id']);self.pending.discard(record['id']);self.finishes.append(record['id'])
        return record

class WorkerCaches:
    """Incremental worker calendars, reanchored only by new reports/readiness.

    Network forecasting is constructed separately from current gateway evidence.
    No missing completion is treated as a right-censor likelihood.
    """
    def __init__(self,law,counters,diag=None,service='ideal_bucket'):
        self.law=law;self.counters=counters;self.states={};self.report_versions={};self.known_ready={}
        self.diag=diag;self.service=service
        self.usage_history={};self.known_positive={};self.predicted_done={};self.pending_reports={}
    def atom(self,job,s):
        q=(((s+job['id'])%4)+0.5)/4
        return job['estimated_work_ms']*inverse(self.law['work_multipliers'],self.law['work_probabilities'],q)
    def phase(self,s,j):
        q=(((s+0.5)/4)+j/3)%1
        return inverse(self.law['phase_support_ms'],self.law['phase_probabilities'],q)
    def bucket(self,key,phase,anchor,usage,s):
        if key[0]=='local':return 0
        j=key[1]-1;Q=self.law['edge_Q_ms'][j];P=self.law['edge_P_ms'][j]
        if anchor==0 and usage==0:return Q  # disclosed exact cold epoch, no earlier work
        reset=max(0,phase+math.floor((anchor-phase)/P)*P)
        quantum=self.law['counter_quantum_ms']
        if reset==0:
            L=max(0,Q-usage-quantum);V=min(Q,Q-usage)
            return L+((s+0.5)/4)*(V-L)
        history=self.usage_history.get(key,[])
        lows=[u for t,u in history if t<=reset];highs=[u for t,u in history if t>=reset]
        lo=lows[-1] if lows else 0;hi=highs[0] if highs else usage
        # Physical report encoding floors: U is in [encoded,encoded+quantum).
        L=max(0,Q-((usage+quantum)-lo),Q-(anchor-reset))
        V=min(Q,Q-(usage-(hi+quantum)))
        if L>V+EPS:
            self.counters.add('inconsistent_anchors');L,V=0,Q
        return min(Q,max(0,L+((s+0.5)/4)*(V-L)))
    def _new(self,key,s,anchor=0,usage=0):
        edge=key[0]=='edge';j=key[1]-1
        cpu=CPU(key,self.phase(s,j) if edge else 0,0,
            self.law['edge_speed'][j] if edge else self.law['local_speed'],
            self.law['edge_Q_ms'][j] if edge else 0,
            self.law['edge_P_ms'][j] if edge else 1,
            sum(v*p for v,p in zip(self.law['host_values'],self.law['host_pi'])) if edge else 1)
        cpu.bucket=self.bucket(key,cpu.phase,anchor,usage,s)
        cpu.time=anchor;cpu.next_report=(anchor//self.law['reports_period_ms']+1)*self.law['reports_period_ms'] if anchor else 0
        return cpu
    def update(self,obs,descriptors,commands,status):
        now=obs['time_ms'];law=self.law
        ready={};positive={};latest={}
        for r in obs['reports']:
            if r['running_job_id'] is not None:
                raise ForecastLimit('same-worker report unexpectedly contains a running application')
            key=(r['worker_kind'],r['worker_id']);latest[key]=r
            h=self.usage_history.setdefault(key,[])
            if not h or h[-1][0]<r['snapshot_ms']:
                h.append((r['snapshot_ms'],r['usage_cpu_ms']))
                del h[:-4096]
            for jid in r['completed_job_ids']:positive[jid]=r['received_ms']
        for jid,g in status.items():
            if any(field in g for field in ('result_received_ms','result_serialized_ms','usable_ack_received_ms')):
                positive[jid]=min(g[field] for field in ('result_received_ms','result_serialized_ms','usable_ack_received_ms') if field in g)
        self.known_positive.update(positive)
        for jid,j in descriptors.items():
            c=commands.get(jid);g=status.get(jid,{})
            if c is None:continue
            dest=c['destination'];key=('local',j['user']) if dest==0 else ('edge',dest)
            if dest==0:
                at=(g['command_serialized_ms']+law['radio_propagation_ms'] if 'command_serialized_ms' in g
                    else c['ack_received_ms'])
            else:
                at=(g['forward_serialized_ms']+law['fabric_propagation_ms'] if 'forward_serialized_ms' in g else None)
            if at is not None:ready[jid]=(key,at)
        keys=[('edge',j+1) for j in range(law['edges'])]+[('local',u) for u in range(law['users'])]
        for s in range(4):
            for key in keys:
                cachekey=(s,key);cpu=self.states.get(cachekey);r=latest.get(key)
                version=None if r is None else r['sequence']
                rebuild=cpu is None or self.report_versions.get(cachekey)!=version
                # Late gateway-ready evidence can require replay from last delivered anchor.
                if cpu is not None and any(k==key and at<cpu.time and jid not in self.known_ready
                    for jid,(k,at) in ready.items()):rebuild=True
                if rebuild:
                    anchor=0 if r is None else r['snapshot_ms'];usage=0 if r is None else r['usage_cpu_ms']
                    cpu=self._new(key,s,anchor,usage);self.counters.add('worker_rebuilds')
                    if r is not None:
                        cpu.last_report_size=r['encoded_bytes']
                        previous=-math.inf
                        for index,jid in enumerate(r['waiting_job_ids']):
                            if jid in descriptors:
                                enqueue=max(previous,ready.get(jid,(key,anchor))[1]);previous=enqueue
                                cpu.put(enqueue,'app',jid,self.atom(descriptors[jid],s),order=index)
                        for seq in range(r['sequence']+1,anchor//law['reports_period_ms']+2):
                            gen=(seq-1)*law['reports_period_ms']
                            if gen<=anchor:cpu.put(gen,'report',seq,law['reports_cpu_ms'])
                    self.states[cachekey]=cpu;self.report_versions[cachekey]=version
                arrivals=[]
                for jid,(k,at) in ready.items():
                    if k!=key or jid in self.known_positive:continue
                    if r is not None and at<=r['snapshot_ms']:
                        if jid not in r['waiting_job_ids']:continue
                    elif at>=cpu.time:
                        arrivals.append((at,jid))
                arrivals.sort();p=0
                while cpu.time<now:
                    t=cpu.time;self.counters.add('explicit_world_slots')
                    while p<len(arrivals) and arrivals[p][0]<=t:
                        _,jid=arrivals[p];cpu.put(t,'app',jid,self.atom(descriptors[jid],s));p+=1
                    if t>=cpu.next_report:
                        cpu.put(t,'report',t//law['reports_period_ms']+1,law['reports_cpu_ms'])
                        cpu.next_report=t+law['reports_period_ms']
                    if key[0]=='edge' and (t-cpu.phase)%cpu.period==0:cpu.bucket=cpu.quota
                    cpu.select(t)
                    if cpu.current:
                        speed=cpu.speed if cpu.current['kind']=='app' else 1
                        amount=min(law['delta_ms']*cpu.host,cpu.current['remaining']/speed)
                        if key[0]=='edge':
                            if self.diag=='A_NETWORK' or self.service=='smooth':
                                amount=min(law['delta_ms']*cpu.host*cpu.quota/cpu.period,cpu.current['remaining']/speed)
                            else:amount=min(amount,cpu.bucket);cpu.bucket-=amount
                        cpu.consume(amount)
                        if cpu.current['remaining']<=EPS:
                            rec=cpu.finish()
                            if rec['kind']=='app':self.predicted_done[(s,rec['id'])]=t+law['delta_ms']
                            else:
                                cpu.last_report_size=law['reports_base_bytes']+law['reports_bytes_per_id']*(
                                    sum(x[3]['kind']=='app' for x in cpu.queue)+len(cpu.starts)+len(cpu.finishes))
                                self.pending_reports[(s,key,rec['id'])]=dict(size=cpu.last_report_size,completed_ms=t+law['delta_ms'])
                                cpu.starts.clear();cpu.finishes.clear()
                    cpu.time+=law['delta_ms']
                # A positive actual completion is removal evidence; never refund consumed CPU.
                for jid,evidence_time in self.known_positive.items():
                    if jid in cpu.pending:
                        cpu.queue=[x for x in cpu.queue if not(x[3]['kind']=='app' and x[3]['id']==jid)];heapq.heapify(cpu.queue)
                        if cpu.current and cpu.current['kind']=='app' and cpu.current['id']==jid:cpu.current=None
                        cpu.pending.discard(jid);cpu.completed.add(jid)
                        self.counters.add('positive_evidence_corrections')
        self.known_ready.update(ready)
        # Unknown report transport is conservatively outstanding until a real
        # same-worker sequence arrives; never read the evaluator's wire queue.
        for ident in list(self.pending_reports):
            s,key,seq=ident
            if key in latest and seq<=latest[key]['sequence']:del self.pending_reports[ident]

class PlanCalendar:
    """One fixed-plan arithmetic calendar, explicit horizon then fluid FIFO drain."""
    def __init__(self,forecast,scenario,plan):
        self.F=forecast;self.law=forecast.law;self.count=forecast.count;self.s=scenario
        self.now=forecast.obs['time_ms'];self.t=float(self.now);self.plan=plan
        self.jobs={jid:dict(j,remaining_upload=float(j['input_bytes']),stage='wait',dest=None,
            completion=None,eligible=False) for jid,j in forecast.frontier.items()}
        self.cpu=copy.deepcopy({key:c for (s,key),c in forecast.workers.states.items() if s==scenario})
        self.queues={r:[] for r in ('up','forward','reverse','down')};self.events=[];self.seq=0
        self.next_slots=[];self.terminal=False;self.fluid={};self.control_bytes=0
        self.rank=list(plan['rank']);self.active=forecast.previous_payload;self.applied=False
        self.apply_at=self.now+forecast.delay;self.first_end=(math.floor(self.apply_at/self.law['decision_interval_ms'])+1)*self.law['decision_interval_ms']
        self._construct()
    def _id(self):self.seq+=1;return self.seq
    def _put(self,resource,kind,size,jid=None,content=None,at=None):
        self.count.add('generated_messages');at=self.t if at is None else at
        if kind not in ('result','input'):self.control_bytes+=size
        heapq.heappush(self.queues[resource],(at,RANK[kind],self._id(),dict(kind=kind,remaining=float(size),jid=jid,content=content)))
    def _event(self,at,kind,jid,content=None):
        if not self.terminal:at=math.ceil((at-EPS)/self.law['delta_ms'])*self.law['delta_ms']
        heapq.heappush(self.events,(max(self.t,at),self._id(),kind,jid,content))
    def _construct(self):
        F=self.F;law=self.law
        for (s,key,seq),packet in sorted(F.workers.pending_reports.items()):
            if s==self.s:
                self._put('reverse' if key[0]=='edge' else 'up','report',packet['size'],
                    content=dict(user=key[1] if key[0]=='local' else None),at=self.t)
        queued={}
        for name,resource in [('forward','forward'),('downlink','down')]:
            for item in F.obs['gateway_queues'][name]:
                jid=item['job_id']
                self._put(resource,item['kind'],item['bytes_remaining'],jid)
                if jid is not None:queued[(resource,item['kind'],jid)]=True
        for jid,j in self.jobs.items():
            c=F.commands.get(jid);g=F.status.get(jid,{})
            if c is None:continue
            j['dest']=c['destination']
            if g.get('usable_ack_received_ms') is not None or ('result_serialized_ms' in g and g['result_serialized_ms']+law['radio_propagation_ms']<=self.now):
                j['completion']=self.t;j['stage']='done';continue
            if 'result_serialized_ms' in g:
                j['stage']='result';self._event(g['result_serialized_ms']+law['radio_propagation_ms'],'usable',jid);continue
            if 'result_received_ms' in g:
                j['stage']='result'
                if ('down','result',jid) not in queued:self._put('down','result',j['result_bytes'],jid)
                continue
            key=('local',j['user']) if j['dest']==0 else ('edge',j['dest'])
            cpu=self.cpu[key]
            if jid in F.workers.known_positive or jid in cpu.completed:
                j['stage']='result'
                if j['dest']==0:self._event(self.t,'usable',jid)
                else:self._put('reverse','result',j['result_bytes'],jid)
            elif jid in cpu.pending:
                j['stage']='cpu'
            elif 'forward_serialized_ms' in g:
                j['stage']='input';self._event(g['forward_serialized_ms']+law['fabric_propagation_ms'],'input',jid)
            elif 'upload_received_ms' in g:
                j['stage']='input';j['remaining_upload']=0
                if ('forward','input',jid) not in queued:self._put('forward','input',j['input_bytes'],jid)
            elif j['dest']==0 and 'command_serialized_ms' in g:
                j['stage']='command';self._event(g['command_serialized_ms']+law['radio_propagation_ms'],'command',jid)
            elif c['ack_received_ms'] is not None:
                j['stage']='upload';j['eligible']=True
                j['remaining_upload']=max(0,j['input_bytes']-F.progress.get(jid,{}).get('uploaded_bytes',0))
                if j['remaining_upload']<=EPS:self._event(self.t+law['radio_propagation_ms'],'upload',jid)
            else:
                j['stage']='command'
                if 'command_serialized_ms' in g:self._event(g['command_serialized_ms']+law['radio_propagation_ms'],'command',jid)
                elif ('down','command',jid) not in queued:self._put('down','command',law['grant_bytes'],jid)
        self._event(self.apply_at,'apply',None)
    def _complete(self,jid):
        j=self.jobs[jid]
        if j['completion'] is None:
            j['completion']=self.t;j['stage']='done'
            self._put('up','delivery_ack',self.law['delivery_ack_bytes'],jid)
    def _handle(self,kind,jid,content):
        law=self.law
        if kind=='apply':
            self.applied=True;self.active=self.plan['active']
            for i,dest in self.plan['bindings'].items():
                if i not in self.jobs or self.jobs[i]['dest'] is not None:continue
                if dest==-1:
                    self._event(self.apply_at+law['decision_interval_ms'],'grant',i,self.F.wait_dest[i])
                else:self._handle('grant',i,dest)
        elif kind=='grant':
            j=self.jobs[jid]
            if j['dest'] is None:
                j['dest']=content;j['stage']='command'
                self._put('down','command',law['grant_bytes'],jid)
        elif kind=='command':
            j=self.jobs[jid]
            self._put('up','command_ack',law['command_receipt_ack_bytes'],jid)
            if j['dest']==0:
                j['stage']='cpu';self.cpu[('local',j['user'])].put(self.t,'app',jid,self.F.workers.atom(j,self.s))
        elif kind=='command_ack':
            if self.jobs[jid]['dest']!=0:self.jobs[jid]['eligible']=True;self.jobs[jid]['stage']='upload'
        elif kind=='upload':
            self.jobs[jid]['stage']='input';self._put('forward','input',self.jobs[jid]['input_bytes'],jid)
        elif kind=='input':
            j=self.jobs[jid];j['stage']='cpu';self.cpu[('edge',j['dest'])].put(self.t,'app',jid,self.F.workers.atom(j,self.s))
        elif kind=='result_gateway':self._put('down','result',self.jobs[jid]['result_bytes'],jid)
        elif kind=='usable':self._complete(jid)
        elif kind=='cpu_app':
            if jid not in self.jobs:
                self.count.add('positive_evidence_corrections');return
            j=self.jobs[jid];j['stage']='result'
            if j['dest']==0:self._complete(jid)
            else:self._put('reverse','result',j['result_bytes'],jid)
        elif kind in ('progress','report','delivery_ack'):pass
        else:raise ForecastLimit('unrecognized forecast event '+kind)
    def _events(self):
        while self.events and self.events[0][0]<=self.t+EPS:
            _,_,kind,jid,content=heapq.heappop(self.events);self.count.add('terminal_events' if self.terminal else 'calendar_events')
            self._handle(kind,jid,content)
    def _msg_done(self,resource,m):
        kind=m['kind'];jid=m['jid'];law=self.law
        if kind=='input':self._event(self.t+law['fabric_propagation_ms'],'input',jid)
        elif kind=='result':self._event(self.t+(law['fabric_propagation_ms'] if resource=='reverse' else law['radio_propagation_ms']),
            'result_gateway' if resource=='reverse' else 'usable',jid)
        elif kind in ('command','command_ack'):self._event(self.t+law['radio_propagation_ms'],kind,jid)
        # Reports/feedback consume bandwidth but never become new real observations.
    def _report(self,key,cpu,rec):
        ids=sum(x[3]['kind']=='app' for x in cpu.queue)+len(cpu.starts)+len(cpu.finishes)
        size=self.law['reports_base_bytes']+self.law['reports_bytes_per_id']*ids
        cpu.last_report_size=size;cpu.starts.clear();cpu.finishes.clear();self.count.add('generated_reports')
        self._put('reverse' if key[0]=='edge' else 'up','report',size,
                  None,dict(user=key[1] if key[0]=='local' else None))
    def _payload(self):
        if self.t<self.apply_at:return self.active if self._ready(self.active) else None
        if self.t<self.first_end:return self.plan['active'] if self._ready(self.plan['active']) else None
        return next((jid for jid in self.rank if self._ready(jid)),None)
    def _ready(self,jid):
        return jid in self.jobs and self.jobs[jid]['dest'] not in (None,0) and self.jobs[jid]['eligible'] and self.jobs[jid]['remaining_upload']>EPS
    def _rate(self,resource,message):
        law=self.law
        if resource=='up':
            jid=message['jid'];u=self.jobs[jid]['user'] if jid in self.jobs else message['content']['user']
            return self.F.radio.rate(u,self.t,self.F.diag=='B_CPU')
        if resource=='down':return law['downlink_bytes_per_ms']
        return law[resource+'_bytes_per_ms']
    def explicit(self,end,finalize_boundary=True):
        d=self.law['delta_ms'];law=self.law
        while self.t<end-EPS and any(j['completion'] is None for j in self.jobs.values()):
            self.count.add('explicit_world_slots');self._events()
            if all(j['completion'] is not None for j in self.jobs.values()):break
            finished=[]
            for key,cpu in self.cpu.items():
                if self.t>=cpu.next_report:
                    cpu.put(self.t,'report',int(self.t//law['reports_period_ms'])+1,law['reports_cpu_ms'])
                    cpu.next_report=self.t+law['reports_period_ms']
                if key[0]=='edge' and (self.t-cpu.phase)%cpu.period==0:cpu.bucket=cpu.quota
                cpu.select(self.t)
                if cpu.current:
                    speed=cpu.speed if cpu.current['kind']=='app' else 1
                    capacity=d*cpu.host
                    if key[0]=='edge':
                        if self.F.diag=='A_NETWORK' or self.F.service=='smooth':capacity*=cpu.quota/cpu.period
                        else:capacity=min(capacity,cpu.bucket)
                    used=min(capacity,cpu.current['remaining']/speed)
                    cpu.consume(used)
                    if key[0]=='edge' and self.F.diag!='A_NETWORK' and self.F.service!='smooth':cpu.bucket-=used
                    if cpu.current['remaining']<=EPS:finished.append((key,cpu.finish()))
            msgs=[]
            for resource in ('forward','reverse','down','up'):
                left=d
                while self.queues[resource] and left>EPS:
                    _,_,_,m=self.queues[resource][0];rate=self._rate(resource,m)
                    amount=min(m['remaining'],left*rate);m['remaining']-=amount;left-=amount/rate
                    if m['remaining']<=EPS:heapq.heappop(self.queues[resource]);msgs.append((resource,m))
                if resource=='up':
                    jid=self._payload()
                    if jid is not None and left>EPS:
                        j=self.jobs[jid];rate=self.F.radio.rate(j['user'],self.t,self.F.diag=='B_CPU')
                        amount=min(j['remaining_upload'],rate*left);j['remaining_upload']-=amount
                        if amount>EPS:
                            self._event(self.t+d,'forecast_feedback',jid)
                            if j['remaining_upload']<=EPS:self._event(self.t+d+law['radio_propagation_ms'],'upload',jid)
            self.t+=d
            for key,rec in finished:
                if rec['kind']=='app':self._handle('cpu_app',rec['id'],None)
                else:self._report(key,self.cpu[key],rec)
            for resource,m in msgs:self._msg_done(resource,m)
            # Feedback is receiver-generated at the just-ended boundary.
            pending=[]
            while self.events and self.events[0][0]<=self.t+EPS:
                e=heapq.heappop(self.events)
                if e[2]=='forecast_feedback':self._put('down','progress',law['progress_feedback_bytes'],e[3])
                else:pending.append(e)
            for e in pending:heapq.heappush(self.events,e)
        if finalize_boundary:self._events()
    def drain(self):
        """Continuous fixed-rate acyclic FIFO drain; no future discrete reports."""
        self.terminal=True;law=self.law;tau=law['reports_period_ms'];d=law['delta_ms']
        reverse_tax=sum(c.last_report_size/tau for key,c in self.cpu.items() if key[0]=='edge')
        local_report_tax=sum(c.last_report_size/tau for key,c in self.cpu.items() if key[0]=='local')
        uplink_tax=sum(c.last_report_size/(tau*self.F.radio.rate(key[1],self.t,self.F.diag=='B_CPU'))
                        for key,c in self.cpu.items() if key[0]=='local')
        fixed_up_rates={u:self.F.radio.rate(u,self.t,self.F.diag=='B_CPU') for u in range(law['users'])}
        cpu_rates={key:max(0,(c.quota/c.period*c.host if key[0]=='edge' else c.host)-d/tau) for key,c in self.cpu.items()}
        reverse_rate=law['reverse_bytes_per_ms']-reverse_tax
        if reverse_rate<=0 or uplink_tax>=1:return None
        for _ in range(8*len(self.jobs)+sum(len(q) for q in self.queues.values())+
                       sum(len(c.queue)+int(c.current is not None) for c in self.cpu.values())+100):
            self.count.add('terminal_events');self._events()
            if all(j['completion'] is not None for j in self.jobs.values()):return {i:j['completion']-self.now for i,j in self.jobs.items()}
            services=[]
            for key,cpu in self.cpu.items():
                cpu.select(self.t)
                if cpu.current:
                    speed=cpu.speed if cpu.current['kind']=='app' else 1;rate=cpu_rates[key]
                    if rate<=0:return None
                    services.append(('cpu',key,cpu.current['remaining']/(rate*speed),rate))
            payloads=any(j['dest'] not in (None,0) and j['remaining_upload']>EPS for j in self.jobs.values())
            downrate=law['downlink_bytes_per_ms']-(law['progress_feedback_bytes']/d if payloads else 0)
            for resource,q in self.queues.items():
                if q:
                    m=q[0][3]
                    if resource=='up':
                        jid=m['jid'];u=self.jobs[jid]['user'] if jid in self.jobs else m['content']['user']
                        rate=fixed_up_rates[u]*(1-uplink_tax)
                    elif resource=='reverse':rate=reverse_rate
                    elif resource=='down':rate=downrate
                    else:rate=law['forward_bytes_per_ms']
                    if rate<=0:return None
                    services.append(('message',resource,m['remaining']/rate,rate))
            if not self.queues['up']:
                jid=self._payload()
                if jid is not None:
                    rate=fixed_up_rates[self.jobs[jid]['user']]*(1-uplink_tax)
                    services.append(('payload',jid,self.jobs[jid]['remaining_upload']/rate,rate))
            next_event=self.events[0][0]-self.t if self.events else math.inf
            elapsed=min([max(0,v[2]) for v in services]+[next_event])
            # WAIT application or the first-interval continuation boundary may be next.
            if self.t<self.first_end:elapsed=min(elapsed,self.first_end-self.t)
            if not math.isfinite(elapsed):return None
            self.t+=elapsed
            self.control_bytes+=elapsed*(reverse_tax+local_report_tax+
                (law['progress_feedback_bytes']/d if payloads else 0))
            done=[]
            for typ,key,left,rate in services:
                if typ=='cpu':
                    self.cpu[key].consume(rate*elapsed)
                    if left<=elapsed+EPS:done.append((typ,key,self.cpu[key].finish()))
                elif typ=='message':
                    m=self.queues[key][0][3];m['remaining']=max(0,m['remaining']-rate*elapsed)
                    if left<=elapsed+EPS:heapq.heappop(self.queues[key]);done.append((typ,key,m))
                else:
                    j=self.jobs[key];j['remaining_upload']=max(0,j['remaining_upload']-rate*elapsed)
                    if left<=elapsed+EPS:done.append((typ,key,None))
            for typ,key,record in done:
                if typ=='cpu':
                    if record['kind']=='app':self._handle('cpu_app',record['id'],None)
                    # Pending telemetry CPU is paid; its encoded message is paid once.
                    else:self._report(key,self.cpu[key],record)
                elif typ=='message':self._msg_done(key,record)
                else:self._event(self.t+law['radio_propagation_ms'],'upload',key)
        raise ForecastLimit('fluid drain event bound exceeded')
    def score(self):
        self.explicit(self.apply_at+2*max(self.law['edge_P_ms']))
        completions=self.drain()
        return completions,self.control_bytes

    def clone_for_plan(self,forecast,plan):
        """Copy only calendar-owned numeric/queue state, never F/owner/counters.

        Prefix stops before apply-at events. Replacing future plan/rank here
        preserves the pending apply event's original heap position and seq ID.
        """
        cloned=object.__new__(type(self))
        owned={key:value for key,value in self.__dict__.items()
               if key not in ('F','law','count','plan','rank')}
        cloned.__dict__.update(copy.deepcopy(owned))
        cloned.F=forecast;cloned.law=forecast.law;cloned.count=forecast.count
        cloned.plan=plan;cloned.rank=list(plan['rank'])
        return cloned


def causal_key_value(value):
    """Lossless typed JSON projection of retained public-derived forecast state."""
    if isinstance(value,dict):
        return ['dict',[[causal_key_value(k),causal_key_value(v)] for k,v in value.items()]]
    if isinstance(value,(tuple,list)):
        return [type(value).__name__,[causal_key_value(v) for v in value]]
    if isinstance(value,set):
        return ['set',[causal_key_value(v) for v in sorted(value,key=repr)]]
    if hasattr(value,'__dict__'):
        return [type(value).__name__,causal_key_value(value.__dict__)]
    return value
