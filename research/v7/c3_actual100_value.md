# C3 actual cumulative100 — independent value and resource review

Decision: accept the narrowly described actual training completion. CONDITIONAL-ADMIT a same-chain continuation with a resource boundary at cumulative120, followed by a fresh cost check for cumulative200; HOLD all execution pending literal config/source/resource approval. Direct100→200 has a plausible mean forecast but insufficient conservative CPU margin for this review to prefer it under the14400s per-call ceiling. This is a resource decision, never an efficacy/futility stop. Logical240 remains the principal admitted D effectiveness endpoint when affordable. No convergence, deployment benefit, GO-CONFIRM or scale claim follows.

## Raw-first actual scope check

Read AGENTS.md, then the actual `V7_D_C3_TO100_SEED1` receipt/result/progress and closed-rollout manifest before reading the named scientific protocols. Receipt: SUCCEEDED, exit0, no timeout/error or unknown partial counter; target: PREFIX_COMPLETE, cumulative100, logical240. This call adds exactly88 episodes13–100 to clean C3 prefix12. Seed7308101, replica0, value unit1000ms, logical configuration346d46f39c03f7e16aa68f9d763e4bfb41cce8c837cfa4c9cba1c57ea4ae19dc and runtime full manifest538157a477bdf8f1a025b2e3d73578625ea07a7295f0de465518efc74461a081 match the declared chain. The target-spec top-level source hash is not substituted for that full runtime manifest identity.

The88 complete manifest entries have exactly ordinals13–100; every compressed-file SHA256 matches its manifest entry. Summed macro rows147088 equal the newly paid advances in receipt/result. No rollout payload was decoded or model artifact deserialized. The receipt records147088 new attempted/completed advances,17600 location actions,0 no-action advances,145061 upload proposals,0 CF and0 ordinary evaluations. Whole-target measured CPU11400.734441s; runner own partial CPU5.162551767s is separately scoped; wall11815.483651s; peak RSS712122368bytes (about679MiB). Whole-target CPU already includes descendants once and must not be added again via progress timings.

Prior clean12 receipt records20754 advances,1657.410871s target CPU and0.963798201s runner CPU. Thus this chain through100 has167842 advances and13058.145312s target CPU, plus separately6.126349968s measured runner CPU. These are chain costs, not the whole V7 ledger. The raw result cumulative BC updates remain60; the statically inspected resume branch restores actor, critic, optimizer and RNG states, while BC occurs only in the non-resume branch. No BC replay or new logical training configuration is supported by this evidence.

Actual100 checkpoint SHA256:4959dbefc94c5949fb2cd0de0e286c790dc30923753f6c388e3e6f77b63c23a8. Exported PPO actor SHA256:c81f23f8462a2e511ee8d5ec0bf1c3c045b5102d77f125db14f9805ac7aae27d. Hashing alone does not certify executable deployment compatibility. Training returns/J are stochastic on-policy training observations with updates and changing worlds; they are not greedy actor-only quality measurements, and cannot establish convergence or RL value.

## Stratified measured resource check

Pair each `episode_started` enrollment with its subsequent `episode_complete`. Difference consecutive cumulative `local_partial_cpu_seconds` and cumulative `public_advances`, with the advance baseline20754. The CPU clock starts inside training after initialization; its first interval includes resume work, and each completed interval includes collection, persistence, PPO and checkpoint work. It excludes some whole-target startup/export/tail work. These are measured partial intervals, not separate additional CPU charges.

| Application/rho | New episodes | Mean partial CPU s | Max observed partial CPU s | Mean advances | Max advances |
| --- | ---: | ---: | ---: | ---: | ---: |
| MN/.2 |15|27.698|30.780|492.067|535|
| MN/.6 |15|33.830|38.178|479.200|533|
| MN/.9 |15|35.287|42.997|485.200|584|
| GRAY/.2 |15|228.197|279.552|2892.867|3457|
| GRAY/.6 |14|231.067|266.845|2911.071|3291|
| GRAY/.9 |14|233.909|280.268|2935.214|3424|

Summed partial CPU11384.859114s leaves15.875327s relative to measured whole-target CPU. For planning below I add that residual once per future chunk, conservatively treating it as repeated overhead. Neither residual nor observed maxima are future upper bounds. The observed whole-target wall/CPU ratio is1.036379; future service availability is not guaranteed.

Static Enrollment.schedule uses cell order MN/.2,.6,.9,GRAY/.2,.6,.9, two reserved teacher worlds per cell then40 worlds/cell for replica0. No generator or project module was executed. Known counts and cell-weighted projections follow; stress uses each cell's observed maximum, not a confidence bound.

| Next chunk | Cell counts in that order | Mean forecast CPU s | Mean advances | Observed-max stress CPU s | Observed-max stress advances |
| --- | --- | ---: | ---: | ---: | ---: |
|100→120|3,3,3,3,4,4|2850.82|36433|3378.85|42187|
|120→200|14,14,13,13,13,13|10347.26|133514|12286.90|154780|
|100→200|17,17,16,16,17,17|13182.20|169947|15649.87|196967|
|200→240|6,6,7,7,7,7|5484.27|70398|6517.26|81700|

