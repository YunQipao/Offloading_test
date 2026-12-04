# Independent Reviewer A — frozen C1/C2 source gate

PRIVATE. Sealed 2026-12-04. **GO for exactly the two registered C1/C2 correctness cells below, at one charged unit each.** This is a static source/config gate; no target has been run by this reviewer and no runtime assertion is represented as passed. Director must still satisfy the independent second review, exact approval, current Linux resource preflight and durable reservation before launch. This report grants no E1/E2, solver, fit, probe, method-performance, confirmation, scale, submission or publication approval.

## Independence and reading boundary

I inspected actual `simulator/v5_kernel.py`, `scripts/v5_entry.py` and the two fixture configs before consulting normative analyses. I then read project AGENTS/STATE, the final model contract, public Designer preregistration/correctness specification, the actual runner and its diff, accounting source, and the separate prospective model-claim document. I did not read any other Reviewer report or Engineer report. No sealed_confirmation, reserved_confirmation or sealed_exploration payload was opened. File-listing receipts are not payload access. No target import, execution, compile, test, replay, model query, training, solver, server, package installation, source edit or push occurred. Metadata-only SHA256/JSON canonicalization is the only executable calculation used; source inspection and hand arithmetic supply this verdict. Tool/editor/provider CPU is unmetered, not measured zero. Native context independence is procedural; shared filesystem permissions are not OS identity isolation.

Inherited scope remains 151/200 charged,49 remaining,>=16 confirmation reserve,GPU0,original deadline 2026-12-06T13:07:16Z. Two calls would leave153 charged/47 remaining without touching the reserve. This arithmetic is prospective, not a ledger update.

## Frozen identities

SHA256 throughout. Canonical identities use the runner's `json.dumps(sort_keys=True,separators=(',',':'))` encoding. I independently recomputed the full18-file manifest and canonical config keys by reading bytes only; these match the Director's separately supplied receipt.

|Artifact|SHA256|
|---|---|
|Full18-file canonical code manifest|`3d3efbcad9a7e415f29148e7400b13b6da56b96ffdfbbedb4206ebd0d9d51a7c`|
|simulator/v5_kernel.py|`1ab897f66edf90bb65860f2de17f3c6f434583a9fd845a527d13c9adcb39ff79`|
|scripts/v5_entry.py|`0f73c03f180a7d8cfecfd3cde9ced445b5678dfe859108d2522b4144444d3664`|
|simulator/__init__.py|`d4b555e0ec297c500d3946f9b7da35ed24c785cef761f636c79b89cea3bc0a82`|
|scripts/run_experiment.py|`322d68d74c4667ba160d70d0776fd99860e74c5ba8a45269b9b781e24dd794d0`|
|scripts/budget_accounting.py|`ffdfc784932a8069748396b4b014903485b221b63d4ec3b845030ec9b39f7b23`|
|source_manifest_proposal.json raw bytes|`8c28d075a82f3f42f5c64fdbad504fb9d9de693719ab5ed04ccc4df779f08471`|
|research/v5/model_contract.md|`3e5857aebb934ae67fe9aab3eebabc2a5fabb431ad840b81a2b67f5b13ecdc9e`|
|designer_public/preregistration.md|`46322fc5fd2791941ae8cf8c66784713a4f86edba7d8c0a00f1e280f240bcce9`|
|designer_public/stage_config_proposals/correctness.json|`7c5af44889d9a11461240a00d5b10642d4b81c0e44e47e6f40fd227b48dcf6a7`|
|research/v5/model_claim_prereg.md|`2d27f03fae13d86bc2477fe88301459dafb20b112e9146a9f2174361bc7445fb`|

|Cell|Registered seed|Config byte SHA256|Canonical config excluding label|
|---|---:|---|---|
|configs/v5_correctness/C1.json|5514928345821699786|`3d9b9ef18214121a7012c0f8bd166ae6f7a5661df2f28ec3a43ae47aec9d8a30`|`1b58120cec96706ec923cd9305c1f72e7924e142e4e2c153f21a5dff9e87a1da`|
|configs/v5_correctness/C2.json|1297934912687296509|`f93d9a23259c88951edbb96397662687e2a5d9549f641bdabab8656a1ce0922c`|`5188b7f0f6d0aa8fc2af1569f98d8a30479c82cd018805fd3d63fa4f1f78343e`|

