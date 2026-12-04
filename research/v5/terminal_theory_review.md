# Independent E1 terminal-theory review

PRIVATE — independent paper derivation, 2026-12-04. Reviewed claim: exactness of the proposed H=400 ms causal expected-flow reference. Decision: **REVISE terminal certificate / INCONCLUSIVE exact reference. No E1 run, solver implementation, optimum claim, or execution is approved.** This review does not delay a separately approved bounded P1/E2 mature-controller study. C1/C2 passing deterministic physical checks cannot establish this stochastic terminal theorem.

## Authority, evidence and independence

Read project AGENTS.md and STATE.json, then the normative model contract and Designer public preregistration, E1 configuration and parameter ledger before independent analysis. The public manifest was subsequently checked for source identity. No peer review or other current analysis was read. No sealed_confirmation, reserved_confirmation or sealed_exploration payload was opened. No target, model, solver, probe, training, import, compile, test, server, package operation or public push occurred. Shell calls only read named public source files and compute their hashes; this report is the sole written artifact. No measured-zero CPU assertion: read/editor/tool/provider analysis costs are unmetered.

Evidence read:

|Artifact|SHA256 at review receipt|
|---|---|
|AGENTS.md|46429ffea48800ed8fff4cd3a25f82189397ffa1bee05d30863c56cb60f44b6f|
|STATE.json|c6267ad061785c2b1fa986cec1671677d18c80f15d242bfe88cfce5f04b499e6|
|research/v5/model_contract.md|3e5857aebb934ae67fe9aab3eebabc2a5fabb431ad840b81a2b67f5b13ecdc9e|
|research/v5/designer_public/preregistration.md|46322fc5fd2791941ae8cf8c66784713a4f86edba7d8c0a00f1e280f240bcce9|
|research/v5/designer_public/stage_config_proposals/e1_conditions.json|dec318bcec05010414bd0ec87b86f55f9366928e96ac231168819c8439fc3fd3|
|research/v5/designer_public/parameter_sources.md|4acb3d4fc57b891a8e9b5d1d6386ca86e96bcc3b54fcded1e348ddd3b1435f02|
|research/v5/designer_public/public_manifest.json|e4e8630127ca8ed9b3e3fd8ab03c9cb31044c6d245e577b7514b76d3f60e75bd|

STATE is mutable Director metadata. The E1 law, model and preregistration hashes identify the reviewed proposal, not an executable source/config approval. Relevant normative clauses are model §§2–9 (objective, report/command physics, causal actions, timing, latent law and exactness); Designer sections “E1 correctness, exactness and interpretation gate” and “Small causal exact anchors.” No external factual result is needed for the mathematical finding below.

## Check 1 — quantifiers and the invalid expected-cost implication

Use summed flow S(pi,w)=sum_i(C_i-r_i) in job-ms; J=E[S]/3. Scaling all bounds by 1/3 leaves every comparison unchanged. Let A_H(pi,w) mean at least one required job is unfinished at H. Because r_i<=25 ms and holding costs are nonnegative,

    A_H(pi,w) => S_H(pi,w) >= H-25,

where S_H is the all-job restricted holding integral through H. S_H<=S including an infinite S. This is a valid pathwise statement.

A feasible fallback with S(local,w)<=U<375 for every world proves that, **on that same world**, any policy unfinished at 400 has larger cost than that fallback. It does not prove that every causal policy having even one such world has E[S]>U. Integrating the actual implication gives only

    E[S(pi,W)] >= Pr(A_H(pi,W)) * (H-25).

The missing event probability cannot be replaced by one. “For every world, the fallback has a bound” and “there exists a world on which a policy misses H” do not imply a comparison of their unconditional expectations.

