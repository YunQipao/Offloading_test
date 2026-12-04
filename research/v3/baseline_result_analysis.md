# PRIVATE — V3 mature-baseline result analysis

Independent raw-first mechanism analysis, 2026-12-04. Assigned output only; no gate decision, new experiment, target import, simulator execution, test invocation, raw mutation, code mutation or public publication. C1–C4 are seen dimensionless synthetic diagnostics. No peer A1 material or future sealed confirmation evidence was accessed. The historical C1–C4 confirmation harness/raws were read because they are the frozen controls requested here.

## Scope and reading order

Read AGENTS, then actual archived mature harness/D0 source, actual config/result/events/final_record/code_manifest and registry; then research/v3/baseline_prereg.md; then archived old C1–C4 raw results/configurations and old confirmation/simple/rollout/reference source. Static JSON/hash/event arithmetic below never imports a target module or calls a model. Parent-relative evidence paths below are inside outputs/Offloading_TMC_Research.

Main result: QECT attains exact C3 prior18.5, matching frozen causal reference and improving frozen rollout20.5 by2 ticks. CAL gives23, improving old simple24 by1 but remaining2.5 behind rollout. Both new comparators give31 on C2, losing to old total-work30, rollout30.5 and reference28.5. C1 QECT ties22 while CAL regresses24; C4 both tie15. This closes the preregistered C3 rollout-necessity claim through QECT, without establishing universal superiority, new novelty, deployment efficiency or a new research gate.

## Check 1 — exact identity, completeness, resource enforcement and one executor

All eight results are COMPLETE, final records SUCCEEDED with returncode0, distinct cell/identity/run IDs, one unit each and seed0. Every archived raw_hashes entry, all source files against each archived code_manifest, canonical manifest digest, exact config-byte hash and label-excluded config gate hash were recomputed from bytes and agree. Exact config hashes match research/v3/baseline_approved_configs.json. All eight manifest digests equal84dfd935d15a3b7a8f283592dcd80a66791ef59ca22807320e50510ee21148a8; harness SHA256=a0798144648b86b22d300578076a651f3c0cd7fef9d927c28f8fa54af35969fc; immutable D0 SHA256=d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee. Final records attest root_source_hashes_unchanged=true. Source-manifest author packaging hashes are not confused with actual approved config-byte hashes.

EXPERIMENT_REGISTRY.jsonl contains STARTED, STARTED with PID, then SUCCEEDED for each ID, and each terminal record equals its final_record.json. These are lifecycle rows of eight executions, not24 separate units. There are no failed/repaired runs among these eight. This does not erase any historical failure or replace the director's cumulative ledger reconciliation.

The archived harness calls b.execute exactly once before exact expectation and asserts actual_evaluation_calls=1. Each raw has that value; expected_planner.physical_tick_transitions=0. Fresh online and exact-prior planners/caches are distinct. The scenario index is removed before either planner is built, and Planner rejects a model carrying it. Fixed-list forecasts and closed-loop expectation call hypothetical D0 transitions; they are metered prediction, not additional actual environments. Counters and source support this distinction; filesystem hashes and source review are not OS identity isolation.

Every run records a one-CPU affinity, RLIMIT_CPU=[60,60], RLIMIT_AS=[1073741824,1073741824], four BLAS/OpenMP thread variables1 and CUDA_VISIBLE_DEVICES empty; final limits also wall75s/GPU0. Runner source establishes own-child wait4 CPU/rusage, affinity and limits before child execution. Fresh preflight host/memory/disk evidence is present. All runs are far below caps, with no truncation or substituted answer.

|Case|Policy|Actual completed run ID|Physical ticks|Forecast+expectation states|Prediction/filter transitions|
|---|---|---|---:|---:|---:|
|C1-DENSE-1|CAL|20261204T034757-9d606452|19|343|398|
|C1-DENSE-1|QECT|20261204T034758-f7b2d42a|15|472|547|
|C2-DENSE-2|QECT|20261204T034759-37f5f003|23|1032|1121|
|C2-DENSE-2|CAL|20261204T034759-b808ebd0|23|450|507|
|C3-GAP-1|QECT|20261204T034800-d8d5c1e6|16|439|511|
|C3-GAP-1|CAL|20261204T034800-f9cd5981|18|272|316|
|C4-NOLOSS|QECT|20261204T034801-2101d988|12|206|218|
|C4-NOLOSS|CAL|20261204T034801-218ddda9|12|104|116|

