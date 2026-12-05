# V6 runtime resume — independent Reviewer A

Initial status (preserved history; superseded by final exact seal below): **SOURCE_READY, EXACT_RUNTIME_SEAL_PENDING**. This is a conditional source assessment, not permission to launch, GO-CONFIRM, a runtime result, or a scientific benefit claim. Existing V6 starts 2026-12-04T12:53:05Z and expires 2026-12-07T12:53:05Z; no reset. Legacy177 remains immutable.

## Independence and source evidence

Fresh native reviewer context; no method/config authorship, source edits, model imports, compilation, tests, target calls, environment/package/server actions, raw/state/registry writes, publication or confirmation-payload reads. Native subagents share filesystem permissions: independence is procedural, not OS isolation. Only this assigned report is written. Reading/editor/provider CPU is unmetered, never asserted zero.

Before author analyses I read AGENTS.md; actual scripts/v6_entry.py and v6_checks.py; simulator/v6_env.py and v6_workload.py; methods/v6_features.py, v6_ppo.py, v6_supervised.py and v6_hybrid.py; baselines/v6_policies.py; public model/runner contracts, eight runtime JSON configs and public training namespace. I then inspected inherited v5_kernel physical transition/observation/action/timing/result methods, v5_workload public priors/Markov generator and v5_simple_controls ingestion/radio/debt/masks/virtual reservations/routing; actual run_v6_experiment.py and v6_budget_accounting.py. Only after that source-first pass did I read work/v6/resume_runtime_design.md and the source seal. No old sealed payload was opened.

## Causal information and policy fairness check

Observation is a copied positive allowlist. Descriptors, commands, ACKs, delivered progress/reports, reservations and gateway queues cross the boundary; latent work, phase/bucket, sampled paths, future marks and live evaluator counts do not. V6 law/version/hash are explicit while inherited main-law-v1 remains a scalar-helper API compatibility tag. Public host1 and equal nominal CPU/radio specifications are disclosed synthetic conditions, not deployment measurements; finite Markov paths need not match stationary rates.

FeatureBuilder uses delivered history and preceding virtual choices only. Full-batch ordering is fixed (release,id); virtual_commit enforces legal masks and updates shared capacity/debt. Baseline, hybrid, collection and PPO all finish with the same common radio rule, evaluated after virtual assignments. New assignments cannot upload immediately: radio eligibility requires confirmed command ACK and existing pending upload. The private physical late validator rejects ineligible/buffer-invalid choices identically. All-local is legal and paid; CPU_ONLY is explicitly a mean CPU/queue ablation ignoring radio. No unsupported guarantee of exact phase or optimality is made.

## Reward, terminal and censoring check

V6Stepper inherits physical boundary/CPU/network/late validation unchanged and separates public step calls from 1ms ticks. Each slot adds every released unfinished required job to holding, including unknown descriptors and result transport. Reward is negative holding increment divided by the full fixed N; CountedEnv converts milliseconds to seconds for PPO. Termination requires all usable results and arrival closure. Censoring retains unfinished IDs/state/age, null complete mean and restricted lower bound after workload closure. A cap never supplies a zero terminal tail for learning: PPO rejects any truncation before target construction or updating that episode. Complete suffix-return targets use gamma1; GAE0.95 is candidly an advantage approximation.

Stepper finalizes each boundary once; completion/cap is checked before pending control commit at that endpoint, matching legacy run ordering. Corresponding canonical projections exclude only real timing and implementation counters. Equality of the paired projections alone is insufficient; independent hand/raw checks below remain mandatory.

## Independent path hand check

Independently derived from build_fixture plus inherited message/CPU ordering, before reading the design author's anchor: local job1 releases at10; its128-byte descriptor serializes in slot10 and delivers12; public decision20 binds it local; fixed4ms preparation plus1ms late stage commits25; its64-byte command serializes25..26 and delivers27; local_ready and CPU start27. Work5 at speed0.5 takes10 occupied slots27..36 and becomes usable37. Reports generated30 wait behind the application, while the report generated20 finished21. Thus job1 flow=37-10=27, consumed CPU10, local_ready27, usable37. This is a static hand derivation, not an executed assertion or guessed simulator output.

The helper intentionally does not assert these numeric endpoints. Root must inspect PATH raw records for this complete source-to-trace chain before releasing profile/PPO. All three LEGACY/STEPPER projection hashes must match; each trace/status/conservation result must also be inspected. CENSORED is the intended physical outcome for that fixture and can correctly yield helper success while preserving null mean/unfinished work.

