# V6 A-QN1 problem diagnosis and frozen probe recommendation

Independent native Problem Diagnosis Agent; 2026-12-04. **Recommendation: GO-EXPLORE for a new, bounded causal problem/learning probe after a new V6 contract and exact source review; retain NO-GO for the frozen V5 calendar claim.** The broad question remains INCONCLUSIVE. This report is a design recommendation, not a launch approval, positive result, theorem of optimality, or paper-readiness judgment.

I read current project AGENTS, STATE.v5, V5_REPORT, COUPLING_ANALYSIS, SYSTEM_MODEL, BASELINES, BENCHMARKS, JOINT_RESEARCH_IDEAS, METHOD_SEARCH, REVIEW, both V5 final reviews, V5 public model/parameter/E1 specifications, and relevant frozen source snapshots. I independently parsed the actual 20 result.json files listed by STATE.v5.e2_practical_run_ids and e2_structural_run_ids under BASE/work/v5/{e2_practical_return,e2_structural_return}/results/raw. I read no other V6 author report and no sealed_exploration, sealed, or reserved_confirmation payload. No target/source import, execution, compilation, test, solver, training, server operation, source/raw/state edit, or old queue occurred. Only raw JSON/text arithmetic and web/document reading were used. One initial raw-only arithmetic command raised KeyError on an assumed field name; it made no write or target call, and was corrected using actual local_ready_ms/edge_ready_ms fields. Analysis/tool/provider CPU is unmetered, not zero. This file is my only written artifact.

The explicit V6 authorization supplied in my assignment is a fresh, separate 72h / 24 CPU-hours / GPU0 / 160 normal-evaluation budget, at most six training configurations, 18 training starts, one million environment steps, and at least 25% reserves. Old 177/200 and historical CPU accounting are immutable. These fresh ceilings do not authorize executing this report before the Director's model/source/count gates. V5 source stays frozen; this is not a further V5 calendar optimization or a renamed V5 revision.

## Check 1 — What V5 actually tested and what it did not

I recomputed the following all-40-job means directly. Units are synthetic milliseconds/request; S1/S2 are only two independent exogenous streams.

|Controller|Actual S1|Actual S2|Fixed5 S1|Fixed5 S2|
|---|---:|---:|---:|---:|
|ALL_LOCAL|179.375|190.300|180.450|191.325|
|AVG_QUEUE_EFT|179.475|181.450|179.850|181.750|
|SEPARATE|1043.425|1635.875|179.275|169.350|
|ACTION_CONDITIONED_PREDICTOR_ZF|996.625|1325.475|179.275|169.350|
|MATURE_CALENDAR|7813.850|22699.500|179.275|169.350|

All 20 records contain 40 complete jobs; sum(flow_ms) equals holding_job_ms equals 40 times the reported mean. Fixed-clock comparisons of complete per_job arrays, committed (start_ms, apply_ms, validated_action) sequences, worker arrays, and report_snapshots are literally equal for each BC1 family versus SEPARATE on each stream. A committed action requires validated_action and apply_ms < end_ms. Mean equality is therefore not hiding offsetting job effects. This is pathwise equality, not a proof the policies are identical functions.

The exact fixed-clock opportunity arithmetic, per BC1 family, is:

|Quantity|S1|S2|
|---|---:|---:|
|Committed invocations|506|500|
|Nonempty-frontier decision summaries|397|354|
|Summaries with frontier > 1|219|205|
|Maximum frontier|6|4|
|Summaries with unbound > 1|1 (0.25% of summaries)|2 (0.56%)|
|Maximum unbound|2|2|
|Summaries with ready upload > 1|0|0|
|Maximum ready upload count|1|1|
|Local / edge1 / edge2 / edge3 assignments|36 / 0 / 0 / 4|26 / 0 / 0 / 14|
|Total ready-to-CPU-start wait, all 40 jobs|46 ms|0 ms|
|Mean ready-to-CPU-start wait|1.15 ms|0 ms|
|Inconsistent CPU anchors / positive-evidence corrections|0 / 0|7 / 13|

