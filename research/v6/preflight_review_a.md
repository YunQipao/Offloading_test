# Independent Reviewer A — V6 source/pre-probe admission

Status: CONDITIONAL-ADMIT for preparation and the first six single-world driver checks plus one diagnostic profile, subject to the exact runner/config/resource gate below. No blanket approval for the 32 operational cells, data collection, fitting, PPO collection, confirmation, scaling or publication. This is a source review, not an executed correctness certificate. Actual standard nonlinear MLP and masked PPO cost probes are scientifically admitted after correctness and later exact input/config review; novelty is not a prerequisite.

## Independence and scope

Fresh author-independent reviewer context; shared filesystem and permissions, not OS identity isolation. I read the actual new workload, environment, feature, baseline, supervised, PPO, hybrid, entry and check-helper source before author handoffs. Then read AGENTS.md, TRAINING_BUDGET.json, the public V6 model contract/preregistration and author handoffs. I did not read Reviewer B, any old/new sealed confirmation values, raw experiment results or private held-out conditions. Relevant inherited V5 observation/timing/physical/scalar-helper source was read only to resolve actual imports and invariants.

Only text searches/reads, file-byte hashing and primary-paper web reading were performed. No source import, compile, syntax test, model/generator/environment call, training, profile, server/package operation or experiment occurred. Only this assigned report was written. Tool/provider/reviewer CPU is unmetered here, not measured zero.

## Baseline fairness and scientific risks

The central fairness repair is present in source. Every baseline and learned controller binds every currently delivered unbound descriptor in oldest `(release_ms,id)` order, using the same four legal destinations, virtual capacity reservations and scalar common upload/idle rule. Proposed uploads cannot bypass physical command/ACK eligibility. An ALL_LOCAL action remains legal. The actor gets copied public observations only; reward, hindsight labels, seeds, true remaining service, quota phase/bucket and future radio path are absent from supplied actor inputs. Weights are fixed throughout an episode. These support a fair study of location selection conditional on a common radio controller.

The A–D construction uses host=1, smooth edge supply Q/P versus reset caps, and constant radio factor .68 versus stationary Markov mean .68. Shared tags keep release/work/phase realizations independent of policy and cell. Equal nominal supply is defensible; finite radio paths, cold full buckets, quantization, report occupancy and unused capacity do not imply equal realized useful service. Report them. This is a prospective synthetic shared-event workload; it does not establish deployment prevalence or Linux fidelity.

The ACTUAL_WALL factorial measures total operational effects, including each controller's own measured cost. Its interaction is not a pure CPU–radio physical causal interaction. Future fixed4+1 training is a different clock; any fixed-clock structural evaluation needs separately charged calls. The public preregistration correctly states this distinction.

Selected-route regression is observational: behavior policy, its later actions and contention determine each target. Four-route deployment predictions extrapolate beyond the observed selected route. Completed-only training and validation have survivor bias if anything is censored. Coverage must be reported by regime/destination/class, with completed/censored/excluded proposals. Better validation MAE/RMSE alone does not establish lower system flow; retain same-scheduler downstream mean/EWMA/ridge/zero-fit comparisons.

Two limitations need explicit result labels, not automatic rejection. First, MLP/ridge minimize squared standardized log1p duration and invert with expm1; this estimates a transformed conditional location, not generally arithmetic expected completion time. Do not describe it as an unbiased conditional mean or guaranteed mean-EFT minimizer. Preserve the fixed baseline or prospectively review a different target; no outcome-driven correction. Second, the PPO actor is a shared per-route scorer using 24 route features, while the critic gets 16 global features. It is a real small neural policy, but does not consume every public aggregate that the scalar EFT formula uses. Negative results apply to this representation/training budget, not all deep RL. No architecture search is required before a cost probe.

