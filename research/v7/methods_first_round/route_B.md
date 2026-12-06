# Route B — physical joint-action continuation-cost residuals

Independent first submission, 2026-12-06; DESIGN ONLY. Learning Scientist, Route B. Inspection tree `735654a3a45cc6f7348f8b58b866b4ac76d8786c`, `/Users/palma/.codex/worktrees/v7-residual-design/Offloading_TMC_Research`. No simulator/model/test/fit/experiment imported or run. No other route proposal or sealed/reserved payload read. This report changes no source, model, raw result, root state or gate. Whole-environment clone is an open blocker, so executable training source is deliberately omitted. One scientific revision remains subject to independent review. This author cannot self-approve admission/LEARNING-READY.

## Hypothesis and one mechanism

Public application demand is exact conditional on its delivered mark: actual work equals estimated work in the frozen law. Predicting fictitious per-task demand noise is wrong. Remaining uncertainty concerns consumption-dependent periodic CPU allowance and queues behind delayed reports, radio evolution, and binding/upload externalities on other jobs. A nominal physical predictor already accounts for exact work, complete communication paths and average service. The single proposed mechanism is **learning a correction to its joint action continuation-flow advantage from delivered history**. Primary correction is Ridge. Tiny MLP is only a conditional nonlinear challenge using the identical mechanism/labels; a conventional network is not an originality claim.

Falsifiable claim: the correction reduces consequential out-of-world decision errors and fully drained mean all-required flow relative to both its zero-residual physical parent and frozen AVG_EFT/M0, after appropriate control cost. MAE, beating CPU_ONLY/ALL_LOCAL or simply obtaining M1 rights is insufficient. Current diagnostic MobileNet AVG_EFT/M0=84.480/88.465ms versus AL=93.990/94.795ms establishes a strong challenge, not evidence for this candidate. Gray remains a negative boundary and is not an approved new training pool.

## Common rights and bounded joint candidate class

Use PublicPolicyGuard (`simulator/v7_joint_env.py`) and `simulator/v7_public_api.py` at invocation time. Inputs are detached delivered facts plus saved preceding public views/actions. Baselines retain the same history and action rights. Reservations, paid binding/ACK, late validation, retained bytes and frozen fixed4+1ms control remain. New bindings cannot upload in the same invocation before ACK. No hidden phase/bucket, true remaining work, unreleased descriptor, seed, private reward, evaluator-state identifier or undelivered completion enters actor features. Law/source hashes are adapter validation, never predictor inputs. Existing scalar baselines read a richer but public law: explicitly allowlist the physical constants needed by the new surrogate; do not pass evaluator configuration wholesale.

At each invocation:

1. Build original frozen AVG_EFT/M0 full-batch action `a0`, updating public history once. Repeated candidate construction cannot mutate this history or obtain fresh reports.
2. Focal unbound job is oldest by `(release_ms,id)`. For each publicly feasible destination0..E, force the focal destination and reconstruct the remaining ordered assignment batch with unchanged AVG_EFT scalar selection and resulting virtual reservations. At most four batches. If no unbound job, only the empty batch. Deferral is legal in the API but is not searched by this candidate.
3. Fix an upload pool, deduplicating `{a0.upload, minimum reported remaining-airtime upload, minimum nominal downstream full-result-score upload, None}` against the original public mask. The downstream nomination uses existing `_upload_score` on the `a0` batch's virtual debts; ties are release/id. All nominees must already be ACK-eligible before proposed new bindings. None is explicit pause. M0_COMMON is not FIFO.
4. Cross batches with that fixed pool, retaining at most16 unique complete actions including `a0`. Validate public batch-order and capacity constraints. Hidden current feasibility cannot prune candidates. Common paid late validation handles stale uploads.

Deploy the minimum estimated joint cost; ties prefer `a0`, then lexicographic public action. Search changes only one binding coordinate per invocation, though remaining batch choices can react through virtual debts. No full-M1 optimum, old calendar rescue, increased lookahead depth, migration or CPU-scheduling permission is claimed. Location and upload are scored together, not added as independently learned effects. Other legal uploads, nonfocal placement and deferral can be missing from this candidate class; log this restriction.

## Explicit physical parent and units

