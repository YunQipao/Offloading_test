# V5 shared kernel source handoff — C1/C2 static candidate

PRIVATE; source authoring only. This is an implementation report, not scientific/model approval, a run release, a measured correctness result, a resource certificate or a new scientific method. Source files and the two configs are now frozen for independent A/B inspection. Director alone owns state/log/dashboard, runner changes and launch decisions.

## Authorized scope and observed work

Read the Engineer handoff, current repository AGENTS/STATE, frozen model contract, public preregistration/parameter ledger/common/correctness/E1/E2 proposals/manifest and independent model-design A/B reports. No sealed_confirmation, reserved_confirmation or sealed_exploration payload was opened. No method-author report was needed for correctness. No source import, interpreter execution, compilation, test/model/probe/solver/train call, server, package action or public push occurred. Only source/config text authoring, text reads/searches, file moves and SHA256 hashing were used. Editor/read/tool/provider CPU is unmetered, not measured zero. All historical charges and reserve remain Director-owned.

The first draft was accidentally authored under BASE/simulator, then moved immediately to the repository; the empty temporary BASE directories were removed. Only the new repository files below and this report remain from this task. The Director-authored runner diff is separate and must be included in the independent source/config gate; I did not edit it.

## Frozen identity

Normative model SHA256: `3e5857aebb934ae67fe9aab3eebabc2a5fabb431ad840b81a2b67f5b13ecdc9e`.
Public manifest SHA256 from the handoff: `e4e8630127ca8ed9b3e3fd8ab03c9cb31044c6d245e577b7514b76d3f60e75bd`.

Repository-relative files and actual static SHA256:

|File|SHA256|
|---|---|
|simulator/v5_kernel.py|1ab897f66edf90bb65860f2de17f3c6f434583a9fd845a527d13c9adcb39ff79|
|scripts/v5_entry.py|0f73c03f180a7d8cfecfd3cde9ced445b5678dfe859108d2522b4144444d3664|
|configs/v5_correctness/C1.json|3d9b9ef18214121a7012c0f8bd166ae6f7a5661df2f28ec3a43ae47aec9d8a30|
|configs/v5_correctness/C2.json|f93d9a23259c88951edbb96397662687e2a5d9549f641bdabab8656a1ce0922c|
|simulator/__init__.py (unchanged import dependency)|d4b555e0ec297c500d3946f9b7da35ed24c785cef761f636c79b89cea3bc0a82|

The unchanged package initializer contains only a docstring. Other dependencies are Python stdlib (`argparse`, `collections`, `copy`, `fractions`, `hashlib`, `heapq`, `json`, `math`, `pathlib`, `sys`, `time`). No old Rollout/A1/QECT/simulator implementation/test/raw file was changed or imported. Entry only dispatches correctness; later baseline/method dispatch remains closed.

C1 registered seed is5514928345821699786; C2 is1297934912687296509. These are deterministic scripted physical fixtures; seed is retained in the audit identity and not exposed to the policy. Each proposed config reserves1unit, one physical evaluator, one evidence object with nested assertions,1CPU/1024MiB/600CPU-and-wall-seconds/GPU0. `single_process_reviewed:true` is the inherited runner's required prospective declaration; no independent review is claimed by the author. Both payloads explicitly remain proposal_only. Configs opt into `accounting_contract:v5-physical-v1`, `v5_operation:correctness`.

## C1 hand-table check

Source implements descriptor serialization0–1ms, grants1–2ms, paid receipt ACKs2–3ms, scripted payloads3–4/4–5ms and edge input readiness6/7ms. Edge report0 consumes1ms; application work consumes7ms across caps. Prospective assertions require CPU completions11/22ms, usable14/25ms, holding39job-ms, edge CPU9ms of which2ms reports, and generation10 report snapshot23ms. Reports from each local worker also pay CPU and control uplink; their initial128B messages fit1–2ms and do not steal payload slots. Each report size is128+8 times the number of actual waiting/running/start/completion ID occurrences. Quantization waste is separated from consumed CPU. No run has established these assertions.

## C2 hand-table correction requiring independent disposition

The frozen public prose says edge inputs ready6/7ms. Its other mandatory semantics imply **6/8ms**: the local job is usable4ms and immediately creates a32B delivery ACK on strict-priority uplink. During4–5ms that ACK takes0.032ms, leaving968B for job1. Remaining32B upload during5–6ms; forward serialization6–7ms and propagation7–8ms produce edge readiness8ms. This is a hand-table correction, not a changed model or omitted overhead. The source preserves the mandatory ACK, and its nested assertion explicitly requires6/8ms. Director has been notified; independent A/B/Designer must accept or resolve this discrepancy before launch.

The edge1 host interval[7,9) still blocks that job until9ms, so both edge CPU completions remain10ms. Simultaneous results use a single reverse fabric, giving usable13/14ms; local usable4ms yields holding31job-ms. The core39/31scalar expectations do not need retuning. Prospective C2 assertions also require zero host-stall consumption, bucket4ms throughout those stalls, no own-cap throttle, and local readiness2ms without an edge path. These are paper/source deductions, not target results.

## Shared physics implementation and source locations

