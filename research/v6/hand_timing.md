# Independent source-only exact timing anchor

Scope: `build_fixture('path', 'FIXED_5MS')` with `ScriptedCausalPolicy`, specifically local job 1. This is an independent manual source/math derivation, preregistered before target execution. No simulator import, compilation, run, test, solver, server access, result/data read, or sealed-condition access was performed. Only the assigned report is changed. This is neither a runtime certificate nor approval of the entire simulator.

## Source contract

Read repository `AGENTS.md`, `simulator/v5_kernel.py`, `simulator/v6_workload.py`, `simulator/v6_env.py`, and `scripts/v6_checks.py`, plus the inherited public buffer constants in `simulator/v5_workload.py`. Source references below are repository-relative.

- Fixture: job 1 has release 10 ms, work 5 reference-work ms, input/result 1000 bytes; local speed is 1/2 and host is 1. Tick is 1 ms, controller interval 10 ms, initial/late costs 4+1 ms. All path links are 1000 bytes/ms with 1 ms propagation. Descriptor/command/command-ACK/delivery-ACK are 128/64/32/32 bytes; reports cost 1/10 CPU ms every 10 ms (`v6_workload.py:120–157`). Stall alone overrides host/radio; censored alone changes cap to 40 ms. Neither override applies here.
- Script maps user 1 to destination 0, binding only delivered descriptors without existing commands; its uplink choice excludes local jobs and requires a delivered command ACK for remote jobs (`v6_checks.py:57–78`).
- Buffer admission cannot reject these remote assignments: at most 2000 input bytes are reserved globally and 1000 per edge, below each inherited 33554432-byte gateway/edge capacity; three jobs are below jobs_max=40 (`v5_workload.py:45–47`, `v5_kernel.py:505–521`). The local assignment needs no such reservation.
- Slot service at integer t finalizes at boundary t+1 even if serialization or CPU work consumes a fraction of the slot. Propagation is scheduled from that finalization boundary; boundary finalization/delivery precedes release and control (`v5_kernel.py:265–290,314–423`). Thus an otherwise idle 128-byte radio transfer begun at t delivers at t+2, not t+1.128.
- CPU queues order `(enqueue time, app-before-report tie rank, id)` and do not preempt the current record (`v5_kernel.py:139–144,314–325`). Network queues order `(enqueue time, kind tie rank, message id)`; result/ACK rank is only a same-enqueue-time priority (`v5_kernel.py:18–19,122–137,374–390`).
- A fixed invocation at t is prepared at t+4 and committed at t+5; physical slots continue meanwhile (`v5_kernel.py:542–601`). V6 inherits these methods and serves CPU then network once per physical tick (`v6_env.py:12–17,78–115`).

## Exact chain and interference proof

All intervals below are half-open. Serialization consumes the exact rational airtime shown, but its recorded completion remains a boundary event.

