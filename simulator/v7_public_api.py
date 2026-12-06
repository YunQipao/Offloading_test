"""V7 pure-data proposal. No kernel imports, physics, RNG, clone or execution.

Only delivered public observations enter this boundary. Masks describe observed
eligibility, NOT private current feasibility; inherited late validation remains
mandatory. schema/version changes require review. Tests are data-only fixtures.
"""
import json
import math

OBS_SCHEMA = 'v7-public-view-v1'
ACTION_SCHEMA = 'v7-location-upload-v1'
CLONE_STATUS = 'OPEN_BLOCKER_NOT_IMPLEMENTED'
TOP = {'schema','time_ms','public_model','descriptors','commands','gateway_job_status',
       'previous_decision_delay_ms','progress','reports','reservations','gateway_queues'}
FIELDS = {
 'descriptors': {'id','user','release_ms','input_bytes','result_bytes','estimated_work_ms','class'},
 'commands': {'job_id','destination','issued_ms','device_receipt_ms','ack_received_ms','result_ack_ms'},
 'gateway_job_status': {'job_id','command_serialized_ms','forward_serialized_ms','upload_received_ms','result_received_ms','result_serialized_ms','usable_ack_received_ms'},
 'progress': {'job_id','uploaded_bytes','service_end_ms','positive_sequence','received_ms'},
 'reports': {'worker_kind','worker_id','generation_ms','snapshot_ms','sequence','waiting_job_ids','running_job_id','started_job_ids','completed_job_ids','usage_cpu_ms','own_throttle_count','own_throttle_ms','Q_ms','P_ms','encoded_bytes','received_ms'},
 'reservations': {'job_id','destination','gateway_input','edge_input'},
}
# Fixed, positive list: no sampled path, phase, true work or seed is forwarded.
LAW = {'users','edges','required_jobs','local_speed','edge_speed','edge_Q_ms','edge_P_ms',
       'radio_pi','radio_factors','persistence','state_duration_ms','uplink_scale_bytes_per_ms',
       'downlink_bytes_per_ms','forward_bytes_per_ms','reverse_bytes_per_ms',
       'radio_propagation_ms','fabric_propagation_ms','feedback_ms','reports_period_ms',
       'mark_work_ms','mark_input_bytes','mark_result_bytes','mark_probabilities',
       'work_multipliers','work_probabilities','buffers','delta_ms','decision_interval_ms',
       'v6_cpu_mode','v6_radio_mode','v6_cost_regime','arrival_rule','arrival_window_ms'}
BUFFERS = {'jobs_max','device_input_bytes','device_result_bytes','gateway_input_bytes',
           'gateway_output_bytes','edge_input_bytes','edge_result_bytes'}
FORBIDDEN = {'seed','actual_work_ms','work_remaining','bucket','bucket_ms','phase_ms',
             'host_series','uplink_series','hidden_state','reward','holding','evaluator_state'}

class PublicContractError(ValueError):
    pass

def _reject_hidden(x):
    if isinstance(x,dict):
        if set(x)&FORBIDDEN:raise PublicContractError('private key at public boundary')
        for value in x.values():_reject_hidden(value)
    elif isinstance(x,list):
        for value in x:_reject_hidden(value)
    elif isinstance(x,float) and not math.isfinite(x):raise PublicContractError('nonfinite public scalar')

def _record(row,allowed,required=()):
    if not isinstance(row,dict) or set(row)-allowed or set(required)-set(row):raise PublicContractError('unknown or missing record field')
    return dict(row)

def _integer(x,minimum=0):
    if type(x) is not int or x<minimum:raise PublicContractError('invalid public integer')
    return x

def _number(x):
    if type(x) not in (int,float) or not math.isfinite(x) or x<0:raise PublicContractError('invalid public nonnegative scalar')
    return x

