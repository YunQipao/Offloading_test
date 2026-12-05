# V6 panel preflight independent review B

Decision: PASS / EXACT STATIC SEAL for the60 ordinary configurations under `configs/v6/runtime_pending/` identified below, against unchanged source identity99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0. Root may separately approve their exact hashes, with normal runner resource/accounting/deadline gates. Five supervised templates are API-compatible drafts, not launch approvals. No full-PPO, downstream learned-policy, offline-accuracy, confirmation or scale launch is approved by this review.

## Scope and independence

Rechecked actual runner/accounting/entry/supervised APIs and inspected the actual pending config fields before the Designer report. Read only public train/accuracy/development seed manifests and source, then `work/v6/post_probe_design.md`; no development results, peer review, sealed/confirmation payload, target/module execution, replay, package operation or server access. Root confirmed the observed final design SHA256d2415000a0a5e310d517e43a0ac0a54a3f8feca2a593a50c1d695281b67bf084 supersedes its earlier handoff hash; the change was report wording only. All65 config byte and canonical hashes independently match that final report's matrix. Only this assigned new report is written. Independence is procedural; no OS identity isolation is claimed.

## Sixty ordinary configurations

The exact set is32 ACTUAL_WALL baseline cells (ALL_LOCAL/AVG_EFT/CPU_ONLY/SEPARATE × A/B/C/D × V6_DEV_1/2),16 FIXED_5MS structural cells (AVG_EFT/SEPARATE × A/B/C/D × both streams), and12 chosen-route dataset trajectories (eight TRAIN, four accuracyval). The reviewed batch comprises65 JSON files including the five templates,60 unique normal run IDs and no duplicate IDs. Three later-added full-PPO training configs are outside this report’s exact approval scope. Enumerating the required cells independently equals the actual60-file set; no missing/extra cell, reseed or payload mismatch was found.

Every ordinary config has phaseV6/kindnormal, operationeval or dataset, normal_units1, max_environment_steps6000, max_training_episodes0, max_checkpoint_writes0, inputs{}, one reviewed single process, GPU0,120CPU/180wall seconds,2048MiB AS/128MiB per-file cap, exploration budget, `.venv_v6/bin/python` and the sole reviewed entry. Their source, public seed-manifest and available proposal provenance hashes match actual files. All retain launch_authorizedfalse and pending gates; authorship did not approve them. The60 child CPU ceilings sum7200seconds. Their360000 normal step upper limits are logged ordinary interactions, not additional RL training steps and not zero-cost hidden trajectories.

Operational and structural pairs share exact public dev seeds284141004807626508 and277380394495669183. A=smooth/constant, B=smooth/variable, C=bucket/constant, D=bucket/variable is the existing source mapping. Structural fixed4+1ms is a separate paid synthetic-clock contrast. Its factorial interaction and actual-minus-fixed differences cannot be described as a measured deployment effect or pure additive inference latency: timing affects observed histories/actions as well as service. The full operational panel preserves ALL_LOCAL and the CPU-only ablation. All share causal public inputs, masks, oldest-first full-batch location decisions and the common paid radio path.

The twelve datasets match their public episode IDs, seed/regime/split, uniform/EFT mixture0.5 and FIXED_5MS clock. All fix physical cap60000ms and disable full microtick trace prospectively; decisions/per-job/workers/reports, cumulative steps/ticks and raw provenance remain. Dataset collection is one paid physical call per seed, never an uncharged label oracle. Labels are retrospective committed selected-route completion-minus-decision durations; censored labels remain null, rejected proposals excluded, and unselected counterfactuals are not invented.

## Supervised template/API check

Exactly five drafts specify lowercase model names accepted by source: mean, ewma, ridge and mlp probe/full. Every draft is one training start, normal_units0, max_environment_steps0, max_training_episodes0, checkpoint cap1, seed318598166326112495 and2GiB. MLP probe alone supplies top-level run_limits={probe:true,max_gradient_steps:4,max_train_rows:256}; the source actually performs Adam updates and requires finite nonzero parameter movement and export parity. Its cost_probe_only checkpoint is not evaluable. Full MLP uses the frozen32/16 architecture,20epochs,64batch and final fixed epoch; no fitted hyperparameter or validation-based checkpoint selection is added. Statistical fits are arithmetic mean, fixed-alpha EWMA or fixed ridge, not neural training.