Combined state counts equal online+exact forecast and fixed-policy expectation states; combined prediction transition counts equal all forecast/expectation/filter transitions. Maximum1032 states/1121 transitions is below150000/500000. These tiny diagnostics do not establish large-instance complexity behavior.

## Check 2 — event conservation, legality and physical timing

Read-only event arithmetic passes all eight: packet-event count=data_bytes=opportunities_used; recovery-event count=retransmission_bytes; six distinct receiver packets and six unique delivered bytes; all final receiver bits1 and all sender transport ACK statuses2. Lost initial packets equal sent minus successful unique receipts; no extra duplicate deliveries. Every actual decision belongs to the legal set reconstructed directly from its recorded public transport status and opportunity calendar; no idle when a legal packet exists. All four stages start/finish exactly once, durations equal configured CPU service, and nonpreemptive CPU intervals do not overlap. Final-stage finish events reproduce completion and sum_completion. Physical transition counts equal actual decision ticks0…horizon−1. All miss counts0 under report-only deadlines30.

CPU service is model busy ticks, not host CPU seconds. Idle before last physical completion equals last physical completion minus service; the separate two-tick app-feedback drain is excluded. Unused opportunity columns count calendar slots, not proof of preventable waste. Post-completion full-calendar slots cannot be called waste. Model control_bytes=0 omits feedback/control overhead; it is not evidence of physically free control.

|Case/policy|Sent/retry/unique bytes|CPU service|Last physical finish|Idle before finish|App drain|Unused opportunities before finish|Full-calendar unused|
|---|---:|---:|---:|---:|---:|---:|---:|
|C1-DENSE-1/CAL|7/1/6|12|17|5|2|10|13|
|C1-DENSE-1/QECT|7/1/6|12|13|1|2|6|13|
|C2-DENSE-2/QECT|8/2/6|15|21|6|2|12|12|
|C2-DENSE-2/CAL|8/2/6|15|21|6|2|12|12|
|C3-GAP-1/QECT|7/1/6|8|14|6|2|4|10|
|C3-GAP-1/CAL|7/1/6|8|16|8|2|6|10|
|C4-NOLOSS/QECT|6/0/6|9|10|1|2|4|14|
|C4-NOLOSS/CAL|6/0/6|9|10|1|2|4|14|

## Check 3 — exact prior branches and all four comparisons

Uniform prior has two branches for C1–C3 and one for C4. Each new raw includes all branch physical completion pairs, exact rational sum and per-workflow means. Recomputed branch averages agree exactly with all rational fields; selected branch pair agrees with the actual physical completion. Exact expectation uses the same causal closed-loop selector on public belief branches, not root minimum fixed-list forecast or a separately optimized hidden branch. No additional physical branch replay was performed. These finite deterministic expectations require no pseudo confidence interval, random-seed averaging or sampling uncertainty claim.

|Case/policy|Branch0 (A,B)|Branch1 (A,B)|E[A]|E[B]|Exact E[A+B]|
|---|---|---|---:|---:|---:|
|C1-DENSE-1/CAL|[7, 15]|[9, 17]|8|16|24|
|C1-DENSE-1/QECT|[9, 13]|[9, 13]|9|13|22|
|C2-DENSE-2/QECT|[10, 18]|[13, 21]|11.5|19.5|31|
|C2-DENSE-2/CAL|[10, 18]|[13, 21]|11.5|19.5|31|
|C3-GAP-1/QECT|[13, 5]|[14, 5]|13.5|5|18.5|
|C3-GAP-1/CAL|[13, 4]|[13, 16]|13|10|23|
|C4-NOLOSS/QECT|[10, 5]|—|10|5|15|
|C4-NOLOSS/CAL|[10, 5]|—|10|5|15|

All old endpoints below were read from the24 frozen raw records, without rerunning. CR=criticality_recovery; LBF=last_block_first; CPU=expected_remaining_cpu_srpt; WORK=expected_remaining_total_work. Rollout is frozen causal_two_step rev2/2. Reference is the causal belief-state optimal reference within D0, not a deployment oracle.

|Case|CR|LBF|CPU|WORK|Old best simple|Rollout|Reference|CAL|QECT|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|C1-DENSE-1|22|22|24|24|22|22|22|24|22|
|C2-DENSE-2|32|32|31|30|30|30.5|28.5|31|31|
|C3-GAP-1|24|24|24|24|24|20.5|18.5|23|18.5|
|C4-NOLOSS|20|20|15|15|15|15|15|15|15|

Signed deltas are new minus old; negative favors the new comparator. Every old simple is retained rather than selecting only a convenient contrast.