Frozen AVG_EFT/M0 remains a reference. Before labels, also implement/freeze a **zero-residual nominal joint-cost parent**, shared byte-for-byte by Ridge/MLP actors. This new parent is not yet implemented. Its public-only mathematical surrogate predicts completion of all delivered jobs not publicly usable, under a proposed complete action and then original AVG_EFT/M0 continuation. Nominal residual stage graph uses exact mark work, complete input/forward/CPU/reverse/downlink paths, visible command/report queues, paid command/ACK and decision timing, fixed FCFS resources, public commitments and the existing harmonic radio estimator. Edge Q/P is only nominal average service, never an instantaneous upper/lower guarantee or known remaining allowance. No hidden reset calendar is reconstructed.

Implement deterministic ready-event/precedence arithmetic on finite delivered-job nominal stages. Upload uses proposed choice for one decision interval; subsequent nominal decisions use the frozen public continuation. FCFS CPU ordering uses delivered queue order, with public commitment order for unknown suffixes. Reports follow the frozen public periodic reporting law. Deduplicate each job's stage/queue representation. Absent delivered CPU completion, conservatively retain its nominal demand; CPU_start is dequeue, not positive service. Visible reservations/completed stages enter once. Omit unseen jobs. Nonpositive estimated capacity gives explicit unavailable/fallback-to-a0, not arbitrary large learned penalties. Exact stage/tie/order rules and equality of the zero/Ridge/MLP surrogate must receive source review before promotion. This specification is not an implementation or readiness claim.

Define `q_phys(h,a)=sum_i(estimated_usable_i(a)-t)/N`, summing delivered not-publicly-usable jobs; N=all200 required jobs. Units are mean-flow ms. Common elapsed contributions cancel in action differences. The surrogate predicts other jobs' queueing effects, not just focal completion. It is neither a physical rollout, bound nor feasible upper bound. Arithmetic surrogate cost belongs to controller timing; any actual-kernel continuation is a charged CF branch and forbidden in deployed inference.

Actor score:

`A_hat(h,a)=q_phys(h,a)-q_phys(h,a0)+S*[g(phi(h,a))-g(phi(h,a0))]`, with `S=public delta_ms=1ms`.

The anchor has exactly zero advantage. No offloading bonus, arbitrary reward weights or fitted objective preference: minimize J. Residual is not interpreted as directly observed CPU credit. Unseen-job and hidden-service externalities omitted by the nominal parent are part of its continuation-cost error.

## Concrete counterfactual target and lawful external continuation

Freeze `pi_c=original AVG_EFT/M0_COMMON` throughout labels. Each label is a one-action deviation value under that causal continuation, not global optimum, oracle action or recursive learned-policy value. pi_c must restore its public estimator memory from the prefix. Actual deployment repeatedly invokes the learner, so full closed-loop J remains necessary.

At a legal invocation immediately before policy computation, snapshot complete physical state, pending control/command/network/report events, public history, actor memory and exogenous-stream identity. For action a and suffix k execute the same paid fixed-clock pipeline, then pi_c until all200 required results are usable. Target:

`Q_k(h,a)=(1/N)*integral_t^drain number_of_released_but_not_usable_jobs(s) ds`.

Unreleased jobs enter when released. Paired differences cancel common pre-t flow and equal final-J differences in a common world/suffix. Every alternative uses the same prefix, hidden current phase/budget, and external suffix k. Never resample hidden current state separately for actions. Two radio suffixes per state are averaged; they are not independent parent worlds or integration over unknown current state. Across independently sampled parent prefixes, public-only regression averages that hidden-state variation.

**Frozen suffix choice:** retain parent future arrival/mark draws unchanged across all actions and both suffixes; resample only future radio conditionally from the parent's current hidden Markov state, with keyed exogenous streams. This yields two-radio-suffix conditional costs; uncertainty in unreleased arrivals/marks and current hidden state is supplied across parent worlds, not falsely attributed to these two draws. Regenerating future arrival draws would require conditioning on shared per-user stagger/jitter structure and past; it is excluded here. Action-dependent event consumption cannot desynchronize matched radio streams. No suffix/current-private-state identifier is an input.

