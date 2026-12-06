# Application references and physical bounds — independent proposal

Author: Benchmark/Oracle scientist, 2026-12-06. DESIGN ONLY; no target execution, imports, tests, performance outputs, sealed conditions, or confirmation payloads were used. This report does not approve its own design or change root gates. Read scope: AGENTS V7 tail; MODEL_V7.md; ORACLE.md; HEADROOM_ANALYSIS.md; prospective application contract; application generator/target, joint guard, public API, mature policy source, and relevant inherited CPU/network lifecycle source. No literature novelty conclusion is drawn.

## Concrete minimum for the 200-job benchmark

The minimal same-information feasible reference is the already specified, frozen `ALL_LOCAL/M0_COMMON` actor under `V7JointStepper`, together with the existing `AVG_EFT/M1_REMAINING_AIRTIME` challenge. Both use delivered descriptors, common paid control and the same invocation-time legality guard. Neither needs an oracle implementation, search branches, or training. The other five panel members test different mature approximations; keep their failures. Do not add a speculative search mechanism merely to obtain a reference.

ALL_LOCAL is a feasible policy, not an a priori draining guarantee: its actual episode must finish or remain explicitly censored. AVG_EFT uses public estimates and stale reports; it is not an exact causal optimizer. Full-batch binding is a restriction of these policies, not a restriction of legal M1. The public API permits an ordered subset, including empty, and explicit upload pause. An exact reference that omits these choices cannot be called the full-action optimum.

Freeze a named causal reference before using its comparison; report every paired result. A post-hoc minimum of the seven observed costs in each world is an **offline portfolio envelope**. It is not a single deployable causal reference. In particular, `E[min_p J_p(world)]` is generally smaller than `min_p E[J_p(world)]`; it need not upper-bound the optimal causal expected cost. Each independently fixed causal policy does upper-bound that optimum in expectation. On a single realized world its realized cost upper-bounds the full-information offline optimum, not necessarily the realized cost of the optimal-in-expectation causal policy. Two development worlds do not estimate the optimum of a stochastic control problem.

Do not call the inherited deterministic three-job value 27 an application optimum. That certificate uses another workload, timing fixture and publicly matched information. It certifies only that fixture. The older 37 is a restricted-class certificate.

## Physical optimistic bound for the actual application law

Use the actual normative job demand `w_i = Fraction(str(config actual_work_ms))`; the exact batch fractions are provenance. Do not silently replace the configured decimal float by another rational or an integer. The measured work values before configuration conversion are MobileNet 944289362/50000000, 1014840637/50000000 and 1072433514/50000000 reference-host CPU ms; Gray is 1181673758/1000000000. Estimated and actual demand coincide in this proposed law, but a bound evaluator must not create a new actor input by reading physical state.

Let `b_i,o_i` be input/output bytes, `R_i=5000` for even users and `7500` for odd users, `D=12500`, and `F=125000`, all in bytes/ms. The largest radio factor is 1, host availability is 1, local speed is .25, and edge speeds are .625, 1, 1.5 reference-work/ms. Define

```
L_local(i) = w_i / .25
L_edge(i,e) = b_i/R_i + b_i/F + w_i/s_e + o_i/F + o_i/D
ell_i = min(L_local(i), min_e L_edge(i,e))
LB_phys = sum_i ell_i / N
```

The path is upload, forward input, edge compute, reverse result, downlink result. Source `_serve_network`, `_deliver` and `_finish_cpu` implement these serial dependencies; local compute makes the result usable directly. Each required stage takes at least its demand divided by its maximum instantaneous rate. Ignore all nonnegative descriptor, command, ACK, feedback, propagation, FCFS, report CPU, quota, competition, fixed control and slot-rounding costs. This only enlarges feasible service and decreases flow. Thus, for every fully drained legal realization and policy, `LB_phys <= J`. Taking expectation preserves the inequality. This bound is evaluator-only and remains valid even for an omniscient controller.

Using peak speed for a capped edge is essential. `s_e * Q/P` is not a maximum instantaneous speed; using it here can make a false lower bound. Full initial buckets and phase-dependent resets can supply bursts. No cap-average or guaranteed initial service window is assumed. The bound is intentionally weak under shared-radio and edge contention; weakness is not an error or a learner opportunity certificate.

For orientation, these are arithmetic relaxations, **not simulator outcomes**. Entries use the exact measured fractions, rounded only for display. The implementation must use the configured normative values. Remote minima use edge speed 1.5; local column is compute alone.

| Mark | Local ms | Remote minimum, 5000 B/ms user | Remote minimum, 7500 B/ms user |
|---|---:|---:|---:|
| MobileNet smooth | 75.543149 | 15.737837 | 14.841903 |
| MobileNet mixed | 81.187251 | 39.492376 | 31.284310 |
| MobileNet noise | 85.794681 | 63.107210 | 47.576410 |
| Gray RGB640×480 | 4.726695 | 219.514183 | 158.074183 |

