# V3 scientific admission — independent reviewer A

Sealed 2026-12-04. **CONDITIONAL-ADMIT the narrow B2 problem investigation; REVISE the novelty framing. NO-GO for a new compute-unlock mechanism claim from current C3 evidence.** This admits independently designed hypotheses and their later review, not an algorithm, rollout revision 3, experiment, scale expansion, or submission.

## Independence and evidence access

I inspected AGENTS.md, the frozen base transition/planner, baseline adapter and confirmation harness, all four confirmation case definitions and representative C1–C4 JSON configs, then parsed the 24 raw confirmation records for prior/physical completion values and inspected C3 packet/CPU sequences. I independently opened primary literature before reading the three V3 admission reports. I then read work/v3/literature.md, failure.md and theory_admission.md. The first combined report read was output-truncated; the literature conclusions and failure report were subsequently read separately. My assessment does not certify every paper listed in the literature report as independently read. SYSTEM_MODEL.md was inspected; its older C01 text is not substituted for the frozen B source.

Read-only source hashes matched:

- recovery_b_rev2.py: d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee
- recovery_b_rev2_baselines.py: 4e069a493c49be92bcdb8ead55615ff6c901edcd67099ef83573cd980f4138d8
- recovery_b_confirmation.py: fc12d68b17635e219dfa20e4141de8e9e8f9ce8247d643f0691c423376463038

No target import, transition/model call, experiment, test, compilation, server action, GPU, publication or reviewed-source/config/raw/common-state edit occurred. Only this report is written. Shell/hash/JSON-analysis/tool CPU was not separately measured; no zero-CPU claim is made. Parent-provided resources remain 140/200 charged units, 60 available, original deadline 2026-12-06 13:07:16 UTC, GPU0, private V3. This is not a fresh accounting reconciliation. Preserve at least16 units for independent confirmation unless properly released.

## Independent primary-source check

Access tiers below describe actual inspection, not mere URL availability. No source here was fully reviewed cover to cover.

