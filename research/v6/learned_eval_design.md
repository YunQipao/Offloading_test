# V6 learned evaluation binding — 31 exact pending calls

The prespecified31non-PPO evaluation cells are now bound to actual final-fit manifest/weights bytes and actual held-out dataset bytes. This author inspected public manifests and model training metadata for lineage only, and streamed data/weight bytes only for hashing. No performance-evaluation result was read; no source import, predict/model load, target call, fit/evaluation, server operation, source/budget edit, or sealed/reserved payload access occurred. Cell/model choice follows `work/v6/post_probe_design.md`, not observed accuracy or flow. These are pending exact configs, not approvals.

## Allocation and API binding

Twenty offline calls are ZERO_FIT/MEAN/EWMA/RIDGE/MLP × four exact public accuracy episode IDs. Each uses operation offline_eval, normal_units1, a singleton episode_ids list, the public episode seed, zero public-step/training/checkpoint caps, CPU30s/wall60s. Dataset points directly to that episode's immutable raw dataset.jsonl; ZERO_FIT needs no learned artifact, and other scorers receive model_manifest/model_weights from their final fixed fit.

Eight MLP physical calls are first initialization × A-D × both public development streams. Three statistical physical calls are MEAN/EWMA/RIDGE × D × V6_DEV_1 only. Physical calls use operation eval, ACTUAL_WALL,60000ms physical cap,6000public-attempt cap, tracefalse, CPU120s/wall180s. All31 use memory2048MiB/file128MiB, one logicalCPU/GPU0, normal_units1, training episodes0/checkpoints0, source `99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0`, pending fresh independent exact review and launch_authorized=false. Input records are project-relative paths with actual SHA256s. No template placeholders or new data are used.

Director reports67ordinary calls already completed;31here plus12PPO evaluations planned later gives110. With48ordinary confirmation held,2failure calls remain within160. This author does not update that accounting. No PPO evaluation config is authored until all three actual full checkpoints and their final lineage exist; the three training jobs remain Director-managed. No reserve is opened.

## Final model and training-data integrity

All four selected manifest statuses are trained, model types match lowercase mean/ewma/ridge/mlp, and run_limits is empty. Each used320TRAIN rows, the same24-route-feature schema `e3c251290e150add7f8d6f07c78e8ffa5b8e4ce736c1800579da51c68e89b8c9`, the same actual training dataset and assembly manifest. Each checkpoint hash matches its manifest; manifest config SHA matches canonical config; manifest source hash matches unchanged methods/v6_supervised.py bytes. No `_PROBE_` artifact or cost_probe_only weights are used. The full source-plus-lock identity is Director-frozen99f; no source changes are made here. These checks establish metadata integrity, not predictive accuracy.

Training dataset: `results/v6/derived/V6_SUPERVISED_TRAIN/dataset.jsonl`, SHA256 `7c92875c4c9ce89530fac87651eb24c1a3ff227ed7014e156e4c74d5fb66c379`.

Assembly manifest: `results/v6/derived/V6_SUPERVISED_TRAIN/assembly_manifest.json`, SHA256 `3d4681b0757654566e178138e9ecb31539fe17e5983f41b4ffe904b9191c787a`.

