# V6 PPO evaluation binding — completed final checkpoints only

The fixed design remains three independently trained initializations × A-D × public V6_DEV_1 (12ordinary calls); only the four INIT_1 configs are presently bound. INIT_2/3 configs and metadata will be appended only after their actual final checkpoint bytes exist. No pending/model-hash placeholder is approved. No earlier31learned evaluation config/report is overwritten. All new launch flags remainfalse, with fresh independent exact review and Director execution approval still required.

This author inspected only permitted training receipt/config/public-schedule/feature-schema metadata and streamed checkpoint bytes for hashing. No model/weights were loaded, no project source was imported/executed, no prediction/evaluation/fit/server operation occurred, no development outcome analysis or held-out seal was read, and no source/budget/gate changed. Raw training returns, per-job performance and other development results were not analyzed.

## INIT_1 final checkpoint qualification

Raw full-training run `V6_PPO_FULL_INIT_1` records SUCCEEDED, passed_execution=true,80complete episodes, zero truncation, positive optimizer updates and finite nonzero parameter movement. Its operation is train_ppo, checkpoint metadata is cost_probe_only=false, and unchanged entry source invokes save_checkpoint(final=not probe,evidence_only=probe). Stored config/source/input snapshots report unchanged. Checkpoint path is `results/v6/raw/V6_PPO_FULL_INIT_1/result_artifacts/checkpoint.pt`, SHA256 `3d2c8a478d8d8ac78d80ca0840ac8f042c4627c00cbba4480086c0fcd80b1790`, matching the actual streamed bytes, result evidence and final_record.raw_hashes. This is the final full-training artifact, not probe_checkpoint.pt or interruption evidence.

Binary checkpoint contents are not opened here. At separately authorized evaluation, unchanged load_frozen_policy must verify its actual schema, final_fixed_checkpoint=true, immutable hash and every expected lineage field before inference. The successful non-probe receipt plus reviewed save logic supports preparation; this author does not invent a direct binary-flag inspection.

## INIT_1 complete expected lineage and metadata

The complete nine-field dictionary below reproduces v6_entry.ppo_one exactly: start from training_configuration.lineage and add actual stored config-byte SHA, public FEATURE_SCHEMA_HASH, actual training run ID, public initialization ID/manifest hash, and SHA256 of canonical sorted compact JSON for result.evidence.public_training_schedule.episodes. No incomplete subset or hand-selected provenance keys is used. The80-episode schedule was also checked against public INIT_1 namespace seed_base+i and ABCD cycle, and seed-list digest against the raw training config.

```json
{
  "config_sha256": "cb6899374c4dfd995a2e4704fc19f57daa3e6ce89da6132a4a955593d59639c4",
  "data_sha256": "2b93f6cb76dfe9017dbd2ed717a26be86c1eb23983225b6bfb74512a17123a60",
  "environment_schedule_sha256": "8badb3f8d66268a66deece98e0649966bfe205ba81d256c2193966b695b739e3",
  "feature_sha256": "1c350f5a88fab087543016e17510ecbdb58cccfef843fe288dd4c697507475ee",
  "initialization_id": "V6_INIT_1",
  "run_id": "V6_PPO_FULL_INIT_1",
  "seed_schedule_sha256": "57a40dd6059c3648a445e865408ab623531799f5e03107ab935adc7f994ae434",
  "source_sha256": "99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0",
  "training_seed_manifest_sha256": "2b93f6cb76dfe9017dbd2ed717a26be86c1eb23983225b6bfb74512a17123a60"
}
```

Metadata file: `results/v6/derived/V6_PPO_EVAL_METADATA_INIT_1.json`, byteSHA256 `e1e40b379f7a0ba472cff992d4e69dce208539afda26754d2a6fffc8d639fb45`. Its top-level lineage field is what policy_for/metadata(inputs) supplies to load_frozen_policy. Other metadata records identify the actual model, raw training config/result/final record and static feature receipt; no predictions or deployment features are added. Metadata is immutable input data for the reviewed runner, not a new training configuration.

