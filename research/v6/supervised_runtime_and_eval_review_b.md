# V6 supervised runtime and exact evaluation review B

Decision: PASS for the actual probe/four fits; PASS / EXACT STATIC SEAL for the 31 evaluation configs below against source `99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0`. Root may release these exact calls through fresh resource/budget/deadline gates. This grants no extra fitting, PPO evaluation, confirmation, scale or performance conclusion.

## Covered claim and independence

Read all five actual raw fit results/manifests, weights as hash-only bytes, config/input snapshots, progress, final records and attestations before inspecting all 31 exact configs and then the Designer report. No predictions, torch/NumPy/project imports, checkpoint loading, source execution, experiment, server access, active PPO raw evidence, peer analysis or sealed payload reading occurred. Only this new report was written. Procedural independence is not OS isolation.

## Actual fit evidence

All five runs are SUCCEEDED with complete counters. Every raw-hash entry, executed source manifest, config identity, input lineage and saved weights digest matches. Progress is consecutive/monotonic and final counters agree. PID-linked resource readbacks match requested limits and affinity [0]. Each launch has exactly one fitting start, one fit and one checkpoint write, with zero physical/ordinary/offline evaluations, environment interactions or branch replay. Same TRAIN dataset7c92875c... and assembly manifest3d4681b0... are used throughout; no held-out normalization or checkpoint selection occurs.

| Actual fit | Rows / sample presentations | SGD updates / epochs | Parameter delta L2 | Export parity error | Waited CPU s |
|---|---|---|---:|---:|---:|
| MLP probe | 256 /256 | 4 /1 prefix epoch | 0.1171536508 | 3.7676e-8 | 4.489523 |
| MEAN | 320 /320 | 0 /0 | n/a | n/a | 0.262301 |
| EWMA | 320 /320 | 0 /0 | n/a | n/a | 0.211459 |
| RIDGE | 320 /320 | 0 /0 | n/a | n/a | 0.216491 |
| Full MLP | 320 /6400 | 100 /20 | 1.7355569003 | 2.0246e-7 | 3.912355 |

Both MLP deltas/losses are finite and nonzero; parity errors are below frozen1e-4 tolerance. Full MLP training loss changes from1.1147782564 to0.2046365619 standardized-log MSE, which is TRAIN fitting evidence, not accuracy or downstream benefit. Statistics correctly perform arithmetic/ridge fitting without fictitious SGD. Five starts consume four logical configurations; probe/full MLP share df110471... as previously frozen.

Probe manifest status is cost_probe_only, weights `222227d10fb1e2e54355c4e0464ca0be535613b4474460eb41ef7527ab0cdcb9`; it is excluded from every eval input. Four final manifest statuses are trained, with empty run_limits and correct model family/schema. In particular full MLP weights are `a1eb5d85ffbfb98c169e8d6070e47665ceffdb45fcae54d468ad6d9b58dd8480`, manifest `e6a656323839eaf7925c9532cba953af6344eec38ce6d241c7e5db2058dcd98f`. All final manifest/weight pairs are bound by the exact eval inputs below and independently hash-checked.

The preserved V6_MLP_COST_1 supervisor “STARTED” event refers to a runner launch, not a model start. Its actual runner refusal is EXECUTION_HELD; ADMIN-20261205T093110-ede620b6 records ADMINISTRATION_FAILED before heavy admission, all scientific counters/reservations zero, measured parent0.000249474 s and a separate bounded tail. This is retained administrative refusal history, not a silently erased target attempt or another SGD start.

## Exact 31-call binding

Independently enumerated cells equal exactly 20 offline calls (ZERO_FIT/MEAN/EWMA/RIDGE/MLP × four public accuracy episodes), eight MLP operational cells (A-D × both public dev streams, INIT_1), and three statistical operational cells (D/DEV_1 only). No missing/extra cell, duplicate identity, already registered target or probe artifact was found. All actual input file hashes, final model family/status, fit-config lineage and TRAIN provenance match. Held-out dataset seeds/splits are disjoint from fitted TRAIN seeds.

Every call is normal_units1, training/checkpoint caps0, source99f..., 2 GiB/128 MiB, one reviewed CPU process/GPU0, existing entry/venv, launch_authorized=false and pending Root gates. Offline calls have singleton episode IDs, 0 physical steps and30CPU/60wall seconds; ZERO_FIT has only its raw accuracy dataset input, other scorers additionally bind final manifest/weights. Eleven physical calls have exact public dev seeds, ACTUAL_WALL,60000ms cap/6000step attempts and120CPU/180wall seconds, with only final model inputs. These31 ordinary charges add no training starts/configurations. The frozen110ordinary plan,48reserve and2contingency remain intact; no reserve or deadline reset is requested.

## Remaining space, defect, next evidence and stage decision

No material blocker found. Actual inference success, completed selected-route accuracy and downstream outcomes remain unobserved. Completed TRAIN loss cannot establish them; accuracy remains behavior-selected and route-imbalanced, and statistical downstream claims are restricted to D/DEV_1. MLP has one trained initialization and two development worlds, not an initialization-variance estimate. Preserve censoring, failures, route coverage, per-episode errors and actual inference overhead; do not use results to refit, change seeds/cells or select checkpoints.

