# Independent theory check: exact two-send rollout

Decision: **GO for the narrow policy-improvement theorem; REVISE the historical blanket statement that closed-loop rollout is not guaranteed to improve its tail.** This is a standard rollout policy-improvement property, not a novel theoretical contribution. No algorithm or revision change is required to state it correctly.

## Scope and source inspection

Read the current source `outputs/Offloading_TMC_Research/prototypes/recovery_b_rev2.py` in full, especially `branches`/`q` (182–195), `rollout` (215–236), `choose` (238–259), `expected` (261–277), transition/observation/action definitions, configuration validation, and completion handling. Also read the project's AGENTS.md. No target imports, model executions, raw outcomes, external server calls, or experiments were used. This is a hand proof of the source-defined model; it does not certify existing result files or code identity in historical runs.

## Covered claim

Let μ be exactly `normal_action(obs, model, last_block=False)`, the `criticality_recovery` policy. Let π₂ be `causal_two_step` as implemented, replanning at each legal send opportunity. Under the common finite prior and deterministic public-history filter, with complete exact evaluation and the same legal action set and additive sum-completion objective,

\[
V^{\pi_2}(b)\le R_1(b)\le V^\mu(b)
\]

for every belief in the complete finite policy tree. Here R₁ is `rollout(b, 1)[0]`. In particular the expected sum completion time from the initial belief cannot exceed that of its own criticality-recovery tail. Equality is allowed.

## Direct proof matching forced ticks

Beliefs contain the surviving prior-scenario indices and their predicted states. Include the clock in the state. Let Q(b,a;F) denote `q`: expected one-tick completion charge plus the conditional expectation of F at the next belief. At terminal beliefs every value is zero. Each transition strictly advances time, so backward induction applies without contraction arguments.

Write R₀=Vμ. This identity follows because `rollout(b, 0)` follows μ forever and still processes every subsequent observation and terminal completion. For k≥1, the source recursion is

\[
R_k(b)=\begin{cases}
Q(b,-1;R_k),&\text{if the only legal action is }-1,\\
\min_{a\in A(b)}Q(b,a;R_{k-1}),&\text{otherwise.}
\end{cases}
\]

The first line consumes a physical tick but preserves k; its continuation is evaluated at a later time. Sending consumes one unit even if there is only one legal packet. This is precisely the source's count of actual send decisions, rather than two calendar ticks or two nontrivial choices.

First show R₁≤R₀ by backward induction. At a send state, μ's action is among the legal candidates, so `min_a Q(b,a;R₀) ≤ Q(b,μ(b);R₀)=R₀(b)`. At a forced state, apply the induction hypothesis to each later child of the common forced action. Next show R₂≤R₁: at send states this follows from monotonicity of Q and R₁≤R₀; at forced states it follows by the same backward induction.

At every send state π₂ chooses a minimizer of Q(b,a;R₁), hence Q(b,π₂(b);R₁)=R₂(b)≤R₁(b). At a forced state π₂ must choose −1 and Q(b,−1;R₁)=R₁(b). Consequently the one-tick fixed-policy Bellman operator satisfies

\[
T_{\pi_2}R_1\le R_1.
\]

Backward induction now proves Vπ₂≤R₁: using the bound at all later children gives `Vπ₂(b)=Q(b,π₂(b);Vπ₂) ≤ Q(b,π₂(b);R₁) ≤ R₁(b)`. This is the value actually evaluated by `expected`, which calls the same frozen closed-loop selector recursively.

**Forced-tick correction to the proposed algebra:** for the ordinary one-tick Bellman operator, `Tπ₂ R₁ = R₂` holds at send states but generally not at forced states; there it equals R₁. The needed inequality still holds. Alternatively compress forced ticks into transitions between send-decision states, retaining all intermediate observation branches, costs, and the possibility of terminal absorption. On that embedded finite decision tree, with T the resulting Bellman operator, the Director's algebra `L₁=TVμ≤Vμ`, `L₂=TL₁≤L₁`, and `Tπ₂L₁=L₂` is valid. The direct proof above avoids any ambiguity about compression.

## Assumptions checked against source