|Case/policy|ΔCR|ΔLBF|ΔCPU|ΔWORK|ΔRollout|ΔReference|
|---|---:|---:|---:|---:|---:|---:|
|C1-DENSE-1/CAL|+2|+2|+0|+0|+2|+2|
|C1-DENSE-1/QECT|+0|+0|-2|-2|+0|+0|
|C2-DENSE-2/QECT|-1|-1|+0|+1|+0.5|+2.5|
|C2-DENSE-2/CAL|-1|-1|+0|+1|+0.5|+2.5|
|C3-GAP-1/QECT|-5.5|-5.5|-5.5|-5.5|-2|+0|
|C3-GAP-1/CAL|-1|-1|-1|-1|+2.5|+4.5|
|C4-NOLOSS/QECT|-5|-5|+0|+0|+0|+0|
|C4-NOLOSS/CAL|-5|-5|+0|+0|+0|+0|

C3 preregistered quantities: G_CAL=4.5 and R_CAL=+2.5; G_QECT=0 and R_QECT=−2. The “either mature control has R≤0” withdrawal condition is met by QECT. CAL alone does not explain rollout's entire benefit. QECT ties reference in C1/C3/C4 and has2.5 residual in C2. Both CAL and QECT lose1 to C2's best simple and0.5 to rollout; no all-case dominance holds over the best old controls.

## Check 4 — C3 transmission/CPU alignment and ordinary mature lists

D0 has A input object packets0,1,2 then successor input3; B input4 then successor input5. All inputs exist at release0, so downstream upload is legal before predecessor execution. Single nonpreemptive CPU always chooses minimum ready stage ID. Loss applies to the initial send on known-risk tick0, retry succeeds after public loss declaration; tick4–6 has no opportunity. These conditions, known calendar/prior and posterior are common to all methods. They are not actual future loss information given to the selector.

Actual selected-loss-branch transmission sequences are:

|Policy|t0|t1|t2|t3|t7|t8|t9|Physical (A,B)|
|---|---|---|---|---|---|---|---|---|
|QECT|p0 lost|p4|p5|p1|retry p0|p2|p3|(14,5)|
|Reference|p0 lost|p4|p1|p5|retry p0|p2|p3|(14,5)|
|Rollout|p5 lost|p4|p0|p1|retry p5|p2|p3|(14,9)|
|CAL|p4 lost|p5|p0|p1|p2|p3|retry p4|(13,16)|
|Old WORK/CPU|p4 lost|p5|p0|p1|retry p4|p2|p3|(15,16)|
|Old CR/LBF|p0 lost|p1|p2|p3|retry p0|p4|p5|(13,16)|

QECT's B stage2 runs[2,4), then prefetched p5 lets stage3 run[4,5), completing B before the gap ends. A becomes ready9 and runs[9,10),[10,14). Reference swaps p1/p5 at ticks2/3 but yields those same CPU intervals and final completions; unique sequence identity is unnecessary. Rollout also starts B stage2[2,4), but sends p5 into the tick0 loss and can only retry at7. B stage3 therefore waits until8 and runs[8,9); A then runs[9,10),[10,14). On this branch QECT saves4 for B and leaves A14, explaining sum19 versus rollout23. Prior endpoints18.5 versus20.5 average both scenarios; the selected four-tick gain is not itself a four-tick prior gain.

CAL loses p4 at0, transmits its retry only9, and starts B stage2 only13 after A's stage0[8,9), stage1[9,13), then B[13,15),[15,16). Delaying that retry is legal ordinary priority: fresh A inputs outrank p4 in L0 after the public posterior evolves. Its loss-branch A13 improves on QECT14, but B16 versus5 loses the joint objective. CAL's no-loss branch(13,4) is good for B; its exact E[B]=10 and E[A]=13 produce23. Mere individual completion priority cannot be relabeled joint sum optimization.

This is covered by an ordinary finite list family with fixed queue ancestry and calendar/CPU prediction. At C3 root, QECT's exact fixed-list forecast scores are L0=24,L1=24,L2=18.5,L3=24, where L2=(0,4,1,5,2,3) is preregistered one-packet A/B round robin. Its forecast alone already reaches reference18.5. This is internal hypothetical prediction, not a separately measured fixed-L2 physical run. Actual QECT selects list IDs2,1,1,0 at ticks0–3 and then0 at7–9, attaining18.5 under its closed-loop switching rule. No per-action lookahead, rollout tail revision, hidden-branch optimized list or case-specific fitted prefix is required by this observed comparator.

