"""Route B revision1 SOURCE PROPOSAL ONLY; never imported/tested by author.

Actor consumes only SharedGuard public views. No evaluator/clone/label/training
imports. Nominal graph is a deterministic prediction, not physical simulation,
not a causal optimum, not an exact belief expectation. All sources pending review.
"""
import copy
import math

SCHEMA = 'v7-B-joint-residual-85-rev1'
INITIAL_REPORT_SHA256 = '5e2154d961486de4a048ccb0248bd8ae5c8c02537bb703bf30b3081c444dddcb'
SUPPORT_MIN_PARENTS = 3
EPS = 1e-12


def _action_key(a):
    return (tuple((r['job_id'], r['destination']) for r in a['assignments']),
            -1 if a['uplink_job_id'] is None else a['uplink_job_id'])


def _batch(base, forced=None):
    # Only copied PUBLIC helper state; never an environment clone.
    from baselines.v6_policies import _best
    v = copy.deepcopy(base)
    first = True
    while not v.done:
        jid = v.target
        mask = v.legal_mask()
        if first and forced is not None:
            if not mask[forced]: return None
            d = forced
        else:
            d = _best([v.average_eft(jid, d) if mask[d] else math.inf
                       for d in range(4)], mask)
        v.virtual_commit(jid, d)
        first = False
    return v, v.finish()


def candidates(public, base):
    """One ingestion upstream. Rebuild virtual state AFTER forced first choice.

    New assignment is never an upload nominee before a delivered command ACK.
    Nomination pool fixed on a0 virtual state, then crossed with <=4 batches.
    """
    from simulator.v7_public_api import validate_action
    av, a0 = _batch(base)
    allowed = public['upload_choices']
    a0['uplink_job_id'] = a0['uplink_job_id'] if a0['uplink_job_id'] in allowed else None
    jobs = av.scalar.jobs
    eligible = [j for j in allowed if j is not None]
    def airtime(j):
        return max(0, jobs[j]['input_bytes'] - av.scalar.progress.get(j, {}).get('uploaded_bytes', 0)) / av.rates[jobs[j]['user']]
    srpt = min(eligible, key=lambda j:(airtime(j),jobs[j]['release_ms'],j)) if eligible else None
    cap = av.scalar._capacities(av.state)
    downstream = min(eligible, key=lambda j:(av.scalar._upload_score(j,av.state,av.rates,cap)[0],
                                           jobs[j]['release_ms'],j)) if eligible else None
    pool = []
    for name, uid in [('M0', a0['uplink_job_id']), ('SRPT', srpt),
                      ('DOWNSTREAM', downstream), ('PAUSE', None)]:
        if uid in allowed and all(old != uid for _,old in pool): pool.append((name,uid))
    batches = [(None, av, a0)] if base.target is None else []
    if base.target is not None:
        for d, legal in enumerate(base.legal_mask()):
            if legal:
                item = _batch(base, d)
                if item is not None: batches.append((d, *item))
    out = []
    for d, v, wire in batches:
        for name, uid in pool:
            action = dict(assignments=copy.deepcopy(wire['assignments']), uplink_job_id=uid)
            validate_action(public, action)
            out.append(dict(action=action, destination=d, nomination=name,
                            nominal_view=v, anchor=_action_key(action)==_action_key(a0)))
    if not any(c['anchor'] for c in out): raise ValueError('anchor absent')
    if len(out)>16 or len({_action_key(c['action']) for c in out})!=len(out):
        raise ValueError('finite class identity')
    return a0, out