A generic decision-tree example is common-branch cost100 with probability0.99 and rare-branch cost400 with probability0.01: its expected cost103 is below a fallback bound180 even though the rare cost exceeds375. With uniform 256-atom support the analogous arithmetic is (255*100+400)/256=101.171875<180. These are **logical examples, not physically constructed E1 policies, simulator results, or evidence that the actual E1 optimum misses400**. They establish that the proposed premises alone do not entail its conclusion. A real E1 proof needs extra properties of its physically feasible causal decisions; none follows merely from the displayed holding bound.

An observation cannot retroactively choose all-local only on the bad hidden world. At a common observation history, a controller must choose the same action across indistinguishable worlds. Local fallback is unavailable for an already edge-bound job; binding is irrevocable. Replacing a bad suffix at H does not erase past holding, undo an upload/assignment, reorder FCFS service or create a legal migration. A worldwise domination proof therefore needs a single feasible causal replacement with the requisite information and action rights, not a separately selected policy per realized world.

## Check 2 — hand-derived feasible all-local upper bound

A conservative bound U=180 job-ms is available without learning any hidden phase or future release/mark. It holds in both E1-CAP and E1-SMOOTH because no app uses an edge.

Use the public 5 ms grid and fixed 5 ms controller cost. Send local bindings for user0, user1, user2 from snapshots at t=10,20,30 ms respectively; other invocations return no new bindings and keep payload service idle. These snapshot times fit consecutive or alternate public invocation opportunities under either interpretation of starting again at the previous finishing boundary. Actions take effect at15,25,35 ms. Do not bind a job until its descriptor has arrived; the fixed law guarantees the necessary descriptor is present at the named snapshot.

* Uplink minimum10 Mbit/s supplies6250 B per5 ms slot, in every hidden radio phase. A descriptor is128 B. At t=0 only job0 is released; its descriptor completes by5 ms. The two other release supports are {10,15} and {20,25}, so their descriptors complete by20 and30 ms respectively. All radio propagation is0. Initial local telemetry occupies CPU[0,5) and sends only after5; no descriptor in this schedule is delayed beyond its release slot by that telemetry. Even a deliberately loose224 B/report bound (128+8 times twelve ID occurrences across the entire three-job system) gives672 B for three simultaneous local reports, well below6250 B. Command-receipt and delivery ACKs add32 B each, not a payload. These small batches fit the same control slot. There is no payload or payload-progress feedback under this policy.
* Three initial local report records finish by5 ms. Their CPU cost is0.1 ms but they occupy an entire5 ms FCFS slot; this occupancy is included. Their later serialization is paid. Edge reports use reverse fabric and do not enter mobile downlink or block local commands.
* The only downlink messages before local completion are the64 B assignment commands. At100 Mbit/s each fits one5 ms slot, and commands in this construction are spaced10 ms apart. Thus device command receipt is by20,30,40 ms respectively, after the fixed controller delay and paid downlink serialization. Local app readiness occurs at receipt; local execution does not need a command-receipt ACK to return to the gateway first. That ACK is still generated and charged. The known-ACK prerequisite applies to an edge payload, of which there is none.
* Each user has exactly one app job; w<=20 ms reference work and local speed0.5 imply at most40 ms CPU occupancy. Host=1, no local cap. No local periodic report can be ahead of an app at its start: the t=0 report is finished; the next is generated40 ms. Apps0/1 already started by20/30; app2's command arrives at40, and application wins the declared equal-boundary FCFS tie over telemetry. A running app cannot be preempted by telemetry. Reports behind the app do not delay its usable local result.

Consequently C0<=60, C1<=70, C2<=80 ms, so, using r0=0, r1>=10, r2>=20,

    S(local,w) <= 60 + (70-10) + (80-20) = 180 job-ms.

The mean fallback bound is60 ms/job. Actual smaller marks/later releases can make the bound loose;180 is not a reported or exact fallback expectation. Device input capacities are nonbinding for one<=50000 B input per user; no gateway/edge input reservation or wire input/result is used. Local result becomes usable on CPU completion and does not traverse a fabricated return path. Delivery ACKs and reports may remain after usability; termination need not drain telemetry. This is a legal causal path construction under the paper contract, not a validation of an implementation or a claim about the optimal policy.