The result supports a narrow mechanism statement: arranging available transmissions to feed ready CPU stages across opportunity gaps and delayed loss reports can matter for joint completion; mature queue-aware lists explain the exhibited advantage. It disproves necessity of the exhausted two-send rollout for the exhibited C3 effect. It does not prove a new algorithmic principle, hardware-specific causation, or that calendar knowledge/feedback delay/min-ID priority are individually necessary. The CPU-ID priority remains a confound, as do finite known prior, initial-send-only losses, always-successful retries, free app/control feedback and zero modeled decision delay. No rename/dense/feedback causal controls were run here.

## Check 5 — mandatory C2 negative and remaining scope

C2 both new methods select L0 at every sending decision. Initial p0,p1 are lost at0,1; p2,p3 send at2,3; declared losses permit retries at4,5; B inputs4,5 follow6,7. A first object becomes ready6, CPU stages run[6,9),[9,13), then B[13,17),[17,21). Selected physical completions(13,21) give34, versus their no-loss branch(10,18) sum28: exact prior31. Both use8 bytes/2 retries and CPU15; the gap is scheduling quality, not missing packet accounting. Old total-work's selected(12,20)/prior30 and reference selected(12,20)/prior28.5 show that same selected branch endpoints need not imply same prior rule; rollout selected(18,11)/prior30.5 is also better in prior despite a different tradeoff.

Therefore four lists plus receding switching is insufficient for universal causal optimality. This residual cannot resurrect rollout necessity for C3 or justify an exhausted rollout revision. It can remain a bounded scientific limitation of the exact finite family/objective; no new hypothesis admission, extra run, expansion or gate follows from this report.

## Check 6 — measured host resources and timing limitations

The authoritative charged CPU is runner child wait4/rusage including startup, imports and output work. Harness process timers start inside main and end before final output serialization; their smaller values have a different scope and must not replace child CPU. Wall values below are measured durations, not model ticks. Sum of individual run walls is not the whole queue/session elapsed time. RSS is per-run peak and cannot be summed as simultaneous memory.

|Case/policy|Charged child CPU s|Runner wall s|Peak RSS bytes|Harness process CPU s|First cold decision CPU s|Subsequent decisions CPU s / max s|Exact-prior CPU s|
|---|---:|---:|---:|---:|---:|---:|---:|
|C1-DENSE-1/CAL|0.095833|0.149258|22896640|0.007575380|0.000000000|0.003121857 / 0.003121857|0.003996058|
|C1-DENSE-1/QECT|0.099312|0.163603|22986752|0.010106046|0.001672083|0.000000000 / 0.000000000|0.007999146|
|C2-DENSE-2/QECT|0.112418|0.169900|23715840|0.019272653|0.002793428|0.004001754 / 0.004001754|0.011996992|
|C2-DENSE-2/CAL|0.100872|0.150116|22880256|0.008552647|0.000000000|0.004000397 / 0.004000397|0.004000069|
|C3-GAP-1/QECT|0.094740|0.150260|23265280|0.007611515|0.000000000|0.003207878 / 0.003207878|0.004000858|
|C3-GAP-1/CAL|0.090147|0.146740|22884352|0.006204762|0.000000000|0.001846782 / 0.001846782|0.003999289|
|C4-NOLOSS/QECT|0.089319|0.139314|23011328|0.002623777|0.000000000|0.002252973 / 0.002252973|0.000000000|
|C4-NOLOSS/CAL|0.086343|0.136114|22585344|0.003056912|0.000000000|0.000000000 / 0.000000000|0.002693325|

Eight completed units measured0.768984 child CPU seconds (=0.0002136067 CPU core hours), summed runner wall1.205305684s, maximum RSS23715840 bytes (~22.62MiB), raw payload2019242 bytes (runner disk scope excludes final_record and shared registry), GPU0. Harness CPU totals0.065003692s and harness wall totals0.086849837s. These are new-eight-run measurements, not a reset of historical units/CPU; director alone reconciles inherited140 units and any analysis/other costs. This report's local read-only analysis CPU was not benchmarked and is not claimed zero.