The summary denominator excludes empty-frontier calls, and summary fields count known candidates at that observation; they are not an exhaustive count of all feasible actions. No such summaries are available under the same field names for the cheap controls, so zeros from missing fields must not be interpreted as no choice there. A frontier > 1 can consist of jobs already irreversibly bound or awaiting evidence. It does not mean multiple ingress decisions compete.

Actual-clock BC1 observations show a different, controller-induced congestion pattern:

|Stream/controller|Committed / recorded calls|Max frontier / unbound / ready|Summaries with ready > 1|Skipped public opportunities|
|---|---:|---:|---:|---:|
|S1 separate|35 / 36|15 / 8 / 1|0|607|
|S1 predictor|32 / 33|14 / 8 / 1|0|604|
|S1 calendar|15 / 16|24 / 14 / 1|0|1880|
|S2 separate|18 / 19|14 / 7 / 2|7|673|
|S2 predictor|19 / 20|15 / 8 / 2|1|626|
|S2 calendar|17 / 18|34 / 25 / 2|2|3831|

Actual calendar ready-to-CPU waits total 380/1115 ms, but its mean flows are 7813.85/22699.5 ms. The final V5 reviews independently identify release-to-command waits as dominant and maximum committed calendar delays 9504/31362 ms. The clock intervention changes subsequent observations and actions; subtracting one overhead number from practical flow would not identify a deployable scheduling gain.

### Why the fixed actions coincide

Frozen v5_controls.py uses one common forecast, a provisional own-EFT sweep, and common full-sum dispatch. SEPARATE then optimizes individual association; predictor substitutes full-known-frontier association; calendar additionally performs full-sum association and a bounded rank insertion sweep. All share report reconstruction, four correlated work/phase atoms, stationary-mean host, known-frontier omission of unrevealed arrivals, and the fluid terminal approximation. They are approximate instruments, not independent inference methods or exact Bayes policies.

On these paths, most binding occurs with one unbound job; all selected offloads go to one replica; no fixed-clock observation has two legal ready uploads competing; app readiness waiting is almost absent. Consequently much additional association/rank search has no consequential alternative to exploit. Calendar rank changes, if any in an internal plan, do not demonstrate a changed committed action. Sparse choice plus common forecasts is a supported explanation for equality. It is not a complete causal proof of why every tie occurred: full alternative scores and full event traces were not saved (trace=[]). Seven inconsistent anchors and 13 corrections on S2 also warn that common forecast errors could mask differences. Do not claim exact EFT optimality, general absence of externalities, or learning failure.

## Check 2 — Host/capacity mismatch must be removed from the first factorial

The frozen V5 physical kernel consumes min(delta*h(t), remaining quota, remaining job work/speed) under a resetting cap. Its smooth boundary consumes delta*h(t)*Q/P. These laws generally do not have the same saturated service. Ignoring endpoint rounding, with a perpetually backlogged worker over one period,

`periodic service = min(Q, H_P), H_P = integral_period h(t) dt`,

whereas the smooth law has `service = (Q/P) H_P`. Thus `E[min(Q,H_P)]` is generally different from `Q E[h]`; cap exhaustion and host availability do not commute. Deterministic h=0.8, P=100ms, Q=20ms gives 20ms versus 16ms, even without stochastic correlation. The V5 nominal aggregate 0.752 work/s proxy (0.94 times mean host0.8) is not its actual periodic saturated capacity. Reporting, FCFS blocking, completion-slot waste and idle cap expiry create additional useful-app differences. Observed utilization also depends on policy, so it cannot define an exogenous matched capacity after outcomes.

**Freeze host=1 for all four initial V6 cells.** This removes a third causal factor and makes smooth Q/P and periodic Q exactly equal in long-run saturated CPU offer. It is a new controlled structural environment, not a claim about V5 host performance or Linux. Hidden host stalls can be a later, separately frozen robustness block with either a proved matching service law or explicitly unequal-capacity labels. Never recalibrate smooth service using a winning policy's observed utilization.

For the new model, define and audit separately: imposed quota upper bound; exogenous saturated offered service; actually consumed CPU including reports; useful app work; report cost; idle-discarded quota; quantization loss. At host=1 the new controlled abstraction supplies positive service under backlog because that is part of this synthetic law. Do not infer that lower guarantee from a Linux cpu.max setting.