def nominal_parent(public, candidate):
    """Frozen static fluid precedence graph; mean residual ms over ALL N.

    Macro lasts one interval; subsequent upload order is release/id FCFS, not
    a simulated pi_c rollout. Workers use public average net service f including
    periodic-report debt. Delayed facts stay delayed. No hidden phase or ticks.
    """
    v = candidate['nominal_view']; sc = v.scalar; s = v.state; law = v.law
    action = candidate['action']; N = law['required_jobs']; dt = law['decision_interval_ms']
    alpha, reverse_rate, down_rate = sc._capacities(s)
    fwd_rate = law['forward_bytes_per_ms']
    if min(alpha,reverse_rate,down_rate,fwd_rate,N)<=0: raise ValueError('nominal capacity')
    new = {r['job_id']:r['destination'] for r in action['assignments']}
    routes = {j:c['destination'] for j,c in sc.commands.items()}; routes.update(new)
    rows = {}; down_visible = {}
    for r in public['gateway_queues'].get('downlink',[]):
        if r['kind']=='result': down_visible[r['job_id']] = r['bytes_remaining']
    for jid, d in routes.items():
        if jid in sc.usable: continue
        j = sc.jobs[jid]; key = sc._worker(jid,d)
        stage = s['stage'].get(jid)
        if stage is None:
            stage = dict(cpu=sc._mean_cpu(jid,d),up_bytes=j['input_bytes'] if d else 0,
                         fwd=j['input_bytes'] if d else 0,rev=j['result_bytes'] if d else 0,
                         down_future=j['result_bytes'] if d else 0)
        # stage['cpu'] is total known demand unless public CPU_done, not latent remainder.
        row = dict(jid=jid,d=d,key=key,release=j['release_ms'],cpu=stage['cpu'],
                   up=stage['up_bytes'] if d else 0,fw=stage['fwd'] if d else 0,
                   rev=stage['rev'] if d else 0,
                   down=down_visible.get(jid,stage['down_future']) if d else 0)
        command = sc.commands.get(jid,{})
        gate = 0.0
        if jid in new or (d and command.get('ack_received_ms') is None):
            gate = v.delay+(s['down_ready']+law['grant_bytes'])/down_rate+law['radio_propagation_ms']
            if d:
                gate += (s['ack']+law['command_receipt_ack_bytes']/v.rates[j['user']])/alpha
                gate += law['radio_propagation_ms']
        row['gate']=gate; rows[jid]=row
    # Control/report background excludes modeled payload jobs to avoid double counting.
    up_clock = s['ack']/alpha
    fw_clock = max(0,s['fwd']-sum(r['fw'] for r in rows.values()))/fwd_rate
    rev_clock = max(0,s['rev']-sum(r['rev'] for r in rows.values()))/reverse_rate
    down_clock = max(0,s['down_ready']-sum(down_visible.values()))/down_rate
    up_finish = {}
    pending = {j:r['up'] for j,r in rows.items() if r['up']>0}
    selected = action['uplink_job_id']
    # Initial proposed decision is paid; old-action service during delay is omitted
    # consistently as an explicitly conservative nominal approximation, not a bound.
    up_clock += v.delay
    if selected is None:
        up_clock += dt
    elif selected in pending:
        row=rows[selected]; rate=v.rates[sc.jobs[selected]['user']]*alpha
        start=max(up_clock,row['gate']); chunk=min(dt,pending[selected]/rate)
        pending[selected]=max(0,pending[selected]-chunk*rate); up_clock=start+chunk
        if pending[selected]<=EPS: up_finish[selected]=up_clock; del pending[selected]
    for jid in sorted(pending,key=lambda j:(rows[j]['release'],j)):
        row=rows[jid]; rate=v.rates[sc.jobs[jid]['user']]*alpha
        up_clock=max(up_clock,row['gate'])+pending[jid]/rate
        up_finish[jid]=up_clock
    cpu_ready = {}
    forwards=[]
    for jid,row in rows.items():
        if not row['d']: cpu_ready[jid]=row['gate']; continue
        ready=up_finish.get(jid,0)
        if row['up']>0: ready+=law['radio_propagation_ms']
        if row['fw']>0: forwards.append((ready,row['release'],jid))
        else: cpu_ready[jid]=ready
    for ready,_,jid in sorted(forwards):
        row=rows[jid]; fw_clock=max(fw_clock,ready)+row['fw']/fwd_rate
        cpu_ready[jid]=fw_clock+law['fabric_propagation_ms']
    cpu_finish={}; reports={}
    for r in public['reports']:
        k=(r['worker_kind'],r['worker_id'])
        if k not in reports or r['snapshot_ms']>reports[k]['snapshot_ms']: reports[k]=r
    for key in {r['key'] for r in rows.values()}:
        fraction=s['f'][key]
        if fraction<=0: raise ValueError('nominal worker capacity')
        work_rows=[r for r in rows.values() if r['key']==key]
        report=reports.get(key,{})
        order=([report['running_job_id']] if report.get('running_job_id') is not None else [])+report.get('waiting_job_ids',[])
        rank={j:i for i,j in enumerate(order)}
        debt=max(0,s['D'][key]-sum(r['cpu'] for r in work_rows))/fraction
        # Existing reported FIFO breaks equal readiness; unknown suffix follows ready/release/id.
        for row in sorted(work_rows,key=lambda r:(cpu_ready[r['jid']],rank.get(r['jid'],len(rank)),r['release'],r['jid'])):
            jid=row['jid']
            if row['cpu']<=0: cpu_finish[jid]=0; continue
            debt=max(debt,cpu_ready[jid])+row['cpu']/fraction
            cpu_finish[jid]=debt
    result_ready={}; reverse=[]
    for jid,row in rows.items():
        if not row['d']: result_ready[jid]=cpu_finish[jid]
        elif row['rev']>0: reverse.append((cpu_finish[jid],row['release'],jid))
        else: result_ready[jid]=0.0
    for ready,_,jid in sorted(reverse):
        row=rows[jid]; rev_clock=max(rev_clock,ready)+row['rev']/reverse_rate
        result_ready[jid]=rev_clock+law['fabric_propagation_ms']
    finish={j:t for j,t in result_ready.items() if not rows[j]['d']}
    for ready,_,jid in sorted((result_ready[j],r['release'],j) for j,r in rows.items() if r['d']):
        row=rows[jid]
        if row['down']>0:
            down_clock=max(down_clock,ready)+row['down']/down_rate
            finish[jid]=down_clock+law['radio_propagation_ms']
        else: finish[jid]=ready
    q=sum(finish.values())/N
    if not math.isfinite(q) or q<0: raise ValueError('nonfinite nominal score')
    return q


