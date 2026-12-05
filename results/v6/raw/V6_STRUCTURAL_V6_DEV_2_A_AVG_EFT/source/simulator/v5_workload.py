"""Public-law V5 generators; evaluator realizations never enter public_model.

No RNG is consumed by policy/event order. Draws use stable IDs, component tags
and physical transition indices. Main paths are sampled through the declared
simulation cap before the physical evaluator starts. No target calls here.
"""
import copy
from fractions import Fraction as F
from simulator.v5_kernel import MODEL_SHA256, tagged_uniform


def choose(seed, tag, ident, index, values, probabilities):
    x = tagged_uniform(seed, tag, ident, index)
    total = F(0)
    for value, probability in zip(values, probabilities):
        total += F(str(probability))
        if x < total:
            return value
    if total != 1:
        raise ValueError('probabilities must sum to one')
    return values[-1]


def main_public_law():
    """Only distributions, capacities and schedules; never a realization/seed."""
    return dict(version='main-law-v1', model_contract_sha256=MODEL_SHA256,
        users=20, edges=3, required_jobs=40, arrival_window_ms=5000,
        delta_ms=1, decision_interval_ms=10, simulation_cap_ms=60000,
        jobs_per_user=2, arrival_slots=5000,
        mark_input_bytes=[125000,250000,500000], mark_result_bytes=[2500,5000,10000],
        mark_work_ms=[20,50,80], mark_probabilities=[0.25,0.5,0.25],
        work_multipliers=[0.8,1,1.2], work_probabilities=[0.25,0.5,0.25],
        edge_speed=[0.8,1,1.2], edge_Q_ms=[20,30,40], edge_P_ms=[100,100,100],
        phase_support_ms=list(range(100)), phase_probabilities=[0.01]*100,
        host_values=[0,0.5,1], host_pi=[0.1,0.2,0.7], persistence=0.8,
        state_duration_ms=20, uplink_scale_bytes_per_ms=[5000 if u%2==0 else 7500 for u in range(20)],
        radio_factors=[0.2,0.6,1], radio_pi=[0.2,0.4,0.4],
        downlink_bytes_per_ms=12500, forward_bytes_per_ms=125000, reverse_bytes_per_ms=125000,
        fabric_propagation_ms=1, radio_propagation_ms=1, feedback_ms=1,
        local_speed=0.3, local_host=1, reports_period_ms=50, reports_cpu_ms=0.1,
        reports_base_bytes=128, reports_bytes_per_id=8, counter_quantum_ms=0.001,
        descriptor_bytes=128, grant_bytes=64, command_receipt_ack_bytes=32,
        delivery_ack_bytes=32, progress_feedback_bytes=32,
        progress_encoding=['job_id','uploaded_bytes','service_end_ms','positive_sequence'],
        buffers=dict(jobs_max=40,device_input_bytes=2097152,device_result_bytes=1048576,
            gateway_input_bytes=33554432,gateway_output_bytes=8388608,
            edge_input_bytes=33554432,edge_result_bytes=8388608))


def markov_path(seed, tag, ident, count, values, pi, persistence):
    index = choose(seed, tag+'-initial', ident, 0, list(range(len(values))), pi)
    path = [values[index]]
    for k in range(1,count):
        probabilities = [(F(str(persistence)) if z == index else F(0)) +
                         (1-F(str(persistence))) * F(str(pi[z])) for z in range(len(values))]
        index = choose(seed, tag+'-transition', ident, k, list(range(len(values))), probabilities)
        path.append(values[index])
    return path


def build_main(seed, service='ideal_bucket', simulation_cap_ms=60000):
    law = main_public_law()
    if not 5000 <= simulation_cap_ms <= 60000:
        raise ValueError('main simulation cap outside frozen envelope')
    count = simulation_cap_ms // law['state_duration_ms'] + 1
    jobs = []
    for u in range(20):
        # Uniform ordered pair without replacement: second rank skips first slot.
        a = int(tagged_uniform(seed,'release-first',u,0)*5000)
        b = int(tagged_uniform(seed,'release-second',u,0)*4999)
        b += b >= a
        for ordinal, release in enumerate(sorted((a,b))):
            jid = 2*u+ordinal
            cls = choose(seed,'job-class',jid,0,[0,1,2],law['mark_probabilities'])
            mult = choose(seed,'job-work',jid,0,law['work_multipliers'],law['work_probabilities'])
            jobs.append(dict(id=jid,user=u,release_ms=release,input_bytes=law['mark_input_bytes'][cls],
                result_bytes=law['mark_result_bytes'][cls],class_id=cls,
                **{'class':str(cls)}, estimated_work_ms=law['mark_work_ms'][cls],
                actual_work_ms=float(F(law['mark_work_ms'][cls])*F(str(mult)))))
    edges=[]
    for j in range(3):
        phase=int(tagged_uniform(seed,'edge-phase',j,0)*100)
        edges.append(dict(speed=law['edge_speed'][j],Q_ms=law['edge_Q_ms'][j],P_ms=100,
            phase_ms=phase,host=1,host_series=markov_path(seed,'host',j,count,
                law['host_values'],law['host_pi'],law['persistence']),host_step_ms=20))
    rates={}
    for u in range(20):
        factors=markov_path(seed,'radio',u,count,law['radio_factors'],law['radio_pi'],law['persistence'])
        rates[str(u)]=[float(F(str(z))*law['uplink_scale_bytes_per_ms'][u]) for z in factors]
    return dict(model_contract_sha256=MODEL_SHA256,delta_ms=1,decision_interval_ms=10,
        fixed_decision_latency_ms=None,users=20,service=service,arrival_window_ms=5000,
        simulation_cap_ms=simulation_cap_ms,event_cap=2000000,record_trace=False,
        public_model=law,edges=edges,local=dict(speed=0.3,host=1),jobs=jobs,
        network=dict(uplink_bytes_per_ms=1,downlink_bytes_per_ms=12500,
            uplink_series=rates,uplink_step_ms=20,forward_bytes_per_ms=125000,
            reverse_bytes_per_ms=125000,fabric_propagation_ms=1,radio_propagation_ms=1,feedback_ms=1),
        encoding=dict(descriptor_bytes=128,grant_bytes=64,command_receipt_ack_bytes=32,
            delivery_ack_bytes=32,progress_feedback_bytes=32),
        reports=dict(cpu_ms=0.1,period_ms=50,base_bytes=128,bytes_per_id=8),buffers=copy.deepcopy(law['buffers']))


