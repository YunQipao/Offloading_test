# V5 independent Optimization Agent — method screening and deduplication

PRIVATE. Independent first design, 2026-12-04. **No additional traditional optimization method is nominated for implementation or testing.** The mandatory same-information marginal-flow calendar is the natural traditional route. A cheaper pairwise compression remains a possible cost/accuracy hypothesis, but this report does not establish an independently specified, practically cheaper estimator or a substantive difference worth an additional route in the frozen allocation. This is **INCONCLUSIVE / NO ADDITIONAL METHOD**, not a finding that approximate optimization is useless or that the topic is solved.

## 1. Contribution and proposed status

The concrete contribution of this report is an independent method deduplication and a paper-only failure diagnostic for a tempting low-cost design. The screened idea is **pairwise blocking compression**: replace full multi-job calendar evaluation by isolated-job costs plus cached two-job interference terms when jointly choosing destination and ingress order. Its prospective value would be lower decision latency at acceptable objective error. No new algorithmic originality or performance is claimed. I recommend preserving the three mandatory strong controls and leaving an additional Optimization route unallocated.

The reason is not that the approximation is imperfect. A useful incremental approximation is admissible. Rather, the inexpensive scalar version loses the defining quota interaction; the more credible conditional pairwise estimator is not specified here at a demonstrated lower computational cost than the mandatory calendar. Merely calling calendar evaluations pairwise, caching them, or adding a familiar local search does not yet establish a separate contribution. A fresh independently admitted supplemental opportunity could revisit a genuinely concrete compression mechanism within the existing finite rules; this report does not authorize that round.

## 2. Falsifiable hypothesis considered

Let `F` be the known unfinished frontier and `p` a legal prospective destination/ingress plan. Consider

`S2(p | H) = sum_i b_i(p | H) + sum_{i<k} e_ik(p | H)`,

where `b_i` estimates the isolated remaining usable-result flow contribution and `e_ik` estimates the additional combined flow induced by placing jobs `i,k` together under the candidate actions, relative to their isolated costs. Shared committed queues, paid report/control traffic and causal observation history must be identical in the two terms. Past accumulated ages are constant across actions and can be omitted only when comparing their scores.

The admissible hypothesis would be: cached pair terms give decisions with lower *measured wall delay* than a full marginal-flow calendar, and their physical all-job flow benefit survives that delay difference. A counterexample to exactness does not refute this hypothesis. Neither the cost advantage nor an adequate estimator for the frozen E2 law has been established; no target was used to decide either.

## 3. Technical issue

Quota exhaustion is determined by cumulative prefix work, uncertainty in that prefix, report work and phase, rather than by independent job pairs. The same ingress action can move several jobs across one replenishment boundary. There are also shared upload, wired FIFO, reverse-fabric and result-downlink interactions. A destination score using an isolated end-to-end finish estimate or a scalar mean CPU rate can miss these externalities. Conversely, reconstructing every pending-job prefix and propagating action-conditioned uncertainty is precisely what the strong calendar is allowed to do.

Pairwise compression therefore needs both an economical definition of its terms and a useful error/cost boundary. No exactness, approximation ratio, regret bound, stability or finite-drain guarantee is available here.

## 4. Closest works and specific differences

I independently read the following supplied body passages through the local paper inventory. Access is **PARTIAL_FULL_TEXT**, not whole-paper review or reproduction. Comparisons below are inferences from those passages.

| Work and read body | Occupied mechanism | Remaining possible distinction and limitation |
|---|---|---|
| PRAISE, DOI `10.1109/TMC.2024.3360978`; extracted lines 799–855, §V-A, PDF pp9–10 | Placement with minimum remaining CPU/bandwidth over time slots and resource-calendar conflict avoidance | A fixed-cap, partly observed service process and costly ingress decisions differ from its resource allocation model. Calendar placement and resource interaction are already covered. A pairwise *compression with measured lower cost* could be an adaptation; the name alone adds nothing. |
| Kim et al., DOI `10.1109/TMC.2024.3458185`; lines 350–410, §II-D, pp4–5 | Joint association and allocated shared computing cores, including Amdahl serial/parallel latency | This model fixes one FCFS worker and cap rather than allocating cores. No novelty follows merely from association plus radio scheduling. A same-history average-service adaptation remains a necessary challenge. |
| SITOff, DOI `10.1109/TMC.2024.3483951`; lines 475–560, §§III-C–F, p6 | Explicit upload-arrival ordering and sums of preceding jobs' CPU work in FCFS waiting | Pairwise transmission-order waiting is already explicit. Replacing constant CPU execution by uncertain periodic service is a model/adaptation difference, not a new discovery of arrival-induced queueing. A useful approximation would have to justify its treatment of cumulative quota exhaustion. |