The proposal manifest's three entry/import hashes and both config byte hashes match actual bytes. The runner additionally snapshots/approves its full manifest, which includes historical files but does not execute those files through this entry. Entry output hashes the runner-written sorted config copy; that byte hash need not equal the original pretty-printed config byte hash. Canonical config approval and the preserved parsed config bind their shared content.

Full manifest members beyond the five source/accounting rows above:

```text
baselines/__init__.py 513327d75370bf281ec96525261a422502f514c5fda8684eca7716f83ce323f1
baselines/simple.py 352ebd3ff9ccef2e28c1efb125411b842616b163fee26ad8ffd3395c36489e63
prototypes/a_e2.py 49306ff48939194ba6680f20521a5d9e039f5da0f27f0e5d330f7fee12b1abbb
prototypes/recovery_b_confirmation.py fc12d68b17635e219dfa20e4141de8e9e8f9ce8247d643f0691c423376463038
prototypes/recovery_b_rev2.py d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee
prototypes/recovery_b_rev2_baselines.py 4e069a493c49be92bcdb8ead55615ff6c901edcd67099ef83573cd980f4138d8
prototypes/recovery_e1.py 22ea4209c095b857372acc21c05f3d8d745d52893fb7673236fd4035f5110a52
prototypes/v3_exact_quotient.py 490133a2d524a88cd333536544fba9b267457e4f38ecf330e5d0f3d9e0cbea1f
prototypes/v3_mature_baselines.py a0798144648b86b22d300578076a651f3c0cd7fef9d927c28f8fa54af35969fc
simulator/run.py d6378af1ac35fbb5bc8ddecbd03bf22f14349c104047f652ab8fe070abeda81a
tests/check_correctness.py 9f462ac2108a61c37280ef7bec430f10b6210816418a14e56ed5c577b645c5a6
tests/cpu_tick_reference.py d49e55ccf4a106d23f19e051d1054400d6d3a0349dbdffddcae43463ce42e894
tests/infra_probe.py f1d2dde86407141efdd96bd7fb8d9e693c136d83dc658641030e43ab61a651e3
```

## Physical source and causal interface check

The boundary order matches the fixture contract: finalize preceding CPU/serialization; deliver due events including zero-radio-propagation messages; release jobs/reports and reset buckets; invoke/apply the controller; serve the next slot. A message reaching the next server at a boundary cannot receive the previous slot's service. CPU completion at10 precedes the period10 reset. Message ordering is timestamp/type rank/unique deterministic message ID; CPU ties use timestamp/app-before-report/stable record ID.

Each CPU worker keeps its current nonpreemptive record across stalls. Available ideal-edge CPU is `min(host*delta,bucket)`, deducted only by actual consumed service, with work progress speed times job CPU. Reports use the same worker/bucket and contribute to usage. The unused tail of a finishing record's slot cannot execute another record. Buckets reset, do not accumulate, and are maximum allowances; host0 with positive bucket consumes0 and adds no own-cap throttle. The cap assertions check current and completed periods. These facts do not imply minimum supply or Linux fidelity.

Network serialization uses one shared server per declared direction. Fractional byte/rate airtime is deducted before payload receives residual uplink airtime. Commands, descriptors, local reports, receipt ACKs, delivery ACKs and progress feedback cost their actual configured bytes; reports cost128+8 per actually included ID. Upload completes before forward input enqueue; full edge input arrives before CPU enqueue; edge completion requires reverse serialization/propagation and downlink before usable credit. Local completion is usable at its CPU boundary and creates its own paid uplink ACK without a fabricated edge result path. Input/result ownership and conservative gateway/edge reservations change once on completed handoffs. Buffer assertions and unique queued/running application IDs protect these small fixtures.

Observation constructs a positive allowlist and JSON deep copy: delivered descriptors, ACK-derived command receipt, delayed progress, delivered timestamped reports, gateway queues/reservations and public fixture metadata. Actual work, buckets, phase, host intervals, seed and future paths are absent. The scripted policy owns only its frozen timeline and last payload choice; it has no Kernel reference. Hidden phase0 and host intervals are structural evaluator facts, not policy state. `_eligible` requires a delivered command-receipt ACK, and assignment is descriptor-known/unbound and irrevocable. A report generation time is not its snapshot/delivery time; clearing reported starts/completions does not reset cumulative usage/throttle.

