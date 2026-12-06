# D C3 same-source continuation: administrative resource preparation

Status: SOURCE-ONLY PREPARATION, NOT EXECUTION APPROVAL. Prepared while the local budget metadata identifies `V7_D_C3_TO100_SEED1` as active. No successful100 receipt/checkpoint is assumed. The intended scientific endpoint remains the first frozen240episode replica, seed7308101/replica0, numerical unit1000ms. Episode100/120/200 are resource boundaries. A weak efficacy result at100 does not authorize changing the horizon, early stopping for efficacy, hyperparameters, numerical units, seed, teacher set or source. If resources prevent240, report limited training rather than convergence or a complete240study.

## Source and configuration check

Read AGENTS.md, the exact100seal review, C3 actual value/reliability reports, the100outer/inner specs, current local budget metadata and actual source text. No pending author designs or sealed/reserved payloads were read. No project import, torch load, forward/backward, target, physical episode, training, live process action or server action was performed.

The frozen full manifest is `538157a477bdf8f1a025b2e3d73578625ea07a7295f0de465518efc74461a081` (MF538); logical canonical C3 configuration is `346d46f39c03f7e16aa68f9d763e4bfb41cce8c837cfa4c9cba1c57ea4ae19dc`. The existing100seals are outer `c22a7e9b93c6f6e463ce80e63c35bf74294883526a7e360b81330e1130b36bcf` and inner `ef8404102e9318515f34697de6f79733dc8032f56d3b1762c16606eb469e6a9d`. Logical horizon240, C3 BC10epochs/batch256, PPO4epochs/batch128, lr0.0003, gamma/lambda1, clip.2, entropy.005, gradnorm.5 and value coefficient.5 stay fixed. Teacher lineage stays exactly FIT01–12 and excludes SIGNAL parents.

Actual source files checked:

| File | SHA256 |
|---|---|
| `scripts/v7_learning_runner.py` | `8d1bf288b4577baae432673c40852243c29e19ba4d281d1a64b74080edc2220e` |
| `scripts/v7_route_d_entry.py` | `4af9b99ba25cb19c8e8fe494d64888e4c74bab09207f0a82dfa001544658519f` |
| `methods/v7_route_d_training.py` | `15a1e07700b01f79fb4c1513dfddc3e81d942823c17678f46282a2fd48c98af1` |
| `methods/v7_route_d_model.py` (existing inner sealed input) | `e128e4e46421c4cc27414492d82954836f45081fb39eebe2781487e8f5d8fa67` |

The adapter already accepts absolute stops12/100/120/200/240, checks a successful same-source train receipt and its owned `target/checkpoint.pt`, and forbids D0/runtime-certificate migration. Training restores actor/critic, both optimizers, sampler/shuffle/global Torch RNG, completed episodes and counters. Its resume branch skips behavior cloning. The adapter still reconstructs/validates the paid public teacher transform; this is administrative CPU inside the paid process, not a second BC optimization or new physical teacher collection. `schedule[completed]` and `while completed<target` mean100→200 adds100episodes, then200→240 adds40. No source patch is needed or proposed.

## Measured probe and forecast check

Actual clean12probe:1657.410871target CPU seconds,1717.455561wall seconds,20754attempts=completed advances,685858816bytes peak RSS,59230650bytes disk; separate runner CPU.963798201s. Actual12episodes included BC60updates and PPO676actor/676critic updates. These are measurements; none of the following future quantities are actual.

Linear projection from that probe gives138.117572583target CPU seconds,143.121296717wall seconds and1729.5advances per episode. The one-time BC/transform component and changing worlds/policy/optimizer/artifact costs limit the model. The actual100receipt must replace this first-rate forecast for the next resource decision.

| Proposed resource chunk | New episodes / starts / configurations | Forecast target CPU s | Forecast wall s | Forecast new advances | Proposed finite CPU/wall s and new-step cap |
|---|---|---:|---:|---:|---|
|100→200 primary|100 /1 /0|13811.757258|14312.129672|172950|14400 /21600 /200000|
|200→240 primary|40 /1 /0|5524.702903|5724.851869|69180|7200 /10800 /90000|
|100→120 resource fallback|20 /1 /0|2762.351452|2862.425934|34590|4200 /6300 /45000|
|120→200 after fallback|80 /1 /0|11049.405807|11449.703737|138360|14400 /21600 /170000|

Every chunk is0ordinary,0CF and1additional charged training start with actual new attempts/costs settled by its own receipt. Aggregate checkpoint counters are inherited and must not be charged again. Primary route adds2starts,0configs,140episodes; fallback route through120 adds3starts total,0configs,140episodes. These are alternatives, not both authorized. The proposed step caps are draft allocations within the aggregate reserve check; they are not actual usage or a claim that the existing100cap changed.

