"""PROPOSED minimal named public primitives; no clipping or learned model.

Work is reference-host CPU ms; speed is referencehost-work-ms / wall-ms.
Q/P is nominal allowance fraction, never current residual or service guarantee.
"""
import math

def route_primitives(view, job_id, destination):
    law = view['public_model']; n = law['required_jobs']
    if destination not in view['location_destinations']:
        raise ValueError('unknown destination')
    job = next(j for j in view['descriptors'] if j['id'] == job_id)
    period = max(law['edge_P_ms']); work = max(law['mark_work_ms'])
    if min(n, period, work) <= 0: raise ValueError('positive common scales required')
    key = ('local',job['user']) if destination == 0 else ('edge',destination)
    reports = [r for r in view['reports'] if (r['worker_kind'],r['worker_id']) == key]
    report = max(reports, key=lambda r:r['snapshot_ms']) if reports else None
    speed = law['local_speed'] if destination == 0 else law['edge_speed'][destination-1]
    nominal = 1 if destination == 0 else law['edge_Q_ms'][destination-1]/law['edge_P_ms'][destination-1]
    values = dict(input_bytes_over_mark_max=job['input_bytes']/max(law['mark_input_bytes']),
        result_bytes_over_mark_max=job['result_bytes']/max(law['mark_result_bytes']),
        work_ms_over_mark_max=job['estimated_work_ms']/work,
        age_ms_over_period=(view['time_ms']-job['release_ms'])/period,
        nominal_cpu_wall_ms_over_period=job['estimated_work_ms']/speed/period,
        nominal_allowance_fraction=nominal, report_present=float(report is not None),
        report_age_ms_over_period=0 if report is None else (view['time_ms']-report['snapshot_ms'])/period,
        waiting_over_required=0 if report is None else len(report.get('waiting_job_ids',[]))/n,
        descriptor_count_over_required=len(view['descriptors'])/n,
        unbound_over_required=len(view['location_job_order'])/n,
        report_cpu_ms_over_period=law['reports_cpu_ms']/period,
        counter_quantum_ms_over_period=law['counter_quantum_ms']/period)
    if not all(math.isfinite(v) for v in values.values()): raise ValueError('nonfinite primitive')
    return values
