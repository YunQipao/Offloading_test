# V6 full PPO freeze — 80 episodes, three initializations

This is a one-time pre-development-result schedule freeze under the existing V6 phase and source. This author used the Director-supplied resource/counter receipt and public training seed manifest only; no development outcome, sealed payload, target call, fit/evaluation, source import, compile/test, server operation, source edit or budget edit occurred. Authorship is not approval. All three configs retain launch_authorized=false and pending exact independent review. Native contexts share filesystem permissions; role independence is procedural.

## Resource-only schedule selection

Director reports the actual two-complete-episode probe at `results/v6/raw/V6_RESUME_PPO_PROBE_INIT_1`: CPU22.633826s, wall33.833314s, peakRSS324296704bytes,1024public training attempts,32optimizer updates, actorL2delta0.36819, criticL2delta0.16888, zero truncation. These are attributed receipt values, not fresh measurements by this author. The probe executed real Adam updates; no source-only proxy is substituted for training. Only measured resource/step telemetry determines this schedule choice.

The preregistered rule from `work/v6/post_probe_design.md` is projectedCPU(H)=4×H×T/2 and projectedSteps(H)=4×H×S/2, for whole-probe CPU T and actual public steps S across two completed episodes. With H=80, projectedCPU=4×80×22.633826/2=3621.41216s, below6000s per fit; projectedSteps=4×80×1024/2=163840, below240000. Therefore freeze H=80 ONCE for all three full fits before development outcomes.64is no longer an alternate executable plan. No performance-based horizon extension, later80-to64success relabeling or best-checkpoint selection is allowed. A genuinely changed schedule is a distinct logical configuration and has no spare slot under the six-config plan.

A/B episodes do not measure periodic-cap C/D drain cost, initialization-dependent routing cost or rare tails. The4×margin is a declared engineering allowance, not a proved cost bound or measured C/D throughput. CPU limits are6000s, wall10800s, aggregate public-step cap240000 per start, per-episode cap6000, and physical cap60000ms. Hitting any cap before all80complete drains is failed/censored evidence, not a shorter successful schedule. Root must still verify actual resource availability, remaining budget and deadline before each serialized launch.

## Frozen training and lineage

Three exact configs are `configs/v6/runtime_pending/V6_PPO_FULL_INIT_{1,2,3}.json`; operation train_ppo, kind training, ordinary units0, one declared start each,80episodes each, checkpoints<=2, memory2048MiB, file limit512MiB, one logicalCPU/GPU0. Every fit starts from its own public initialization and runs the exact public seed_base+episode_index prefix i=0..79, with A,B,C,D cycling. There are20episodes per regime. All hyperparameters are copied unchanged from the approved-source probe: route24/global16, hidden64, learning_rate0.0003, clip0.2, GAE0.95, epochs4, minibatch128, episodes_per_update4, value0.5, entropy0.01, max_gradient_norm0.5, reward_scale_seconds1. Weights remain fixed within complete episodes; source gamma1 objective and final fixed checkpoint remain. No validation/evaluation/branch replay occurs inside train_ppo.

The full fit uses the same initialization seed as its named public ID. INIT_1 full fit intentionally sees its first two public TRAIN seeds again after the probe, in a fresh start from the public initialization; probe weights are evidence-only and never become final evaluable weights. Repeated training exposure is declared, not an independent world replicate. No seed is deployment input. The immutable input remains `research/v6/designer_public/training_seed_manifest.json`, SHA256 `2b93f6cb76dfe9017dbd2ed717a26be86c1eb23983225b6bfb74512a17123a60`. Complete source-plus-lock manifest SHA256 is `99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0`; its value is repeated in config and checkpoint lineage. Training data lineage is the public training manifest hash. Each exact seed-list hash is predeclared below; actual config-byte/feature/environment-schedule hashes are derived by unchanged entry logic.

## Logical configurations and protected budget

Reproducing the source runner's documented JSON projection as data processing (without importing source), all three full configs have ONE logical training_configuration_hash: `71c97698d2302303f3e55a92884cb28982ad841a2914af78138b75ee72334e2d`. Initialization IDs/seeds and concrete seed lists are projected to a common count/rule; length80, regime schedule, PPO hyperparameters, source/data lineage and max_episode_steps remain. Seed-schedule digest is derived identity and excluded. The two-episode probe is a different logical configuration. Mean/EWMA/ridge/MLP plus PPOprobe/full therefore remain exactly six configurations; three full fits are three starts rather than three configurations.

Three full reservations are720000training steps. Including the ACTUAL probe1024gives721024, leaving278976of1000000, above protected250000. The conservative pre-probe allocation used12000, leaving268000; no accounting is reset by using the actual receipt. Any later failed starts/extra training attempts also consume budget and can reduce available full capacity; no uncharged retry is implicit. Three full CPU ceilings total18000s, plus measured prior probe/admin/targets, later calls and parent administration; confirmation21600CPU seconds stays protected. The finite plan has9planned training starts and protects at least5of18; phase deadline remains2026-12-07T12:53:05Z. Root alone records authoritative usage and exact execution approval.

## Exact config identity matrix

|Run / public initialization|Launch seed|Environment prefix inclusive|Seed-list SHA256|Config-byte SHA256|Canonical approval SHA256 excluding label|
|---|---:|---|---|---|---|
|V6_PPO_FULL_INIT_1|318598166326112495|430095256755634176..430095256755634255|`57a40dd6059c3648a445e865408ab623531799f5e03107ab935adc7f994ae434`|`cb6899374c4dfd995a2e4704fc19f57daa3e6ce89da6132a4a955593d59639c4`|`cd501d5b51dbb912f32b51650ae6fd247a9b4ce1936dacb802dfa0a6a620f717`|
|V6_PPO_FULL_INIT_2|351280963647471030|423841365391048704..423841365391048783|`04257566ed03a4925f1345f442111f0101113579c5d5076587f88a8d97f3243d`|`3e82d59ae90a1ae7d532798e65b9be122b292ca2611cd5e1afb8ff6167feb13d`|`1aa683b22af058c7fc4a0219592b770fbb6e3cc337618eaee8fa1d0921171412`|
|V6_PPO_FULL_INIT_3|330362984358903917|432023750319276032..432023750319276111|`570afda4164baf291d74611566d8ddde243fc61f79c57102378ce819fd82648e`|`df5eb0e824e25eaba2b0eca0aae0826ec7440a7999938808ec400b5ad325367c`|`877ef8041d6d288b2312e9c98e5b1682a5b84e052f9a2c7ad0dcc3ad8097becd`|

The entry also derives the episode-index/seed/regime schedule hashes:

- V6_PPO_FULL_INIT_1: `8badb3f8d66268a66deece98e0649966bfe205ba81d256c2193966b695b739e3`.
- V6_PPO_FULL_INIT_2: `ceb2dfac11f110b524ca88502b00bb5a92cbe0df840281fad991b4d9a9b60e7d`.
- V6_PPO_FULL_INIT_3: `140ab0eb2dd0b8a81ded2d6cde0049be854ab27c4a24e7bfe0e35bddc07937ac`.

These hashes identify pending immutable drafts for fresh independent review, not launch approval. No config/source/budget gate was opened. JSON/provenance/byte-hash checks verify exact schedules, source, parameters and counts only; runtime memory fit, full drains and learning benefit remain unproven.
