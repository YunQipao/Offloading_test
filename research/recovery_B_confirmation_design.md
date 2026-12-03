# Sealed independent E1 confirmation design for B2-B2 rev2

Status: DESIGN ONLY; independent ExperimentDesigner, not an approver. No model execution, import, compile, test, transition enumeration, performance inspection, or parameter search was performed. Only the project AGENTS and the two frozen source files were read. The numbers below are input draws and hand feasibility bounds, not measured effects. A/B independent reviews and Director disposition are required before any launch. This report does not authorize a run.

## Entry condition and immutable science

First resolve the essential six-policy challenge on the three original cases. If an objective-aligned generic policy already removes the claimed need for the candidate, stop the complex-method necessity claim; this proposal is not a rescue search. Director must document whether that gate remains open before allocating these 24 units. Original kill/pass/negative E1 criteria and all original failure records remain unchanged. This confirmation neither replaces nor retroactively softens them.

The candidate is already substantive revision 2 of 2. No chooser, criticality tail, CPU scheduling discipline, action set, observation, transition, branch prior mechanism, object structure, horizon, or reference cap changes are proposed. This is an independently sealed extension of harness input domain, not scientific revision 3 and not E2. Every tick remains dimensionless. The four cases support only synthetic E1 condition confirmation; no real-population claim, deployment-frequency estimate, confidence interval, or statistical independence claim follows from four pseudorandom parameter vectors.

Frozen source SHA256:

- `prototypes/recovery_b_rev2.py`: `d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee`.
- `prototypes/recovery_b_rev2_baselines.py`: `4e069a493c49be92bcdb8ead55615ff6c901edcd67099ef83573cd980f4138d8`.

Common science payload: idea `B2-B2-rev2`; four objects with packet counts `[3,1,1,1]`; packets 0–2 belong to object/stage 0 and packets 3,4,5 to objects/stages 1,2,3 respectively; two workflows, stages (0,1) and (2,3); deadlines `[30,30]`; one tick per transmission; one shared nonpreemptive CPU with frozen lowest-ready-stage-index discipline; sender observes transport and delayed application feedback only; application start/finish feedback delay remains two ticks. Horizon 48; reference state cap 150000; retries succeed and cannot be lost again. Priors are uniform over the explicitly listed scenario sets; realized-scenario indices never enter the selector model. Policies cannot choose idle when a legal send is available.

## Input seal: four conditions, no replacement draws

The following schedule and loss choices were specified without any performance query. CPU coordinates were generated once with Python standard-library `random.Random(seed)`, four consecutive `randint(1,4)` calls in stage order 0,1,2,3. Seeds are 202612031, 202612032, 202612033, 202612034 in table order. These are parameter-generation seeds; the run wrapper seed remains the frozen 0, since there is no runtime random sampling. No redraw or sorting was used. A standalone static generator was run; no project module was imported.

Here `0..19` means every integer tick from 0 through 19 inclusive; `[]` is a no-loss scenario. The full opportunities and loss sets in this table are the authoritative seal, not an algorithm that may later select different inputs.

| Case | Diagnostic role | CPU vector | Opportunities | Transport feedback delay | Prior loss scenarios in order | Realized index | Seed |
|---|---|---|---|---|---|---|---|
| C1-DENSE-1 | Dense single initial loss | `[2,2,4,4]` | `[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19]` | 2 | `[[],[2]]` | 1 | 202612031 |
| C2-DENSE-2 | Dense two initial losses | `[3,4,4,4]` | `[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19]` | 4 | `[[],[0,1]]` | 1 | 202612032 |
| C3-GAP-1 | Exactly one planned opportunity gap | `[1,4,2,1]` | `[0,1,2,3,7,8,9,10,11,12,13,14,15,16,17,18,19]` | 4 | `[[],[0]]` | 1 | 202612033 |
| C4-NOLOSS | No-loss negative control with heterogeneous CPU | `[3,2,1,3]` | `[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19]` | 2 | `[[]]` | 0 | 202612034 |

Loss tick semantics are exactly the base transition: only an initial transmission started at a listed tick is lost; a retry at that tick would succeed. No loss applies to an already successful transmission. For these particular sets the listed loss events necessarily strike initial transmissions under every frozen work-conserving policy: C1 has no earlier loss, so tick 2 has no eligible retry; C2 ticks 0 and 1 occur before their feedback; C3 tick 0 is initial. Thus the branch loss counts really are 1,2,1,0, not merely upper bounds dependent on scheduling. No losses occur in the planned gap.