| Event | Exact derivation / boundary time (ms) |
|---|---|
| Initial control | At 0 no descriptor has arrived: no assignment; prepare 4, commit 5. Job 0's descriptor uses 128/1000 = 16/125 ms in slot [0,1), serializes at 1, arrives 2. |
| Reports before job 1 | Each worker's initial report consumes 1/10 CPU ms in [0,1), snapshot 1. The three local reports total 384 bytes, use 48/125 ms uplink airtime in [1,2), and arrive 3. Edge reports use the independent reverse link. |
| Job 1 release/descriptor | Release at 10 enqueues its 128-byte descriptor. It uses 16/125 ms in [10,11), serializes 11, arrives 12. At invocation 10 it is still absent. Reports generated 10 cannot enqueue network packets until their snapshots at 11; hence they cannot delay this descriptor. |
| Invocation 10 | Only job 0 is known/unbound: assign it to edge 1. Prepare 14, commit 15; 64-byte command uses 8/125 ms downlink in [15,16), serializes 16, arrives 17. Its 32-byte ACK uses 4/125 ms uplink in [17,18), serializes 18, arrives 19. |
| Invocation 20 | Descriptor 1 is present and unbound, and command 0 is ACK-eligible. Proposed action is assignments=[(1,0)], uplink_job_id=0. Descriptor 2 is only released at this boundary and has not arrived. Prepare 24, commit 25. No earlier invocation can bind job 1. |
| Job 1 command | Commit 25 enqueues its 64-byte downlink command. Downlink is empty: command 0 has drained; reports use reverse/uplink; job 0 cannot create payload feedback before slot [25,26). Command 1 uses 8/125 ms in [25,26), serializes 26, arrives 27. Job 0's newly generated 32-byte progress packet is enqueued at 26, so it follows this command and cannot delay it. |
| Local readiness and command ACK | At command delivery 27, `local_ready_ms=27` and app record enters local worker 1; a 32-byte command ACK is also enqueued. It uses 4/125 ms in [27,28), serializes 28, arrives 29. Local CPU readiness uses command receipt, not gateway ACK receipt (`v5_kernel.py:224–235`). |
| Local CPU start | Worker 1's reports generated at 0,10,20 have each finished at 1,11,21; each consumed 1/10 CPU ms in its single occupied slot. No other job is assigned to this worker. It is idle immediately before 27, so `cpu_start_ms=27`. |
| Local CPU completion | Required CPU = 5/(1/2) = 10 ms. Slots starting 27,28,...,36 each consume exactly 1 CPU ms and remove 1/2 work ms. After k such slots remaining work is 5−k/2, so only k=10 reaches zero. Completion finalizes at 37. The report generated 30 remains queued because current app is nonpreemptive. |
| Result usability | Local `_finish_cpu` directly calls `_usable`; thus `cpu_complete_ms=usable_ms=37`, owner=device_result. Local results do not traverse reverse/downlink. Exact flow is 37−10=27 ms; consumed CPU is 10 ms; work remaining is 0 (`v5_kernel.py:187–210`). |
| Post-result report/ACK | At boundary 37 the delivery ACK is enqueued. Invocation 30 had assigned job 2 to edge 2 (prepare 34, commit 35), whose 64-byte command serializes 36 and arrives 37. Its command ACK shares the uplink slot with job 1's delivery ACK. Both are enqueue-time 37; delivery ACK rank 0 precedes command-ACK rank 1, and total airtime 64/1000=8/125<1, so both serialize 38 and arrive 39. Report generated 30 starts CPU at 37, consumes 1/10, snapshots 38 with started=[1], completed=[1], encoded_bytes=128+2·8=144; it cannot delay ACKs serialized at 38. |

The uplink used by descriptor 1 and its command ACK is clear of old traffic: reports generated 0 drain in slot 1; reports generated 10 drain in slot 11; ACK 0 drains in slot 17; descriptor 2 drains in slot 20; reports generated 20 drain in slot 21. Job 0's full 1000-byte payload drains in slot 25, and is exhausted before the ACK in slot 27. Its payload arrives gateway 27, input forward serializes 28 and reaches edge 29. Edge CPU/report/result traffic cannot occupy the local CPU or place an older packet on the downlink at 25. Local worker 0/2 reports generated 30 drain in slot 31, before the post-result ACKs at 37. These are sufficient queue facts; no unproved episode endpoint is used.

## Preregistered exact observations

For path/FIXED_5MS/script above, future raw evidence must show job 1 destination 0; release 10; local_ready=cpu_start=27; cpu_complete=usable=37; consumed_cpu=10; flow=27; no payload slots/bytes for job 1; descriptor serialized/delivered 11/12; command issue/serialize/deliver 25/26/27; command ACK serialize/receive 28/29; delivery ACK serialize/receive 38/39. The local worker 1 report generated 30 must snapshot at 38 with 144 encoded bytes. This report does not assert any whole-episode completion time, mean flow, other-job endpoint, or actual-wall latency.

## Review conclusion

No concrete source mismatch was found in this chain. The existing `_qualitative_checks` checks readiness inequalities/conservation and paired projections, but does not assert these exact timestamps (`v6_checks.py:109–161`). Equality of legacy and stepper can retain a shared inherited bug; the numeric chain above is a distinct source/math anchor suitable for a frozen post-run assertion without editing physics. Passing it would validate this scoped path, not all timing/queue/censoring behavior. This reviewer neither changes the method nor self-approves the execution gate.
