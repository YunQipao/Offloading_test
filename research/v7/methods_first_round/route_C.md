# Route C — counter-constrained credit history with common scheduling

Independent Temporal Scientist, 2026-12-06; first submission. Frozen source `735654a3a45cc6f7348f8b58b866b4ac76d8786c`. DESIGN ONLY: one main candidate, no method admission, implementation or launch approval. No other route proposal, private recipe, sampled path, evaluator seed, sealed/reserved/confirmation payload was read. No simulator/model/test import or execution, fitting, training, target/CF call, commit, or live method change. Static source inspection establishes semantics, not tested correctness. Worktree ownership is procedural rather than OS isolation.

## Hypothesis and scope

**H_C:** Chronological cumulative CPU observations can constrain consumption within possible quota periods and thereby improve irreversible route decisions beyond latest counters, average supply, calendar priors, report age, queue age and lightweight history forecasts. To count as useful, those constraints must change decisions of the SAME scheduler and reduce all-required flow after controller cost is included. Generic history prediction is already known; this is an incremental inference-value hypothesis, not a novelty finding.

One main candidate: **Counter-Constrained Credit Filter (CCCF)**, a conservative phase-indexed interval estimator. No GRU: nonlinear predictive need has not been demonstrated. No learning, new report action, extra report, search tree, active sensing, deferral, CPU priority, migration or new upload algorithm. Use the existing common causal radio estimator and M0 common upload scheduler, already queue-aware and capable of idle. M0 is not FIFO. This isolates CPU inference rather than claiming action-permission or upload novelty.

At this freeze, scoped rho .6 MODEL/BENCHMARK readiness exists; the fixed56 light/heavy mature extension is running/pending independent raw review. It is not temporal-method evidence. MobileNet AVG_EFT/M0 J=84.480/88.465ms is the strong existing reference; AVG M1 is slightly worse in both worlds, and Gray communication-aware rules tie all-local. A lower-bound gap is not evidence of recoverable headroom. Keep Gray and negative/tie cases. Never change marks, speed ratios, cap, report costs, radio, objective or resource limits to obtain gain. Known estimated=actual task work per delivered mark is treated as known, not a prediction target. Future realized radio remains unknown.

## Legal observations and what can be inferred

Retain source and received timestamps. Repeated delivered snapshots are not new measurements. `started_job_ids` means FCFS dequeue, which can happen with zero quota; it does not justify positive-service credit. A stale absence of completion says nothing exact about current completion.

Static `_release/_report/_serve_cpu` facts from simulator/v5_kernel.py: each worker is single-executor FCFS; application and report jobs consume CPU. Fixed-cost report jobs are enqueued on the public reporting grid. Snapshot occurs after the report itself completes, so `running_job_id=None` at that instant; this does not imply subsequent idleness. `usage_cpu_ms` includes job plus report CPU, truncated to .001ms. Waiting app IDs are snapshot-time queue facts. Started/completed lists have no exact per-job service timestamps. Edges start with full ideal credit50ms, period100ms, fixed phase with uniform public support0..99, host1. Reset discards old credit and replaces it with50. Local workers are uncapped. These are E2 model semantics, not a Linux CFS service guarantee or hardware measurement.

Use only explicitly declared public constants: speeds/Q/P, cold/full initialization, phase support/prior; reports_period_ms/reports_cpu_ms/counter_quantum_ms; delta and decision grid/fixed4+1; public protocol byte counts and propagations needed by the shared scheduler; radio_pi/factors/persistence/state_duration/scales. Sources are reviewed public application/protocol laws, never a physical recipe. Current detached v7_public_api LAW omits some constants, while the validated actor contract supplies the same original POSITIVE public observation to all actors; mature actors already use those public constants. Director confirmed this distinction. Before implementation, independently review a narrow positive-list protocol_constants bridge or the same existing validated-original-public-law adapter; reject unknown keys. This is a prerequisite, not a claim that the bridge exists, new information permission, or LEARNING-READY. Do not wildcard-copy an unknown raw law.