SDTS, DOI `10.1109/TMC.2023.3238868`, is an additional close insertion-calendar challenge. Its selected body findings were read **through** the allowed `literature_novelty.md` and `scientist_a.md`; I did not independently retrieve that body in this turn. SoCC CPU-Limits and HarvestContainers similarly establish alternative system routes and established throttling effects at the inherited evidence tiers. None supplies novelty clearance. Missing-body collisions in the literature audit remain unresolved.

## 5. State and information

Only model-contract §6 `Observation(t)`, retained delivered history, own issued actions, public law and common priors are admissible. Latest queue/counter reports refer to their completion/snapshot time. A running job's true residual work, current bucket, reset phase, current host availability and future rates/arrivals remain hidden. A pairwise predictor cannot be supplied evaluator state to make its terms cheap.

The frozen main law is 20 users, three replicas, exactly 40 required jobs, two creation slots per user uniformly without replacement within five seconds. It is **not** a Bernoulli-arrival implementation. Work errors are drawn once and coupled across destinations. Public parameters and priors are equal for every controller. Full history availability is not permission to infer exact current residual from stale cumulative counters.

## 6. Actions and fixed discipline

The lawful action is any feasible subset of descriptor-known unbound jobs assigned locally or to a fixed edge, together with a grant-ready payload selection or idle. Binding is irreversible; command delivery and receipt ACK precede known grant readiness. Pausing/resuming upload retains bytes. CPU, wire and downlink FCFS orders cannot be changed; no CPU preemption, reordering, deliberate CPU idling, migration or replication is added.

A compressed controller could voluntarily prune its own candidates; it cannot narrow the controls' action space. Measured wall delay applies after the start snapshot, during which the old valid uplink selection persists. The common stale-action validity rule is mandatory and permits no free retry.

## 7. Precise screened algorithm and unresolved dependency

The following is a reproducible *screening specification*, not executable source or an admitted method:

```text
Input: causal history H; fixed common prior; legal action/plan candidates P.
For each p in P, in stable ID order:
    Compute b_i(p | H) for each known unfinished i.
    For each unordered pair {i,k}:
        Compute their joint conditional remaining-flow estimate B_ik(p | H).
        Set e_ik = B_ik - b_i - b_k.
    Score p by sum b_i + sum e_ik.
Select smallest expected score; then smaller projected paid control cost;
then stable job/user/destination IDs (local=0), idle last unless better.
Return only the first legal binding/payload action of the selected plan.
Apply it after measured invocation delay and common feasibility revalidation.
```

`B_ik` must preserve shared latent-state correlation and paid background traffic; multiplying independent marginal finish distributions does not generally do so. Generating new sampled environment trajectories for each pair would need separate accounting review and cannot be hidden as free prediction. A deterministic conditional internal calculation still consumes planner CPU/wall time and requires an explicit state/time ceiling. No estimator, candidate enumeration, truncation rule or numerical kernel meeting these conditions is frozen by this report. Consequently the screening pseudocode must **not** be handed to the Engineer as a complete new method. Substituting the full calendar for its unspecified pair oracle would not establish a lower-cost route.

## 8. Mechanism and paper-only counterexample, with limits

Consider only a conditional FCFS CPU busy segment, in normalized time units: allowance 2, period `P>3`, bucket initially full, host availability 1, and unit-work jobs ready together in stable order. There is no reset before `P`. For one job completion is 1. For two it is 1 and 2, summed completion 3. For three it is 1, 2 and `P+1`, summed completion `P+4`.

An isolated-plus-pair representation calibrated exactly on these one- and two-job values gives `3*1 + 3*(3-2) = 6` for three jobs. It misses `P-2`, which grows with the off interval. Pair observations therefore do not in general determine the third-order quota crossing. A prefix calendar does represent it.

This is arithmetic for a stripped conditional CPU segment, **not** a new E1/E2 condition, a complete reachable-history proof, a simulator fixture, an end-to-end performance result or an amendment to the frozen public parameters. It does not omit costs from an evaluated controller: no controller is evaluated. Embedding it as a full physical trace would require descriptor/control/input/result and telemetry timing and an explicitly paid allocation. Existing queued report work shifts the prefix load and can introduce further threshold crossings; it does not justify treating reports as free.

The observation only disproves a general exact pairwise decomposition. It does **not** rule out good average-case approximation, useful speed/accuracy tradeoffs or meaningful incremental adaptation. In smooth constant-rate service with simultaneous deterministic arrivals and a fixed order, additive predecessor-work waiting can be represented pairwise; transferring that identity to the bucket model is the error.

## 9. Complexity and communication

For `n` jobs and `d=4` destinations, fully cached pair terms need `O(n^2 d^2)` entries before ingress-order/time-state dimensions. A destination move updates `O(n)` terms; two-job exchanges have comparable updates once all terms are available. These are arithmetic/cache counts, **not total runtime bounds**: conditional forecast construction can dominate and can be more expensive than one shared calendar. Candidate plan enumeration can also be combinatorial and is not made cheap by writing a pairwise score.