The exact public FEATURE_SCHEMA_HASH is the head schema `1c350f5a88fab087543016e17510ecbdb58cccfef843fe288dd4c697507475ee`, not route-only hash `e3c251290e150add7f8d6f07c78e8ffa5b8e4ce736c1800579da51c68e89b8c9`. It is taken from `research/v6/public_feature_schema_static_receipt.json`, whose public schema dictionary was byte/canonical-hash checked without importing the feature module; source bytes match that receipt.

## INIT_1 four exact pending calls

Each config has operation eval, kind normal, one ordinary unit, public V6_DEV_1 seed284141004807626508, policyPPO, ACTUAL_WALL, physical cap60000ms, public-step cap6000, CPU120s/wall180s, memory2048MiB/file128MiB, training episodes0/checkpoints0, one logicalCPU/GPU0, frozen source `99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0`, and inputs model plus metadata with actual byte hashes. No fit, hidden checkpoint test, extra episode, greedy-policy switch or best-model selection occurs. Stochastic evaluation RNG remains derived by the frozen source from the same development seed; each init is a separately trained model, each regime a separately charged physical call.

|Config path|Regime|Stored config-byte SHA256|Canonical approval SHA256 excluding label|
|---|---|---|---|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_1_V6_DEV_1_A.json|A|`0a9ab7b660bb1325b78a644696757eb5d2d04f7c70ff8744a9d4d6ce4d65fca7`|`934269d45b12d976c6cf40f596a3b3773811f85c99baefa11f6aee4d867d28ee`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_1_V6_DEV_1_B.json|B|`fed49d889087506906a29dea395aa664544b3858af865ee3be0f0643bcc94b38`|`ba77fbb58decfc4f1b74f7518169a1148c40f8755ff92c04553b2e5fedae184d`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_1_V6_DEV_1_C.json|C|`3cb8283a5cb5bced0798bf96ded7af46f4dbf26f64d2e6b779e30e0c15e33289`|`61880816623e383f0b1bae7b971552b578b657308c31543d9136cc05641f1976`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_1_V6_DEV_1_D.json|D|`43feb10f1296a1ef3ec52995856f8aed768f8190d5fbb8b80c9d068325606db6`|`6d219441128d394fe15bbb9d813e0590e3b5e6e5436b1e4102e1ece93f8a16bb`|

## Claim limits and later initialization binding

These four cells support paired operational comparisons to the already prespecified mature-control cells on the same V6_DEV_1 world and A-D regimes. One completed initialization cannot establish training variance or world robustness. Only after the other two fixed models exist will the remaining eight already planned calls be bound in the same way; no outcome chooses a replacement initialization or checkpoint. The full three-init panel separates training variability from one shared development world, with no independent world replication inside this PPOdevelopment panel. All unfinished/censored/failed calls and actual controller cost remain evidence. No large-sample test may treat within-world jobs/regimes as independent random worlds.

The110ordinary allocation and protected48confirmation calls/CPU/start/step reserves remain unchanged. This binding neither opens confirmation nor supplies GO-SCALE/submission evidence. Actual runtime model load, final flag/lineage checks and resource enforcement belong to the separately approved runner. JSON/schedule/hash/source-text verification here is not model execution.


## INIT_2 append — eight PPO evaluation configs now bound

This appendix updates the original four-config readiness statement: INIT_1 and INIT_2 now each have four exact pending A-D/V6_DEV_1 calls. INIT_3 remains unbound until its actual final checkpoint exists. All original INIT_1 config/metadata bytes and all earlier31non-PPO configs/reports remain unchanged; this report is appended only. No development outcome analysis, source import, checkpoint/model load, predict/fit/evaluation, server operation or source/budget/gate edit occurred.

Successful full-training run V6_PPO_FULL_INIT_2 has80complete episodes, zero truncation, positive optimizer updates, finite nonzero parameter movement and non-probe checkpoint receipt. Actual checkpoint `results/v6/raw/V6_PPO_FULL_INIT_2/result_artifacts/checkpoint.pt` has SHA256 `260c61b97989a3f0f3223f74395e179f410a2c6d0d3d6fd22609fb08030d91bc`, matching result evidence and final-record raw hashes. Stored source/input/config snapshots report unchanged; source remains `99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0`. Per reviewed source, train_ppo saves final=true; the binary final_fixed_checkpoint flag and full lineage must still be verified by load_frozen_policy at separately authorized execution, not by an invented model-load check here.