Conditional accounting identity: at snapshot s of completed report sequence n with fixed CPU report cost c_r and usage Y,

    app_consumed(s) in [Y - n*c_r, Y + q - n*c_r), q=.001ms.

This assumes reports1..n completed in order and no other CPU consumer. Sum CPU demands w_i/speed of controller-known bindings causally existing at s and subtract app_consumed. This gives total remaining **committed app CPU**, including tasks still upstream. It is not all resident/ready CPU work. Do not include later bindings when subtracting past consumption; use delivered own-action timing. Costs varying, sequence execution reordering, or extra CPU classes invalidate the identity and require a stopped audit rather than fitted noise. Counter conservation is a conditional identity, not an experiment or scheduling guarantee.

Counters do not reveal how service was divided around possible resets, exact partial service of each app, live credit after the snapshot, hidden ready arrival/order, undelivered completions, or future radio. Multiple phases and credits can remain observationally equivalent indefinitely. Under saturation, phase-aware average service can already suffice; resets can erase useful memory. Such null results are retained.

Radio inference is held COMMON: existing three-state causal compatibility estimator, with public Markov propagation toward pi. Consecutive positive one-slot increments constrain capacity from below; the final partial packet is censored. Missing/nonconsecutive reports are not exact rate samples, and zero/no progress while other users or control traffic own airtime is not a bad-channel observation. Chosen upload is not proof of exclusive actual transmission. No new radio novelty is claimed.

## One mechanism and state update

CCCF is a **set-valued feasibility filter**, not a calibrated Bayesian posterior or HMM with an invented Gaussian likelihood. For each edge keep the100 fixed phase hypotheses and a credit interval I_phi at the latest processed report snapshot, initially[50,50]. Retain at most16 distinct report anchors per worker plus compacted intervals/phase support. Deduplicate by worker/sequence and process newly delivered anchors in chronological worker order. An older previously unseen anchor is retained for audit but not used to rewind a newer state in this first version: losing a constraint is conservative. Never interpolate missing reports as observations.

For successive processed snapshot times a<b, quantized counters give

    D in [max(0,Y_b-Y_a-q), Y_b-Y_a+q].

Split[a,b) at resets of each phi. Segment consumption c_j is nonnegative, <=segment length (host1), <=quota available in that segment; the first is also limited by incoming credit. Require sum(c_j) in D. Reset sets credit toQ. Project these interval/linear constraints onto endpoint credit. Allow unconstrained idling: guessed input arrivals cannot eliminate a phase. These sets OUTER-approximate actual feasible credit and may retain impossible histories. They are not a reconstruction of the true queue.

No reset: check nonnegative/time feasibility and project

    I'_phi = [max(0,lower(I_phi)-D_high), upper(I_phi)-D_low] intersect[0,Q].

If there are resets, let A be the maximum sum of consumptions before the final reset: first segment<=min(length,upper(I_phi)), intervening reset segments<=min(length,Q). Let L=b-last_reset. Then

    c_final in [max(0,D_low-A), min(D_high,L,Q)]
    I'_phi = Q - c_final_interval.

Eliminate only empty intersections. Exact endpoint reset convention must follow the independently checked producer order; an implementation needs literal boundary cases, not a guessed half-open interval convention. This is arithmetic over reset segments, not per-tick physics replay. It loses correlations deliberately.

Safe throttle constraints: cumulative counters cannot decrease, delta_throttle<=b-a, and D_low+delta_throttle<=b-a, allowing declared counter quantization. Stronger elimination based on throttle count requires its own proved support implication. Starts constrain membership, not consumed service. Completed/waiting IDs constrain known demand; report completion accounts for report consumption. Never use inferred continuous saturation unless public evidence proves it.

