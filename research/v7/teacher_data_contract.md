# V7 shared causal teacher data — source contract, NOT execution approval

Candidate source: `work/v7_learning_proposals/v7_teacher_data.py`. This proposal is outside the live source-manifest roots so it does not invalidate the separately resealed platform14 queue. No import, compilation, fixture, physical rollout, data generation, fit or training was performed by its author. Current platform checks are NOT assumed passed.

## Single-parent execution and metering

One permitted `collect_one` call constructs exactly one 20-user ×10-job parent under the frozen application generator, FIXED4+1 clock and exact AVG_EFT/M0_COMMON actor. No fallback policy, retry, second parent, counterfactual clone, randomized future, prediction fit or Torch model is invoked. CLI always refuses. A fresh external Permit and exact launch-authorized spec must match canonical spec hash, full source-input hash, reviewed resource receipt/run identity and reserved interaction ceiling. These references are not self-issued approvals; the existing runner must verify them, enforce locks/resources/time, charge ordinary1 at launch including failures, and settle CPU/RSS. Source proposal does not extend the runner whitelist.

Every attempted `episode.step` is registered/fsynced before the call and consumes one `learning_related_steps` unit, including failed in-flight calls. Completed `environment_steps` are separately reported. No-action advances consume the same budget. Actual location assignment count, upload invocation-head count, nonNone upload proposals and no-action advances are recorded independently. Failed in-flight propagation is flagged `incomplete_advance_accounting`; completed-step values are not silently substituted for the failed call's unknown detailed physical progress. The outer runner must retain an unresolved/blocking record where counters cannot be proven. No training start/config is consumed by collection, but data-related interactions count against V7's aggregate3m budget as directed by Root.

The specimen does not choose an authorized step ceiling or CPU cap. Cost, memory, logging overhead and full-drain feasibility need an exact charged probe before a larger collection queue. Stop at the cap, preserve incomplete data, and do not manufacture complete labels.

## Explicit public enrollment and grouping

Only these exact PUBLIC files are read: MobileNet `research/v7/train_validation_seed_pools.json`, Gray `research/v7/train_validation_gray_amendment.json`; the selected app/rho/seed must occur exactly once in the specified training or validation split. No glob, reserved payload or confirmation input is read.

Before launch Root must freeze and seal `research/v7/shared_teacher_enrollment.json`, with status `PUBLIC_FROZEN_SHARED_TEACHER_ENROLLMENT` and explicit `parents` rows keyed by run_id and containing application/rho/seed/split/parent_group. `training` supports `fitting` and `heldout_signal`; `validation` supports only `validation`. It must be checked globally that heldout-signal worlds never enter BC, PPO, residual normalization/support or other fitting. Source validates its exact membership but cannot independently police all future consumers. Every original parent, prefix, label, variant and branch remains grouped. Signal worlds are a finite development selection screen, not independent confirmation.

## Public and trainer records

`public_stream.jsonl` stores the full detached lawful Public Observation API snapshot and exact validated AVG/M0 teacher action once per actual callback, with invocation ordinal and hashes. Only its `public` object is an actor input. The teacher receives a separate detached copy, so row capture cannot be changed by teacher mutation. Same pre-actor public mask validates the action, followed by the unchanged common guard and later paid validation. All delivered public reports/history remain causal; unreleased jobs, hidden phases/credits and future network realizations are absent.

`transitions.jsonl` stores evaluator-only per-advance exact reward numerator/denominator, elapsed model time, callback ordinal range, termination/truncation and no-invocation status. No reward or evaluator state is passed to the actor. Exact rewards telescope to negative all-required holding/200 after full drain; all200 tasks must be present and usable. Completed or failed results preserve status and unfinished task IDs, never silently omit difficult tasks.

`provenance.json` stores app/rho/environment seed/split/group/source identities/clock and parent world ID separately from actor rows. IDs/seeds/configs/reward/counters are lineage and grouping metadata, never model inputs. The source does not serialize full private config or future schedule. These trajectories are teacher demonstrations, not globally optimal Q values or counterfactual labels.

`registration_progress.jsonl` contains durable ordinary registration, every attempted/completed advance and evaluator-only safe-boundary markers. Safe markers require finalized live FIXED boundary, no pending action and no retained policy callback. They are not snapshots and cannot reconstruct a private world. This version neither offers nor executes a clone hook. B needs a separately reviewed, separately charged live capture/continuation integration; it cannot recover unseen physical state or claim free branches from public streams alone.

## D/C consumers and limits

D may later replay each original public stream through its own `PublicFeatures` history and force the stored causal teacher actions to construct BC traces. This is a distinct source/schema/roundtrip audit, with its CPU and fitting work metered; the collector does not call an actor network or certify those tensors. Its data format intentionally is not falsely claimed identical to D's earlier Torch artifact `records` format. All12fitting teachers, exact source identity and enrollment identity must be checked during that conversion. C can reconstruct only delivered public history and compare filters on these exact streams; a new filter replay is a charged ordinary correctness/diagnostic operation according to the project rule, not exempt because no physics changes.

Repeated callbacks and200dependent tasks do not create independent worlds. Ordinary collection is shared across routes only for identical source/seed/app/rho/teacher/clock; changing behavior or physics is a new parent. This source provides no learned-model coverage, causal-optimum, generalization or novelty claim.

## Persistence and readiness

Each output directory must be new. JSON artifacts are fsynced to an exclusive temporary file then atomically linked into a new final path without overwriting prior evidence; append streams are exclusively initialized and fsynced on every row. Failure contexts and raw partial rows remain. Output persistence failures can still interrupt final metadata; the outer runner must retain process receipts, partial journal and unknown accounting rather than assume zero.

No MODEL/BENCHMARK/LEARNING readiness is granted by drafting this source. Required independent checks include full public/teacher action equivalence, accounting/reward/full-drain identity, public-only prefix replay identity for D/C, exact source/config/pool/global-enrollment integrity, partial-failure recovery and measured cost. Original platform14 checks must be reconciled independently; no blanket pass is inferred.
