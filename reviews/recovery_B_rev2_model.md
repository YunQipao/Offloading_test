# Independent Reviewer B — B2-B2 rev2 Gate1 model review

Status: **GO-EXPLORE for the exact final source and twelve configurations below, model/system scope only.** Reviewer reads/parses/hashes only, never imports or executes target code, never runs environment/planner/tests, never modifies reviewed source/configs. This report is the sole writable artifact. Engineer source/spec/config handoff has been inspected without execution. Review independence is procedural, not OS identity isolation.

## Covered claim

Read all twelve archived `results/raw/20261203T1452*/config.json` and result JSON, and their archived `source/prototypes/recovery_e1.py`, before author proposal and B_analysis. Independent hashes of all twelve archived entry sources agree; original source SHA256 is 22ea4209c095b857372acc21c05f3d8d745d52893fb7673236fd4035f5110a52. Original negatives remain: D1 all actual 15; D2 one_step21 against normal/reference20 (prior one_step20 against normal/reference18 by earlier analysis); N0 one_step9 against normal/reference8. Singleton normal rules were identical. This review does not overwrite or reinterpret those data.

## Remaining space

The frozen revision restores six packets/object partition (3,1,1,1) and replaces the misaligned one-step score with two-decision common-belief rollout, fixed criticality tail and final-task completion objective. This is a finite mature-tech adaptation worth a falsifiable Gate1 check, not a novelty certification. D2 explicitly changes the diagnostic condition to slower feedback, a predetermined opportunity gap and a burst; its frequency and robustness are unvalidated and it cannot retroactively rescue original D2. Performance cannot prove novelty.

## Technical/model defects to exclude

Require positive integer duration one tick; receiver objects ready only after all packets; one fixed CPU, nonpreemptive, lowest ready stage ID, predecessors 0→1 and 2→3; feedback send+2 (D1/N0), send+4 (D2), application actual start/finish+2. Legal sends use common observation and only unsent/declared-loss packets at the shared opportunities. Actual selected branch/private state/future loss must never enter policy. Conditional belief must reconstruct the same observed history with correct weights. Second actions share observations; tail is ordinary causal criticality, not per-scenario oracle. Final stages 1/3 completion charged once. Reference shares all permissions and cap150000/horizon48 fails closed. All four methods require prior expected costs before the single actual selected branch evaluation; planning transitions are CPU-accounted model calculations, never hidden environment executions.

## Resolving evidence: independent paper traces

N0 normal criticality and last-block both send packets 0,1,2,3,4,5 at ticks0..5. Object0 first becomes ready at3 (not receipt1 or2). CPU stages: 0[3,4),1[4,5),2[5,6),3[6,7). C=(5,7), sum12. An admissible alternate order4,5,0,1,2,3 gives CPU2[1,2),3[2,3),0[5,6),1[6,7), sum10. A universal lower bound is earliest first task≥3, last task≥7 (six distinct uploads and at least one CPU tick after final input receipt); sum≥10, achieved by that order. This is a paper feasibility witness, no candidate-performance prediction.

D2 common normal prefix sends0@0,1@1,2@2,3@3; loss ticks0,1,3 erase packets0,1,3. At4 loss0,5 loss1,6 ACK2,7 loss3 arrive; no sends4..7. At8 common transport=(lost,lost,ACK,lost,unsent,unsent), application=(0,0,0,0), CPU idle, object0 missing0/1. Criticality chooses0; last-block chooses3 (singleton obj1 qualifies, obj0 does not). Both legal, both consume exactly one shared opportunity. Criticality continuation0@8,1@9,3@10,4@11,5@12 yields CPU0[10,11),1[11,15),2[15,18),3[18,19), sum34. Last-block continuation3@8,0@9,1@10,4@11,5@12 yields CPU0[11,12),1[12,16),2[16,19),3[19,20), sum36. No-loss branch normal prefix0,1,2,3 gives CPU0[3,4),1[4,8); sends4@8,5@9 give CPU2[9,12),3[12,13), sum21. Thus paper normal-prior costs are27.5 and28.5, respectively, subject to exact implementation matching these frozen rules. This establishes discrimination, not candidate advantage.

## Cheapest validation

