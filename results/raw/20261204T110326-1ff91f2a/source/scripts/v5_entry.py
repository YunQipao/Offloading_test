#!/usr/bin/env python3
"""One V5 physical trace. The inherited outer runner owns resource enforcement."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simulator.v5_kernel import Kernel, MODEL_SHA256


class ScriptedFixture:
    """Frozen public structural actions; no evaluator reference or seed."""
    def __init__(self, timeline):
        self.timeline = {int(row['time_ms']): row['action'] for row in timeline}
        self.last_payload = None

    def __call__(self, observation):
        action = self.timeline.get(observation['time_ms'])
        if action is not None:
            self.last_payload = action['uplink_job_id']
            return action
        return dict(assignments=[], uplink_job_id=self.last_payload)


def fixture_assertions(fixture, result):
    """Inspect the single recorded trace; perform no simulation or replay."""
    jobs = {row['job_id']: row for row in result['per_job']}
    edges = {row['worker_id']: row for row in result['workers'] if row['worker_kind'] == 'edge'}
    reports = [row for row in result['report_snapshots'] if row['worker_kind'] == 'edge']
    checks = dict(complete=result['status'] == 'COMPLETE',
        holding_identity=result['invariants']['holding_identity_checked'],
        one_physical_trace=result['execution_contract']['physical_evaluation_count'] == 1,
        reports_charge_actual_id_encoding=all(r['encoded_bytes'] == 128 + 8 * (
            len(r['waiting_job_ids']) + len(r['started_job_ids']) + len(r['completed_job_ids'])
            + int(r['running_job_id'] is not None)) for r in reports),
        grant_ack_precedes_payload=all(row['time_ms'] >= 3 for row in result['trace']
            if row['event'] == 'message_delivered' and row.get('kind') == 'payload'))
    if fixture == 'C1':
        r10 = next((r for r in reports if r['generation_ms'] == 10), None)
        checks.update(holding_39=result['holding_job_ms'] == 39,
            usable_14_25=[jobs[i]['usable_ms'] for i in (0, 1)] == [14, 25],
            cpu_complete_11_22=[jobs[i]['cpu_complete_ms'] for i in (0, 1)] == [11, 22],
            edge_ready_6_7=[jobs[i]['edge_ready_ms'] for i in (0, 1)] == [6, 7],
            paid_cpu_9=edges[1]['usage_cpu_ms'] == 9,
            job_cpu_7=edges[1]['job_cpu_ms'] == 7,
            report_cpu_2=edges[1]['report_cpu_ms'] == 2,
            report10_snapshot23=r10 is not None and r10['snapshot_ms'] == 23,
            cap_completed_periods=all(v <= 3 for v in edges[1]['completed_period_cpu_ms']))
    elif fixture == 'C2':
        stalls = [r for r in result['trace'] if r['event'] == 'cpu_slot' and
                  r['worker'][0] == 'edge' and r['host'] == 0]
        checks.update(holding_31=result['holding_job_ms'] == 31,
            usable_13_14_4=[jobs[i]['usable_ms'] for i in (0, 1, 2)] == [13, 14, 4],
            edge_cpu_complete10=all(jobs[i]['cpu_complete_ms'] == 10 for i in (0, 1)),
            edge_ready_6_8_with_local_ack=[jobs[i]['edge_ready_ms'] for i in (0, 1)] == [6, 8],
            local_command_ready2=jobs[2]['local_ready_ms'] == 2,
            local_has_no_edge_path=jobs[2]['edge_ready_ms'] is None,
            host_stalls_conserve_bucket=bool(stalls) and all(r['consumed_ms'] == 0 and r['bucket_ms'] == 4 for r in stalls),
            host_stalls_not_own_throttle=all(e['own_throttle_count'] == 0 and e['own_throttle_ms'] == 0 for e in edges.values()),
            both_results_share_reverse=result['resource_airtime_ms']['reverse'] >= 2)
    else:
        raise ValueError('unknown correctness fixture')
    return checks


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    cfg_bytes = Path(args.config).read_bytes()
    cfg = json.loads(cfg_bytes)
    evidence = dict(implementation='v5-shared-kernel', config=cfg,
                    passed_execution=False, assertions={}, failure=None)
    contract = dict(physical_evaluation_count=0, physical_evaluations=[],
        environment_reset_count=0, branch_replays=0, training_episodes=0, fits=0,
        model_contract_sha256=MODEL_SHA256, config_sha256=hashlib.sha256(cfg_bytes).hexdigest())
    document = dict(schema='v5-single-trace-result-v1', evidence=[evidence], execution_contract=contract)
    kernel = None
    try:
        if cfg['kind'] != 'correctness' or cfg['budget_run_units'] != 1:
            raise ValueError('this frozen entry currently permits one correctness fixture only')
        payload = cfg['payload']
        policy = ScriptedFixture(payload['scripted_actions'])
        kernel = Kernel(payload['model'], cfg.get('seed'))
        result = kernel.run(policy)  # sole physical evaluator call in this entry
        checks = fixture_assertions(payload['fixture_id'], result)
        evidence.update(result=result, assertions=checks, passed_execution=all(checks.values()))
        if not evidence['passed_execution']:
            evidence['failure'] = 'one or more nested fixture assertions failed'
    except Exception as error:
        evidence['failure'] = type(error).__name__ + ': ' + str(error)
    finally:
        count = 0 if kernel is None else kernel.physical_entry_count
        contract['physical_evaluation_count'] = count
        if count:
            contract['physical_evaluations'].append(dict(seed=cfg.get('seed'),
                policy='SCRIPTED_HAND_TRACE', purpose='correctness'))
    Path(args.output).write_text(json.dumps(document, sort_keys=True, indent=2, allow_nan=False) + '\n')
    return 0 if evidence['passed_execution'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