Both MLP drafts have identical training_configuration={model:mlp}; actual source logical projection excludes launch seed/run limits. They are two charged starts and one model configuration, not a free probe. Distinct mean/EWMA/ridge add three configurations. Both input fields are deliberately PENDING hashes of the assembled TRAIN dataset and assembly manifest, so none of these templates passes runner input verification now. Fill actual hashes and renew exact fit review after the eight trajectory outputs exist; do not approve template canonical hashes for launch.

One nonblocking description issue remains: MEAN/EWMA/RIDGE templates say “fixed20epoch final fit” in purpose. Actual model selection and source correctly execute arithmetic/ridge operations;20epochs applies only to MLP. Correct that descriptive purpose at later finalization and rehash the templates. It does not affect or require edits to the60 sealed ordinary configs.

Deterministically concatenate only eight TRAIN outputs A1,A2,B1,B2,C1,C2,D1,D2, retaining original row order, censoring and coverage. Freeze exact input run/config/source/dataset hashes, counts and resulting dataset/metadata hashes before fitting. Accuracy/dev data cannot enter normalization or fitting. EWMA's across-episode concatenation is an explicitly fixed ordering of independent episodes, not continuous deployment chronology. Assembly CPU is administration with its actual measurement scope, not an extra simulation or fictitious measured zero.

## Future accuracy and downstream scopes

The prospective20 accuracy calls correctly charge five scorers × four held-out episodes separately; each has one exact episode ID, zero physical steps, one ordinary unit, actual immutable dataset/model hashes, and30CPU/60wall seconds. ZERO_FIT uses the stored snapshot AVG_EFT duration and does not fit; learned scorers must use final model_manifest/model_weights. Report per-episode and equal-episode aggregates in milliseconds, censoring and route coverage. Completed selected-route accuracy is conditional on behavior/selection and cannot establish unchosen-route accuracy or downstream benefit.

Prospective MLP downstream is eight matched operational cells with INIT_1 only; statistical downstream is three D/V6_DEV_1 cells; PPO downstream is three initializations × four regimes on DEV_1 only. These scopes are fixed before dev outcomes and must not expand/contract based on performance. MLP two-world spread and PPO three-init spread are different replication axes; do not pool jobs as independent worlds or claim comprehensive statistical four-regime superiority. Future exact learned-policy/accuracy configs need actual final checkpoint/input lineage and their own review; no such hashes are invented here.

## Budget and finite-training meaning check

The prospective ordinary sum is6correctness+1profile+32operational+16structural+12data+20accuracy+8MLP+3statistical+12PPO=110. Add48 protected confirmation and2 contingency to equal160; existing six are included rather than replayed. At most two additional failed ordinary attempts fit this complete plan. Preserve failures; more cannot be hidden/recounted or spend protected48. Any reduced still-unrun scope must be an explicit prospective amendment with narrowed claims.

Planned exploration starts are9: MLPprobe/full2 + three stats + PPOprobe1 + three fullPPO3, leaving9 of18, at least5 protected. Logical configurations total6: mean/EWMA/ridge/MLP/PPOprobe/PPO_full. There is no spare genuinely different algorithm/data-rule/schedule configuration. This is accounting identity, not permission to disguise a revision or ignore exact launch/data hashes.

The future full PPO schedule must choose one common H=64 or80 once from probe cost/step telemetry before dev outcomes, then freeze the three public initialization schedules and exact caps. A/B cost extrapolation with factor4 is an engineering margin and does not bound unseen C/D drain cost. Each full start cap<=240000, three<=720000 plus probe<=12000 gives<=732000 training attempts, leaving>=268000 and protecting250000. Per-episode6000 alone is insufficient:3×H×6000 exceeds the nonreserve ceiling. An aggregate-cap failure remains failed evidence, not a completed shorter fit. Full H, fit input identities and three exact logical projections need later independent review; this preflight does not seal them.

The plan's child CPU ceilings independently total34500seconds:110ordinary11520 + five supervised1080 + PPOprobe/full21900. Include real prior measured costs, target rounding/failures, parent administration and publication-tail reservations in actual admission. The runner temporarily reserves7204 parent CPU seconds for each serialized call; configured30 is not a substitute or second target charge. Root must check current budget/cache/no unresolved record, fresh resources and wall-to-deadline fit on every launch. Caps86400CPU/GPU0, reserve21600CPU/48normal/5starts/250000steps, original Dec7 UTC12:53:05 deadline and legacy177 history remain unchanged. Upper ceilings are not observed usage or throughput promises.

