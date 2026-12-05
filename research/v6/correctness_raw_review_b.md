# V6 six-call correctness raw review B

Decision: PASS for this bounded correctness stage. Root may release the already sealed one-profile and genuine two-episode PPO training probe, with their original resource, accounting and deadline gates. No full-training, confirmation, scale, novelty or performance decision follows.

## Independence and evidence scope

Read the six actual raw directories `results/v6/raw/V6_RESUME_CORRECTNESS_{PATH,STALL,CENSORED}_{LEGACY,STEPPER}` first, including stored configs/manifests, physical results, projections, traces, progress, final records and child attestations. Then read the V6 registry and budget and checked current source/config hashes. No other person's analysis or sealed confirmation values was read. Standard-library read/hash/JSON/fraction arithmetic inspected existing evidence; no reviewed module import, experiment, replay, training, package operation or server access occurred. Only this new assigned report was written; older reports/source/config/raw/registry/budget remain untouched. Native contexts share permissions; this is procedural independence, not OS isolation.

## Paired projection check

Each pair's complete projection files are byte-identical. Digests below include the stored final newline; the helper's embedded canonical-wire digests exclude that newline, explaining the different values without an inconsistency.

| Fixture | Stored projection file SHA256, identical in both implementations | Canonical-wire SHA256, identical in both |
|---|---|---|
| PATH | ed74ee7047f934049fae867f00ad6a15d7b199110e22f610326ea5416bcbfd60 | b714e2f89b476aab67af9e10ca557b069485eef572884734c2bd1cc189223af2 |
| STALL | cc4f1549d15ee1a9383afdb6e991ae9cb05e4a623d10866b286032523b38c2dd | a177055a84967fa31f0fb6b31645208e2201c25053b06f6041a5ad120e032bf0 |
| CENSORED | d8eccd68f3ecc44590427c20b178cfe3a465a00cf42fa5932dcaecee55e337e1 | dc44e14fe5ec639e4f6b411463e183bd56419bda1d03519be9d08150de7893fe |

These projections cover exact rational physical state, actions, observation hashes, decisions, event traces and outcome evidence. They deliberately exclude real timing and implementation-specific accounting. All six outer records are SUCCEEDED/returncode0/counts_complete=true, with passed_execution=true. Intended CENSORED physics is correctly treated as a passed censoring diagnostic rather than a completed workload.

## Hand PATH timing check

Both raw traces show job1 released10, descriptor delivered12, proposed/validated local binding from invocation20, fixed first-stage4ms and late-stage1ms with apply25. STEPPER additionally records committed=true/committed_ms25. Command delivery and local_ready_ms are27; cpu_start_ms27; cpu_complete_ms and usable_ms37; flow_ms27; cpu_consumed_ms10; actual_work_ms5. At local speed0.5, ten consumed CPU milliseconds perform five work milliseconds, independently matching the hand derivation. The command ACK is delivered29 and delivery ACK39; local execution does not incorrectly wait for the gateway's ACK.

The two remote jobs also preserve readiness ordering: PATH job0 edge_ready/start29, CPU completion42, usable46; job2 edge_ready/start49, CPU completion63, usable67. Their flows46 and47 plus local27 sum120 job-ms.

## Reward, censoring and all-job accounting check

| Fixture | Physical status/end ms | Job flows ms | Holding job-ms | Complete mean / restricted lower bound ms | STEPPER attempts/completions | Internal ticks per implementation | STEPPER reward |
|---|---|---|---:|---|---|---:|---:|
| PATH | COMPLETE /67 | 46,27,47 |120|40 /40|7 /7|67|-40.00000000000001|
| STALL | COMPLETE /67 | 46,27,47 |120|40 /40|7 /7|67|-40.00000000000001|
| CENSORED | CENSORED /40 | 40,27,20 |87|null /29|4 /4|40|-29|

All three required jobs remain in every result. Independently summing their release-to-usable or release-to-cap flows reproduces holding. Completed rewards equal negative mean flow within ordinary float summation error; censored reward equals negative restricted holding/3 and is not reported as a complete return or imputed zero mean. In the censored projection job0 retains exact11/10 work, job2 retains6, and only job1 is complete; unfinished usable timestamps remain null. Exact rational conservation `actual_work = remaining + speed*consumed_CPU` holds for each job in each final projection.

Each raw trace has three paid command ACK deliveries and paid report snapshots:35 for each complete fixture,19 for censored. All observed CPU starts follow the appropriate local/edge ready timestamp. Recorded STEPPER commits are strictly before the episode endpoint; no endpoint action was retroactively applied. STALL explicitly records twelve host0 CPU slots with zero consumption and ten uplink-outage slots5..14 with zero airtime in both implementations.

