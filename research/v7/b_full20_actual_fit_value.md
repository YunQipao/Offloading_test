# V7 B full20 actual fits — independent raw-first value review

## Decision

**Actual formal offline fitting is evidenced for all three named models. CONDITIONAL GO-RESEARCH for separately gated fair FIXED+ACTUAL development evaluation; closed-loop value remains INCONCLUSIVE.** This report does not activate a candidate, release the Root hold, permit another fit/seed, or grant GO-CONFIRM/SCALE/SUBMISSION. Weak SIGNAL results are material evidence, but are not a reason to discard ACTUAL quality/cost tradeoff candidates before the separately approved fair comparisons. Do not infer deployed J from this fit.

The requested genuine training has occurred: Ridge and mature CELL each completed one linear solve; MLP seed31001 completed all100 epochs and600 optimizer updates. Its frozen artifact contains the selected **epoch1** parameters under the predeclared earliest-best grouped SIGNAL regret rule; the100th-epoch weights are not the selected artifact and no artifact is deployed by these jobs. Principal D240 is a separate completed training lineage; this B review does not rerun, certify or modify D.

## Raw-first evidence and boundary

Read applicable AGENTS.md, then the actual local receipts, called_fit_spec.json, runner_summary.json, artifact.json, result.json, coverage.json and every training_curve.jsonl record in results/v7/raw/V7_B_FULL20_{RIDGE_1,CELL_1,MLP_SEED31001}. Inspected the actual source archive550b9bf2473b151a56dadb3b0d33f5bc1bc3682a2e2248e0c384a01bf6e17256, specifically scripts/v7_b_fit.py and v7_b_fit_entry.py, before reading prior conclusions. Fit source bytes hash e5f86386be6289a0a454deb6c85481749bbfe2d9e4f51bbc7aa7845073cc2d62. Independently read all389 archived state JSON records and group specifications for descriptive coverage, with no physical archive inspection or replay. Only afterward read b_full20_fit_exact_value.md, b_full20_value.md, next_stage_protocol.md and relevant route_specific_novelty.md passages. Prior literature access is inherited PARTIAL, not a new full-text review/search.

All work used standard-library JSON/file/hash/arithmetic inspection. No project/NumPy/Torch import, model initialization/load/forward/predict, optimizer, simulator, test, target call, environment step or new counterfactual occurred. No sealed/reserved payload was read. Only this assigned report is written. Native contexts and ownership are procedural independence, not OS identity isolation. This review's own process/tool/provider CPU and RSS were not instrumented and remain **unmetered**, never zero; measured experiment CPU below is separate.

## Separately checked: successful execution and artifact identities

| Model | Target CPU seconds | Runner CPU seconds | Wall seconds | Peak RSS bytes | Paid work |
|---|---:|---:|---:|---:|---|
| Ridge |81.827025|1.366010419|82.904467|211636224|1 solve /1 start /1 config|
| CELL |80.120362|1.574908928|80.793174|217976832|1 solve /1 start /1 config|
| MLP31001 |105.057425|1.411653843|111.719373|342749184|100 epochs /600 updates /1 start /1 config|

All receipts SUCCEEDED/exit0, author and runner targets COMPLETE, coverage pass, model_available=true, deployment_allowed=false. Target sum267.004812s; runner sum4.352573190s are measured disjoint receipt scopes, not the entire administration/provider cost. RSS values are per-process peaks and must not be summed into an observed aggregate peak. The jobs created0ordinary/0CF/0environment or learning-related steps:1040 existing CF labels are reused, not newly generated. Three new starts/configs bring the supplied settled global context to11/18starts,5/6configs and368ordinary; Root's reconciled ledger remains authoritative.

Source identities must not be confused: outer receipt and artifact training_source_manifest identify actual runtime archive550b9bf2…; called_fit_spec.source_sha256 identifies dependency-map78ca3150…, not a contradictory training source. All three artifact byte SHA256 values independently equal their result's artifact_sha256. Dataset manifest hash is0ab40be50d0cc760cc05f6e4cc4b131e0cc22db9f6417e2b7e4879803ee9cf3e. Logical configurations remain Ridge2036c621…, CELLbd585d0d…, MLP1b09614f…; seed31001 is the sole actual MLP initialization. An allowlist containing31002/31003 is not launch permission.

## Separately checked: data isolation and support by group

Whole-parent12FIT/8SIGNAL split and seed disjointness are preserved. FIT-only normalization uses equal parent/state/action weights, signed-log85 continuous features with floor and unscaled bits; FIT-only support uses distinct parents. CELL uses six-field fixed effects, no feature normalization. FIT-only coefficients/gradients and graph construction exclude SIGNAL; MLP alone uses SIGNAL for epoch selection. This is actual code plus completion/artifact evidence, not merely held configuration intent. SIGNAL is consumed development evidence, never unused independent confirmation. No normalization/support/gradient transfer from SIGNAL is justified.

