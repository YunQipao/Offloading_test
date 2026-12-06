# V7 independent benchmark/oracle first pass

2026-12-06; static source inspection only. No model import, simulation, replay, training, solver, branch evaluation or hidden confirmation read. Author: native v7_oracle; no self-approval. This is design evidence, NOT measured headroom.

## Inspected evidence

- simulator/v5_kernel.py: _eligible (367), _serve_network (392), observation (462), _validate (483), _prepare (505), _commit (523). Kernel header explicitly forbids cloning/replaying evaluator inside online controller.
- simulator/v6_env.py: V6Stepper.advance (89), start/finalization/commit/holding reward; simulator/v6_workload.py: public_law/build_main and fixed 4+1ms versus actual clock checks.
- simulator/v5_workload.py: public capacities and 20 devices ×2 tasks; baseline and feature upload selectors located by static search.
- methods/v6_features.py uses commonradioaction in full policy output; V6 policy controls location but physical action already contains upload ID.

## Important correction

M1 is principally a policy/interface/fair-baseline extension, not a need to replace all radio physics. Existing kernel can switch active_payload at a committed action, persist uploaded bytes, and pause with None. Upload may run only after grant_ready and destination assignment. It serializes control ahead of payload. An already fully uploaded task cannot consume more payload. New policies must retain these causal constraints. Command latency means assigning a task does NOT make its input immediately upload-eligible.

Current _prepare silently converts an ineligible payload to None, and ignores invalid/late assignments. V7 must log proposed/effective actions/rejection reason and predecision public masks; silently repaired output cannot be called a legal actor success. Public mask must not leak receiver completion not yet acknowledged.

## Major gaps

1. No reviewed general clone/restore contract; old Kernel explicitly forbids online private evaluator replay. Evaluator-side offline counterfactual service requires a separate interface and reviewed exception, never exposing object/seed/realization to actor.
2. No complete same-information causal optimum. Looking ahead on a realized seed is offline information, even if the online controller was not explicitly given that seed.
3. No global upload decision counters/masks/choices in old training. Must count location choices, upload choice opportunities, action repeats, and no-action time advancement separately.
4. New workload needs buffer/job caps proportional to declared model, not inherited jobs_max40 with a 200+ task generator.
5. Exact references under ACTUAL_CLOCK cannot casually use variable solver time as matched constant. Establish fixed-budget normative structural result first, and separately replay causal feasible implementation under measured clock.
6. M1 vs M0 requires the SAME jobs/caps/information, changing only upload authority. Historical V6 vs larger workload is not an action-space ablation.

Read sibling ORACLE.md / JOINT_ACTION_ANALYSIS.md / HEADROOM_ANALYSIS.md for proposed mechanics. No MODEL/BENCHMARK/LEARNING-READY granted.

## Minimal executable reference authored later, NOT executed/review-approved

New simulator/v7_exact_reference.py plus configs/v7/exact_anchor.json implements one branch per invocation, root must charge1ordinary+1counterfactual per branch (conservative dual counting). 27 static location vectors ×6 fixed upload priorities =162 branches maximum. No batch executor. Each policy waits for all3 delivered descriptors then binds once and chooses first public-eligible input in its permutation; adaptive upload order, voluntary pause when eligible, alternative binding times and CPU control excluded. Inherited path fixture retains1ms physics/10ms decisions,4+1ms paid control, descriptors/commands/ACKs/reports/results, FCFS and cap. Deterministic work/release/phase/rates publicly declared; no random realization or seed enters controller. No cloned hidden state.

Every branch stores full physical config/result and exact reward identity; physical optimistic bound evaluator-only. Summarizer reads previously charged records, never launches missing branches, labels optimum ONLY within exhaustively completed restricted class. This is a tiny headroom/validation anchor, NOT a complete causal oracle or full M1 optimum. Incomplete enumeration best is feasible UB; independent reviewer must check before run. Initial config launch_authorized=false. No model import/compile/test/run performed by author.