Metadata: `results/v6/derived/V6_PPO_EVAL_METADATA_INIT_2.json`, byteSHA256 `4d98a5204e83a29b21203348250ea767eea7deda548abaab8fbb2e0fb8dd1af8`. The complete nine-field lineage is reconstructed with the exact same entry formula as INIT_1; actual stored config-byte digest, public INIT_2 seed prefix/80episode schedule, public manifest bytes and static head schema were independently checked as data.

```json
{
  "config_sha256": "3e82d59ae90a1ae7d532798e65b9be122b292ca2611cd5e1afb8ff6167feb13d",
  "data_sha256": "2b93f6cb76dfe9017dbd2ed717a26be86c1eb23983225b6bfb74512a17123a60",
  "environment_schedule_sha256": "ceb2dfac11f110b524ca88502b00bb5a92cbe0df840281fad991b4d9a9b60e7d",
  "feature_sha256": "1c350f5a88fab087543016e17510ecbdb58cccfef843fe288dd4c697507475ee",
  "initialization_id": "V6_INIT_2",
  "run_id": "V6_PPO_FULL_INIT_2",
  "seed_schedule_sha256": "04257566ed03a4925f1345f442111f0101113579c5d5076587f88a8d97f3243d",
  "source_sha256": "99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0",
  "training_seed_manifest_sha256": "2b93f6cb76dfe9017dbd2ed717a26be86c1eb23983225b6bfb74512a17123a60"
}
```

The four INIT_2 calls retain policyPPO/ACTUAL_WALL, development seed284141004807626508, A-D,60000ms physical cap/6000public attempts, CPU120s/wall180s,2048MiB/file128MiB, normal_units1, training/checkpoint caps0, GPU0, source99f and launch_authorized=false. Immutable inputs are the actual INIT_2 model and metadata bytes; stochastic evaluation remains unchanged. These cells were chosen prospectively, with no new condition, seed, checkpoint selection or budget.

|Config path|Regime|Stored config-byte SHA256|Canonical approval SHA256 excluding label|
|---|---|---|---|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_2_V6_DEV_1_A.json|A|`f8c6fa419e561dfb5b5c81e51f907b44152de26f45e7bb1b2c724059715b0cb6`|`5704ac9a7b000205cde8fed9f5a4670b99d4a2adb903386861b60f18506c36a2`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_2_V6_DEV_1_B.json|B|`3bb87cd10650c9425e199805f2681d147a651b6f8c3bae6a4082263df171fb58`|`190f06663cee93e58c17b0a0059645917cf1dbbc8cffa5b698b2b7d964488b1b`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_2_V6_DEV_1_C.json|C|`0758e7dab2e746b21e6265982f7233a4994380f8856f9c6d7954bc68f8654037`|`366592cba3da3fa812bc26b97ec44da65af44ce7e059818cf94244f980231bfa`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_2_V6_DEV_1_D.json|D|`09a148f2fc2ac747a64d06159eb6488fa3c98aff1f74c1026ad5e3c59462ec59`|`f39b1a92bc5609c1651963f68aac7e1934a08897f4cb9222672c0e27c811bb16`|

Two completed initializations still share only one PPO development world; do not claim world replication or confirmation. The fixed three-init12call plan and protected confirmation resources remain unchanged. JSON/metadata/schedule/byte-hash validation is not model execution.


## INIT_3 append — all twelve PPO evaluation configs now bound

This final appendix supersedes earlier readiness counts: all three actual final checkpoints now have their four prespecified A-D/V6_DEV_1 pending evaluation calls. INIT_1/2 configs and metadata are byte-unchanged; only four new INIT_3 JSONs, new INIT_3 metadata and this appended report content are authored. No performance analysis, checkpoint/model load, source import, predict/eval/fit/server operation, held-out-seal access or source/budget/gate edit occurred. No evaluation result selected any file/cell.