| Group/application/rho | Parents | States | Actions/CF | Pairs | Supported non-anchor / all non-anchor |
|---|---:|---:|---:|---:|---:|
| FIT MN/.2 |2|50|136|150|79/86|
| FIT MN/.6 |2|50|150|182|79/100|
| FIT MN/.9 |2|50|139|152|51/89|
| FIT Gray/.2 |2|48|112|112|64/64|
| FIT Gray/.6 |2|16|34|30|16/18|
| FIT Gray/.9 |2|12|28|28|10/16|
| SIGNAL MN/.2 |1|25|61|57|32/36|
| SIGNAL MN/.6 |2|50|151|180|80/101|
| SIGNAL MN/.9 |2|50|142|158|54/92|
| SIGNAL Gray/.2 |1|24|56|56|32/32|
| SIGNAL Gray/.6 |1|8|17|15|5/9|
| SIGNAL Gray/.9 |1|6|14|14|5/8|
| FIT total |12|226|599|654|299/373|
| SIGNAL total |8|163|441|480|208/278|

Total389states/1040actions/1134pairs are correlated observations in20parent worlds, not1134 independent samples. There are79FIT keys,41supported by>=3distinct FIT parents;12informative FIT parents and8SIGNAL parents with some supported non-anchor pass minimal gates3/2. This does not imply dense feature or continuous-state coverage. MN/.9 has only51/89FIT and54/92SIGNAL alternatives supported; Gray high-load samples are sparse. Repeated snapshots cannot repair independent-world support.Raw-action singleton counts are41FIT and20SIGNAL, while post-support anchor-only SIGNAL states are38 for Ridge/MLP and41 for CELL. Singleton versus masked fallback are distinct quantities.

## Separately checked: loss, ranking and paired realized regret

All regrets below are parent-equal means in model ms for the best eligible stored action under one original keyed future and fixed AVG_EFT/M0 continuation. The label cost is an all-required-job flow cost. It is **not global-optimal Q, a posterior expectation, a causal optimum, a deployed-policy J or a sum of achievable improvements across snapshots**. The chosen action and continuation induce different later states in deployment.

| Frozen model | SIGNAL regret | Exact masked ZERO regret | Difference (model−ZERO) | SIGNAL anchor gain | Parent-mean best-label accuracy |
|---|---:|---:|---:|---:|---:|
| Ridge |.089900|.063775|+.026125|−.024250|.740|
| CELL |.063425|.058975|+.004450|−.002375|.815|
| MLP epoch1 |.060550|.063775|−.003225|+.005100|.815|

CELL's lower raw regret cannot be directly credited over Ridge/MLP: its stricter eligible set changes the hindsight comparator and even its ZERO. Ridge/MLP have371eligible actions/38anchor-only states over163SIGNAL states; CELL365/41. CELL excluded6actions via component restrictions and recorded19unidentified-anchor states. CELL's actual rank64 equals expected79cells−15components; unregularized weighted minimum-norm solve passed,654FIT pairs,0within-cell pairs and0within-cell constant loss. Full numerical rank on identifiable contrasts does not identify offsets between disconnected components or establish predictive validity.

The logged curves supply actual MLP training batch loss, not a standardized final FIT MSE or heldout MSE. Ridge/CELL raw outputs do not log comparable residual MSE or FIT regret/ranking. I do not invent or recompute those using model inference. Likewise “best-labeled-action accuracy” is top-choice agreement (including ties), not a complete pairwise rank correlation. Gray04/05/06 are perfect/zero-regret for every model and ZERO in the stored eligible choices, so aggregate accuracy partly reflects nondiscriminating conditions. MN carries the observed errors and contrasts.

| SIGNAL parent (application/rho) | ZERO support-only regret | Ridge | CELL (different mask) | MLP epoch1 |
|---|---:|---:|---:|---:|
| 01 (MN/.2) |0.005400|0.034400|0.064200|0.005400|
| 02 (MN/.6) |0.149600|0.177600|0.123400|0.149600|
| 03 (MN/.9) |0.086800|0.195400|0.160000|0.112400|
| 04 (Gray/.2) |0.000000|0.000000|0.000000|0.000000|
| 05 (Gray/.6) |0.000000|0.000000|0.000000|0.000000|
| 06 (Gray/.9) |0.000000|0.000000|0.000000|0.000000|
| 07 (MN/.6) |0.160200|0.195600|0.075800|0.118800|
| 08 (MN/.9) |0.108200|0.116200|0.084000|0.098200|

MLP improves vs its ZERO only on SIGNAL07/08, worsens03, ties01/02/04/05/06; Ridge worsens five MN parents versus ZERO, ties the three Gray parents. CELL improves02/07/08 but worsens01/03 versus its own ZERO and ties Gray. These are descriptive paired parent contrasts, not significance tests; no resampling, confidence claim or selective removal is appropriate.

