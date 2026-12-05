# V6 correctness raw review — independent Reviewer A

**PASS for the six scoped correctness calls. The exact previously reviewed profile and two-episode PPO probe may now be released through Director's normal exact-hash/resource/budget gates.** This is runtime evidence for the reviewed driver fixtures, not runtime learning validation, scientific benefit, GO-CONFIRM or scale/submission approval.

## Evidence order and scope

Read the six raw directories results/v6/raw/V6_RESUME_CORRECTNESS_{PATH,STALL,CENSORED}_{LEGACY,STEPPER} first: physical results/traces, projections, helper/entry results, progress, configs, manifests, resource attestations and final records. Then read experiments/v6/REGISTRY.jsonl, the runtime source seal/configs and budget. No Root/peer analysis was read. Used standard-library JSON/hash/arithmetic inspection only: no project import/execution, simulation replay, test, package/server operation, source/raw/state/registry edit or sealed payload access. Only this new assigned report was written; previous reviews remain unchanged. Shared-filesystem independence is procedural, not OS isolation. Review/provider CPU is unmetered, not asserted zero.

## Projection comparison check

All six final records are SUCCEEDED with passed execution/counts_complete evidence. Each separate paid call enters exactly one physical world. All three LEGACY/STEPPER canonical projection files are **byte-identical**, including full traces, public observations/actions, normalized decisions, final private physical state and pending actions.

|Pair|Physical outcome/end ms|Holding job-ms / mean or restricted mean ms|Projection file-byte SHA256|
|---|---|---|---|
|PATH|COMPLETE /67|120 /40 complete mean|ed74ee7047f934049fae867f00ad6a15d7b199110e22f610326ea5416bcbfd60|
|STALL|COMPLETE /67|120 /40 complete mean|cc4f1549d15ee1a9383afdb6e991ae9cb05e4a623d10866b286032523b38c2dd|
|CENSORED|CENSORED /40|87 /29 restricted lower bound|d8eccd68f3ecc44590427c20b178cfe3a465a00cf42fa5932dcaecee55e337e1|

The helper's reported projection SHA hashes canonical JSON without the file's final newline: PATH b714e2f89b476aab67af9e10ca557b069485eef572884734c2bd1cc189223af2; STALL a177055a84967fa31f0fb6b31645208e2201c25053b06f6041a5ad120e032bf0; CENSORED dc44e14fe5ec639e4f6b411463e183bd56419bda1d03519be9d08150de7893fe. Independently recomputed both definitions; their differing hashes are not inconsistent evidence.

## Independent path timing check

PATH raw message13 records job1 descriptor enqueued10, serialized11, delivered12. The invocation at20 proposes and validates job1 destination0; late validation24, fixed stages4+1, actual commit/apply25. Message41 records its64-byte command enqueued25, serialized26, delivered27. Trace and job result agree on local_ready27 and CPU start27. Exactly ten local1 application CPU slots27..36 consume1 CPU-ms each at host1/speed0.5, executing work5. CPU completion and usable result occur37: flow37-10=27 and consumed CPU10. Its command ACK delivers29; delivery ACK serializes38 and delivers39. All paths are paid.

The report generated20 snapshots21 before the application starts; the report generated30 waits and snapshots38 after application completion. This confirms the earlier source-derived27/37/27 anchor rather than merely agreeing between implementations. The other PATH job flows are46 and47; total46+27+47=120.

## Reward and physical conservation check

For each result, all three required jobs are retained and per-job flow/restricted age sums equal holding. PATH/STALL STEPPER reward total is -40.00000000000001, agreeing with -120/3 up to ordinary floating conversion; CENSORED is exactly -29=-87/3. No successful-only denominator or zero terminal tail is used.

Independently inspected trace CPU/network capacities: each CPU slot consumes nonnegative service no greater than host availability/one slot; every network resource airtime lies in[0,1]. Worker trace service sums match usage counters, and job+report CPU decomposes that usage. Helper evidence also records work conservation, paid reports/ACKs, readiness and holding checks. All committed actions precede the final physical endpoint; no endpoint control is retroactively applied.

## Stall/outage check and its limit

STALL edge1 has12 host0 slots at times0..11, all consuming0 CPU while its report is queued/current. The uplink has10 zero-airtime outage slots5..14. First payload service is25. PATH and STALL therefore happen to have identical job outcomes, while their distinct traces/projections reflect the disturbance.

This fixture validates zero-host/report stalling and the zero-radio/control path. It does not demonstrate interruption of an already transmitting payload or an executing application: the declared disturbance precedes those jobs' active service. This is a scope limitation, not a failed assertion, and does not block the admitted bounded cost/learning probes or require redesign of the frozen fixture.

## Censoring check