Successful full-training run V6_PPO_FULL_INIT_3 records80complete episodes, zero truncation, positive optimizer updates, finite nonzero parameter change and a non-probe final checkpoint receipt. Actual file `results/v6/raw/V6_PPO_FULL_INIT_3/result_artifacts/checkpoint.pt` SHA256 `87f51a8d4abb03edd9c32380f9a06b6e5388d80992b7298ebc1425f5d069e4b7` matches result evidence and final_record.raw_hashes; source/input/config snapshots report unchanged. Frozen hyperparameters and public80episode INIT_3 namespace prefix/ABCD cycle match their original declarations. Source remains99f; public head schema remains1c350f. Binary final_fixed_checkpoint/schema/lineage checks remain enforced by unchanged load_frozen_policy during separately authorized evaluation; no direct binary inspection is invented here.

Metadata: `results/v6/derived/V6_PPO_EVAL_METADATA_INIT_3.json`, byteSHA256 `6c72d61d17a1e738d9d84398e12eb9d5bea136fe709a74838a304cb66659609e`. It includes the actual checkpoint, raw config, raw training result and final-record path/byte hashes, plus the static public feature receipt. Complete expected lineage follows the exact unchanged entry formula:

```json
{
  "config_sha256": "df5eb0e824e25eaba2b0eca0aae0826ec7440a7999938808ec400b5ad325367c",
  "data_sha256": "2b93f6cb76dfe9017dbd2ed717a26be86c1eb23983225b6bfb74512a17123a60",
  "environment_schedule_sha256": "140ab0eb2dd0b8a81ded2d6cde0049be854ab27c4a24e7bfe0e35bddc07937ac",
  "feature_sha256": "1c350f5a88fab087543016e17510ecbdb58cccfef843fe288dd4c697507475ee",
  "initialization_id": "V6_INIT_3",
  "run_id": "V6_PPO_FULL_INIT_3",
  "seed_schedule_sha256": "570afda4164baf291d74611566d8ddde243fc61f79c57102378ce819fd82648e",
  "source_sha256": "99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0",
  "training_seed_manifest_sha256": "2b93f6cb76dfe9017dbd2ed717a26be86c1eb23983225b6bfb74512a17123a60"
}
```

## Final twelve-config exact matrix

All twelve use ACTUAL_WALL/PPO, V6_DEV_1 seed284141004807626508, normal_units1, CPU120s/wall180s,2048MiB/file128MiB,6000public attempts,60000ms physical cap, training/checkpoint caps0, GPU0 and launch_authorized=false. These are twelve distinct physical calls, not a batched unit. Existing31non-PPO calls plus these12 comprise the exact43evaluation calls planned after the67ordinary prerequisite/control/data calls, totaling110. Neither the110plan nor protected confirmation resources is expanded.

