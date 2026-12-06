# C3 actual 12-episode probe: value and continuation admission

**Decision: limited GO-RESEARCH for the same frozen C3 replica to continue from 12 to absolute episode 100, subject to exact resume/launch checks and live resource reservations.** This means 88 new real training episodes, not a new initialization or a reset 100-episode run. The probe supports a bounded training-scale path; it does not establish performance, a benefit from changing critic units, convergence, or GO-CONFIRM. Advancement beyond 100 and other seeds/scratch require the next measured affordability decision and the full comparison/confirmation budget.

## Independent raw-first observations

I first read the local `V7_D_C3_PREFIX12_SEED1` receipt, target result, progress and registration metadata, teacher transform and all 12 persisted rollout manifests/decision streams. I then checked the frozen logical configuration and target launch specification and the preceding C3 affected-audit result. No forward pass, model import/load, training, physical execution, source/raw/ledger edit or sealed access occurred. Checkpoint inspection here was limited to existence and a byte hash. The full JSON-only rollout calculation measured 0.917142 CPU seconds for that pass, which is partial reviewer CPU rather than a complete accounting record.

The actual receipt reports SUCCEEDED, exit 0, no timeout, no parent/result error, no unknown partial counter and zero unresolved step capacity. The training target correctly reports PREFIX_COMPLETE, not completion of the entire 240-episode plan. It completed all 12 scheduled episodes, with 20754 attempted and completed advances, 2400 location actions, zero CF and zero ordinary evaluations. Measured target CPU is 1657.410871 seconds; runner CPU is 0.963798 seconds separately; wall is 1717.455561 seconds; peak RSS is 685858816 bytes. These are within the probe's 30000 advances, 2400 CPU/3600 wall seconds and 2 GiB limits. The receipt explicitly leaves startup/provider/final-write costs outside measured target scope.

The actual counters show BC60 actor updates on the paid public-teacher transform and PPO676 actor updates plus 676 critic updates. They also show 20641 actor-valid transitions, 23028 nonforced heads and 126 forced heads. This is actual training, not synthetic model-audit updates or model-free replay. The offline transform lists exactly FIT01–FIT12, 1407 teacher macro rows, zero new labels and zero physical teacher episodes. No signal parent appears in that transform lineage.

I verified all 12 compressed observer artifact hashes. Their 20754 decision rows agree with the manifests and cumulative counter totals. All probability vectors are finite/nonnegative, sum to one within tolerance, assign no positive probability to masked choices, and match the selected probability and conditional log probability. Stored and recomputed joint logs agree. Exact rational per-step rewards sum to each whole-episode reward; exact return recursion and reported MC-return values agree. Every observer footer asserts no observer gradient update, unchanged actor/critic state and unchanged RNG, with matching row/head counts. These are consistency checks of actual recorded evidence, not a model re-execution or proof of every implementation property.

The first real episode has 491 macros, 200 required jobs in metadata, whole reward -23859/40 and matching exact return/reward recurrence and completion footer. Thus the prior synthetic-observer audit is now supplemented by real episode evidence. A probability trace alone does not establish that a policy is effective.

## Fixed-plan and numerical-revision scope

The receipt, result and progress share runtime source seal `538157a477bdf8f1a025b2e3d73578625ea07a7295f0de465518efc74461a081`. The actual run is fresh C3, model seed 7308101, replica 0, Drev1/1, value unit 1000 ms, logical horizon 240 and resource stop target 12. The logical configuration hash is `346d46f39c03f7e16aa68f9d763e4bfb41cce8c837cfa4c9cba1c57ea4ae19dc`; it agrees across result, progress and persisted episode metadata. The standalone configuration file has a different byte hash because file bytes and logical canonical contents are distinct seals.

The configuration retains the preregistered settings: BC10 epochs/batch256, PPO4 epochs/batch128, learning rate 0.0003, gamma/lambda 1, clip 0.2, entropy 0.005, grad norm 0.5, value coefficient 0.5 and max episodes 240. There is no observed change from a 240-episode objective to a 12-episode scientific protocol. The affected audit preceded physical training and records eight PASS checks, including physical-value initialization, normalized loss chain rule/actor detach, metadata purity, serialization and absolute-boundary guards. Its resume exercise was synthetic: a real continuation still must check the actual saved state and progress.