Await exact source/spec and twelve immutable config hashes; inspect statically, correct only through engineer, then rehash. Original runner requires Linux affinity, RLIMIT_AS256MiB, RLIMIT_CPU30s, wall45s, one reviewed nonforking process, GPU0, immutable code/config whitelist, fresh preflight and durable registry/one-unit reservation. Director still must reconcile queue/budget/resources and approve exact manifest. Exactly12 scientific calls; no reference/replay extras. Failures charge units, preserve PARTIAL, no unapproved retry or cap changes.

## Current-stage decision

**GO-EXPLORE**, model/system scope: final source d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee and the twelve Director-attested wrappers below. Independent static review and handtraces found no unresolved model defect. This permits at most12 one-unit evaluations after A/Director and fresh runner/budget/preflight gates; it does not certify novelty/performance, authorize extra environments or lift global execution hold by itself.


### Submitted source and contract inspection

Source final SHA256 `d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee`. Reviewed `initial/observation/actions/transition/normal_action/Planner/execute/validate/main` from text. `transition` receives a hypothetical prior vector in planning, actual vector only inside `execute`; planner model excludes realized_scenario. Every selector receives belief/public observation, never physical state. The conditional probabilities are correct: immediate cost averages current equal-weight belief and each child gets mass |child|/|parent|. Filtering within an already conditioned parent preserves full history even when status tuples later coincide. No future realization is passed through the score interface.

Root first-action enumeration followed by rollout remaining1 optimizes exactly one more positive send, skipping forced gap/drain ticks while still conditioning at every boundary. Remaining0 allows exactly one fixed criticality action at each observation; this is a causal tail, not a scenario-wise oracle. Intermediate completion costs are zero; only stage1/3 finish adds absolute completion tick once. Public-terminal drain costs zero. Reference uses the identical work-conserving legal action set, fixed CPU and same conditional beliefs; final correction counts/memoizes terminal beliefs toward150000 and raises Incomplete beyond that cap. Horizon48 raises Incomplete, never returns a fake finite penalty.

`expected` recursively uses the same closed-loop `choose` as actual execution for each of the four methods, including future replanning by the two-step method. It runs before execute. Its costs are not the root rollout-tail forecast and are not inferred from selected-branch outcomes. There is exactly one execute invocation in main and none in Planner; pure prediction transitions are separate counters. They are legitimate algorithm operations, not independent environments/samples; full wrapper resource CPU includes their cost. Explicitly do not infer uncached online latency from cache-warmed actual_decision_cpu.

All twelve authored config payloads and resource wrappers match spec and manifest by independent JSON/byte/canonical hashing (read/hash/parse CPU0.001276s; shell/editor/tool overhead not included). Source AST audit is engineer evidence only; independent reviewer did not run it. Authored wrappers had attestation false and remain archived as review-only inputs. A Director attestation-only/resource-only approved set is required before execution. No implementation defect remains open after static inspection; this is not independent reimplementation certification.

### Common feasibility and resource limits

All policies must send a legal packet at each available tick. At most six initial attempts and three successful declared-loss retries are needed. In D2 every lost initial attempt is at tick≤3 and declared by7; once opportunities resume8 at most nine total sends complete by12, giving all receipts by13. Conservatively all9 CPU service can run after13, finishing by22 and public completion by24<48. In D1 all losses are declared by3 and at most7 sends complete by6 with receipt≤7; all8 CPU service and app drain finish≤17. In N0 six sends finish by5, receipts≤6, four CPU service and drain finish≤12. These coarse bounds hold every work-conserving ordering, so exact reference does not require an illegal/infeasible action surrogate.

Director proposed before any launch a shared resource-only increase to1CPU/512MiB/60CPU-seconds/75wall-seconds/GPU0. B accepts within original overall envelope, with all twelve methods identical limits, no payload/seeds/opportunities/algorithm/horizon/150000-cap changes, no after-failure tuning, and no budget reset. It supersedes the engineer review-fixture30s/45s/256MiB bounds solely for the approved wrappers. Worst-case reservation720CPU seconds must fit remaining ledger; runner whitelist/preflight/affinity/rlimits/fsync/lock still mandatory. The current runner is byte-identical to archived original, SHA256 b85e4fc66718b7906f7b92db6a9da07ec576afbd91cf1e44e576584726852a85, and supports these limits. Director must verify staged aggregate code manifest and fresh remote resources; B does not access server or launch anything.