Primary remaining140episode forecast is19336.460162target CPU s /5.371239h and242130advances. Primary future hard reservations total21720CPU s including two60srunner guards, and290000steps. Fallback hard reservations total25980CPU s including three guards, and305000steps. Keep1core/2048MiB per call and no GPU; unchanged runner caps14400CPU and21600wall per call. The200→240allocation has approximately30% CPU and30% step headroom over the probe estimate. Fresh preflight and measured100/200costs may require a revised finite allocation within existing limits and fresh exact review; this document does not expand them.

## Current100cap and200cost risk check

The active12→100chunk has14400CPU/21600wall/180000steps. Probe prediction12154.346387CPU s and152196advances leaves2245.653613CPU s and27804advances. That margin can be consumed by a different policy or world. The current cap must not be raised midrun. A cap failure must retain its actual failed cost and last clean checkpoint; the existing adapter rejects FAILED parent receipts, so an internal clean100orother checkpoint in a failed call does not silently become a valid continuation parent.

For100→200, the full14400CPUcap exceeds the probe forecast by only588.242742s, about4.26% above forecast; the maximum affordable marginal rate at that cap is144CPU s/episode. This is a material cap-completion risk. Reusing the active chunk's180000step cap would leave only7050advances, about4.08% above forecast; the proposed200000step cap gives27050advances of headroom without altering logical configuration. Extra steps cannot cure the CPUcap. If actual100marginal cost plus a justified uncertainty margin cannot fit100more episodes, use the allowed120boundary for a bounded resource reassessment. Do not choose120because of reward, learning curve or efficacy. Continue toward240if affordable;120is not a new scientific endpoint.

A completion failure is not permission to replay a partially attempted episode, discard costs, change source, migrate lineage or emit a synthetic successful receipt. If exact same-source successful-parent conditions cannot be met, hold and have Root reconcile the actual failure before a separately reviewed plan.

## Reserve affordability check

This is a LOCAL METADATA SNAPSHOT, not an independent live server reconciliation. Budget byte SHA256 at inspection: `d042b8c3f197bd44c7f92889b40dce65c8b1510e49ef85580cb1b0aa8ccb98f8`. Snapshot identifies TO100 active; starts5/configurations2/ordinary362, learning-related attempted steps139918 and reserved learning steps180000. Measured experiment10987.275456CPU s + runner23.201482162s + administration71.354217790s =11081.831155952s. CPUreserved18116s includes the active14460s reservation and existing uncertainty/tail capacity; do not double count that active allowance or treat capacity as actual cost.

With global172800CPU s /3000000steps /600ordinary /18starts /6configs and protected43200CPU s /750000steps /180ordinary:

- CPU headroom after all snapshot measured+reserved usage and confirmation floor: `172800-43200-11081.831155952-18116 =100402.168844048s`. Reserving both primary future chunks conservatively while retaining the entire active reservation leaves78682.168844048s. Fallback route leaves74422.168844048s. These arithmetical forecasts do not allocate other routes/baselines/validation or release protected reserves.
- Step headroom: `3000000-750000-139918-180000=1930082`. Reserving primary future290000leaves1640082; fallback305000leaves1625082. Actual failed/in-flight attempts and any later reservations reduce this.
- Ordinary headroom after reserve is58; Dcontinuations consume0ordinary and do not release the180floor. Starts remaining13 before future work; primary leaves11 and fallback10. Configs stay2of6 if logical identity is unchanged. This does not promise starts to all remaining seeds/routes.
- Deadline remains2026-12-09T07:02:01+00:00. Every finite chunk must fit the current deadline and live resource conditions, with queue/lock, source/legacy/data seals and no active/unresolved record. The current scoped100approval does not cover any proposed next run.

At successful100settlement, replace active capacity with actual target+runner cost, preserve runner tails and unknown-capacity records, recheck all existing data/CF/train aggregate charges, and budget remaining strong baselines/validation/confirmation. A source-only local snapshot cannot certify fresh server CPU/memory/disk or an approval. No efficacy-based early-stop rule is introduced.

## Required actual files, hashes and receipt keys before staging

Only after actual successful100 is available, transfer or inspect the owned run's evidence from the authorized project directory and seal these exact files by SHA256. Do not fill unknown future hashes with fabricated values:

`results/v7/raw/V7_D_C3_TO100_SEED1/receipt.json`, `registration.json`, `target/checkpoint.pt`, `target/result.json`, `target/progress.jsonl`, `target/registration_progress.jsonl`, `target/runtime_source_lineage.json`, `target/rollouts/manifest.jsonl`, and all referenced `target/rollouts/episode_*.decisions.jsonl.gz` members. Check all member hashes and boundaries in an independent actual checkpoint/rollout review. The generator below hashes a compact subset plus the checkpoint opaquely; it does not replace that review. Seal each actual review report as a noncode input. Byte hashes for these100outputs/reviews are deliberately absent here because successful100does not yet exist in the inspected evidence.