## Separately checked:100-epoch curve and early selection

| Epoch | Mean training batch loss | Cumulative updates | SIGNAL regret |
|---|---:|---:|---:|
|1|.234966204|6|.060550|
|2|.226263551|12|.064775|
|5|.202336150|30|.071475|
|10|.175439636|60|.075700|
|20|.139586696|120|.069250|
|50|.067547308|300|.083800|
|100|.029983700|600|.098825|

All100epoch records are present; best_epoch remains1. Selection checks strict improvement, hence later exact ties retain earliest epoch. The post-training export check explicitly reloads selected epoch parameters into the tensor model;32probe rows match pure-Python export to2.7755575615628914e−17 recorded maximum error. This is evidence of an actual internal execution check, not an independent forward rerun by this reviewer or a blanket loader certification. Downstream guards remain separately gated.

Loss falls strongly while SIGNAL regret degrades and fluctuates; this is consistent with fitting/selection mismatch and overfit to small correlated teacher-state data. The curve is nonmonotone (.0757 at10, .06925 at20), so neither a universal monotonic-overfitting law nor stationarity/generalization claim follows. Teacher-to-learner distribution shift and unseen futures remain unresolved. Selection over100looks also consumes the development set, and one seed cannot establish initialization robustness. No extra epochs, seed31002/31003, width/LR tuning, relabeling or SIGNAL-to-FIT transfer is authorized as a rescue.

## Value and novelty disposition

Inherited route_specific_novelty.md marks AggreVaTe primary preprint §2.1–2.5/Algorithm1/regression-ranking passages PARTIAL and SPO primary preprint §§1–3 PARTIAL. Those findings place continuation cost regression and prediction followed by finite optimization near established work. B's squared pair-residual fitting is not SPO+; AggreVaTe guarantees cannot be inherited for this fixed teacher dataset. Training Ridge/MLP/CELL genuinely is useful baseline work but not standalone tool/algorithm originality. Remaining incremental value concerns public-information correction for joint placement/resumable upload with stale reports and paid control, demonstrated only if quality/cost tradeoffs survive strong matched challengers.

| Requested field | Assessment |
|---|---|
| Covered claim | Actual bounded supervised fits and numerical/export checks completed; small offline ranking contrasts measured. Mature continuation-cost learning is established nearby. |
| Remaining space | Empirical correction value and inclusive online cost under matched causal information/actions/physical law, beyond mature CELL and exact ZERO/common policies. |
| Technical/model defect or limit | Sparse parent support, disconnected CELL offsets, one realized future, correlated teacher states, nominal bias, weak/nonuniform development benefit and MLP early selection. No new fatal fit-value defect established. |
| Resolving evidence | Independently bound actual artifacts and exact candidate guards, then frozen paired all-required-flow development evaluations with action/fallback and inclusive timing diagnostics. |
| Cheapest validation | Separately gated fair FIXED_5MS plus ACTUAL comparisons for the frozen artifacts; retain CELL and exact method-specific ZERO masks plus mandatory common/selector policies. No new labels/fits/search. |
| Current-stage decision | CONDITIONAL GO-RESEARCH for that evaluation direction; closed-loop INCONCLUSIVE, no activation or GO-CONFIRM/SCALE/SUBMISSION. |

FIXED answers equal-clock quality; ACTUAL must advance through inclusive observation, candidate construction, nominal scoring, features, support/normalization/inference and validation time. Small parameter counts and fit CPU cannot establish online speed. Cold load/offline label and training costs remain separately reported. Do not discard a potential ACTUAL tradeoff merely because FIXED/SIGNAL quality is weak, and do not claim benefit without measured total-flow evidence. Root master hold stays true until B actual validation/reconciliation and all separately requested exact source/runtime gates are satisfied; C's source audit is its own bounded experiment, not a physical-pipeline audit. No additional launch is implied here.

## Frozen provenance

This report is frozen on first completed write for downstream sealing. Evidence below identifies the inspected actual artifacts, not permission to mutate them.

| Run | Artifact SHA256 |
|---|---|
|V7_B_FULL20_RIDGE_1|1b9e8dcf85d543b351805b6f58692f03c308ab7e3f44e7a9c0e73c46110555c3|
|V7_B_FULL20_CELL_1|f09e1bc07492bf8e7a4d24ccad5ba4fa0c36e7b8b238fba5320c8b2125942203|
|V7_B_FULL20_MLP_SEED31001|94a969e3bbd6c8ef16db1bf65179f07fcb090680a029f282bbbdadf4456f55f3|

No source, raw data, config, budget, state, ledger or prior review was changed. All review overhead outside the receipt scopes remains unmetered.
