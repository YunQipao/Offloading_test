# V6 resume independent runtime review B

Final status: PASS / EXACT STATIC SEAL for the six correctness calls below, subject to Root's scoped gate and fresh runner resource/deadline checks. The profile/PPO identities are also sealed, but their release remains CONDITIONAL on independent acceptance of the six raw correctness records. This is an independent source/config review, not execution, simulator certification, scientific GO-CONFIRM, or an authorization to spend the full V6 budget. The final section supersedes earlier pending-artifact observations preserved in this report.

## Scope and independence

Read the actual runner, accounting, entry, checks, environment/workload, PPO, supervised, feature, hybrid and baseline source and eight runtime configurations before reading `work/v6/resume_runtime_design.md`. Inspected the inherited kernel's observation/validation/commit/timing/physical boundary code and the mature calendar import chain. Did not read another review or any sealed/reserved-confirmation values. No reviewed module import, compilation, tests, simulator/model invocation, package operation, server access or source/config/state/registry/raw edit occurred. Only this assigned report was written. Context/file ownership is procedural independence; no OS isolation is claimed.

The reviewed source digests are:

| File | SHA256 |
|---|---|
| scripts/run_v6_experiment.py | 18a18ce3e38d98d7b8f26797beed9c4ad57c8e5a75d20c677e754cc47886ece7 |
| scripts/v6_budget_accounting.py | 5f9dc37bce936a60b0074ce2bb068d4390e8497addb81e27c9d2a27f44c37eef |
| scripts/v6_entry.py | 730fea49fb35ec65d961a51b38d7ab0ba1d195acb52363f15c30734f17333bfc |
| scripts/v6_checks.py | 45e3591e1c5d7c1e8a0d37396e0a2281314f406890c0dea2180547a66333194b |
| simulator/v6_env.py | 895f0ca4e06b59f1052eba5d3568afe8edfa1230863d895766f2aebaa7bd4d6c |
| simulator/v6_workload.py | b20a15592f67ab9ffa6102394eca5b12196ea1b19c7ef2322f78f7c2026cf1cd |
| methods/v6_ppo.py | 2ea39a37828c3b886b9a098c7412d9fe25cccfc974b0d5a5a8dca7423474259f |
| methods/v6_features.py | 826ac0dbdb675f7ffa6ee6e5af58e3a9e529e5af53983219de8b954db251867d |
| methods/v6_supervised.py | 272686a76e0fdaf5eee0365d8b143c234ca3ee1377da32963c55f5cb93a808f7 |
| methods/v6_hybrid.py | 58e0b565f5ea1facecd0a0d3fb2fb73ab2850daca7e01a93f1fcd6c0d47d70ef |
| baselines/v6_policies.py | 963ceb9cbdbb8452dfcc714114bc683df0ec3a3a79fb582e60f5b6ae047b4903 |

## Runtime and accounting check

Covered claim: the eight proposed calls can use the separate V6 ledger without changing legacy177, the Dec4 UTC12:53:05 start, or Dec7 UTC12:53:05 deadline. No material source-level accounting defect was found in this scoped path.

The runner hard-caps86400CPU seconds/160ordinary/6configurations/18starts/1000000training-step attempts/GPU0. Budget max-reserve handling protects the actual21600CPU seconds/48ordinary/5starts/250000steps. Every child is serialized under the shared project lock; Linux preexec sets and reads back one-CPU affinity and hard AS/CPU/file/core limits before executing the entry or importing its targets. Target CPU is waited once with wait4, including thread CPU; the failed-Popen fallback is separately scoped. The parent has its own7204-second admission reservation and hard CPU guard. Its measured CPU plus bounded publication tail replaces that reservation after completion; configured30seconds is not additionally charged. Conservative parent reservations are capacity, not measured consumption.

Registry reservations precede Popen and are fsynced. Failed ordinary/start attempts retain charges; incomplete training tails retain declared step upper reservations and block further work. Counters are monotonic, final config/input byte hashes are checked, and executed snapshots are audited after completion. Successful duplicate identities are refused; failed duplicates require explicit retry identity. Heavy staging is preceded by cached-use/registry-hash admission and followed by a fresh deadline check. The source approval is the actual flat source-plus-lock manifest hash in Root's approval list, not the descriptive config source field.