For Gray, the local branch wins this per-job relaxation for every mark/user. This explains a plausible negative control: output is 307200 bytes, not input/3 or 4000 bytes. It does **not** prove global ALL_LOCAL optimality: actual local queues, paid command timing and reports remain. For MobileNet, the relaxation leaves potential room but proves neither attainable causal gain nor originality. Do not tune resource scales from these gaps.

At a censored horizon T, a valid completed-workload lower bound can retain completed flow exactly and give every unfinished required job `max(ell_i, max(0,T-r_i))`; sum and divide by all N. If a job is unreleased, its relaxed contribution is ell_i, not zero. This uses evaluator releases and demands solely for a labeled bound. Do not report this number as a completed mean or a feasible upper bound. A feasible incumbent supplies an upper bound only after full drain.

No physical branch is necessary to evaluate this formula from an already recorded private configuration. Record its arithmetic compute cost and formula/version/config identity. Do not turn an algebraic pass into fictitious target or CF execution, and do not waive charges for any physical continuation used to validate it.

## Small certificate scope and excluded enumeration

An exact causal medium solution is not presently implemented or justified. A 200-job partial-observation action tree contains binding/deferral, upload/pause, stochastic observations and paid control; <=200 CF cannot establish closure by assertion. No MILP optimum, POMDP optimum, or finite-horizon drain guarantee is invented here. The existing independently reviewed deterministic complete-M1 value 27 is the available exact certificate, with its original fixture scope only. The following **three-job fixture** explains what a new restricted certificate would mean, but its enumeration is EXCLUDED from this round: independent from-start rollouts would cost 144 ordinary plus 144 CF under inherited conservative accounting. It is not a proposal to spend those units or a new scale accepted by the production application generator.

Create a distinct tiny-fixture law/version and explicit fixture adapter. The current application generator and validator correctly reject dimensions other than 20×10; do not weaken them or relabel a tiny fixture as that law. Preserve physical rates .25/.625/1/1.5, idealcap50/100, host1, 1ms physics, 10ms decisions, fixed4+1, protocol, guard and finite buffers. Use three distinct users, release all at zero; MobileNet uses its three paired marks once each, Gray uses three copies of its measured pair. Freeze user identities, release order, horizon and all law fields before execution.

For a finite-support certificate, replace the full Markov process explicitly with two equally likely hidden phase worlds (all edge phases zero versus 50), constant radio factor 1, with otherwise identical initial state. The public law declares this distribution but not the realized phase. This is deliberately a tiny different stochastic law, not a sample-size reduction that validates the production Markov law. Do not reveal a world label through config hash, seed, actor closure, mask, or extra observation. A reviewed finite horizon must cover every enumerated member; otherwise retain its censoring and do not issue an optimum certificate.

Define a finite class F as follows. Before all three descriptors have been delivered, issue the legal empty binding subset. At the first invocation with all three delivered, bind all in required public order to a fixed placement vector d. Thereafter make no location decisions and choose the publicly estimated remaining-airtime SRPT upload action on every invocation, including the same stale public mask and late validation. New bindings are never uploaded in the same batch. No search runs inside the actor. Every fixed vector is a causal policy; the common initial descriptor gate is a real policy restriction.

Enumerate all 4^3=64 MobileNet vectors. For Gray, enumerate only {local,edge3}^3=8 vectors and explicitly name the route restriction. For each vector, run both hidden worlds to full drain and compute `V(d)=(J(d,0)+J(d,50))/2` exactly. Deterministic tie-break is lexicographic vector order. A complete enumeration gives `min_d V(d)` exactly **within F**. The chosen vector is extracted once using the public distribution, then frozen and deployed without the hidden world. It is a valid same-information feasible reference for this tiny law and an upper bound on its unrestricted causal optimum in expectation; it is not a lower bound on that optimum. Every member must be fully evaluated or safely pruned with a proved expected-cost lower bound; an incomplete enumeration gives only a feasible incumbent, not an exact restricted optimum.

This class deliberately does not adapt placements to delayed evidence, optimize upload sequencing, defer individual bindings, or pause strategically. The arbitrary-world minimum vector chosen separately after inspecting a realization is a different offline restricted oracle, and must never replace the shared expected-cost minimizer. The relationship for the same tiny law is

```
E[LB_phys] <= E[J*_full-information] <= J*_causal <= min_(d in F) E[J_d].
```