Confirmation remains closed. A48-call plan assumes one retained family's three fixed initializations plus three controls over eight unused cells; it cannot confirm both families without a separately reviewed reduction within budget. If MLP is retained, its two further initializations are counted future starts with the same frozen logical fitting rule before opening confirmation conditions. Familiar MLP/PPO are permitted as actual baselines without a novelty proof. No Gate3 novelty threshold is introduced.

## Exact ordinary seal and template draft identities

The following matrix is recomputed directly from current config bytes. Byte hash covers the complete stored file; approval hash is canonical JSON excluding only label, exactly as the runner computes. For the60 ordinary files, canonical SHA256 of the filename-to-{byte_sha256,approval_sha256} mapping is28a2c1c29a12c4756e88ea93176bf31e8d2d16a43c411a02c98c0f24d7aade1d. The separately hashed five-template mapping iscfb1154cf5ba1b83205b853a849015e2e224dcd208b6ca2472413fe1f0caa6e1 and identifies drafts only. Actual complete flat source-plus-lock canonical hash independently remains99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0; no source/module was imported to compute it.

Root alone controls approvals/allocation. This review supports single_process_reviewed=true for these unchanged inspected source paths and exact60 ordinary configs; it does not open a gate, certify outcomes, authorize future templates or relax reserves. New or changed bytes require renewed exact review. No material blocker was found to the60 ordinary calls proceeding through those gates.

## Exact 60 ordinary configurations