def e1_public_law():
    return dict(version='e1-law-v1',model_contract_sha256=MODEL_SHA256,users=3,edges=2,
        required_jobs=3,delta_ms=5,decision_interval_ms=5,fixed_decision_latency_ms=5,
        arrival_window_ms=25,release_support_ms=[[0],[10,15],[20,25]],
        input_bytes=[12500,50000],result_bytes=[250,1000],work_ms=[10,20],
        mark_probabilities=[0.5,0.5],phase_support_ms=[0,20],phase_probabilities=[0.5,0.5],
        edge_Q_ms=[10,20],edge_P_ms=[40,40],edge_speed=[1,1],host=1,
        radio_phase_support_ms=[0,10],uplink_rate_bytes_per_ms=[1250,2500],
        radio_change_ms=10,downlink_bytes_per_ms=12500,forward_bytes_per_ms=125000,
        reverse_bytes_per_ms=125000,fabric_propagation_ms=0,radio_propagation_ms=0,
        feedback_ms=5,reports_period_ms=40,reports_cpu_ms=0.1,local_speed=0.5,
        descriptor_bytes=128,grant_bytes=64,command_receipt_ack_bytes=32,
        delivery_ack_bytes=32,progress_feedback_bytes=32,
        progress_encoding=['job_id','uploaded_bytes','service_end_ms','positive_sequence'])


def build_e1(seed, service='ideal_bucket'):
    law=e1_public_law()
    jobs=[]
    for u in range(3):
        release=choose(seed,'e1-release',u,0,law['release_support_ms'][u],
                       [F(1,len(law['release_support_ms'][u]))]*len(law['release_support_ms'][u]))
        cls=choose(seed,'e1-mark',u,0,[0,1],[0.5,0.5])
        jobs.append(dict(id=u,user=u,release_ms=release,input_bytes=law['input_bytes'][cls],
            result_bytes=law['result_bytes'][cls],estimated_work_ms=law['work_ms'][cls],
            actual_work_ms=law['work_ms'][cls],**{'class':str(cls)}))
    edges=[dict(speed=1,Q_ms=q,P_ms=40,phase_ms=choose(seed,'e1-phase',j,0,[0,20],[0.5,0.5]),host=1)
           for j,q in enumerate([10,20])]
    phase=choose(seed,'e1-radio-phase',0,0,[0,10],[0.5,0.5])
    rates=[law['uplink_rate_bytes_per_ms'][((t+phase)//10)%2] for t in range(0,405,5)]
    return dict(model_contract_sha256=MODEL_SHA256,delta_ms=5,decision_interval_ms=5,
        fixed_decision_latency_ms=5,users=3,service=service,arrival_window_ms=25,
        simulation_cap_ms=400,event_cap=2000000,record_trace=True,public_model=law,
        edges=edges,local=dict(speed=0.5,host=1),jobs=jobs,
        network=dict(uplink_bytes_per_ms=1,downlink_bytes_per_ms=12500,
            uplink_series={str(u):list(rates) for u in range(3)},uplink_step_ms=5,
            forward_bytes_per_ms=125000,reverse_bytes_per_ms=125000,
            fabric_propagation_ms=0,radio_propagation_ms=0,feedback_ms=5),
        encoding=dict(descriptor_bytes=128,grant_bytes=64,command_receipt_ack_bytes=32,
            delivery_ack_bytes=32,progress_feedback_bytes=32),
        reports=dict(cpu_ms=0.1,period_ms=40,base_bytes=128,bytes_per_id=8),
        buffers=copy.deepcopy(main_public_law()['buffers']))