def build_view(observation):
    """Return detached allowlisted facts plus conservative public masks.

    time_ms is current controller observation time. received_ms is delivery time;
    service_end/snapshot describe earlier sampled facts. Old progress may admit a
    now-completed upload; this is allowed and cannot be corrected using truth.
    None means pause/idle; it does not erase retained bytes or cancel the task.
    """
    _reject_hidden(observation)
    # Wire boundary rejects aliases, custom objects and NaN, with no evaluator import.
    try:o=json.loads(json.dumps(observation,allow_nan=False))
    except (TypeError,ValueError) as e:raise PublicContractError('non-wire observation') from e
    if not isinstance(o,dict) or set(o)-TOP or o.get('schema')!='v5-observation-v1':raise PublicContractError('observation schema')
    now=_integer(o['time_ms']);rawlaw=o['public_model']
    law={k:rawlaw[k] for k in LAW if k in rawlaw}
    edges=_integer(law['edges']);users=_integer(law['users'],1)
    if 'buffers' in law:law['buffers']=_record(law['buffers'],BUFFERS)
    required={'descriptors':{'id','user','release_ms','input_bytes','result_bytes','estimated_work_ms'},'commands':{'job_id','destination','issued_ms'},'gateway_job_status':{'job_id'},'progress':{'job_id','uploaded_bytes','service_end_ms','received_ms'},'reports':{'worker_kind','worker_id','snapshot_ms','received_ms'},'reservations':FIELDS['reservations']}
    facts={k:[_record(r,FIELDS[k],required[k]) for r in o.get(k,[])] for k in FIELDS}
    for kind,rows in facts.items():
        for r in rows:
            for key in ('received_ms','snapshot_ms','service_end_ms','generation_ms','issued_ms','device_receipt_ms','ack_received_ms','result_ack_ms','command_serialized_ms','forward_serialized_ms','upload_received_ms','result_received_ms','result_serialized_ms','usable_ack_received_ms'):
                if r.get(key) is not None and _number(r[key])>now:raise PublicContractError('future timestamp')
            if kind=='reports' and r.get('generation_ms') is not None and not r['generation_ms']<=r['snapshot_ms']:raise PublicContractError('report generation order')
            if kind=='reports' and not r['snapshot_ms']<=r['received_ms']:raise PublicContractError('report clock order')
            if kind=='progress' and not r['service_end_ms']<=r['received_ms']:raise PublicContractError('progress clock order')
    jobs={};commands={};progress={};status={}
    for r in facts['descriptors']:
        jid=_integer(r['id']);u=_integer(r['user']);_number(r['result_bytes'])
        if _number(r['input_bytes'])==0 or _number(r['estimated_work_ms'])==0:raise PublicContractError('nonpositive task demand')
        if jid in jobs or u>=users or _number(r['release_ms'])>now:raise PublicContractError('descriptor identity/release')
        jobs[jid]=r
    for kind,target in [('commands',commands),('progress',progress),('gateway_job_status',status)]:
        for r in facts[kind]:
            jid=_integer(r['job_id'])
            if jid not in jobs:raise PublicContractError('record lacks delivered descriptor')
            if kind=='progress':
                if not 0<=_number(r['uploaded_bytes'])<=jobs[jid]['input_bytes']:raise PublicContractError('invalid byte progress')
                if jid in target:raise PublicContractError('duplicate progress snapshot')
            elif jid in target:raise PublicContractError('duplicate public identity')
            target[jid]=r
    for jid,c in commands.items():
        if _integer(c['destination'])>edges:raise PublicContractError('destination range')
        issued=c['issued_ms'];receipt=c.get('device_receipt_ms');ack=c.get('ack_received_ms')
        if receipt is not None and receipt<issued:raise PublicContractError('command receipt order')
        if ack is not None and (receipt is None or ack<receipt):raise PublicContractError('command ACK order')
    seen_reservations=set();gateway_used=0;edge_used={d:0 for d in range(1,edges+1)}
    for r in facts['reservations']:
        jid=_integer(r['job_id']);d=_integer(r['destination'],1)
        if jid in seen_reservations or jid not in jobs or jid not in commands or d>edges or commands[jid]['destination']!=d:raise PublicContractError('reservation identity/destination')
        seen_reservations.add(jid)
        g=_number(r['gateway_input']);e=_number(r['edge_input'])
        if g>jobs[jid]['input_bytes'] or e>jobs[jid]['input_bytes']:raise PublicContractError('reservation byte bound')
        gateway_used+=g;edge_used[d]+=e
    if facts['reservations']:
        b=law.get('buffers',{})
        if gateway_used>_number(b.get('gateway_input_bytes',0)) or any(v>_number(b.get('edge_input_bytes',0)) for v in edge_used.values()):raise PublicContractError('reservation aggregate capacity')
    queues=o.get('gateway_queues',{})
    if set(queues)-{'forward','downlink'}:raise PublicContractError('unknown gateway queue')
    queues={k:[_record(r,{'kind','job_id','bytes_remaining'}) for r in rows] for k,rows in queues.items()}
    unbound=sorted((j for j in jobs if j not in commands),key=lambda j:(jobs[j]['release_ms'],j))
    upload=[];reasons={}
    for jid,j in jobs.items():
        c=commands.get(jid);g=status.get(jid,{})
        if c is None:reason='UNBOUND'
        elif c['destination']==0:reason='LOCAL'
        elif c.get('ack_received_ms') is None:reason='AWAIT_DELIVERED_COMMAND_ACK'
        elif any(g.get(k) is not None for k in ('upload_received_ms','result_received_ms','result_serialized_ms','usable_ack_received_ms')) or c.get('result_ack_ms') is not None:reason='DELIVERED_POSITIVE_COMPLETION'
        elif progress.get(jid,{}).get('uploaded_bytes',0)>=j['input_bytes']:reason='DELIVERED_FULL_PROGRESS'
        else:reason='ACKED_INCOMPLETE_PUBLIC_VIEW';upload.append(jid)
        reasons[str(jid)]=reason
    return dict(schema=OBS_SCHEMA,time_ms=now,public_model=law,**facts,gateway_queues=queues,
       previous_decision_delay_ms=o.get('previous_decision_delay_ms'),
       location_job_order=unbound,location_destinations=list(range(edges+1)),
       upload_choices=[None]+sorted(upload),upload_reasons=reasons,
       mask_semantics='public evidence only; stale choices may be removed by paid late validation',
       clone_status=CLONE_STATUS)