From latest snapshot s to current t, project with reset/time bounds and unconstrained idling; do not invent a new usage equality. Retain committed versus ready demand separately. Common causal network estimates assign point expected arrival times to unresolved upstream tasks. These point estimates enter the scheduling approximation, not hard filter observations. Local committed debt uses conservation without a phase filter.

For a CPU-completion query, feed the SAME deterministic FCFS budget queue predictor the two credit endpoints for each surviving phase, with shared estimated arrivals, queued app work and mandatory report work. Average endpoint completion estimates and then phases with equal survivor weights. This fixed quadrature is a heuristic, **not posterior expectation**: uniform prior conditioned only on feasibility is not a calibrated likelihood over latent allocations. Export endpoint envelopes as diagnostics, not confidence intervals. There is no CCCF training loss. Delay is handled by timestamps; truncation is a known observation interval; unknown upstream arrival approximation is explicit model error.

If all hypotheses disappear, record contradiction and fixed AVG fallback, stop mechanism audit, and preserve the case. Do not widen noise until a favorable policy emerges. If intervals remain broad/uninformative, average-service fallback/equivalence is a meaningful scientific outcome.

## Same scheduler and strong challenges

Freeze thin scalar scheduler G before route outcomes. It binds delivered unbound jobs in(release,id) order, sequentially checks shared buffer reservations, selects minimum estimated usable-result completion, updates only virtual commitments, and applies unchanged M0 common upload scores/ties/idle logic. CPU-completion estimation is the only injected interface. Grant/ACK/shared radio/fabric/return queues, costs, masks and paid late validation remain common. A new binding cannot upload before actual delivered ACK. All variants have all history rights. Closed-loop actions may subsequently change their histories; common scheduler is not an identical-public-trajectory claim.

|Estimator into G|Concrete challenge|
|---|---|
|AVG|Thin action-equivalent existing AVG_EFT/M0; separately retain recorded historical reference|
|H-EWM/AR/KF|Same counter/queue/action history and conservation debt; EWM, AR(1), scalar local-level KF of next consumed/debt observations, projected to legal nonnegative work/Q/P|
|PBQ|Full-history phase-aware budget/FCFS predictor using all last16 anchors, same conservation and common point upstream-arrival estimates; score100phase candidates by absolute predicted usage/throttle error, select minimum-error phase (ties average), retain its endogenous consumed credit|
|CCCF-last|Same CCCF but constraints restarted at newest anchor/prior; tests chronology beyond latest usage/age/queue|
|CCCF|The sole main mechanism above|

PBQ must include report CPU, fractional completion slots, reset discard and endogenous job/report queues; it is not a known first-Q availability calendar. Give every estimator conservation accounting, or CCCF could win merely because others forgot consumed work. Preserve both original AVG and strengthened same-G AVG where actions differ; do not silently relabel84.480/88.465 as a new baseline. Phase-aware interval prediction may simply be ordinary budget-aware queue estimation; if PBQ reproduces the decisions, no retained algorithm contribution exists.

Lightweight predictor settings can be frozen by prequential next-public-counter/debt absolute error on PUBLIC training histories only, before new policy-flow outcomes: EWM alpha{.2,.6}; AR order1/ridge1; KF process/measurement ratio{.1,1}, with units/scales specified. These are challenger fits, not alternative Route C methods, and have not been performed here. No hidden-state MSE, selected-route return tuning, or evaluator seed access. Any fitting/replay work requires its own approved cost/accounting contract; no live training permission is inferred.

## Pseudocode, complexity and controller overhead

    reset(): phi_support[e]={0..99}; credit[e,phi]=[50,50]
             known_jobs/own_actions/reports=empty; common_radio.reset()
    invoke(public_delivered):
        validate shared positive fields and detached legality view
        ingest/deduplicate descriptors, own actions, positive feedback
        common_radio.update(delivered progress at its source timestamps)
        for NEW chronological worker report:
            compute conditional app-consumption/committed-debt intervals
            for each supported phi:
                project consumption interval over reset segments
                apply only proved time/throttle/credit constraints
            record contradiction/fixedAVG fallback if support empty
            compact anchors, never reconstruct a missing observation
        project credit to now; build COMMON point upstream estimates
        for each unbound job in COMMON order:
            G queries four legal routes through selected CPU estimator
            choose with COMMON ties; virtual-reserve
        return COMMON M0 upload choice and paid validation