## Genuine PPO and supervised checks

PPO uses a CPU nonlinear actor and critic; sampled autoregressive head log probabilities sum, stored public prefixes support teacher forcing, and action masks apply at collection/update. No reward is actor input. Weights remain fixed throughout each episode. Real Adam, backward, finite gradient clipping and optimizer.step are present; update happens after complete episode collection. For the exact two-episode list, final-list remainder logic updates even though episodes_per_update=4. Current-minus-actual-initial parameter tensors are retained; optimizer attempts/completions and actor/critic deltas are emitted. The probe requires successful optimization and finite nonzero total parameter movement; raw review should inspect actor as well as critic deltas, two complete/zero truncated episodes, positive active location samples, actual gradient counters and checkpoint evidence. Probe checkpoint is evidence-only and rejected by the final-policy loader. No extra physical evaluation or best-checkpoint selection is hidden.

The training namespace is the exact public INIT1 prefix: initialization318598166326112495; environment seeds430095256755634176 and430095256755634177, regimesA/B. The seed-list hash is9102b9cb0a9c11d1142d8a14dfa7fb3c6f68b1a6155d21d5d909c250193b7b1b. The probe is one training configuration/start with two episodes and at most12000 public-control attempts; later longer schedule is a distinct configuration because environment_seed_count remains in the logical config identity. Initialization variants of one schedule are not invented algorithm configurations.

Supervised source retains chosen-route outcomes only, excludes uncommitted proposals, uses null censored labels, enforces split/seed separation and fits normalization on completed TRAIN rows. Its MLP has real Adam updates, nonzero delta and NumPy/Torch export parity evidence; mean/EWMA/ridge remain meaningful frozen comparators in the same downstream scheduler. Censoring, selected-route endogeneity and counterfactual extrapolation are disclosed. No supervised fitting/data calls are part of this first eight-call release. No Gate3 novelty proof is required to cost-probe/train these standard baselines.

## Counters, resources and reserve check

Entry persists reset/step attempts before operations, tracks completed steps separately, logs every training episode/seed/regime, and never relabels an episode one interaction. Public NOP steps count; microticks, location heads, policy calls and physical entries are separate. Failure prefixes remain evidence. Outer runner reserves ordinary/start costs before Popen; failed starts still count, and unknown training crash tails retain full declared step upper reservations rather than fabricated measurements. Monotone integer counter audits, seed/source/data/config snapshots and repeated-run checks fail closed.

Actual runner is Linux-only, shared-lock serial, one affinity CPU, thread env1, CPU/GPU0 environment gate and preexec RLIMIT_CPU/AS/FSIZE/core readback, wait4 CPU/RSS, child-only process-group timeout, fresh resources/deadline. Requirements and CPU receipt must be hash pinned before PPO. Parent administration has its own7204CPU upper allocation released to measured parent CPU plus bounded publication tail; configured30s is not a second parent charge. Unknown/stale/invalid records block further calls. Runtime memory fit and enforcement still require observed receipts; source inspection is not an empirical certificate.

Eight configs reserve7 ordinary units,1 configuration/start,12000 training steps; six correctness child ceilings total360CPU s, profile600, PPO300, sum1260 plus child rounding and actual/reserved parent administration. The operative dynamic reserve is max(hard minimum, budget reserve):48 ordinary,21600CPU s,5 starts,250000 training steps remain protected. V6 caps86400CPU s/160 ordinary/6configs/18starts/1msteps and fixed deadline are unchanged. No confirmation/publication permission is conferred.

## Exact runtime gate still pending

At this pass all eight runtime files have source_sha256=ROOT_DEPENDENCY_LOCK_PENDING; PPO lineage repeats it; launch_authorized=false and pending exact gate labels remain. TRAINING_BUDGET execution.hold=true and approval arrays empty. Source-only seal contains40Python files and explicitly lacks the dependency lock. This is correctly nonlaunchable and is the concrete remaining gate, not an algorithm defect.

Root must finish measured isolated CPU environment evidence/reconcile pending administration, add the requirements lock to the flat manifest, freeze final source/config/input/receipt bytes, notify both reviewers and obtain their exact-hash reviews. Then only six correctness calls may be released first. Root/reviewers inspect their raw projections, hand path, stall/outage, conservation and censorship before any profile or PPO launch. Source/config mutation invalidates the exact seal. Any failure/timeout remains charged and requires inspection, not automatic replay. This report currently grants no exact-config approval.