## Check 3 — Proposed frozen A/B/C/D environment factorial

This is one prospective law, chosen without any V6 target outcome. New unseen seeds must be held by the independent Designer; no old V5 exploration/confirmation seed becomes fresh evidence. A/B/C/D are environmental cells, distinct from policy factor names below.

|Cell|Network temporal structure|CPU temporal structure|
|---|---|---|
|A|Stable|Smooth stable service|
|B|Dynamic|Smooth stable service|
|C|Stable|Periodic resetting cap|
|D|Dynamic|Periodic resetting cap|

Common physics: 20 users, three warm fixed FCFS replicas, one local worker/user, independent whole jobs, immutable destination after binding, no CPU reordering/migration/replication/quota control, finite buffers, same full result and positive command/ACK/report transports. Use 1ms rational accounting and 10ms public decision opportunities. Edge speeds (0.8,1,1.2), P=100ms and Q=(20,30,40)ms; local speed0.3; host=1 everywhere. Use exact fractional service at a within-slot completion or account unused slot capacity explicitly and identically; a separate saturated-capacity fixture must verify that numerical rounding does not silently make one cell faster. This is a new source/contract decision, not an authorized patch to the frozen V5 kernel.

Stable CPU offers fractions (0.2,0.3,0.4) continuously; periodic CPU allows full instantaneous worker speed until that period's Q is consumed, then stops until reset. Phase is hidden, initially uniform on integer0..99ms, independent across replicas. Start at the public experiment epoch with empty app queues and full initial buckets under the declared cold-reset abstraction. The potential transient of at most one quota per replica must be reported; match service over complete aligned periods and report prefix service, rather than claiming exact equality for every arbitrary prefix. A documented alternative is a synthetic periodic availability gate of duty Q/P with no banked budget; that would be a different executor and must not silently substitute for reset caps.

Stable uplink full-airtime rates alternate 40/60 Mbit/s by user ID. Dynamic per-user rates are the same base times a periodic factor 0.4 for50ms, 1.6 for50ms, with hidden phase uniform0..99ms, independent across users and independent of CPU phase/releases/marks. Stable and dynamic each provide exactly the same full-airtime bytes over any complete100ms cycle for a fixed user; all phases retain positive rates. The public prior contains the law, never the sampled phase. Delayed delivered progress is the only rate evidence. The dynamic law is a controlled cyclic-goodput abstraction, not a measured mobile fading process. A later Markov-link check must preserve its declared expected capacity and disclose finite-path differences.

A shared airtime resource cannot have one policy-independent aggregate bit-rate if it selects among different users. Matching means per-user full-airtime integrated opportunity, common airtime, same bytes and all other resources—not identical realized throughput under every scheduler. Arithmetic average available service and harmonic time-to-transmit estimates answer different questions. Preserve both denominators in reporting; do not claim harmonic airtime is matched merely because arithmetic mean rate is matched. Keep the same full-time downlink100Mbit/s, each fabric direction1Gbit/s, 1ms propagations, encodings, finite buffers and report generation/CPU/transport law in all cells. No feedback-free dynamic cell.

### Workload and application meaning

For the first block I recommend a declared **event-plus-background warm CPU image/feature service**, retaining N=40 and the original five-second release window, original mark classes/probabilities, result ratio and work-error law. Each of20 devices has one event-triggered request at independent integer time U{0,...,99}ms and one follow-up/background request at independent U{100,...,4999}ms. This creates one naturally shared event cohort without increasing total work, bytes, users or mean offered load. Marks remain probabilities(1/4,1/2,1/4), input(125000,250000,500000) decimal bytes, result=input/50, estimated work(20,50,80) reference ms and actual multiplier(0.8,1,1.2) with probabilities(1/4,1/2,1/4). Jobs are independent required transforms; there is no DAG or new caching topic.

This exact event frequency/jitter is an **engineering hypothesis**, not an observed deployment trace or a parameter extracted from TMC. Its application meaning is a common externally triggered capture event followed by later requests. The source-grounded parts are shared multi-device service, finite traffic and 1–4Mbit input magnitudes; the event release law is deliberately disclosed as synthetic. It is defensible to freeze it prospectively as a complementary burst-arrival scenario because a shared event is an exogenous reason for concurrence. It is indefensible to tune its width, local speed, edge fractions, byte/work correlation or phase offsets until joint wins. In particular keep local speed0.3 even if local execution wins.