A clone name is not evidence: complete restore, keyed conditional suffixes and pi_c memory are not currently approved facilities. Before any labels require exact same-action replay equality, no-event-order/control-delay/report divergence and no public-input leak. Every physical branch gets a CF ID before propagation and stores parent/run/snapshot/public-view/feature/action/continuation/source/config/stream hashes, all-job flow/drain/censoring, CPU/RSS/wall and suffix identity. Teacher state and flow remain trainer-only, separate from actor files. Censored/failed labels remain charged with lower bounds/unfinished IDs; never masquerade as complete Q. Initial branch timeout stops further labels for review, without uncharged replacement, easier horizon or automatic resource increase.

## Coverage, collection and parent-world splits

Do not reuse V6 selected-route outcomes or zero-fill missing alternatives. Selected-route bias is addressed through sampled alternative actions at the same state/external future. Maximum selected-route request is **300 states × four unique actions × two suffixes =2400 CF branches**, not a concurrent allocation for every proposed route. If fewer than four unique candidates exist, run fewer branches and report lower coverage.

Collection: first eight distinct public training-pool worlds per rho (24 training episodes), at most10 states/episode=240 train states. All12 public validation worlds, at most5 states/episode=60 validation states. Parent collection behavior is frozen AVG_EFT/M0; this leaves learned-policy distribution shift as a limitation, not hidden DAgger permission. Select snapshots by causal reservoir sampling with separate collection RNG and public strata: unbound job, upload competition, both/neither; report age `[0,P),[P,2P),[2P,infinity)`; observed queue occupancy. Never select on hidden budget, eventual label error or beneficial advantage. Record stratum/inclusion probabilities; absent strata cause fewer samples and explicit missing support. Validation labels never change fit/scaling.

At each state include a0 plus up to three alternatives using a fixed round-robin balanced destination×upload-nomination schedule within rho/public stratum. Record exact inclusion probability. Local/every-edge/pause/M0/SRPT/downstream nomination and binding-only/upload-only/joint deviations need coverage where legal. Aliased nominations and invalid capacity reduce support honestly. Four-way data are not exhaustive labels for all16 candidates or the legal action space. Report sample-class regret as such; absence is not a zero outcome. Final actions outside sampled support need an explicit coverage warning/fallback policy source review, not assumed generalization.

All states/suffixes/correlated rows of a parent world stay in one split. Variants sharing marks/phase/stream construction must be one parent cluster even across rho. Use disjoint public training versus validation IDs; environment and model-init seeds are separate. The public pool is MobileNet only. No new Gray episode is implicitly authorized: retain original Gray development diagnostics; independent Gray evaluation needs a separately approved public negative-control manifest. Confirmation payloads remain unnecessary and unread.

## New 85-scalar schema

Proposed `v7-B-joint-residual-85-v1` is independent of clipped V6 vectors. Let W*=maximum public mark work, P*=maximum edge period, N=required_jobs and U=users. Counts divide by N/U; work by W*; bytes by corresponding public buffer capacity; times by P*. Positive unbounded normalized quantities use log1p; fractions remain fractions. Do not clip to[0,10]. Signed advantage retains sign. Save training-only means/stds with floor1e-6; apply unchanged at validation/inference. Booleans/one-hots are unstandardized. Missing scalar=0 plus the declared presence bit. No future imputation, numerical job ID or ordinal user/destination fraction. IDs only join delivered records. Reset histories per world.

|Block|Dim|Exact ordered contents|
|---|---:|---|
|Global|10|known/N; unbound/N; publicly usable/N; eligible uploads/N; gateway reservation/buffer; total edge reservation/total edge buffer; visible forward bytes/buffer; visible downlink bytes/buffer; preceding delivered decision delay/P*; delay-present|
|Focal delivered job|8|present; input/device-input buffer; output/device-result buffer; work/W*; age/P*; local public waiting count/N; local known waiting work/W*; nominal command lag/P*|
|Selected upload job|8|present; reported input remainder/input size; progress-present; progress service age/P*; progress delivery lag/P*; job age/P*; harmonic radio estimate/nominal user rate; output/device-result buffer|
|Action|7|destination0/1/2/3 one-hots (all0 without focal); upload-is-pause; upload-equals-a0; batch-equals-a0|
|Focal chosen worker|12|report-present; snapshot age/P*; delivery lag/P*; Q/P*; period/P*; waiting count/N; known waiting work/W*; running-job known total work/W*; usage delta/P*; throttle-time delta/P*; snapshot interval/P*; two-report-pair-present|
|Upload destination worker|12|same ordered12-worker fields, zero/missing for pause|
|Edges1,2,3 fixed topology order|24|each: report-present; age/P*; waiting count/N; known waiting work/W*; usage delta/P*; throttle delta/P*; snapshot interval/P*; own-assigned-not-publicly-CPU-done work/W*|
|Physical terms|4|(q_phys(a)-q_phys(a0))/S; focal nominal route completion/P*; selected-upload downstream score/P*; nominal mean cost/P*|

