# Route A — marginal completion displacement in a finite visible queue

Optimization Scientist, initial independent proposal, 2026-12-06. Frozen source inspected: `735654a3a45cc6f7348f8b58b866b4ac76d8786c`. DESIGN ONLY. No environment, policy, generator, test, experiment or training was run or imported. No other-route design or sealed/reserved/confirmation payload was read. No own admission or GO decision is issued.

## One candidate and its scientific claim

Use **one sweep of placement coordinate improvement followed by one upload move-to-front improvement**, both minimizing the same finite-visible-job sum-completion surrogate. This is a mature scheduling/coordinate-improvement adaptation; the descriptive name above is not an originality claim. There is no search depth, temporal calendar, latent phase estimator, future arrival generation, rollout continuation, neural component or fitted weight.

The specific hypothesis is: **the number and downstream slack of visible jobs displaced by an upload/placement choice can improve causal, cost-inclusive all-required flow beyond AVG_EFT/M0_COMMON, even when the radio and average-service estimates are identical.** An upload's airtime is not necessarily converted one-for-one into other jobs' usable-result delay. Downstream backlog can absorb its delay; conversely changing which edge receives the next input can change several FCFS completions. A finite queue recurrence can identify those marginal externalities cheaply enough to matter.

This is narrower than “joint decisions help.” AVG_EFT already accounts for aggregate debt, and M0_COMMON already scores an upload with an own-result estimate plus `(K-1)*airtime`, and can deliberately idle. Neither is FIFO. The proposed difference is replacing that uniform upload-delay multiplier and own-EFT route choice by explicitly propagated displacement of the visible finite jobs. If this merely reproduces the mature decisions or costs more than its saved flow, mature rules suffice.

The observed MobileNet AVG M0 values 84.480/88.465 versus ALL_LOCAL 93.990/94.795 establish the strength of the comparator, not this hypothesis. The inconsistent M1 gains and Gray all-local ties are retained. No useful headroom is inferred from a loose physical bound.

## Common public information and physical actions

Inputs are only the delivered V7 view, descriptors, commands/ACKs, progress with its service/delivery times, gateway statuses/queues, reservations, stale CPU reports, public configuration/laws, and the actor's preceding public observations/actions. Ingest and radio estimates are those of the reviewed AVG helper. No additional telemetry, hidden phase/bucket, actual remaining work, seed, completion not yet delivered, future task or channel path is used. Service demand is estimated work divided by public speed; a report saying CPU_start is never treated as positive service.

Placement commits the complete current unbound batch, in legal release/id order, using the same capacities and reservations as AVG. Deferral, migration, CPU priority, CPU idling and new resources are not used. The upload action is exactly one currently public-eligible ID or None; pending-ACK/newly bound jobs can appear only in the *forecast*, never in the actual mask. Uploaded bytes survive switches. Common paid late validation can remove a stale selected ID; no hidden replacement is selected. Control uses fixed 4+1ms for the structural comparison. ACTUAL comparison requires the same actor-only timing and running physical clock for every comparator; present benchmark logging is not certified as that interface.

## Fully specified reduced scheduling objective

This surrogate deliberately retains AVG mean service rather than attempting a budget calendar. It is a numerical finite scheduling recurrence, not a clone of the physical kernel. The approximation and its possible errors are part of the falsifier.

At each invocation form a set V of delivered, not positively known-usable jobs. Keep all already bound destinations. Initialize new destinations using the existing full-batch AVG_EFT plan (same rates, debts, feasibility and deterministic tie breaks). Let pi contain all remote jobs with publicly incomplete input, initially in `(release_ms,id)` order. This is only the forecast order; the incumbent actual upload remains M0_COMMON. Forecast pending ACK release times through the same AVG command/ACK arithmetic, with the current 5ms control commitment and the next legal upload grid, never allowing new input at the present invocation. Use the conservative public mask and delivered progress, not guessed extra progress.

For each worker e, create a **fixed background completion skeleton** from already CPU-ready/running jobs in V. Membership uses only delivered `_passed`/CPU-ready evidence. Its order is reported running ID, reported waiting IDs in their delivered order, then other positively CPU-ready IDs by `(known ready-evidence timestamp, release,id)`, deduplicated; later reports override older ones. Each unfinished job retains the same full mean CPU demand that AVG reserves until delivered completion (no inferred remaining-work refund). The worker's pending-report CPU allowance is exactly the existing helper's D contribution. Its mean effective supply f is exactly AVG's report-taxed average supply. Thus background job k has surrogate completion `T[e,k]=t+prefix_demand[k]/f[e]`. This makes no exact service claim about stale evidence or the ideal cap. CPU-completed but not usable jobs remain in V with their independent AVG return forecast.