|Config path|Stored config-byte SHA256|Canonical approval SHA256 excluding label|
|---|---|---|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_1_V6_DEV_1_A.json|`0a9ab7b660bb1325b78a644696757eb5d2d04f7c70ff8744a9d4d6ce4d65fca7`|`934269d45b12d976c6cf40f596a3b3773811f85c99baefa11f6aee4d867d28ee`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_1_V6_DEV_1_B.json|`fed49d889087506906a29dea395aa664544b3858af865ee3be0f0643bcc94b38`|`ba77fbb58decfc4f1b74f7518169a1148c40f8755ff92c04553b2e5fedae184d`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_1_V6_DEV_1_C.json|`3cb8283a5cb5bced0798bf96ded7af46f4dbf26f64d2e6b779e30e0c15e33289`|`61880816623e383f0b1bae7b971552b578b657308c31543d9136cc05641f1976`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_1_V6_DEV_1_D.json|`43feb10f1296a1ef3ec52995856f8aed768f8190d5fbb8b80c9d068325606db6`|`6d219441128d394fe15bbb9d813e0590e3b5e6e5436b1e4102e1ece93f8a16bb`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_2_V6_DEV_1_A.json|`f8c6fa419e561dfb5b5c81e51f907b44152de26f45e7bb1b2c724059715b0cb6`|`5704ac9a7b000205cde8fed9f5a4670b99d4a2adb903386861b60f18506c36a2`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_2_V6_DEV_1_B.json|`3bb87cd10650c9425e199805f2681d147a651b6f8c3bae6a4082263df171fb58`|`190f06663cee93e58c17b0a0059645917cf1dbbc8cffa5b698b2b7d964488b1b`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_2_V6_DEV_1_C.json|`0758e7dab2e746b21e6265982f7233a4994380f8856f9c6d7954bc68f8654037`|`366592cba3da3fa812bc26b97ec44da65af44ce7e059818cf94244f980231bfa`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_2_V6_DEV_1_D.json|`09a148f2fc2ac747a64d06159eb6488fa3c98aff1f74c1026ad5e3c59462ec59`|`f39b1a92bc5609c1651963f68aac7e1934a08897f4cb9222672c0e27c811bb16`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_3_V6_DEV_1_A.json|`8566b6d808df22478aaa9ec6daa1e37e6fc832231c78f670843038415bf2d4c1`|`32c08b4b59832f881abd8ba2fe7382a0e9ceee515ed83591f3803b80ffd0c089`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_3_V6_DEV_1_B.json|`906c45c115d35a07650ae62b70dde6b02dc1053406fdafbe016e93e1b9888a48`|`0d632f5f4b25955a98a3b2b9ed0ef965f9de461653df5b224d157fb609308e9b`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_3_V6_DEV_1_C.json|`d28e70c03088c6ce94d7c3609a6f9ac6910becc41fd7aeaaa6629c3c00924be9`|`8a33b962dd37e9b347982fd56c8030fba3f7d0c5572f63c8d56d5371ae95cda4`|
|configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_3_V6_DEV_1_D.json|`66746a967d64666d4e64e93d94ad6be747131309e916cb9da2d0c29a064e1322`|`26797fcecb790bf3b31d511225e4da1cee07009bab24bdc27505eb5327a64fee`|

## Final input/config binding seal

Canonical SHA256 of the following exact seal object is `1d57f00e1f0f67fffdd883e4f204df1af372064a6f8c2c47bcdf03fc149b461e`. Canonical means sorted compact JSON with allow_nan=false and UTF-8 encoding. This is a binding/integrity receipt for fresh A/B exact review, not launch authorization. Config byte digests, runner approval digests, actual metadata byte digests and actual model byte digests all match the local immutable files; all nine expected lineage fields are supplied for each model. The seal object excludes its own digest to avoid self-reference.