For these fixed positive-rate configs, byte/work/cap/airtime closure follows directly from the update paths and hand schedules. The runtime invariant set is useful but not a comprehensive proof of every proposed model invariant: e.g. served<=created is weaker than a general per-message ownership theorem. The nested grant-ACK assertion checks a coarse>=3ms condition; the source eligibility guard establishes the stronger per-job causal rule. Neither gap blocks these two traced fixtures. Future variable-rate, zero-rate, hidden-state twin, censoring, dynamic-arrival, general buffer or complete E1 exactness validation needs its own reviewed scope/cost; these two calls cannot certify it.

## Independent hand tables and prospective correction

All times below are hand-derived predictions. Delta1ms, rates1000B/ms, fabric propagation1ms and radio propagation0ms apply in both fixtures. Descriptors serialize[0,1), local reports[1,2), grants[1,2), and command ACKs[2,3); the scripted first payload becomes eligible at3. Equal fixed decision latency0 is an explicitly labeled structural control; actual invocation wall/CPU is still recorded and eventual process CPU metered. It is not new-method or practical overhead-inclusive performance.

**C1:** payloads serialize[3,4),[4,5); gateway ready4/5, forward serialization[4,5),[5,6), edge ready6/7. Initial report CPU[0,1) leaves2 of Q3. Job0 runs[6,8),stalls[8,10),runs[10,11); job1 runs[11,13),stalls[13,20),runs[20,22). Report generated10 waits behind job1, runs[22,23),snapshots23 and transports afterward. Per completed period CPU is3; edge paid CPU through the fixture is job7+report2=9. Results are usable14/25. Holding is2*14+1*(25-14)=39job-ms, mean19.5ms; report20 may remain queued when required jobs complete.

**C2 correction independently confirmed:** local job receives command2, runs[2,4), becomes usable4 and enqueues a32B delivery ACK. Uplink[4,5) first spends0.032ms on that ACK; second payload gets968B, then its remaining32B uses[5,6). Thus gateway complete-input times are4/6, forward serialization[4,5),[6,7), and edge readiness is **6/8ms**, not the public hand text's6/7. First payload remains[3,4). Paid progress feedback does not add an uncharged upload-readiness shortcut.

Edge0 host stall[6,9),edge1[7,9) retain bucket4 after their initial reports. Job0 remains running across[6,9); job1 becomes ready8 and stalls[8,9). Both execute[9,10),complete10,then buckets reset. Simultaneous results share reverse serialization[10,11),[11,12),propagate to12/13,downlink[12,13),[13,14),usable13/14. Own throttle stays0. Local usable4 is unchanged. Holding3*4+2*(13-4)+1*(14-13)=31job-ms, mean31/3ms.

This report accepts the prospective C2 hand-table correction already disclosed in the frozen source-manifest proposal and enforced by entry assertion `edge_ready_6_8_with_local_ack`. Director should preserve this explicit correction in the launch receipt/append-only erratum alongside the older public hand text, rather than silently treating6/7 as correct. No code/config or scalar-outcome retuning is required. The correction is before target evidence and does not justify opening any held-out payload.

## Call counter, failure charge and runner/resource audit

`v5_entry.py:89` is the sole `Kernel.run` call. One Kernel is constructed; no clones,replays,resets,branches,solver or comparator are invoked. `Kernel.run:501–504` guards repeat entry and records1 before the simulation loop. The entry emits exactly one evidence object, with all fixture assertions nested in it. Assertion checking reads that recorded trace and performs no simulation. Its finally block reads the actual entry flag and appends exactly one seed/policy/purpose call if entered. A constructor/pre-entry failure may produce count0; a simulation/assertion failure after entry retains count1. Early config/output failures may omit result; the outer reserved attempt remains charged.