For each local job not in that skeleton, command-ready time a is the existing AVG command formula. For each remote job still before CPU-ready, predict input arrival a by serial upload in pi and then shared forward FCFS at the public forward rate. Upload processing time is delivered remaining bytes divided by the same AVG estimated radio rate times its common residual-airtime alpha; ACK/control debt is an initial delay from AVG. Forward processing uses the public stage bytes; add radio/fabric propagation in their proper serial order. An already uploaded/forward-pending job skips upload and joins forward using its public stage evidence; fixed ties are `(release,id)`. An already delivered forward queue preserves its given order before forecast future arrivals. All these predictions are causal estimates, not new physical reservations.

At each worker merge forecast input arrivals by `(a,release,id)` after the fixed background skeleton, and compute

`T_i = max(a_i, T_previous) + mean_cpu_i/f[e]`.

For local jobs use their own user worker; for remote jobs use their bound edge. Background jobs do not move in response to forecast future arrivals. That restriction is intentional and cheap; in reality a forecast future input can precede a job whose report evidence is stale.

A remote job's surrogate usable result is

`C_hat_i = max(T_i + result_bytes_i/reverse_rate + fabric_prop, down_gate) + result_bytes_i/down_rate + radio_prop`,

where `down_gate = t + (down_ready + down_future)/down_rate` is AVG's current aggregate downlink debt gate. Result-stage bytes already delivered are removed by the same public `_passed` rules. Reverse/downlink rates and the feedback tax are those of AVG, held fixed within this invocation; route changes add/remove their job's debt using the same virtual reservation accounting. Local usable time is T_i. For already completed CPU jobs, use the analogous remaining-result expression without recharging CPU. Completed/usable evidence dominates stale queue membership. No future reports or hidden reset are generated. Nonpositive estimated capacities make that candidate infeasible; retain a legal all-local/AVG action rather than clipping service to a favorable value.

The criterion is `F(d,pi)=sum_{i in V} C_hat_i`. Release terms and 1/N are constant across these candidates, so this has the same ordering as predicted all-required flow for V. Every job has coefficient one. There are no arbitrary weights. Shared reverse/downlink *ordering* externalities, hidden quota bursts, future arrivals and uncertain stale-stage order are omitted; aggregate return debt remains paid. Consequently F is neither a lower bound nor an unbiased conditional expectation.

## The single bounded sweep

1. Build the AVG placement incumbent, public stage table, forecast order pi and background skeleton once.
2. Visit unbound jobs in legal release/id order. For each feasible destination including its incumbent, compute F after changing only that job's destination. Remove its old remote entry if necessary; append it to pi if newly remote or changing remote edge. Keep other jobs' order/destinations fixed. Choose the smallest F, retaining the incumbent on exact tie. Keep the change and update virtual capacities. Later job coordinates can therefore react to earlier chosen destinations. Committed jobs never change destination.
3. With final placements fixed, compare the current pi against moving each **currently eligible** ID to the front of pi, preserving the relative order of every other job. Include the common incumbent action: for its ID use that front move; for common None evaluate one decision interval of upload pause with downstream mean service advancing and no payload progress, then the unchanged pi. Choose the lowest F, retaining the common action on exact tie, then release/id. Pending ACK jobs never become actual candidates. This is at most one front move, not repeated local search or an expanded horizon. Recompute next invocation from newly delivered evidence.
4. Emit final assignments in public release/id order and the selected eligible ID/None through the unchanged legality/late-validation path. Store own-result and other-job displacement separately for every evaluated change.

Pseudocode:

```
v, avg_state, avg_action = ingest_public_and_build_AVG_incumbent(observation)
d, pi, background = initialize_reduced_visible_schedule(v, avg_state, avg_action)
for j in v.unbound_release_order:
    options = feasible_single_destination_changes(j, d, pi, reservations)
    d, pi = incumbent_tie_argmin(options, sum_visible_completion_recurrence)
    update_public_virtual_reservations(j, d[j])
choices = [common_action] + other_currently_public_eligible_IDs
u = common_tie_argmin(choices, F_after_one_front_move_or_one_grid_pause)
return validate_public_action(sorted_new_assignments(d), u)
```