For E=3,P=100,R newly delivered worker reports, incremental filter update O(P*R), memory O(E*P+16*(users+E)+N). Use reset-count arithmetic rather than elapsed-tick loops. Unchanged reports are not refiltered. Current-time projection O(E*P); common radio O(3users+new_progress). A naïve completion predictor costs O(P*(relevant queued arrivals+report events)) per route versus AVG's scalar prediction. An unoptimized O(4*B*P*(N+reports_to_finish)) batch is likely too expensive. Cache PUBLIC-estimator service-prefix functions within a virtual batch and query with closed-form periodic service/binary search; invalidate on public state/virtual-commit changes. No hidden-state caching. Exact cache/action equivalence and actual cost still need review; do not assert cheapness from100 being small. When all hypotheses are uninformative, use a cached mathematically identical quadrature/prior calculation, not result-tuned posterior-width thresholds.

The full28 snapshot/policy/schema mean11.56–20.89ms exceeds FIXED's first4ms and includes legacy unused features/audit logging. Compare with a reasonably thin, action-equivalent necessary-feature baseline and matched diagnostic work. Do not create filter or GRU speed advantages by retaining unused learned vectors only in AVG. Measure feature/filter/scheduler/schema and late validation separately in actor-only timing; startup separately. Entire target CPU is simulation/logging too, not controller latency. A finished FIXED trajectory cannot be corrected by subtracting runtime; ACTUAL needs separate reviewed cost-in-loop evaluation. Overhead is a serious falsifier.

## Cheapest tests, falsifiers and bounded request

Stage0: independent algebra/source review of conservation, interval containment, truncated counters, report sequence gaps, dequeue with zero service, fractional final slots and reset endpoints. A hand example can demonstrate equal latest cumulative totals with different before/after-reset allocations. It cannot prove such informative histories occur under frozen reporting; an actual witness must obey public report generation/completion timing. No arbitrary observation times advertised as a physical fixture.

Stage1, only after analysis/implementation approval: data-only replay of saved **public** mature-policy invocation streams. No recipe, environment, future actor input or continuation. Forecast before observing the next delivered counter. Test whether chronology contracts feasible sets versus CCCF-last and whether same-G route rankings change versus strengthened AVG/PBQ. Record phase count, credit width, report age, rank margin, fallback and CPU/wall work. Saved replay cannot show closed-loop benefit because past actions generated those histories. If no contraction/action difference, stop without target calls or a GRU rescue.

Stage2 prospective cap, NOT authorization: **12ordinary FIXED diagnostics**, twoapps x rho.6 x two explicitly PUBLIC train-validation worlds x three same-G arms(CCCF,PBQ,strongest predeclared lightweight challenger). Select lightweight challenger by Stage1 forecast error alone and freeze it before policy-flow outcomes. Existing AVG values are reusable only with exact world/config/source identity; fresh reference arms require separate charged approval. No CF, train steps, starts or sealed reserve consumed. Preserve failure/censoring/Gray/tie outcomes, no automatic replacements. Light/heavy method expansion requires completed reviewed mature extension and a separate preregistration before route outcomes. ACTUAL matrix is not bundled free.

Whole paired worlds, not200 dependent tasks, are units. Report paired deltaJ versus BOTH strong challengers, per-app results, all-required completion and route differences traceable to old-anchor constraints. Before considering more evidence require favorable MobileNet flow in both diagnostic worlds against both challengers with no cost/information defect; two favorable signs are mechanism evidence, not statistical confirmation. Ties/mixed signs do not establish gain. No universal percentage threshold. Positive FIXED signs permit at most consideration of a separate ACTUAL cost gate, not GO-RESEARCH/CONFIRM.