| Filename under configs/v6/runtime_pending | Byte SHA256 | Runner canonical SHA256 |
|---|---|---|
| V6_ACCURACY_A_1_DATA.json | 0eee9c21b7ff5ea8af4f03e3b57268d0b9cff92d4fee1a70726a14a3def342b7 | 0ae3689af8dff2f1c6c797ab96994cd0bf53191cac9a2e5df5b0b6857859fdd5 |
| V6_ACCURACY_B_1_DATA.json | 8ff9f4b8c6e2fcfd73b0775adc7b0d61552941c41d6e5051c08fb9429b7def32 | 741af84442a1bfada3e4f5fb4bddd9ba133d8804209f202d7048db16de19afd4 |
| V6_ACCURACY_C_1_DATA.json | c9200381a0c8c9844f738bdb6e2d0bc74de88b35ecfd9f5548a023333ff65274 | 61bb10149e15793f6f8f26631de2feab1c1e960b505c88f6aa6335703e5206f9 |
| V6_ACCURACY_D_1_DATA.json | 2a2c721925292310e1456ec06ed018f1c75128acd9840dfb2be8cc02bccc0241 | b499d2f36d99bc3ee7c8f9a9ef81840445da2838869d18c96b608e38014e479e |
| V6_OPERATIONAL_V6_DEV_1_A_ALL_LOCAL.json | 0924657267e36221997edebb1c65be6e74ece61641483f1e6ab27bee020a80f3 | 03aa9dff7792e5889290a2e8909cb5b04aeafbee39896a32624ebc9e9be5a6cf |
| V6_OPERATIONAL_V6_DEV_1_A_AVG_EFT.json | a5f809ce031807cf04f9a2181793ce4356196e7964ac00b7da257dc11b78d233 | 90f24c6148d768ef86da7298aa774e39e8f6c4aff587e66a63091070970e9a53 |
| V6_OPERATIONAL_V6_DEV_1_A_CPU_ONLY.json | 16128b1584f4fa82805baecccff0491b29e8a6adabc26d05ed7a34d37ae2d7c9 | d7174eac03ad599a08bcd2e5549334a9d4d523c9f820659e660388353bc73f0d |
| V6_OPERATIONAL_V6_DEV_1_A_SEPARATE.json | 32352808b4fb94f7ccd9adad5169ae505e53a8de80b34211e8d3c19c5f4d36ad | 2167f738ed68cc81b8b75fa4c3157d7afe4fa4aaa71603594272c05beee8a83c |
| V6_OPERATIONAL_V6_DEV_1_B_ALL_LOCAL.json | 4792c10d7c633e0bf2164280a2484f17a45c7293430167850deebb6c0e02c247 | e738f2f202b0a7838ad8f93053d0bb415f220194ab945c7b1af367d244348dac |
| V6_OPERATIONAL_V6_DEV_1_B_AVG_EFT.json | 37645b903c58d049f0f882765b3889a9e0db20584d70a8da183225086381da18 | c75ee86fc9c7ec3dd6954ba95b244e89789788a253202acead4e180e88490b25 |
| V6_OPERATIONAL_V6_DEV_1_B_CPU_ONLY.json | f3c74981472ae6a3a94cb41b6a49688641b50927fa993015c9daa031150e88ef | 2b17895423f968db00caa50900afa4196570f3233db479b6a46f45253b6b8124 |
| V6_OPERATIONAL_V6_DEV_1_B_SEPARATE.json | c5625c47b597722b2de74dd2c89200edc021c9ad8795680ffc05d3a920c56d3e | 58717fa594063fb13738406c30c905085fb31a9277bc6991180b34925f6580f9 |
| V6_OPERATIONAL_V6_DEV_1_C_ALL_LOCAL.json | 18d83665a971540bb7b7490a5a523297a01d1cf4b520cf410d992f0210813ec9 | 8da932f48356f3af3bb2e75ff73ac78b5d3773e8964a322cce3e45702851a6ce |
| V6_OPERATIONAL_V6_DEV_1_C_AVG_EFT.json | 3ac5f5f50750c6f6c32dec41065baca2b525fa6e2db532c1291a101bc217eff8 | 8460dd27a3e2c0b4a76c7f26692e581ddb6bcf79e1b98b6817e0383d6c88977f |
| V6_OPERATIONAL_V6_DEV_1_C_CPU_ONLY.json | bbf3d6c6835d453d75a6d44897cad8ce85b3140dd07b6a1770a7b4682d662632 | 5a0870e28997be3be544ffa169f6b76a5f719164c8d8c8307e05d7657c94558a |
| V6_OPERATIONAL_V6_DEV_1_C_SEPARATE.json | 66bcbffc9e5ca0b835e43b98730f20869b3bfc047a3ed0abdf1e35ccb6b0a6a2 | 53b937a012dc805e77615de15ed3f6f7d0ad0c9a975a467e140aa536efe9fcaa |
| V6_OPERATIONAL_V6_DEV_1_D_ALL_LOCAL.json | 750172ba4bab144f162bb5411e6d2ff541e1f8158a1199f29150a499620f138e | 54896350d6b27d8d9dd99210efd7ca7364160720e182bed467ed4697ef03f2d3 |
| V6_OPERATIONAL_V6_DEV_1_D_AVG_EFT.json | 98c0a84b4ec9092bd60deda80851ed5c16102c0e3a74720d3e04b548793e288c | 8cffa4aa1a578d567395f3abed21dd7581f3eedd16c25ee465b9d8eacb974795 |
| V6_OPERATIONAL_V6_DEV_1_D_CPU_ONLY.json | 2b5ded76f4d5ff9f2a86dcab136e5a4ad0ae603d7aaa4b1288757b79703703a0 | 303e3951ec0c2fff2c621365fcdb5f0706c5fec6b8f85e0068f9bdbc1b283371 |
| V6_OPERATIONAL_V6_DEV_1_D_SEPARATE.json | 6fbb00b213332e694d7f9f76552fea17247431b2b52b3ec7a0dfcb6a03fa63f4 | e758f79951b63757468d797753e2e7e9cc624f16a779a2a33393f8ba80d9886b |
| V6_OPERATIONAL_V6_DEV_2_A_ALL_LOCAL.json | 832a768a90c79d6eedd4fd33765910e0422b90c49a8209d5e0e177b7ee573a77 | 5b8bbe601998808c0fa73df61ed1200dad2f69f9e88dba6703d247fc89f847bb |
| V6_OPERATIONAL_V6_DEV_2_A_AVG_EFT.json | fbd84c89d1fff5d1f640865a43a1cd4fd5f316ebf18caa022dd097b825cbcdde | 50cdce66c516d9f6f8c33d6714708c4dc04c84aaf1a225093a82a8205438b11b |
| V6_OPERATIONAL_V6_DEV_2_A_CPU_ONLY.json | 0225236c4edeb64b20b2062a00aa6ee95fa3b69a8e5197e9fc7ea88fecccedbe | e8eab17fc3c32672d79a320f192b7f7ec24ef60c275f1356ee008df15d7d1e40 |
| V6_OPERATIONAL_V6_DEV_2_A_SEPARATE.json | b74684f3dde944635d056db39b7997921b38a78f70be6e1e7e6478b41167b836 | f7165384dd386f138c84899116c68cc5e8b3369b7bb24aaa0c13a765b3ddaaa1 |
| V6_OPERATIONAL_V6_DEV_2_B_ALL_LOCAL.json | b4c55d5002faba84ed34b1c1c1a034bda62069b0c56b29dff2f1a1cf85b8ea29 | 1de6d0de8a637907e24b710ccd6ee41a1afc3c9bb2d526ac8d1d39132157f88a |
| V6_OPERATIONAL_V6_DEV_2_B_AVG_EFT.json | 2eef278d8e831f595fa60af72357bf2881795291513965e7da8b74a81149d087 | 59b0d093857c43cb1f51bc43c041601169eb0ce827436c1c9d5008da22516e06 |
| V6_OPERATIONAL_V6_DEV_2_B_CPU_ONLY.json | ee8dbd2a3c041a554d4bd9aa79c68998b5dc2834d406701810600e11329d669d | 3c55cdd8b74aa3bcf07c783f2d4b733a0a7cd4d4e00dc8be631cfe4c234dab91 |
| V6_OPERATIONAL_V6_DEV_2_B_SEPARATE.json | 96017f2d563ddbe3fd08d01aad7ebe014f13b30bda88e27aa502218b6d61e973 | 1d20b203a4eae65d14b72d75999b45b8bf96d08761e9463c99c07ec3ae90bf3d |
| V6_OPERATIONAL_V6_DEV_2_C_ALL_LOCAL.json | 186688bc17b2d890d6259c1c62c8264d0a6037aedb12de523bf935d8e40879d0 | f75a516a5a024351d20bf574b077c07c30d870d99eec4473a75a3b95f11574ba |
| V6_OPERATIONAL_V6_DEV_2_C_AVG_EFT.json | 9bd7c6cb57f56fb77749af2bf36c07e99a7fa3a33ed11afa4c27e604f537c8a9 | 7b85042d4dde4475ea82b389345e3511811d732c6212b286f9a0d3dd9a97494c |
| V6_OPERATIONAL_V6_DEV_2_C_CPU_ONLY.json | bdf6256a3f4f3720aa6a1ec93ccb146d11bec2010c0e30666403c28fdbcb0fb5 | dc7344e7354c38047ce9daf9c1eb3e24eeb6021539778d8693f18b981e794c95 |
| V6_OPERATIONAL_V6_DEV_2_C_SEPARATE.json | 9535ff8bb382e6b660406b6220a8da9008bfe468bdffcff3db6de52dcb32da5b | 54a842ef2b28fc0018e000015b2d699d8671ab56c376123c4d5a896daf4f7e08 |
| V6_OPERATIONAL_V6_DEV_2_D_ALL_LOCAL.json | 99a562dafb5ecf0ebfebceefad4f55716d77561bbf607cc8aba8d12aa44e7ed5 | ec32b49d3b3148b9dc95d388dd48c553bf6e5af663fb7639c4e7d3f562d4aa1a |
| V6_OPERATIONAL_V6_DEV_2_D_AVG_EFT.json | 3279d513a8b0224b38eb06c4fe176376a9cdbcaa954c198bd74fa6d46f8ff9e9 | 666347ddc25ed31912d2e9189893ad491998620c1a40212efb670a58a41111d3 |
| V6_OPERATIONAL_V6_DEV_2_D_CPU_ONLY.json | 4440931a0cca2d16077741f2cdc3cd1aaa1867d1d47c908a73c8438ccbf5c54c | 358dc3757610828e02b54767c178db5b9add9e7b20d69bba1359c777b2450122 |
| V6_OPERATIONAL_V6_DEV_2_D_SEPARATE.json | 5928259983e30b767d3026670b470de6ce37202a9005b0804034c9f284752d87 | b69dc6f4e7785cd4d031234ad392bfaf38b9facd77f4cb13e3c566834eb68b85 |
| V6_STRUCTURAL_V6_DEV_1_A_AVG_EFT.json | a4a9672608d6d4fc683f7821d11bbd46530b5592f9ae5c463c4dd3d7b07237dc | 3d6aea30dffaefcfab051f5108e127ce96412dc34bb0e8f1f52e8d219e98b7d6 |
| V6_STRUCTURAL_V6_DEV_1_A_SEPARATE.json | 08742442640f2637c2f84e1642559ff5078d371aa127b77a82af18e72df61cc1 | 960617416f3f93e3fb990f5dbcef6998ff1ed0e1473a36c1f68557fff7ef8e2e |
| V6_STRUCTURAL_V6_DEV_1_B_AVG_EFT.json | f19657493d70204e4cd7d1d5112922f200623a0cf2aa1c3aecb8a294a9ea883d | 1e1ef6680f5204ec94feb7a104a0cc3abe381ca0f46699501fbe98998c6a68d6 |
| V6_STRUCTURAL_V6_DEV_1_B_SEPARATE.json | c1b1e6ad07600cdc586046bad693a26de538b25b0ebd944de6e061def864020c | 94f4ccec191da3a5b6159b67aaa0072d2d45e4396bc824acd3a91476ac73b9ef |
| V6_STRUCTURAL_V6_DEV_1_C_AVG_EFT.json | 1cb8ac852128d30eb1f18b119a877e89402e20d818b7e95f81b53e2930ed0831 | 9b79e3777917cdc2973acf7470c4d4f0b27962b08e6984c301bbfa116de9cc7b |
| V6_STRUCTURAL_V6_DEV_1_C_SEPARATE.json | ee706ce152621b4b51a438263f04538f8d44aeaa68d5fc1a134c52f32b047a39 | efd3583f152bfe0792b4549022b5616ecb27fda9c9434f5980227af78c9a5cf1 |
| V6_STRUCTURAL_V6_DEV_1_D_AVG_EFT.json | cbe6bbfc3cd43bec516294afefd44428687e5ca27e057909310f8786daf8b8c6 | 5618d77a783c0e2f2e5680650dce6d135caed69e5c444cd1a28612752cf6986b |
| V6_STRUCTURAL_V6_DEV_1_D_SEPARATE.json | 3c0ae1280c94198af86005b4280f0bf4f7c76747e9693f10a7e2ef64bd5a4b85 | c28a9032def8bb6e9d253e4a1b55acc537a1c07f675f0c5214f090089a5ef6be |
| V6_STRUCTURAL_V6_DEV_2_A_AVG_EFT.json | 8ce8f8ae8f022ca9cf26f12588bf15d38a74a749a58f32f4bf0a916080aa0f4c | 42d144580f2193de5b45385b82ba67f78252b8780472a4d98d15a28eb49c9f20 |
| V6_STRUCTURAL_V6_DEV_2_A_SEPARATE.json | 6b9f869db3181d231384eb4091a0f2ff79741f0a923430217fb55385ba6e3787 | 35ba4aad895d5a4fcb30725aaf541ccc742e10e86f466907c55119dccdc4cd5a |
| V6_STRUCTURAL_V6_DEV_2_B_AVG_EFT.json | ecd76662c52a182341c65150b79631385b43e86199af1e58b2d5f1314d509928 | 85a5fd745da0e68401439c5e2e85cdbed9e9427ae1372c72a449e96c7d834b18 |
| V6_STRUCTURAL_V6_DEV_2_B_SEPARATE.json | a663f642cb39e8076ed0a5effebeefe5e31a7580a978150d2c1a85104db4d9e1 | 43b7824b41358d8f77fdb974a88faaf1e15b690deeecc624493d350bea95f4a9 |
| V6_STRUCTURAL_V6_DEV_2_C_AVG_EFT.json | 4b50e4f9153ea3a9347d65085f269fb23f8efc18239029e6dcb45e62621a877b | 0db842f2d2f537ee6a6c8c32fe14238b87d436fcc537c914fd7f7d3495c472b2 |
| V6_STRUCTURAL_V6_DEV_2_C_SEPARATE.json | f2cbbdeeef0a4c302aacdc39f2f19c4cfd2f86d2aee28c996556c55850fe94f3 | 3299ed6e5c6c91099335470ed4365c69ed468bdef1496ee9270a6318f0aad176 |
| V6_STRUCTURAL_V6_DEV_2_D_AVG_EFT.json | de1d51e7f2d06bab903c4586441e2b6a1ee5a578cd51393eaea9515d0fcc8eaf | 3ff2f46f0baabc8c7a71e1b6069fcf00c7ba9a2f6638412a1089c16a26702934 |
| V6_STRUCTURAL_V6_DEV_2_D_SEPARATE.json | d741774d37285e74463dfdd707e89213cb06dd9e9f1ab93ff4389faecbeae36b | 0522e34959f8277f1a57ebd7c1ad0a54eda20dd8f1b9f44ca633798608fe07cb |
| V6_TRAIN_A_1_DATA.json | a51e758ac669e43015cd06919211b94aad59d7caa78cff92893e3e3f1f8c7ceb | 751d03487c8b5f795a83587aed26e2f3c1cacc72f14c3977025982069278636f |
| V6_TRAIN_A_2_DATA.json | 3d6a28897da722ec19d360a61d550c84ac4d3c09f846355ea9fbd667dde6ca61 | 3a6b173f9507e37d74362213cb0d97a5b4fd04bdcafd075bb9fb7280633870a3 |
| V6_TRAIN_B_1_DATA.json | b29a1a613e97b3fe75e31ce3a108e084753dbda8d8fbb014e9813e1c4d2e1096 | 134153216cf1c6b20ea65c4c078ce18b02d6fa2e6fb2575a22a2658f0599f866 |
| V6_TRAIN_B_2_DATA.json | accf6fa68f547d88af2f2ff7a7de29f75dc3c9b4f77a15a8cde968e52e3b0fc2 | a35be7eff8a0925dbd8b6aa8199378f2a09b28061aba3b82e8f261bfbbfd5f16 |
| V6_TRAIN_C_1_DATA.json | 4870c75fd949f883497d58706b565dec26fc6013f36ae8925c4cecf86fde951d | d97b51051fda93ed0f84b206a79886b2aa34bedcd780cbda4eaa39bf698046d3 |
| V6_TRAIN_C_2_DATA.json | 6632d3db4085a178679b7ed714c00f6624a72397e1e2e47ec272d33faf6d97f4 | c720c5c3bfe63d20d3ebc659fc42339e5a927e2cbf028eb3ee3ebdbf4623fcd2 |
| V6_TRAIN_D_1_DATA.json | b704d3a970a12bbbd472057c4a257b32e0fb1503e9bcdf55cd5dd6570786a83a | 72dd4f1f8cf5c1ec26ccb23bc79c18ecdf71eca6db2a7a057b3498c4485d56c3 |
| V6_TRAIN_D_2_DATA.json | 40675a6b906b649efa928a86a47159622543a291c0fec9851a090011d406fe40 | 3d803fc8e0395f66f310ff1a54936d443311551e6dee94cd26d36f88f89bc853 |