The middle two optima are conceptual values, not computed results. Enumerating F does not compute either. This hypothetical certificate is not needed for the initial mature panel. Full environment clone/restore is not implemented/READY. A genuine common-parent snapshot with independently audited branch continuations could change ordinary-versus-CF accounting only after clone correctness and counterfactual-source review. Fresh kernels or shared config/seed/prefix descriptions are not snapshot branches and do not remove ordinary charges. Do not spend this round rebuilding the historically explored restricted waiting class. A 200-job causal optimum claim remains unavailable with or without this restricted certificate.

## Bounded additional correctness/reference allocation

All entries are proposals after the two cost probes and exact source/config/runner review; no execution permission is implied. The existing 28-call mature panel and two cost probes are separate and must not be silently reused as uncharged physical runs.

| Purpose | Ordinary maximum | CF maximum | Required conclusion |
|---|---:|---:|---|
| Optional three-job fixture runs: existing ALL_LOCAL and AVG_EFT/M1 in each of two hidden worlds, for each app; no vector enumeration or winner extraction | 8 | 8 | Bound <= each complete trajectory; same-information feasible costs; correctly labeled finite-support fixture |
| Four optional targeted physical runs: matched public-prefix hidden-world pair and switch/pause/resume pair | 4 | 4 | Identical pre-feedback actions; legal late validation; retained bytes/work and correct result-flow integral |
| Hard total for this proposal, conservatively dual charged | **12** | **12** | No automatic spending; no new exact optimum claimed |

Independent complete from-start counterfactual fixture runs are charged one ordinary AND one CF each, consistently with the historical 162 reference branches. The table conservatively reserves both categories for every extra run, including targeted comparisons. A true shared-state branch would require its own reviewed accounting contract and clone evidence; neither exists now. Failed/time-limited attempts consume their reserved categories, with no automatic replacement above the cap. No rollout tree, horizon search, fixed-vector enumeration or expanded hidden-support sweep is proposed for execution. Putting runs in one script does not reduce charges.

The two hidden worlds must have an actually identical delivered public prefix; report the first distinguishing observation/event. Compare canonical complete public histories and actions, not only scalar feature vectors. Existing frozen public actors must return the same actions on identical histories. This validates nonanticipativity of the assessed actors, not arbitrary future optimizers. Switch/pause/resume runs must include actual positive payload before and after the pause, eligible competition, delayed command/ACK and late physical validation; a proposed action count alone is insufficient. Preserve exact bytes, work and event timestamps. Reuse existing independently certified tests where source/contract identities truly match; do not rerun a redundant test merely to fill the allocation.

The preferred minimum is the existing two causal references plus algebraic bounds on the 28 panel records, with zero additional physical references. The 12/12 matrix is an optional correctness package only where specific open defects warrant it, not an automatic requirement or search budget. Under the supplied accounting snapshot 203/600 ordinary and 162/5000 CF, adding the two probes, 28 panel and the entire optional package gives 245 ordinary and 174 CF before any concurrent charges, leaving the 150 ordinary reserve intact. Root must reconcile live counters before reserving anything; this arithmetic is not an authority to launch.

## What the seven-policy panel can establish for BENCHMARK-READY

After cost/correctness gates, the 28 paired development episodes can demonstrate that the application adapter drains at target scale under multiple legal public policies, that costs and all-job flow are accounted for, whether routes and actual uploads differ, whether two eligible competing payloads ever receive different physical service, and whether mature choices produce discriminable outcomes at rho .6 in these four app/world combinations. Compare M0_COMMON and M1_REMAINING_AIRTIME with matched location algorithms, while recognizing that different uploads can change later reports and hence subsequent location decisions. Whole worlds, not 200 tasks, are replicates. Record no-competition, all-local dominance, ties, failures and censoring.

The panel cannot establish the unrestricted causal optimum, closeness to it from a loose lower bound, independent confirmation, real-device benefit, learned-method necessity, originality, general load robustness, or ACTUAL_CLOCK net gain. “Seven mature policies” means four location families with three paired upload variants, not seven independent research algorithms. A gap to physical LB is only an upper limit on potentially reducible cost, not evidence a causal method can recover it. A very small valid bound gap can limit attainable gain on the assessed world; a large gap may be mostly relaxation looseness.

Independent reviewers can grant a **scoped** BENCHMARK-READY for this E2 application law if exact adapter/guard/correctness and resource evidence pass, the frozen mature references are interpretable and feasible (or failures are properly resolved), bounds have their proved scope, and outcomes expose a meaningful controlled comparison or a well-supported negative control. A positive effect is useful evidence, not a universal numerical threshold. No exact medium causal solver, novelty theorem, full paper baseline suite, or submission-grade deployment claim is required just to make the benchmark reviewable. If all policies choose local or produce identical actions, retain that finding and inspect public causal costs/feasible alternatives; do not award readiness for a claimed upload-order study solely because non-None masks occurred. Review may narrow readiness to location/resource or negative-control diagnostics and leave upload-order headroom INCONCLUSIVE. Formal route search/training requires the separate gates; this author makes no READY decision.