|Model|Final manifest path|Manifest SHA256|Weights SHA256|Fit config canonical SHA256|
|---|---|---|---|---|
|MEAN|results/v6/raw/V6_SUPERVISED_MEAN_FIT_INIT_1/result_artifacts/fit/manifest.json|`7d212a7e00f7cf21ea9b5cd55a3f2d3755db9659a1a81404c24892543c80ddf6`|`c386457addda6fb1907524a89bc15a769e62a8705f3b75d73ab01735a5309a98`|`d2c7839df7eb6e5568644738e2f3815974817a9ca878d1f03eab39a7bcf0bb93`|
|EWMA|results/v6/raw/V6_SUPERVISED_EWMA_FIT_INIT_1/result_artifacts/fit/manifest.json|`eecbf38a0afa831db0fdd01b63ce15ef3e49e5736ae05ba251ed06fa24d3781d`|`69a50a1da680402991e5863784f2f0d09fc9b59da77934c1b538b9e8bac49062`|`f4a80f88496d7f975b3029dc72d3448c2e8dcfe3c0712c6209f4a84b058f80df`|
|RIDGE|results/v6/raw/V6_SUPERVISED_RIDGE_FIT_INIT_1/result_artifacts/fit/manifest.json|`d59e361ab7e382cb79690c916f38a762ec4d36a140a049d8c4f69b65117360b8`|`6788a2f890c28fd26b42955b2cfdb5b0817497c55625f31f9b3334ccf70bd167`|`be75de0a7af21301911c6f561b9b99e866513452faf2a71aec1e2f71c60ed3e9`|
|MLP|results/v6/raw/V6_SUPERVISED_MLP_FIT_INIT_1/result_artifacts/fit/manifest.json|`e6a656323839eaf7925c9532cba953af6344eec38ce6d241c7e5db2058dcd98f`|`a1eb5d85ffbfb98c169e8d6070e47665ceffdb45fcae54d468ad6d9b58dd8480`|`76351b8771f89b8175c36a8e27f3241a1b7716399031500e6603a8a4a189dee5`|

Every weights file is the sibling `weights.npz` of the listed manifest.json.

## Held-out dataset identities

|Exact episode ID / regime|Public seed|Raw dataset path|Dataset SHA256|
|---|---:|---|---|
|V6_ACCURACY_A_1 / A|202127693245039030|results/v6/raw/V6_ACCURACY_A_1_DATA/result_artifacts/dataset.jsonl|`fe0a1669aa2a0bf480b98e4dba4140ca40fac5c6f408279b85c9f11576edfe84`|
|V6_ACCURACY_B_1 / B|208607812178402153|results/v6/raw/V6_ACCURACY_B_1_DATA/result_artifacts/dataset.jsonl|`6fa2a0e7d12539d7d7ee1203ddfa75942e1e4d13cd74bfaaa92e758824b50c99`|
|V6_ACCURACY_C_1 / C|198901299301420174|results/v6/raw/V6_ACCURACY_C_1_DATA/result_artifacts/dataset.jsonl|`7ad17b7b853075a0876d236d2e3ab442833f88fc0ad0fdf61b644b1cd5e4de3a`|
|V6_ACCURACY_D_1 / D|160076018642577716|results/v6/raw/V6_ACCURACY_D_1_DATA/result_artifacts/dataset.jsonl|`b91af713e6746812e6c9c526981074f416509cb674987e6e4c5ffe82721a64de`|

## Claim limits and reporting

Offline errors concern completed behavior-chosen routes only; retain counts, route coverage, censored records and per-episode MAE/RMSE in originalms, with equal-episode aggregation. No counterfactual route accuracy or downstream guarantee follows. ZERO_FIT uses the stored public snapshot remaining-duration scalar. Offline processing performs no physical reset but each family/episode is still charged one ordinary unit. No fitting or normalization is performed on these accuracy episodes.

MLP downstream comparisons share legal masks, full-batch virtual reservations, common radio and actual decision-time accounting with mature controls on matching world/regime cells. The two-streamMLP results have only one training initialization; they cannot estimate initialization stability. Statistical downstream evidence covers D/V6_DEV_1 only, with no four-regime or multi-world downstream claim. Their four-regime accuracy checks remain intact. Different learned families have source-defined training objectives/experience; report actual costs rather than claiming matched training exposure. Pair performance with ALL_LOCAL/AVG_EFT/CPU_ONLY/SEPARATE on the already planned matched cells; retain all failures/censoring and controller overhead. Never pool jobs within a world as independent replicates or reinterpret actual-wall factorial contrasts as physical-only causal effects.

No eval result may choose a new fit, checkpoint, seed, cell or extra hyperparameter configuration. Current ordinary calls do not open confirmation or support a GO-SCALE/submission claim. Root owns all gate/budget/publication decisions; future exact12PPO configs require final trained checkpoints and full lineage binding.

