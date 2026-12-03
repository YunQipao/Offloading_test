# Fresh Independent Reviewer A — B rev2 post-result value review

2026-12-03. **Current-stage decision: GO-EXPLORE for one bounded, independently frozen strong-baseline discrimination and independent confirmation; GO-RESEARCH remains INCONCLUSIVE.** This is an evidence recommendation, not execution authorization. It does not demand a new problem, new theory and a new system simultaneously. Meaningful incremental adaptation can pass Gate2, but the present positive evidence has a basic objective-alignment confound.

## Evidence and independence

Read source evidence first: all twelve archived `results/raw/20261203T153209-*` through `20261203T153213-*` config/result JSONs; archived entry source `source/prototypes/recovery_b_rev2.py` (all twelve independently byte-hashed to `d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee`), including transition, normal_action, Planner and execute. Read the archived older recovery_e1 source as background. Then read `research/recovery_B_rev2_proposal.md`, `reviews/recovery_B_rev2_novelty.md`, and `reviews/recovery_B_rev2_model.md`. No target import, transition/model invocation, test, new trajectory, physics change, server access, method/config/raw edit or subagent. Only this report is written. JSON extraction and hashes are read-only evidence processing, not experimental evaluations. Procedural independence is not OS identity isolation. This review is not a full ledger/runner certification.

Primary sources actually browsed now, all **PARTIAL_FULL_TEXT**, not exhaustive novelty clearance:

