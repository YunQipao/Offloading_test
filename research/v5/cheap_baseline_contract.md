# V5 cheap first-tier controls — CB1 prospective algorithm freeze

PRIVATE, 2026-12-04. **ALL_LOCAL and AVG_QUEUE_EFT are classic comparison controls, not new methods.** This contract is authored for fresh independent review; its author does not approve it. All three BC1 controls remain mandatory in E2. No target/model/controller execution, import, test, probe, solver, training, server/package operation, seed unsealing or publication occurred. Only this assigned contract is written.

## Evidence and scope

Read actual P1 retry raw `results/raw/20261204T101108-2313cd18` first, including config/final record and selected actual result records, then `work/v5/p1_retry_review_b.md`. Raw result is COMPLETE/N40,38local/2edge3, mean13710.2ms, ending29007ms; applied controller delays include18803ms. Runner CPU66.153053s/wall66.595771s are process costs, distinct from injected controller delay. These observations justify a cheap first-tier challenge; neither cheap control has been evaluated by this report, so no counterfactual gain is asserted. Static JSON queries/read-only tool CPU are unmetered, not measured zero or target evaluations.

Read narrowly selected existing baseline source as text to identify the actual observation/action schema and existing bounded radio-evidence calculation. No source was executed. Normative model SHA256 remains `3e5857aebb934ae67fe9aab3eebabc2a5fabb431ad840b81a2b67f5b13ecdc9e`. Main law stays20users/3replicas/N40/5s, fixed CPU FCFS/caps, paid report/control paths, fixed buffers and shared resource conservation. The scalar formulas below change predictions only. They do not change the evaluator, quotas, reporting, permissions, timing or objective.

Intended Engineer interface is `SimpleController('ALL_LOCAL' | 'AVG_QUEUE_EFT')`, callable as `controller(obs) -> {'assignments': [{'job_id':i,'destination':d},...], 'uplink_job_id': i_or_None}`, plus `controller.evidence()` returning definition, counters, limitations and bounded decision summaries. Destination0 is source-local; edges1..M. Engineer writes `baselines/v5_simple_controls.py` after review; this report writes no code.

## 1. Common lawful fields and units

Use milliseconds, bytes, reference-work milliseconds and CPU milliseconds internally, matching public-model units. Convert byte rates once into bytes/ms. Inputs are only:

* `time_ms`, `public_model`, descriptors (`id,user,release_ms,input_bytes,result_bytes,estimated_work_ms` and public conditional work law);
* issued `commands` (`job_id,destination,ack_received_ms` and exposed command status), never an unvalidated previous proposal;
* delivered `reports`: worker identity/kind, sequence, snapshot time, encoded bytes, waiting/running/started/completed ID lists, cumulative CPU/throttle counters;
* delivered `progress`: cumulative uploaded bytes, and service timestamp/positive sequence only when those existing feedback fields are available;
* `gateway_job_status`, visible gateway serialization queues with bytes remaining/kind/job ID, and reservations;
* past own applied/proposed records only to the extent already lawfully known; previous measured decision delay is available but is not a hidden current-state sample.

All controllers retain the same allowed history/priors. CB1 voluntarily compresses them. No actual work, remaining CPU work, current bucket/reset phase/host/radio state, evaluator seed or future arrivals/rates are read. A report's timestamp is its snapshot time, not a newly measured current queue. Started/completed IDs do not contain exact event times. The initial same-worker telemetry normally reports no running application; no algorithm depends on such an unreachable running snapshot.

Output legality/buffer masks are common masks. At action application the shared two-stage measured wall timing and stale-action validation apply unchanged, or the separately approved common fixed5ms intervention applies to every structural-panel role. All command, report, CPU, ACK, wire, result and controller costs remain paid. A forecast's direct arithmetic delay does not imply zero physical assignment delay. Do not call F, WorkerCaches, PlanCalendar, a target, world simulator, solver or learned table from either cheap controller.

## 2. Persistent positive evidence and unique commitment sets

Maintain descriptors and confirmed command destination by job ID. Deduplicate repeated report/progress/history records by worker sequence or payload sequence. Maintain two persistent positive sets:

`CPU_DONE`: union of **delivered** report completed IDs and gateway result-received/result-serialized/usable-ACK evidence. For a local job a delivered CPU completion is usable-result evidence; for an edge it only proves CPU completion.