Remaining space/limitations: reviewed trusted single-process Python and package code, not a hostile-code sandbox. Resource availability and dependency suitability remain runtime evidence. Final publication failure can leave STARTED recovery work, which must be reconciled rather than replayed. Unmeasured provider/editor/startup scopes must not be called zero.

Resolving evidence: complete dependency/CPU receipt, no pending administration, fresh budget/cache and resource checks, exact final source/config seal, then actual raw records. The recovered old install measurement5.686549217CPU seconds is a measured failed administration scope; its old3300reservation must not also remain charged. At the initial review point the budget reflected this distinction and contained a pending180-second wheel-download reservation. Final reconciliation below resolves it.

Cheapest validation/current-stage decision: seal exact artifacts, admit only the six correctness calls first, inspect their raw records independently, then separately release the one profile and one PPO probe. Do not approve all future training or confirmation. Holds currently remain closed.

## Six correctness calls check

Covered claim: three separate LEGACY/STEPPER pairs exercise path, host/radio stall and censoring under identical fixed4+1ms clocks. Each call is one ordinary evaluation; no helper executes both implementations or repeats a physical run. LEGACY has zero environment-step calls; STEPPER logs step attempts/completions and physical microticks separately. Intended CENSORED physical status is compatible with successful censoring checks.

The V6 stepper inherits physical transitions, observation allowlist, validation and two-stage invoke timing. Its ending boundary is finalized once and termination/cap precedes endpoint pending commits, matching the inherited run loop. Its reward is the negative all-released-live holding increment divided by all required jobs. Summed complete reward therefore equals negative mean flow; unfinished jobs remain in censoring evidence with null mean, not zero. Canonical projections include exact rational final state, traces, decisions/actions and observation hashes while excluding nondeterministic timing and implementation metadata.

Independent hand anchor from source: PATH local job1 is released10. Its128-byte descriptor is served in slot10 and delivered12. The next public invocation20 binds it; fixed first/late stages commit25. The64-byte command serializes in slot25 and arrives27, making local readiness and CPU start27. Local speed0.5 and work5 require10CPU slots, so completion/usable37 and flow37-10=27. Reports released30 queue behind the nonpreemptive app. This is a hand derivation, not observed output or an assertion that the fixture already passed.

Technical/model defect: none found that prevents these six diagnostic calls. Matching two drivers alone is insufficient because they share physics. The numeric27/37/27 anchor is not explicitly asserted in the helper, so independent raw inspection is a mandatory stage gate.

Resolving evidence/cheapest validation: all six final records must pass source/config/input/resource and counter audits; each fixture's two canonical projections must match; read statuses, trace, endpoint pending actions, readiness/work/holding/reward evidence and PATH job1's27/37/27 directly. Preserve every failure. Any mismatch keeps learning closed and requires a scoped review before retry.

Current-stage decision: CONDITIONAL-ADMIT six calls after final exact seal and normal resource gates; no certification before their raw evidence exists.

## One legacy profile check

Covered claim: one paid cost diagnostic on seen development seed3819525115838345977, frozen MATURE_CALENDAR/ideal_bucket/fixed4+1ms, with600CPU/600wall seconds and1GiB child AS. The helper fixes policy/service/clock and performs exactly one legacy physical run; no optimization search change is proposed.

Remaining space/technical defect: no blocking source defect found. Profiling overhead changes measured cost; a timeout/failure is still charged and useful negative evidence. Exclusive cProfile self times can be summed; nested cumulative times cannot. This does not establish actual-wall online practicality, improvement or revival of the old method.

Resolving evidence/cheapest validation: after independent six-call raw correctness acceptance, release only this exact profile config, inspect its final counter/resource record, complete physical status and exclusive categories. Current-stage decision: CONDITIONAL-ADMIT after that separate gate; no automatic run on correctness success alone.

## Genuine two-episode PPO probe check