Receipt keys: `run_id`, `status=SUCCEEDED`, `exit_code=0`, `timed_out=false`, `parent_error=null`, `result_error=null`, `source_sha256=MF538`, `source_manifest` equal actual full manifest, `config.operation=train`, `config.logical_configuration_sha256` equal frozen C3; `interaction_accounting.final=true`, `error=null`, `attempts=completed`; `partial_counter_unknown=false`, `unresolved_step_capacity=0`; `measured_target_cpu_seconds`, `measured_runner_cpu_seconds`, `wall_seconds`, `peak_rss_bytes`, `disk_bytes`. Registration/config/source/input seals must reconcile to this receipt and append-only registry; local cached metadata alone is insufficient.

Target result keys: `status=PREFIX_COMPLETE`, `error=null`, `incomplete_advance_accounting=false`, `learning_related_steps`, `attempted_environment_interactions`, `environment_steps` and the complete action counters matching the journal; nested `outcome.trained_episodes_total=100`, `resource_stop_target=100`, `logical_horizon=240`, `model_seed=7308101`, `replica=0`, `value_unit_ms=1000`, `logical_configuration_sha256` frozen; `runtime_source_lineage.kind=DREV1_EXACT_SAME_SOURCE_SAME_UNIT`, sourceMF538. Progress must show only new13–100episodes, preserved BC60counter, inherited clean state and complete stop without partial tail.

Independent trusted checkpoint metadata inspection must verify `completed_episodes=100`, `stage=prefix_complete`, `config`/`config_hash`, `schema_hash`, `model_seed`, `replica`, `enrollment_hash`, `value_unit_ms`, actor/critic tensors, actor/critic optimizer states, `sampler_rng`, `shuffle_rng`, `torch_rng` and counters. This preparation deliberately does not deserialize a model. Actor export files may be reviewed as actual outputs, but `ppo_actor.pt` is not a training-resume substitute for the full owned checkpoint.

For200→240 repeat this checklist using successful `V7_D_C3_TO200_SEED1` and absolute200, binding its actual checkpoint/receipt/results rather than reusing100hashes. For120fallback use successfulTO120and absolute120. No second chunk packet should be finalized against a hypothetical future parent. Final240result isCOMPLETE;200and120remainPREFIX_COMPLETE.

## Held generator and promotion plan check

`work/v7_learning_proposals/d_next_chunks/prepare_held_packet.py` is stdlib-only administrative SOURCE, AST-parsed but NOT imported or executed. It has no project/model imports, subprocess, target call or live mutation. Its only outputs are held JSON drafts below its own assigned folder, produced exclusively after actual successful parent files and a reconciled idle budget exist. It hashes checkpoint bytes without loading them; verifies same full-source identity, frozen logical metadata and successful clean parent counters; copies the existing100template; preserves seed/replica240/unit1000/teacher set; sets exact owned resume path and absolute boundary; and adds actual parent hashes to inner and outer maps. No output packet for an unknown parent was produced.

Planned names after exact review are `configs/v7/V7_D_C3_TO200_SEED1.json` and `configs/v7/learning_target_V7_D_C3_TO200_SEED1.json`, then analogousTO240; optionalTO120uses its own unique ID. The generator emits `inner.HELD.json`, `outer.HELD.json` and `evidence_bindings.json` in proposal storage only. Both launch flags arefalse; outer review paths arenull. It never writes configs, approval, STATE, budget, raw or registry. The generator is not a runtime source revision and must remain outside source-manifest directories.

Root must obtain fresh independent actual-parent/cost and exact-seal reviews, seal them in the appropriate maps, independently inspect clean checkpoint metadata, reconcile live resources/ledger, and decide finite caps. Then produce final config bytes under the exact paths: new inner `source_inputs` canonical digest is DISTINCT from full runtime MF538; seal the final inner byte hash into outer `inputs_sha256`; seal all inner noncode inputs in the outer map; compute final outer byte hash. Any changed review/launchflag/cap/dependency changes the relevant hashes. Bind the actual full source manifest/hash, logical configuration, outer hash and independent review paths in a new run-specific approval; only Root updates execution scope/approved hashes/gates. Existing100review/approval is not approval of200or240. Re-run all runner source/input/legacy/identity/start/reserve/deadline/preflight/lock gates before each launch. This report prepares that work and grants none of those approvals.

Administration: no target costs were incurred by this preparation; shell/stdin-Python/document/tool/provider CPU was not comprehensively timed and is UNMETERED, not zero. No administration charge was written by this worker. Existing measured run costs remain owned by their receipts and are not charged again here. Writes are limited to this report and the assigned proposal directory.