```json
{
  "configs": {
    "configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_1_V6_DEV_1_A.json": {
      "approval_canonical_sha256": "934269d45b12d976c6cf40f596a3b3773811f85c99baefa11f6aee4d867d28ee",
      "byte_sha256": "0a9ab7b660bb1325b78a644696757eb5d2d04f7c70ff8744a9d4d6ce4d65fca7"
    },
    "configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_1_V6_DEV_1_B.json": {
      "approval_canonical_sha256": "ba77fbb58decfc4f1b74f7518169a1148c40f8755ff92c04553b2e5fedae184d",
      "byte_sha256": "fed49d889087506906a29dea395aa664544b3858af865ee3be0f0643bcc94b38"
    },
    "configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_1_V6_DEV_1_C.json": {
      "approval_canonical_sha256": "61880816623e383f0b1bae7b971552b578b657308c31543d9136cc05641f1976",
      "byte_sha256": "3cb8283a5cb5bced0798bf96ded7af46f4dbf26f64d2e6b779e30e0c15e33289"
    },
    "configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_1_V6_DEV_1_D.json": {
      "approval_canonical_sha256": "6d219441128d394fe15bbb9d813e0590e3b5e6e5436b1e4102e1ece93f8a16bb",
      "byte_sha256": "43feb10f1296a1ef3ec52995856f8aed768f8190d5fbb8b80c9d068325606db6"
    },
    "configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_2_V6_DEV_1_A.json": {
      "approval_canonical_sha256": "5704ac9a7b000205cde8fed9f5a4670b99d4a2adb903386861b60f18506c36a2",
      "byte_sha256": "f8c6fa419e561dfb5b5c81e51f907b44152de26f45e7bb1b2c724059715b0cb6"
    },
    "configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_2_V6_DEV_1_B.json": {
      "approval_canonical_sha256": "190f06663cee93e58c17b0a0059645917cf1dbbc8cffa5b698b2b7d964488b1b",
      "byte_sha256": "3bb87cd10650c9425e199805f2681d147a651b6f8c3bae6a4082263df171fb58"
    },
    "configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_2_V6_DEV_1_C.json": {
      "approval_canonical_sha256": "366592cba3da3fa812bc26b97ec44da65af44ce7e059818cf94244f980231bfa",
      "byte_sha256": "0758e7dab2e746b21e6265982f7233a4994380f8856f9c6d7954bc68f8654037"
    },
    "configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_2_V6_DEV_1_D.json": {
      "approval_canonical_sha256": "f39b1a92bc5609c1651963f68aac7e1934a08897f4cb9222672c0e27c811bb16",
      "byte_sha256": "09a148f2fc2ac747a64d06159eb6488fa3c98aff1f74c1026ad5e3c59462ec59"
    },
    "configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_3_V6_DEV_1_A.json": {
      "approval_canonical_sha256": "32c08b4b59832f881abd8ba2fe7382a0e9ceee515ed83591f3803b80ffd0c089",
      "byte_sha256": "8566b6d808df22478aaa9ec6daa1e37e6fc832231c78f670843038415bf2d4c1"
    },
    "configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_3_V6_DEV_1_B.json": {
      "approval_canonical_sha256": "0d632f5f4b25955a98a3b2b9ed0ef965f9de461653df5b224d157fb609308e9b",
      "byte_sha256": "906c45c115d35a07650ae62b70dde6b02dc1053406fdafbe016e93e1b9888a48"
    },
    "configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_3_V6_DEV_1_C.json": {
      "approval_canonical_sha256": "8a33b962dd37e9b347982fd56c8030fba3f7d0c5572f63c8d56d5371ae95cda4",
      "byte_sha256": "d28e70c03088c6ce94d7c3609a6f9ac6910becc41fd7aeaaa6629c3c00924be9"
    },
    "configs/v6/runtime_pending/V6_LEARNED_PPO_INIT_3_V6_DEV_1_D.json": {
      "approval_canonical_sha256": "26797fcecb790bf3b31d511225e4da1cee07009bab24bdc27505eb5327a64fee",
      "byte_sha256": "66746a967d64666d4e64e93d94ad6be747131309e916cb9da2d0c29a064e1322"
    }
  },
  "head_feature_schema_sha256": "1c350f5a88fab087543016e17510ecbdb58cccfef843fe288dd4c697507475ee",
  "metadata": {
    "results/v6/derived/V6_PPO_EVAL_METADATA_INIT_1.json": "e1e40b379f7a0ba472cff992d4e69dce208539afda26754d2a6fffc8d639fb45",
    "results/v6/derived/V6_PPO_EVAL_METADATA_INIT_2.json": "4d98a5204e83a29b21203348250ea767eea7deda548abaab8fbb2e0fb8dd1af8",
    "results/v6/derived/V6_PPO_EVAL_METADATA_INIT_3.json": "6c72d61d17a1e738d9d84398e12eb9d5bea136fe709a74838a304cb66659609e"
  },
  "models": {
    "results/v6/raw/V6_PPO_FULL_INIT_1/result_artifacts/checkpoint.pt": "3d2c8a478d8d8ac78d80ca0840ac8f042c4627c00cbba4480086c0fcd80b1790",
    "results/v6/raw/V6_PPO_FULL_INIT_2/result_artifacts/checkpoint.pt": "260c61b97989a3f0f3223f74395e179f410a2c6d0d3d6fd22609fb08030d91bc",
    "results/v6/raw/V6_PPO_FULL_INIT_3/result_artifacts/checkpoint.pt": "87f51a8d4abb03edd9c32380f9a06b6e5388d80992b7298ebc1425f5d069e4b7"
  },
  "schema": "v6-ppo-eval-final-binding-v1",
  "source_sha256": "99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0"
}
```

The full panel supplies three training initializations in one shared development world across four regimes, not three independent environment worlds. Preserve all initialization outcomes and overhead/censoring; no best-init filtering, reseeding, new hidden test, architecture/horizon adjustment or confirmation-seal opening is authorized. Later scientific assessment and all actual model loading/execution require the independent exact gates owned by Root.