`USABLE`: local jobs in CPU_DONE; jobs with delivered usable ACK; and edge jobs whose exposed downlink `result_serialized_ms + public radio propagation <= now` proves usable result delivery under the frozen deterministic propagation law. No missing ID, elapsed predicted runtime or stale queue absence establishes completion.

Positive CPU-ready evidence is the union of delivered waiting/running/started/completed IDs; any such evidence for an edge proves its complete input passed the forward path. Gateway forward-serialization and result evidence also prove that path passed. A historical started ID proves readiness, **not** current execution or exact attained service.

For each worker destination j, define `A_j` as the set of descriptor-known jobs with a **confirmed command to j**, excluding CPU_DONE. This includes not-yet-ACKed grants, partially uploaded jobs, gateway/fabric in-flight jobs and stale reported waiting/running jobs. Add a job seen in a paid queue report/status only once, by its confirmed destination; report membership does not create a second commitment. If a positively reported job has no known descriptor/destination, flag a schema failure instead of inventing size or silently omitting it. All committed/in-flight jobs therefore contribute a CPU reservation even before ready.

Unknown residual work uses the **full public mean work** for every job in A_j. Do not subtract raw elapsed wall time, nominal service or cumulative usage from individual work. This is a conservative workload reservation proxy; it can overestimate a partially executed job or a completed-but-unreported job and is not a posterior mean of remaining work. Fresh positive completion removes it immediately. Cumulative CPU/throttle counters stay accessible and may be summarized in evidence, but are not converted into a hidden residual/phase estimate.

Input/result debts use one record per `(job ID, stage)` below. Different future stages of the same job legitimately reserve different resources; repeated observations of the **same stage** do not add bytes again. This distinction is mandatory in source review.

## 3. Cheap causal radio estimate

AVG_QUEUE_EFT uses a standalone, bounded version of the existing RadioEvidence rule; importing/initializing expensive F is unnecessary. Per user store one3-state weight vector at a measurement-time anchor and per job the last accepted positive feedback sequence/cumulative byte value. Initialize at the public stationary pi. Propagate using the public Markov matrix; for main `K=rho I+(1-rho)1*pi`, use the closed form `p_new=pi+rho^n*(p_old-pi)` across n20ms boundaries. This costs constant arithmetic, not simulation.

For a newly delivered consecutive positive-service record, use its serviced-slot beginning `service_end_ms-delta_ms`. Propagate the measurement-time weights to that timestamp; retain a rate state r only if `r*delta +1byte >= cumulative_increment`. Normalize. Do not use equality to full-slot rate: controls may have taken airtime and the final payload can be short. Nonconsecutive records, absent service timestamps or missing sequences provide no rate update; retain the propagated prior. An older-than-anchor measurement is ignored/counted. Zero compatible mass resets to the public prior and records an inconsistency. Do not treat nonreceipt as evidence. Save measurement-time weights and separately propagate them to now or now+Delta_dec for queries; never accidentally propagate a current vector twice.

Effective uplink rate is the harmonic estimate `R_u(t)=1/sum_z p_z(t)/r_uz`, using only the public static user scale and hidden-state **hypotheses**. Main support is positive. This compatibility filter is uncalibrated under positive-only/endogenous sampling; it is a cheap history-informed estimate, not current PHY truth or a Bayesian posterior. If the common schema lacks valid compatibility fields, the stationary-prior fallback is explicit/counted, never replaced by evaluator data. Zero-support-rate configurations need prospective handling; the present controller is frozen for positive-rate main law, not the zero-rate scripted fixture.

ALL_LOCAL needs no radio inference for its action. Both policies still expose the same observation/prior rights.

## 4. Scalar queue construction and report allowance

For each worker let nominal CPU fraction `mu_j=(Q_j/P_j)*public mean host availability` at an edge, and `mu_u=public mean local availability` locally. Main edge mean host is0.8, locals1. These are forecasts and **never minimum supply guarantees**. Let report period tau, CPU cost c, quantum delta. Define one report's scalar CPU opportunity-cost proxy `a_j=max(c,mu_j*delta)` and effective application fraction `f_j=mu_j-a_j/tau`. This accounts approximately for report CPU/whole-slot occupancy. If f<=0, that destination's estimate is+infinity; no arbitrary positive floor. Actual report overhead remains its exact physical law, irrespective of this approximation.

Let latest delivered sequence m be0 if none. Report generations are0,tau,2tau,..., so `nrep_j=max(0,1+floor(now/tau)-m)`. They can include completed-but-not-delivered records; charging them as pending is a declared conservative approximation. Define CPU work debt