Covered claim: ordinary CPU PPO can be cost-probed without a novelty prerequisite. Exact scope is one configuration/one start, initialization318598166326112495, public environment seeds430095256755634176 and430095256755634177, regimesA/B, at most2episodes/12000aggregate public-control attempts/300CPU/600wall seconds,2GiB AS and GPU0. It does not charge two ordinary units or hide an evaluation.

The public namespace schedule is checked before training. Policy uses only public FeatureBuilder views, common masks/oldest-first virtual commitments/shared upload rule. Reward/info/evaluator fields stay trainer-side. Fixed4+1ms gives one policy callback per public-control step in this scoped collector; the trainer explicitly rejects a different call count. Actual attempts include empty/NOP actions; microticks, policy invocations and location factors have separate counters. Weights remain fixed through each episode. Truncation/caps fail rather than bootstrap fictitious zero outcomes. The final schedule remainder triggers PPO update even though episodes_per_update=4 and this probe has only2episodes. Joint action likelihood uses summed autoregressive log probabilities on stored public virtual prefixes, with no simulator branch replay.

The entry requires optimizer_steps>0 and finite nonzero initialized-to-current parameter movement, publishes update/parameter evidence, and saves the probe as evidence_only. The evaluator loader accepts only final_fixed_checkpoint, so the probe is not an evaluable trained policy. No best checkpoint, validation episode, hidden repeat or automatic extension exists in this path. A later longer schedule is another logical configuration and new counted start.

Technical/model defect: none found that prevents the bounded probe after correctness and environment prerequisites. Ordinary lambda-GAE with an inexact critic and conditional-entropy surrogate are declared approximations, not contribution claims. Cost feasibility, completion, actual policy movement and memory fit remain unknown. Total parameter movement could principally reflect the critic; inspect actor and critic deltas and active samples separately before calling actor training demonstrated.

Resolving evidence/cheapest validation: after independent six-call raw acceptance and CPU environment verification, separately release the exact probe. Require two completed episodes, zero truncated episodes, attempts<=12000, actual optimizer steps and finite nonzero movement, actor/critic deltas, complete raw schedule/counters/CPU/RSS/checkpoint lineage and evidence-only flags. Preserve a failed/censored/timeout probe with measured costs and conservative unknown tails. Current-stage decision: CONDITIONAL-ADMIT that single probe; no full training/GO-CONFIRM/SCALE follows automatically.

## Final exact seal — frozen artifacts verified

Root declared the final configs and design frozen. Independently reread the final bytes and recomputed their hashes with standard-library JSON/hash/path reads only; no project-source imports or execution. `work/v6/resume_runtime_design.md` matches its declared final SHA256 `c5c3f3cc3ca16084417732cfc30ef17a8e4988697de137f5859205a79edd498f`. Its exact hash matrix matches every independently recomputed entry below.

All41 manifest entries independently match actual file hashes and the actual flat manifest set. Canonical source-plus-lock identity is `99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0`. The40Python-only canonical identity remains `b0544d269e7b6c32d1497de75e8b9b32d1cf9b0407995c6427b54ee9a525df98`; no reviewed Python source changed. All eight source identity fields and PPO lineage pin the final99f identity. Actual interpreter is recorded as `.venv_v6/bin/python` in the environment receipt and budget. Reviewer has not accessed the server or independently imported that interpreter; Root's actual library verification receipt is the execution evidence.

Dependency lock bytes match `515c10bcbefc2dbeb5093fdf7e33736109e171cf66a620a14e4127d10fa60ce7`. Actual CPU-environment receipt bytes match `3df1d61cc4e197885cbc6a1c3f99f99c2701d95b2301586dff19bb66bc3aab3f`; its embedded lock hash matches, and every locked distribution/version equals the actual-import package metadata. The receipt reports torch2.7.1+cpu, numpy2.2.6, compiled_cuda=null, cuda_available=false and threads1, together with exact wheel hashes. The underlying offline-setup receipt is READY_CPU_ONLY, records library-import verification, zero training/physical evaluations, one-CPU affinity and2GiB memory limit. These are sufficient CPU-only dependency prerequisites for this scoped attempt; no policy/trajectory was invoked to establish them. No guarantee of future PPO runtime success or memory fit is inferred.