def validate_action(view,action):
    """Return legacy wire shape after public legality/capacity checks.

    Assignment subset is legal, ordered by public release/id. Independent head
    masks must be updated through earlier chosen reservations; this validates
    that full-batch constraint without reading the physical kernel.
    """
    if view.get('schema')!=OBS_SCHEMA:raise PublicContractError('view schema')
    if not isinstance(action,dict) or set(action)!={'assignments','uplink_job_id'}:raise PublicContractError('action schema')
    if not isinstance(action['assignments'],list):raise PublicContractError('assignment list')
    jobs={r['id']:r for r in view['descriptors']};seen=[];budgets=view['public_model'].get('buffers',{})
    gateway=sum(r['gateway_input'] for r in view['reservations'])
    edge={d:sum(r['edge_input'] for r in view['reservations'] if r['destination']==d) for d in view['location_destinations'] if d}
    for row in action['assignments']:
        _record(row,{'job_id','destination'},{'job_id','destination'})
        jid=_integer(row['job_id']);d=_integer(row['destination'])
        if jid not in view['location_job_order'] or jid in seen or d not in view['location_destinations']:raise PublicContractError('illegal binding')
        seen.append(jid)
        if d:
            size=jobs[jid]['input_bytes'];gateway+=size;edge[d]+=size
            if gateway>budgets.get('gateway_input_bytes',0) or edge[d]>budgets.get('edge_input_bytes',0):raise PublicContractError('public reservation capacity')
    if seen!=[j for j in view['location_job_order'] if j in seen]:raise PublicContractError('binding order')
    uid=action['uplink_job_id']
    if uid is not None:_integer(uid)
    if uid not in view['upload_choices']:raise PublicContractError('upload lacks public eligibility')
    return json.loads(json.dumps(action,allow_nan=False))