`D_j = sum_{k in A_j} mean_work_k/speed_j + nrep_j*a_j` (CPU-ms),

and scalar worker-free time `V_j=D_j/f_j` measured relative to now. Future reporting allowance is in f, pending-report allowance in D; do not also append a discrete simulated report calendar. Maintain sums per worker, updating once when virtual jobs are committed. No full forecast/world is built.

Use `B_j=max(128,last delivered encoded report bytes)` as a fixed recent-message-size proxy. It is stale and can under/overpredict future ID lists. Uplink airtime fraction reserved for periodic local reports is `rho_up=sum_local B_u/[tau*R_u]`; payload/command-ACK available fraction is `alpha=1-rho_up`. Reverse-fabric effective byte rate is `C_rev'=C_rev-sum_edge B_j/tau`. For expected future positive payload feedback reserve downlink fraction `rho_fb=32/[delta*R_down]` while any committed/proposed edge payload remains, otherwise0; use `R_down'=R_down*(1-rho_fb)`. Already queued visible reports/feedback still count as existing bytes; these tax fractions describe future traffic. No report is placed on mobile downlink or edge report on mobile uplink. Nonpositive necessary residual capacity yields+infinity. These report/feedback allowances are scalar approximations, not traffic conservation proofs or new physical constraints.

Aggregate the following stage debts in **one pass** over the unique jobs/visible queue records; explicit visible bytes remaining replace, rather than add to, the full-byte proxy for that stage:

* `L_up`: for every committed edge job whose upload has not positively passed, remaining input `max(0,b-latest delivered cumulative ACK)/R_user`; positive upload receipt, forward passage, CPU-ready or CPU_DONE evidence sets this stage0. No unacknowledged progress is credited.
* `L_ack`:32/R_user for every confirmed command lacking delivered receipt ACK, local or edge. If an exposed pending control queue contains the same command ACK, use its remaining bytes instead, once. Other **visible** control-queue records add their actual airtime. Do not access a hidden device control queue.
* `B_fwd`: full input for every committed edge job not positively past forward serialization, including still-uploading/in-flight commitments, or its visible forward input queue bytes remaining. A reported waiting/started/completed job is past this stage.
* `B_rev`: result bytes for every committed edge job not yet positively received at gateway, or its visible reverse result bytes remaining if the common interface exposes them. CPU work still pending does not remove its future result reservation. Include other visible reverse records once. Unexposed remote wire backlog is not read.
* `B_down_ready`: sum actual visible downlink queue bytes, of all kinds. Add64B for a confirmed unsent command absent from that queue and lacking positive command-serialization evidence. Deduplicate `(kind,job ID)` and message IDs. New proposed commands are added here during virtual updates.
* `B_down_future`: result bytes for every committed edge job not downlink-serialized and not already represented by a visible downlink result record, including results still awaiting CPU/reverse wire. It is a future reservation; do **not** let it block a new command's ready-queue estimate before that result exists.

Reservations are read for buffer masks, **not** added as another copy of application load. Gateway status and CPU-ready evidence advance stages without pretending to reveal current remote execution. Shared forward/reverse capacities are each counted once. Queued known control/result bytes never become a separate per-destination full-capacity link.

## 5. Fixed end-to-end EFT formulas

Let d be one public decision interval for the first invocation, otherwise the last measured total applied decision delay exposed by the common observation. d forecasts current computation delay; actual timing always uses actual measurement/fixed-panel intervention. All below are relative times from the current snapshot. Unbound i has mean CPU demand `c_ij=mean_work_i/speed_j`, input b, result q, user u. Propagations are public `p_radio,p_fabric`. Fractions/rates above are computed once per current virtual state.

For a new command:

`T_cmd = d + (B_down_ready+64)/R_down' + p_radio`.

The local estimate is

`E_local(i)=max(T_cmd,V_local(u)) + c_i_local/f_local(u)`.

No input upload, fictitious return path or local receipt-ACK gating is added to local readiness. Its actual receipt ACK still consumes control airtime for subsequent radio decisions.

For an edge candidate j:

`T_ready = T_cmd + L_ack/alpha + 32/[R_u*alpha] + p_radio`;

`T_upload = max(T_ready,(L_up+L_ack)/alpha) + b/[R_u*alpha]`;

`T_input = max(T_upload,B_fwd/C_fwd) + b/C_fwd + p_fabric`;

`T_cpu = max(T_input,V_j) + c_ij/f_j`;

