# Independent theory check: explanatory Jensen lemma for A

**Verdict: GO, narrowly for the stated expected-completion-time illustration.** The algebra, threshold reversal, and numerical regret are correct under the assumptions below. This is an application of the classical convexity/Jensen effect for the maximum function; it is not a new theorem, a proof of novelty, or approval of any other research claim. No simulation, physicalenv execution, metrics adjustment, or parameter changes were performed.

## Conditional model and physical meaning

Condition on one fixed public history H at the decision time, taken as time zero. The local processor is currently idle and completes this task at deterministic time L. Uploading to the edge takes deterministic time u > 0, and this task's edge CPU service takes deterministic time c > 0. Already-bound FCFS work clears the edge CPU at F, where P(F=l | H)=1-p and P(F=h | H)=p, with 0 <= l < u < h and 0 < p < 1. The task joins behind all that work, cannot change F, cannot overtake, and there are no future arrivals.

Consequently, upload and prior CPU work overlap, but this task's CPU service begins only after both have finished. Its edge completion time is C=max(u,F)+c. The two alternatives use the same conditional information H and exact conditional distribution for F; the point rule substitutes m=E[F | H] into this completion formula.

This has a causally feasible interpretation when the remaining service of already-bound work is uncertain to the decision maker, for example because actual CPU service requirements differ from estimates or because the latest public arrival/completion feedback leaves uncertainty about the existing backlog. Such uncertainty must already be represented by the conditional prior from H. F must not be changed by the task's routing choice. No invented future work or new feedback realization is needed for the example.

Here u and c are fixed conditional quantities, so no nontrivial independence assertion is required within this toy model. In an application where upload time U is random and correlated with F, this fixed-u assumption must be stated explicitly; the two-point expressions below do not automatically apply. A joint conditional model of (U,F) would then be required.

## Independent algebraic verification

Write m=(1-p)l+ph. Since l<u<h,

De=E[C | H]=(1-p)(u+c)+p(h+c)=(1-p)u+ph+c,

whereas the point prediction is Dp=max(u,m)+c. Therefore:

- If u<=m, J=De-Dp=(1-p)(u-l).
- If u>=m, J=De-Dp=p(h-u).

The difference between these two candidate expressions is u-m. Hence throughout [l,h],

J=min{(1-p)(u-l), p(h-u)} >= 0.

The first branch increases and the second decreases, meeting at u=m. Thus max J=p(1-p)(h-l), attained at u=m. For u<=l, both calculations give m+c; for u>=h, both give u+c. Accordingly J=0 outside [l,h] and also at its endpoints. (The displayed minimum expression is restricted to [l,h]; using it outside that interval would produce an incorrect negative value.) This directly verifies the convex/Jensen inequality E[max(u,F) | H]>=max(u,E[F | H]).

## Choice reversal and numerical verification

For an objective that minimizes conditional expected completion time over the local and edge choices, Dp<L<De makes the point rule choose edge, while local is the unique conditional-expected-cost minimizer. The expected regret of that point choice is De-L.

For l=0.05, h=0.25, p=0.5, u=0.15, c=0.10, and L=0.28:

- m=0.15 and Dp=max(0.15,0.15)+0.10=0.25.
- Edge completion is 0.25 with probability 0.5 and 0.35 with probability 0.5.
- De=0.5(0.25)+0.5(0.35)=0.30; J=0.05.
- The point rule selects edge because 0.25<0.28, although local has lower expected completion because 0.28<0.30.
- Expected regret is 0.30-0.28=0.02, in the same time units as the inputs.

This illustrates why replacing an uncertain CPU release time by its mean can hide the effect of upload/CPU overlap: the low-release state cannot accelerate CPU start below u, while the high-release state still delays it.

## Limits of the conclusion

If F<=u almost surely, upload always masks prior work and J=0. If F>=u almost surely, the CPU release always dominates and J=0. These conditions do not require F itself to be deterministic; they require deterministic ordering relative to u. Positive Jensen gap requires probability on both sides of u. Even then, a decision reversal additionally requires L to fall strictly between Dp and De.

For a deadline d, the conditional edge miss risk is separately

P(C>d | H)=(1-p) 1{u+c>d}+p 1{h+c>d}

under the stated l<u<h assumption and a strict-after-deadline definition of a miss. In particular, if u+c<=d<h+c, true edge miss probability equals p, including the boundary d=u+c. A deterministic point predictor reports zero miss if Dp<=d; local has zero miss if L<=d. Thus if all these inequalities hold, a miss-risk-first objective strictly prefers local to edge because p>0. Explaining an actual point policy's choice additionally requires its tie-breaking rule when its predicted miss risks are both zero. For example, with the numerical values above and d=0.30, both point-predicted choices are on time, a predicted-completion-time tie-break selects edge (0.25<0.28), but true edge miss probability is 0.5 and local miss probability is zero. This is a separate, directly checked deadline illustration, not a consequence of the expected-mean lemma alone.

Miss probability is not determined by the mean alone. The expected-time argument does not establish optimality for a deadline-first or lexicographic miss-risk objective, and does not establish an E2 objective claim without its actual objective and assumptions. Likewise, it is not evidence that a distribution-aware routing method improves empirical performance in a larger system.

**Scope of GO:** use as an explicitly old, explanatory lemma for the stipulated expected-cost toy model, with the fixed conditional u/c and exogenous FCFS backlog assumptions stated. Revise any wording that generalizes it to random correlated upload times without a joint model, to deadline/lexicographic optimality, or to research novelty.