Cold-cache order is supported by source, but six of eight first-cold-decision fields read0.0, all online belief-filter CPU fields read0.0, and some forecast/prior CPU fields are0.0 despite nonzero transition/state counts. QECT C3, for example, first cold0 with four nonterminal root forecasts and230 online forecast transitions; C4 CAL total online selection0 despite46 forecast transitions and12 decisions. Those zeros cannot mean zero computational work. Source uses nested differences of time.process_time(); positive samples often cluster near4ms while other intervals are0. The archived evidence is consistent with coarse/quantized effective host accounting or measurement resolution, but has no saved clock_getres/get_clock_info/calibration proving the precise clock behavior. Do not claim measured zero cost, nanosecond effective accuracy, timer repair or repaired/repeated runs. Preserve the raw timing values as resolution-limited observations; measured whole-child CPU and deterministic work counters remain available. Nested timer categories overlap and do not form an additive CPU ledger. Old rollout/reference actual-decision times were warm after exact expectation; no fair cold speedup or deployment overhead comparison is justified.

## Claim classification — finding only, no new gate

- **Disproved on these seen diagnostics:** rollout is necessary to obtain C3's observed improvement over the four frozen simple controls; C3 necessarily leaves a gap that these exact mature comparators cannot close. QECT covers the full reference gap in exact prior. The claim that both mature controls fail to match rollout is false; CAL alone does fail.
- **Supported within D0:** joint queue/CPU/calendar-aware transmission ordering can outperform old simple priorities; a custom mature fixed-list forecast/switching comparator suffices for the demonstrated C3 effect. This is a mature-tech coverage result, not an official reproduction of HEFT/PEFT/SDTS or a literature novelty verdict.
- **Disproved as universal over C1–C4:** either new comparator dominates all old methods, or QECT is reference-optimal everywhere. C2 explicitly refutes both; CAL also loses C1 to best simple/rollout/reference.
- **Remaining, unresolved:** broader finite-family limitations, robustness to CPU-ID relabeling, dense calendars/other feedback timing, uncertain calendars/priors, realistic losses/feedback/decision cost and larger workloads. No sampling/generalization/deployment-frequency conclusion follows. None is an admitted new method or authorized experiment merely by being listed.
- **Not established:** new novelty, an independent confirmation result, theory for general optimality, zero-cost decision-making, real mobile-edge benefit, TMC readiness or GO-CONFIRM/GO-SCALE/GO-FULL-EVAL/GO-SUBMISSION. Retire C3 rollout-necessity expansion under the preregistered rule while preserving the scoped joint-input/CPU research question and its negative evidence. Gate authority remains with the director and independent reviews.

## Frozen control provenance

The following exact raw IDs provide all24 old values above (same D0 and scientific case payloads; different policy plus historical512MiB wrapper). They are reused only and were not rerun.

|Case|Policy|Raw ID|
|---|---|---|
|C1-DENSE-1|criticality_recovery|20261203T155657-0b34c141|
|C1-DENSE-1|last_block_first|20261203T155658-9ee183f0|
|C1-DENSE-1|expected_remaining_cpu_srpt|20261203T155657-e4f6a6a2|
|C1-DENSE-1|expected_remaining_total_work|20261203T155657-947086a8|
|C1-DENSE-1|causal_two_step|20261203T155656-93ef340e|
|C1-DENSE-1|causal_reference|20261203T155656-a35275cd|
|C2-DENSE-2|criticality_recovery|20261203T155659-f3a0c8e6|
|C2-DENSE-2|last_block_first|20261203T155700-0aa6d81a|
|C2-DENSE-2|expected_remaining_cpu_srpt|20261203T155659-cba5713a|
|C2-DENSE-2|expected_remaining_total_work|20261203T155700-48cc561f|
|C2-DENSE-2|causal_two_step|20261203T155659-62728f22|
|C2-DENSE-2|causal_reference|20261203T155658-352add5f|
|C3-GAP-1|criticality_recovery|20261203T155702-36835a44|
|C3-GAP-1|last_block_first|20261203T155703-6f1ce9a3|
|C3-GAP-1|expected_remaining_cpu_srpt|20261203T155702-994cfd29|
|C3-GAP-1|expected_remaining_total_work|20261203T155702-5a270b7d|
|C3-GAP-1|causal_two_step|20261203T155701-31c0dd29|
|C3-GAP-1|causal_reference|20261203T155701-35c35cec|
|C4-NOLOSS|criticality_recovery|20261203T155704-a59b65a9|
|C4-NOLOSS|last_block_first|20261203T155705-8a937ef3|
|C4-NOLOSS|expected_remaining_cpu_srpt|20261203T155704-a1cf7322|
|C4-NOLOSS|expected_remaining_total_work|20261203T155705-4919f4e3|
|C4-NOLOSS|causal_two_step|20261203T155704-c9050f3a|
|C4-NOLOSS|causal_reference|20261203T155703-07873d54|
