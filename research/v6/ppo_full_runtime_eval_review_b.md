# V6 completed PPO runtime and exact evaluation review B

## INIT_1 decision and scope

PASS for completed full training INIT_1; PASS / EXACT STATIC SEAL for its four evaluation configs below against unchanged source `99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0`. Root may release these exact four through fresh runner resource/accounting/deadline gates. INIT_2/3 and their future eight calls are not approved by this initial section. Confirmation, scale and publication remain separate.

Read actual INIT_1 raw results/progress/source/config/input/checkpoint hashes and resource attestations first, then its four configs and derived metadata, then Designer report d827ffae7b061885b6b1f176ab516054228fdcb177feba0082bdd5caaf2b3a4c. No peer analysis, active INIT_2/3 raw, development-evaluation result or sealed payload was read. No project/torch import, model load, prediction, simulator/replay/training or server action occurred. Only this assigned report was written. Static feature-constant extraction below parses literal data without importing or executing source. Independence is procedural, not OS isolation.

## Actual completed training evidence

`results/v6/raw/V6_PPO_FULL_INIT_1` is SUCCEEDED/returncode0/passed_execution with complete counters: one training start, 80 reset attempts/resets/physical entries/completed episodes, zero truncation, 40711 attempted/completed public interactions, 406876 physical ticks, 3200 location factors, 1300 optimizer attempts/completions, 20 PPO rollout/update batches, 80 completed optimization epochs and one checkpoint. Ordinary/offline evaluations and branch replays are zero. All 80 public seeds match the frozen prefix and curve order, with A/B/C/D repeated20times; no resampling or hidden evaluation occurs.

Independently streamed all165788 progress records: sequence and cumulative counters are monotonic, final counters agree, all episode curves match the final result, per-episode steps sum40711, and update sample counts sum40711. Four optimization passes give162844 sample presentations. All20 update loss/entropy/KL/clipping summaries are finite. The1295 policy minibatches versus1300 optimizer steps correctly allow critic-only empty-action minibatches; genuine actor updating is independently evidenced by nonzero actor movement.

Actor delta L2 is3.3008088371, critic0.4757872845, total3.3349231654; all finite/nonzero. Training returns vary over different TRAIN episodes and do not establish learned-policy improvement. No held-out performance or convergence claim is made.

Every raw_hashes entry, executed snapshot file and exact config identity independently matches. Complete manifest canonical hash is99f460..., and config bytes retain the sealed `cb6899374c4dfd995a2e4704fc19f57daa3e6ce89da6132a4a955593d59639c4`. Final-record SHA256 is `9dc06675b151e1e4ae82baf7946342563c1955d8c097732153020a2ece7ea7b0`.

Waited target CPU695.326229s, wall861.562406s and peak RSS329633792bytes are within the declared6000CPU/10800wall/2GiB AS limits. PID-linked preexec attestation reads back CPU[6000,6000], AS[2147483648,2147483648], file[536870912,536870912], core[0,0] and affinity[0]. Successful execution and RSS do not supply an independent peak virtual-address-space measurement or a guarantee for later calls. Reviewed threading and CPU-only environment safeguards remain unchanged. Parent administration belongs to its separate accounting scope, not added again from target self timing.

## Final artifact and independently reconstructed lineage

The sole saved checkpoint event says final=true; successful result says cost_probe_only=false. Actual checkpoint bytes hash to `3d2c8a478d8d8ac78d80ca0840ac8f042c4627c00cbba4480086c0fcd80b1790`, matching result, event, final raw registry and evaluation inputs. Unchanged train_ppo save code uses final=true/evidence_only=false after successful complete training. Binary contents were not deserialized by this reviewer; actual schema/final_fixed_checkpoint and expected-lineage checks remain enforced by load_frozen_policy at authorized runtime. Probe/interruption artifacts are not used.

Reconstructed all nine expected lineage fields independently from the raw config, actual byte hashes and explicit episode-index/seed/regime schedule, using the source's exact construction rule. The full public feature dictionary is reconstructed from static literal names/schema data, giving head schema `1c350f5a88fab087543016e17510ecbdb58cccfef843fe288dd4c697507475ee`; route-only schema is `e3c251290e150add7f8d6f07c78e8ffa5b8e4ce736c1800579da51c68e89b8c9` and is not substituted for the head hash.

The reconstruction equals metadata.lineage exactly, with no omitted keys: config cb689937..., data/public-training manifest2b93f6cb..., environment schedule8badb3f8..., full feature1c350f5a..., initializationV6_INIT_1, runV6_PPO_FULL_INIT_1, seed-list57a40dd6..., source99f4600f..., training manifest2b93f6cb.... Metadata SHA256 is `e1e40b379f7a0ba472cff992d4e69dce208539afda26754d2a6fffc8d639fb45`. All its linked config/result/final-record/checkpoint/static-feature-receipt hashes match actual files. This supplies complete immutable loader expectations, not another deployment feature or training configuration.