At40, both implementations retain job0 unfinished at edge_input with age40 and2.9 CPU-ms consumed, and job2 unfinished at device_input with age20 and no CPU service. Job1 remains complete with flow27. Complete mean_flow_ms is null; restricted lower bound=(40+27+20)/3=29. STEPPER explicitly reports unfinished IDs[0,2], released flags, states and ages. It is truncated rather than terminated, and its censored reward remains a restricted prefix, not a claimed complete return. Intended physical CENSORED is compatible with correctness-helper success; no learning was performed on this prefix.

## Counters and registry check

Registry has30 append-only rows representing12 latest records:6 successful normal calls and6 completed parent-administration records. Independently checked fixed identity/reservation fields do not change between records; each latest target record equals its raw final_record.json. Target intervals are sequential, with no overlapping target launch. Registry byte SHA256 is3bb8b6c6cbbd980188cecac74eea96cd5cbca2bd7a31d7780ddcc285308f98ca, matching cached budget usage.

Each normal reserves/records1 ordinary and1 physical evaluation, no training/start/fit/gradient/checkpoint/evaluation/replay activity. Aggregate physical microticks are348; controller invocations36 and location heads18. Legacy has no step API calls. STEPPER has7/7/4 attempted=completed public steps for PATH/STALL/CENSORED, total18, and one reset each. Progress sequence numbers are contiguous; cumulative integer counters are monotone and match final contracts.

The pre-reviewed helper interface reports reset attempts, policy_call_attempts/successful_policy_calls and complete/truncated_episodes as0 while exposing successful resets, controller invocations and explicit physical status through its own counters/results. These zeros are not interpreted as absence of physical work or learning-episode completion; the helper exception was already source-reviewed. The PPO adapter has its separate complete/reset/attempt accounting and remains to be observed.

## Source, affinity and resource check

Independently rehashed every executed41-file source snapshot and current root source against99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0; all match. Each executed config's bytes/canonical hash match its reviewed runtime config and final registry identity. Each raw record's55 recorded artifact hashes, copied CPU receipt and child-attestation hash verify. Source/input/config end-audit flags are true; stderr files are empty.

All six attestations match their recorded child PID, requested/observed CPU affinity[0], RLIMIT_AS1073741824 bytes, RLIMIT_CPU60s, RLIMIT_FSIZE134217728 bytes and core0 before exec. Fresh Linux preflight records available memory near498GB and ample disk headroom; measured peak RSS is28,856,320–29,483,008 bytes. All child CPU/wall limits are respected. Six wait4 target CPU measurements sum **1.135725s**; measured parent runner CPU totals **0.757586126s**. Parent publication tails retain **16.776485191s** as conservative upper reservations, not measured CPU.

Budget now records6 ordinary/6 physical,0 training configurations/starts/episodes/interactions; measured total CPU66.569574524s and total charged/reserved CPU83.346059715s. No pending administration, active/unknown CPU/counter tail or blocking record remains. Original V6 deadline2026-12-07T12:53:05Z and reserve21600CPU s/48 ordinary/5 starts/250000 training interactions remain intact; legacy177 is not charged by these calls.

## Release decision and remaining validation

Covered claim: these exact six fixtures preserve legacy/stepper behavior, the independent path timing, all-job holding/reward/censor semantics, raw integrity and observed one-CPU resource enforcement. Remaining space: representative workload behavior, Torch runtime fit, genuine training, model movement and useful learned performance are not established. Technical/model defect: no blocking defect found in these scoped records; stall coverage and helper-counter scope are disclosed above. Resolving evidence: the existing paid raw records satisfy the declared pre-learning gate. Cheapest next validation: execute the already frozen profile and genuine two-episode PPO cost probe, once each, with actual accounting and no external evaluation. Current-stage decision: **PASS / RELEASE THESE TWO EXACT CONFIGS ONLY**, conditional on matching Director/A/B decisions and the runner's fresh exact-hash/budget/deadline/resource gates.

Unchanged source is99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0. Unchanged canonical config hashes independently rechecked:

- PROFILE: fba0384345815ff7df55c885a16dd4a1330347d9b3682b5b17cabf44fb55cf76 (one ordinary call,600CPU/600wall seconds,1GiB, frozen seen-seed fixed-clock cProfile).
- PPO probe: e829a956fce1bfec88f9f48a2c1c07c021a97a9d098ecd6f218160269487530e (one training configuration/start,2 episodes A/B,12000 aggregate interaction cap,300CPU/600wall seconds,2GiB).

Keep other configs and confirmation/publication closed. No novelty/theorem proof is required to train this standard baseline. The PPO probe must still demonstrate two complete/zero truncated episodes, real optimizer updates, finite nonzero parameter movement with actor/critic deltas inspected, complete counters and an evidence-only checkpoint before being called successful learning. A failure remains charged evidence, not a license for automatic replay. This reviewer performed no target run and makes no learned-performance claim.