## Check 3 — actual support and the probability-weighted sufficient theorem

The public E1 JSON specifies: two phase values per edge, global radio phase in {0,10}, one fixed release and two binary release supports, and three independent binary job classes. Work equals its estimate after descriptor delivery; bucket initially Q; both local and edge host=1; other delays are fixed. The rate pattern is periodic given that single global phase, not an independent bit per user or slot. Thus **if** the eight binary latent draws are jointly independent, the product support has

    2^2 edge phases * 2 global radio phase * 2^2 releases * 2^3 marks = 256

labeled worlds, each probability1/256. The smooth condition may have observationally redundant phase labels; retaining them gives a conservative atomic lower bound, not an extra uncertainty source.

The evidence does not completely freeze that joint factorization: JSON explicitly says independent_each_job for marks; model §4 explicitly makes edge phase draws independent across replicas; the E1 release marginals and global-radio marginal are given, but their cross-family independence is not explicitly stated in the E1 artifact. The parameter ledger's main-law independent release construction is for E2 and cannot silently resolve E1. A paired seed is not a joint probability law. Therefore256 equiprobable worlds and p_min=1/256 are a **conditional calculation**, not certified actual E1 probabilities. A public prospective clarification must specify the full factorization/coupling and exact positive world masses. Correlation could remove worlds or produce arbitrarily small positive atoms consistent with the displayed marginals.

A valid conservative theorem is available under stronger premises. Assume (a) finitely many exogenous worlds with minimum positive prior mass p_min>0, (b) deterministic causal policies, deterministic transitions conditional on world/action, finite actions per decision and the fixed timing law, (c) every released job is required, all holding costs are nonnegative, no other unmodeled randomness, (d) a single feasible causal policy satisfies S<=U on every world, and (e) all releases<=R. Then a deterministic policy unfinished at H on any positive-mass world has

    E[S] >= p_min * (H-R).

Hence **p_min*(H-R)>U** suffices to exclude every such deterministic policy from optimality. This is deliberately strong. It compares total initial expected costs; it is not a condition obtained by comparing an individual world's cost with U.

At H=400, even the conditional p_min=1/256 gives only375/256=1.46484375 job-ms, far below U=180. If that factorization were explicitly frozen, this particular crude theorem would require H>25+256*180=46105 ms; on the5 ms grid46110 ms suffices. This is an algebraic sufficient horizon, **not a recommendation to implement it, not an allocation, and not evidence that its belief tree fits250000 states/600s/1GiB**. No claim is made that400 is intrinsically invalid; it remains unproved by the proposed certificate. A tighter structural/conditional proof could establish a much shorter horizon.

The finite-horizon restriction must allow all original actions before H, require completion on every positive-mass world by H, and use the genuine cumulative cost, rather than zeroing unfinished terminal costs. With those premises and finite branching, the safe finite tree contains the fallback; minimizing over it yields an attained deterministic optimum. Extending a completed policy after H costs nothing in flow. This establishes equality to the unrestricted optimum only after excluding all unsafe deterministic policies as above; state merging, observation conditioning and action enumeration still need separate correctness proofs.

## Check 4 — randomized policies and conditional belief arguments

For an unrestricted randomized policy the bad event need not have probability at least p_min: private action randomization can choose a delaying branch with arbitrarily small probability even in a single world. Consequently the statement “every randomized policy unfinished with positive probability has E[S]>U” is not established by the p_min theorem. Deterministic policy and latent world quantifiers must be stated explicitly.

For optimization only, randomization can be removed under the ordinary additional conditions here: independent private random bits, unrestricted causal history policies with perfect recall, expectation as the sole objective, and no constraint requiring randomized actions. Fixing the entire random seed gives a deterministic causal policy; the randomized policy's expected cost is an average of their expected costs (nonnegative costs permit the interchange). It cannot beat the best deterministic policy. If these conditions are frozen and the deterministic exclusion proof holds, a deterministic optimum is also optimal among randomized policies. This does not justify the stronger false statement about every randomized policy with a nonzero tail, nor policies allowed correlated access to the hidden world through their random bits.