def _worker(public, helper, key):
    law=public['public_model']; P=max(law['edge_P_ms']); W=max(law['mark_work_ms']); N=law['required_jobs']
    if key is None: return [0.0]*12
    records=[r for r in public['reports'] if (r['worker_kind'],r['worker_id'])==key]
    r=max(records,key=lambda r:r['snapshot_ms']) if records else None
    seqs=helper.builder.usage_history.get(key,[])
    pair=len(seqs)>=2; du=seqs[-1][1]-seqs[-2][1] if pair else 0
    ds=seqs[-1][0]-seqs[-2][0] if pair else 0
    # Public throttle delta is maintained separately by Actor.update_report_history.
    th=helper.builder.B_throttle_history.get(key,[])
    dp=th[-1][1]-th[-2][1] if len(th)>=2 else 0
    jobs=helper.scalar.jobs
    waiting=[] if r is None else r.get('waiting_job_ids',[])
    running=None if r is None else r.get('running_job_id')
    edge=key[0]=='edge'; d=key[1]
    return [float(r is not None),0 if r is None else (public['time_ms']-r['snapshot_ms'])/P,
            0 if r is None else (r['received_ms']-r['snapshot_ms'])/P,
            law['edge_Q_ms'][d-1]/P if edge else 0,law['edge_P_ms'][d-1]/P if edge else 0,
            len(waiting)/N,sum(jobs[j]['estimated_work_ms'] for j in waiting if j in jobs)/W,
            jobs[running]['estimated_work_ms']/W if running in jobs else 0,
            du/P,dp/P,ds/P,float(pair)]


def features(public, base, c, q, q0, a0):
    """85 ordered raw dimensioned scalars; pure public joins. No V6 clipping."""
    law=public['public_model']; P=max(law['edge_P_ms']); W=max(law['mark_work_ms']); N=law['required_jobs']
    b=law['buffers']; sc=base.scalar; now=public['time_ms']; focal=base.target
    uid=c['action']['uplink_job_id']; d=c['destination']
    known={j['id']:j for j in public['descriptors']}; progress=sc.progress
    previous=public.get('previous_decision_delay_ms')
    queue=public['gateway_queues']
    v=[len(known)/N,len(public['location_job_order'])/N,len(sc.usable)/N,
       (len(public['upload_choices'])-1)/N,
       sum(r['gateway_input'] for r in public['reservations'])/b['gateway_input_bytes'],
       sum(r['edge_input'] for r in public['reservations'])/(law['edges']*b['edge_input_bytes']),
       sum(r['bytes_remaining'] for r in queue.get('forward',[]))/b['gateway_input_bytes'],
       sum(r['bytes_remaining'] for r in queue.get('downlink',[]))/b['gateway_output_bytes'],
       0 if previous is None else previous/P,float(previous is not None)]
    if focal is None: v += [0.0]*8; rk=None
    else:
        j=known[focal]; local=('local',j['user']); wb=_worker(public,base,local)
        v += [1,j['input_bytes']/b['device_input_bytes'],j['result_bytes']/b['device_result_bytes'],
              j['estimated_work_ms']/W,(now-j['release_ms'])/P,wb[5],wb[6],base.delay/P]
        rk=sc._worker(focal,d)
    if uid is None: v += [0.0]*8; uk=None
    else:
        j=known[uid]; r=progress.get(uid); delivered=0 if r is None else r['uploaded_bytes']
        v += [1,max(0,j['input_bytes']-delivered)/j['input_bytes'],float(r is not None),
              0 if r is None else (now-r['service_end_ms'])/P,
              0 if r is None else (r['received_ms']-r['service_end_ms'])/P,
              (now-j['release_ms'])/P,base.rates[j['user']]/law['uplink_scale_bytes_per_ms'][j['user']],
              j['result_bytes']/b['device_result_bytes']]
        uk=sc._worker(uid,sc.commands[uid]['destination'])
    v += [float(d==k) for k in range(4)] + [float(uid is None),float(uid==a0['uplink_job_id']),
                float(c['action']['assignments']==a0['assignments'])]
    v += _worker(public,base,rk)+_worker(public,base,uk)
    for edge in range(1,4):
        w=_worker(public,base,('edge',edge))
        debt=sum(sc.jobs[j]['estimated_work_ms'] for j,cmd in sc.commands.items()
                 if cmd['destination']==edge and j not in sc.cpu_done)/W
        v += [w[0],w[1],w[5],w[6],w[8],w[9],w[10],debt]
    cv=c['nominal_view']; cap=sc._capacities(cv.state)
    route=0 if focal is None else base.average_eft(focal,d)/P
    upload=0 if uid is None else sc._upload_score(uid,cv.state,cv.rates,cap)[0]/P
    v += [(q-q0)/law['delta_ms'],route,upload,q/P]
    if len(v)!=85 or not all(math.isfinite(float(x)) for x in v): raise ValueError('schema')
    return v