Continuation must restore this exact checkpoint's model, optimizer, RNG, counters, seed, enrollment order and logical configuration. It must start at completed episode 12, avoid repeating BC or teacher preparation as a new optimization stage, and stop at absolute 100 under the audited source. Any necessary execution packaging must preserve that lineage; it cannot become a source/hyperparameter revision. I have not loaded checkpoint internals and do not replace the independent technical resume check.

The sole critic-coordinate revision is spent. No new reward transformation, LR, architecture, policy-mask, actor-feature, loss-weight, clipping or unit search is admitted. Original C1 raw artifacts, its actual completed prefix and the numerical mismatch diagnosis remain intact. C3 has a different fresh initialization/model seed, so differences between C1 and C3 training traces cannot isolate a paired effect of unit conditioning. The probe's training rewards are mixed on-policy outcomes while the actor changes; they are not frozen greedy evaluations or a matched strong-baseline comparison.

## Measured affordability and the next actual training chunk

The probe costs 138.117573 measured target CPU seconds and 1729.5 advances per episode on average. The following are simple linear estimates, not actual future usage or hard bounds:

| Scope | Estimated target CPU | Estimated advances |
| --- | ---: | ---: |
| New episodes 13–100: 88 episodes | 12154.35 seconds / 3.376 hours | 152196 |
| Total through 100 episodes, including the probe | 13811.76 seconds / 3.837 hours | 172950 |
| One entire 240-episode replica | 33148.22 seconds / 9.208 hours | 415080 |

Estimated new-chunk wall is 12594.67 seconds, about 3.50 hours. The new 88-episode target-CPU estimate fits below the per-call four-hour CPU cap with about 2246 seconds of margin. This is credible support for the proposed first chunk, not a guarantee: future action patterns, suffix lengths, observation artifacts, optimizer work and system conditions can change costs. The probe includes one-time BC/transform work, so proportional extrapolation is also not an exact marginal model. Keep the exact approved hard CPU/wall/step ceilings and charge all new advances and the continuation start. A resource limit does not authorize silent cap expansion, a performance-selected stop, checkpoint cherry-picking or hidden episode retries.

Stopping forever at 12 would leave only micro-training/cost evidence despite now having a feasible measured path to appreciably more actual training. Therefore continuing this first replica to 100 has scientific value even though no efficacy has been established. At 100, reassess measured cost and budget, then continue toward the original 240 horizon if affordable. Reaching 100 is an execution resource boundary, not a new scientific endpoint or grounds to claim convergence. Failure to reach 240 because of resources must be reported as limited training evidence.

Three C3 replicas plus a scratch C4 replica would cost approximately 132592.87 target CPU seconds, or 36.83 hours, if all followed this same linear rate. Adding the protected 12 CPU hours for confirmation already gives about 48.83 hours before B collection, audits, existing work, baselines, validation and runner costs. Automatic admission of all four would therefore contradict the 48-hour shared budget. One full replica may fit; all replicas are not preapproved. No positive claim should be manufactured by underfunding the mature-baseline or independent validation/confirmation matrix.

Root's earlier remote-ledger snapshot already reserved the active D probe and the approved remaining B collection, with confirmation floors of 180 ordinary, 43200 CPU seconds and 750000 advances. That snapshot preceded this probe's final settlement; I do not relabel it as an independently verified current ledger. Before launch, settle the probe, retain active B reservations and reserve the next D chunk against the live aggregate 48-hour/three-million-advance limits and the six-config/eighteen-start limits. Resume calls consume starts even when the logical configuration is unchanged. This admission does not interrupt or reclaim the 19 approved B parents' allocation.

## Evidence seals and limits

- Actual receipt SHA256: `815e7384aff8cd143452d3b757f732f72fa61b1307a0040c77b784e4341fc2af`.
- Actual target result SHA256: `264c2527f43e4dd500b8d142b0c3806bef464399c56be7ace174fdd04d4ec54f`.
- Saved checkpoint byte SHA256: `279daddabfeb1fa4e1876ce160b63a9c59c2c74ef5ec04c7a70c3070b83c7142`.

The supported next action is exact-source, same-configuration, same-seed real continuation to absolute 100 with finite resources and verified resume state. It is not another scientific revision, a positive learning result, automatic 240/all-seed launch approval, or GO-CONFIRM. Actual later training, matched greedy evaluation and strong-baseline cost evidence remain required.
