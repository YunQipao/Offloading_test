# V6 supervised runtime and exact evaluation review — Reviewer A

**PASS actual supervised probe/fits; APPROVE the exact31non-PPO evaluation configs below through Director's fresh runner gates.** This establishes actual fitting/runtime integrity, not held-out accuracy, downstream improvement, confirmation or submission readiness.

## Actual fitting evidence

Inspected the5raw run result/progress/manifest/checkpoint-byte/attestation records before eval configs and Designer report. Independently verified their artifact hashes, manifest canonical config identities, weight byte hashes, source/input/config snapshot integrity, contiguous monotone counters, finite losses and resource PID/affinity/limit attestations. All5are SUCCEEDED/counts_complete, each1training start/fit/checkpoint and0ordinary/physical/environment interactions/validation calls. No NumPy/Torch import, inference, model deserialization or test was performed; tensor/parity findings are source-traced JSON evidence, not an independent numerical recomputation.

|Fit|Actual rows / gradient steps / completed epochs|Parameter L2 / export parity|Wait4CPU / wall s / peakRSS bytes|
|---|---|---|---|
|MLP probe|256 /4 /1|0.11715365077189362 /3.7675727093677835e-8|4.489523 /8.749885736 /302952448|
|Final MLP|320 /100 /20|1.7355569003274094 /2.024629375263487e-7|3.912355 /6.239248913 /303165440|
|MEAN|320 /0 /0|Arithmetic fit; no neural epochs|0.262301 /0.519020552 /39325696|
|EWMA|320 /0 /0|Statistical fit; no neural epochs|0.211459 /0.319969547 /39452672|
|RIDGE|320 /0 /0|Linear fit; no neural epochs|0.216491 /0.531292447 /39596032|

Probe status is cost_probe_only, checkpoint222227d10fb1e2e54355c4e0464ca0be535613b4474460eb41ef7527ab0cdcb9; it remains forbidden for normal evaluation. The full MLP has6400sample presentations and100actual updates (320/64×20), finite standardized-log training loss1.114778256416321 at epoch1 to0.20463656187057494 at the fixed epoch20. Both export errors are below the frozen1e-4tolerance. Training loss reduction is not held-out accuracy or a model-selection criterion. All four final statuses are trained with empty run_limits,24feature dimensions and the frozen source settings, no validation/checkpoint selection. Statistical320row fits correctly have0gradient steps and0neural epochs rather than being falsely called20epoch runs.

Every final manifest pins TRAIN dataset7c92875c4c9ce89530fac87651eb24c1a3ff227ed7014e156e4c74d5fb66c379 and assembly3d4681b0757654566e178138e9ecb31539fe17e5983f41b4ffe904b9191c787a, with the previously reviewed320TRAIN-only rows/197,48,30,45route coverage and no accuracy/development fitting or normalization. Source+lock remains99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0. No unaffected636dataset-hash audit was repeated.

## Administrative refusal check

Preserved V6_MLP_COST_1 queue logs show a failed runner admission, not a second model child. Registry ADMIN-20261205T093110-ede620b6 is ADMINISTRATION_FAILED with recorded reason **EXECUTION_HELD: no heavy parent work admitted**,0scientific start/fit/physical/steps/reservations. Its measured parentCPU0.000249474s and conservative publication-tail upper2.905312258s remain visible. Queue STARTED PID227872 was that runner; it cannot be counted as model training. The actual probe is the single subsequent successful model start in queue2. The raw record supports the execution-hold reason; no alternative receipt-label cause is inferred.

## Exact31input and fairness check

Independently parsed all31configs before work/v6/learned_eval_design.md SHA256 **67c39c331c5329990e6d5b127d4f0b4fd4c3f2fd77d1651ae7e60f5c27764dcd**. Exact matrix:20offline=ZERO_FIT/MEAN/EWMA/RIDGE/MLP × A-D accuracy episodes;8MLP=INIT1 × A-D × DEV1/2;3stats=MEAN/EWMA/RIDGE × D/DEV1. All31run IDs are unique, units1each, source99f..., correct public seeds, training/checkpoint caps0,2GiB/128MiB/GPU0 and pending exact Director gates. Offline caps30CPU/60wall/0steps with singleton episode IDs; physical caps120CPU/180wall/6000steps, ACTUAL_WALL/60000ms/tracefalse. No extra cell, fitting, model choice or retuning is authorized.

