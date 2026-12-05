# V6 resume runtime design — eight bounded calls

Prepared in the existing V6 phase, without a budget/deadline reset, source changes, target execution, package operation, server access, source import, compilation or test. Only the eight `configs/v6/runtime/*.json` and this report are authored. Native contexts share filesystem permissions; independence here is procedural, not OS isolation. No old or new sealed/reserved-confirmation payload was read. Public proposal/seed files are the source of every launch and environment seed.

## Readiness and minimal blockers

The existing entry/helper/runner already support the eight operations. No method/physics repair is proposed. Old correctness/profile proposals were incomplete runtime configs: missing `run_id`, `max_environment_steps`, and required single-process attestation. The old seven proposals also carried an obsolete contract hash. The new runtime copies supply all required fields and pin the current contract bytes (`78c35f205b3bc87abf8a7cfc8dadf8cc3ee934a3872415b7bceaa35d0f3f3fae`), public parent seed manifest (`a76b806ceb9a6f0c12b1d9fa2ef73b8c39be9d86fac15c6e978078a21a6edbfe`), and their individual original proposal bytes. Correctness/profile have no external operational inputs; their fixture/source dependencies come from the approved snapshot. PPO has exactly one immutable public training-seed input.

Director supplied the final complete41-file flat source-plus-requirements manifest hash `99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0`; all eight configs and PPO checkpoint lineage now pin it before fresh A/B exact review. The seal is `research/v6/runtime_source_seal.json`; all40Python source files remain unchanged, with the dependency lock added. The runner computes and gates its actual manifest independently; the config `source_sha256` metadata alone cannot approve source. `single_process_reviewed=true` is the Director-requested proposed attestation submitted to that fresh review, supported only by previous conditional source review until reviewers validate it. Authorship is not self-approval. `launch_authorized=false` and pending gate status remain explicit; authoritative authorization is Root's exact canonical config/source hashes and execution budget gate.

Director now reports environment/accounting reconciliation complete and final dependency/source identity supplied. Remaining launch prerequisites are Root-owned: record the supplied approved project venv, CPU-only requirements/receipt and final source/config hashes in execution metadata; ensure registry cache/hash and available capacity; obtain fresh A/B exact review; approve only exact hashes; acquire the shared lock and pass fresh Linux affinity/rlimit/resource/deadline gates. No global launch permission is implied. This report performs none of those gates and does not alter STATE, budget, LOG, source or registries.

## Exact runtime matrix

Paths below are relative to the canonical repository. Each filename is under `configs/v6/runtime/`; all run IDs have prefix `V6_RESUME_`. Every call uses one logical CPU, GPU0, `.venv_v6/bin/python`, and `scripts/v6_entry.py`. Normal calls reserve one ordinary unit each; PPO reserves zero ordinary units, one training start and one logical training configuration.

|Filename|Operation / payload|Launch seed|Public step upper cap|CPU / wall s|MiB memory / per-file|
|---|---|---:|---:|---:|---:|
|V6_CORRECTNESS_PATH_LEGACY.json|correctness path / LEGACY|0|0|60 / 120|1024 / 128|
|V6_CORRECTNESS_PATH_STEPPER.json|correctness path / STEPPER|0|6000|60 / 120|1024 / 128|
|V6_CORRECTNESS_STALL_LEGACY.json|correctness stall / LEGACY|0|0|60 / 120|1024 / 128|
|V6_CORRECTNESS_STALL_STEPPER.json|correctness stall / STEPPER|0|6000|60 / 120|1024 / 128|
|V6_CORRECTNESS_CENSORED_LEGACY.json|correctness censored / LEGACY|0|0|60 / 120|1024 / 128|
|V6_CORRECTNESS_CENSORED_STEPPER.json|correctness censored / STEPPER|0|6000|60 / 120|1024 / 128|
|V6_PROFILE_LEGACY_MATURE_CALENDAR.json|profile MATURE_CALENDAR|3819525115838345977|0|600 / 600|1024 / 128|
|V6_PPO_PROBE_INIT_1.json|probe_ppo fixed5 / A then B|318598166326112495|12000 total|300 / 600|2048 / 512|