Implementation must freeze the above stage extraction and timestamps in source before execution; ambiguity found during that translation is a review issue, not permission to silently improve the surrogate. No optional phase/cache/depth/weights rescue is part of this candidate.

## Marginal meaning and limited mathematics

For a candidate change, `Delta F = (C_hat_j_new-C_hat_j_old) + sum_{i!=j}(C_hat_i_new-C_hat_i_old)`. The second term is the predicted externality that own-EFT omits. In a fixed worker sequence with constant positive processing times, an input-arrival delay propagates exactly through `T_k=max(a_k,T_{k-1})+p_k`; slack absorbs delay until it reaches a busy suffix. This is classic max-plus/FCFS scheduling arithmetic, not a new theorem or a claim about the hidden-cap kernel.

For example, two uploads A/B have times 1/2, separate edge backlogs until time100/0, CPU demands100/1, and zero return tails. A then B gives completions200 and4 (sum204); B then A gives3 and200 (sum203). Shortest-airtime first loses because A's downstream slack absorbs the extra2ms. This exact toy calculation is not an application result; M0's own-result term may already choose B, so it supplies no advantage over that stronger rule. A multi-job propagated-displacement comparison is needed to distinguish this proposal from M0's existing `(K-1)*x` externality.

Classic finite-coordinate descent with the incumbent included cannot increase its *same frozen surrogate* at a placement coordinate. That observation supplies no approximation ratio, causal optimality, physical-flow monotonicity, drain guarantee or comparison guarantee to AVG. The upload common-id/front-order mapping and stale forecasts can differ from the physical common continuation. No wider theorem is asserted.

## Complexity and cost contract

Let n=|V|<=200, b unbound batch size, m currently eligible jobs, W<=23 workers. One recurrence takes O(n log n+W) time for forward/worker arrival sorting and O(n+W) memory. There are at most 4b placement evaluations and m+1 upload evaluations: O((4b+m+1)(n log n+W)), with O(n+W) live memory if candidates are evaluated serially. The worst bound is quadratic times log n, substantially higher than AVG's scalar per-head scores. No claim that it is already cheap enough is justified. Keep operation counts, allocation counts and controller-only wall/CPU P50/P95/max distinct from target simulator CPU. Skip evaluation only when there is no alternative legal action; never reinterpret zero rounded CPU as zero work.

The candidate must earn this cost. Before a new episode, use stored public invocation records, if independently authorized as a charged/data-only cost task, to compare the actor with AVG on identical records and include parsing/features/schema/late validity consistently. Such record replay is not a physical-policy evaluation or new independent sample. The observed 11.56–20.89ms snapshot/policy/schema means include legacy unused learning-feature construction and timed audit logging. Both actors need independently profiled minimal deployment paths and action-equivalence validation; accelerating bloated baseline infrastructure is not this method's scientific contribution. Challenge a reasonable cheap AVG implementation. If its extra actor latency is of the same order as the attainable flow improvement, stop promotion; do not justify it by the 4ms fixed-clock fiction. A genuine ACTUAL_CLOCK net comparison remains required for a deployment claim. No run/cost task is authorized by this proposal.

## Closest mature work and distinctions

Literature access is inherited explicitly from `V7_LITERATURE.md` and `application_novelty_update.md`; this scientist did not newly open full papers. None was read FULL in that inventory. These comparisons are hypotheses about the inspected passages, not exhaustive novelty clearance.