FAIL: chronology supplies no decision value; same-history EWM/AR/KF/PBQ reproduces or exceeds behavior; apparent benefit is only against CPU_ONLY/AL, forgotten consumption, unequal rights or bloated baseline; or proper ACTUAL cost erases it. Retain evidence that simple estimation suffices in this scope.

INCONCLUSIVE: the conservative relaxation cannot discriminate though a stronger legal estimator might; inconsistent support/bridge/boundary semantics; traces lack informative busy/reset intervals; mixed two-world signs; failed/censored comparisons; or unverified ACTUAL integration. None authorizes changing distributions or oracle access. One later substantive revision maximum, only to resolve an independently documented interval/observation defect or opportunity while keeping the same law/scheduler/history rights. No renamed third mechanism, GRU/RL, extra sensing, reward-chosen window or frozen calendar/Rollout/A1 revival. Preserve revision1 failures.

Supplied budget snapshot:48CPUh/600ordinary,233consumed+56queued;5000CF/162used;3msteps/6configs/18starts;150ordinary confirmation reserve. If56 finish first, proposed12 gives301ordinary,149nonreserve remaining. Director must reconcile live ledger/deadline/resources before any reservation. This report launched no target/CF/training; design/tool/provider/shell work was not comprehensively timed and is not asserted zero/free CPU. No confirmation payload accessed.

## Three closest real works and precise differences

Inherited application_novelty_update plus fresh PARTIAL primary HTML inspection on2026-12-06; no full-text or absence-of-mechanism proof.

1. Sohaib,Jeon,Yu, [Hybrid Online–Offline Learning for Task Offloading in Mobile Edge Computing Systems](https://arxiv.org/html/2402.11743v2), v2(2024). Fresh §II-B piecewise compute/FIFO; inherited PARTIAL §III history-delay prediction. Dynamic compute, FCFS and history-based offloading are occupied. CCCF instead tests whether consumption-constrained cap-credit history helps a fixed common scheduler; learned prediction is not its novelty.

2. Hamid,Boujelben,Zarai, [Exploiting and Mitigating Staleness in Distributed Edge Offloading via Predictive Load Awareness](https://www.mdpi.com/2673-8732/6/3/69), Network6(3),69(2026). Fresh abstract,§5.1 setup and EWM/Kalman passages; inherited PARTIAL§3–4. Stale broadcasts and EWM/AR/Kalman adaptation already exist. The narrow distinction is app/report CPU conservation and feasible residual-credit intervals rather than generic load forecasting. Losing to those simple predictors defeats this proposal's practical claim.

3. Qi et al., [Update for Decisions, Not Freshness: Goal-Oriented Status Updating and Selective Offloading at the Network Edge](https://arxiv.org/html/2609.01082v1), September2026preprint. Fresh §III node/cached state and update-cost definition; inherited PARTIAL§IV. CoSMO already handles decision-oriented paid status/offloading. CCCF has fixed reports, no send/interval/rejection control, and all-required flow. It cannot claim active information acquisition or generic costly-telemetry novelty.

Systems boundary: [Linux CFS bandwidth documentation](https://docs.kernel.org/scheduler/sched-bwc.html), inherited PARTIAL inspection only. Real quota is a ceiling, not this ideal host1 model's service promise. No deployment claim or theorem transfers. CCCF has no proved throughput/optimality guarantee. Conditional accounting and conservative resource constraints require independent review and alone imply no improvement.

## Read scope and disposition

Read AGENTS V7tail,MODEL_V7,application_novelty_update,application_reference_design,application_panel_analysis,benchmark_gate_value/reliability,latest_measurements_value/reliability,benchmark_prospective_contract,public_api handoffs/reviews,current public API,public application-law source,and mature scalar/feature source. No other route read. No optional proposal.py: this concrete design is submitted before live implementation. External novelty/value and model/system reviewers decide admission; this author issues no GO or readiness decision.