Final budget administration sum independently equals64.676263398 measured CPU seconds, including retained failed setup attempts. Pending administration is empty; upper reservations are zero; ordinary evaluations/training starts/configurations/steps remain zero. Start/deadline and all caps/reserves remain unchanged. Execution hold is true, approval lists empty and confirmation_open false at the final review point. This reviewer neither modifies nor opens them.

| Runtime filename | Config-byte SHA256 | Runner canonical approval SHA256, excluding only label |
|---|---|---|
| V6_CORRECTNESS_PATH_LEGACY.json | ff0d3ad9759fb807196fbe1c63dcd2ae7e1ca92f0f16c6a8e05b5d03680a6730 | b4c3ebc31b7b6f7117f6ac2d4818d8e7554ecfdbc0376b71dae6dd79a7dd5e27 |
| V6_CORRECTNESS_PATH_STEPPER.json | bdf9193a27f7cdf1a4ff378d6503862ffe46935ae8edc4ef1f27033f22b0598a | 825031d8839795a5cb3be3e0a32de86ec333d3e3d9d65bf4ae8f0c98911ebadc |
| V6_CORRECTNESS_STALL_LEGACY.json | fe96f061135e8e27a419d1e63b7a100940079c1e9c08d9c283c5ff4049f2d449 | c9683afea8553fd2fd35d5a9e71c91ea80b3c53837ec52884a95bf333cc3d4fb |
| V6_CORRECTNESS_STALL_STEPPER.json | f3fdbbe6750607b7f5d4d2218fa7629ebcf7edd1c4b7cb0d6ab8c88c07962b9d | 3b784c267f904c58c902c5ade018f8bb18bdf8b0392be6c369a1f021ae2d0769 |
| V6_CORRECTNESS_CENSORED_LEGACY.json | 9b4fc52746638fe3c5d865d1173166a116131fd95dd136940f3ca2dbe0f470fe | f2aee8ef010bae15b2306a13609aadb5b17735fe1bc3e582584c489386f63c46 |
| V6_CORRECTNESS_CENSORED_STEPPER.json | 9e90ad4c6b9e5680689bb5f85776ba144803551e4144bc34868159fd522c9e52 | 95172515320419bfcb99c2181c323806defeeb590762972fde452748ec9d0d47 |
| V6_PROFILE_LEGACY_MATURE_CALENDAR.json | 860a1cd240f7b451877e0780b1bcbc522629f2f32b37065772b3ecf4b8f99f22 | fba0384345815ff7df55c885a16dd4a1330347d9b3682b5b17cabf44fb55cf76 |
| V6_PPO_PROBE_INIT_1.json | a5e4b2d64e0d3a845d736b1ad8e36753208cd8fce5470a24b99ca46c5b150568 | e829a956fce1bfec88f9f48a2c1c07c021a97a9d098ecd6f218160269487530e |

The PPO immutable public training manifest bytes also independently match `2b93f6cb76dfe9017dbd2ed717a26be86c1eb23983225b6bfb74512a17123a60`; declared seed-list canonical hash matches `9102b9cb0a9c11d1142d8a14dfa7fb3c6f68b1a6155d21d5d909c250193b7b1b`. No unused confirmation values were read.

Final decision: no material blocker remains to Root approving ONLY the exact six correctness configurations and final source identity, with ordinary runner resource/cache/deadline checks still required at each launch. The inspected source supports single_process_reviewed=true for these exact reviewed paths; this is fresh reviewer support, not author self-approval or OS isolation. The profile and PPO configurations have exact identities sealed but MUST remain outside the initial approved config list. After six raw correctness records exist, independently check paired projections, all raw status/resource/counter evidence and the hand27/37/27 anchor before a separate scoped release of profile/PPO. No code change, extra novelty bar, new experiment or full-training/GO-CONFIRM/SCALE permission is implied. Any changed source, dependency receipt/lock or config bytes requires renewed exact review; preserve all failures and reconcile unknown tails before proceeding.
