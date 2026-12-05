# V6 supervised data/fit preflight — independent Reviewer A

**PASS the exact MLP probe. Four final fits are SOURCE/DATA/CONFIG-READY, conditional on actual MLP probe success/cost evidence and fresh resource/accounting gates.** No supervised training success, predictor benefit, GO-CONFIRM or publication is claimed.

## Raw label and split check

Inspected all12raw dataset rows and physical committed decisions/per-job outcomes before fit configs. Independently verified all480labels (40per episode), source/config IDs and636recorded artifact hashes. Every row is selected=true, committed_same_route=true, mask-legal, its unique job's actual destination, and included in a physically committed validated action at that exact snapshot time. usable_completion_ms equals the same job's eventual usable result; label_remaining_ms=usable_ms-decision_ms, finite/nonnegative. Exactly one chosen-route row per job, no unchosen counterfactual rows. All480are complete; zero censored rows, excluded proposals or jobs without committed labels.

Public seeds/episode IDs/regimes/splits match8TRAIN+4accuracy manifests; all12seeds are distinct and development seeds remain disjoint. Each has24finite clipped public route features, boolean4route mask, nonnegative saved ZERO_FIT and the same schemae3c251290e150add7f8d6f07c78e8ffa5b8e4ce736c1800579da51c68e89b8c9. Actual source remains99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0. Each run has1ordinary/1physical and no training/gradient activity; aggregate6149ordinary public steps and61449microticks are recorded, distinct from training-step currency. All are COMPLETE/counts_complete with no dropped jobs or successful-only denominator.

## Coverage and censoring check

|Split/regime|Local0|Edge1|Edge2|Edge3|
|---|---:|---:|---:|---:|
|TRAIN A|54|8|3|15|
|TRAIN B|46|15|9|10|
|TRAIN C|45|15|7|13|
|TRAIN D|52|10|11|7|
|TRAIN total|197|48|30|45|
|Accuracy A|22|9|2|7|
|Accuracy B|25|4|2|9|
|Accuracy C|29|1|5|5|
|Accuracy D|28|3|4|5|
|Accuracy total|104|17|13|26|

All routes occur, but uneven coverage (including one C/edge1 accuracy row) cannot establish uniform conditional/counterfactual accuracy or robust route optimality. No censoring occurs in these records; this does not abolish selected-route behavior/contention dependence, deployment shift or future censoring risk. Retrospective labels remain trainer-only, never online information.

## TRAIN assembly check

Independently compared assembly bytes with the exact concatenation A1,A2,B1,B2,C1,C2,D1,D2, preserving every source row and order. All8input run/config/source/dataset hashes, episode/seed IDs and40row counts match raw records. The221988-byte/320row result contains TRAIN only; no accuracy/development record or normalization leakage. EWMA ordering is frozen episode concatenation, not a measured continuous deployment chronology.

- Dataset SHA256: **7c92875c4c9ce89530fac87651eb24c1a3ff227ed7014e156e4c74d5fb66c379**.
- assembly_manifest.json SHA256: **3d4681b0757654566e178138e9ecb31539fe17e5983f41b4ffe904b9191c787a**.
- assembly_cpu_receipt.json reports0.01736457process CPU seconds, explicitly excluding final receipt/SSH/provider scopes. Director must record it once in authoritative administration accounting after the active panel closes and before fit admission; it is not zero/free and must not be double counted.

## Exact fit-config and cost gate check

Read all5actual .json configs, compared to the previously reviewed .template.json files: only actual input hashes and corrected statistical-purpose text changed. Input paths point only to the verified TRAIN bytes and assembly manifest. Lowercase mlp/mean/ewma/ridge, shared source/INIT1 seed318598166326112495, no environment episodes/steps/ordinary units,1fit/start and<=1checkpoint remain correct. All are2GiB/128MiB file/GPU0; MLPprobe120CPU/180wall, finalMLP600CPU/900wall, stats120CPU/180wall. Runner's exact approval/resource/accounting gates remain authoritative.