Mean totals remain 11.25MB input and2 reference-work seconds over5s (18Mbit/s and0.4work/s averages), with a large finite initial cohort. Aggregate nominal edge work capacity is0.94work/s at host=1; smooth local capacity is6work/s distributed across20 private devices. That strong local alternative is intentional. Average ratios do not prove multi-server or upload competition; record actual overlap. If the event panel is rejected as insufficiently application-grounded before execution, the conservative fallback is the original uniform-without-replacement release law, frozen once, accepting possible sparse-choice equality. Do not pick between these using target outcomes. My recommendation is the event-plus-background law, not a grid of loads.

The supplied PRAISE body, read at its PDF pp12–13, gives an11-user/11-edge synthetic setting, 1–8Mbit transfers and cycle/rate abstractions. SITOff body p12 gives30-device default and1/2GHz device classes. These ground magnitude/scale only; neither calibrates this workload, CPU work seconds or event frequency. SDTS already coordinates transmission and compute calendars; SITOff and prior V5 primary checks already cover transmission-arrival-induced queueing. The remaining question must concern this fixed cap/causal paid-state/all-job contract, not a claim to invent joint scheduling.

## Check 4 — Same-information discriminative controls

All policy families receive the identical descriptor, grant/ACK/progress, report/counter, gateway-reservation history and public law, and identical legal binding/upload/pause/idle actions. They pay the same physical messages and measured controller delay in operational runs. Model simplification is a policy design choice, not a denied observation. Never replace SEPARATE with FIFO or deny it quota history to create a weak opponent.

|Family|Permitted decision rule for freezing|Attribution question|
|---|---|---|
|Network-only (factor A)|Uses causal radio history and transfer/queue debt; replaces periodic CPU timing with its matched smooth average, still accounting shared CPU backlog and results|Does CPU temporal structure add predictive/action value?|
|CPU-only (factor B)|Uses cap/queue/report history; replaces link temporal state with stable matched per-user service while retaining airtime/wire/result debt|Does link temporal structure add predictive/action value?|
|SEPARATE|Quota/queue-aware own completion association, then full-known-flow marginal radio choice, including idle/resume and the same candidate destinations|Can competent decomposition suffice?|
|JOINT|One newly frozen, bounded mature joint action-conditioned total-flow controller, or standard trained policy under the same interface; no old calendar retuning|Does coordinated association/ingress produce a different useful action?|
|Cheap safeguard|ALL_LOCAL, with the same paid command/report conventions|Is offloading useful at all after costs?|

The four first rows are 4 policy families, not4 original algorithms. A-only/B-only ignore factor dynamics within forecasts while keeping the full observation/action rights; their interpretation is use-of-model-factor ablation. If learning is JOINT later, matched feature/model ablations require comparable training data, starts and compute. A physically changed CPU/network environment is a separate intervention from a policy ignoring its dynamics.

Primary endpoint stays all-required-job usable-result mean flow; no hard deadline/drop or successful-only denominator. Define per-policy environmental interaction `I_pi = J_D(pi)-J_C(pi)-J_B(pi)+J_A(pi)`. For mechanism necessity use separate-versus-joint gap `G_e=J_e(separate)-J_e(joint)` and `I_G=G_D-G_C-G_B+G_A`. These are paired contrasts, not universal positive-sign requirements: load redistribution/local fallback can reverse the sign. A nonzero environment interaction alone does not establish superior joint control. Report A/B ablation gaps, exact-reference gap on the anchor, actual versus declared structural clock if separately budgeted, opportunity counts, source-visible alternative action scores and causal trace chains.

At minimum log every decision's number of unbound jobs, lawful ready uploads, feasible destinations/job, non-equivalent candidate actions and selected action; per-server app/report backlog; upload overlap; queue wait; cap-limited versus idle CPU; all full-result timestamps; invocation applied/pending state and wall/CPU. For small anchor nodes, record all alternative expected total costs. For representative nodes, candidate-score traces are model explanations and must not be promoted to actual counterfactual effects. Any replay with real evaluator dynamics is a separately charged evaluation.

