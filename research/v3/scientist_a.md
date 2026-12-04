# Independent Scientist A — structural V3 first design

2026-12-04. **PRIVATE. First independently sealed design; no execution authorization or self-approval.**

I propose **one bounded analytical reduction hypothesis**, A1 below, rather than manufacture a second priority rule. Its credible result is an exact, information-preserving reduction of the existing causal decision problem, not a new completion objective or an improvement over the exact reference. It is a mature abstraction adaptation with uncertain paper value. If reviewers classify this as reference engineering rather than a substantive method, record **NO new method** from this scientist. No second proposal is reserved as an automatic repair.

## Independence, sources, and exclusions

Read `outputs/Offloading_TMC_Research/AGENTS.md`, `SCIENTIFIC_ADMISSION.md` (the V3 admission file in this checkout), `PROBLEM_DEFINITION.md`, `NOVELTY_MATRIX.md`, frozen `prototypes/recovery_b_rev2.py`, existing C1–C4 raw JSON and `work/v3/baseline_prereg.md`. No ancestor AGENTS files existed at the checked workspace ancestry. Parsed the existing C1–C4 JSON as data; no target import, transition invocation, physics, tests, experiment, server action, common-state write or source modification occurred. A first data-read command used unavailable `python`, then `python3` read JSON successfully; this was not a model run. Only this assigned report is written. Analysis/tool overhead is unmetered, not measured zero experimental CPU.

I did not read Scientists B/C designs, any new baseline outcomes, any sealed-confirmation artifact or any holdout condition. The four-holdout seal communicated before this design is `e7fc09282ed42f7c2d2365078013de39a02d7b0221af6192672d99a969d66d75`; 16 units remain reserved for those independent checks. C1–C4 are explicitly seen development evidence. Source D0 remains SHA256 `d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee`. Original rollout revision 2/2 remains frozen, with no tail/depth/weight/solver repair. Inherit 140 charged units, 200 maximum and original deadline 2026-12-06T13:07:16Z; no budget reset. Director alone reconciles actual subsequent charges.

Independent novelty reading below used publisher/author-hosted primary papers, not peer V3 designs. The project novelty matrix was supplied as authorized background, not treated as my fresh full-text access. Root and fresh reviewers must evaluate diversity and approve or reject A1; this author cannot.

## Structural triage before proposing A1

CAL and QECT already implement ordinary calendar-aware completion estimation and expected-sum list switching with causal beliefs. “Send a successor before an outage,” “align communication to CPU intervals,” “choose shortest expected completion,” and “switch the best fixed list” are therefore **baseline mechanisms**, not additional proposals here. Searching a larger list family, adding an adjacent exchange to QECT, or increasing rollout search does not become a new hypothesis just because the fixed four lists miss a policy. I do not propose those changes.

Do not assume that earlier input availability always improves sum completion under a forced, nonpreemptive minimum-stage-ID CPU: making one stage ready earlier can block another workflow's short terminal work. That precludes an unproved generic retry-first or readiness-monotonic dominance argument. Likewise, two histories with the same current transport/application vector may have different CPU/receipt beliefs. A reduction must retain those distinctions rather than call them irrelevant history.

Existing raw evidence establishes a small exact target, not novelty: C1–C4 reference expectations are 22, 28.5, 18.5, 15, with 1365, 5411, 2830, 451 expanded reference states respectively. The C3 reference raw ID is `20261203T155701-35c35cec`; C1 `...155656-a35275cd`, C2 `...155658-352add5f`, C4 `...155703-07873d54`. On the recorded C3 loss branch the reference sends `(tick,packet)=(0,0),(1,4),(2,1),(3,5),(7,0),(8,2),(9,3)`, with physical completions 14 and 5; prior expectation is 18.5, not that selected branch's sum 19. These are frozen development observations and no new simulation was made.

# A1 — Exact packet-exchange and continuation-belief quotient

## 1. Core contribution

Identify and prove precisely which labels and past loss-calendar distinctions can be removed from M0's causal sufficient statistic, and which cannot. Apply an explicit symmetry quotient and equivalent-action reduction to exact causal planning **without changing its policy class, objective, horizon or transitions**. The possible substantive contribution is a model-specific exact representation with a correctness certificate and an honest cost boundary. The general quotient/homomorphism technique is old. This is not advertised as a newly invented optimization principle.

A1 is conditional as an analytical/computation-cost hypothesis. It is not a separate latency algorithm if it merely makes the reference's implementation cleaner. A theorem and a negative practicality result are acceptable outputs.

## 2. Falsifiable hypothesis

Under exactly M0, simultaneous within-object packet relabelling and merging identical weighted continuation atoms preserve every causal optimal continuation value. At a public decision, all eligible unsent packets within one object are interchangeable; all eligible declared-loss packets within that object are separately interchangeable. Thus one representative per `(object, public transport status)` suffices for exact action minimization.