MLP probe alone has4update/256TRAIN-row stopping limits and evidence-only output. Require actual positive gradient count (expected4here), finite loss/nonzero parameter delta, successful <=1e-4standardized-log export parity, valid checkpoint/probe status and measured CPU/RSS/limits before releasing full fits. No validation outcome or novelty proof is a prerequisite. Final MLP retains fixed32/16network/20epochs/last epoch; mean/EWMA/ridge use their frozen arithmetic/linear fits and can correctly have0gradient steps while still counting fitting starts. No optimizer/model selection or external evaluation is hidden.

Probe/finalMLP both training_configuration={model:"mlp"}, logicaldf1104714da65e0b47b22e7fbbaee9aa049d2057ab24b3de4b901d3f1ddaacf4;2starts/1configuration. Stats add3starts/configurations, yielding4supervised logical configs alongside PPOprobe/full=6total. The9start/110ordinary plan and21600CPU/48ordinary/5start/250000step confirmation reserve remain unchanged; no probe replay or extra configuration is implicit.

The actual files retain template_only=true and historical TEMPLATE_ONLY gate_status wording although input hashes are now real. These fields are informational to the reviewed runner; Director's exact canonical approvals authorize the pinned bytes. They do not grant launch authority themselves. Any cleanup of metadata changes exact hashes and requires recheck; do not silently alter after sealing.

## Six-field decision

Covered claim:320TRAIN chosen-route labels and held-out160accuracy rows are valid for the declared selected-route experiment; exact inputs/5fit configs match reviewed source. Remaining space: actual MLP optimizer/cost/export evidence, full-fit success, held-out accuracy and downstream value remain unvalidated. Technical/model defect: no blocker found; sparse coverage/endogeneity and retained metadata wording are disclosed above. Resolving evidence: raw join/split/hash/concatenation checks pass. Cheapest validation: execute the exact MLPprobe once; inspect its actual evidence, then release the4unchanged final fits only after cost/resource/accounting approval. Current decision: **APPROVE MLPprobe; CONDITIONAL-READY4final fits**, under matching Director/A/B decisions and fresh runner gates. No source/raw/state changes, project import/execution, tests, package/server work, model load or sealed-payload read performed; only this report is written. Native independence is procedural/shared filesystem and review/provider CPU remains unmetered.

## Exact five-config hashes

Paths are under configs/v6/runtime_pending/; canonical excludes only label. Only the first row is immediately admitted by this review; others require the actual-probe gate above. No input/source/config mutation without recheck.

|Filename|Byte SHA256|Canonical approval SHA256|
|---|---|---|
|V6_SUPERVISED_MLP_PROBE_INIT_1.json|15e8c3079302f1562f665be486179a5e4744f52a83ca09721c7f1ed049a301fc|05b21c0e501d754ac9662c5857d675fccd3c49d82c5121e5eeb35088d9d21d7c|
|V6_SUPERVISED_MEAN_FIT_INIT_1.json|673bc7ecc307c612b66fe0a3fb9f7ecdd3182c17bd02d4588db56187898a828d|e28a460b0ea31b2c13f0eb4f682c043eb5104493c0e57646758d9502f2c0ba17|
|V6_SUPERVISED_EWMA_FIT_INIT_1.json|8f564bb957150ffc5d8c9d8dc25b8b73a46850c2412aa55f8932a7ee3bdb61f0|5b03e5d4465d909eac7ccdbba9578cd4e40a22cbe387c6d86612d6e342c157ec|
|V6_SUPERVISED_RIDGE_FIT_INIT_1.json|b8afc8f43c7d0b740be4280ab0283972d62dd800df79328fc692a4caddacd149|4ace4405f0f6175be3990a48dda1d095fd848b62f630c3a747caa3e4bb96f1fa|
|V6_SUPERVISED_MLP_FIT_INIT_1.json|e515dfcc90202d281fd3e1000ccba88651cddb7bb811868822b63c45a282f704|763706ad2a818856f649f786c6c754339dee33e8a670c2223bde5f86d4e0aa6b|