Zero step caps for legacy/profile mean those paths have no environment step() calls; physical ticks, controller invocations and heads remain fully counted. STEPPER correctness caps are conservative upper bounds rather than claimed realized counts. All correctness and training clocks remain fixed4+1ms. Profile explicitly repeats its existing helper-enforced fixed-clock/ideal-bucket contract without changing physics. The eight child CPU ceilings total1260s, plus runner-managed parent administration and rounding reservations; these are limits, not actual CPU measurements. The runner temporarily reserves7204s per parent and releases to measured administration plus its bounded publication tail; do not count configured30s as a second charge. These calls are serialized by the project lock. Protected48ordinary/6CPUh/5starts/250000trainingsteps are not released.

## Correctness checks

Six distinct ordinary calls each enter one implementation of one fixture. Root/reviewers must compare the canonical projection SHA for each LEGACY/STEPPER pair and inspect all raw status/timing/service/reward evidence; matching implementations alone does not certify the physics. The helper retains all required jobs, complete traces, paid reports/ACKs, work conservation/readiness and holding identities; STEPPER additionally checks its complete-return identity and termination/truncation consistency. CENSORED must preserve unfinished jobs, null mean flow and its restricted lower bound; this intended CENSORED fixture status is compatible with a successful correctness helper call.

Independent hand anchor, to be checked from PATH raw records by others before learning approval: local job1 release10; descriptor delivered12; decision20; commit25; local_ready and CPU start27; CPU complete and usable37; flow27; consumed CPU10 model ms. In particular the requested27/37/27 anchor is not currently an explicit numeric helper assertion. This author neither changes the physics to obtain it nor certifies it from simulation. The separate raw inspection is a runtime gate, not a ninth hidden evaluation.

## Profile check

One call uses the exact already-seen development seed3819525115838345977 and frozen legacy MATURE_CALENDAR, ideal_bucket and fixed4+1ms clock. Inspect exclusive cProfile categories and raw result; never sum nested cumulative times or interpret profiler-inclusive cost as a comparative speedup. This is a cost diagnostic, not an optimization/revival of the old instrument or a new method test.

## Genuine PPO probe check

The public immutable training input is `research/v6/designer_public/training_seed_manifest.json`, SHA256 `2b93f6cb76dfe9017dbd2ed717a26be86c1eb23983225b6bfb74512a17123a60`. InitializationV6_INIT_1 is318598166326112495. Two exact environment seeds430095256755634176 and430095256755634177 are the original namespace prefix; regimesA andB follow the public cyclic rule. Seed-list canonical SHA256 remains `9102b9cb0a9c11d1142d8a14dfa7fb3c6f68b1a6155d21d5d909c250193b7b1b`. No fresh randomness is generated.

All original PPO hyperparameters stay byte-equivalent as JSON values: route24/global16, hidden64, Adam learning_rate0.0003, clip0.2, GAE0.95, four epochs, minibatch128, episodes_per_update4, value0.5/entropy0.01, max_gradient_norm0.5, reward_scale_seconds1. Each episode cap6000; aggregate cap12000; physical cap60000ms. The existing train loop updates at its final list element even when the batch has fewer than four episodes, so the two completed episodes cause a real final-batch update. No algorithm change is needed.

A successful probe must have two complete episodes, zero truncated episodes, optimizer_steps>0, finite nonzero current-minus-initial parameter movement, a saved evidence-only probe checkpoint, and complete actual counter/resource/raw lineage. Existing entry checks optimizer steps and finite_nonzero_change, and PPOTrainer emits optimizer attempts/completions, minibatch/epoch counters, parameter deltas and curves. Report actor/critic deltas as available; do not claim guaranteed benefit or successful training before execution. Weights stay fixed within each episode. Truncated/failed/capped episodes remain failed evidence with interruption checkpoint attempts and retained accounting. The probe checkpoint is evidence-only and cannot be loaded as a final evaluation policy.

No external validation, test, best-checkpoint selection, independent scenario, replay or extra physical reset is hidden in this training call. It is one start/two training episodes, not two ordinary evaluations; public-control attempts including no-ops count against training steps, with microticks and location heads reported separately. The two-episode probe and any later longer schedule consume distinct logical configurations; the six-configuration cap is unchanged. The12existing public dataset proposals remain untouched and are not part of these eight calls.