Latest two counters mean distinct delivered report sequences, never duplicate observations of one report. Local Q/period=0; action identifies local/edge. Running known work is total delivered demand, not true remaining work. Queue state is last delivered membership plus deduplicated known commitments; it remains stale. Required no-focal/no-upload nominal fields=0 under presence bits. A candidate whose nominal required term is unavailable falls back; no NaN silently enters the learner. Independent schema/source/hidden-field-invariance review must confirm denominators and200-job dimensions; mature V7 baseline compatibility vectors are explicitly not a valid new learning schema.

## Loss, cheap challengers and conditional MLP

For every unordered pair among a state's sampled actions define

`y_ab=[mean_k(Q_k(a)-Q_k(b))-(q_phys(a)-q_phys(b))]/S`.

Fit squared paired residual-advantage error `[(g(phi_a)-g(phi_b))-y_ab]^2`. Average equally per state and then per independent parent world; dependent tasks cannot dominate as independent examples. Public stratum population estimates use recorded inclusion probabilities, with sampling/weight denominators reported. Outcome-beneficial strata do not receive tuned weights. No auxiliary reward or arbitrary rank-loss mixture is necessary.

Primary model: linear g, Ridge L2=1 after saved training normalization. Intercept cancels. Ordinary least squares on feature differences is sufficient. Count this cheap fit as a configuration/start. Mandatory statistical challenge: constant residual per `(destination, report-pair-present, report-age bin)` trained on identical data, with unobserved cell→0. If Ridge does not earn its complexity over this cheap predictor, prefer the simpler result and reject claimed need for a NN. Zero-residual physical parent and frozen AVG_EFT/M0/M1 remain separate reference policies.

Secondary metrics: cost-weighted misranking, chosen-action regret within sampled actions, local/edge and pause/upload errors, conditional regret by public age/queue strata; absolute MAE is secondary. If finite-candidate Q estimates uniformly err by epsilon, argmin regret is at most2epsilon for the **same Q**. Finite noisy labels do not establish that uniform event or a recursive/global guarantee. pi_c-target bias and limited support must remain visible.

Only if independent review finds structured out-of-world residual signal plus enough global budget, compare tiny MLP85→32ReLU→16ReLU→1 (3297 parameters), g(phi_a)-g(phi_b), Adam1e-3, batch32 states, weight decay1e-4, at most100 epochs, fixed model seeds31001/31002/31003. Earliest tied saved epoch minimizes parent-world validation decision regret. No width/LR/architecture sweep. Same parent, action class, labels and features. MLP needs final J/cost improvement over Ridge; training-loss improvement or conventional NN architecture is not the contribution. Ridge failure does not automatically authorize nonlinear rescue.

## Pseudocode

```text
actor(public_wire, public_memory):
    h <- guarded_view + update_public_memory_once(public_wire)
    a0, scalar_state <- frozen_AVG_EFT_M0(h)
    C <- <=16 publicly legal joint candidates(h, scalar_state, a0)
    for a in C:
        q[a] <- nominal_delivered_job_flow(h,a)
        phi[a] <- audited_85_schema(h,a,q)
    if required nominal terms unavailable: return a0 with fallback counter
    a <- argmin(q[a]-q[a0]+delta_ms*(g(phi[a])-g(phi[a0])))
    return public_validate(a)  # common paid late guard still follows

labels(parent, four_causally_sampled_actions):
    for k in {1,2}:
        suffix <- conditional_keyed_radio_suffix(parent,k)
        for a in sampled_actions:
            register_new_CF_ID_before_propagation()
            b <- restore_full_environment_and_pi_c_memory(parent)
            execute_paid_action_then_frozen_pi_c(b,a,suffix)
            retain_full_flow_or_censoring_and_resource_receipt()
    save_public_features_separately_from_trainer_only_labels()
```