Remaining validation space: these are small fixed-clock scripted regressions sharing inherited physics. The STALL outage occurs before the first application payload/CPU service, so this checks unavailable-service behavior, not recovery of an already active transfer/application under interruption. It is no evidence of representative workload prevalence, actual-wall practicality or learned-policy benefit. This limitation does not block the authorized bounded cost/training probe.

## Physical currency and durable evidence check

Each of six targets records exactly one normal evaluation, one physical evaluation, three location heads, zero branch replay/training start/training steps/fits/gradients/checkpoints/offline evaluations. LEGACY records zero reset/step API calls, with its internal ticks still recorded; each STEPPER records one reset and its7/7/4 actual step attempts/completions. The helper integration intentionally does not populate the general policy_call_attempts/complete_episodes/truncated_episodes aliases: those zeros do not mean zero callbacks or completed/censored physical worlds. Actual callback totals are the separate policy_invocations7/7/4 and physical statuses above. This reviewed correctness exception is not used to hide extra evaluations.

Progress sequence numbers are consecutive and all cumulative integer counters are monotonic. Final progress and final observed counters agree. Every stored raw hash independently matches its file; every executed snapshot source file independently matches its manifest; every canonical manifest is the sealed source identity `99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0`. Current source still matches those manifests. Every stored config byte hash and canonical approval hash matches its final record and the sealed runtime config. Registry final rows exactly equal the six raw final records. No input artifact or config snapshot mutation is indicated.

## Resource and budget check

All six PID-linked child attestations match their recorded hashes and read back requested affinity[0], RLIMIT_AS[1073741824,1073741824], RLIMIT_CPU[60,60], RLIMIT_FSIZE[134217728,134217728], RLIMIT_CORE[0,0] before exec/imports. Final records retain fresh Linux resource preflight, one logical CPU/GPU0,120-second wall limit and the parent hard CPU guard. Peak child RSS ranges28856320..29483008bytes; measured wall time is below0.334seconds per target. Targets used the approved project `.venv_v6/bin/python`, lock515c10bc... and CPU receipt3df1d61c....

Thread evidence has the appropriate scope: unchanged reviewed runner source sets numerical threading environment variables to1 before exec; this correctness import path is standard-library code and has no target process-spawning/thread-pool operation. The dependency receipt records CPU-only torch import/threads1. The actual hard one-CPU affinity is independently read back for every target. There is no per-target OS thread-count sample, so this report does not claim such a measurement or stronger OS isolation.

Registry SHA256 `3bb8b6c6cbbd980188cecac74eea96cd5cbca2bd7a31d7780ddcc285308f98ca` matches the cached budget hash. There are30 durable rows,12 latest attempts: six targets and six completed parent-administration records. Independent sums give target wait4CPU1.135725seconds and measured parentCPU0.757586126seconds, plus previous measured administration64.676263398seconds, totaling66.569574524 measured seconds. The separate16.776485191seconds parent publication-tail upper reservations yield83.346059715 total charged/reserved seconds; the tail is not called measured CPU and no7204 capacity remains double-counted. Budget ordinary/physical counts are6/6, microticks348, training configurations/starts/steps0, no active/blocking/unknown-tail or pending-administration records. Protected21600CPU seconds/48ordinary/5starts/250000steps and original Dec7 UTC12:53:05 deadline remain. Legacy history is not modified by this V6 evidence.

## Scoped release decision

Covered claim: these six exact fixtures passed driver equivalence, the independent27/37/27 hand anchor, all-job holding/reward/censoring and actual resource/accounting checks. No material blocking defect was found. Resolving evidence is now the actual bounded profile and two-episode PPO update probe; novelty is not a prerequisite for these standard CPU baselines.

Root may release ONLY the previously sealed configs `V6_PROFILE_LEGACY_MATURE_CALENDAR.json` (approval hash `fba0384345815ff7df55c885a16dd4a1330347d9b3682b5b17cabf44fb55cf76`, bytes `860a1cd240f7b451877e0780b1bcbc522629f2f32b37065772b3ecf4b8f99f22`) and `V6_PPO_PROBE_INIT_1.json` (approval hash `e829a956fce1bfec88f9f48a2c1c07c021a97a9d098ecd6f218160269487530e`, bytes `a5e4b2d64e0d3a845d736b1ad8e36753208cd8fce5470a24b99ca46c5b150568`) against the unchanged99f460... source identity. The latter remains exactly one training configuration/start, two public A/B episodes,12000attempts,300CPU/600wall seconds,2GiB and evidence-only checkpoint. Root must still set the exact scoped gate and pass fresh runner checks; this reviewer changes no gates. Preserve any failure and its costs. Subsequent full training, confirmation, scaling or performance claims require their own evidence and decisions.