## Four exact calls and remaining evidence

All four configs independently match A/B/C/D on public V6_DEV_1 seed284141004807626508, operationeval/kindnormal/one ordinary unit, policyPPO/ACTUAL_WALL,60000ms physical cap,6000public attempts,120CPU/180wall seconds,2GiB/128MiB, one CPU/GPU0, zero training/checkpoint caps and exactly model+metadata inputs with the final hashes above. Their source, training config and metadata provenance are consistent; launch flags remainfalse until Root allocates them. Stochastic evaluation stays the unchanged source rule, with no greedy/best-checkpoint selection or fitting inside evaluation.

No material blocker was found. Cheapest resolving evidence is these four exact ordinary calls; preserve their failures/censoring/actual controller costs and compare only matched frozen controls. One completed initialization cannot establish training variance or robustness across worlds. The planned later three-init panel shares one development world and must not treat jobs/regimes as independent worlds. The existing12-call PPO allocation,110ordinary plan, protected48confirmation calls and other CPU/start/step reserves are not expanded or released. Fresh budget/resource/deadline admission is still required; this review does not inspect or change active training/accounting state.

Filenames below are under configs/v6/runtime_pending. The canonical approval hash excludes only label. Every hash independently agrees with the Designer matrix; altered bytes require renewed exact review.

| Exact config | Config-byte SHA256 | Runner canonical approval SHA256 |
|---|---|---|
| V6_LEARNED_PPO_INIT_1_V6_DEV_1_A.json | 0a9ab7b660bb1325b78a644696757eb5d2d04f7c70ff8744a9d4d6ce4d65fca7 | 934269d45b12d976c6cf40f596a3b3773811f85c99baefa11f6aee4d867d28ee |
| V6_LEARNED_PPO_INIT_1_V6_DEV_1_B.json | fed49d889087506906a29dea395aa664544b3858af865ee3be0f0643bcc94b38 | ba77fbb58decfc4f1b74f7518169a1148c40f8755ff92c04553b2e5fedae184d |
| V6_LEARNED_PPO_INIT_1_V6_DEV_1_C.json | 3cb8283a5cb5bced0798bf96ded7af46f4dbf26f64d2e6b779e30e0c15e33289 | 61880816623e383f0b1bae7b971552b578b657308c31543d9136cc05641f1976 |
| V6_LEARNED_PPO_INIT_1_V6_DEV_1_D.json | 43feb10f1296a1ef3ec52995856f8aed768f8190d5fbb8b80c9d068325606db6 | 6d219441128d394fe15bbb9d813e0590e3b5e6e5436b1e4102e1ece93f8a16bb |

## INIT_2 append — actual training and four additional exact calls

Decision: PASS for completed INIT_2; PASS / EXACT STATIC SEAL for its four calls below. Together with the unchanged INIT_1 seal this covers eight prospective PPO evaluation calls. INIT_3 and its four calls remain unreviewed/pending. All original fresh runner gates and claim limits remain.

Read only completed `results/v6/raw/V6_PPO_FULL_INIT_2` first, then INIT_2 metadata/configs and finally the Designer append; no active INIT_3 raw, evaluation outcome, peer analysis, model loading/inference/import, replay or server action. This section is appended only to the assigned report. Previously sealed INIT_1 config bytes are unchanged.

INIT_2 records SUCCEEDED/returncode0/passed_execution/counts_complete. It has one training start, 80 resets/physical entries/completed episodes, zero truncation, 40820 attempted/completed public interactions, 407978 physical ticks, 3200 location factors, 1308 optimizer attempts/completions, 20 PPO batches, 80 completed optimization epochs,163280 sample presentations and one final checkpoint. Ordinary/offline evaluations and branch replays are zero. Streamed all166240 progress records: consecutive sequence, monotonic counters, final agreement, exact80episode curve/reset seed schedule and sample sums pass. All20 update summaries are finite. Actor delta L2 is3.0698029568, critic0.5840851196, total3.1248752968; all finite/nonzero. Training curves are not independent evaluation or proof of benefit.

All raw file hashes, executed source files/source99f identity and exact sealed training config bytes independently match. Final record hashes to `ba2e0cc1e28ee465cf20707acee88212f94d7805ca19867ad68190d78b457bb9`. PID-linked preexec resource/affinity readbacks pass. Actual whole-process wait4CPU709.506772s, wall907.514965s, peak RSS330125312bytes are below the existing6000CPU/10800wall/2GiB AS limits. Parent accounting remains separate; no resource or training-step reserve is reset.