Practical hypothesis, deliberately separate: this explicit reduction saves enough model expansions or memory on the seen diagnostic problems to make exact causal choice meaningfully less costly than the unreduced reference **after** canonicalization overhead is counted. No latency gain relative to reference is predicted. No positive host-time effect is assumed, and no fixed percentage threshold is invented.

## 3. Technical problem

D0 memoizes a tuple of `(scenario_id, full predicted state)` and evaluates every legal packet. That retains exchangeable packet labels and scenario names even when only their weighted future consequences matter. Conversely, a naive object-level remaining-packet count throws away in-flight age, hidden receipt/CPU correlation, and application-report timing. Need an exact middle representation that removes only redundant labels and expired loss history. The small M0 topology limits potential gain: only object 0 has three packets, all other objects are singletons.

## 4. Closest three primary works and concrete differences

All access labels below are **PARTIAL_FULL_TEXT**, exact inspected portions stated; no full-paper claim.

1. Thomas Dean and Robert Givan, *Model Minimization in Markov Decision Processes*, AAAI 1997. [Official proceedings PDF](https://cdn.aaai.org/AAAI/1997/AAAI97-017.pdf), PDF pp.1–2 (printed 106–107): stochastic bisimulation, homogeneous partitions and quotient models. This already supplies the general state-aggregation principle. A1 contributes only an explicit M0 partition retaining delayed packet/app events and loss suffixes; it does not supersede their minimization framework or claim their coarsest partition.
2. Balaraman Ravindran and Andrew G. Barto, *Approximate Homomorphisms: A Framework for Non-exact Minimization in Markov Decision Processes*, 2004. [Author-hosted PDF](https://all.cs.umass.edu/pubs/2004/ravindran_b_KBCS04.pdf), PDF pp.1–4, especially §3 equations (1)–(2), action recoding and policy lifting. State-dependent action equivalence and exact value preservation are established there as background. A1 uses exact, not approximate, equivalence and specializes the action classes to mandatory reliable-input sends; neither action recoding nor policy lifting is new.
3. Leslie Pack Kaelbling, Michael L. Littman and Anthony R. Cassandra, *Planning and Acting in Partially Observable Stochastic Domains*, Artificial Intelligence 101, 99–134 (1998). [Author-hosted journal PDF](https://people.csail.mit.edu/lpk/papers/aij98-pomdp.pdf), printed pp.106–108, §§3.2–3.4: belief sufficiency, Bayesian updates and belief MDP. This already covers replacing complete history by a correct belief. A1 specifies the exact augmented latent state for time-indexed deterministic packet loss and delayed feedback; it does not claim belief compression in general is new.

Nearest domain scheduling works in the supplied matrix (SDTS, HEFT/PEFT and workflow-aware edge-agent scheduling) challenge any broader scheduling claim. No new body access to those is claimed. A1's plausible distinction is a representation theorem and measured exact-information cost, not calendar priority. If the three abstraction precedents plus this straightforward application exhaust its contribution, reject the method claim.

## 5. State, actions and information

Use exactly the M0 public prior/history, action legality and fixed CPU. No M1 is requested. The internal atom is `(x, L_future)`, where x is the **entire** D0 predicted state (tick, transport, receipt, CPU status/running/end, pending transport, pending application, public application), and `L_future={ell in scenario_loss_ticks: ell >= t}`. Aggregate atoms only when both x and this suffix are identical, summing their rational posterior masses. Pending transport outcomes are already retained in x, so dropping past loss ticks does not discard old reports yet to arrive.

A weighted atom set replaces scenario identities; it is never reset to uniform after merging. Keep the full joint distribution, not separate marginals. Keep tick and absolute pending times. Keep CPU stage IDs and object membership fixed: exchanging stages/objects would violate CPU priority semantics.

For D0, the permutation group G consists of the six permutations of packet IDs 0,1,2 within object 0; singleton objects remain fixed. For each g, apply **the same permutation to every atom**, packet-indexed transport/receipt fields and packet IDs in pending transport events. Do not permute individual hidden atoms independently. CPU/app fields stay unchanged. Canonical belief is the lexicographically least normalized weighted atom representation over G. Retain the mapping for translating an action back to an actually legal packet.

At a public belief, action representatives are the lowest actual packet ID in each nonempty `(object,status)` class with status 0 or 3, or only -1 when D0's global legal set is (-1,). Fresh and retry classes are distinct because their success laws differ. Do not merge those classes even at a tick where their predicted delivery outcomes happen to match. All baseline selectors may receive this representation; its information is not candidate-exclusive.

## 6. Algorithm and pseudocode

This is an exact representation/reduction of the full reference, **not a repaired rollout**. Implement only in a new reviewed adapter, never by modifying frozen D0. Illustrative specification, not executable experiment code:

```text
Normalize(B):
    replace each scenario label by (full predicted state, loss suffix at t)
    sum rational masses of exactly identical atoms
    apply each global within-object packet permutation to the whole B
    return minimum serialization, plus its action mapping

V(B):
    if public terminal(B): return 0
    if D0 horizon/caps make continuation incomplete: return INCOMPLETE
    K = Normalize(B).canonical_key
    if K is memoized: return memo[K]          # store values, not original-ID ties
    A = one lowest-ID legal representative per (object, fresh/retry)
    for a in A:
        advance every weighted atom with unchanged D0 transition
        accumulate expected physical completion charge
        group successors by their full public observation BEFORE canonicalization
        normalize posterior masses separately within each observation group
        Q[a] = immediate_charge + sum(group_mass * V(group))
    memo[K] = min_a Q[a]
    return memo[K]

Choose(B):
    score the same action representatives with V
    among optimal representatives choose lowest ORIGINAL packet ID
    return that legal packet; -1 only when globally forced
```

Observation grouping must precede canonicalization; never mix public branches because their independently renamed observation vectors look alike. Real filtering uses the actual original public observation and known action, then normalizes the resulting one posterior. Retain original-ID mapping outside the value cache. Exact value ties use rational arithmetic; no arbitrary tolerance chooses the action. A fixed-list comparator is not automatically invariant to label changes, so its list ranks must be transformed with the labels if using this value cache; simpler is to keep CAL/QECT unmodified.

## 7. Theoretical mechanism and proof obligations

**Proposition A (global equivariance; proof argument, independently unreviewed).** For every within-object permutation g, D0 legality maps under g, `observation(gx)=g observation(x)`, physical completion charges are unchanged, and `T(gx,ga,L)=g T(x,a,L)`. Inspecting D0: initial-send loss depends on tick and retry status, not packet identity; all packets take one tick; object readiness is conjunction over its member packets; CPU stages and min-stage rule are unchanged; feedback packet IDs transform with g. Thus all transition operations commute. Application feedback is unchanged because stage IDs are not permuted.

**Proposition B (action interchangeability).** If a,b are both unsent in one object, neither has receipt or pending feedback in any consistent atom. If both are declared lost, both have receipt zero and no pending transport event in every consistent atom; D0's retries always succeed. Swapping a,b therefore fixes the entire current belief and interchanges only the chosen action labels. Proposition A and equivariant future-policy relabelling give equal optimal Q-values. It is not a blanket retry/fresh dominance theorem. At root this reduces six legal packets to four representatives; at an arbitrary M0 belief there are at most five representatives (two for object 0, one per singleton). No arbitrary cross-object pruning follows.

**Proposition C (continuation sufficiency).** Equal `(x,L_future)` atoms have the same future transitions, observations and charges for every legal continuation because all effects of past sends/losses are already in x. Summing their weights preserves observation probabilities, posterior joint distributions and immediate expected charge. G-canonical beliefs are then isomorphic belief MDP states. Backward induction in the finite 48-tick model yields equal complete optimal continuation values and a legal lifted optimal policy. Histories with different posteriors stay distinct even when their current public vectors match. This is an application of mature belief/homomorphism results, not a new general theorem.

These propositions require an independent source-level audit. No global polynomial-time or NP-hardness claim is made. Incomplete horizon/cap cases remain incomplete, not finite penalties. The quotient does not justify skipping an observation boundary or granting information earlier.

## 8. Complexity and communication cost

For S weighted atoms, state serialization length D, six permutations require O(6 S D log S) conservative canonicalization work per belief, plus rational-weight arithmetic. Generalizing to m exchangeable packets by permutation enumeration would cost m! and is **not** a scaling result. M0 fixes m=3. If N full-search belief nodes and Nq quotient nodes are expanded, transition work scales with their outgoing representative actions and posterior support, with added canonicalization at each visited child. Nq cannot exceed the corresponding fully explored unquotiented value-state set when the same continuation problem is completed, but host time need not decrease. Do not multiply a claimed factor-six gain by the root action reduction; gains overlap.

Packet-label orbits contain at most six distinct labeled beliefs; the extra expired-scenario merge has no guaranteed nontrivial factor. Number of hidden CPU configurations and feedback age distinctions is not eliminated. No added messages; modeled control bytes remain zero for all methods, as in M0. Real CPU seconds and memory for normalization, rational arithmetic, filtering and online selection must all be counted. No real net-latency claim is available without modeling decision and feedback costs.

## 9. Predictions and scope

Hard prediction: completed exact expectations equal the reference's 22, 28.5, 18.5, 15 on seen C1–C4, with the same original-ID minimum tie convention if fully implemented. Different optimal tied schedules alone do not imply value failure, but the specified tie should be audited. Fewer action evaluations exist at root by construction; total search, memory and cold CPU savings remain empirical.

Expect little or no support-size compression from scenario merging in cases where a delayed loss report quickly identifies the scenario. M0's three-packet object may offer insufficient reduction to offset six-way canonicalization; C4's 451-node reference is especially a plausible overhead-dominated case. A1 provides no claim that delay/outage/CPU contention is a necessary causal interaction for the reduction—symmetry is valid even in lossless/dense limits. That limits its value as the main offloading contribution.

## 10. Minimal falsification and decision rule

First perform independent paper/source proof review, not experiments. Cheapest decisive counterexample is one reachable belief for which a proposed class mixes unequal transport ages, receipt states, masses, CPU states, future loss suffixes or pending events; that invalidates the corresponding equality claim. A legal fresh/retry same-object counterexample is expected if someone merges those statuses, so that tempting stronger compression is explicitly excluded.

Only after fresh exact review, a separately authorized **one-unit** C2 development check could compare reduced exact prior value 28.5 against frozen reference while collecting canonicalization/expansion/cold-decision counters. This is a proposed future unit, not launch permission. An independent reviewer may authorize targeted in-process invariant contrasts in that charged unit; all their CPU/transitions count. If exact value, legality or causal branch partition fails, stop A1 pending at most one substantive revision. If correctness holds but no useful cost reduction is observed, classify computational value as negative/inconclusive; do not add permutations, depth changes or a new scheduling tail to rescue it.

If C2 merits continuation, further C1/C3/C4 units require Director allocation and a new sealed exact manifest within the method allowance; no automatic four-case launch. No holdout condition is consulted to select this diagnostic or revise the representation. Confirmation requires a frozen representation and fresh approval using the already sealed independent conditions, preserving their 16-unit reserve. No holdout retuning.

## 11. Failure causes

Mathematical failures: per-atom rather than global permutations; merging fresh/retry; losing pending feedback or absolute tick; equal-weighting merged atoms; confusing current-observation equality with posterior equality; exchanging objects/stages despite priority; canonicalizing separate observation branches together. System failures: exact fractions/serialization dominate saved search; retained pending times destroy most symmetry; reference already tiny; hashes or accounting incomplete. A method that needs packet-dependent outcomes, variable packet durations, heterogeneous objects or new CPU control leaves M0 and requires M1 matched controls; none is imported here.

## 12. Strong mature challengers

Unchanged exact causal reference is the correctness and optimality target, not an opponent A1 can beat in expected physical completion. A simpler **action-representative-only** reference (no canonicalization) is the essential same-information cost challenger: if it captures the saving, attribute it to packet symmetry and retire the heavier representation. A plain weighted full-state/suffix merge without label canonicalization is a second cost ablation, not a second new method. These ablations consume units if executed; no free tests are authorized.

CAL/QECT, all four existing simple controls and frozen rollout remain scheduling cost/quality comparisons. If mature lists achieve the same objective more cheaply, A1 does not establish a reason to deploy exact planning. Do not omit CAL/QECT because they are approximate. A1 does not revise them or change their fixed rank sets. Under an independently reviewed M1, every comparator must receive matched additional information/actions; A1 requests none.

## 13. Unit and resource cost

This report consumes **zero target experiment units**; tool/analysis CPU is unmetered. Preferred first proposed execution is one development unit with one physical trajectory and separately measured exact prior prediction, fresh cold caches and no second executor call. Request 1 CPU, <=1 GiB, GPU0; aim for a few CPU seconds, with hard CPU/wall/transition limits fixed by independent executable review, never inferred from the old tiny runtime. Preserve all failed/cap/incomplete costs. No private run, test, import, physical target call or server command was executed for this design. Original deadline and aggregate accounting remain binding. All execution is gated; 16 independent-confirmation units are untouched by this proposal.

## 14. Knowledge if negative

A correct but slower quotient shows that the finite offloading instance is too small or feedback-distinguished for general symmetry machinery to pay. Equality plus simple action-only savings would isolate packet-label redundancy as implementation cost, rather than establish a new scheduler. A proof defect identifies exactly which feedback/state distinction is indispensable. Mature CAL/QECT matching the relevant quality would show that exact causal planning is unnecessary in the tested scope. Any of these supports an honest reference/model result or scoped stop; none authorizes a renamed third rollout revision or broader synthetic search.

## Author's disposition before peer comparison

**One analytical hypothesis offered for independent review; no self-approval and no performance result.** The packet-exchange lemma is narrow and plausibly provable; the full reduction is mature theory adapted to M0. Scientific-admission fit is state compression/information cost. Algorithmic novelty and practical value are uncertain and may be insufficient for a new method. I recommend proof/cost triage first, with an explicit option to record **baseline/reference engineering, NO new method** and spend no experiment unit. No second method is forced into this batch. Root may compare sealed designs only after this report is frozen.