With one paired stream per cell, this initial block is discrimination only; no p-value, population effect or prevalence claim. Exact equality remains valid negative evidence. If no multiple ready candidates and no meaningful contention occur, record opportunity inadequacy for this workload, then leave the broad question INCONCLUSIVE; do not automatically tune another load. If separate equals the causal optimum on small anchors, retain that sufficiency result and continue the authorized learning probe as an amortization/control study with its actual objective, without promising a novel scheduling advantage.

## Check 5 — A genuinely causal finite all-job reference, without the H400 flaw

The V5 flaw is mathematical: if one world of probability p remains unfinished at H, its expectation contribution is at least p*(H-rmax), not H-rmax. A pathwise all-local upper bound B does not exclude it unless p*(H-rmax)>B. With an infinite host-chain support there is no positive minimum world probability and no deterministic drain. An H400 terminal zero, a realized-world oracle, or calling an incomplete lower bound the exact optimum is invalid.

I recommend a deliberately restricted **two-opportunity causal anchor**, separate from representative learning/evaluation. This is an explicitly different finite-control-horizon model, exact only within its stated action contract; it is not the unrestricted A-QN1 optimum. Its purpose is to verify causal conditioning, all-job terminal accounting and whether a joint decision can matter in any admitted small system.

Freeze this mathematical example before source execution:

- Three users, two FCFS edges; one job/user. Slot5ms. A byte unit128B and CPU-work unit5 reference ms. Jobs0/1 release0; job2 releases either0 or2slots with probability1/2. Inputs(1,2,1) byte units, usable results1 byte unit each, known-on-descriptor work(2,1,2) CPU-work units; no hidden work error. All three jobs are required and N=3 is public. Local speed1/2, edge speeds1.
- CPU period4slots, caps(1,2) CPU slots, host1; each edge phase independently0 or2 with probability1/2, cold full initial bucket. Stable CPU uses the matched fractions. Network common hidden phase0 or2, probability1/2; dynamic per-user full-airtime capacity sequence(1,1,3,3) byte units/slot and stable capacity2 units/slot. These16 equally likely latent worlds are the product of release bit, two CPU-phase bits and network-phase bit. Keep inaccessible bits outside observations. A/B/C/D anchor variants change only factor law; irrelevant latent bits can be integrated out rather than counted as new informative observations.
- Positive descriptors/grants/ACKs/results/report sizes are at most one byte unit; control/return/fabric each at least one byte unit/slot; each declared propagation/processing delay at most one slot. Two fixed paid report generation opportunities/edge at0 and4slots, same-worker CPU at most one CPU slot/report. No infinite report source in this small fixture. Buffers fit all three complete inputs/results and wire copies.
- Policy opportunities at slots2 and4, each paying one slot action latency. At slot4 every remaining unbound job **must** be bound; job2's descriptor is guaranteed delivered by then under this separately specified anchor control rule: descriptors have strict priority over other uplink control and payload, one128B descriptor is served per slot at the minimum rate, and propagation is one slot. The initial two descriptors clear by slot2, and the third clears by slot3 whether released at0 or2, so all descriptors arrive by slot4. Other controls retain positive cost and may wait. No unmodeled side channel is used. A controller may WAIT at the first opportunity but cannot postpone beyond the common final binding requirement. Existing binds remain immutable. Upload choices include lawful current payload or idle at each of the two opportunities. From slot5 onward everyone uses the same deterministic causal drain rule: transmit eligible input with smallest remaining input (ID tie), no voluntary idle if eligible; grant/ACK/result/report processing and FCFS CPUs drain normally.

The last binding requirement and fixed continuation are part of every anchor controller's action space; they do not surreptitiously improve the candidate. They shrink the reference's claim: **exact best causal two-opportunity policy with that common continuation**. It can be weaker than an unrestricted policy that continues making choices during drain.