One checkpoint event records final=true and successful result cost_probe_only=false. Its actual bytes independently hash to `260c61b97989a3f0f3223f74395e179f410a2c6d0d3d6fd22609fb08030d91bc`, matching raw evidence and all four eval inputs. No binary deserialization was performed; the actual loader still enforces schema, final flag and expected lineage before inference.

Reconstructed all nine lineage fields by the unchanged entry rule and compared dictionary equality, not a subset. Public namespace base423841365391048704+i and ABCD×20, exact config-byte hash `3e82d59ae90a1ae7d532798e65b9be122b292ca2611cd5e1afb8ff6167feb13d`, seed-list `04257566ed03a4925f1345f442111f0101113579c5d5076587f88a8d97f3243d`, environment schedule `ceb2dfac11f110b524ca88502b00bb5a92cbe0df840281fad991b4d9a9b60e7d`, full head feature1c350f..., common source/data/public-manifest identities and INIT_2/run IDs match exactly. Metadata bytes hash to `4d98a5204e83a29b21203348250ea767eea7deda548abaab8fbb2e0fb8dd1af8`; linked raw config/result/final record/checkpoint/static-feature receipt hashes independently match actual bytes.

Each of the four INIT_2 configs retains the sealed INIT_1 API/resource/source settings, with the correct changed run ID/model/metadata/training provenance only: A-D, public DEV_1 seed284141004807626508, one normal call, ACTUAL_WALL,60000ms physical/6000attempt caps,120CPU/180wall seconds,2GiB/128MiB, zero training/checkpoint caps, one CPU/GPU0 and pending launch flag. Exact inputs point to INIT_2's full checkpoint and complete expected-lineage metadata. No probe, greedy switch, extra fit or condition is introduced.

All four exact hashes independently agree with Designer report `4d82b25f7f656db3b00ecbd99c04fb2b5483efcdda0d46d142c2adcb250ad76e`. No blocking defect found: Root may release these four through fresh gates. This remains a second training initialization on one shared dev world, not world replication or confirmation. Fixed12call allocation/reserves/deadline remain unchanged.

| Exact config under configs/v6/runtime_pending | Config-byte SHA256 | Runner canonical approval SHA256 |
|---|---|---|
| V6_LEARNED_PPO_INIT_2_V6_DEV_1_A.json | f8c6fa419e561dfb5b5c81e51f907b44152de26f45e7bb1b2c724059715b0cb6 | 5704ac9a7b000205cde8fed9f5a4670b99d4a2adb903386861b60f18506c36a2 |
| V6_LEARNED_PPO_INIT_2_V6_DEV_1_B.json | 3bb87cd10650c9425e199805f2681d147a651b6f8c3bae6a4082263df171fb58 | 190f06663cee93e58c17b0a0059645917cf1dbbc8cffa5b698b2b7d964488b1b |
| V6_LEARNED_PPO_INIT_2_V6_DEV_1_C.json | 0758e7dab2e746b21e6265982f7233a4994380f8856f9c6d7954bc68f8654037 | 366592cba3da3fa812bc26b97ec44da65af44ce7e059818cf94244f980231bfa |
| V6_LEARNED_PPO_INIT_2_V6_DEV_1_D.json | 09a148f2fc2ac747a64d06159eb6488fa3c98aff1f74c1026ad5e3c59462ec59 | f39b1a92bc5609c1651963f68aac7e1934a08897f4cb9222672c0e27c811bb16 |

## INIT_3 append and final twelve-call seal

Final decision: PASS for completed INIT_3 and PASS / EXACT STATIC SEAL for all12 prespecified PPO evaluation configs in the three tables of this report. This supersedes the earlier pending-INIT_3 scope only; original claim/resource/accounting/confirmation limits remain. Root may release the exact12 through fresh runner gates. The separately dual-reviewed31 non-PPO evaluations are outside this twelve-call seal; neither batch adds an extra training configuration or opens confirmation.

Read completed INIT_3 raw evidence before its four configs/metadata and Designer final append. No model loading, prediction, import, replay, server access, evaluation outcome, peer analysis or confirmation payload reading occurred. Only this owned report is appended. INIT_1/2's eight config byte and canonical hashes are unchanged.

INIT_3 is SUCCEEDED/returncode0/counts_complete/passed_execution: one training start,80 resets/physical entries/completed episodes, zero truncation,40995 attempted/completed public interactions,409730 physical ticks,3200 location factors,1312 optimizer attempts/completions,20 PPO batches,80 completed optimization epochs,163980 presentations and one final checkpoint. Ordinary/offline evaluations and replay remain zero. All166948 journal records have consecutive sequence/monotonic counts and final agreement; curve/reset seeds match the frozen80-episode prefix, step/update sample sums agree, and all20 update summaries are finite. Actor L2 delta3.8570807972, critic0.4095404988 and total3.8787621345 are finite/nonzero. These are training facts, not benefit or robustness evidence.