The new runner diff is opt-in only for `accounting_contract=v5-physical-v1`; it does not rewrite historical records. It validates integer count=list length, rejects successful count0, requires zero environment resets, and checks each call's exact config seed and nonempty policy/purpose. Honest count>reservation raises the recorded charge to actual count and blocks following launches via BUDGET_CONTRACT_FAILED. Malformed/missing successful evidence is INVALID_EVIDENCE and blocks. Failed count0 keeps the original one-unit reservation, as does missing/failed output. Existing correctness evidence extraction separately charges excessive evidence rows. Accounting sums latest attempted budget units, including failures; no evidence assertion is billed as a separate physical trace.

The runner retains current hold/config/full-code-manifest/deadline/CPU-budget/duplicate checks, exclusive registry lock, refusal of unresolved STARTED/unknown-CPU records, fresh Linux memory/disk/affinity preflight, source snapshot rehash, durable fsynced STARTED before launch, one-CPU affinity,1GiB address-space and600s CPU/wall ceilings for these configs, file/core limits, thread controls,GPU hidden, wait4 child CPU/RSS, exact-process-group timeout kill, preserved stdout/stderr/raw hashes and append-only final registry record. This is source evidence of enforcement paths, not a fresh host enforcement measurement. This source-only role cannot launch or self-certify resource availability. The runner is expressly not a hostile-code sandbox, and counters remain trusted instrumentation of this reviewed single-process source. I found no resource/accounting/source/config mismatch blocking these exact two cells.

## Six-field C1/C2 gate seal

1. Covered claim: frozen entry/kernel and exact C1/C2 configs are suitable for two controlled correctness traces and one evidence row/unit each.
2. Remaining space: runtime outcome, fresh resource proof, broader environment fidelity, E1 exactness and all performance/method claims remain outside this gate.
3. Technical/model defect: no blocking source defect identified for these two fixtures; older C2 readiness text needs the explicitly preserved prospective6/8 correction above.
4. Resolving evidence: actual source/control flow, independently rehashed identities and independently derived39/31 holding tables support this source verdict; runtime evidence is still absent.
5. Cheapest validation: exactly one registered C1 and one registered C2 through the reviewed outer runner after Director/two-review/resource release; retain failures and compare each nested assertion/raw trace without rerunning for free.
6. Current-stage decision: **GO — C1/C2 source gate only.** No further cells or revisions implied.

## Separate paper check — prospective question/model claim

**GO as a reasonable prospective question and conditional validation criterion; no novelty, algorithm, TMC-readiness or launch award.** The exact document hash is listed above. This judgment is independent of the narrow C1/C2 source decision.

The question is meaningful under its imposed maximum-allowance contract: route and upload choices can move another required job's arrival to a nonpreemptive capped worker and alter shared-result waiting. A mature joint calendar is a legitimate frozen study instrument. A coupled model contribution must establish a consequential distinction from actual nearest problem models; familiar individual components neither establish nor refute that distinction. The document expressly keeps that independent prior-work requirement, maximum-cap/causal information constraints, matched strong separate/predictive alternatives and paid costs.

Its criterion is prospectively assessable: trace the cross-job causal chain; require the prespecified MATURE_CALENDAR, not a post-result best method, to beat matched STRONG_SEPARATE by>1ms/job on both uncensored E2 streams; reject information/action/work/cost/comparator advantages; report predictive alternatives and unfavorable boundaries. The1ms threshold is a resolution-based net-effect floor, not a universal importance guarantee. Two synthetic streams provide initial conditional evidence only; this plan correctly disclaims statistical/population/deployment inference. Factor-boundary evidence and nearest-model distinction must survive independent review before any broader model claim.

The stricter Designer distinct-METHOD criterion remains intact: any new method must beat all three mandatory strong controls on both streams with paid cost and other scientific checks. Calendar cannot earn a renamed method contribution by beating itself. A calendar/predictor tie can inform the model question but cannot be reported as superiority over that predictor. Mixed/censored/below-resolution evidence or prior-model coverage is preserved as scoped INCONCLUSIVE/NO-GO, with no case tuning, automatic supplemental round or reserve release.

Remaining paper risk is substantive rather than a C1/C2 code blocker: fixed-cap applicability, nearest-work distinction, representative evidence, causal exact reference and practical calendar/comparator freeze remain unestablished. Confirmation requires fresh raw-evidence reviews and a question-specific frozen plan before opening any conditions; an unsuitable existing reservation must remain preserved unused. I requested no new experiment or source amendment through this paper check.