## Reviewed source fingerprints (pre-final freeze)

- scripts/v6_entry.py:730fea49fb35ec65d961a51b38d7ab0ba1d195acb52363f15c30734f17333bfc
- scripts/v6_checks.py:45e3591e1c5d7c1e8a0d37396e0a2281314f406890c0dea2180547a66333194b
- simulator/v6_env.py:895f0ca4e06b59f1052eba5d3568afe8edfa1230863d895766f2aebaa7bd4d6c
- simulator/v6_workload.py:b20a15592f67ab9ffa6102394eca5b12196ea1b19c7ef2322f78f7c2026cf1cd
- methods/v6_features.py:826ac0dbdb675f7ffa6ee6e5af58e3a9e529e5af53983219de8b954db251867d
- methods/v6_ppo.py:2ea39a37828c3b886b9a098c7412d9fe25cccfc974b0d5a5a8dca7423474259f
- methods/v6_supervised.py:272686a76e0fdaf5eee0365d8b143c234ca3ee1377da32963c55f5cb93a808f7
- methods/v6_hybrid.py:58e0b565f5ea1facecd0a0d3fb2fb73ab2850daca7e01a93f1fcd6c0d47d70ef
- baselines/v6_policies.py:963ceb9cbdbb8452dfcc714114bc683df0ec3a3a79fb582e60f5b6ae047b4903
- scripts/run_v6_experiment.py:18a18ce3e38d98d7b8f26797beed9c4ad57c8e5a75d20c677e754cc47886ece7
- scripts/v6_budget_accounting.py:5f9dc37bce936a60b0074ce2bb068d4390e8497addb81e27c9d2a27f44c37eef


## Final exact source and dependency check — sealed 2026-12-05

**EXACT SOURCE/CONFIG REVIEW PASSED; INITIAL RELEASE IS SIX CORRECTNESS CALLS ONLY.** Root's final-config notification was received after the independent source-first review above. This final section supersedes the earlier pending-freeze status, not its source findings. No code or config was changed by this reviewer. Verification used only standard-library file-byte hashing, JSON reading and arithmetic; no project module import/execution, tests, package/server action, peer report or sealed payload access occurred.

Recomputed the actual flat manifest from all six Python groups plus requirements-v6-lock.txt:41 files, canonical SHA256 **99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0**. Every original40 Python hash equals the earlier reviewed source-only seal. The sole added file is requirements-v6-lock.txt, SHA256 **515c10bcbefc2dbeb5093fdf7e33736109e171cf66a620a14e4127d10fa60ce7**. This exactly matches research/v6/runtime_source_seal.json.

Read the actual CPU environment receipt logs/v6/cpu_environment_verified_4.json and independently verified its SHA256 **3df1d61cc4e197885cbc6a1c3f99f99c2701d95b2301586dff19bb66bc3aab3f**. It identifies .venv_v6/bin/python, cpu_only_verified=true, cuda_available=false, compiled_cuda=null, threads1, torch2.7.1+cpu and numpy2.2.6; installed package versions match the lock. The receipt explicitly covers library verification without project model/trajectory/training. I verified the evidence and pins, not the live server/interpreter myself; every call still needs the runner's fresh Linux resource/enforcement gate.

## Final exact eight-config check

After Director's FINALCONFIG notification, independently recomputed the following byte and canonical approval hashes. Canonical excludes only label, exactly as the reviewed runner. Rechecked all provenance contract/proposal/public-parent hashes and PPO's immutable training-manifest input, seed-list hash and source lineage. All match. Source placeholders are gone; all eight source fields and PPO lineage pin the41-file manifest above. Held launch metadata remains false/pending as a proposal label; authoritative permission must be Director's exact execution hashes. Design report SHA256 is **c5c3f3cc3ca16084417732cfc30ef17a8e4988697de137f5859205a79edd498f**.

All filenames below are under configs/v6/runtime/. These are eight distinct run IDs:6 correctness +1 profile ordinary calls and1 training start/configuration, at most12000 aggregate PPO interactions. Seeds, payloads, clocks, counters and resource limits remain those source-reviewed above.