All CPU durations lie in the old 1..4 family, feedback delays in {2,4}, opportunities within the old 0..19 envelope, losses confined to that envelope, and no case adds more than the old family's three potential initial losses. This is not a new hardware or radio regime. Each CPU vector differs from all three old frozen vectors `[4,1,1,2]`, `[1,4,3,1]`, `[1,1,1,1]`. The dense horizon, loss positions/counts, and shorter single gap are also newly fixed combinations, not repeated old cases. C4 intentionally avoids the old homogeneous CPU negative control.

These are independent conditions relative to the old designed cases, not a complete factorial sensitivity study. Dense C1/C2 prevent treating the old structured gap as a prerequisite for every finding. C3 retains one transparent common-knowledge gap; because CPU vectors, losses and feedback differ across conditions, C3-minus-C1 is NOT a causal estimate of the gap effect. No post hoc gap ablation, best-case subset, replacement condition, or pooling with old cases is allowed in this package.

## Hand feasibility and expected invariants, without effect predictions

Capacity is 20,20,17,20, respectively, versus required successful initial packets plus losses of 7,8,7,6. There is ample post-feedback capacity: the latest loss report is tick 5 (C2 tick 1 + 4); C3's tick-0 loss is public at tick 4 and send opportunities resume at tick 7. Work-conserving sends cannot consume the entire dense tail while leaving unsent/retry packets: only six initial sends plus at most two retries exist, with all loss reports available before the tail. No retry remains permanently unavailable. Thus every policy has a finite physically feasible drain under the same opportunity calendar.

A deliberately loose common completion bound uses the last possible successful send at tick 19, receipt by tick 20, then serially drains all four CPU stages. Total CPU demand is respectively 12,15,8,9. Physical completion is therefore bounded by ticks 32,35,28,29; final public completion by 34,37,30,31, all below 48. This overcounts service already performed before the last receipt and makes no claim about comparative speed or deadline misses. DAG chains are acyclic and each ready stage is eventually served by the fixed CPU discipline. A cap/time/memory failure can still occur in prediction: finite physical completion does not prove reference search fits 150000 states or the resource envelope.

For every COMPLETE actual trajectory, hand invariants are: one and only one actual executor invocation; six unique delivered packets; each of four stages starts and finishes exactly once; exactly two physical final-stage completions; all final application-completion reports received; CPU service equals the corresponding fixed vector sum; retry/data byte counts are respectively (1,7), (2,8), (1,7), (0,6) for C1..C4. Under each condition's prior no-loss branch, data/retry counts are 6/0. No source can expose private realized scenario, receipt, running CPU, or future feedback to a chooser. Reference optimum is a common-information policy optimum, not a clairvoyant oracle; when complete, its prior expected sum completion cannot exceed any frozen policy under the identical prior and actions. A reversal is a correctness alarm requiring review, not a favorable result.

The prior expected sum completion is the exact model expectation of the SAME closed-loop selector, including future replanning, over the full uniform prior. It is not the candidate's two-step forecast tail. Separately report the actual selected branch trajectory and its two task completion times, sum, misses, bytes, and overhead. Never label the single realized branch as the prior mean. A method can improve one and worsen the other; disclose both.

## Six policies and 24-unit maximum

Run each condition once for each frozen policy, in this canonical reporting order:

1. `criticality_recovery` (first normal).
2. `last_block_first` (second normal).
3. `expected_remaining_cpu_srpt`.
4. `expected_remaining_total_work`.
5. `causal_two_step` (candidate).
6. `causal_reference` (common-information optimum).

This is 4 × 6 = 24 units maximum; one config, one seed, one physical invocation per unit. The wrapper must enforce one CPU, 512 MiB, 60 CPU seconds, 75 wall seconds, GPU false, horizon 48, state cap 150000, and existing single-thread/preflight/queue/hash/append-only accounting safeguards. Assuming the Director's stated reconciled cumulative starting total of 116, the maximum total is 140 of 200, with no reset and the original deadline of 2026-12-06 21:07:16 Asia/Shanghai. Do not silently re-run failed units or allocate the remaining quota to tuning. The 116 is a supplied accounting premise, not an independent audit by this designer. Results produced by the essential challenge must already be counted in the Director's reconciled starting total; otherwise recompute before launch.

## Strict separate confirmation harness

The frozen base validator intentionally accepts only R2-D1/R2-D2/R2-N0, and the baseline adapter delegates to it. Do not alter either validator, module globals, chooser, transition, or baseline class to admit these inputs. The new independently reviewed confirmation harness may import the exact hash-verified frozen modules, use base Planner for its four supported policies and adapter Planner for its two policies, and invoke the existing execute function exactly once. Do not call either old main/validate path and then bypass its rejection; validate through the new explicit strict confirmation validator before constructing a planner.