- [RFC 9218 §12](https://www.rfc-editor.org/rfc/rfc9218.html#section-12), web lines 378–384; surrounding prioritization context. It explicitly permits application priority to affect competition between retransmissions and new data, with implementation tradeoffs. Therefore application-aware recovery/new-data choice is covered; a precise stack API or a completion-time algorithm is not thereby established.
- [He et al., arXiv 2610.29337v1](https://arxiv.org/html/2610.29337v1), abstract and §III-A–III-C / §IV-A (HTML approximately lines 44–62, 110–146, 181–211). Already covers weighted completion latency, communication enabling downstream work, causal scheduling, shared radio/CPU resources and Bellman/cost-to-go treatment. Read model represents communications by remaining workload served using RB allocation. A sender's delayed packet ACK/loss and object-reassembly belief is a narrower possible difference; absence from inspected passages is not proof of absence throughout the work.
- [Lou et al., SDTS, TMC 2024 author-hosted PDF](https://www.zhiqingtang.com/wp-content/uploads/2024/01/TMC2024.pdf), PDF pp.1, 4–6 (printed 1586, 1589–1591), especially model and §V-A. Covers task startup downloads, dependent data and execution timing, known DAGs, cloud clones and makespan scheduling. Calendar-based joint scheduling is covered. The inspected model does not establish the present delayed-loss/reassembly decision problem as solved, but is not a full-paper exclusion certificate.

These citations bound claims, not certify a 2026 literature frontier. No secondary source is relied upon.

## 1. Covered claim

The new raw evidence is internally distinguishable from the preserved old one-step negatives. Four policies, three fixed cases, one seed and one actual branch per run complete. `prior_expected_sum_completion` is the pure model expectation of each same closed-loop selector, not an average of measured deployments or the root two-step tail forecast. Actual trajectories are a separate quantity.

|Case|reference prior / actual|two-step prior / actual|criticality prior / actual|last-block prior / actual|
|---|---:|---:|---:|---:|
|R2-D1|15.5 / 16|15.5 / 16|20 / 21|20 / 21|
|R2-D2|24 / 27|24 / 27|27.5 / 34|28.5 / 36|
|R2-N0|10 / 10|10 / 10|12 / 12|12 / 12|

Thus the **preregistered candidate-specific E1 criterion passes**: strict prior improvement over the better of the two normals at D1/D2 and no N0 degradation. No universal percentage threshold is needed. Candidate equals reference's scalar prior and actual costs at these points; D2 packet order differs, so scalar equality is not trajectory identity, uniqueness, general optimality or novelty.

All policies deliver six unique byte-units, with D1 seven attempts/one retry, D2 nine/three and N0 six/zero. Their gains concern timing/order, not bandwidth reduction. Misses are all zero under wide deadlines. Control feedback bytes are abstracted as zero. Root forecast scores are not the eventual replanning policy value: D2 two-step root best score is 27.5 whereas its closed-loop prior expectation is 24. Comparing those as the same object would be wrong.

Using only the logged uniform two-scenario expectation identity, no new simulation, implied no-loss costs are `2*prior - actual`: D1 candidate/reference 15 versus normals19; D2 candidate/reference and both normals21. D1 benefit is not exclusively recovery. D2's entire expected improvement here comes from its selected loss branch; its no-loss branch is neutral. N0 has no recovery at all, so its 12→10 is direct evidence of useful input-size/order awareness, not evidence for delayed recovery belief necessity.

## 2. Remaining space

A plausible narrow incremental question remains: under fixed CPU service and sender-visible feedback, when do object reassembly and queue prediction change the best choice among recovery and new input blocks enough that a low-cost causal controller improves final task completion? It need not invent every part of the stack. Mature rollout or an established scheduler adapted to a demonstrably different information/action constraint can be research if the difference, resulting mechanism and cost/benefit boundary are substantive.

The raw shows a structural improvement over the frozen normal rules, beyond repairing old one-step arithmetic alone. However, it has not yet shown that two-decision belief lookahead, delayed-state inference or the recovery/new-input coupling supplies incremental value over **basic objective-aware workflow ordering**. If a simple workflow-SRPT or shortest estimated completion time rule explains all benefits, stop the complex controller claim; do not infer that all reliable-object offloading questions are scientifically false. A simple result could instead be a useful negative/mechanism finding, with any new contribution judged separately.

## 3. Technical/model defect or limitation

**Essential baseline fairness limitation:** `normal_action` prioritizes larger uncompleted CPU work after its retry/last-block tier. This is a plausible workflow/critical-path heuristic, especially for other objectives. It is not an adequate sole objective-aligned normal contender for unweighted sum of task completion times, which often rewards finishing shorter work first. This is not a theorem that SRPT is optimal for this nonpreemptive two-resource precedence model; it is a mandatory simple challenge before assigning the current gains to the complex method.

The confound is visible without a new run. D1 task1 has CPU3 and two input packets versus task0 CPU5 and four; N0 CPU totals tie but task1 has two input packets versus task0 four. All candidate/reference N0 gains follow serving the smaller-input workflow first. In D2 the candidate at tick8 chooses declared-loss packet5, while stage2 is publicly complete: that workflow has CPU1 remaining, versus CPU5 on task0. Its choice has a plain shortest-remaining-work explanation. At D1 tick3 the candidate chooses recovery0; at tick2 it had sent new packet5. This does not isolate a special nontrivial override of competing recovery debts. D2's multiple-debt discrimination is useful but by itself cannot separate sophisticated belief control from short-work recovery priorities.

**Required first-tier contenders:** a workflow-SRPT/shortest remaining CPU rule, and a basic remaining-input-plus-CPU / shortest estimated completion time contender, with legal recovery/new-data handling and access to the same public information. Simply reversing a CPU sign and calling it a complete baseline is insufficient when N0 ties require input awareness. The author/Engineer must specify and freeze exact causal definitions, tie handling and any shared state estimator; Director and independent reviewers approve them. This reviewer neither supplies executable rules nor self-approves a redesigned method. Formal research baselines can follow staged discrimination; a full submission suite is not required now.

D2 is explicitly **outcome-informed diagnostic design** after the earlier no-gain findings. Gap, delay and loss burst jointly create accumulated debts. It is a legitimate disclosed existence probe, not an independent prevalence sample or evidence that realistic MEC commonly lies in this regime. No seeds or nearby parameter grid will fix that interpretation.

The exact reference is optimal only over the frozen work-conserving sends, fixed CPU discipline and strong common deterministic prior; not over placement, CPU scheduling, waiting, coding, loss estimation or a real transport. Retries always succeed, application event delay is two ticks, and input blocks are dimensionless. These limits restrict claims without killing Gate1. Prediction CPU is measured but online selector calls are cache-warmed by prior enumeration: zero logged actual decision CPU is not zero deployable overhead. A positive result has not established net benefit at positive feedback/control cost.

## 4. Resolving evidence

The immediate missing evidence is a **bounded comparison against the essential short-work contenders on the already frozen cases**, following independent specification/model review and resource authorization. It is not an invitation to search parameters, change tail policy, expand lookahead or select favorable seeds. Preserve all existing data and criteria. Report prior expectation and selected-branch cost separately for every method, plus causal action differences, attempts and decision work. Require independent handtrace or independent confirmation of the decisive difference, not merely the same executable rerun.

The comparison should resolve whether improvement is (a) simple smaller-input/shorter-work ordering, (b) a recovery-versus-new-input choice that survives that baseline, or (c) an artifact of the tail/prior/CPU tie discipline. A causal action witness on the same legal observed history can be more informative than more cases. The evidence requirement is specificity, not a universal effect size.

E2 and E4 should be attached to an exact claim, not required ritual stages. If E2 concerns imperfect information or positive feedback costs, it matters when those are necessary to the proposed contribution/net-benefit argument; its design requires separate freezing. If E4 concerns practical interface/scale, it becomes necessary for deployability or scalability claims and eventually stronger gates, not automatically for a narrow Gate2 model/algorithm result. A useful, independently checked mathematical structural separation or bound may contribute to Gate2; there is no blanket ban on mathematical evidence. A restatement of Bellman optimality or a toy exact-solver identity does not supply the missing incremental distinction.

## 5. Cheapest validation

First perform the zero-new-environment-unit review: author/Engineer names and freezes the simple objective-aligned contenders; fresh independent model/system reviewer checks information/actions/timing/overhead; Director reconciles budget and exact configuration/source gates. Then authorize only the minimal already-frozen-case evaluations needed for this discrimination and an independently specified decisive confirmation. No automatic more cases, seeds, parameter search, environment replay or server work is approved here. Confirm modeled prior computations remain pure planning operations and count their work.

Biggest risk: a standard workflow-SRPT/SECT adaptation reproduces all current gains, leaving two-step belief rollout with added complexity and no meaningful incremental contribution. Cheapest next action: freeze and independently review those contenders before paying for any further scientific run. Stop complexification if they explain the positive result.

## 6. Current-stage decision and outcome criterion

**GO-EXPLORE, bounded and conditional on separate baseline/model/resource gates. GO-RESEARCH: INCONCLUSIVE pending the essential discrimination.** The existing positive E1 supports further inquiry; it does not itself prove novelty. Current evidence is stronger than the old negatives, and rejecting all exploration for lack of submission-level theory/system breadth would be miscalibrated.

Outcome criterion: if the simple strongest contender matches/exceeds the candidate on the decisive frozen expectations and explains its action pattern, close the current complex controller performance rationale without a third substantive tuning revision; separately state what, if anything, remains of the question. If a meaningful residual advantage survives a correctly frozen same-information contender and independent confirmation, and is traced to the specific reassembly/feedback/queue constraint with a feasible account of method cost or a substantive structural result, Gate2 GO-RESEARCH becomes plausible. Exact numerical superiority alone does not settle that judgment. If correctness/accounting/nearest-work uncertainty remains, record REVISE or INCONCLUSIVE rather than converting it into scientific failure.

The novelty/value reviewer, model/system/experiment reviewer, author/Engineer and Director have distinct responsibilities. Neither this reviewer nor the Director alone certifies all four current-method roles; documented defects cannot be outvoted. This report recommends evidence and a stage judgment only, and does not open execution or submission gates.