CPU_ONLY uses average CPU debt/fraction and ignores network in location scoring; it is not a periodic CPU-aware optimizer. SEPARATE uses an approximate phase-prior periodic CPU finish with scalar network costs. Neither is an exact conditional expectation or optimal joint reference. Retain their actual definitions in comparisons.

## Environment API, clock and reward check

`V6Stepper` inherits unchanged V5 boundary, CPU, network, paid report/ACK/command, preparation/validation and two-stage `_invoke` timing. Its new loop finalizes each boundary once, invokes control before holding/service, and stops at endpoint completion/cap before a pending commit. The projection helper excludes implementation-only counters and measured wall/CPU but compares physical state, traces, actions and public snapshot hashes. This is a suitable driver equivalence check against the legacy loop; it is not an independent validation of all shared V5 physics.

`V6Env.step(callback)` advances one public 10ms interval, including empty batches or pending/skipped calls, returning trainer-only negative holding/N in milliseconds. `CountedEnv` converts that to seconds for PPO and supplies exact microtick/termination aliases. Holding uses all required released jobs until usable result. Complete negative return equals mean flow; censored output has no completed mean, and PPO refuses censored trajectory training. At fixed4+1ms there is one callback per step, matching PPO's strict collection requirement. ACTUAL_WALL may skip callbacks and is supported by the normal evaluator; `ppo_one` correctly rejects that collection mode.

No source-level boundary-order defect was found in this inspection. Six executed fixtures, exact paired projection equality, reward/conservation checks and independent hand review of raw event timing remain required. The helper's qualitative assertions must not be advertised as already checked numeric endpoint tables.

## Features, masks, leakage and selected labels check

`FeatureBuilder` validates public-law identity, dimensions and strictly increasing invocation times, ingests only delivered observations and retains bounded delivered usage anchors. Route/global features are finite scaled public values; prior radio filtering uses delivered progress only. Same-batch commits change virtual reservations/debt without physical progress or an extra observation. Local stays feasible and edge masks enforce public buffer reservations. All controllers use `finish()` for the shared radio action.

Dataset collection records public selected features at the decision snapshot, then retrospectively joins the same assignment to a physically committed validated decision. Rejected proposals are excluded and preserved separately. Committed but unfinished labels are null. Duplicate selected job labels are refused. This prevents treating an uncommitted proposal or an unchosen route as a factual completion label.

Supervised fitting accepts only TRAIN completed labels, detects cross-split episode/seed overlap in supplied data, rejects devtest/confirmation records, and fits normalization on retained TRAIN rows. The hash-verified dataset/generation metadata, route feature identity, split/seed custody and exact artifact lineage must be independently checked before launch; self-declared row metadata alone is not trusted provenance. No validation-derived optimizer/checkpoint choice is present.

## Actual MLP implementation and fitting-start check

The source contains a real CPU PyTorch nonlinear MLP, 24→32→16→1 with ReLU, Adam, 20 fixed epochs and batch64, not a decorative scalar update. It checks finite loss/gradients/weights, nonzero parameter movement and Torch/NumPy export parity; inference freezes numeric arrays. Fixed ridge/mean/EWMA are also actual fits. Each invocation is one fitting start, including statistical fits and failures; outer counting must persist reservation before entry. Probe limits allow at most four real gradient updates and 256 TRAIN rows and mark the artifact cost-probe-only, which normal loading rejects. A fit does not perform a physical or validation evaluation.

Readiness conclusion: actual MLP cost probing is scientifically permitted after the driver gate, immutable real selected-route TRAIN data and exact reviewed probe config/resource reservation. No MLP has been executed in this review, and source existence is not convergence, practical cost or benefit evidence.

## PPO probability, gradients, targets and update check

The actual actor/critic are separate two-hidden-layer Tanh networks of width64 by default. Four masked route logits define a categorical conditional action at each oldest-first head. Sampling uses a separate tagged action RNG. All heads share one delivered snapshot with recorded virtual prefixes. Old joint log probability is the sum of conditional head log probabilities. Update recomputes on those same stored prefixes/masks and sums with differentiable `scatter_add`; it does not average heads, replay physics, or resample a prefix. The resulting ratio is for the sampled full-batch action.