At a reachable history h, a local replacement comparison must condition both alternatives on the **same** posterior and shared sunk history. If completion after H would occur for posterior mass q, the initial integrated bound is not H-R but a probability-weighted one. For a continuation proof at time t one may instead use a valid conditional residual lower bound, e.g. q*(H-t) for a job known to be live throughout[t,H), and compare it with a feasible conditional residual upper bound. Which jobs are live/known, the compatible hidden states, bound destinations and FCFS queues matter. Already accumulated costs cancel when comparing continuations at the same h; they cannot be used as free savings. Exact completion information is not generally available online just because the evaluator knows it. Even if deterministic equal-prior conditioning yields posterior atoms1/m, a local fallback still must be feasible for all compatible states and respect irrevocable bindings. An initial all-local policy is not automatically such a residual fallback.

## Check 5 — cheaper honest evidence and stage disposition

The cheapest repair is to correct the certificate text and freeze the E1 joint prior; do not implement an exact solver on an invalid terminal premise. If a tighter finite proof is unavailable, keep the exact-reference status INCONCLUSIVE. No practical exact solver is proposed or approved by this report.

Prospectively reviewable alternatives are: a feasible complete causal policy as an expected-cost upper bound; a nonnegative holding lower bound; a deliberately optimistic relaxation such as free descriptor/command/network delays plus unlimited parallel fastest CPU (clearly nondeployable) as a valid lower bound; or a finite-depth causal tree with lower/upper terminal bounds. A feasible continuation for an upper terminal bound must handle all compatible bound/unbound states, reports and legal commands, rather than reset to all-local. Such bounds may be weak; publish the gap. A finite-horizon controller with a declared feasible continuation is an honest non-exact reference. A clairvoyant realized-path reference must be labeled an offline lower bound and separately reviewed/charged if evaluated. Computing expectations over all worlds is an analytic evaluation requiring the stipulated accounting review, not a hidden set of free physical evaluations. Do not compare an expected bound with another controller's single trace as if they were the same endpoint.

Six-field disposition:

1. **Covered claim:** proposed400 ms horizon proves the unrestricted causal expected-mean optimum. It does not follow from the stated certificate.
2. **Remaining space:** a tighter E1-specific causal domination, conditional continuation bound, or valid terminal-value certificate could establish400; none is disproved here.
3. **Defect:** pathwise lower bound was promoted to an unconditional expected-policy exclusion without event mass; joint-prior factorization and randomized-policy quantifiers also require precision.
4. **Resolving evidence:** explicit joint support/masses, policy class, legal complete fallback/continuations, probability-weighted terminal proof and independently reviewed state/action/observation completeness.
5. **Cheapest validation:** static prospective law/certificate correction or honest bounded non-exact reference, before any approved target. No practical solver or larger-horizon run is required to preserve the broader study.
6. **Current-stage decision:** REVISE terminal argument; INCONCLUSIVE E1 exactness; no execution/implementation/optimality approval. Separately gated bounded P1/E2 study may proceed without waiting for an exactness claim, provided its preregistration and reference labels are prospectively corrected and its own physics/baseline/accounting gates pass. C1/C2 support only their tested deterministic physics.

Sealed as the independent first report. Subsequent author clarifications should be append-only and reviewed independently; they do not retroactively make the original implication valid.

Post-derivation coordination receipt: Director reports that a Designer amendment has already withdrawn the400 ms sufficiency claim, leaving exact BLOCKED/unspent and retaining the old public proposal as obsolete history. That amendment was not opened or used in this independent derivation. The correction above is useful negative knowledge and a reference-validity safeguard; it is not presented as a TMC theory contribution.