`T_return = max(T_cpu,B_rev/C_rev') + q/C_rev' + p_fabric`;

`E_edge(i,j)=max(T_return,(B_down_ready+64+B_down_future)/R_down') + q/R_down' + p_radio`.

Use +infinity if a required rate/capacity is unavailable. All committed future stage reservations are ahead in this simple append approximation, but max terms allow existing resources to work while the candidate traverses earlier stages. The candidate's own64B command is represented once in downlink service; reusing its finish time in a max is not another64B serialization. These are queue-aware scalar predictions, **not exact expected end-to-end finishes**. They may be pessimistic about future reservations already ready and optimistic about delayed arrival of existing reservations. No fit, threshold search or F call repairs them after E2 opens.

## 6. ALL_LOCAL action

For every descriptor-known unbound job in increasing(release_ms,job ID), append a local assignment if the common local mask permits it, updating virtual masks. Existing commands are never changed. Return `uplink_job_id=None`. If an already committed edge job existed in a mixed initialization, ALL_LOCAL's deliberate idle would strand it; main episodes start empty and ALL_LOCAL never creates one. Fail a violated initialization invariant rather than silently become a hybrid policy. There is no future-ID enumeration or all40jobs granted at time0. Actual downlink command, source FCFS speed, local telemetry/ACKs, invocation timing and all required jobs remain paid.

No EFT, radio filter, worker projection or remote queue forecast is necessary for this action. Positive evidence and diagnostics can be processed cheaply without affecting its fixed local rule. ALL_LOCAL is an essential comparator even if later raw results are poor.

## 7. AVG_QUEUE_EFT binding and virtual updates

```text
Update persistent descriptor/confirmed-command/positive-evidence maps.
Update bounded radio weights from newly delivered progress only.
Construct unique stage debts, worker debt sums and actual buffer usage once.
For each known unbound job in increasing(release_ms,job ID):
    Evaluate local and every feasible edge by the fixed formulas above.
    Choose minimum scalar usable-result EFT, then common tie rules.
    Append that assignment and update virtual reservations immediately.
    Add64B to virtual ready downlink commands and32/R_user to L_ack.
    Add mean_CPU to chosen worker's debt exactly once.
    If edge: add b/R_user to L_up, b to B_fwd, q to B_rev
      and q to B_down_future; update edge-payload feedback allowance.
    If local: add no upload/forward/reverse/result path.
Choose current already-ACKed payload or idle as in §8.
Return all chosen assignments plus current payload.
```

Its classic ASAP assignment heuristic always chooses a feasible best local/edge rather than deliberate WAIT. This is a voluntary decision rule; all other controllers retain full legal wait/subset choices. If every route is physically infeasible, leave that job unbound, count it and continue with later feasible jobs; do not drop work or issue an invalid placeholder command. If all scores are infinite despite a legal route, choose the legal local route if available, else smallest legal edge ID, record forecast degeneracy and preserve it for adequacy review. No forced edge/offload fraction. Newly proposed edges cannot enter the **current** radio eligible set until a real delivered command ACK.

## 8. Cheap objective-aligned radio and legal idle

After the binding sweep, let K be the number of committed/proposed edge uploads not positively complete, ready or not. Consider every **actually delivered-ACK-ready** payload with positive ACK-based remaining input. For each i compute `x_i=remaining_bytes/[R_u(now)*alpha]` and `E_i_first`, the same edge path formula with: no new command, T_ready=0, no competing L_up before i, already-uploaded bytes removed, and no second reservation for i at each resource. Specifically subtract i's own existing stage debt from B_fwd/B_rev/B_down_future and its mean CPU debt from D_dest before adding its own remaining path; if a stage is already passed, omit that stage. For a ready upload the input stage is not passed, so remaining upload precedes one whole forward input, CPU, result chain. Keep other jobs' debts and all visible control bytes. Existing L_ack/alpha is a control prefix, so `T_upload_first=L_ack/alpha+x_i`. The already-issued command is not charged again. Unknown attained CPU is irrelevant to a still-uploading i.

Use the mean-flow-oriented score

`S_i=E_i_first+(K-1)*x_i`.

It prices own usable-result EFT plus a simple shared-uplink waiting externality. The extra term assumes all other pending inputs are delayed by serving i fully; it can overstate delay absorbed by their CPU stalls/readiness. This is an ordinary myopic shortest-marginal-flow/EFT adaptation, not a global optimum. Actual action holds only until the next invocation and may pause/resume; no byte progress is lost.

