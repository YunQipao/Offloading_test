# V6 full PPO runtime and evaluation review — Reviewer A

**INIT1 full-training runtime PASS; APPROVE its exact4PPO evaluation configs through Director's fresh runner gates.** INIT2/3 and their8evaluation cells are not covered until separately reviewed actual final artifacts exist. No policy-benefit, GO-CONFIRM or submission claim follows.

## Raw full-training check

Inspected results/v6/raw/V6_PPO_FULL_INIT_1 result/progress/attestation/config/checkpoint hashes before eval configs/metadata and Designer analysis. Independently streamed all165788progress records: contiguous sequence, monotone counters, final counts/80episode curves match entry/result evidence.53recorded raw artifact hashes and final/latest registry record match; source/input/config end-audit flags are true, source99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0 unchanged, stderr empty.

The declared80public namespace episodes completed,20each A/B/C/D, zero truncation.80resets/physical entries,40711attempted=completed public transitions/policy calls,406876microticks,3200location heads,38404NOP calls. All count independently; no episode is relabeled one step.1300optimizer attempts/completions,20rollout updates,162844sample presentations from40711unique samples. Independently summing4epochs×ceil(each4episode batch's steps/128) gives1300.1295minibatches have active policy samples;5are critic-only, consistent with NOP handling. completed_epochs80 means4epochs×20update batches, not an invented extra episode count. No ordinary/offline evaluation, replay or hidden test is recorded.

Finite movement from actual retained initialized tensors: totalL2 **3.3349231654402116**, actorL2 **3.3008088371290834**, criticL2 **0.47578728452987**, max delta0.08187596499919891. All20update statistic records are finite. These prove actual optimization under reviewed source; training returns over changing worlds/regimes do not establish a paired policy benefit.

Wait4targetCPU **695.326229s**, wall **861.5624060118571s**, peakRSS **329633792bytes**, GPU0. Preexec PID228165 attestation matches affinity[0],2GiB AS,6000CPU seconds/512MiB per-file/core0, with observed=requested. Limits respected and counts_complete=true. Actual full completion supplies stronger runtime evidence than the earlier A/B-only cost projection, without proving all future resources/cases.

## Final artifact and exact lineage check

One226790-byte checkpoint was published after80complete episodes, progress final=true and result cost_probe_only=false. Actual byte SHA256 **3d2c8a478d8d8ac78d80ca0840ac8f042c4627c00cbba4480086c0fcd80b1790** matches raw/result/checkpoint event. Training config bytescb6899374c4dfd995a2e4704fc19f57daa3e6ce89da6132a4a955593d59639c4 and canonicalcd501d5b51dbb912f32b51650ae6fd247a9b4ce1936dacb802dfa0a6a620f717 match the exact admitted80episode schedule.

No binary model was deserialized. Finalness preparation is supported by the actual final=true publication plus immutable reviewed train_ppo/save_checkpoint(final=true,evidence_only=false) logic. At approved evaluation, load_frozen_policy must still verify binary final_fixed_checkpoint/schema/hash and every supplied lineage field before inference; this review does not invent a direct binary-flag inspection.

Independently reconstructed all9expected fields from raw config/public training schedule and static feature data, matching results/v6/derived/V6_PPO_EVAL_METADATA_INIT_1.json SHA256 **e1e40b379f7a0ba472cff992d4e69dce208539afda26754d2a6fffc8d639fb45**. Verified its model/config/result/final-record/static-feature-receipt proof hashes. The lineage includes source/config/run/init IDs, training-manifest/data hash2b93f6cb76dfe9017dbd2ed717a26be86c1eb23983225b6bfb74512a17123a60, seed-list57a40dd6059c3648a445e865408ab623531799f5e03107ab935adc7f994ae434 and environment-schedule8badb3f8d66268a66deece98e0649966bfe205ba81d256c2193966b695b739e3.

Independently reconstructed the public route/head schema from whitelisted literal AST data (no project execution). It equals the pinned static receipt/source: routee3c251290e150add7f8d6f07c78e8ffa5b8e4ce736c1800579da51c68e89b8c9; PPO **head1c350f5a88fab087543016e17510ecbdb58cccfef843fe288dd4c697507475ee**, not route-only hash. All9lineage fields match exactly; no selective subset is used.

## Exact4evaluation check and scope

After raw and config/metadata checks, read Designer work/v6/ppo_eval_design.md SHAd827ffae7b061885b6b1f176ab516054228fdcb177feba0082bdd5caaf2b3a4c. Each config pins actual final checkpoint+metadata hashes, source99f..., public DEV1 seed284141004807626508 and one distinct A-D regime. Normal units1, eval/PPO/ACTUAL_WALL,60000ms physical cap,6000public steps,120CPU/180wall seconds,2GiB/128MiB file/GPU0, zero training/checkpoints. Contract/public-manifest/training-config/metadata provenance agrees. No probe/interruption weights, fitting, extra checkpoint evaluation, seed selection or greedy-policy replacement.

Frozen source supplies stochastic evaluation RNG, fresh public feature/history per episode, identical full-batch masks/reservations/common radio, timed inference/late validity and all-job flow/censor accounting. Model-load startup is recorded separately under the shared resident-policy contract. Compare only prespecified matched operational controls/cells, retain failures/censoring and overhead, and keep actual-wall versus structural conclusions separate.

These4are part of the predeclared12PPO calls, not extra cells:110ordinary total still protects48confirmation+2contingency. No new training config/start is introduced. Fresh queue/active-run accounting, shared lock, exact source/input snapshots, deadline/resource/CPU reserve checks remain necessary. Current INIT2/3 work is outside this report; their unobserved artifacts cannot authorize placeholder evals. Three eventual training replicates vary initialization AND their public training-world namespaces; they do not isolate pure initialization effects. PPO evaluations share only one DEV1world, so n3is not3independent evaluation worlds; jobs/regimes cannot be pooled as independent world samples.

## Six-field decision and exact seal

Covered claim: actual INIT1 full80learning/counters/resources and final-artifact lineage support its4frozen evals. Remaining space: binary load acceptance, actual operational completion/cost/benefit and other2replicates. Defect: no blocking defect; binary/replication/claim limits above remain. Resolving evidence: raw streaming/hash/lineage/static-schema/config checks pass. Cheapest validation: execute these4exact evaluations once under standard gates, preserving all outcomes. Current decision: **PASS INIT1 exact4 only**, no further fit/eval, GO-CONFIRM/SCALE or publication.

Only this new report is written. No checkpoint load/forward, NumPy/Torch/project import, experiment/replay/test, server action, source/raw/state/registry edit, peer report or sealed-condition access. Native independence is procedural; review/provider CPU is unmetered.

All filenames below are under configs/v6/runtime_pending/. Canonical excludes only label; exact map filename->{byte_sha256,canonical_sha256} SHA256 **b53dcf7b732edb986dc077a49a56646858ad076e204c022fe79ae4fe7f360fd3**. Any changed input/source/config requires recheck.

|Filename|Byte SHA256|Canonical approval SHA256|
|---|---|---|
|V6_LEARNED_PPO_INIT_1_V6_DEV_1_A.json|0a9ab7b660bb1325b78a644696757eb5d2d04f7c70ff8744a9d4d6ce4d65fca7|934269d45b12d976c6cf40f596a3b3773811f85c99baefa11f6aee4d867d28ee|
|V6_LEARNED_PPO_INIT_1_V6_DEV_1_B.json|fed49d889087506906a29dea395aa664544b3858af865ee3be0f0643bcc94b38|ba77fbb58decfc4f1b74f7518169a1148c40f8755ff92c04553b2e5fedae184d|
|V6_LEARNED_PPO_INIT_1_V6_DEV_1_C.json|3cb8283a5cb5bced0798bf96ded7af46f4dbf26f64d2e6b779e30e0c15e33289|61880816623e383f0b1bae7b971552b578b657308c31543d9136cc05641f1976|
|V6_LEARNED_PPO_INIT_1_V6_DEV_1_D.json|43feb10f1296a1ef3ec52995856f8aed768f8190d5fbb8b80c9d068325606db6|6d219441128d394fe15bbb9d813e0590e3b5e6e5436b1e4102e1ece93f8a16bb|


## INIT2 independent raw/runtime appendix — exact8cells now admitted

**PASS INIT2's full runtime and4exact evals below.** This extends the original INIT1-only finding to INIT1+INIT2's8cells; INIT3 and its4cells remain unreviewed/unapproved. Original report bytes above are preserved unchanged (prior SHA705de0cd12f2bbbd0c0a46e1aafc6aeb26935cf4c22c9db481b14a14884570d9).

Raw-first: independently streamed166240INIT2progress records before its metadata/configs and Designer appendix. All sequences/cumulative counters/80episode curves match final entry results;53raw artifact hashes match, no errors/partial tail, SUCCEEDED/counts_complete and unchanged source/input/config snapshots, empty stderr. Exact public80seed prefix423841365391048704..423841365391048783 and ABCDcycle/20episodes per regime match original admitted config bytes3e82d59ae90a1ae7d532798e65b9be122b292ca2611cd5e1afb8ff6167feb13d/canonical1aa683b22af058c7fc4a0219592b770fbb6e3cc337618eaee8fa1d0921171412.

80complete/0truncated,80resets/physical training entries,40820attempted=completed public steps/policy calls,407978microticks,3200heads,38546NOP steps.20update batches and1308optimizer attempts/completions; independently summing4epochs×ceil(each4episode batch steps/128) gives1308.1297active-policy minibatches/11critic-only,163280sample presentations from40820unique samples. All20update statistic records finite. ParameterL2total3.124875296803068, actor3.069802956803041, critic0.5840851196301519. No ordinary/offline eval or branch replay. This evidences actual optimization, not a policy benefit.

Wait4CPU709.506772s, wall907.5149654000998s, peakRSS330125312bytes, GPU0; preexec PID228306/affinity[0]/2GiB AS/6000CPU/512MiB file/core0 readback matches requested limits. One226790byte final publication has final=true/cost_probe_only=false; actual checkpoint SHA **260c61b97989a3f0f3223f74395e179f410a2c6d0d3d6fd22609fb08030d91bc** matches raw/result/event. Binary was hashed, never loaded. Immutable reviewed save logic supports readiness; actual eval loader still verifies binary final_fixed_checkpoint/schema/hash/complete lineage before inference.

Metadata SHA **4d98a5204e83a29b21203348250ea767eea7deda548abaab8fbb2e0fb8dd1af8** has exactly9lineage fields independently reconstructed from INIT2config/schedule and the already statically validated head schema1c350f5a88fab087543016e17510ecbdb58cccfef843fe288dd4c697507475ee. All model/config/result/final-record/static-receipt proof hashes match; source99f... and public manifest2b93... unchanged. Exact seed-list04257566ed03a4925f1345f442111f0101113579c5d5076587f88a8d97f3243d and environment-scheduleceb2dfac11f110b524ca88502b00bb5a92cbe0df840281fad991b4d9a9b60e7d match all80public episodes.

After raw/config checks read Designer appendix work/v6/ppo_eval_design.md SHA4d82b25f7f656db3b00ecbd99c04fb2b5483efcdda0d46d142c2adcb250ad76e. The4new configs bind only actual INIT2model+metadata and original DEV1seed284141004807626508/A-D. All match eval/PPO/ACTUAL_WALL, units1,60000ms/6000steps,120CPU/180wall,2GiB/128MiB file/GPU0, zero training/checkpoints, exact source99f... and original110ordinary allocation. No outcome-driven cell/model/seed change. INIT1finding unchanged; combined8cells remain inside planned12, not extra units. Fresh Director/A/B runner/resource/accounting/deadline gates and all prior claim/reserve limits remain. Training replicas mix initialization and training-world namespaces; only one PPOeval world is used.

Six-field update: covered claim=INIT2full/runtime+4lineage-bound evals; remaining=actual binary load/eval outcomes/INIT3; defect=none blocking; evidence=raw counter/hash/lineage/schedule pass; cheapest validation=4fixed calls once; decision=**PASS exact INIT2four only, cumulative8**, no confirmation/benefit claim. Only appended this report; no prior content edits, model load/import/predict/experiment/server/activeINIT3/hidden payload access.

INIT2map filename->{byte_sha256,canonical_sha256} canonical SHA **6c7be6c3804f267f86bdfeecdabda80bca2ea1e9878e8bc9aa52d50e34f56cf3**. Paths under configs/v6/runtime_pending/; exact source99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0. Canonical excludes only label.

|Filename|Byte SHA256|Canonical approval SHA256|
|---|---|---|
|V6_LEARNED_PPO_INIT_2_V6_DEV_1_A.json|f8c6fa419e561dfb5b5c81e51f907b44152de26f45e7bb1b2c724059715b0cb6|5704ac9a7b000205cde8fed9f5a4670b99d4a2adb903386861b60f18506c36a2|
|V6_LEARNED_PPO_INIT_2_V6_DEV_1_B.json|3bb87cd10650c9425e199805f2681d147a651b6f8c3bae6a4082263df171fb58|190f06663cee93e58c17b0a0059645917cf1dbbc8cffa5b698b2b7d964488b1b|
|V6_LEARNED_PPO_INIT_2_V6_DEV_1_C.json|0758e7dab2e746b21e6265982f7233a4994380f8856f9c6d7954bc68f8654037|366592cba3da3fa812bc26b97ec44da65af44ce7e059818cf94244f980231bfa|
|V6_LEARNED_PPO_INIT_2_V6_DEV_1_D.json|09a148f2fc2ac747a64d06159eb6488fa3c98aff1f74c1026ad5e3c59462ec59|f39b1a92bc5609c1651963f68aac7e1934a08897f4cb9222672c0e27c811bb16|


## INIT3 raw audit and FINAL12PPO evaluation approval

**PASS INIT3; FINAL PASS all12fixed PPO eval configs under source99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0.** This supersedes the earlier pending-INIT3 scope only. Prior bytes (SHA6ae8a72e1d804c9e09055a862e1763806d618d2980bd13eeb8b1726b92551dd6) remain unchanged. Approval is through matching Director/A/B and fresh runner accounting/resource/deadline/model-load gates; no performance/confirmation/publication claim.

Read INIT3raw first, independently streaming166948progress rows before metadata/configs and the Designer appendix. SUCCEEDED/counts_complete,80complete/0truncated,80resets/physical entries,40995attempted=completed public steps/policy calls,409730microticks,3200location heads,38704NOPs.20update batches,1312actual Adam attempts/completions; independent4epochs×ceil(each4episode batch steps/128) calculation equals1312.1302active policy minibatches/10critic-only;163980presentations from40995unique samples. Contiguous/monotone progress/final counters/80curve entries match;53raw artifact hashes pass, snapshot source/input/config unchanged, empty stderr. All20update-statistic records finite; totalL2movement3.878762134489422, actor3.857080797151146, critic0.409540498848179. No ordinary/offline evaluation or replay inside training.

Wait4CPU704.862532s, wall876.4535249061882s, peakRSS330194944bytes/GPU0, within declared limits. Preexec PID228447/affinity[0],2GiB AS/6000CPU/512MiB file/core0 observed=requested. The actual226790byte checkpoint SHA **87f51a8d4abb03edd9c32380f9a06b6e5388d80992b7298ebc1425f5d069e4b7** matches raw/result/publication; final=true event after80complete episodes and cost_probe_only=false. No binary load was performed; unchanged source final-save logic supports binding while actual eval loader must enforce binary final_fixed_checkpoint/schema/hash/all9lineage fields before inference.

INIT3public namespace432023750319276032..432023750319276111 and80ABCDcycle episodes match the exact admitted training config df5eb0e824e25eaba2b0eca0aae0826ec7440a7999938808ec400b5ad325367c. Independently reconstructed complete9field lineage; metadata SHA **6c72d61d17a1e738d9d84398e12eb9d5bea136fe709a74838a304cb66659609e** matches all model/config/result/final-record/static-head-receipt proof hashes. Head1c350f5a88fab087543016e17510ecbdb58cccfef843fe288dd4c697507475ee/source99f/public-manifest2b93... unchanged; seed-list570afda4164baf291d74611566d8ddde243fc61f79c57102378ce819fd82648e and environment-schedule140ab0eb2dd0b8a81ded2d6cde0049be854ab27c4a24e7bfe0e35bddc07937ac verify.

New4configs bind actual INIT3weights+metadata, public DEV1seed284141004807626508/A-D, normal_units1, eval/PPO/ACTUAL_WALL,60000ms/6000steps,120CPU/180wall,2GiB/128MiB file/GPU0 and0training/checkpoints. All12configs/inputs/provenance satisfy the same frozen contract; INIT1mapb53dcf7b... and INIT2map6c7be6c3... exactly equal their earlier seals, so prior8bytes are unchanged. After independent raw/config checks read final Designer report SHAb04cf835411567baa0c7d825742323621be1fed4eaeff51610ec6b4755c2cc93. Recomputed its complete public config/model/metadata binding canonical **1d57f00e1f0f67fffdd883e4f204df1af372064a6f8c2c47bcdf03fc149b461e** and verified all12config/3checkpoint/3metadata hashes.

For clarity, the separate filename->{byte_sha256,canonical_sha256}12config-only map canonical SHA is **1e1d3f8f61b5a9ee08a65bae883dc32d6e63579897e888b0e39cd5d294237f49**. Different binding definitions explain the two hashes. New INIT3four-map SHA is7120297112484a5bbf6809a556c8445a28b46ca117d012945e395e05987aacc4. All4exact pairs below supplement the earlier8pairs without alteration.

Reviewed full runs total240complete episodes/122526training interactions/3920Adam updates; these are actual learning-runtime facts, not evidence of held-out value. Twelve eval cells remain exactly3training replicates×A-D×oneDEV1world inside110ordinary, protecting48confirmation+2contingency. Three replicates jointly vary initialization AND training-world namespaces; do not treat them as pure initialization effects,3eval worlds or independent per-job samples. Preserve all init outcomes/overhead/censoring; no best-init selection/refit/reseeding/new hidden test. No existing31non-PPO approval is expanded here. Actual usage/closed-queue reconciliation and reserves remain Director gates.

Six-field final update: claim=all3full80runtimes and12frozen lineage-bound evals; remaining=actual loader/evaluation outcomes and scientific value; defect=none blocking; evidence=raw/hash/9field/namespace/full-binding checks pass; cheapest validation=run exact12once; decision=**FINAL12PASS**, no further fit, reserve release or GO-CONFIRM/SCALE. Only this report append was written; no original raw/report edits, import/model-forward/checkpoint load, experiment/replay/server action, eval outcome/peer/sealed-condition read. Review/provider CPU remains unmetered.

|INIT3 filename under configs/v6/runtime_pending/|Byte SHA256|Canonical approval SHA256 excluding label|
|---|---|---|
|V6_LEARNED_PPO_INIT_3_V6_DEV_1_A.json|8566b6d808df22478aaa9ec6daa1e37e6fc832231c78f670843038415bf2d4c1|32c08b4b59832f881abd8ba2fe7382a0e9ceee515ed83591f3803b80ffd0c089|
|V6_LEARNED_PPO_INIT_3_V6_DEV_1_B.json|906c45c115d35a07650ae62b70dde6b02dc1053406fdafbe016e93e1b9888a48|0d632f5f4b25955a98a3b2b9ed0ef965f9de461653df5b224d157fb609308e9b|
|V6_LEARNED_PPO_INIT_3_V6_DEV_1_C.json|d28e70c03088c6ce94d7c3609a6f9ac6910becc41fd7aeaaa6629c3c00924be9|8a33b962dd37e9b347982fd56c8030fba3f7d0c5572f63c8d56d5371ae95cda4|
|V6_LEARNED_PPO_INIT_3_V6_DEV_1_D.json|66746a967d64666d4e64e93d94ad6be747131309e916cb9da2d0c29a064e1322|26797fcecb790bf3b31d511225e4da1cee07009bab24bdc27505eb5327a64fee|