All input bytes match actual hashes. ZERO_FIT has only the held-out episode dataset; other offline configs add final model manifest/weights. Physical configs use only the correct final model pair. Every model path is the named _FIT_INIT_1 artifact, never _PROBE_; status/model type/dimension/checkpoint/config/source/TRAIN dataset/assembly lineage agree. All4accuracy raw episode inputs match their public seeds/IDs, exclude fitting seeds, and are identical across scorers. Rechecked provenance fields against actual manifest and source bytes.

The frozen final weight SHAs are MEAN c386457addda6fb1907524a89bc15a769e62a8705f3b75d73ab01735a5309a98; EWMA69a50a1da680402991e5863784f2f0d09fc9b59da77934c1b538b9e8bac49062; RIDGE6788a2f890c28fd26b42955b2cfdb5b0817497c55625f31f9b3334ccf70bd167; MLPa1eb5d85ffbfb98c169e8d6070e47665ceffdb45fcae54d468ad6d9b58dd8480. Manifest byte hashes are themselves pinned in every applicable config and covered by the exact map below.

Inherited source preserves identical masks/full batch/virtual reservations/common radio and timed inference/late feasibility; frozen policies do not consume reward/labels online. Offline output is conditional completed behavior-chosen-route MAE/RMSE, with route/count/censor evidence and equal-episode summaries, not counterfactual route optimality or system benefit. Physical results must retain all-job flow, failures/censoring, startup/inference/controller overhead and exact matched mature controls. MLP has one training initialization/two worlds; stats only D/DEV1, so no broad statistical-dominance or initialization-stability claim. No eval output may select a new fit, checkpoint, seed or hyperparameter setting.

## Budget and six-field decision

These31are exactly20offline+11physical ordinary calls,0newtraining starts/configs. They fit the prospectively fixed110ordinary plan (67prior+31+12laterPPO), preserving48confirmation+2contingency under160. Offline episodes still cost20ordinary units despite no environment reset. Existing9start/6logical-config plan,24CPUh/GPU0/originalDec7UTC12:53:05deadline and21600CPU/48ordinary/5start/250000training-step reserve remain; current active PPO/queue/accounting must pass fresh shared-lock/resource checks before each launch. No confirmation, publication or PPO-eval artifact is approved here.

Covered claim: actual supervised learning/statistical fitting completed and31exact predeclared evals bind valid final artifacts. Remaining space: unseen accuracy, complete downstream costs/effects and useful contribution. Technical defect: no blocking defect; sparse selected-route coverage/endogeneity and narrow comparison scope remain. Resolving evidence: raw update/export/hash/lineage/config checks pass. Cheapest validation: run these31exact cells once and independently inspect raw metrics without refitting/selection. Current decision: **PASS exact31**, conditional on matching Director/A/B and ordinary fresh runner gates; novelty is no additional baseline-learning barrier.

Only this new report is written. No experiment, simulation/replay, source/raw/state/registry edit, model import/load, server action, eval outcome or sealed payload read occurred; native independence is procedural and review/provider CPU is unmetered.

## Exact31approval seal

Canonical map filename->{byte_sha256,canonical_sha256} SHA256 **4a287ba6f3482e6e6305a4a59e1351456c40d02eea991a7ff0993360a9fb47c9**. Filenames below are under configs/v6/runtime_pending/; canonical excludes only label. Any source/config/input change requires exact recheck.