* Sohaib/Jeon/Yu, *Hybrid Online–Offline Learning for Task Offloading*, [author preprint](https://arxiv.org/html/2402.11743v2), PARTIAL §§II–IV. FIFO servers, dynamic compute, queue/history prediction and routing already exist. Here no predictor training is introduced: the proposed incremental object is visible-job completion displacement jointly guiding binding and resumable shared-upload order. If a simple legal predictive-EFT adaptation attains the same effect at lower cost, retain that result.
* Liu/Mao/Zhang/Letaief, *Delay-Optimal Computation Task Scheduling*, [primary preprint](https://arxiv.org/pdf/1604.07525), PARTIAL pp1–3/§§II–III. Packet progress and local/offload queue scheduling are mature. Differences here are multiple senders/finite FCFS edges, all-result flow and paid stale observations; retained upload progress is not novel. Its progress-aware queue scheduling is a mandatory conceptual challenge.
* Li et al., *Computation Offloading in Resource-Constrained MEC*, [author PDF](https://dsg.tuwien.ac.at/~sd/papers/Journal_paper_2024_SD_Computation.pdf), PARTIAL pp1–5/8–9. Joint atomic routing/communication and constrained coordination are occupied. This proposal optimizes no resource capacities and uses a finite sum-completion surrogate with actual return/report paths paid. It must establish value beyond a communication-aware same-information routing adaptation.
* Qi et al., *Update for Decisions, Not Freshness*, [primary preprint](https://arxiv.org/html/2609.01082v1), PARTIAL §§III/IV-F. Delayed status and joint FCFS offloading are already addressed. Fixed reporting here is unchanged; no status-update/VoI innovation is claimed.
* The immediate stronger neighbors are source-level AVG_EFT/M0_COMMON, SRPT/M1_REMAINING_AIRTIME, and classic greedy insertion/coordinate improvement in tandem queues. The proposal claims only a potentially useful adaptation of explicit finite-flow externalities, pending broader flow-shop literature review. It is not an original optimization primitive. An independent reviewer may find this too generic or already subsumed; a first-name or new acronym would not cure that.

## Cheapest matched comparison and exact falsifiers

First freeze source and the full already predeclared rho .2/.6/.9 baseline extension, without looking for favorable new conditions or reading confirmation. Use PUBLIC development/validation seed pools only through Director's separately approved experiment contract.

Cheapest initial physical screen after cost/correctness approval: two MobileNet rho.6 development worlds already used by the mature panel, one full-candidate run each, and one upload-only variant each (AVG unchanged binding, candidate upload criterion). Reuse original AVG M0 raw only if source/physics/configuration identity is exact; otherwise costs for matched reruns must be separately approved. Four new ordinary calls, zero CF/training is the smallest screen of the primary hypothesis; worlds remain development, not independent confirmation. Also run or explicitly reserve the two Gray same-world full-candidate calls (six total) to retain the negative control. A fixed-location trace replay is **not** legal if it uses locations chosen from another policy's future observations.

For an actual joint-interaction claim, add placement-only (candidate placement plus unchanged M0 upload) in those same two MobileNet worlds, two calls: eight total for this initial factorial screen. All variants have the same observations/actions/resources and common paid protocol; algorithm compute differences must be timed honestly. The 2x2 contrasts are AVG+common, candidate placement+common, AVG+candidate upload, candidate joint. Report joint improvement beyond each component and the interaction `J_joint-J_place-J_upload+J_AVG`; a favorable interaction is evidence only in those development worlds. Do not add an arbitrary success percentage or pool 200 dependent jobs as replicates. Later all-load assessment is separately gated, preserves every predefined app/load/world, and is not automatic from this eight-call screen.

Preregistered mechanistic falsifiers: (a) no candidate decision changes with nonzero predicted other-job displacement; (b) common M0 already makes the same choices; (c) predicted downstream delay absorption is absent or reversed in paired actual stage timing; (d) full candidate fails to reduce J in both initial MobileNet worlds versus strong AVG M0, or its apparent gain is fully reproduced by a cheaper component; (e) extra actor delay erases saved flow under the valid ACTUAL clock; (f) Gray changes from mature all-local without a matched flow benefit. Any of these rejects the corresponding positive claim; mixed worlds are inconclusive for broad benefit, not permission to tune weights, delete Gray or choose a new load. Failure of the joint-vs-components contrast rejects the joint-contribution claim even if one mature-style component helps.

Also fail the proposed *model explanation* if reported gain comes only from changed offered resources/hidden features/unpaid new telemetry, incorrect CPU-start inference, omission of unfinished jobs, or comparator information restriction. Preserve censoring, failures, controller tails and changed route/upload counts. Strong cheap equal-history EFT/M0, a simple downstream-slack upload rule and a standard finite-queue insertion adaptation can all suffice; comparison against the latter is required before any original algorithm claim.

No calls are launched or approved here. Current 48CPUh/600ordinary/5000CF/3msteps, four-route/one-revision limits and 150ordinary confirmation reserve remain Director-controlled; the stated 233+56 bookkeeping snapshot is not a live balance. This initial proposal uses no training or confirmation, and requests no new resources or physics changes. If admitted, at most one scientifically grounded revision may be proposed; complexity/calendar/depth rescue is excluded.