|Config|File-byte SHA256|Canonical approval SHA256|
|---|---|---|
|V6_CORRECTNESS_CENSORED_LEGACY.json|9b4fc52746638fe3c5d865d1173166a116131fd95dd136940f3ca2dbe0f470fe|f2aee8ef010bae15b2306a13609aadb5b17735fe1bc3e582584c489386f63c46|
|V6_CORRECTNESS_CENSORED_STEPPER.json|9e90ad4c6b9e5680689bb5f85776ba144803551e4144bc34868159fd522c9e52|95172515320419bfcb99c2181c323806defeeb590762972fde452748ec9d0d47|
|V6_CORRECTNESS_PATH_LEGACY.json|ff0d3ad9759fb807196fbe1c63dcd2ae7e1ca92f0f16c6a8e05b5d03680a6730|b4c3ebc31b7b6f7117f6ac2d4818d8e7554ecfdbc0376b71dae6dd79a7dd5e27|
|V6_CORRECTNESS_PATH_STEPPER.json|bdf9193a27f7cdf1a4ff378d6503862ffe46935ae8edc4ef1f27033f22b0598a|825031d8839795a5cb3be3e0a32de86ec333d3e3d9d65bf4ae8f0c98911ebadc|
|V6_CORRECTNESS_STALL_LEGACY.json|fe96f061135e8e27a419d1e63b7a100940079c1e9c08d9c283c5ff4049f2d449|c9683afea8553fd2fd35d5a9e71c91ea80b3c53837ec52884a95bf333cc3d4fb|
|V6_CORRECTNESS_STALL_STEPPER.json|f3fdbbe6750607b7f5d4d2218fa7629ebcf7edd1c4b7cb0d6ab8c88c07962b9d|3b784c267f904c58c902c5ade018f8bb18bdf8b0392be6c369a1f021ae2d0769|
|V6_PPO_PROBE_INIT_1.json|a5e4b2d64e0d3a845d736b1ad8e36753208cd8fce5470a24b99ca46c5b150568|e829a956fce1bfec88f9f48a2c1c07c021a97a9d098ecd6f218160269487530e|
|V6_PROFILE_LEGACY_MATURE_CALENDAR.json|860a1cd240f7b451877e0780b1bcbc522629f2f32b37065772b3ecf4b8f99f22|fba0384345815ff7df55c885a16dd4a1330347d9b3682b5b17cabf44fb55cf76|


## Final budget and stage-release check

TRAINING_BUDGET retains V6 start2026-12-04T12:53:05Z, deadline2026-12-07T12:53:05Z,86400CPU seconds/160 ordinary/6 configurations/18 starts/1000000 training interactions/GPU0. Administration records sum to **64.676263398 measured CPU seconds**, equal cached usage; pending_administration is empty. Cached target/train/physical/step counters are zero, no blocking/active records are reported. Local registry is absent, which the reviewed runner treats as empty; Director separately reports no server V6 target starts. I do not claim a live server registry audit. Legacy177 and history remain untouched.

The first matrix remains bounded to7 ordinary +1 training configuration/start +12000 training interactions, child CPU caps1260 total plus rounding and independently accounted parent administration. Reserve **21600CPU seconds/48 ordinary/5 starts/250000 training interactions** remains closed. No additional dataset/fit/eval/hyperparameter configuration, retry, confirmation, scale or publication is admitted here. Standard PPO/MLP baseline work needs no additional novelty/theory proof beyond these actual correctness/cost gates.

**Reviewer A approves the six exact correctness config canonical hashes above against source99f4600f... for the initial release**, conditional only on matching Director A/B gate decisions and the runner's ordinary fresh budget/lock/Linux enforcement/snapshot checks at each call. Keep all profile/PPO hashes outside the initial launch approval set. Source/config/input/receipt mutations require exact recheck. Inspect failures and preserve their charges; do not automatically rerun.

**Profile and PPO are source/config-ready but remain operationally HELD until the six paid correctness raw records pass independent inspection:** three paired canonical projections equal; correct physical statuses, conservation/paid ACK/report paths and stall/outage checks; all required jobs/unfinished censor evidence preserved; complete reward identity; and PATH job1 descriptor12/decision20/commit25/local_ready+start27/usable37/flow27/CPU10 chain. Reading those already-paid records is not another target evaluation. A later exact profile/PPO release can reuse the hashes above if unchanged and budget/deadline/resources remain valid. PPO success must then show2 complete/0 truncated episodes, actual Adam updates, finite nonzero parameter movement with actor/critic deltas inspected, complete counters and an evidence-only checkpoint. None of that runtime success is claimed now.

This is a bounded execution-readiness review, **not GO-CONFIRM**, not GO-SCALE/SUBMISSION, not measured scientific benefit, and not runtime validation performed by the reviewer. Only this assigned report was written.