### Exact final wrapper certification

Independently read/hashed all twelve Director wrappers under `work/recovery/B_rev2_approved_configs` and compared against preserved author wrappers: changes are ONLY single_process_reviewed false→true, CPU30→60s, wall45→75s, AS256→512MiB. Payload, seed0, one-unit reservation, GPU0, data-none and entry remain identical. Manifest file-byte hashes all match. Final source remains d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee. Read/hash/parse checkCPU0.001259s, excluding tool/shell overhead. No target code, model transition or executor was run by reviewer.

|Approved file|File-byte SHA256|Runner approval digest (canonical wrapper excluding label)|
|---|---|---|
|R2-D1-causal_reference.json|5672f64c63abc5b8a4674daf084889cbd6f0f1986deccae0826f1ea22c5e5120|48fb08b0c9b019c3ecf110c516c6954bdf69d14d8051a4cfa47a0e77fe98b48b|
|R2-D1-causal_two_step.json|1e9457ce4dbb2dbdf86a79d920fe73224d69257035d55fc77f765481acb6706b|639aca7334df929ab63914af5b7323ad7a03cd33ea000300318bafd5c5f57da2|
|R2-D1-criticality_recovery.json|c7b721bdc9b464ea669783d6f9d235b242f33c48b90d0290cac6c6df69753907|273651c9e7385e51402426831ca9c7e2114840da48de3207323664284f34a2dd|
|R2-D1-last_block_first.json|65513542d7ed8e3ffcce036307e679e73c1c9dc79cb9c02f388a30155515e5a1|a6b9fa1b4e084c164f527a3cc63d4379166ded0b0b8307590ec1cc8f9b439e60|
|R2-D2-causal_reference.json|5f844d81fd3fd5d98054d2c4c2f28147c0d0f1138a4c79aa2920c53733b377b8|6a082753a8577d3d3c86f6ed3cceb81cf7c34e9d80d173d73a1c995adde04581|
|R2-D2-causal_two_step.json|95b6e5a1311291379a2cbd68324b958e553d8f07d974e74acd5d9f0bbbf4d468|d4d2883638423b5942f75343c0ac0af87acf99df8fe2d4477f36d9cb5e6b6666|
|R2-D2-criticality_recovery.json|078af4280d976de565bbb6f3521b3b51f120bce55a71c8f0653b3170668ab5a8|5307aba528342ec154b05e98fe5c495afc0671ad7638670875db556baea4fae7|
|R2-D2-last_block_first.json|43c185669f0b1781085526643aabe636b07ad143371b819e9246c3caa65f2cda|53c39c5471e5378912c4b1b3b0c61c1841be55115aad27232f5b0bf01c164b39|
|R2-N0-causal_reference.json|d473c7d4801bfa64e4b156bd6120e462321d9593b2bff5095b06e14fd6b8dc2b|c240119380e6a72245a84dc7eb90d44ecfbca716cea002252796eedff7c1704d|
|R2-N0-causal_two_step.json|e008c2db71ffaca863e8ca29a716844b80bb86ab90df5361ac519873e8acf9de|97b9d8c95ea84886cfde471cdc7771878a3025b64b589c9771a064ad6c784d70|
|R2-N0-criticality_recovery.json|c4646e7d26d3c26df6b0aa5f344ccc5c8d4a0af15dd3b5e5ebcec6e52d8f1dfa|a14e045d9c6b16df4d48a612acef7f013c8308ef66748f5ddeeb44e2977a6083|
|R2-N0-last_block_first.json|1b5c03e1968b42d7ee9685b6664c47fefbbf2d744cb8135bdd39fe5d0f784620|52d273ebdfa3b41b9db5231c3456eaaf2511f28c9e20b1d727c29cbf74cfe96e|

If staging changes ANY approved source or config field, rehash and check before launch. Project aggregate code manifest must include this exact source and be whitelisted by Director after currently running other scientific work completes. No reviewers altered source/payload/configs, no report-only handtrace is an extra environment call, and old B negatives remain intact. Kill criteria remain strict prior improvement over better normal at D1 orD2 and no N0 regression; actual selected loss outcome alone never passes. A positive structural toy result grants exploration only, never novelty proof or deployment frequency.