# Continuous features use signed log1p. Bits/onehots are left unchanged.
BIT_INDICES = frozenset([9,10,18,20]+list(range(26,33))+[33,44,45,56,57,65,73])

def transform(v):
    return [float(x) if i in BIT_INDICES else math.copysign(math.log1p(abs(x)),x)
            for i,x in enumerate(v)]


def public_stratum(public):
    P=max(public['public_model']['edge_P_ms']); now=public['time_ms']
    age=max([now-r['snapshot_ms'] for r in public['reports']]+[2*P]) if not public['reports'] else max(now-r['snapshot_ms'] for r in public['reports'])
    agebin=min(2,int(age//P)); competition=len(public['upload_choices'])>2
    queue=sum(len(r.get('waiting_job_ids',[])) for r in public['reports'])
    return (bool(public['location_job_order']),competition,agebin,0 if queue==0 else 1 if queue<=4 else 2)


def support_key(public,c):
    return (*public_stratum(public),-1 if c['destination'] is None else c['destination'],c['nomination'])


def sampled_macros(public, items, ordinal):
    """PUBLIC ordinal schedule; no labels/regrets affect membership.

    Route-only / upload-only / 2x2 joint rotate. Unique, legal actions only.
    Missing diversity yields <4, never copied padding. Anchor always included.
    """
    anchor=next(c for c in items if c['anchor']); da=anchor['destination']; ua=anchor['action']['uplink_job_id']
    mode=ordinal%3
    altd=sorted({c['destination'] for c in items if c['destination']!=da},key=lambda x:-1 if x is None else x)
    altu=sorted({c['action']['uplink_job_id'] for c in items if c['action']['uplink_job_id']!=ua},key=lambda x:-1 if x is None else x)
    dd=altd[(ordinal//3)%len(altd)] if altd else da
    uu=altu[(ordinal//3)%len(altu)] if altu else ua
    if mode==0: keep=lambda c:c['action']['uplink_job_id']==ua
    elif mode==1: keep=lambda c:c['destination']==da
    else: keep=lambda c:c['destination'] in (da,dd) and c['action']['uplink_job_id'] in (ua,uu)
    chosen=[anchor]+[c for c in items if not c['anchor'] and keep(c)]
    return chosen[:4], ('ROUTE','UPLOAD','JOINT')[mode]


class Actor:
    """Predictor artifact is frozen external inference only, never fitted here.

    residual=None means zero nominal parent (unrestricted <=16 macro class).
    For learned models, unsupported actions are removed, with a0 always kept.
    Predictor protocol: predict(transformed85) -> finite scalar. Its own saved
    normalizer/checksum/schema checks are mandatory integration prerequisites.
    """
    def __init__(self, residual=None, support=None):
        from simulator.v7_platform.actor_only_baseline import ActorOnlyBaseline
        self.common=ActorOnlyBaseline('AVG_EFT','M0_COMMON')
        if residual is not None and support is None: raise ValueError('learned actor needs TRAIN support')
        self.residual=residual; self.restrict=support is not None
        self.support={} if support is None else support
        self.report_versions={}; self.throttle={}; self.last_fallback=None

    def _history(self, public, base):
        for r in public['reports']:
            key=(r['worker_kind'],r['worker_id'])
            if self.report_versions.get(key)!=r['sequence']:
                self.throttle.setdefault(key,[]).append((r['snapshot_ms'],r.get('own_throttle_ms',0)))
                self.throttle[key]=self.throttle[key][-2:]
                self.report_versions[key]=r['sequence']
        base.builder.B_throttle_history=copy.deepcopy(self.throttle)

    def __call__(self,public):
        base=self.common.begin_view(public); self._history(public,base)
        a0,items=candidates(public,base)
        self.last_fallback=None
        try:
            anchor=next(c for c in items if c['anchor']); q0=nominal_parent(public,anchor)
            # Only public TRAIN parent counts in support, never held-out/validation labels.
            eligible=[c for c in items if c['anchor'] or not self.restrict or
                      self.support.get(support_key(public,c),0)>=SUPPORT_MIN_PARENTS]
            if self.residual is None:
                return min(eligible,key=lambda c:(nominal_parent(public,c),not c['anchor'],_action_key(c['action'])))['action']
            xa=transform(features(public,base,anchor,q0,q0,a0)); ga=self.residual.predict(xa)
            ranked=[]
            for c in eligible:
                q=nominal_parent(public,c); x=transform(features(public,base,c,q,q0,a0))
                value=q-q0+public['public_model']['delta_ms']*(self.residual.predict(x)-ga)
                if not math.isfinite(value): raise ValueError('nonfinite residual')
                ranked.append((value,not c['anchor'],_action_key(c['action']),c['action']))
            return min(ranked,key=lambda x:x[:3])[3]
        except (ValueError,ArithmeticError):
            self.last_fallback='nominal_or_predictor_unavailable'
            return a0


class LinearArtifact:
    """Frozen Ridge inference; caller supplies serialized TRAIN-only parameters."""
    def __init__(self, schema, mean, std, weights):
        if schema!=SCHEMA or any(len(x)!=85 for x in (mean,std,weights)):
            raise ValueError('artifact schema/dimension')
        if not all(math.isfinite(float(x)) for row in (mean,std,weights) for x in row):
            raise ValueError('nonfinite artifact')
        if any(s<1e-6 for s in std): raise ValueError('normalization floor')
        self.mean,self.std,self.weights=tuple(mean),tuple(std),tuple(weights)
    def normalized(self,x):
        return [z if i in BIT_INDICES else (z-m)/s
                for i,(z,m,s) in enumerate(zip(x,self.mean,self.std))]
    def predict(self,x):
        if len(x)!=85: raise ValueError('input dimension')
        return sum(z*w for z,w in zip(self.normalized(x),self.weights))


class MLPArtifact(LinearArtifact):
    """Only the one declared85->32->16->1 network, no training dependency."""
    def __init__(self,schema,mean,std,mats,biases):
        super().__init__(schema,mean,std,[0.0]*85)
        dims=((32,85),(16,32),(1,16))
        if len(mats)!=3 or len(biases)!=3: raise ValueError('three layers')
        for mat,bias,(outdim,indim) in zip(mats,biases,dims):
            if len(mat)!=outdim or len(bias)!=outdim or any(len(row)!=indim for row in mat):
                raise ValueError('fixed architecture')
            if not all(math.isfinite(float(x)) for row in mat for x in row) or not all(math.isfinite(float(x)) for x in bias):
                raise ValueError('nonfinite MLP artifact')
        self.mats,self.biases=copy.deepcopy(mats),copy.deepcopy(biases)
    def predict(self,x):
        if len(x)!=85: raise ValueError('input dimension')
        y=self.normalized(x)
        for index,(mat,bias) in enumerate(zip(self.mats,self.biases)):
            y=[sum(w*z for w,z in zip(row,y))+b for row,b in zip(mat,bias)]
            if index<2: y=[max(0,z) for z in y]
        return y[0]


class CellArtifact:
    """TRAIN-only cell mean challenge; unavailable cells return zero.

    keys=(destination, two-report-pair-present, report-age-bin). Values are
    residual potential cell means from a separately counted grouped fit, not
    selected-route completion means. This is inference only.
    """
    def __init__(self, schema, means):
        if schema!=SCHEMA: raise ValueError('cell schema')
        if not all(math.isfinite(float(x)) for x in means.values()): raise ValueError('cell values')
        self.means=dict(means)
    def predict(self,x):
        destinations=[d for d in range(4) if x[26+d]==1]
        d=destinations[0] if destinations else -1
        age=math.expm1(x[34])
        return self.means.get((d,bool(x[44]),min(2,int(max(0,age)))),0.0)
