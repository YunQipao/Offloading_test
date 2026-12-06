# Route C stage1 source handoff: public feasibility replay only

Candidate source `work/v7_learning_proposals/route_c.py` implements the original CCCF interval/conservation stage, fixed-alpha public-history challengers and newest-anchor comparator. No imports, syntax test, arithmetic fixture, replay, physical run, training or fitting was executed by this author. No live source, physical law, ledger, runner or other method changed. Writer cannot approve own method.

Director explicitly narrowed this task after the full first-round proposal was inspected: do not invent an inadequately specified full FCFS/PBQ scheduler. This is a source/contract clarification, not a new mechanism, a successful Route C method or consumed scientific revision. Runtime correctness remains unverified.

## Implemented exact source rules

- Phase-indexed credit intervals start at cold/full Q for the public100phase support. No private phase/credit, sampled future, full config, actor reward or hidden workload enters.
- At each newly delivered report, cumulative usage differences supply the quantization interval. Synthetic origin usage0 is exact; later floored measurements yield delta bounds ±one quantum. Time/host1/credit capacities bound service; arbitrary idling remains legal.
- No-reset and final-reset projection use the conservative interval formulas from the first proposal. The source explicitly computes resets in `[a,b)`: producer `_boundary()` finalizes `_report()` at b before `_release()` resets at b; the earlier snapshot at a was also pre-reset. Thus reset at a enters subsequent interval service and reset at b does not alter the sampled pre-reset endpoint. Current public time is after boundary reset, so projection to current time applies its endpoint reset separately. These literal conventions require independent arithmetic/boundary checks before replay.
- Report CPU sequence, truncated usage and total historically bound app demand yield a conditional committed-app remaining CPU interval. It includes upstream jobs and is not resident/ready workload or live credit. Only bindings issued by snapshot time enter demand. Missing prior own-action/descriptions, variable report cost, extra consumers or sequence semantics that violate conservation raise a contradiction, rather than fit noise.
- Monotonic usage/throttle counters and safe elapsed-time checks are enforced. CPU dequeue/start IDs never become positive-service observations. Older unseen report anchors are audited without rewind; duplicate sequence is not new measurement. Up to16 full anchors are retained, while seen-sequence membership persists for correct duplicate identification; this small additional sequence set is a source-level memory limitation, not the original strict O(16) anchor-only state claim.
- `CCCF-last` rebuilds from the cold origin using only the newest cumulative report, so it remains a valid but weaker feasibility relaxation; no fake known credit at the newest snapshot.
- Fixed EWMA alpha.2 and.6 forecast next delivered cumulative usage before receiving it. They use identical lawful counter deltas, bounded consumption slopes and shared conservation diagnostics. Neither is selected or fitted by task-flow outcomes. These are narrow replay challengers, **not** the promised complete EWMA/AR/KF/PBQ same-G policy panel.

## API and output

`PublicTemporalReplay.ingest(public)` consumes a strictly increasing lawful public invocation stream; it performs public-law validation but assumes its input was created by the existing audited Public Observation bridge. It never opens source files, seeds or private payloads. Each call returns phase support counts, mean interval widths, union endpoints, chronology-versus-latest-only contraction, report age, fixed-EWMA prequential errors and conditional app-debt diagnostics.

`coverage` is null: actor-visible data do not contain true current credit/phase labels. Envelope widths are not confidence intervals. Evaluator coverage checks, if needed, require a separate explicitly permitted label-only audit, never hidden actor inputs.

`decision_witness` is null: interval contraction alone does not prove changed route ranking or useful flow-time benefit. No fabricated route actions or action-value labels are output. The replay object is deliberately not callable as a deployment actor. CLI unconditionally refuses; a charged exact runner must invoke one explicitly reviewed stream replay and record CPU/wall/memory/cost/provenance. A new replay is an ordinary diagnostic experiment under project rules even when parent trajectory is reused.

Contradiction raises with its public reason; caller preserves offending parent/row and stops. No widened noise, phase replenishment, tuned width threshold or GRU rescue is included. Reusing the same parent trajectory across routes does not create independent samples.

## Why full candidate/PBQ is still blocked

The first proposal requires one shared deterministic FCFS budget-queue predictor with shared point upstream arrivals, mandatory report jobs, partial service and exact queue/reset semantics. It does not uniquely define the point-ready-time rule for every outstanding job, treatment of job CPU consumed among aggregate conservation debt, pending commands at query, continuous/fractional-slot approximation, mandatory report enqueue events or ties. Replacing those requirements with `temporal_eft`'s single aggregated debt or guessed phase error would silently weaken PBQ and invent the comparison mechanism.

Accordingly source does not call `ActorOnlyBaseline.begin_view` or alter a route: no closed-loop scheduling occurs yet. If later independent review specifies a defensible shared G/PBQ contract, all variants must ingest common public state exactly once, share conservation/upstream estimates/M0 upload/ties/legal rights, and modify only CPU-completion estimation. Original AVG is preserved separately if strengthened-G AVG differs. This missing contract is an **OPEN_BLOCKER for full closed-loop C**, not proof that the temporal research hypothesis failed.

The cheapest meaningful first evidence is whether actually paid teacher streams ever narrow phase/credit feasibility beyond newest counters. If no contraction appears, or only negligible/wiped-out constraints appear, stop this estimator's expensive pathway and retain its limited/inconclusive outcome. If contraction appears, it supplies only a diagnostic fact; one still needs lawful decision witnesses versus complete equal-history challengers and actual actor-cost-inclusive downstream results. No automatic physical run or GO-CONFIRM follows.

## Required independent source/replay checks

Check reset exactly at a/b/zero, no reset, multiple resets, fractional usage, floor quantum, idle intervals, report-sequence gaps, repeated/out-of-order anchors, reset erasure, all-phase contradiction and unchanged public law. Check app/report conservation with local/remote/upstream/completed jobs and historical issue timestamps. Distinguish total committed CPU from resident work. Validate that chronological support/intervals contain the actual model state using evaluator-only truth in a separately charged test if authorized; never expose that truth in actor stream.

If these checks reveal a contract defect, preserve failed evidence and seek the original one finite science revision only when technically justified. Source author supplies no readiness or performance decision.