|Primary source|Actual access and inspected material|Consequence for admission|
|---|---|---|
|[He et al., Workflow-Aware Communication and Computation Scheduling for Mobile Edge AI Agents](https://arxiv.org/html/2610.29337v1), [record](https://arxiv.org/abs/2610.29337)|PARTIAL_FULL_TEXT, III-A–C and IV-A–B, equations(1)–(8), Algorithm1 location; verified preprint submitted21 October2026, no acceptance verified.|Ready/blocked/finished state, remaining communication/compute work, shared CPU capacity, expected completion/holding cost and Bellman/surrogate reasoning are explicit. Its inspected information model observes current operation state; explicit packet retransmission/delayed-ACK belief was not found in those portions. That limited difference is an opportunity to investigate, not a certified literature gap.|
|[Lou et al., Startup-aware Dependent Task Scheduling with Bandwidth Constraints in Edge Computing](https://www.zhiqingtang.com/wp-content/uploads/2023/01/2023_TMC.pdf), [IEEE record](https://ieeexplore.ieee.org/document/10024308/)|PARTIAL_FULL_TEXT, author accepted manuscript pp.3–7: example, model, nonpreemption, download/core constraints, priority and earliest-finish insertion. IEEE landing page initially robot-blocked; official indexed abstract verifies TMC23(2),1586–1600,2024, DOI10.1109/TMC.2023.3238868.|Startup/input/CPU overlap and free-core intervals already matter to scheduling. It is a mature reservation/finish-time challenge; not a same-action packet scheduler that can be called a faithful reproduction without adaptation.|
|[Topcuoglu et al., Performance-effective and low-complexity task scheduling for heterogeneous computing](https://disco.ethz.ch/courses/fs14/seminar/paper/Jochen/4.pdf)|PARTIAL_FULL_TEXT: indexed abstract, plus visual inspection of PDFp.5 because extracted glyphs were corrupted. HEFT/CPOP prioritization and insertion/earliest-finish principles identified; not a complete theorem audit.|DAG rank plus resource-calendar completion is established methodology. Its makespan/placement setting differs from fixed-CPU packet scheduling.|
|[Chowdhury et al., Efficient Coflow Scheduling with Varys](https://people.csail.mit.edu/alizadeh/courses/6.888/papers/varys.pdf)|PARTIAL_FULL_TEXT PDFpp.1,4–5: abstraction, formulation, desirable properties, bottleneck/completion ordering.|All-input completion value differs from raw byte progress; that broad insight is mature. Coupled network endpoints differ from this one uplink/one CPU model.|
|[RFC1693, An Extension to TCP: Partial Order Service](https://www.rfc-editor.org/rfc/rfc1693.html)|PARTIAL_FULL_TEXT status/IESG note, abstract/introduction.|Partial-order deliverability is old. This is Experimental, not recommended as those TCP modifications, and includes partial reliability. It is neither a modern deployed comparator nor identical to mandatory reliable offloading.|
|[RFC9218](https://www.rfc-editor.org/rfc/rfc9218.html)|Official document opened; independent read in this review was metadata/reference material, not §12. The §12 retransmission conclusion is attributed to the literature report, not independently certified here.|Do not claim reliable transport mandates blanket retry-first; later exact transport mapping remains needed.|

The sealed literature report supplies seven named research-paper entries, standards and eleven supplements with explicit tiers. It records a particularly relevant2026 PODPA/Dec-POMDP intermittent-DAG paper at ABSTRACT/preview access. That is a pending primary-body check if the surviving claim depends on its absence of packet/feedback semantics; neither exact duplication nor an empty intersection is certified. This review does not elevate its previews, DeepWeave indexed snippets, AdaCoflow previews, or other supplement abstracts to full-text verification. Citation-list completeness against the user's original eight titles remains the Director/literature ledger's responsibility; conditional admission does not certify an unread eighth item.

## Question 1 — is compute-unlock a distinct scientific quantity?

**Not established; in the frozen model it is a DAG-readiness/resource-completion consequence.** Every physical feature needed to decide whether a packet starts useful computation is already in receipt bits, predecessor completion, CPU occupancy/residual service, fixed dispatch and opportunity calendar. Under hidden receipts/CPU state these become random variables under the causal posterior. Adding an unlock indicator adds a derived feature, not new information. Mean remaining work can discard important correlations, but that is an approximation limitation rather than proof of a newly discovered mechanism.

This does not require rejecting useful incremental work. A compact posterior summary, a structural decision boundary or an inexpensive reliable-input adaptation could be valuable if its concrete information/actions/guarantee/cost differ substantively. Merely relabeling readiness, criticality, a weight, solver or fixed-tail rollout is not such a difference. Mature calendar/queue-aware earliest-completion logic must first be classified as baseline, including when someone independently proposes it under a new name.

## Question 2 — can mature calendar/queue completion explain C3?

**Yes at mechanism level; performance of a general inexpensive matched rule is still untested.** Existing four simple selectors do not represent the whole mature family. Their packet choices lack an explicit shared-CPU completion/reservation comparison even though the calendar is public. The exact finite causal reference is an optimization benchmark, not evidence that expensive search is necessary.

Raw prior costs, read from the24 records:

|Case|Best of four simple policies|Frozen two-step|Causal reference|
|---|---:|---:|---:|
|C1|22|22|22|
|C2|30|30.5|28.5|
|C3|24|20.5|18.5|
|C4|15|15|15|

C3 two-step run20261203T155701-31c0dd29 sends p5,p4,p0,p1 before the gap. The risky first slot is spent on the downstream input while p4 starts stage2 at2, finishing4. After the gap, retry p5 at7 starts final stage3 at8 and completes9; A finishes14. Total23. Total-work run20261203T155702-5a270b7d puts p4 into that risky slot, so stage2 only runs8–10; ready stage0 then wins by min-ID, followed by stage1, delaying stage3 until15–16. Total31. This is ordinary release-time and queue-interference arithmetic.

Full reference20261203T155701-35c35cec puts p0 in the risky slot and prepositions p4 and p5 before the gap, finishing B at5 and A at14, total19. Thus C3 supports prepositioning and loss-exposure scheduling; it does not establish the necessity of the rollout or an independent unlock principle. Any hand-designed rule fitting this already-seen trace is development evidence only.

C2 is essential negative evidence: two-step30.5 loses to total-work30 in expectation even though its selected branch29 beats32. Reference28.5 has selected branch32. Prior optimization is not pathwise domination. The candidate's own-tail improvement guarantee cannot be promoted to superiority over other tails, simple rules or the reference.

## Question 3 — what distinct problem can still be admitted?

Three hypotheses have defensible, conditional scopes. They are questions for independent scientists, not my approved candidate designs.

|Scope|Admission and testable remaining hypothesis|What would narrow or terminate it|
|---|---|---|
|H1: partial information and delayed recovery choices|CONDITIONAL-ADMIT: after ordinary calendar/queue completion is represented, conditional information about actual receipt/CPU progress changes a legal new-versus-retry action enough to justify an inexpensive approximation or feedback design.|Equal-information mature completion rule accounts for the effect; or advantage vanishes except at exact deterministic silence/ID ties. Need same-history comparisons and feedback-delay/uncertainty boundary, not only different-policy traces.|
|H2: structural boundary of prepositioning/recovery|CONDITIONAL-ADMIT: derive conditions where uncertainty, scarce installed send windows and nonpreemptive interference reverse an otherwise reasonable input order, and limits where simple sequencing suffices.|A familiar calendar/queue exchange already fully supplies the proposed result. Then classify it as known scheduling explanation; only a genuinely useful incremental adaptation/characterization may remain.|
|H3: low-complexity causal completion approximation|CONDITIONAL-ADMIT: a compact rule can preserve relevant posterior correlations/queue interactions with an explicit accuracy/cost tradeoff relative to the common finite reference.|New name for HEFT/ECT/list scheduling or rollout-tail change; hidden extra actions/information; benefit erased by filtering/control/decision cost; no substantive generality beyond C3.|

There is **NO-GO** for broad claims of a novel compute-unlock state, first joint communication/CPU scheduling, first application-aware retry ordering, universally better frozen rollout, or deployment prevalence. There is **INCONCLUSIVE** status for practical value, broader novelty, reliability-stack realism and TMC paper depth. **ADMIT** only the existence of a small synthetic causal scheduling tradeoff; that modest fact is not a new algorithm approval.

## Essential contrasts before complex methods

Require a sealed same-information/action calendar-aware completion/list or reservation challenge, and a queue-aware completion challenge. They must use the common loss prior, causal feedback filtering, all existing inputs, installed calendar and fixed min-ready-ID CPU; they cannot see the realized scenario or privately observed running CPU. They must permit downstream prepositioning because every input already exists at t0. Do not grant a comparator extra CPU scheduling/placement, or withhold public prior/calendar information from it. If a newly proposed method is directly one of these mature mechanisms, count it as baseline rather than a novel candidate.

A conventional application/object-priority recovery challenge should be allowed to prefer useful new data over a lower-priority retry. The four current selectors and exact causal reference remain controls. Start with hand-traced exchanges and precise baseline specifications, then a bounded approved diagnostic comparison. No obligation exists to prove every imaginable mature mechanism fails at zero cost before a scientist may propose an incrementally different hypothesis. Conversely, adding many learned/complex methods before resolving this obvious alternative would waste the60 remaining units.

C1–C4 are already seen diagnostics. New confirmation inputs must be sealed independently later. A small discrimination family should isolate no useful gap, no loss, reduced feedback uncertainty and CPU discipline/ID sensitivity without automatically launching a full Cartesian sweep. Preregister expected and per-branch costs, regret to reference, filtering/prediction/online CPU and memory, and feedback/control costs. Existing precomputation warms choices before replay; replay CPU alone is not online deployment overhead.

## Model and theory conditions

The installed calendar is known future service availability, not known future successful wireless delivery. This scope is legitimate; unknown opportunity processes require a different causal model for everyone. Losses are a tiny finite equal prior at specified initial-send ticks and retries always succeed. CPU service, feedback delays and absence-of-feedback semantics are exact; app reports are free/unlimited; decision CPU is measured outside physical completion. General wireless, noisy app feedback, arbitrary repeated loss and scheduler-latency claims remain unsupported.

One nonpreemptive smallest-ready-ID CPU means upload order can indirectly manipulate service order. Relabeling/workflow symmetry and another matched discipline are particularly discriminative controls, not automatic new actions for a candidate. CPU interference should remain explicit rather than being attributed to packet readiness alone.

The current Bellman reference is exact only within the finite shared model/cap/horizon; a common transition engine does not independently validate itself. Tiny hand certificates can validate selected consequences. New theory must identify assumptions and an actual structural/bounded-cost statement; generic POMDP formulation, standard rollout own-tail monotonicity or a routine two-job interchange is insufficient as a new theorem. No up-front Gate3 novelty proof is demanded at admission.

## Six-field disposition and next gate

1. **Covered claim:** DAG input readiness, communication/compute overlap, resource calendars, expected completion and application priorities are established; raw C3 demonstrates a special finite scheduling interaction.
2. **Remaining space:** H1–H3 above, each conditional on concrete distinctions after mature queue/calendar controls. Useful incremental adaptation is eligible; no forced positive finding.
3. **Technical/model defect:** current simple-policy comparisons confound calendar, loss exposure, CPU-ID dispatch and objective-aligned completion; exact prior/service/silence assumptions and uncharged physical overhead limit external validity.
4. **Resolving evidence:** precise matched baseline specifications, a causal hand certificate, independently sealed boundary family and later confirmation; primary-body mapping of the direct PODPA challenge where material.
5. **Cheapest validation:** paper/source mapping and elementary C3 exchange first; bounded baseline evidence next under separate exact review. A baseline that closes the gap narrows or ends the mechanism claim without invalidating honest structural findings.
6. **Current stage:** CONDITIONAL-ADMIT independent design of substantively distinct H1–H3 proposals; REVISE broad framing; no actual candidate approval, run authority, GO-SCALE, GO-FULL-EVAL or GO-SUBMISSION. Frozen rollout rev2/2 remains frozen. First≤8 proposals/≤3 tested; second conditional≤4/≤2, no third batch; each new method≤1 substantive revision; final≤2. Three independent scientists' first designs must seal before cross-reading. Retain private V3 status and inherited resource/confirmation safeguards.

The other three admission reports are broadly consistent with this conclusion; that agreement is not majority voting or independent proof. Their proposed comparator procedures/budget allocations are suggestions requiring exact review, not permissions granted here.