All actual raw-file, executed-source/source99f and config snapshot hashes match. Final-record SHA256 is `af6a6592b1365c17f5d1b8377c5afa2a8a3471ccda8f64997a02610119143a30`. Preexec PID-linked affinity/rlimit readbacks pass; waited CPU704.862532s, wall876.453525s, peak RSS330194944bytes are within declared6000CPU/10800wall/2GiB AS caps. The single saved event says final=true and result cost_probe_only=false. Final checkpoint hash is `87f51a8d4abb03edd9c32380f9a06b6e5388d80992b7298ebc1425f5d069e4b7`; actual bytes match all raw/metadata/evaluation references. Binary schema/final/lineage checks still belong to the authorized loader, not an invented review-time deserialization.

Independent complete nine-field reconstruction matches INIT_3 metadata exactly: config `df5eb0e824e25eaba2b0eca0aae0826ec7440a7999938808ec400b5ad325367c`, seed-list `570afda4164baf291d74611566d8ddde243fc61f79c57102378ce819fd82648e`, public base432023750319276032+i/ABCD×20, environment schedule `140ab0eb2dd0b8a81ded2d6cde0049be854ab27c4a24e7bfe0e35bddc07937ac`, full head1c350f... (not route-only), correct run/initialization and unchanged source/data/public-manifest fields. Metadata hash is `6c72d61d17a1e738d9d84398e12eb9d5bea136fe709a74838a304cb66659609e`; every linked config/result/final-record/model/static-feature-receipt hash matches actual files.

The final four configs match the previously sealed API/resource fields exactly, with correct INIT_3 model/metadata/training provenance: A-D on public DEV_1 seed284141004807626508, normal1/ACTUAL_WALL/6000attempts/60000ms,120CPU/180wall/2GiB/128MiB, one CPU/GPU0, zero fitting/checkpoint allocation. All actual inputs match final artifacts, with no probe/interruption/best-checkpoint selection. Designer final report SHA256 is `b04cf835411567baa0c7d825742323621be1fed4eaeff51610ec6b4755c2cc93`; all12 exact hashes agree with its matrix.

Independently rebuilt the complete `v6-ppo-eval-final-binding-v1` dictionary from actual bytes: all12 project-relative config paths with byte and approval_canonical_sha256 hashes, three final model hashes, three metadata hashes, full head schema and source identity. It equals the Designer's dictionary and has canonical SHA256 **`1d57f00e1f0f67fffdd883e4f204df1af372064a6f8c2c47bcdf03fc149b461e`**. This is the final12-config canonical binding seal. The alternative filename-to-{byte_sha256,approval_sha256} config-only mapping hashes to `864d8ec64e4533cad2e1b4187ee5d34ec33d33b4badf28b3b2307c04bc2f3f79`; these are different explicitly defined objects, not inconsistent digests.

| Exact config under configs/v6/runtime_pending | Config-byte SHA256 | Runner canonical approval SHA256 |
|---|---|---|
| V6_LEARNED_PPO_INIT_3_V6_DEV_1_A.json | 8566b6d808df22478aaa9ec6daa1e37e6fc832231c78f670843038415bf2d4c1 | 32c08b4b59832f881abd8ba2fe7382a0e9ceee515ed83591f3803b80ffd0c089 |
| V6_LEARNED_PPO_INIT_3_V6_DEV_1_B.json | 906c45c115d35a07650ae62b70dde6b02dc1053406fdafbe016e93e1b9888a48 | 0d632f5f4b25955a98a3b2b9ed0ef965f9de461653df5b224d157fb609308e9b |
| V6_LEARNED_PPO_INIT_3_V6_DEV_1_C.json | d28e70c03088c6ce94d7c3609a6f9ac6910becc41fd7aeaaa6629c3c00924be9 | 8a33b962dd37e9b347982fd56c8030fba3f7d0c5572f63c8d56d5371ae95cda4 |
| V6_LEARNED_PPO_INIT_3_V6_DEV_1_D.json | 66746a967d64666d4e64e93d94ad6be747131309e916cb9da2d0c29a064e1322 | 26797fcecb790bf3b31d511225e4da1cee07009bab24bdc27505eb5327a64fee |

No material blocker remains to the exact12 ordinary PPO evaluations. Preserve all three initializations/outcomes, overhead, censoring and failed attempts; no best-init filtering, new fit/condition or performance-based tuning is permitted. Three trained initializations share one dev world, not three independent deployment worlds. The110ordinary allocation,48confirmation reserve and existing CPU/start/step/deadline protections remain. No GO-CONFIRM, scale or submission conclusion follows from the training or this exact runtime gate.