## Resource envelope and prerequisite gates

This report authorizes no launch. Global ceiling5000CF includes162 already used and at least1250 confirmation reserve. Selected-route maximum2400 leaves1188 nonreserve CF for **all other** correctness/reference/development after those162/reserve. No route-local reset. Collection36 ordinary plus3 mandatory validation actors×12worlds (AVG_EFT/M0, zero parent, Ridge)=72; cell-mean validation+12=84; optional MLP validation+12=96. New validation baselines must be genuinely paired with these public worlds; existing development results cannot substitute. This selected-route request competes for the161 nonreserve ordinary projected after queued56; it cannot be promised concurrently to all routes. All failed/probe/reference/branch calls count, and no bootstrap multiplies physical worlds.

Within2400, first8 CF branches are a separately reviewed correctness/cost gate, not extras. Prospective per-CF12CPU s/20wall s/1GiB/one core caps2400 at8CPUh, **not expected measured consumption**. If valid branches timeout, stop for independent feasibility review; do not enlarge caps or convert lower bounds into Q. Ordinary targets keep their reviewed180CPU s caps:96×180=4.8CPUh upper envelope. Allow at most2CPUh fits and1CPUh measured administration/serialization, selected-route maximum15.8CPUh. These requests need live cumulative accounting under48CPUh and independent reserves; they are not allocations. Six logical configurations/eighteen starts are shared. Requested fits: Ridge1 + cellmean1 + optional MLP1=3configs; starts1+1+3=5. Mandatory reserve starts/CPU/steps take precedence; omit optional MLP if it crowds them. No GPU, simulator interactions during fitting, online CF actor, unbounded supplementation or uncharged retries. Collection/suffix/evaluation interactions count toward3m; development stops before aggregate2.25m unless independently authorized otherwise. Physical ticks, no-op advances and effective decisions are separate counters.

Inference asymptotics: shared ingestion O(N+U+E), at most16 nominal stage graphs O(NlogN) each, Ridge O(16×85); MLP at most16×3297 scale operations plus activations. Memory O(N+bounded public history+85²) for the fit. These are estimates, not measured latency. Snapshot/surrogate can dominate. Batching/common-subexpression reuse requires action equality checks. Formal ACTUAL path must include only necessary public snapshot/features, physical surrogate, residual prediction and shared legality/control. No trainer-only optimizer/critic, branch/label work, verbose audit logs or unused V6 feature construction belongs in actor latency.

**Fair cost control:** current full28 snapshot/policy/schema means11.56–20.89ms exceed fixed first stage4ms and contain legacy unused feature/audit work. Do not derive an MLP speedup claim from that inflated baseline or whole-target CPU. Profile/equivalence-review a reasonable thin AVG actor under exactly the same rights/snapshot/legality path; zero/Ridge/MLP share equivalent nominal calculation. Preserve old raw; do not rewrite their timing. ACTUAL physics must advance during actual feature/surrogate/inference/control latency with prior action. Cold load separate. FIXED structural gain is not ACTUAL net gain, and post-hoc subtraction of CPU from completed simulation is invalid.

Before labels/fits: independently reviewed whole-environment clone/restore and keyed suffix equality; same-a0 replay including pending events/pi_c state; stale/public masks, paid command and pause/resume semantics; feature hidden-field invariance; save/load action equality; FIXED_CLOCK train/eval identity; exact schema/source/config and fresh resource/lock/accounting gate. Design documents do not close these defects. A limited dependency-specific charged fixture can be cheaper than blindly running an entire test bundle; no physical branch is free. LEARNING-READY remains open.

## Positive evidence, falsifiers and scientific limits