Proof of finite terminal evaluation: there are finitely many jobs, transmissions and four report records; no loss, no zero link capacity and no zero-host interval. Each remaining input receives positive bytes under the common work-conserving drain whenever eligible. Each packet's serialized size, channel rate and propagation bound is finite. A backlogged periodic edge consumes at least Q in each complete period until its finite app/report queue drains; smooth edges/local also have positive rates. Thus an inductive order over the finite descriptor→grant→input→CPU→result dependency chains gives finite completion in each world. A conservative computable bound can serialize all network work/propagations and all worker work: `H <= final_apply + sum_m(ceil(bytes_m/min_rate_m)+prop_m) + sum_j P_j*(1+ceil(total_CPU_j/Q_j)) + sum_u ceil(local_CPU_u/local_rate_u)`, adding declared quantization boundary slack for every finite message/record. Count progress packets from a proved bound on positive payload slots (minimum positive service, finite inputs and only two control opportunities); include every such packet in m. This is a classical finite-work drain argument, not a novel theorem. The exact numeric H and packet-count bound must be independently hand-checked against the final anchor source; this report does not certify an unimplemented numeric horizon. It is also valid to run the deterministic terminal evaluator to completion under an ample resource cap and publish an incomplete reference if the cap is hit; never substitute zero tail.

Complete observation-tree optimization: at a node partition the16 worlds by **identical delivered histories**, not by hidden current state. Pick one common legal action for every world in the node, propagate each world through the paid latency/physics, partition again at the second opportunity, and sum conditional probabilities. Terminal leaf cost includes the entire fixed drain to usable completion for every job. Backward induction over these finite history/action partitions proves optimality within the declared finite-control model: a common action plus optimal subtree minimizes conditional expected cost, and induction ends with exact complete leaf costs. Save all histories, world probability masses, legal-action lists, selected actions and complete leaf costs so another implementation can enumerate/check them. Identical histories must never choose different actions based on the sampled world. Absence of a delivered descriptor at slot2 is legitimate only through the descriptor-delivery law, not an assertion of no device release.

Reference computational ceilings should be frozen at250000 unique history/action nodes, 600 CPU seconds,600 wall seconds,1GiB. An exceeded cap yields INCONCLUSIVE reference, consumed unit and checkpoint. No post-result horizon enlargement or hidden simplification. Return certified bounds where possible: a feasible causal policy with complete drain gives an upper bound; a clairvoyant/relaxed continuation gives a lower bound only after its relaxation is proved. On unexplored frontier nodes retain these brackets; interval overlap is not exactness. No novel approximation/hardness/regret theorem is claimed.

If an unrestricted exact optimum is later requested, the restricted anchor cannot be relabeled. One possible proof route is a fully finite world support with minimum mass pmin and a complete feasible bound B, restricting to deterministic causal policies (sufficient for finite risk-neutral action trees), choosing H so pmin*(H-rmax)>B, then proving all policy/action/observation completeness and finite positive-service terminal treatment. The horizon may be computationally useless. With the V5 infinite host process it is unavailable as stated. Admit that cap rather than asserting an expected-optimum certificate.

## Check 6 — Initial normal-evaluation matrix and reserves

All cells, correctness, exact/analytic implementations, failed launches, replays and repeated seeds count under the new normal-evaluation contract. Do not batch independently evaluated policies/seeds inside one billable unit. This proposed block is at most32 normal units, including four failure/repair slots:

|Purpose|Frozen allocation|Units|
|---|---|---:|
|Correctness/reference crosscheck|Four independently specified fixtures: conservation/result holding; paid stale-report/two-history indistinguishability; saturated smooth/periodic CPU match; per-user integrated stable/dynamic link match|4|
|Small causal anchor reference|One complete-tree reference per A/B/C/D law, or honest cap/failure; every physical validation outside the tree is an additional unit|4|
|Representative factor discrimination|A/B/C/D × {network-only, CPU-only, separate, joint}, one new paired exogenous stream|16|
|Cheap safeguard|A/B/C/D × ALL_LOCAL on the same stream|4|
|Counted failures/one prospectively bounded correction|No uncounted retry; unused allocation stays unused|4|
|Maximum initial block||32|