The clipped surrogate has the correct minimizing sign; Adam, backward, global gradient clipping and finite-weight checks are actual update paths. Empty location batches get no actor gradient/normalization contribution but remain critic samples and counted interactions. Critic targets are complete undiscounted suffix returns (gamma=1, terminal bootstrap zero). GAE(lambda=.95) advantages use old values; inexact critic plus lambda<1 introduces declared bias. Entropy is a sum at behavior-sampled prefixes, a practical surrogate rather than exact new-policy joint entropy. These distinctions are correctly stated by the source.

Updates happen after complete episode batches, refuse incomplete/stale behavior versions, and keep weights fixed while collecting an episode. Final fixed checkpoint selection is explicit; probe/interruption evidence cannot be evaluated as a trained final checkpoint. A failed/censored launch must stay charged, even if an evidence checkpoint can be saved.

Primary checks: [PPO paper](https://arxiv.org/pdf/1707.06347), PARTIAL_FULL_TEXT pp.1–3 (policy gradient and clipped surrogate equations); [GAE paper](https://arxiv.org/html/1506.02438v6), PARTIAL_FULL_TEXT sections2–3, equations1–18 (undiscounted objective, residual sums and bias/variance distinction). These support only the standard algorithm interpretation, not offloading performance or originality. No source-level math/gradient blocker found; numerical execution remains untested.

## Concrete repairs before dependent launches

1. **PPO schedule does not implement the public preregistration.** Current `ppo_one` insists on `derived_seed(initialization,'training-environment',i)`, whereas preregistration fixes a disjoint seed_base+index block. `CountedFactory.model` also uses one `cfg.payload.regime` throughout a launch rather than the preregistered A,B,C,D episode cycle. Before PPO training, implement the frozen explicit per-episode seed/regime schedule, or prospectively amend and independently review the preregistration. A bounded probe can name its explicit cells; it must not masquerade as the full pooled training design. Reported to Root during review.

2. **Zero-fit offline comparison lacks a source path.** `offline_eval` unconditionally loads a fitted predictor, admitting four model types only. Dataset rows do not retain the public contemporaneous zero-fit selected-route EFT prediction, and the 24 features lack enough aggregate path state to reconstruct the full original scalar prediction. Before collecting data, preserve that causal scalar prediction in the selected row and implement a counted zero-fit offline branch, or freeze an equally reviewable representation of the original public forecast. This preserves the five-scorer plan without inventing counterfactual labels or free extra simulations. Reported to Root during review.

3. **Current proposal JSON is not an executable finalized config.** Examined initial fixture/profile/operational proposals lack the `max_environment_steps` required by `v6_entry.validate`, have `source_sha256=PENDING` and `launch_authorized=false`. Training additionally requires run_id and exact training config. The new runner must finalize complete immutable configs before launch; do not merely approve the proposal hashes and discover avoidable failures under the budget.

4. **Final runner remains unreviewed.** At the last text inventory in this review, `scripts/run_v6_experiment.py` and `scripts/v6_budget_accounting.py` did not yet exist. Operational execution approval cannot be unconditional. Review actual completed source for snapshot/hash enforcement, resource/affinity/threads/GPU0, one launch per seed/config, locks, wait4 child-inclusive CPU, durable attempt/progress accounting, conservative crash tails, duplicate refusal, deadline and reserve checks. Entry does not enforce those global duties itself.

The first two repairs affect dataset/PPO stages and do not require changing reviewed driver physics or canceling the initial checks. They are compatibility/design repairs before outcomes, not evidence that a neural method failed.

## Allocation and release check

V6 is separate: deadline 2026-12-07T12:53:05Z, CPU86400s, ordinary160, six configurations, 18 starts, aggregate1,000,000 interactions, GPU0. Preserve at least21600s CPU, 40 ordinary, five starts and250000 interactions; the public design actually plans48 confirmation calls, which must remain available if that plan is retained. Historical177/200 and CPU history stay immutable. Setup/administration reservation2400s is not free CPU and cannot be counted again as target wait4 CPU. Unknown reviewer/editor/provider scopes are unmetered.

Initial permitted scientific scope is exactly three fixed4+1 fixtures×LEGACY/STEPPER=6 separate ordinary attempts, and one fixed4+1 legacy mature-calendar profile on the declared seen development seed=1 diagnostic attempt. No execution by this reviewer. Profile overhead belongs to process CPU; only exclusive self times are added and no speedup or V5 rescue claim follows. Failures remain charged and are reviewed before any replacement.

Root may release those up-to-seven calls only after a completed runner review, finalized exact config/source/input hashes, fresh verified resource enforcement and durable reservation. The six checks must pass paired physical projection equality and raw event/holding/conservation review before any representative data/probe. The 32 operational cells remain a prospective ceiling; their eventual release needs the correctness evidence and a separately exact finite allocation. A failed fixture is a repair gate, not permission to skip that case.

Prepare actual MLP/PPO probe configs now. Later release requires immutable dataset/input hashes and complete source identity, exact environment seed/regime lists, real gradient limits and fixed algorithms, thread/resource/CPU/wall caps, counted starts/configurations/interactions, no hidden validation/checkpoint evaluations, and a recorded non-evaluable probe checkpoint. Full training ceilings are chosen prospectively after actual measured probe cost, not fabricated throughput. No full training or confirmation is admitted by this report.

## Six-field current-stage decision

|Field|Reviewer A assessment|
|---|---|
|Covered claim|Fair public-information location controls; plausible actual small MLP/PPO implementation; source-only driver/clock/reward integrity assessment.|
|Remaining space|Whether selected-route prediction or standard PPO improves complete usable-result flow and retains any benefit after measured control cost under four declared synthetic regimes.|
|Technical/model defect|Unresolved PPO public schedule mismatch and missing zero-fit offline path; current proposal/final-runner gate incomplete. Endogenous labels, transformed regression target, quantization and finite-path supply caveats bound claims.|
|Resolving evidence|Reviewed final runner/config hashes; six paired fixture records and hand event review; repaired dataset/zero-fit and PPO schedule source; then exact cost probes with actual gradients and complete accounting.|
|Cheapest validation|At most six one-world fixture calls plus one diagnostic profile; then separately exact bounded actual MLP/PPO probes with frozen real data/seeds. No 32-cell automatic release.|
|Current decision|CONDITIONAL-ADMIT initial checks/preparation. Support actual standard-learning cost probes after prerequisites. No performance/novelty failure finding; no GO-CONFIRM/SCALE/SUBMISSION/publication.|

## Reviewed byte identities (pre-final-runner snapshot)

|Source|SHA256|
|---|---|
|simulator/v6_env.py|895f0ca4e06b59f1052eba5d3568afe8edfa1230863d895766f2aebaa7bd4d6c|
|simulator/v6_workload.py|b20a15592f67ab9ffa6102394eca5b12196ea1b19c7ef2322f78f7c2026cf1cd|
|methods/v6_features.py|826ac0dbdb675f7ffa6ee6e5af58e3a9e529e5af53983219de8b954db251867d|
|baselines/v6_policies.py|963ceb9cbdbb8452dfcc714114bc683df0ec3a3a79fb582e60f5b6ae047b4903|
|methods/v6_supervised.py|272686a76e0fdaf5eee0365d8b143c234ca3ee1377da32963c55f5cb93a808f7|
|methods/v6_ppo.py|9ac2edc71f16d2dc80703e786d884e87cc37b92c18a48bf32e55809e94875d6a|
|methods/v6_hybrid.py|58e0b565f5ea1facecd0a0d3fb2fb73ab2850daca7e01a93f1fcd6c0d47d70ef|
|scripts/v6_entry.py|deea97010da4b763c026d6fe6674a6e38b7b1c35bb99e9cbe6a11ff9ac60448f|
|scripts/v6_checks.py|45e3591e1c5d7c1e8a0d37396e0a2281314f406890c0dea2180547a66333194b|

Any later source change needs a reviewed diff/new hash before relying on this assessment. Runner/exact-config approval will require an addendum or fresh review of those actual completed bytes.

## 2026-12-04 dated source-repair reassessment

I independently read the repaired entry/PPO source before the integration author's appended explanation. Verified byte hashes: `scripts/v6_entry.py` = `4eab63ff4320e1fa0815a8a3a95e1f8fd408477d79443a54e792f0f244f84658`; `methods/v6_ppo.py` = `2ea39a37828c3b886b9a098c7412d9fe25cccfc974b0d5a5a8dca7423474259f`. The public training namespace manifest read for this check hashes to `2b93f6cb76dfe9017dbd2ed717a26be86c1eb23983225b6bfb74512a17123a60`. No import/test/compile, source execution, target call, sealed value read or other artifact edit occurred. The earlier snapshot and findings remain historical; the following supersedes the two repaired source blockers, not the uncompleted execution gate.

### Public namespace and four-regime schedule recheck

Resolved in source. `public_training_schedule` reads the hash-verified public manifest, matches initialization identity and initialization seed, checks the declared namespace formula/bounds, and requires explicit equally sized nonempty seed/regime lists. The lists must be exactly `seed_base+i` and `ABCD[i%4]` for the finite prefix starting at zero. `CountedFactory.episode_metadata/model` now selects CPU/radio law by that validated episode seed, rather than one launch-wide regime. Reset evidence records the regime and episode index as trainer metadata. The actor still receives only its lawful observation, not environment seed or private schedule identity. Checkpoint lineage includes both the public manifest identity and a canonical seed/regime schedule hash.

This matches the public prospective namespace and A–D cycling. Exact finite episode counts and hashes remain later config approval duties. A two-episode probe would cover A/B only and should be described that way; a complete four-cell cycle requires at least four episodes. No outcome-driven seed substitution or new scope is authorized by this repair.

### Saved zero-fit duration and offline scorer recheck

Resolved in source. `MixedBehavior` records `zero_fit_remaining_ms` from `view.average_eft` for the selected destination before its virtual commit, on the same precommit prefix as the stored features. I checked inherited `_route`: its command, queue, upload, CPU and return expressions are durations from the snapshot; it does not add absolute `now`. Saving this value directly is correct. Subtracting snapshot time would be an error. The field is a causal public forecast, not an unchosen factual label.

`offline_eval` explicitly admits ZERO_FIT along with the four fitted scorers, evaluates this saved scalar on the same completed held-out selected-route rows, and does not fit or load a fitted model in that branch. It retains one ordinary charge per declared episode per scorer, commitment/legal-mask checks, finite public features, duplicate rejection, null censoring, and completion-minus-decision target identity. Fitted family names must match their frozen artifact. Root must still verify immutable split/seed provenance; ZERO_FIT has no fitted TRAIN seed set to check. Accuracy remains behavior-dependent and completed-only, with no counterfactual or downstream guarantee.

### Actual PPO parameter change and accounting recheck

Resolved as prospective instrumentation. Detached actual initialized named parameters are retained before optimizer use. `parameter_change_evidence` computes current-minus-initial float64 L2/max differences, jointly and separately for actor/critic. Actual optimizer attempts are journaled immediately before `optimizer.step`; successful returns increment before finite-weight validation, preserving returned but nonfinite work as a counted failure. Completed entry and final trained checkpoint require at least one returned update and finite nonzero total movement. Checkpoint payload retains initialized references and metrics, and restore preserves the original reference. Nonfinite interruption evidence uses null metrics and cannot satisfy the successful-training condition. Probe artifacts remain evidence-only and non-evaluable.

The instrumentation proves nothing until run. Future probe review should inspect actor/critic deltas, active samples and policy minibatches separately; total movement alone can be caused by the critic and does not show a useful learned actor. Existing actual surrogate/backward paths are unchanged. Journal also rejects regression of cumulative top-level integer counters across episodes; per-episode step indices remain explicitly separate. Outer crash/resource accounting remains necessary.

### Independent hand timing anchor recheck

Read `BASE/work/v6/hand_timing.md` without editing it and independently compared its chain against fixture definitions, script, `_boundary`, `_release`, `_serialize`, `_serve_network`, `_deliver`, `_serve_cpu`, `_finish_cpu`, `_usable`, `_invoke` and tie ranks. No source mismatch found for its scoped path/local-job1 anchor. Descriptor delivery12 excludes job1 from invocation10; invocation20 commits its command25, serialization26 and receipt27 make local readiness/start27. The nonpreemptive local app needs exactly ten full CPU slots at speed1/2 for work5, completing/usable37 with flow27. The report generated30 waits behind the app, snapshots38 with started/completed IDs giving144 bytes. Delivery ACK and job2 command ACK can both serialize38 and arrive39. Queue/radio/CPU interference described in the proof does not invalidate this chain.

This supplies the previously missing independent numeric anchor for a frozen post-run raw assertion. It is not an executed certificate or whole-episode endpoint proof. Root should compare these exact values against both separately paid fixture raw traces in addition to paired projection/conservation checks; a discrepancy is a correctness hold, not permission to alter physics to match results.

### Updated admission and remaining blockers

**SOURCE-READY, CONDITIONAL-ADMIT** for initial at-most-six driver calls plus one diagnostic profile once the separate exact operational gate is met. The two identified pre-dataset/PPO integration defects are repaired at the hashes above. Actual standard MLP/PPO cost probing remains positively supported after correctness and exact real input/config review; training executed remains zero and no method performance failure is established.

The completed runner/accounting source, final complete launch configs, aggregate source/input hashes, verified execution platform/resource enforcement, fresh preflight/locks/deadline and durable reservations remain outside this addendum's approval. Runner files appeared in the final inventory but were not read or approved in this repair-only check. Root reports four SSH timeouts and a Docker client without a running daemon; this is an unresolved execution-platform constraint, not evidence about scientific feasibility or training cost. Do not start a VM or substitute an unreviewed platform under this report. No 32-cell blanket release, full training, GO-CONFIRM, scaling, submission or publication authorization follows.

## 2026-12-04 concrete future-proposal static review

Read all thirteen concrete proposal files indexed by `research/v6/future_probe_proposal_index.json`, the public train/accuracy/training-namespace manifests, applicable repaired entry/PPO paths, updated TRAINING_BUDGET and public preregistration clarification. No source import/execution, tests, model calls, holdout/peer-B access or data collection occurred. Only this report is appended. This check does not approve the pending repaired runner or release any launch. Root now reports five SSH timeouts; runtime availability remains unresolved.

### Two-episode PPO probe proposal

`V6_PPO_PROBE_INIT_1.json` hashes to `72415c8c91ee90776326c3efd49f044152c108b53516c5ef940ad68f39ee587d`, matching the index. Its initialization seed matches V6_INIT_1. Explicit environment seeds430095256755634176/430095256755634177 are the public namespace base+0/+1, with A/B regimes. I independently hashed their canonical JSON list to `9102b9cb0a9c11d1142d8a14dfa7fb3c6f68b1a6155d21d5d909c250193b7b1b`, matching the proposed seed lineage. No C/D coverage is implied by this probe.

The declared fixed4+1ms clock, cap60000ms, per-episode6000 public steps, aggregate12000 steps and two episodes are mutually consistent. Despite `episodes_per_update=4`, the trainer's final-remainder rule performs one update after these two complete episodes; four optimizer epochs and minibatch128 therefore execute genuine gradients, with actual minibatch count determined by the complete trajectories. The two-episode probe is not accidentally forward-only or a four-episode launch. A censored/failed episode fails the start, does not receive a fabricated terminal tail, and cannot silently trigger a replacement episode. Success requires actual returned optimizer updates and finite nonzero total parameter movement. Inspect actor/critic movement separately in eventual evidence.

The probe entry requests an evidence-only, non-final checkpoint; the frozen evaluator rejects it. max_checkpoint_writes=2 is a conservative bound for normal evidence plus exception-tail evidence, not two checkpoint performance tests. Declared CPU300s/wall600s/memory2048MiB/file512MiB are prospective hard caps, not measured adequacy. They require verified runtime enforcement and a fresh resource check. Normal units=0, one training start, one probe configuration and at most12000 training transition attempts are the correct proposed charges. Actual physics ticks, policy invocations, location heads, gradient attempts/returns and episodes remain separate telemetry.

### Eight TRAIN and four accuracy data proposals

All twelve file hashes match their index entries. Each episode ID, seed, regime and split matches its respective public manifest: two TRAIN episodes per A–D, one accuracyval episode per A–D. The twelve seeds/episode IDs are distinct and the visible TRAIN/accuracy sets are disjoint. No reserved confirmation values were needed or read. Manifest hashes in proposal provenance match actual public bytes: TRAIN `5918f9ab0b2678e8b18bc36a335329c7309524c2c7c5a4914ad0147866d9a96b`; accuracy `d929407db87048d0a2f01ca04c6eee6ffab383d78d47ab56d12e81a5b97d467b`.

Each proposal is one normal dataset episode, normal_units=1, fixed5ms, 60000ms cap and6000 attempted public steps, CPU120s/wall180s/memory2048MiB/file128MiB. These are twelve ordinary units, not one batched trace. Together they allow72000 collection transitions, plus the separate12000 PPO probe transitions. Dataset generation and PPO training are distinct operations; these proposals do not include an MLP fit or authorize opening accuracy labels to fitting/normalization.

Behavior is prospectively fixed at probability.5 uniform among legal destinations and otherwise deterministic AVG_EFT, using a tagged behavior RNG and the same full-batch/common-radio rights. Selected precommit features and causal zero-fit remaining duration are saved; only retrospectively committed same-route outcomes become factual labels. Uncommitted proposals are retained separately, and censored labels stay null. Report route/class/regime coverage and exclusions; the two episodes per regime are not a guarantee of adequate action support. Source metadata currently groups destination counts; class/regime summaries can be derived from retained public mark features and declared episode regimes and must not be invented as measured coverage before collection.

### Configuration identity and reserve clarification

The prospective clarification correctly makes two-episode PPO probe and64-episode PPO training different logical configurations. Mean/EWMA/ridge/MLP plus the two PPO schedules total six, exhausting the whole-phase six-configuration cap; there is no spare revision configuration. The earlier paragraph calling the sixth slot unallocated is historical and superseded by the appended clarification. Exact full-training ceilings and their identity still require later approval after measured probe cost. No probe checkpoint warm start or free repeat is permitted.

TRAINING_BUDGET now protects48 ordinary confirmation calls, leaving112 outside that hold under the unchanged160 cap. CPU remains86400s with21600s held; starts18 with five held; interactions1m with250000 held. The budget now conservatively reserves3300s for unreconciled setup rather than the earlier2400s; this is a reservation, not measured zero/target CPU. The proposed data+PPO target CPU ceilings total1740s (12×120+300), before separately charged administration and prior reservations. This arithmetic is not a grant to spend or evidence the workload completes within those caps.

### Specific pending points and decision

1. PENDING source/lineage hash fields, false launch/single-process review flags and gate status deliberately make these proposals non-executable approvals. Final source/config hashes must be sealed after runner repair, and relative public input paths must become hash-verified immutable runtime snapshot paths. These are expected pending fields, not evidence of a failed experiment.

2. Clarify the scope of the authorized1m aggregate interaction ceiling before sealing. Entry and the inspected runner field definitions track normal data steps in `environment_step_attempts`, while `training_environment_steps` reservation is zero for kind=normal. If the authorized aggregate ceiling covers collection/evaluation as well as training, the72000 possible data transitions must enter the charged aggregate and its reserve accounting. Recording them only as uncharged telemetry would be insufficient. If the ceiling is explicitly training-only, state that interpretation in the frozen contract. This scoped field check is not approval of the pending runner implementation.

3. A dataset forces full physical trace at a60000ms cap. The kernel emits23 CPU and four network trace rows per tick, before other events; a long/censored raw trace can exceed the proposed128MiB per-file limit. The2GiB whole-process bound likewise has no measured adequacy yet. Before collection either freeze a sufficient bounded output/resource reservation or explicitly retain cost-cap failures as charged incomplete evidence. Do not promise all censored raw traces can be fully written under128MiB, silently truncate them, or regenerate failed traces free.

**Decision: SOURCE-READY proposals with the explicit pending points above; RUNTIME RELEASE BLOCKED.** No schedule/algorithm mismatch was found in the two-episode probe or the twelve public data assignments. Exact final runner/config/source approval, verified platform/resource enforcement and the prerequisite six-fixture correctness evidence remain required. The source review continues to support actual standard-learning cost probes after those prerequisites. Training remains unexecuted; neither lack of runtime access nor pending hash fields establishes an MLP/PPO performance failure. No blanket twelve-trace/probe/32-cell launch approval, full training, GO-CONFIRM or publication follows.

### Same-day clarification: training-step scope and dataset trace recording

Root supplied the user's explicit wording `累计训练环境交互`: the1m ceiling is cumulative training-kind public-control transition attempts, including PPO empty/no-op attempts, not ordinary evaluation/data-generation ticks or their separate step telemetry. Under that clarified authority, dataset steps correctly do not consume the training-kind ceiling. The twelve data episodes still cost twelve ordinary units and record all resets/public steps/internal ticks; report combined physical activity separately and do not call1m a ceiling on total physical simulation activity. This resolves pending point2 above; update frozen budget/preregistration wording to prevent the broader interpretation in earlier report prose.

I source-reviewed the actual small recording repair at entry SHA256 `730fea49fb35ec65d961a51b38d7ab0ba1d195acb52363f15c30734f17333bfc`: `CountedFactory.model` now passes `record_trace=payload.get('record_trace',False)` rather than forcing true for datasets. At the last config text search the twelve proposals did not yet contain an explicit flag, so the new default already means false; explicitly freezing `payload.record_trace=false` and refreshing proposal/index hashes is clearer before final sealing.

This recording change is scientifically acceptable before any target. Kernel `_audit` still increments/enforces event counts; the flag controls only append of full event dictionaries to `self.trace`. No transition, queue, service, observation, command, result, conservation assertion or holding/reward calculation reads that trace. Dataset labels use committed decisions plus per-job completion summaries, not tick trace. Raw decisions, per-job outcomes, workers/reports/airtime, counters, exclusions and chosen-route features/zero-fit predictions remain retained. All data proposals use fixed5ms, so reducing recording/serialization CPU does not change their declared physical policy clock. Small driver fixtures still force full traces and retain independent raw-timing validation. This addresses the specific128MiB full-tick-trace risk; it does not establish measured memory/CPU/output adequacy or release any runtime gate.

Final status remains SOURCE-READY / runtime release held for final runner repair review, finalized source/config/input hashes, correctness evidence and verified resource/platform availability. No VM, remote execution, data collection or training was performed or authorized by this review.