That validator must accept exactly the four rows above times the six policies, exact old science fields and fixed resource wrapper, with no unknown keys, mutable defaults, expanded bounds, or arbitrary cases. It must check exact CPU/opportunity/prior/realized-index/deadline/object/horizon/cap values, exact policy list and run seed0; require integer fields without bool aliases; check sorted unique opportunities and valid indices; enforce capacity ≥6+lossCount, and log the separate parameter seed in immutable harness provenance (not a new field consumed by the science model). It must remove realized_scenario before giving the shared model to either Planner. Preserve the base's prediction-then-one-execution behavior and all model-work accounting. Base and adapter SHA256, new harness/config hashes, validation identity and provenance must all enter the run record. Source hashes and immutable seal must be independently reviewed before results exist. An input extension alone is not permission for a new scientific policy revision.

Incomplete expectation, reference cap breach, CPU/wall/memory stop, schema mismatch, missing raw record, or horizon exhaustion remain explicit incomplete/invalid outcomes. Never substitute a truncated finite objective, conceal an excluded case, or fill in a result from theory. Preserve all 24 slots in the table with status and reasons. An execution interruption follows the existing checkpoint/accounting policy; no implicit retry allocation.

## Preregistered reading of the complete table

Primary objective: prior expected sum of the two physical task completion times. Report every policy/case expectation and realized sum, both task times, misses, data/retry bytes, CPU service/idle, physical horizon, model transitions/states, prior prediction and actual decision CPU, wall/RSS and status. Actual branch comparisons and per-task/miss tradeoffs are secondary and must be shown even when they disagree with the primary objective. Count prediction and decision work explicitly; the dimensionless simulator does not add measured host planning seconds to tick completion. It cannot demonstrate negligible real-time control latency.

Main comparators are BOTH objective-aligned generic baselines and the causal reference. Show candidate-minus-SRPT, candidate-minus-total-work, candidate-minus-reference, and each of the two normal deltas for every case. Also show the per-case best of all four simple policies as a descriptive lower envelope, clearly labeled as a post-evaluation envelope, not an executable new policy. For the predeclared equal-weight four-condition summary, compare candidate mean with each fixed baseline mean and the best fixed simple policy mean; no post hoc reweighting or branch selection. A mean here summarizes four designed inputs only. Reference gaps, candidate control cost and any task/deadline regression are part of interpretation, not footnotes.

Bounded positive confirmation: at least one DENSE condition shows a strictly lower primary objective than BOTH objective-aligned baselines; the equal-weight candidate mean is below the best fixed simple-policy mean; all reference/validity invariants hold; and A/B review finds the observed gains/tradeoffs meaningful after overhead and reference gap are shown. This supports only existence beyond the old structured-gap case. It need not win every condition, task, branch, or miss metric. A favorable negative-control row is not required. If C4 or another case regresses, retain its exact magnitude and costs and narrow the scope rather than discard it. No universal percent threshold is imposed.

Negative for complex-method necessity: a single fixed generic baseline matches or beats the candidate primary objective in all three diagnostics, with no compelling separately preregistered realized-branch/cost benefit after reviewing the full table; or the essential original challenge already establishes that simpler generic scheduling explains the candidate's entire useful effect. Stop the necessity claim, without claiming impossibility of all future distinct mechanisms. If the generic methods solve all diagnostic cases, do not use the reference or a weak normal as the sole remaining justification for complexity.

Mixed/inconclusive: gains only in C3, primary versus realized tradeoffs, a lower average without the dense diagnostic separation, meaningful generic-baseline wins elsewhere, large prediction cost, or any missing reference/failed unit prevents the bounded positive conclusion or forces a narrower claim. Valid partial failure is evidence: report which mechanism worked where, what it cost, and the unresolved comparison. Do not demand all-scenario/all-metric victory; do not reinterpret a mere positive row as general confirmation. A no-loss regression alone diagnoses overhead/misprioritization and contributes to the full tradeoff assessment, not an automatic scientific veto. A correctness violation invalidates affected comparisons and requires an independently reviewed repair within existing revision and budget limits, never a quiet correction.

## Opportunity information and final limitations

The entire opportunity calendar is common knowledge supplied identically to every chooser as a deterministic reservation/contact schedule; that assumption is part of the E1 specification. Actual future losses and receiver state remain hidden. C3 is therefore neither a measured wireless gap nor evidence of deployment frequency. In deployments where future radio opportunities are unknown, this calendar would be oracle information; these results cannot establish causality, advantage, or deployability in that setting. Future unknown-opportunity modeling would need a separately reviewed scientific scope, and cannot be silently installed here.

The dense controls reduce dependence on the particular old planned-gap construction, but four designed conditions cannot remove every CPU/loss/feedback interaction or establish scale. Frozen priors omit misspecification; fixed CPU-index scheduling and tiny six-packet objects restrict external validity; the reference may fail its computational cap despite feasible physical drains. This package has no effect predictions. Approval belongs to independent A/B reviewers and the Director, not to this designer.
