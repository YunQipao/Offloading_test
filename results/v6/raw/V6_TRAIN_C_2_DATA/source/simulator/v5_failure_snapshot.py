"""Read-only failure evidence; no transition, invariant call, replay or imputation."""
import time
from simulator.v5_kernel import plain


def capture(kernel):
    wall0,cpu0=time.monotonic_ns(),time.process_time_ns()
    jobs=[]
    for jid,j in sorted(kernel.jobs.items()):
        released=j['release_ms']<=kernel.t
        jobs.append(dict(job_id=jid,user=j['user'],release_ms=j['release_ms'],released=released,
            destination=j['destination'],owner=j['owner'],usable_ms=j['usable_ms'],
            flow_ms=None if j['usable_ms'] is None else j['usable_ms']-j['release_ms'],
            restricted_age_ms=None if not released else (j['usable_ms'] if j['usable_ms'] is not None else kernel.t)-j['release_ms'],
            cpu_start_ms=j['cpu_start_ms'],cpu_complete_ms=j['cpu_complete_ms'],
            edge_ready_ms=j['edge_ready_ms'],local_ready_ms=j['local_ready_ms'],
            cpu_consumed_ms=j['consumed_cpu'],actual_work_ms=j['actual_work_ms'],
            first_payload_ms=j['first_payload_ms'],last_payload_end_ms=j['last_payload_end_ms'],
            uploaded_bytes=j['upload'],payload_positive_slots=j['positive_sequence']))
    workers=[]
    for key,w in sorted(kernel.workers.items()):
        names=('usage','job_cpu','report_cpu','waste','throttle_ms','throttle_count',
            'app_occupied_slots','report_occupied_slots','app_positive_cpu_slots',
            'report_positive_cpu_slots','app_waste','report_waste','reset_discarded_cpu','completed_periods')
        row=dict(worker_kind=key[0],worker_id=key[1],**{name:w[name] for name in names})
        row['queued_application_ids']=[x[3]['id'] for x in sorted(w['queue']) if x[3]['kind']=='app']
        row['running_record']=None if w['current'] is None else dict(kind=w['current']['kind'],id=w['current']['id'])
        workers.append(row)
    closed=kernel.t>=kernel.cfg['arrival_window_ms']
    result=plain(dict(status='FAILED_INCOMPLETE_BASELINE',time_ms=kernel.t,required_jobs=len(kernel.jobs),
        mean_flow_ms=None,holding_job_ms=kernel.holding,
        restricted_mean_lower_bound_ms=None,
        holding_boundary_caveat='exception may occur within an uncommitted slot; stored holding is diagnostic only, not a ranked restricted mean or certified lower bound',
        per_job=jobs,workers=workers,decisions=kernel.decisions,report_snapshots=kernel.reports,
        bytes_created=kernel.bytes_created,bytes_serialized=kernel.bytes_served,
        resource_airtime_ms=kernel.airtime,public_opportunities=kernel.public_opportunities,
        skipped_public_opportunities=kernel.skipped_public_opportunities,
        gateway_job_status=kernel.gateway_status,reservations=kernel.reservations,
        reporting_scope='read-only current stored state; no extra simulation or new invariant assertion',
        failure_time_scope='synthetic clock remains at exception boundary; aborted computation is not imputed as applied delay',
        decision_scope='only already stored decisions; an exception before decision append remains explicitly missing'))
    result['reporting_measurement']=dict(wall_ns=time.monotonic_ns()-wall0,cpu_ns=time.process_time_ns()-cpu0,
        scope='read-only failure snapshot construction only; outer serialization excluded; included once in runner resources, not modeled controller delay')
    return result