`simulator/v5_kernel.py` uses exact Fraction units internally: milliseconds, decimal bytes and reference-work milliseconds, with zero arithmetic tolerance. Endpoints/propagation are rounded up to the configured boundary. `_boundary` finalizes previous-slot CPU/network service, delivers due messages, then generates arrivals/reports and resets buckets. `_serve_cpu` retains one nonpreemptive FCFS app/report record across cap/host stalls; no slot remainder starts another record. Actual CPU and app work agree by per-job conservation; reports charge physical CPU even when they occupy a larger grid slot. Own-cap counters use runnable and slot-start B=0 regardless of host. Cold fullQ initialization is explicit.

Four serializers have independent slot airtime budgets. Uplink control has strict priority; one selected eligible payload uses only leftover airtime, preserving partial bytes across pauses. ACK eligibility is received command ACK, never device-side receipt alone. Forward/reverse fabric and downlink are FIFO by time/type/stable message ID, with no multi-link intra-slot traversal. Local assignment waits for command reception and does not create a radio result-return path. Delivery ACK, command ACK and per-positive-payload-slot feedback each pay their32B on the specified direction. Feedback observation follows paid downlink delivery plus fixed processing delay.

Full input capacity is reserved at irrevocable grant. Input/result ownership transitions separately across device/gateway/edge. Edge input reservation is conservatively retained until the result reaches the gateway, avoiding disclosure of unreported edge completion through a reservation field; the fixture/main declared buffers are nonbinding. Gateway input reservation release follows completed edge handoff; its time is derivable from gateway-owned complete serialization and known propagation. No buffer/data is dropped. Assertions check finite byte capacities, nonnegative work/bytes, per-period bucket bounds, app work/CPU identity, unique app/message queue ownership and serialization conservation. These assertions are implementation checks, not an all-case proof.

## Observation/causality check

`observation()` builds an explicit positive allowlist and JSON-roundtrips it before the policy call. Online fields are gateway time, reviewed public_model, arrived descriptors with estimates, issued/acknowledged commands, delayed progress, paid delivered reports, conservative gateway reservations and gateway-owned forward/downlink queues. Global internal message/event IDs are deliberately absent from online queues: their allocation could leak private completion activity before a report arrives. Device receipt timestamps remain absent until their paid receipt ACK reaches the gateway. The policy never receives Kernel, private config, seed, actual work, residual work, phase, bucket, host state/path, unreleased metadata or retrospective holding labels.

Static indistinguishability table (no runtime twin was created):

|Evaluator-only difference|Same delivered history|Online projection/action consequence|
|---|---|---|
|Two different hidden quota phases before any distinguishing paid snapshot|Same arrived descriptors/commands/progress/reports and gateway queues|Same JSON observation, hence same deterministic scripted/causal policy action|
|Different unreleased mark or actual demand with identical arrived estimated descriptor|Same observation allowlist values|Actual/remaining work is absent; it cannot directly affect the action|
|Different stalled host with an old delivered report unchanged|Same timestamped report and gateway-owned facts|No fresh host/phase field; subsequent paid completions/reports may legitimately distinguish histories|

This is a source-level filtration argument conditional on equal allowed histories, not a second physical evaluation or a complete formal noninterference proof. Public_model content and later controller memory/data inputs require their own exact review.

## Physical-call accounting and completion

`Kernel.physical_entry_count` starts0 and increments to1 at the sole `run()` entry; a second run on the instance raises. `scripts/v5_entry.py:89` contains exactly one actual `kernel.run(policy)` call, outside all assertion loops. The finally block copies that instrumented count into top-level execution_contract, adds the config seed/policy SCRIPTED_HAND_TRACE/purpose correctness row only if entered, and records environment_reset_count0. There is no reset, branch-world replay, checkpoint, fitting, validation or additional simulation. Exceptions after evaluator entry remain one failed physical trace; initialization failures report0physical entries while the inherited outer runner still reserves/charges the attempted run as Director-defined. Evidence always has exactly one row, and nested assertions inspect only that trace's recorded result.

Holding integral counts every released live job, including unobserved descriptors and result transport. Full completion stops after arrival-window closure and all usable app results; periodic telemetry need not drain. Censoring publishes all-job restricted lower bound and unfinished per-job states, with no completed mean. Before arrival-window closure an incomplete workload is labeled separately. The kernel includes practical monotonic-wall snapshot-through-action validation/serialization timing and applies rounded delay while prior service continues; structural fixtures explicitly fix0ms. E1 fixed5ms and practical E2 will need exact future review before use. Process CPU is separately measured; runner owns wait4/affinity/RSS/disk/lock/deadline enforcement.

## Remaining boundaries and next review

This candidate is ready for static C1/C2 review only. There is no syntax/import/runtime/performance validation yet, and the C2prose correction remains a gate. Reviewers should inspect source before this report and include the Director's opt-in runner audit diff, immutable code snapshot and exact configs. Successful fixtures would validate only these two structural traces, not Linux fidelity, general simulator correctness, exactness or method quality.

The shared service/observation interface can support later E1/E2, but current entry intentionally rejects all non-correctness operations. The tagged stateless exogenous-draw helper is available; finite-law E1/main generators, Markov paths, mature baseline continuations/posteriors, causal exact certificate/solver, method routes and learned-artifact lineage are **not implemented or certified here**. No hidden seed is required to author their public-law sources. Future exact source/config gates must also review all finite-history/memory enforcement and practical timing details. No algorithm was invented on behalf of independent method authors. No source/config modification will follow this freeze unless Director requests a specific reviewed repair.