A tree reference's world enumeration is planning/analytic work, not16 independent physical evaluations disguised as one: its exact accounting category must explicitly permit this analytic call and record all world/node work before launch. If the new contract instead charges every world transition as an evaluation, replace this table with the true larger charge or reduce to a separately approved finite anchor—never silently execute it. Four anchor optimum calls alone do not give all approximate-control gaps; if those extra control evaluations are desired, debit them from the four contingency slots or a later separately admitted block. No free anchor algorithm runs.

At least40/160 normal units remain untouched for independent confirmation. For CPU use, reserve at least6/24 CPU-hours, making initial exploration/training/analysis target allocation at most18 CPU-hours. At600CPU seconds per normal unit, the32-unit initial block is at most5.333 CPU-hours, not a prediction of actual usage; measure actual child CPU/wall/RSS and separately account analytic/training overhead. Preserve at least one quarter of the72h wall envelope for final review/confirmation preparation if feasible; deadlines are not promises of unattended execution. Learning has its separate six-config/18-start/one-million-step ceilings, with failures/partial starts/validation counted and no GPU. Conservatively extend the25% reserve to training as well: initially use at most four configurations,13 starts and750000 steps, leaving at least two configurations,five starts and250000 steps until independent review releases a later block. A normal-evaluation failure never consumes old V5 counters, nor may the old23 remaining units mask V6 overruns.

This initial block cannot establish statistical superiority. A later frozen confirmation must use fresh conditions/seeds and enough independent streams; final resourcing needs a Director-owned combined training/evaluation ledger. Maintain >=40 normal reserve throughout, not merely at final reporting.

## Check 7 — Legitimate learning features, labels and objective

Proceed later with **actual CPU learning**, even if the first method is standard and final TMC novelty is unproved. There was no V5 training and no evidence that RL failed. The scientific probe can ask whether a cheap learned causal policy amortizes the action-conditioned decision problem under this explicit contract. Familiar algorithms are allowed; a neural architecture name is not a contribution by itself. Performance/new-model claims remain contingent on evidence, and the first trained model need not beat every comparator to justify honest learning feasibility measurement.

Legal policy inputs: delivered descriptors and age/size/work estimate, known irrevocable destination, observed grant/ACK state, delivered cumulative upload progress with age, own gateway/fabric reservations, last delivered per-worker usage/throttle/queue/completed-ID snapshots with timestamp/sequence/age, causal usage deltas, previously chosen actions/applied delays, public P/Q/speeds/priors and public clock. A history encoder may summarize these, with identical memory/information allowances for matched controls. Public period length does not make hidden actual phase public. Mask illegal binds/uploads using currently observable facts only. Exclude seed, latent phase/bucket/host, unreleased jobs, actual future rates/releases/work, evaluator remaining-work state and post-episode labels from online input.

Task objective: `J = E[(1/N) sum_i(C_i-r_i)]`. Pathwise complete return is `-(1/N) integral N_live(t) dt`, counting every released job through usable-result receipt. Proof: integrate each indicator1{r_i <= t < C_i}, yielding C_i-r_i, then sum finitely many jobs. This identity needs no independence and is not a new theorem. Undiscounted slot reward is exactly negative live-job count times delta/N only for the declared boundary law; subslot completion needs the corresponding event integral. Reward labels may include jobs whose descriptor has not arrived, but are evaluator-only and released after a completed training episode. An online reward observation would reveal hidden arrivals and change the information contract. No successful-only denominator, dropping reward, discount bias, arbitrary energy scalar or zero terminal tail.

Legal retrospective supervised/auxiliary labels: completed end-to-end flow; realized remaining time from a specified **observation** to usable result; finite-interval service/counter increments after paid report delivery; complete-episode returns and Monte Carlo advantages. Specify snapshot time versus receipt time. Same-worker reports cannot reveal the hidden running job at a past report-production point, and missing reports are endogenous/censored. Labels for remaining CPU occupancy, residual quota or hypothetical route costs need a proved observation/label definition; they cannot be fabricated by reading evaluator truth and then claimed deployable state estimation. Evaluator-state auxiliary targets can be used offline only if explicitly declared privileged training labels, equally available under matched controls, and excluded from inference; they do not validate real-platform observability.

