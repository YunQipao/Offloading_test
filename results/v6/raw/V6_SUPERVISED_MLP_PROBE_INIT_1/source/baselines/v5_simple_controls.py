"""CB1 classic ALL_LOCAL / scalar AVG_QUEUE_EFT controls. Stdlib only.

Input is the common delivered JSON observation. No evaluator, world calendar,
quota-phase estimator, fitted artifact, environment transition or RNG is used.
All times are ms; rates are bytes/ms and CPU demands are CPU-ms.
"""
import math
import sys
from collections import deque

CONTRACT_SHA256='6df7af545d7b09d915350b755cc90364bd2f15e17b7bcd680b1940e40c1d9ba6'
EPS=1e-9

class SimpleSchemaError(RuntimeError):
    pass


def size_of(value,seen=None):
    if seen is None:seen=set()
    ident=id(value)
    if ident in seen:return 0
    seen.add(ident);size=sys.getsizeof(value)
    if isinstance(value,dict):size+=sum(size_of(k,seen)+size_of(v,seen) for k,v in value.items())
    elif isinstance(value,(list,tuple,set,deque)):size+=sum(size_of(v,seen) for v in value)
    return size


def safe(value):
    if isinstance(value,float) and not math.isfinite(value):return 'INF' if value>0 else '-INF'
    if isinstance(value,dict):return {str(k):safe(v) for k,v in value.items()}
    if isinstance(value,(list,tuple,deque)):return [safe(v) for v in value]
    return value