## Five draft templates — not approved for launch

| Filename under configs/v6/runtime_pending | Byte SHA256 | Runner canonical SHA256 |
|---|---|---|
| V6_SUPERVISED_EWMA_FIT_INIT_1.template.json | fc4b9bd8424c26e5922691a8722ded88518e558649680edec16d219a765afce1 | 253a53a7a42f96c9dd5f4720ed97c031133cf6e2564ffe28d7ad229f36c0f9bd |
| V6_SUPERVISED_MEAN_FIT_INIT_1.template.json | eacc594f907f3e74d6d9393c6696fc26a99ecf1b14a54f0f5b2e74667fcf556a | 49baa36b443d5f9f396817093ef0a06df502284fabb5d294994213e84114da14 |
| V6_SUPERVISED_MLP_FIT_INIT_1.template.json | 3aac0d190f91186279554b24b8a4f9620dbdae936f153bbc7b860beabfbb263d | b8910dbb0e552eff1d92a4e44fe280844130e461bb02b394f2a11d0a9c1914fa |
| V6_SUPERVISED_MLP_PROBE_INIT_1.template.json | e84f4887bf31b2a3d8177176b57476d030d6a28bf5fb3d862fcc3c649b44ea0f | 4ce6dec7380e03a4f208aa638ba6fb710a72fc7d5d493dacb0927fa2676761bd |
| V6_SUPERVISED_RIDGE_FIT_INIT_1.template.json | 68efd0b03ba61fd6a97b2a7e8e50c0ae67b7c825eaddd1fa4cc7152d117f8ea5 | 9e32a403248cb3cedc1359368bcf6fb0c6b57d2d777661d98f93e5bbb8284ce0 |