Evaluate by paired whole worlds, each rho separately, never200 dependent jobs as replications. Report means/medians/signs and world-cluster uncertainty; four validation worlds per rho give weak precision. No universal improvement percentage is imposed. Positive development evidence requires paired average J improvement over **both** zero parent and AVG_EFT/M0, world-level uncertainty consistent with improvement, no systematic materially adverse load, complete all-job/accounting evidence and measured acceptable controller cost. This is admission evidence, not confirmation. MLP retention additionally requires J/cost improvement over Ridge. A cost-saving/deployment claim requires ACTUAL paired tests; arithmetic operation counts cannot establish it. New Gray validation needs its own public manifest; existing Gray all-local boundary must be preserved in honest interpretation.

Cheap falsifiers, in order: nominal parent cannot be implemented fairly/cheaply; too little public action diversity; paired advantages show no reproducible signal beyond zero/cellmean; improved ranking gives no closed-loop J improvement over AVG_EFT/M0; signal disappears against equal-history/physical-parent controls or actual latency; gains occur only against CPU_ONLY or in training MAE. If physical zero alone wins, retain physical-control evidence but reject learning contribution. Ridge/MLP tie→prefer Ridge; both fail→stop or one specifically justified revision, never open hyperparameter search. Missing support, timeouts or unresolved ACTUAL cost imply INCONCLUSIVE where appropriate, not fabricated failure/readiness.

## Closest three works and distinction

Access evidence below is inherited PARTIAL_FULL_TEXT from V7_LITERATURE and application_novelty_update, not newly claimed complete reading. No fresh web search or literature absence claim was made.

1. Sohaib/Jeon/Yu, *Hybrid Online–Offline Learning for Task Offloading in Mobile Edge Computing Systems*, [author preprint](https://arxiv.org/html/2402.11743v2), inspected §II/III and selected §IV: dynamic compute/FCFS/history-DNN/selected-route delay/DRL already occupy prediction+history+offloading. Prospective narrower difference is sampled same-state alternative **all-job continuation-flow advantage**, physically anchored joint binding/upload scoring and paid finite-queue reports. It must earn decision quality over cheap regression/equal history; changing DNN to residual MLP is not sufficient.
2. Liu/Mao/Zhang/Letaief, *Delay-Optimal Computation Task Scheduling for Mobile-Edge Computing Systems*, ISIT2016, [primary preprint](https://arxiv.org/pdf/1604.07525), inspected pp1–3: packet progress and CPU-state-aware scheduling are mature. Narrow question is multiuser shared upload versus finite FCFS budgeted edges with delayed public reports. Queue/progress-aware mature controls are mandatory; the SRPT/downstream nominations are cheap challenges, not a full publication baseline suite.
3. Elmachtoub/Grigas, *Smart “Predict, then Optimize”*, [primary preprint](https://arxiv.org/pdf/1710.08005), inspected opening/formulation: decision-sensitive learning is established. Here actions alter subsequent queues/feasible sets; labels use pi_c. This is empirical finite-action residual ranking, not SPO+ with imported consistency. The elementary2epsilon argmin fact above is conditional and not a global guarantee.

CoSMO [preprint](https://arxiv.org/html/2609.01082v1) additionally already covers costly delayed status/offloading. Reports are fixed here: no active sensing/VoI-protocol originality. Mature Ridge, MLP, nominal stage prediction and action-value regression are tools. Narrow consumption-dependent service and upload/binding interaction plus useful cost-inclusive adaptation remains a hypothesis; independent reviewers may find it insufficient. No algorithm originality, global optimality, hardware cgroup fidelity or deployment frequency is established.

## Read/write audit

Read only AGENTS V7tail, MODEL_V7, DATA_CONTRACT, LEARNING_PROTOCOL, V7_LITERATURE; requested application novelty/panel/reference and benchmark_gate reports; application workload/public API/mature baseline/legacy feature/scalar source; allowed public confirmation manifest and training/validation pool metadata. No other route proposal or sealed/reserved payload opened. File-discovery/reads only; guessed absent source paths produced file-not-found, not execution. Only assigned `research/v7/method_designs/route_B.md` is written. Initial sandbox write was denied because this worktree lies outside inherited writable roots; exact assigned-directory permission was then obtained. No comprehensive session CPU measurement was made; inspection/provider/administration CPU is unmetered rather than claimed zero. No target/fit cost was measured.