class SimpleController:
    def __init__(self,family):
        if family not in ('ALL_LOCAL','AVG_QUEUE_EFT'):raise ValueError('unknown CB1 control')
        self.family=family;self.law=None;self.jobs={};self.commands={};self.status={}
        self.mean={};self.progress={};self.reports={};self.cpu_ready=set();self.cpu_done=set();self.usable=set()
        self.radio_anchor={};self.radio_last={};self.summaries=deque();self.summary_sizes=deque();self.summary_bytes=0;self.last_estimates={}
        self.count=dict(invocations=0,new_descriptors=0,descriptor_deduplications=0,new_commands=0,
            command_deduplications=0,new_reports=0,report_deduplications=0,new_progress=0,
            progress_deduplications=0,compatibility_updates=0,prior_fallbacks=0,
            stale_measurements=0,radio_inconsistencies=0,queue_deduplications=0,
            job_stage_records=0,positive_cpu_ready=0,positive_cpu_done=0,positive_usable=0,
            debt_builds=0,destination_estimates=0,radio_estimates=0,virtual_commits=0,
            infeasible_choices=0,degenerate_choices=0,max_active_commitments=0,
            radio_queries=0,evicted_summaries=0,retained_history_bytes=0,
            world_transitions=0,environment_resets=0,branch_replays=0,training_episodes=0,
            fits=0,gradient_updates=0,checkpoint_writes=0,checkpoint_evaluations=0,validation_evaluations=0)
    def _add(self,name,n=1):self.count[name]=self.count.get(name,0)+n
    def _check_job(self,jid):
        if jid not in self.jobs:raise SimpleSchemaError('positive record lacks a delivered descriptor')
        return self.jobs[jid]
    def _check_command(self,jid):
        self._check_job(jid)
        if jid not in self.commands:raise SimpleSchemaError('positive record lacks confirmed destination')
        return self.commands[jid]
    def _new_set(self,target,values,counter):
        old=len(target);target.update(values);self._add(counter,len(target)-old)
    def _ingest(self,obs):
        law=obs['public_model'];now=obs['time_ms']
        if law['version']!='main-law-v1':raise SimpleSchemaError('CB1 is frozen for positive-rate main law')
        if self.law is None:
            self.law=law
            if self.family=='AVG_QUEUE_EFT':
                self.radio_anchor={u:(0,list(law['radio_pi'])) for u in range(law['users'])}
        for row in obs['descriptors']:
            fields=('id','user','release_ms','input_bytes','result_bytes','estimated_work_ms')
            j={k:row[k] for k in fields};jid=j['id']
            if (type(jid) is not int or type(j['user']) is not int or not 0<=j['user']<law['users']
                or j['release_ms']>now or j['input_bytes']<=0 or j['result_bytes']<0 or j['estimated_work_ms']<=0):
                raise SimpleSchemaError('invalid delivered descriptor')
            if jid in self.jobs:
                if self.jobs[jid]!=j:raise SimpleSchemaError('immutable descriptor changed')
                self._add('descriptor_deduplications')
            else:
                self.jobs[jid]=j
                self.mean[jid]=j['estimated_work_ms']*sum(m*p for m,p in zip(law['work_multipliers'],law['work_probabilities']))
                self._add('new_descriptors')
        if len(self.jobs)>law['required_jobs']:raise SimpleSchemaError('finite job limit exceeded')
        for row in obs['commands']:
            jid=row['job_id'];self._check_job(jid);dest=row['destination']
            if type(dest) is not int or not 0<=dest<=law['edges']:raise SimpleSchemaError('invalid confirmed destination')
            if jid in self.commands:
                if self.commands[jid]['destination']!=dest:raise SimpleSchemaError('irrevocable destination changed')
                self._add('command_deduplications')
            else:self._add('new_commands')
            self.commands[jid]=dict(row)
        if self.family=='ALL_LOCAL' and any(c['destination']!=0 for c in self.commands.values()):
            raise SimpleSchemaError('ALL_LOCAL mixed edge initialization is outside its invariant')
        for row in obs['gateway_job_status']:
            jid=row['job_id'];self._check_job(jid)
            if any(k!='job_id' and v is not None for k,v in row.items()):self._check_command(jid)
            self.status.setdefault(jid,{}).update(row)
        for row in obs['reports']:
            key=(row['worker_kind'],row['worker_id']);seq=row['sequence']
            if key[0] not in ('edge','local') or (key[0]=='edge' and not 1<=key[1]<=law['edges']) or (key[0]=='local' and not 0<=key[1]<law['users']):
                raise SimpleSchemaError('invalid report worker')
            previous=self.reports.get(key)
            if previous is not None and seq==previous['sequence']:
                if previous!=row:raise SimpleSchemaError('same report identity changed')
                self._add('report_deduplications');continue
            if previous is not None and seq<previous['sequence']:
                raise SimpleSchemaError('report sequence violates fixed same-worker FIFO delivery')
            if seq<1 or row['snapshot_ms']>row['received_ms'] or row['received_ms']>now:
                raise SimpleSchemaError('invalid paid report clock/sequence')
            ids=set(row['waiting_job_ids'])|set(row['started_job_ids'])|set(row['completed_job_ids'])
            if row['running_job_id'] is not None:ids.add(row['running_job_id'])
            for jid in ids:
                j=self._check_job(jid);c=self._check_command(jid)
                expected=('local',j['user']) if c['destination']==0 else ('edge',c['destination'])
                if key!=expected:raise SimpleSchemaError('reported job contradicts confirmed worker')
            self._new_set(self.cpu_ready,ids,'positive_cpu_ready')
            self._new_set(self.cpu_done,row['completed_job_ids'],'positive_cpu_done')
            self.reports[key]=dict(row);self._add('new_reports')
        for jid,c in self.commands.items():
            g=self.status.get(jid,{})
            if any(g.get(k) is not None for k in ('result_received_ms','result_serialized_ms','usable_ack_received_ms')) or c.get('result_ack_ms') is not None:
                self._new_set(self.cpu_done,[jid],'positive_cpu_done')
                self._new_set(self.cpu_ready,[jid],'positive_cpu_ready')
            usable=(c['destination']==0 and jid in self.cpu_done) or g.get('usable_ack_received_ms') is not None or c.get('result_ack_ms') is not None
            usable=usable or (c['destination']!=0 and g.get('result_serialized_ms') is not None and g['result_serialized_ms']+law['radio_propagation_ms']<=now)
            if usable:self._new_set(self.usable,[jid],'positive_usable')
        for row in sorted(obs['progress'],key=lambda r:(r.get('service_end_ms',-1),r['job_id'])):
            jid=row['job_id'];j=self._check_job(jid);command=self._check_command(jid)
            if command['destination']==0:raise SimpleSchemaError('local job cannot have payload feedback')
            if row.get('received_ms',now)>now or row.get('service_end_ms',0)>row.get('received_ms',now):
                raise SimpleSchemaError('payload feedback timestamp is not delivered evidence')
            if not 0<=row['uploaded_bytes']<=j['input_bytes']:raise SimpleSchemaError('invalid cumulative input ACK')
            old=self.progress.get(jid)
            identity=(row.get('positive_sequence'),row['uploaded_bytes'],row.get('received_ms'))
            if old is not None and identity==(old.get('positive_sequence'),old['uploaded_bytes'],old.get('received_ms')):
                self._add('progress_deduplications');continue
            if old is not None and row['uploaded_bytes']<old['uploaded_bytes']:
                self._add('stale_measurements');continue
            self.progress[jid]=dict(row);self._add('new_progress')
            if self.family=='AVG_QUEUE_EFT':self._radio_update(row)
    def _propagate(self,weights,start,end):
        law=self.law;n=max(0,end//law['state_duration_ms']-start//law['state_duration_ms'])
        keep=law['persistence']**n
        return [p+keep*(w-p) for w,p in zip(weights,law['radio_pi'])]
    def _radio_update(self,row):
        jid=row['job_id'];u=self.jobs[jid]['user'];old=self.radio_last.get(jid)
        self.radio_last[jid]=dict(row)
        needed=('positive_sequence','service_end_ms','uploaded_bytes')
        if not all(k in row for k in needed):self._add('prior_fallbacks');return
        consecutive=(row['positive_sequence']==1 if old is None else
            all(k in old for k in needed) and row['positive_sequence']==old['positive_sequence']+1)
        if not consecutive:self._add('prior_fallbacks');return
        at=row['service_end_ms']-self.law['delta_ms'];anchor,weights=self.radio_anchor[u]
        if at<anchor:self._add('stale_measurements');return
        weights=self._propagate(weights,anchor,at)
        increment=row['uploaded_bytes']-(0 if old is None else old['uploaded_bytes'])
        rates=[self.law['uplink_scale_bytes_per_ms'][u]*f for f in self.law['radio_factors']]
        kept=[w if r*self.law['delta_ms']+1>=increment else 0 for w,r in zip(weights,rates)]
        mass=sum(kept)
        if mass<=0:kept=list(self.law['radio_pi']);mass=1;self._add('radio_inconsistencies')
        self.radio_anchor[u]=(at,[p/mass for p in kept]);self._add('compatibility_updates')
    def _rates(self,t):
        self._add('radio_queries',self.law['users']);out=[]
        for u in range(self.law['users']):
            at,weights=self.radio_anchor[u];weights=self._propagate(weights,at,t)
            rates=[self.law['uplink_scale_bytes_per_ms'][u]*f for f in self.law['radio_factors']]
            if any(r<=0 for r in rates):raise SimpleSchemaError('zero-rate support needs a prospective law treatment')
            out.append(1/sum(p/r for p,r in zip(weights,rates)))
        return out
    def _worker(self,jid,dest):return ('local',self.jobs[jid]['user']) if dest==0 else ('edge',dest)
    def _mean_cpu(self,jid,dest):
        speed=self.law['local_speed'] if dest==0 else self.law['edge_speed'][dest-1]
        return self.mean[jid]/speed
    def _passed(self,jid):
        g=self.status.get(jid,{})
        done=jid in self.cpu_done or jid in self.usable
        forward=done or jid in self.cpu_ready or g.get('forward_serialized_ms') is not None or g.get('result_received_ms') is not None
        uploaded=forward or g.get('upload_received_ms') is not None
        reverse=jid in self.usable or any(g.get(k) is not None for k in ('result_received_ms','result_serialized_ms','usable_ack_received_ms'))
        down=jid in self.usable or g.get('result_serialized_ms') is not None
        return uploaded,forward,reverse,down
    def _queue_records(self,obs):
        out={name:[] for name in ('uplink_control','forward','reverse','downlink')};seen_ids=set();seen_stage=set()
        unique_kinds={'input','result','command','command_ack','delivery_ack'}
        for name in out:
            for index,row in enumerate(obs['gateway_queues'].get(name,[])):
                r=dict(row);kind=r['kind'];jid=r.get('job_id');amount=r['bytes_remaining']
                if amount<0:raise SimpleSchemaError('negative visible queue bytes')
                mid=r.get('message_id')
                if mid is not None:
                    if mid in seen_ids:self._add('queue_deduplications');continue
                    seen_ids.add(mid)
                if kind in unique_kinds and jid is not None:
                    identity=(name,kind,jid)
                    if identity in seen_stage:self._add('queue_deduplications');continue
                    seen_stage.add(identity);self._check_command(jid)
                # No exposed ID: distinct generic progress/report occurrences
                # remain distinct. Same (kind,job) may be multiple real packets.
                r['_occurrence']=index;out[name].append(r)
        return out
    def _build(self,obs,rates,idle_rates):
        law=self.law;now=obs['time_ms'];self._add('debt_builds')
        state=dict(D={},f={},a={},report_bytes={},up=0.0,ack=0.0,ack_idle=0.0,fwd=0.0,rev=0.0,
            down_ready=0.0,down_future=0.0,K=0,stage={},gateway_reserved=0,edge_reserved={j:0 for j in range(1,law['edges']+1)})
        host=sum(v*p for v,p in zip(law['host_values'],law['host_pi']))
        keys=[('edge',j) for j in range(1,law['edges']+1)]+[('local',u) for u in range(law['users'])]
        for key in keys:
            mu=host*law['edge_Q_ms'][key[1]-1]/law['edge_P_ms'][key[1]-1] if key[0]=='edge' else law['local_host']
            a=max(law['reports_cpu_ms'],mu*law['delta_ms']);report=self.reports.get(key)
            sequence=0 if report is None else report['sequence'];pending=max(0,1+now//law['reports_period_ms']-sequence)
            state['D'][key]=pending*a;state['a'][key]=a;state['f'][key]=mu-a/law['reports_period_ms']
            state['report_bytes'][key]=max(128,0 if report is None else report['encoded_bytes'])
        tau=law['reports_period_ms']
        state['alpha']=1-sum(state['report_bytes'][('local',u)]/(tau*rates[u]) for u in range(law['users']))
        state['alpha_idle']=1-sum(state['report_bytes'][('local',u)]/(tau*idle_rates[u]) for u in range(law['users']))
        state['reverse_rate']=law['reverse_bytes_per_ms']-sum(state['report_bytes'][('edge',j)]/tau for j in range(1,law['edges']+1))
        records=self._queue_records(obs)
        visible={(name,r['kind'],r.get('job_id')):r['bytes_remaining'] for name in ('forward','reverse','downlink')
            for r in records[name] if r['kind'] in ('input','result','command')}
        ack_visible={r['job_id']:r['bytes_remaining'] for r in records['uplink_control'] if r['kind']=='command_ack'}
        state['down_ready']=sum(r['bytes_remaining'] for r in records['downlink'])
        state['rev']=sum(r['bytes_remaining'] for r in records['reverse'] if r['kind']!='result')
        state['fwd']=sum(r['bytes_remaining'] for r in records['forward'] if r['kind']!='input')
        for r in records['uplink_control']:
            if r['kind']=='command_ack':continue
            jid=r.get('job_id');u=self.jobs[jid]['user'] if jid in self.jobs else r.get('user')
            if u is None or not 0<=u<law['users']:raise SimpleSchemaError('visible control record lacks a lawful source')
            state['ack']+=r['bytes_remaining']/rates[u];state['ack_idle']+=r['bytes_remaining']/idle_rates[u]
        active=0
        for jid,c in self.commands.items():
            j=self.jobs[jid];u=j['user'];dest=c['destination'];g=self.status.get(jid,{})
            key=self._worker(jid,dest);cpu=0 if jid in self.cpu_done else self._mean_cpu(jid,dest)
            state['D'][key]+=cpu;active+=jid not in self.cpu_done
            ack=0 if c.get('ack_received_ms') is not None else ack_visible.get(jid,law['command_receipt_ack_bytes'])
            state['ack']+=ack/rates[u];state['ack_idle']+=ack/idle_rates[u]
            if c.get('ack_received_ms') is None and g.get('command_serialized_ms') is None and ('downlink','command',jid) not in visible:
                state['down_ready']+=law['grant_bytes']
            stage=dict(cpu=cpu,up_bytes=0.0,fwd=0.0,rev=0.0,down_future=0.0,key=key)
            if dest:
                uploaded,forward,reverse,down=self._passed(jid)
                uploaded=uploaded or ('forward','input',jid) in visible
                remaining=0 if uploaded else max(0,j['input_bytes']-self.progress.get(jid,{}).get('uploaded_bytes',0))
                stage['up_bytes']=remaining;state['up']+=remaining/rates[u]
                stage['fwd']=0 if forward else visible.get(('forward','input',jid),j['input_bytes'])
                stage['rev']=0 if reverse else visible.get(('reverse','result',jid),j['result_bytes'])
                stage['down_future']=0 if down or ('downlink','result',jid) in visible else j['result_bytes']
                state['fwd']+=stage['fwd'];state['rev']+=stage['rev'];state['down_future']+=stage['down_future']
                state['K']+=remaining>0
            state['stage'][jid]=stage;self._add('job_stage_records')
        seen=set()
        for row in obs['reservations']:
            jid=row['job_id'];self._check_command(jid)
            if jid in seen:self._add('queue_deduplications');continue
            seen.add(jid);dest=row['destination']
            if dest!=self.commands[jid]['destination'] or dest==0:raise SimpleSchemaError('reservation destination contradicts command')
            state['gateway_reserved']+=row['gateway_input'];state['edge_reserved'][dest]+=row['edge_input']
        self.count['max_active_commitments']=max(self.count['max_active_commitments'],active)
        return state
    def _capacities(self,state,edge_candidate=False):
        law=self.law
        down=law['downlink_bytes_per_ms']-(law['progress_feedback_bytes']/law['delta_ms'] if state['K'] or edge_candidate else 0)
        return state['alpha'],state['reverse_rate'],down
    def _route(self,jid,dest,state,rates,capacities,delay):
        j=self.jobs[jid];u=j['user'];law=self.law;alpha,reverse,down=capacities
        key=self._worker(jid,dest);f=state['f'][key]
        if f<=0 or down<=0:return math.inf
        cmd=delay+(state['down_ready']+law['grant_bytes'])/down+law['radio_propagation_ms']
        cpu=self._mean_cpu(jid,dest);worker=state['D'][key]/f
        if dest==0:return max(cmd,worker)+cpu/f
        if alpha<=0 or reverse<=0 or law['forward_bytes_per_ms']<=0:return math.inf
        ready=cmd+state['ack']/alpha+law['command_receipt_ack_bytes']/(rates[u]*alpha)+law['radio_propagation_ms']
        upload=max(ready,(state['up']+state['ack'])/alpha)+j['input_bytes']/(rates[u]*alpha)
        inp=max(upload,state['fwd']/law['forward_bytes_per_ms'])+j['input_bytes']/law['forward_bytes_per_ms']+law['fabric_propagation_ms']
        finish=max(inp,worker)+cpu/f
        back=max(finish,state['rev']/reverse)+j['result_bytes']/reverse+law['fabric_propagation_ms']
        return max(back,(state['down_ready']+law['grant_bytes']+state['down_future'])/down)+j['result_bytes']/down+law['radio_propagation_ms']
    def _feasible(self,jid,dest,state):
        if jid in self.commands:return False
        if dest==0:return True  # common source grant has no added edge reservation
        b=self.law['buffers'];size=self.jobs[jid]['input_bytes']
        return state['gateway_reserved']+size<=b['gateway_input_bytes'] and state['edge_reserved'][dest]+size<=b['edge_input_bytes']
    def _commit_virtual(self,jid,dest,state,rates,idle_rates):
        j=self.jobs[jid];u=j['user'];law=self.law;key=self._worker(jid,dest)
        state['D'][key]+=self._mean_cpu(jid,dest);state['down_ready']+=law['grant_bytes']
        state['ack']+=law['command_receipt_ack_bytes']/rates[u];state['ack_idle']+=law['command_receipt_ack_bytes']/idle_rates[u]
        if dest:
            state['gateway_reserved']+=j['input_bytes'];state['edge_reserved'][dest]+=j['input_bytes']
            state['up']+=j['input_bytes']/rates[u];state['fwd']+=j['input_bytes'];state['rev']+=j['result_bytes']
            state['down_future']+=j['result_bytes'];state['K']+=1
        self._add('virtual_commits')
    def _upload_score(self,jid,state,rates,capacities):
        self._add('radio_estimates');law=self.law;j=self.jobs[jid];dest=self.commands[jid]['destination']
        alpha,reverse,down=capacities;own=state['stage'][jid];key=own['key'];f=state['f'][key]
        x=own['up_bytes']/(rates[j['user']]*alpha) if alpha>0 else math.inf
        if alpha<=0 or reverse<=0 or down<=0 or f<=0 or law['forward_bytes_per_ms']<=0:return math.inf,x
        upload=state['ack']/alpha+x
        fwd=max(0,state['fwd']-own['fwd']);rev=max(0,state['rev']-own['rev'])
        future=max(0,state['down_future']-own['down_future']);debt=max(0,state['D'][key]-own['cpu'])
        inp=max(upload,fwd/law['forward_bytes_per_ms'])+j['input_bytes']/law['forward_bytes_per_ms']+law['fabric_propagation_ms']
        finish=max(inp,debt/f)+self._mean_cpu(jid,dest)/f
        back=max(finish,rev/reverse)+j['result_bytes']/reverse+law['fabric_propagation_ms']
        end=max(back,(state['down_ready']+future)/down)+j['result_bytes']/down+law['radio_propagation_ms']
        return end+(state['K']-1)*x,x
    def _idle(self,state,capacities):
        delta=self.law['decision_interval_ms'];alpha,reverse,down=capacities
        # Copy only aggregate debt scalars/worker sums, retaining immutable own
        # stage reservations for O(1) subtraction in each candidate estimate.
        out=dict(state);out['D']={key:max(0,d-max(0,state['f'][key])*delta) for key,d in state['D'].items()}
        out['fwd']=max(0,state['fwd']-self.law['forward_bytes_per_ms']*delta)
        out['rev']=max(0,state['rev']-max(0,reverse)*delta)
        budget=max(0,down)*delta
        out['down_ready']=max(0,state['down_ready']-budget)
        out['down_future']=max(0,state['down_future']-max(0,budget-state['down_ready']))
        out['ack']=state['ack_idle']  # no ACK-service credit beyond CB1's named decay resources
        out['alpha']=state['alpha_idle']
        # No payload input bytes are credited during idle.
        return out
    def _radio_best(self,eligible,state,rates,capacities):
        best=None;records=[]
        for jid in eligible:
            score,x=self._upload_score(jid,state,rates,capacities);records.append(dict(job_id=jid,score_ms=score,upload_airtime_ms=x))
            item=(score,x,self.jobs[jid]['release_ms'],jid)
            if best is None or score<best[0]-EPS or ((score==best[0] or abs(score-best[0])<=EPS) and item[1:]<best[1:]):best=item
        return best,records
    def _finish(self,obs,action,summary):
        summary.update(time_ms=obs['time_ms'],action=action);stored=safe(summary)
        amount=size_of(stored);charged=amount+sys.getsizeof(amount)
        self.summaries.append(stored);self.summary_sizes.append(charged);self.summary_bytes+=charged
        if len(self.summaries)>4096:
            self.summaries.popleft();self.summary_bytes-=self.summary_sizes.popleft();self._add('evicted_summaries')
        # Old summaries are never re-walked. Shared objects across independent
        # summary-size walks are conservatively overcounted, never discounted.
        current={k:v for k,v in self.__dict__.items() if k not in ('summaries','summary_sizes')}
        retained=(size_of(current)+self.summary_bytes+sys.getsizeof(self.summaries)+
            sys.getsizeof(self.summary_sizes)+sys.getsizeof(self)+sys.getsizeof(self.__dict__))
        self.count['retained_history_bytes']=retained
        self.count['max_active_commitments']=max(self.count['max_active_commitments'],
            sum(jid not in self.cpu_done for jid in self.commands)+len(action['assignments']))
        if retained>64*1024*1024:raise SimpleSchemaError('common controller history memory cap reached')
        return action
    def __call__(self,obs):
        self._add('invocations');self._ingest(obs)
        unbound=sorted((i for i in self.jobs if i not in self.commands),key=lambda i:(self.jobs[i]['release_ms'],i))
        if self.family=='ALL_LOCAL':
            assignments=[dict(job_id=i,destination=0) for i in unbound]
            self._add('virtual_commits',len(assignments))
            return self._finish(obs,dict(assignments=assignments,uplink_job_id=None),dict(route_estimates=[],radio_scores=[],idle_score_ms=None))
        law=self.law;rates=self._rates(obs['time_ms']);later=self._rates(obs['time_ms']+law['decision_interval_ms'])
        state=self._build(obs,rates,later)
        delay=obs.get('previous_decision_delay_ms')
        if law.get('declared_controller_cost_regime')=='COMMON_FIXED_5MS':
            delay=sum(law['fixed_reference_stage_budgets_ms'])
        elif delay is None:delay=law['decision_interval_ms']
        assignments=[];estimates=[]
        for jid in unbound:
            options=[]
            # Capacity fractions are shared scalars for this virtual state;
            # an edge proposal activates feedback allowance even when K was0.
            local_cap=self._capacities(state);edge_cap=self._capacities(state,True)
            for dest in range(law['edges']+1):
                if not self._feasible(jid,dest,state):self._add('infeasible_choices');continue
                value=self._route(jid,dest,state,rates,local_cap if dest==0 else edge_cap,delay)
                self._add('destination_estimates');options.append((value,law['grant_bytes']+law['command_receipt_ack_bytes'],dest))
            estimates.append(dict(job_id=jid,route_eft_ms={str(d):v for v,_,d in options}))
            if not options:self._add('infeasible_choices');continue
            chosen=options[0]
            for item in options[1:]:
                if item[0]<chosen[0]-EPS or (abs(item[0]-chosen[0])<=EPS and item[1:]<chosen[1:]):chosen=item
            if not math.isfinite(chosen[0]):
                self._add('degenerate_choices');chosen=min(options,key=lambda r:r[2])
            dest=chosen[2];assignments.append(dict(job_id=jid,destination=dest));self._commit_virtual(jid,dest,state,rates,later)
        eligible=[jid for jid,c in self.commands.items() if c['destination']!=0 and c.get('ack_received_ms') is not None
            and jid in state['stage'] and state['stage'][jid]['up_bytes']>0]
        eligible.sort(key=lambda i:(self.jobs[i]['release_ms'],i))
        cap=self._capacities(state);best,radio=self._radio_best(eligible,state,rates,cap)
        chosen=None if best is None else best[3];idle_score=None;idle_radio=[]
        if eligible:
            idle=self._idle(state,cap);idle_cap=self._capacities(idle)
            ibest,idle_radio=self._radio_best(eligible,idle,later,idle_cap)
            idle_score=ibest[0]+state['K']*law['decision_interval_ms']
            if idle_score<best[0]-EPS:chosen=None
        self.last_estimates=safe(dict(worker_debt_cpu_ms=state['D'],application_fractions=state['f'],
            uplink_payload_airtime_ms=state['up'],control_airtime_ms=state['ack'],forward_bytes=state['fwd'],reverse_bytes=state['rev'],
            down_ready_bytes=state['down_ready'],down_future_bytes=state['down_future'],pending_edge_uploads=state['K'],
            rates_bytes_per_ms=rates,idle_rates_bytes_per_ms=later,radio_measurement_anchors=self.radio_anchor))
        return self._finish(obs,dict(assignments=assignments,uplink_job_id=chosen),dict(route_estimates=estimates,radio_scores=radio,
            idle_score_ms=idle_score,idle_radio_scores=idle_radio,forecast_decision_delay_ms=delay,debts=self.last_estimates))
    def evidence(self):
        return safe(dict(family=self.family,definition='CB1',contract_sha256=CONTRACT_SHA256,
            scalar_approximation=self.family=='AVG_QUEUE_EFT',calibrated_posterior=False,exact_optimum=False,no_fitted_artifact=True,
            counters=self.count,positive_cpu_ready_count=len(self.cpu_ready),positive_cpu_done_count=len(self.cpu_done),
            positive_usable_count=len(self.usable),last_scalar_estimates=self.last_estimates,decision_summaries=self.summaries,
            limitations=['full mean workload reservation without attained-service credit','stale paid report sizes and pending-report allowance',
                'shared-path scalar append estimates, not exact completion distributions','uncalibrated positive-only radio compatibility',
                'one-interval algebraic idle with fixed eligibility','generic visible queue occurrences cannot be deduplicated by kind/job without message identity']))
