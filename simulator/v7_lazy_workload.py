"""V7 lazy workload template. Promoted for pending equivalence review; NOT executed or approved.

Reference work unit = one millisecond on a nominal 1 Gcycle/s processor =
1 million modeled cycles. speed=2 therefore means 2 Gcycles/s effective rate,
not a literal CPU clock or a measured IPC claim. No invocation at import time.
"""
import copy
import math
from fractions import Fraction as F
from simulator.v6_workload import public_law as v6_public_law, canonical_hash
from simulator.v5_kernel import MODEL_SHA256
from simulator.v7_lazy_radio import (LazyKeyedRadio, serialize_private_config, restore_private_config)
from simulator.v5_workload import choose
from simulator.v5_kernel import tagged_uniform

VERSION='v7-SL-e2-coupledmarks-staggered-v1'

def build_v7_lazy(seed, family='S', rho=0.6, users=None, jobs_per_user=None,
             radio_mode='variable', cost_regime='FIXED_5MS', record_trace=False, *, generator_source_sha256):
    if family not in ('S','L') or F(str(rho)) not in (F(1,5),F(3,5),F(9,10)):
        raise ValueError('unreviewed family/load')
    users=(20 if family=='S' else 3) if users is None else users
    jobs_per_user=(10 if family=='S' else 2) if jobs_per_user is None else jobs_per_user
    if type(users) is not int or not 1<=users<=50 or type(jobs_per_user) is not int or not 1<=jobs_per_user<=30:
        raise ValueError('outside prospective finite workload envelope')
    if radio_mode not in ('constant','variable'):raise ValueError('radio mode')
    # Construct only the inherited primitive template. Do not build the V6 jobs,
    # edge phase draws or full60000ms radio arrays that the old builder discards.
    # These values reproduce the final surviving keys of build_main's return.
    law=v6_public_law('ideal_bucket',radio_mode,cost_regime)
    c=dict(model_contract_sha256=MODEL_SHA256,v6_law_sha256=law['v6_law_sha256'],
        v6_version=law['v6_version'],delta_ms=law['delta_ms'],decision_interval_ms=law['decision_interval_ms'],
        fixed_decision_latency_ms=(4 if cost_regime=='FIXED_5MS' else None),
        fixed_late_validation_latency_ms=(1 if cost_regime=='FIXED_5MS' else 0),
        users=law['users'],service='ideal_bucket',arrival_window_ms=law['arrival_window_ms'],
        simulation_cap_ms=60000,event_cap=2000000,record_trace=False,public_model=law,
        network=dict(uplink_bytes_per_ms=1,downlink_bytes_per_ms=law['downlink_bytes_per_ms'],
            uplink_step_ms=law['state_duration_ms'],forward_bytes_per_ms=law['forward_bytes_per_ms'],
            reverse_bytes_per_ms=law['reverse_bytes_per_ms'],fabric_propagation_ms=law['fabric_propagation_ms'],
            radio_propagation_ms=law['radio_propagation_ms'],feedback_ms=law['feedback_ms']),
        encoding=dict(descriptor_bytes=law['descriptor_bytes'],grant_bytes=law['grant_bytes'],
            command_receipt_ack_bytes=law['command_receipt_ack_bytes'],delivery_ack_bytes=law['delivery_ack_bytes'],
            progress_feedback_bytes=law['progress_feedback_bytes']),
        reports=dict(cpu_ms=law['reports_cpu_ms'],period_ms=law['reports_period_ms'],
            base_bytes=law['reports_base_bytes'],bytes_per_id=law['reports_bytes_per_id']))
    law.pop('v6_law_sha256')
    sizes=[100000,550000,1000000] if family=='S' else [1000000,1250000,1500000]
    works=[24,132,240] if family=='S' else [7000,7500,8000]
    peaks=[32,40,48] if family=='S' else [5,8,12]
    probabilities=[0.25,0.5,0.25];mean_work=sum(F(w)*F(str(p)) for w,p in zip(works,probabilities))
    mean_local_service=mean_work/2
    interarrival=mean_local_service/F(str(rho))
    jobs=[]
    for user in range(users):
        stagger=interarrival*tagged_uniform(seed,'v7-release-stagger',user,0)
        for ordinal in range(jobs_per_user):
            jid=user*jobs_per_user+ordinal
            jitter=interarrival*(F(-1,20)+F(1,10)*tagged_uniform(seed,'v7-release-jitter',jid,0))
            # Bounded offsets preserve order; realized finite mean may differ.
            release=max(0,math.floor(stagger+ordinal*interarrival+jitter))
            mark=choose(seed,'v7-mark',jid,0,[0,1,2],probabilities)
            inp=sizes[mark];work=works[mark]
            jobs.append(dict(id=jid,user=user,release_ms=release,input_bytes=inp,
                result_bytes=(inp+2)//3,estimated_work_ms=work,actual_work_ms=work,
                **{'class':str(mark)}))
    # Deterministic support bound, NOT max of future sampled releases.
    arrival_window=math.ceil((F(jobs_per_user)+F(1,20))*interarrival)+1
    # Conservative planning envelope: serialized work at minimum nominal route
    # rate + serialized input at worst supported radio, doubled for bookkeeping.
    # It is NOT a proven drain bound under arbitrary control/idle or overload.
    min_route_rate=min(F(2),*(F(s)/2 for s in peaks))
    min_radio=1000  # min 40Mbps=5000B/ms times .2, shared airtime
    drain=math.ceil(sum(works[-1]/float(min_route_rate)+sizes[-1]/min_radio+100 for _ in jobs))
    cap=10*math.ceil((arrival_window+2*drain+10000)/10)
    if cap>3000000:raise ValueError('prospective physical horizon too costly; reduce scale, never silently censor')
    scales=[5000 if u%2==0 else 7500 for u in range(users)]
    buffers=dict(jobs_max=len(jobs),device_input_bytes=jobs_per_user*max(sizes),
        device_result_bytes=jobs_per_user*math.ceil(max(sizes)/3),
        gateway_input_bytes=len(jobs)*max(sizes),gateway_output_bytes=len(jobs)*math.ceil(max(sizes)/3),
        edge_input_bytes=len(jobs)*max(sizes),edge_result_bytes=len(jobs)*math.ceil(max(sizes)/3))
    law.pop('first_release_support_ms',None);law.pop('second_release_support_ms',None)
    law.update(users=users,edges=3,required_jobs=len(jobs),jobs_per_user=jobs_per_user,
        arrival_window_ms=arrival_window,simulation_cap_ms=cap,arrival_slots=arrival_window,
        local_speed=2,edge_speed=peaks,edge_Q_ms=[50]*3,edge_P_ms=[100]*3,
        host_values=[1],host_pi=[1],mark_input_bytes=sizes,mark_result_bytes=[(x+2)//3 for x in sizes],
        mark_work_ms=works,mark_probabilities=probabilities,work_multipliers=[1],work_probabilities=[1],
        uplink_scale_bytes_per_ms=scales,radio_factors=([0.2,0.6,1] if radio_mode=='variable' else [0.68]),
        radio_pi=([0.2,0.4,0.4] if radio_mode=='variable' else [1]),
        downlink_bytes_per_ms=12500,forward_bytes_per_ms=125000,reverse_bytes_per_ms=125000,
        buffers=buffers,initialization='cold queues/full ideal cap, hidden uniform phase; E2 no Linux fidelity claim',
        arrival_rule='per-user k*meanIA plus keyed bounded jitter and keyed stagger; future releases evaluator-only',
        v7_model_version=VERSION,v7_family=family,v7_nominal_local_rho=float(F(str(rho))),
        v7_reference_cycles_per_work_ms=1000000,
        v7_mean_interarrival_ms=float(interarrival),
        v7_work_input_coupling=('30cycles/bit deterministic per size mark' if family=='S' else 'paired size/work marks, V7 synthesis'),
        v7_result_contract='ceil(input_bytes/3), generic synthetic return stress; not measured app output',
        v7_source='research/v7/application_parameter_evidence.md',
        v7_radio_contract='shared airtime at per-user 40/60Mbps nominal, Markov factors or stationary mean .68; synthetic',
        v7_buffer_contract='finite workload sized upper capacities; bytes not preallocated memory',
        v7_horizon_contract='conservative planning cap, not guaranteed under arbitrary idle; retain censoring')
    # Identity of V7 law is separate; v6 field only satisfies inherited adapter.
    law['v7_model_sha256']=canonical_hash(law)
    law['v6_law_sha256']=canonical_hash(law)
    c.update(users=users,jobs=jobs,arrival_window_ms=arrival_window,simulation_cap_ms=cap,
        event_cap=cap*(users+3+16)+len(jobs)*100,record_trace=bool(record_trace),
        local=dict(speed=2,host=1),buffers=copy.deepcopy(buffers),
        v7_model_version=VERSION,v7_model_sha256=law['v7_model_sha256'],v6_law_sha256=law['v6_law_sha256'])
    c['edges']=[dict(speed=s,Q_ms=50,P_ms=100,
        phase_ms=int(tagged_uniform(seed,'v7-edge-phase',i,0)*100),host=1) for i,s in enumerate(peaks)]
    count=cap//20+1
    rates={str(user):LazyKeyedRadio(seed=seed,tag='v7-radio',ident=user,count=count,
        values=[0.2,0.6,1],pi=[0.2,0.4,0.4],persistence=0.8,scale=scales[user],
        generator_source_sha256=generator_source_sha256,mode=radio_mode) for user in range(users)}
    c['network'].update(uplink_bytes_per_ms=1,uplink_series=rates,uplink_step_ms=20,
        downlink_bytes_per_ms=12500,forward_bytes_per_ms=125000,reverse_bytes_per_ms=125000)
    return c


def private_config_to_wire(config,*,generator_source_sha256):
    """Private recipe, not fake eager arrays; public law remains untouched."""
    return serialize_private_config(config,generator_source_sha256=generator_source_sha256)


def private_config_from_wire(record,*,expected_generator_source_sha256):
    return restore_private_config(record,expected_generator_source_sha256=expected_generator_source_sha256)
