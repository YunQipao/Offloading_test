# C3 affected composite audit — held source proposal

Only new source `v7_d_model_check_rev1.py` and this contract were written. No target/Torch import, AST execution, syntax check, forward/backward, physical episode, training, ledger, live source or review modification was performed by the author. The source is not old C1 audit relabeled; it implements only the three affected categories explicitly requested at the end of research/v7/rl_rev1_source_reliability.md.

## Invocation and required fields

Promote only after independent review to `scripts/v7_d_model_check.py`, or an explicitly reviewed finite runner whitelist entry; this proposal does not change the runner. Existing model_check accounting is oneordinary+onetrainingstart+newC3logicalconfig, zeroCF/physicalepisodes/physicalsteps. Source is held until Root exact code/config/input/resource gates open.

Inner required fields:

- phase=V7,operation=model_check,ordinary_units=1,training_starts=1,counterfactual_branches=0,physical_episodes=0,max_learning_related_steps=0,launch_authorized=true only in later sealed execution spec.
- run_id; one fresh integer model_seed other than archived7308001; max_public_rows=256.
- logical_configuration exactly the validated C3_BC_JOINT_PPO_VALUE_SECONDS defaults, integer value_unit_ms1000, including full unchanged config fields/schema hash.
- teacher_parent_path: one explicit successful paid fitting teacher directory, e.g. results/v7/raw/V7_TEACHER_FIT_01. Seal receipt.json,target/result.json,target/provenance.json,target/public_stream.jsonl.
- old_model_source_path=`research/v7/frozen_D0/v7_route_d_model.py.txt`, exact requiredSHA8be5456c5fc7ef74d636f9cfb73f3c560cd4b85b93eac0b8661ccd3ca7609ad6. SourceFileLoader imports only this fixed hashed archived reference at runtime; no temporary core.py rewrite or arbitrary source path is accepted.
- source_inputs/source_sha256: complete reviewed dependencies and explicit inputs including current methods/v7_route_d_model.py,methods/v7_route_d_training.py,scripts/v7_route_d_entry.py. Parent outer full source MF/inputs/independent review hashes remain mandatory. Permit must carry launch_gate,spec_identity,run_id,actual source_sha256.

## Category1: units/gradients and initial invariance

One matched initialization seed constructs exact archivedD0actor/critic and revised actor/critic in separate fork_rng contexts. Verify actor state equality, post-initialization global RNG equality, only final critic head divided by1000, and physical initialV agreement at float32atol1e-5ms/rtol1e-5. One recorded public context supplies a fixed synthetic derivative target−12345ms, explicitly no measured return. Compare normalized-ms loss gradients to explicit seconds-u loss; compare seconds-head gradient old/S, hidden gradient old/S² within declared tolerances; actor grads/state unchanged. The actual current PPO value_losses.append expression is AST-matched to the audited normalized formula; this does not execute PPO epochs or claim a trained result.

Validate actual Config rejects C1family,wrong1000unit/type and wrongschema. One actual critic-only synthetic Adam step creates nonempty optimizer state for checkpoint tests; actor optimizer updates0. All such weights remain audit-only, not research candidates or learning curves.

## Category2: trace metadata and observer purity

Reuse the causal prefix of one already paid public stream, up to256observations, stopping once route and nontrivial upload heads are present. Compare archived and revised actors with equal sampler state, and revised record=True/False paths: full actions, legal masks, features, head tensors, log probabilities, entropies and final sampler states must match. New original job/choiceIDs must map exactly to source public choices and chosen action. No physical replay is created.

Real revised SampleCollector consumes that same prefix offline. Synthetic rational rewards/MC returns are then attached solely to exercise real RolloutObserver with an explicitly labeled synthetic completed-evaluator facade. This is **not** a200task physical completion or actual training return. The actual observer's gzip members/footer/probabilities/actions/entropy/rawadvantage/choiceIDs/masks and RNG/weights purity are checked. A real first completed C3episode still must verify actual200task observer output; the toy audit cannot close that empirical issue. No optimizer runs in the observer.

## Category3: chunk/checkpoint/guard bookkeeping

Invoke the actual checkpoint helper using one synthetic completed-count12 and the tiny derivative-only optimizer state. The file is named AUDIT_SYNTHETIC_NOT_A_TRAINING_CHECKPOINT.pt, never produced by a trainoperation receipt, and cannot satisfy production's previous operation=train guard. Check unit/state/counters/RNG/Adam serialization identity without running physical episodes.

Inspect current exact run_one/entry AST for the known literal stop/target/unit/source/own-success guards. Only after exact AST matching, evaluate pure arithmetic/dict guard expressions on controlled data:12→absolute100 means88remaining; nonadvancing/out-of-range boundaries reject; old/missing units reject; resume branch restores4state_dicts and3RNG streams withoutBC. This is source/control-metadata evidence, **not** an end-to-end100episode resumed training test. Actual real chunk save/resume verification remains for its separately approved run. No broad old-D0 source migration is allowed.

## Results and limits

Run-owned assertions.jsonl lists only assertions actually completed. result.json has COMPLETE/FAILED,error,audit counters and canonical0physical-step/action counters; FINAL journal is durable. All physical worlds/episodes/interactions0. One critic optimizer toy step is recorded honestly; actor updates0, no new BC/PPO research training. Any failed condition holds the task under the existing parent runner; no inventedPASS, silent retry or weight deployment.

This one composite audit does not rerun14platform or84baseline checks, prove convergence, establish a useful new algorithm, grant full240training or confirm a real resumed run. Drev1 remains its sole revision and budget/source gates unchanged. Independent B must review the actual proposed code before any promotion/execution.