- **Same information and conditioning:** `branches` partitions one parent belief by the next observation; group weights are group sizes divided by parent size. Starting from an equally weighted finite prior, deterministic transitions and filtering preserve a uniform posterior over surviving scenario indices. Histories that happen to have the same current observation are not automatically merged. The memo key includes the complete scenario/state tuple, a sufficient representation for future predictions under this model. Hidden predicted states are used for expectation, not exposed to μ or π₂ as realized information.
- **Same actions:** `choose` considers every action in `actions`; μ is always one such action. Both policies obey the same work-conserving sending constraint. Allowing extra voluntary idling in another comparator would change the comparison class.
- **Same objective:** `transition` charges the clock at each physical finish of final stages 1 and 3, once each. Public terminal completion occurs after those charges. The sum of charges equals the reported sum completion time. Already incurred charges can be omitted from remaining-cost decisions since expectations are additive. The theorem is about this objective, not deadline misses, bytes, decision CPU, or an objective containing unmodeled planning overhead.
- **Complete tail:** `rollout(..., 0)` evaluates μ through public terminal completion; there is no heuristic horizon terminal value. Reaching tick 48 unfinished raises `Incomplete`. `reference` has its own 150000-state cap and also raises rather than returning a truncated value; that reference cap is not part of the two-step recursion. A PARTIAL run does not establish the theorem's execution assumptions, and selective reporting of COMPLETE cases would not establish an unconditional empirical comparison.
- **Finite/proper model:** the frozen configurations permit a stronger hand check that every legal policy completes before tick 48. D1 has six initial packets and at most one lost initial transmission (tick 1); the first six opportunities necessarily send, its loss is known by tick 3, and at most a seventh send is needed by tick 6. Last receipt is by 7; adding all 8 CPU-service ticks and 2 application-feedback ticks gives public completion by 17. D2's first four sends occur at ticks 0–3; all feedback is available by 8. There are then at most two unsent original packets and three known retries, all successful at ticks ≥8, so they finish receipt by 13. Adding 9 CPU ticks and 2 feedback ticks gives public completion by 24. N0's six successful sends finish receipt by 6; adding 4 CPU ticks and 2 feedback ticks gives completion by 12. These deliberately loose bounds cover arbitrary legal send orders, not merely μ and π₂. They rely on the frozen loss sets and opportunities and must be rechecked for expanded models.
- **Numerical exactness:** the abstract theorem assumes exact expectations/minimization. For the current registered cases the prior has one or two equally weighted scenarios. Conditional branch weights are consequently 1 or 1/2, and integer completion costs produce small integers/half-integers exactly representable by binary float. No generic exact-arithmetic guarantee should be inferred if larger/nonuniform priors or other costs are introduced.

## Remaining space and limits

This theorem provides no strict-improvement magnitude and no domination of `last_block_first`, SRPT, or any other stronger baseline. It provides no sample-path inequality: expectations under the common prior can improve while a particular scenario worsens. It does not imply global optimality; `causal_reference` solves a different, full-depth optimization problem on the same finite information model. It does not prove calibration of the prior, robustness to model mismatch, or benefits in deployment. Nonnegative finite costs hold here; finite-tree backward induction in fact only needs finite additive costs and complete termination.

There is no logical counterexample to the stated narrow theorem in the inspected implementation. Potential failures of broader claims—truncated tails, altered cost accounting, changed information/action sets, approximation, or incomplete computation—are outside its hypotheses, not counterexamples within them.

## Resolving evidence, cheapest validation, and stage decision

The source-level recurrence and hand proof resolve the specific closed-loop-versus-own-tail question without new compute. Before attaching the theorem to any recorded results, the Director should separately verify the exact source/configuration identity and COMPLETE status of the relevant evidence; this report did not inspect raw outcomes. A future generic-prior extension needs an arithmetic-error treatment and a new properness check.

**Current-stage decision:** GO for a narrow addendum correcting the historical mathematical misstatement; REVISE any unrestricted claim. Suggested wording: “For the exact finite prior model with complete tail evaluation, receding two-send rollout weakly improves the expected sum completion cost of its own criticality-recovery tail. This standard rollout guarantee does not establish improvement over other baselines or on individual realized paths.” Preserve the historical statement and append this correction rather than altering earlier evidence. This theorem alone does not upgrade the project's novelty, empirical, or deployment gates.