No additional telemetry is proposed. Every report keeps FCFS CPU cost, contents-dependent encoded bytes and physical transport; commands/progress/receipt/delivery feedback retain their frozen costs. No lower communication cost is claimed.

## 10. Cost and practical conditions

A future concrete version would need a fixed small candidate set, a defined zero-fit analytic estimator or separately paid trained estimator, bounded memory and numerical state, stable ties and a measured cost advantage under one actual CPU. It should reuse legal delivered history rather than request fresher telemetry. It must compare total end-to-end flow with its actual wall-delay cost, not compare a free approximate decision against a paid calendar.

The fixed-cap application contract must remain externally imposed. Removing/changing caps or adopting a different worker policy is an honest platform scope alternative, not this controller's legal action. This report supplies no deployment-prevalence or Linux-fidelity claim.

## 11. Kill tests and failure interpretation

For a future admitted compression hypothesis, the cheapest decisive test is its already allocated, separately gated P1-style representative cost probe with invocation timing and decisions recorded. It fails the claimed practical mechanism if constructing pair forecasts costs as much as or more than the full calendar without another demonstrated benefit. A useful approximation need not be exact; its structural error alone is not an automatic NO-GO.

Further failures include missing multi-job replenishment crossings often enough to erase any latency saving, censoring/unfinished jobs, report-age optimism, violation of legal readiness, or gain disappearing when decision wall delay is applied. Two complete streams can support only the preregistered scoped conclusion. No reseeding, frontier-size tuning, alternate pair estimators or extra method versions are allowed after seeing hidden E2/confirmation outcomes. At most one substantive revision applies if a concrete method is later admitted.

## 12. Critical strong rivals

All three are mandatory equal-information/action opponents on both E2 streams: **mature uncertainty-aware marginal-flow calendar**, **action-conditioned end-to-end predictive EFT** with an expectation/marginal-total-flow primary score, and **strong separate** control. The calendar must price delay to pending jobs and permit idle; it cannot be reduced to a one-job mean forecast. The predictor sees the proposed ingress/destination action, service/report history and full result path; p90 alone need not optimize mean flow. The separate control uses quota/queue-aware expected completion for binding, then objective-aligned causal radio dispatch with the same idle/resume rights. Its binding revisits only unbound jobs.

Tie order follows public `common.json`: objective, projected paid control cost, stable IDs, local destination 0, idle last unless strictly better. The independent baseline/Engineer review must freeze their concrete continuations and numerical estimators before seeds open. I neither weaken nor author-approve them. Exact causal E1, average-service EFT and the A/B diagnostics retain their allocated roles. A baseline that already implements the proposed compressed score is a pre-result duplicate, not an extra method cell.

## 13. Exact call, fitting and resource accounting

**This recommendation allocates zero additional target calls, zero fits and zero training episodes.** No claim of measured-zero analysis CPU is made: tool/editor/provider CPU is unmetered. I performed no target/model import, compile, execution, test, solver, fitting, training, server/package access or public push.

Keep the complete public ceiling unchanged: 2 correctness + 12 E1 + 2 probes + 3 fits + 10 E2 + 2 repair + 2 contingency = 33 exploration units, plus at least 16 reserved confirmation units; inherited 151/200, original deadline and all resource/launch gates persist. Optimization P1 is optional and remains unspent absent a concrete admitted route; this report does not silently transfer it to another use. No additional Optimization fit is requested. A future pair-oracle replay, reset, seed, validation environment or independent policy evaluation must be counted explicitly; internal analytic branches still pay actual CPU/wall time. All three author opportunities persist, but only at most two preselected practical routes enter E2 before seed opening.

## 14. Expected knowledge and independence receipt

The experiment can still answer whether the narrow joint model matters and whether a mature calendar, strong decomposition or predictor is sufficient. No extra Optimization route is scientifically required merely to fill an author slot. This screening leaves a specific open engineering question—whether joint quota-crossing forecasts can be compressed economically—without claiming that the present incomplete pair oracle is its solution.

Read project AGENTS, relevant current STATE/model/public benchmark materials, allowed literature/scientist reports, paper inventory and the three body excerpts listed above. Model contract SHA256 is `3e5857aebb934ae67fe9aab3eebabc2a5fabb431ad840b81a2b67f5b13ecdc9e`; the public manifest names the frozen public-law files. No current peer method design/report was read. No `sealed_confirmation`, `reserved_confirmation` or `sealed_exploration` payload was read; public paths/hashes/counts were read only as receipts. Old Rollout/A1/QECT and old outcomes were not retuned or reused. Only this assigned report was written. Native-context independence is procedural on a shared filesystem, not OS isolation. Independent review, not this author, decides admission/deduplication and any later launch.