|Filename|Canonical approval SHA256|
|---|---|
|V6_LEARNED_EWMA_INIT_1_V6_DEV_1_D.json|1f1f81ab8ee6af1423741b19febc5a12fbacaa6a3841bb61252109eab1a4a723|
|V6_LEARNED_MEAN_INIT_1_V6_DEV_1_D.json|b036245701810c119595f0a5b5c119600d60650e500b29f2a66d96e693caf11d|
|V6_LEARNED_MLP_INIT_1_V6_DEV_1_A.json|eeea1248f0b492cde20626543ff5028375a7572b0681de9cc68835373b762610|
|V6_LEARNED_MLP_INIT_1_V6_DEV_1_B.json|5e8ff36ea2d153019a4aee3e0691097ee0afe26d7ca3764a47ab3d146050bcab|
|V6_LEARNED_MLP_INIT_1_V6_DEV_1_C.json|3b0244f7701329f6db5f58d16e52fb2713c26d46ad4e9fa57be91c1d2d3ddc61|
|V6_LEARNED_MLP_INIT_1_V6_DEV_1_D.json|6feda853bab68bdc2c68365bb1266595879816b261449bbef572502535917a33|
|V6_LEARNED_MLP_INIT_1_V6_DEV_2_A.json|c60fc697d68413fe2db9716ec553a6b68913c639c4620e700f64bb5f3dd96b0c|
|V6_LEARNED_MLP_INIT_1_V6_DEV_2_B.json|38944137d5cce0f3f8ac5f61a8b6cd5396c5cc0736114c5e7c0814069739378b|
|V6_LEARNED_MLP_INIT_1_V6_DEV_2_C.json|d5b63da8cefe6a7054526b0295af8dccbf56aae543e5c0cdd32905e11f5a514d|
|V6_LEARNED_MLP_INIT_1_V6_DEV_2_D.json|41769626443f916dfcf43262f675921db03e73f71f41623718a1d4d76407f406|
|V6_LEARNED_RIDGE_INIT_1_V6_DEV_1_D.json|3283bcf0511a8209eb0d2059e1aa362922405ada94842faf2cd19428c77cf85c|
|V6_OFFLINE_EWMA_A_1.json|8af208018775aa25212f8757c28c806c4a5d895f89d7d7499a0e9b981c19299c|
|V6_OFFLINE_EWMA_B_1.json|620f4e6b7f4ef03f91fa1dd51e9fb42e0e65a89d918c2fa5c655db7d7d99de7d|
|V6_OFFLINE_EWMA_C_1.json|6f103d052d9912437eb7cf26f139f770ba31f7898fcfecc66546b0db674a9575|
|V6_OFFLINE_EWMA_D_1.json|554cfd1ca520698303aac9228abf833817e82d48927fe032697fbbb38d3d86c7|
|V6_OFFLINE_MEAN_A_1.json|7869d8b57f18d856b331d64f1dd0a570739270ae1139af26cf58843ee642fe50|
|V6_OFFLINE_MEAN_B_1.json|b9c89f28a4d174e9a6b1ecf48fc9729738d8237e76a4c69a0494c401d01b15bf|
|V6_OFFLINE_MEAN_C_1.json|56a0eb89377c7a500f0a3ac375b851d447a00fabecdc065b8246eab9f8fa1661|
|V6_OFFLINE_MEAN_D_1.json|245bedaf863d0ed012bfc749b5be5a5c87b03ca8026264385424cbbee6771a99|
|V6_OFFLINE_MLP_A_1.json|e3612ef06c64e4e5e3606773db74cfb6d92cec344edc8b2e9baa7e99b22af0eb|
|V6_OFFLINE_MLP_B_1.json|8b801c526cb9f26b50fa3e21140407a0160a446c3958778af9475af5e99ef64b|
|V6_OFFLINE_MLP_C_1.json|d2de940857e148c54fa39386ca11ac54055b8da3bbe41bdd7f74a191fd240c78|
|V6_OFFLINE_MLP_D_1.json|5f8864c56e25ce6cd832446b1252720d0ee49ded20f2bec71a26de6ae5d65b9b|
|V6_OFFLINE_RIDGE_A_1.json|63efb08c958d0a786a8c23228cfd6b2d397a3e7f6f02f035ddc1aafe9a2058b9|
|V6_OFFLINE_RIDGE_B_1.json|2ec0be801493836d6872706fa74338bdd23bba6df81803b20576bf30225e2cc1|
|V6_OFFLINE_RIDGE_C_1.json|762bd4d91e07aeb2c8f62e33cfb837d0448bb573bcdfbf415f6e9b3d158e48e7|
|V6_OFFLINE_RIDGE_D_1.json|8e656b0a813938a08cbfa01957228b03283b8f16d0e082d3021ec9f5c9098b7f|
|V6_OFFLINE_ZERO_FIT_A_1.json|27fab81525f5c5a0b76949b72f166a1f32a09f85baa66ed427a1ea6e15117ef6|
|V6_OFFLINE_ZERO_FIT_B_1.json|b4aee4d8bfa4f387199d95ab23104a7edeee12c4c11a9a189437a25f30f59147|
|V6_OFFLINE_ZERO_FIT_C_1.json|bea843db46d1fa0d6f45749daada2c1f992821ffd705431f0fdf0afe633a507f|
|V6_OFFLINE_ZERO_FIT_D_1.json|31c5c840c7a801b8df999149414522feb86ba0c58d7c8b226faa225431654c94|