Evaluate one public-interval idle alternative without a world forecast: query radio rates at now+Delta_dec by the same closed-form Markov propagation; reduce CPU/fabric/downlink scalar debts by the amount their effective resources could serve in Delta_dec, clamped0; **do not reduce payload L_up during idle**. Recompute the best eligible-job score with those scalars and add `K*Delta_dec`. That is S_idle. Choose idle only when S_idle is strictly less than every current S_i by the fixed tolerance. Unknown future descriptors/ACKs are not made eligible in that comparison. This is a single algebraic alternative, not a repeated idle search or current-PHY observation. If no actual eligible payload exists, idle. Model servers still work while idle. A special frozen no-idle shortcut is not permitted.

## 9. Ties, masks, complexity and evidence

Score tolerance is1e-9ms. Binding ties: lower projected extra paid control bytes, then local0/edge IDs increasing. They generally have equal command/receipt-ACK bytes; no unrequested energy objective breaks ties. Job processing is release timestamp then stable ID. Radio ties: lower x_i, then earlier creation/job ID; idle last unless strictly better. Buffers use actual reservations plus this invocation's virtual grants: full edge input reserves gateway and selected-edge input capacity exactly once. Local uses its common source mask and incurs no artificial edge reservation. Missing metadata or contradictory destination evidence is a policy/schema failure, not a hidden oracle fallback.

No scoring function iterates over all jobs again for each destination. Build sums/maps once; evaluate M+1 destinations per unbound job in O(M), updating O(1) per-stage/worker sums. Radio first/idle candidates use O(1) lookup/subtract/add per job. Arithmetic is O(N*M+N+new delivered records+visible queue records), plus deterministic O(N log N) sorting for oldest-first jobs/feedback. Public M=3,N<=40; rate-state width3 is constant. No numerical optimizer, quadrature, environment transition or fitting operation exists. At most4N destination estimates and2N upload estimates plus one debt build per invocation. History processes each new delivered report/progress identity once; retain all finite job maps, latest per-worker reports and bounded4096 observation records within common64MiB, no second trace/forecast cache. Bound summary list4096. The inherited process600s/1GiB limits remain fail-fast limits, not a measured runtime promise.

`evidence()` records family/CB1 SHA, scalar-approximation flag, calibrated_posterior=false, exact_optimum=false, no_fitted_artifact=true, invocation count, new report/progress counts, compatibility updates/prior fallbacks/stale or inconsistent records, descriptor/command/job-stage dedup counts, positive CPU/usable counts, destination and radio estimates, virtual commits, infeasible/degenerate choices, maximum active commitments, retained-history size and bounded decision summaries (time, chosen assignments/payload, per-route candidate EFTs, radio scores, idle score). External common timing records actual wall/CPU/apply delay. Counters for resets/replays/gradient/checkpoints/world transitions are0, honestly scoped; no invisible F work is allowed. Reporting model error/false pessimism remains a baseline limitation, not a reason to omit a completed negative control.

## 10. Attribution, accounting and review gate

ALL_LOCAL is the standard local-execution reference. AVG_QUEUE_EFT is an ordinary list assignment/earliest-finish and scalar workload-reservation adaptation, motivated by classic EFT/HEFT and the PRAISE/SDTS calendar ancestry; its shared-core average-capacity comparison also follows the role motivated by Kim UARA. It is not faithful official reproduction of HEFT, PRAISE, SDTS or Kim, nor a new quota mechanism. It intentionally approximates uncertainty and ignores quota phase. Actual main work/error/host/radio/FCFS laws stay unchanged and equally accessible. Cheap controls can outperform expensive controls or lose; neither outcome establishes general joint-optimization novelty or irrelevance.

Adding these roles supplies the explicit first-tier baseline requirement; it does not replace SEPARATE/MATURE_CALENDAR/ACTION_CONDITIONED_PREDICTOR_ZF or create a new candidate/round. Root owns E2 entry, Designer owns prospective ten practical cells plus any separately approved ten fixed5ms cells, exact accounting and still-sealed streams. This author allocates no target call, changes no budget/config/seeds and touches no confirmation reserve. No fit/training/probe is requested here. Each independently attempted policy/stream/timing cell—including failure—is paid under the reviewed matrix. Source must freeze before E2 seeds open, receive fresh A/B source/config/resource/record/timing review and Director release; author does not self-approve. All original method/model/baseline artifacts remain intact.