Cheapest resolving evidence is the 31 exact calls already planned, not another novelty gate or training run. Root may release them after fresh gates, respecting the shared lock and currently managed PPO work. Later12PPO evaluation configs still need their own final checkpoints/lineage and exact review; this report reads no active PPO raw data and approves none of those calls. Confirmation remains closed.

## Exact hash seal

Designer report SHA256 independently matches `67c39c331c5329990e6d5b127d4f0b4fd4c3f2fd77d1651ae7e60f5c27764dcd`; all31 byte/canonical hashes independently match its matrix. Canonical SHA256 of the filename-to-{byte_sha256,approval_sha256} mapping below is `114b56dd62cb34a7dac27e6fb59e8e331beee507ca83a236004856ec4fb83d44`. Approval hash excludes only label, exactly as the runner. Root alone opens gates; changed bytes require re-review.

| Filename under configs/v6/runtime_pending | Byte SHA256 | Runner approval SHA256 |
|---|---|---|
| V6_LEARNED_EWMA_INIT_1_V6_DEV_1_D.json | 081ca92d0324ac0bc1a67cecdc87d3e268b5e1e70adacb63dba4e86b8dc5a8d1 | 1f1f81ab8ee6af1423741b19febc5a12fbacaa6a3841bb61252109eab1a4a723 |
| V6_LEARNED_MEAN_INIT_1_V6_DEV_1_D.json | 635817d007a70384f59f474808d64e417fb642ac434269ae5414e434ab6929dc | b036245701810c119595f0a5b5c119600d60650e500b29f2a66d96e693caf11d |
| V6_LEARNED_MLP_INIT_1_V6_DEV_1_A.json | abad3076fd4ac33d36659c5a298aaf83392455e21899e7b6b65d09e2c47bf00c | eeea1248f0b492cde20626543ff5028375a7572b0681de9cc68835373b762610 |
| V6_LEARNED_MLP_INIT_1_V6_DEV_1_B.json | b5abb6843fb7502c377929fcc68b9d0d6559dccae256052fe6c3ec96802461b9 | 5e8ff36ea2d153019a4aee3e0691097ee0afe26d7ca3764a47ab3d146050bcab |
| V6_LEARNED_MLP_INIT_1_V6_DEV_1_C.json | 8c64051109372ac6d0a5effa0e51b1f71bbb83372831e7c04f9e37d296f10f11 | 3b0244f7701329f6db5f58d16e52fb2713c26d46ad4e9fa57be91c1d2d3ddc61 |
| V6_LEARNED_MLP_INIT_1_V6_DEV_1_D.json | c50d92f4865ae9e396eda7caa32d129ab42e5dfad8d31d4495b17ca1baa262f6 | 6feda853bab68bdc2c68365bb1266595879816b261449bbef572502535917a33 |
| V6_LEARNED_MLP_INIT_1_V6_DEV_2_A.json | 27e396dd03e5429faa6af6866596326b8cfff91391b97c5a5c712a9b8c572ce0 | c60fc697d68413fe2db9716ec553a6b68913c639c4620e700f64bb5f3dd96b0c |
| V6_LEARNED_MLP_INIT_1_V6_DEV_2_B.json | e0250b43f0693b5ada3a053c143999e29727c8643d9dc52614798800eac109be | 38944137d5cce0f3f8ac5f61a8b6cd5396c5cc0736114c5e7c0814069739378b |
| V6_LEARNED_MLP_INIT_1_V6_DEV_2_C.json | 2f3de92feb6167558e17b09aa20023a30ccf98e60db73eb6f1d96cf57cf83256 | d5b63da8cefe6a7054526b0295af8dccbf56aae543e5c0cdd32905e11f5a514d |
| V6_LEARNED_MLP_INIT_1_V6_DEV_2_D.json | 40ae133795114ef37e9e2935050098686ea6e651c1f5c8bf49a78a4e80d220d1 | 41769626443f916dfcf43262f675921db03e73f71f41623718a1d4d76407f406 |
| V6_LEARNED_RIDGE_INIT_1_V6_DEV_1_D.json | ccbe62e52b5a9e06030c3af17873da1588d3e3aaaece3a3727833d5b68e254aa | 3283bcf0511a8209eb0d2059e1aa362922405ada94842faf2cd19428c77cf85c |
| V6_OFFLINE_EWMA_A_1.json | b656b8ac295857fd6a61382f33916efd555d8b7b13179959802e9afd28ca3801 | 8af208018775aa25212f8757c28c806c4a5d895f89d7d7499a0e9b981c19299c |
| V6_OFFLINE_EWMA_B_1.json | 26ed024b8bbffd861813830fdccc424b95321c0ccc18705b16614af79d98dae3 | 620f4e6b7f4ef03f91fa1dd51e9fb42e0e65a89d918c2fa5c655db7d7d99de7d |
| V6_OFFLINE_EWMA_C_1.json | b6a9bbf09d445bcfd9f382c98ee8f072b520f7e7b847f68116dedea5980c47a9 | 6f103d052d9912437eb7cf26f139f770ba31f7898fcfecc66546b0db674a9575 |
| V6_OFFLINE_EWMA_D_1.json | d770d235e21c8402a1371e3eee14bd860db8e7c2cff6ac2c3eb6765375c4cc29 | 554cfd1ca520698303aac9228abf833817e82d48927fe032697fbbb38d3d86c7 |
| V6_OFFLINE_MEAN_A_1.json | 7fee951543619a8189402fc3827b13b38b0dfffc850e4765eb17a542ffdc8e79 | 7869d8b57f18d856b331d64f1dd0a570739270ae1139af26cf58843ee642fe50 |
| V6_OFFLINE_MEAN_B_1.json | 74d65541d7652c52fa42b641132f20267341c3c369fb8b36489e8ca8f6ea01ff | b9c89f28a4d174e9a6b1ecf48fc9729738d8237e76a4c69a0494c401d01b15bf |
| V6_OFFLINE_MEAN_C_1.json | 16fe044444415f9c37d2bb08794d07b4ed92a9e4d284c0074ebd71b0b5ba1fa5 | 56a0eb89377c7a500f0a3ac375b851d447a00fabecdc065b8246eab9f8fa1661 |
| V6_OFFLINE_MEAN_D_1.json | 840b3571a4a5b35fb676d59d653bfe39ee5deace65bc44f0d75e2108f74b1a40 | 245bedaf863d0ed012bfc749b5be5a5c87b03ca8026264385424cbbee6771a99 |
| V6_OFFLINE_MLP_A_1.json | 97c290646ac3287f3e93539a82106a70ee195773c4ca051ecbfb6c74ad7baf7d | e3612ef06c64e4e5e3606773db74cfb6d92cec344edc8b2e9baa7e99b22af0eb |
| V6_OFFLINE_MLP_B_1.json | b575abc516802ab11eb0ff630baec722de68d485e2892a24bb548530dc7702d0 | 8b801c526cb9f26b50fa3e21140407a0160a446c3958778af9475af5e99ef64b |
| V6_OFFLINE_MLP_C_1.json | 54a0bfd1f2d3d18bdfc1984ba9f488a3df2737c8664378b7ac7c0b55eb82ac53 | d2de940857e148c54fa39386ca11ac54055b8da3bbe41bdd7f74a191fd240c78 |
| V6_OFFLINE_MLP_D_1.json | ab580e3bbbe56bfa6fd7f78bfc1580e3efacd4236a3c65858479b55b980cb4fb | 5f8864c56e25ce6cd832446b1252720d0ee49ded20f2bec71a26de6ae5d65b9b |
| V6_OFFLINE_RIDGE_A_1.json | 7709e84f2e34b08e9d9ee50b3d930938758f0e1121e733ef94a02a4535e48d2f | 63efb08c958d0a786a8c23228cfd6b2d397a3e7f6f02f035ddc1aafe9a2058b9 |
| V6_OFFLINE_RIDGE_B_1.json | acd572db9f1c9947098b9e1d2a846150b98255766d92b003e6bf8a9b4be34159 | 2ec0be801493836d6872706fa74338bdd23bba6df81803b20576bf30225e2cc1 |
| V6_OFFLINE_RIDGE_C_1.json | 4c15af6ef3366063e345fdb8913e639cb61cc5f5cd8a8baa36da6fb6081abb0a | 762bd4d91e07aeb2c8f62e33cfb837d0448bb573bcdfbf415f6e9b3d158e48e7 |
| V6_OFFLINE_RIDGE_D_1.json | 9f740716e4e42abce95dbbe6345b2b186b9e35356da14f4285c11d70c467175d | 8e656b0a813938a08cbfa01957228b03283b8f16d0e082d3021ec9f5c9098b7f |
| V6_OFFLINE_ZERO_FIT_A_1.json | 3ca8938251e9afc0893781aecdc971bc992acec8185512bdb99a962cdef5b74e | 27fab81525f5c5a0b76949b72f166a1f32a09f85baa66ed427a1ea6e15117ef6 |
| V6_OFFLINE_ZERO_FIT_B_1.json | 30db6e9e7aaa04d10521663971a2d79eeda9b6a2fc2288f775f7fc708e0ea374 | b4aee4d8bfa4f387199d95ab23104a7edeee12c4c11a9a189437a25f30f59147 |
| V6_OFFLINE_ZERO_FIT_C_1.json | ee7227cbcb67e156c59fc8dfa7e4e0f739ad1dbfef04edd944d0a9b40c5588ab | bea843db46d1fa0d6f45749daada2c1f992821ffd705431f0fdf0afe633a507f |
| V6_OFFLINE_ZERO_FIT_D_1.json | 2f180c81a3531c349b710ff4df94cc96861cf86106c2537dc8c9c68c16adc7e4 | 31c5c840c7a801b8df999149414522feb86ba0c58d7c8b226faa225431654c94 |