## Exact31config identity matrix

Canonical approval SHA256 follows runner semantics: sorted compact JSON excluding only label; config-byte SHA256 covers the actual stored original bytes. These identify drafts for fresh A/B exact review, not execution authorization.

|Path|Prespecified cell|Stored config-byte SHA256|Canonical approval SHA256|
|---|---|---|---|
|configs/v6/runtime_pending/V6_OFFLINE_ZERO_FIT_A_1.json|ZERO_FIT/V6_ACCURACY_A_1|`3ca8938251e9afc0893781aecdc971bc992acec8185512bdb99a962cdef5b74e`|`27fab81525f5c5a0b76949b72f166a1f32a09f85baa66ed427a1ea6e15117ef6`|
|configs/v6/runtime_pending/V6_OFFLINE_ZERO_FIT_B_1.json|ZERO_FIT/V6_ACCURACY_B_1|`30db6e9e7aaa04d10521663971a2d79eeda9b6a2fc2288f775f7fc708e0ea374`|`b4aee4d8bfa4f387199d95ab23104a7edeee12c4c11a9a189437a25f30f59147`|
|configs/v6/runtime_pending/V6_OFFLINE_ZERO_FIT_C_1.json|ZERO_FIT/V6_ACCURACY_C_1|`ee7227cbcb67e156c59fc8dfa7e4e0f739ad1dbfef04edd944d0a9b40c5588ab`|`bea843db46d1fa0d6f45749daada2c1f992821ffd705431f0fdf0afe633a507f`|
|configs/v6/runtime_pending/V6_OFFLINE_ZERO_FIT_D_1.json|ZERO_FIT/V6_ACCURACY_D_1|`2f180c81a3531c349b710ff4df94cc96861cf86106c2537dc8c9c68c16adc7e4`|`31c5c840c7a801b8df999149414522feb86ba0c58d7c8b226faa225431654c94`|
|configs/v6/runtime_pending/V6_OFFLINE_MEAN_A_1.json|MEAN/V6_ACCURACY_A_1|`7fee951543619a8189402fc3827b13b38b0dfffc850e4765eb17a542ffdc8e79`|`7869d8b57f18d856b331d64f1dd0a570739270ae1139af26cf58843ee642fe50`|
|configs/v6/runtime_pending/V6_OFFLINE_MEAN_B_1.json|MEAN/V6_ACCURACY_B_1|`74d65541d7652c52fa42b641132f20267341c3c369fb8b36489e8ca8f6ea01ff`|`b9c89f28a4d174e9a6b1ecf48fc9729738d8237e76a4c69a0494c401d01b15bf`|
|configs/v6/runtime_pending/V6_OFFLINE_MEAN_C_1.json|MEAN/V6_ACCURACY_C_1|`16fe044444415f9c37d2bb08794d07b4ed92a9e4d284c0074ebd71b0b5ba1fa5`|`56a0eb89377c7a500f0a3ac375b851d447a00fabecdc065b8246eab9f8fa1661`|
|configs/v6/runtime_pending/V6_OFFLINE_MEAN_D_1.json|MEAN/V6_ACCURACY_D_1|`840b3571a4a5b35fb676d59d653bfe39ee5deace65bc44f0d75e2108f74b1a40`|`245bedaf863d0ed012bfc749b5be5a5c87b03ca8026264385424cbbee6771a99`|
|configs/v6/runtime_pending/V6_OFFLINE_EWMA_A_1.json|EWMA/V6_ACCURACY_A_1|`b656b8ac295857fd6a61382f33916efd555d8b7b13179959802e9afd28ca3801`|`8af208018775aa25212f8757c28c806c4a5d895f89d7d7499a0e9b981c19299c`|
|configs/v6/runtime_pending/V6_OFFLINE_EWMA_B_1.json|EWMA/V6_ACCURACY_B_1|`26ed024b8bbffd861813830fdccc424b95321c0ccc18705b16614af79d98dae3`|`620f4e6b7f4ef03f91fa1dd51e9fb42e0e65a89d918c2fa5c655db7d7d99de7d`|
|configs/v6/runtime_pending/V6_OFFLINE_EWMA_C_1.json|EWMA/V6_ACCURACY_C_1|`b6a9bbf09d445bcfd9f382c98ee8f072b520f7e7b847f68116dedea5980c47a9`|`6f103d052d9912437eb7cf26f139f770ba31f7898fcfecc66546b0db674a9575`|
|configs/v6/runtime_pending/V6_OFFLINE_EWMA_D_1.json|EWMA/V6_ACCURACY_D_1|`d770d235e21c8402a1371e3eee14bd860db8e7c2cff6ac2c3eb6765375c4cc29`|`554cfd1ca520698303aac9228abf833817e82d48927fe032697fbbb38d3d86c7`|
|configs/v6/runtime_pending/V6_OFFLINE_RIDGE_A_1.json|RIDGE/V6_ACCURACY_A_1|`7709e84f2e34b08e9d9ee50b3d930938758f0e1121e733ef94a02a4535e48d2f`|`63efb08c958d0a786a8c23228cfd6b2d397a3e7f6f02f035ddc1aafe9a2058b9`|
|configs/v6/runtime_pending/V6_OFFLINE_RIDGE_B_1.json|RIDGE/V6_ACCURACY_B_1|`acd572db9f1c9947098b9e1d2a846150b98255766d92b003e6bf8a9b4be34159`|`2ec0be801493836d6872706fa74338bdd23bba6df81803b20576bf30225e2cc1`|
|configs/v6/runtime_pending/V6_OFFLINE_RIDGE_C_1.json|RIDGE/V6_ACCURACY_C_1|`4c15af6ef3366063e345fdb8913e639cb61cc5f5cd8a8baa36da6fb6081abb0a`|`762bd4d91e07aeb2c8f62e33cfb837d0448bb573bcdfbf415f6e9b3d158e48e7`|
|configs/v6/runtime_pending/V6_OFFLINE_RIDGE_D_1.json|RIDGE/V6_ACCURACY_D_1|`9f740716e4e42abce95dbbe6345b2b186b9e35356da14f4285c11d70c467175d`|`8e656b0a813938a08cbfa01957228b03283b8f16d0e082d3021ec9f5c9098b7f`|
|configs/v6/runtime_pending/V6_OFFLINE_MLP_A_1.json|MLP/V6_ACCURACY_A_1|`97c290646ac3287f3e93539a82106a70ee195773c4ca051ecbfb6c74ad7baf7d`|`e3612ef06c64e4e5e3606773db74cfb6d92cec344edc8b2e9baa7e99b22af0eb`|
|configs/v6/runtime_pending/V6_OFFLINE_MLP_B_1.json|MLP/V6_ACCURACY_B_1|`b575abc516802ab11eb0ff630baec722de68d485e2892a24bb548530dc7702d0`|`8b801c526cb9f26b50fa3e21140407a0160a446c3958778af9475af5e99ef64b`|
|configs/v6/runtime_pending/V6_OFFLINE_MLP_C_1.json|MLP/V6_ACCURACY_C_1|`54a0bfd1f2d3d18bdfc1984ba9f488a3df2737c8664378b7ac7c0b55eb82ac53`|`d2de940857e148c54fa39386ca11ac54055b8da3bbe41bdd7f74a191fd240c78`|
|configs/v6/runtime_pending/V6_OFFLINE_MLP_D_1.json|MLP/V6_ACCURACY_D_1|`ab580e3bbbe56bfa6fd7f78bfc1580e3efacd4236a3c65858479b55b980cb4fb`|`5f8864c56e25ce6cd832446b1252720d0ee49ded20f2bec71a26de6ae5d65b9b`|
|configs/v6/runtime_pending/V6_LEARNED_MLP_INIT_1_V6_DEV_1_A.json|MLP/V6_DEV_1/A|`abad3076fd4ac33d36659c5a298aaf83392455e21899e7b6b65d09e2c47bf00c`|`eeea1248f0b492cde20626543ff5028375a7572b0681de9cc68835373b762610`|
|configs/v6/runtime_pending/V6_LEARNED_MLP_INIT_1_V6_DEV_1_B.json|MLP/V6_DEV_1/B|`b5abb6843fb7502c377929fcc68b9d0d6559dccae256052fe6c3ec96802461b9`|`5e8ff36ea2d153019a4aee3e0691097ee0afe26d7ca3764a47ab3d146050bcab`|
|configs/v6/runtime_pending/V6_LEARNED_MLP_INIT_1_V6_DEV_1_C.json|MLP/V6_DEV_1/C|`8c64051109372ac6d0a5effa0e51b1f71bbb83372831e7c04f9e37d296f10f11`|`3b0244f7701329f6db5f58d16e52fb2713c26d46ad4e9fa57be91c1d2d3ddc61`|
|configs/v6/runtime_pending/V6_LEARNED_MLP_INIT_1_V6_DEV_1_D.json|MLP/V6_DEV_1/D|`c50d92f4865ae9e396eda7caa32d129ab42e5dfad8d31d4495b17ca1baa262f6`|`6feda853bab68bdc2c68365bb1266595879816b261449bbef572502535917a33`|
|configs/v6/runtime_pending/V6_LEARNED_MLP_INIT_1_V6_DEV_2_A.json|MLP/V6_DEV_2/A|`27e396dd03e5429faa6af6866596326b8cfff91391b97c5a5c712a9b8c572ce0`|`c60fc697d68413fe2db9716ec553a6b68913c639c4620e700f64bb5f3dd96b0c`|
|configs/v6/runtime_pending/V6_LEARNED_MLP_INIT_1_V6_DEV_2_B.json|MLP/V6_DEV_2/B|`e0250b43f0693b5ada3a053c143999e29727c8643d9dc52614798800eac109be`|`38944137d5cce0f3f8ac5f61a8b6cd5396c5cc0736114c5e7c0814069739378b`|
|configs/v6/runtime_pending/V6_LEARNED_MLP_INIT_1_V6_DEV_2_C.json|MLP/V6_DEV_2/C|`2f3de92feb6167558e17b09aa20023a30ccf98e60db73eb6f1d96cf57cf83256`|`d5b63da8cefe6a7054526b0295af8dccbf56aae543e5c0cdd32905e11f5a514d`|
|configs/v6/runtime_pending/V6_LEARNED_MLP_INIT_1_V6_DEV_2_D.json|MLP/V6_DEV_2/D|`40ae133795114ef37e9e2935050098686ea6e651c1f5c8bf49a78a4e80d220d1`|`41769626443f916dfcf43262f675921db03e73f71f41623718a1d4d76407f406`|
|configs/v6/runtime_pending/V6_LEARNED_MEAN_INIT_1_V6_DEV_1_D.json|MEAN/V6_DEV_1/D|`635817d007a70384f59f474808d64e417fb642ac434269ae5414e434ab6929dc`|`b036245701810c119595f0a5b5c119600d60650e500b29f2a66d96e693caf11d`|
|configs/v6/runtime_pending/V6_LEARNED_EWMA_INIT_1_V6_DEV_1_D.json|EWMA/V6_DEV_1/D|`081ca92d0324ac0bc1a67cecdc87d3e268b5e1e70adacb63dba4e86b8dc5a8d1`|`1f1f81ab8ee6af1423741b19febc5a12fbacaa6a3841bb61252109eab1a4a723`|
|configs/v6/runtime_pending/V6_LEARNED_RIDGE_INIT_1_V6_DEV_1_D.json|RIDGE/V6_DEV_1/D|`ccbe62e52b5a9e06030c3af17873da1588d3e3aaaece3a3727833d5b68e254aa`|`3283bcf0511a8209eb0d2059e1aa362922405ada94842faf2cd19428c77cf85c`|

Validation here is JSON/value/hash/lineage inspection only. Actual evaluation accuracy, complete flow, runtime enforcement and resource fit remain for the separately approved runner and independent reviewers.