Direct200 leaves1217.80s (8.46% of14400s) mean CPU headroom; a20% cost inflation exceeds the cap, as does the observed-cell-max stress forecast. Its196967 stress advances also leave only3033 under draft200000. Mean/stress wall forecasts13661.76/16219.20s fit21600s under the historical ratio, but CPU is tighter. Therefore prefer120 as a resource fallback: mean2850.82s, stress3378.85s and42187stress advances are comfortably below the proposed per-call maxima; subsequent80-to200 stress12286.90s/154780advances also fits with materially more margin. Splitting costs an additional paid training start plus repeated setup, not an extra seed/config or scientific endpoint. Root must verify remaining starts before choosing it. A200000 step allocation is a ceiling, not a projected cost; a120 spec can use a smaller reviewed allocation if exact controls support it. No forecast licenses retry after failure.

The protected43200CPU/750000advances/180ordinary remain intact. Local budget metadata reads172800CPU/3madvances/600ordinary limits, ordinary used362, no active run IDs and hold=true with approvals empty; it is not a live-server certification. Root must reconcile actual100 once with pending administration, capacity reservations, archive/extraction and monitor reads. I neither update totals nor certify global affordability from this local snapshot. No voluntary180→150 reserve reallocation is assumed.

## Prospective cumulative100 curve evaluation check

CONDITIONAL-ADMIT the scientific purpose of the three fixed scheduled development attempts: MN/.6 seed783974200425960, MN/.9 seed960675681931159, GRAY/.9 seed8714264879169262, in that order, greedy actor-only FIXED_5MS at this exact100 actor. Public progress records from clean12 and this continuation contain100 training enrollments; metadata comparison establishes no overlap with these three validation seed identities. This is fixed public development validation; MN/.6 has prior development exposure, and repeated100/200/240 worlds are paired descriptive points, not untouched test/confirmation or independent replications.

Each proposed attempt ceiling5000new advances/1200targetCPU/1800wall permits at most15000advances/3600CPU/5400summed per-call wall and3ordinary for this stage; failures, timeouts and censoring consume attempts with no automatic replacement. These are prospective ceilings, not measured evaluation costs or proof of completion. Exact specs must bind actual actor/checkpoint hashes, clock, legal masks, causal public inputs and the shared full observation/features/inference/validation timing boundary; no critic/optimizer/logger in deployment. Fresh reliability/source/config/resource reviews and Director activation still hold. No config was supplied or approved by this report.

Report all200required-task mean flow, completion/censoring, actions and measured inclusive control cost per actual artifact/cell. No best-checkpoint selection, validation-driven reward/hyperparameter/world changes or efficacy early stop. Continue toward240 when resources and correctness permit even if100 is weak; attractive100 also cannot replace240. Missing240 remains INCONCLUSIVE for intended principal-stage effectiveness. Maintain mandatory mature/prior/own-BC comparisons and later ACTUAL physical reruns before net-benefit claims. Mature standard tools require no invented originality bar for these descriptive curves or continued training. No old Rollout/A1/enhanced-calendar rescue is implicated.

## Six-field independent conclusion

- Covered claim: actual same-chain100 completion and measured resource evidence; bounded prospective training-size development curve value.
- Remaining space: literal continuation/evaluation specs, fresh exact approvals/live reconciliation, actual greedy curves, principal240, fair comparator matrix, ACTUAL overhead and independent confirmation.
- Technical/model defect: none newly demonstrated in this read-only scope; direct200 is resource-fragile under14400CPU despite a plausible mean. One seed/public cells cannot establish stability or generalization.
- Resolving evidence: exact100 artifact seals plus approved configs and live resources; actual120 cost if fallback chosen, then reviewed remaining80; charged raw curve outcomes.
- Cheapest validation: prescribed three100 FIXED actor-only attempts; resource-only120 boundary before200 if pursuing continuation, with no efficacy decision at120.
- Current-stage decision: scoped actual completion accepted; CONDITIONAL-ADMIT resource120 fallback and prospective100 curve purpose, HOLD execution. No GO-CONFIRM/SCALE/submission or convergence claim.

## Review activity and accounting limitation

Only assigned report written. No NN/project import, forward, fit, evaluation, physics, solver, sealed payload, process control, source/raw/budget/state modification occurred. Static source and public JSON, compressed-file hashes and arithmetic only. Explicitly timed successful partial stdlib intervals include0.111055s resource/hash inspection,0.002548s projection/artifact hashing and0.002079s budget/metadata read; 0.001202s final100-training disjointness read. Their sum0.116884s is partial administration, excludes interpreter/import startup, shell/tool/provider work, source/protocol reading, untimed reads, report preparation/writing and final verification. It is never whole-session CPU or fabricated zero.