## Completed read-only arithmetic on the two application cost configurations

Subsequent authorized analysis read only `results/v7/raw/V7_APP_COST_MOBILENET_1/target/physical_config_recipe.json` and the corresponding Gray recipe. It did not import an environment, instantiate a kernel, generate a radio stream, read confirmation, or perform a physical rollout. Output: `results/v7/processed/application_physical_bounds.json`, with source-file SHA256, exact rational sums, per-job bounds, mark/user-rate groups and explicit timing assumptions. The two source configurations each contain 200 jobs. This is arithmetic on saved configurations, not a new measured performance result or an exploitable-gap claim.

| Saved application configuration | Mean physical optimistic LB ms | Mean stronger protocol/grid LB ms | Mean local-only protocol/grid LB ms |
|---|---:|---:|---:|
| MobileNet | 37.67923503553333 | 66.22 | 95.39 |
| Gray | 4.726695032 | 18.455 | 18.455 |

For MobileNet, every job minimizes both relaxations through edge3; for Gray every job minimizes them locally. These minimizers are routes in an independent-per-job relaxation, not a feasible joint placement/schedule or a recommendation to send every MobileNet job to edge3. The saved mark counts differ from their public uniform law: smooth 58, mixed 63, noise 79. Bounds use those actual 200 jobs, not a newly sampled workload or an assumed exact one-third mark count. Both applications have 100 jobs for each peak user uplink rate. Earlier per-mark physical route values remain the arithmetic listed above; detailed grouped timing means additionally depend on actual release residues modulo 10 and are preserved in JSON.

### Stronger earliest-causal protocol bound

The read source and saved configuration establish the following conditions: 1ms boundary physics; all releases on integer boundaries; descriptor128B and command-ACK32B each need at least one uplink slot even at peak; grant64B needs at least one downlink slot; radio and fabric propagation each equal1ms; public invocations occur only at multiples of10; fixed first/late control stages cost4+1ms; invocation-time public masks prohibit uploading an unacknowledged new binding; input completely precedes forward serialization and CPU; result completely precedes reverse and then downlink serialization. CPU/network finalization and event delivery occur before the invocation at a boundary. No earlier speculative binding or upload is legal. `_release`, `_boundary`, `_deliver`, `_serve_cpu`, `_serve_network`, `_invoke` and the public guard supply these dependencies. Ignoring all other traffic, reports, queues, unavailable quota and control contention is optimistic.

For release r and `B=10*ceil((r+2)/10)`, descriptor delivery cannot occur before r+2. Consequently first binding invocation is at least B, commitment B+5, and command delivery B+7. Local CPU cannot finish before

```
C_local_LB = B + 7 + ceil(w/.25)
F_local_LB = C_local_LB - r.
```

For remote execution, command receipt cannot produce its delivered uplink ACK before B+9. A fresh public upload choice therefore requires invocation at least `10*ceil((B+9)/10)=B+10`, then paid commitment at B+15. Holding a prior upload selection cannot bypass the new job's prior public ineligibility. Hence for each edge e,

```
C_edge_LB = B + 15
          + ceil(b/R)       + 1   # payload and radio propagation
          + ceil(b/125000)  + 1   # forward input and fabric propagation
          + ceil(w/s_e)          # CPU, with quota ignored
          + ceil(o/125000)  + 1   # reverse result and fabric propagation
          + ceil(o/12500)   + 1   # downlink result and radio propagation
F_edge_LB = C_edge_LB - r
ell_protocol = min(F_local_LB, min_e F_edge_LB).
```

Each serial stage consumes full boundary slots with no cross-stage overlap. Ceilings therefore apply stage by stage, not once after summing continuous durations. Every ignored delay is nonnegative, and every legal delay in binding/ACK/upload can only move these earliest times later, so averaging ell_protocol gives a valid stronger per-job lower bound under these conditions. It inherits the same causal-time logic as the earlier matched 25/27/29 certificate, but uses the application jobs' own releases and demands and does not inherit that fixture's optimality. No hidden quota/phase/radio realization was used. These formulas must be revised if invocation grid, fixed cost, mask, propagation, streaming or slot-finalization semantics change.

The analysis process measured 25,871,000ns (0.025871s) with `time.process_time_ns`, from after standard-library imports through reading/validating the two recipes and building all Fraction-based report data. This excludes interpreter/import startup, final JSON serialization/write, prior source inspection, later inspection/report editing, shell/tool/provider CPU. It is a measured partial read-only analysis CPU interval, not whole-session consumption and not zero target CPU by measurement. JSON records this scope and `target_cpu_seconds: null`; no physical target ran in this work.