Train/validation/test streams are disjoint by seed and law identifiers, with immutable dataset/checkpoint/optimizer hashes. Training resets, environment steps, episodes, starts, validation calls, checkpoint selection and all normal evaluations must be named in the new ledger. Count actual inference/control transport delay as part of operational flow. A structural equal-delay diagnostic is separate and paid, never a way to call slow inference fast. Do not train on confirmation payloads, choose a checkpoint on the evaluation stream, count thousands of correlated actions as independent episodes, or claim deployable p90 calibration from four deterministic atoms.

## Check 8 — Problem, model, algorithm and contract diagnosis

|Layer|Supported finding|What resolves it next|
|---|---|---|
|Problem|Upload completion can change FCFS arrival and shared cap waiting; generic coupling is prior art. V5 did not establish consequential additional joint action value.|New paired factorial plus complete small causal tree and candidate/opportunity traces. Positive result remains conditional synthetic evidence.|
|Model|V5 caps are maximums; smooth×host is not matched periodic service; paid endogenous reports, whole-slot report occupancy and private local CPU can dominate.|Host1 initial factorial, saturated-capacity fixtures, explicit transient/rounding accounting and same fully costed local challenge. No Linux/deployment claim.|
|Algorithm|Frozen expensive calendar fails practically and is pathwise equal to separate/predictor under fixed5. Approximate shared forecasting may be sufficient or misleading on sparse paths.|Keep V5 frozen. New bounded standard/learned controller with actual training and measured inference; exact-anchor gaps if separately charged. No calendar rescue.|
|Blocking contract|Old per-episode budget/accounting made credible competitive learning impractical; V6 explicitly supplies separate starts/steps/configs and evaluation budget.|Director freezes the new accounting/runner/model contract, reserves and source/config identity. This concrete closure is required before launch; final novelty is not a prerequisite to a bounded learning probe.|

Evidence levels: raw arithmetic and literal equality are DIRECT_RAW; source-family differences and latent-interface restrictions are STATIC_SOURCE; new A/B/C/D law, event workload and all exact-anchor numeric parameters are PROSPECTIVE_SYNTHETIC; causal optimality is only the finite-model backward-induction argument contingent on complete implementation/enumeration; application occurrence, mobile measurement, Linux fidelity, generalization and TMC originality are UNESTABLISHED. Independent review is not independent experimental confirmation.

## Primary evidence and access limits

Directly read during this diagnosis: supplied PRAISE extracted body pp12–13 and SITOff p12 (PARTIAL_FULL_TEXT); frozen source paths baselines/v5_controls.py, baselines/v5_forecast.py, baselines/v5_simple_controls.py, simulator/v5_kernel.py and simulator/v5_workload.py in actual raw snapshot20261204T111450-94d210d7 (STATIC_SOURCE). Existing final A/B primary mappings were read as prior reports, not misrepresented as this agent rereading all seven complete papers. No licensed source text is reproduced here.

Web checks were primary-source PARTIAL_FULL_TEXT:

- [Linux CFS bandwidth](https://docs.kernel.org/scheduler/sched-bwc.html), mechanism/default period and upper quota; [cgroup v2 CPU interface](https://docs.kernel.org/admin-guide/cgroup-v2.html), cpu.max/cpu.stat. These establish maximum allowance, not a lower service guarantee or precise residual/phase reports.
- [CPU-Limits kill Performance, SoCC2025](https://sarthak-chakraborty.github.io/publications/YAAS_SoCC25.pdf), abstract, background pp1–2 and valid-use-case text p7. It challenges indiscriminate CPU limits for latency-sensitive services and mentions selected background use. It does not establish this event-driven MEC deployment; if equal-cost cap removal is available, that is an honest application challenge rather than a policy action to conceal.
- [SDTS author PDF](https://www.zhiqingtang.com/wp-content/uploads/2024/01/TMC2024.pdf), abstract and §III motivation p3: bandwidth/CPU calendar coordination already has direct precedent; no generic-joint novelty claimed.
- [PUMA-Former v1](https://arxiv.org/html/2611.18139v1), §III-A and model overview: public topology, stale resource reports and shared hidden-capacity offloading already exist. It is a preprint and a different execution model; changing geography alone is no distinction.

The supplied parameters and temporal burst law remain synthetic. No favorable V6 result exists, no old negative result has been removed, and no final method/novelty claim is approved by this report.