## Verification and handoff

Validation here is standard-library JSON/byte-hash/provenance inspection only, without importing project source or invoking its validators. No simulator correctness, Linux enforcement, dependency suitability, runtime memory fit, completed learning or measured throughput is asserted. Exact config-byte and canonical approval hashes were recomputed after Director supplied the frozen source hash; the canonical approval hash excludes only `label`, while the byte hash covers the stored original config bytes. Source and input snapshots must then match their runner-recorded hashes at start/end.


## Final dependency/source freeze and exact hashes

Director supplied the following freeze; this author did not execute an environment check or approve its receipt. Source manifest SHA256 is `99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0`. The added `requirements-v6-lock.txt` SHA256 is `515c10bcbefc2dbeb5093fdf7e33736109e171cf66a620a14e4127d10fa60ce7`. Director's actual CPU-environment receipt is `logs/v6/cpu_environment_verified_4.json`, SHA256 `3df1d61cc4e197885cbc6a1c3f99f99c2701d95b2301586dff19bb66bc3aab3f`; reported environment is torch2.7.1+cpu/numpy2.2.6, noCUDA, threads1. Director reports resolved administration64.676263398CPU seconds,0ordinary evaluations/0training. These are attributed handoff facts, not new measurements by this author. Root owns the execution metadata and accounting. All launch authorization flags remainfalse and gates pending fresh A/B exact review.

Only the source identity strings changed in the eight configurations at finalization; no seeds, payloads, algorithm settings, resource limits or review/gate fields changed.

|Filename|Stored config-byte SHA256|Runner approval canonical SHA256 (excludes only label)|
|---|---|---|
|V6_CORRECTNESS_PATH_LEGACY.json|`ff0d3ad9759fb807196fbe1c63dcd2ae7e1ca92f0f16c6a8e05b5d03680a6730`|`b4c3ebc31b7b6f7117f6ac2d4818d8e7554ecfdbc0376b71dae6dd79a7dd5e27`|
|V6_CORRECTNESS_PATH_STEPPER.json|`bdf9193a27f7cdf1a4ff378d6503862ffe46935ae8edc4ef1f27033f22b0598a`|`825031d8839795a5cb3be3e0a32de86ec333d3e3d9d65bf4ae8f0c98911ebadc`|
|V6_CORRECTNESS_STALL_LEGACY.json|`fe96f061135e8e27a419d1e63b7a100940079c1e9c08d9c283c5ff4049f2d449`|`c9683afea8553fd2fd35d5a9e71c91ea80b3c53837ec52884a95bf333cc3d4fb`|
|V6_CORRECTNESS_STALL_STEPPER.json|`f3fdbbe6750607b7f5d4d2218fa7629ebcf7edd1c4b7cb0d6ab8c88c07962b9d`|`3b784c267f904c58c902c5ade018f8bb18bdf8b0392be6c369a1f021ae2d0769`|
|V6_CORRECTNESS_CENSORED_LEGACY.json|`9b4fc52746638fe3c5d865d1173166a116131fd95dd136940f3ca2dbe0f470fe`|`f2aee8ef010bae15b2306a13609aadb5b17735fe1bc3e582584c489386f63c46`|
|V6_CORRECTNESS_CENSORED_STEPPER.json|`9e90ad4c6b9e5680689bb5f85776ba144803551e4144bc34868159fd522c9e52`|`95172515320419bfcb99c2181c323806defeeb590762972fde452748ec9d0d47`|
|V6_PROFILE_LEGACY_MATURE_CALENDAR.json|`860a1cd240f7b451877e0780b1bcbc522629f2f32b37065772b3ecf4b8f99f22`|`fba0384345815ff7df55c885a16dd4a1330347d9b3682b5b17cabf44fb55cf76`|
|V6_PPO_PROBE_INIT_1.json|`a5e4b2d64e0d3a845d736b1ad8e36753208cd8fce5470a24b99ca46c5b150568`|`e829a956fce1bfec88f9f48a2c1c07c021a97a9d098ecd6f218160269487530e`|
