# V4模型审查：Director最终导读

八项假设均完成独立的六字段审查，完整原文保留如下，独立封存副本见research/v4/model_audit.md。旧M0是合法的小实例模型；不能据此验证付费反馈、反复丢包可靠性、生成中输入或部署收益。反过来，放宽假设也不会自动产生创新。

已知发送机会不等于已知未来成功；精确CPU与准时免费反馈可使缺失消息变得异常有信息量；重传必成功不适合研究残余失败风险；生成版本必须先物化再发送。不能从QECT四个诊断反推这些假设分别导致其近最优。

当前真实应用契约已澄清并由两位Reviewer独立解析核验，具体release/cutoff现象由普通因果资源日历解释。本轮0新实验，选择B不活动归档；广义机会仍INCONCLUSIVE。完整裁决FINAL_TRIAGE.md。以下独立报告不作最终实验/执行许可。

---

# V4 independent system-model audit

PRIVATE. Model auditor, 2026-12-04. **Initial position sealed before opening any `work/v4/scientist_{a,b,c}.md`: the eight assumptions materially restrict external validity and simplify prediction, but existing evidence does not causally identify which produced QECT's good results. A substantive, narrowly falsifiable model/algorithm adaptation may warrant E1/E2; changing an assumption alone does not establish originality. No new method or execution is approved by this audit.**

## Independence, scope, and accounting

Before this initial seal I inspected AGENTS, STATE, SYSTEM_MODEL, SCIENTIFIC_ADMISSION, NOVELTY_MATRIX, V3_REPORT, REVIEW, source D0 (`prototypes/recovery_b_rev2.py`), `prototypes/v3_mature_baselines.py`, and V3 literature/theory/baseline-result/final-value analyses. I independently opened primary sources below. I did not open V4 scientist reports, old reserved-confirmation payloads, run/import a target, compile/test, call a model, execute an experiment, access a server, or change shared state/source. Only this assigned report is written. The app's required running-summary metadata is separate from project research state. Native file access is shared; independence is procedural.

Inherited 151/200 charged units, 49 remaining, initial discrimination ceiling 12 NEW units inclusive of correctness/comparators/failures, at least 16 confirmation units reserved, GPU0, original deadline 2026-12-06T13:07:16Z. Read-only tool/provider/inference CPU is unmetered, not measured zero. Frozen Rollout rev2/2, A1, QECT, and all old cases remain development evidence; this report grants no launch gate or new publication authority.

## Primary-source verification

Access labels describe what I actually inspected here, not what another reviewer accessed. PARTIAL_FULL_TEXT does not mean exhaustive absence checking. Inferences about this project's novelty are mine.

|ID / primary source|Access and verified relevance|
|---|---|
|H: [He et al., arXiv2610.29337v1](https://arxiv.org/html/2610.29337v1)|PARTIAL_FULL_TEXT: header, abstract, III-A/B and IV overview. Submitted 21 October 2026; preprint, no journal acceptance verified. Dynamically revealed agent operations, estimated workloads, shared wireless/edge allocation and completion-aware lookahead are explicit. Packet-level recovery/ACK equivalence is not established.|
|S: [Lou et al., SDTS, author-hosted TMC paper](https://www.zhiqingtang.com/wp-content/uploads/2024/01/TMC2024.pdf)|PARTIAL_FULL_TEXT: pp.1586,1590–1592, model equations1–8, priority9–10 and Algorithms1–2. TMC23(2),1586–1600, February2024; online23 January2023; DOI10.1109/TMC.2023.3238868. Nonpreemptive execution, precedence, environment downloads and virtual-core insertion calendars are explicit. It is a strong reservation/finish-time challenger, not a same-action packet reproduction.|
|P: [Shi et al., PODPA, publisher record](https://www.sciencedirect.com/science/article/abs/pii/S1570870526000454)|ABSTRACT plus indexed publisher introduction preview; direct abstract/full-page opens failed. Verified title, authors, Ad Hoc Networks186,104179,1May2026, DOI10.1016/j.adhoc.2026.104179. Proactive offloading, dynamic priorities, low-network failures and contention are covered themes. Exact ACK law, reliability, CPU discipline and mechanism equations remain unverified. No claim of full-text clearance or exact duplication.|
|T: [Deng, Yu, Yuan, author preprint v2](https://arxiv.org/html/2309.04204v2), [publisher record](https://www.sciencedirect.com/science/article/pii/S1389128624001919)|PARTIAL_FULL_TEXT: IV-A–C and VII-A. Random processing cycles and contact/inter-contact periods are explicit. Published Computer Networks245,110359,2024, DOI10.1016/j.comnet.2024.110359. Objective is offloading success, not this reliable packet/CPU sum-completion problem.|
|Q0: [RFC9000](https://www.rfc-editor.org/rfc/rfc9000.html)|PARTIAL_FULL_TEXT §§13.1–13.3. Transport receipt does not certify application consumption; ACK ranges, ACK loss and return-path cost matter. Recovery resends needed information in new packets. This is protocol evidence, not an edge application measurement.|
|Q2: [RFC9002](https://www.rfc-editor.org/rfc/rfc9002.html)|PARTIAL_FULL_TEXT §§3,6.2.1. Repeated probe timeouts back off and can reflect data or ACK losses. Reliable transport does not make the next transmission certain to succeed.|
|W: [RFC7554, TSCH overview](https://www.rfc-editor.org/rfc/rfc7554.html)|PARTIAL_FULL_TEXT §§3.5,A.3–A.5. Installed transmit/receive cells are legitimate known opportunities; delivery still uses acknowledgments. Informational protocol description, not evidence that this project's mobile edge workload uses TSCH.|
|Q8: [RFC9218](https://www.rfc-editor.org/rfc/rfc9218.html)|PARTIAL_FULL_TEXT priority definitions and §12/§13 context. Application-aware prioritization and retransmission scheduling are established. This audit does not certify an optimal packet/CPU rule from the standard.|

No application trace or measured prevalence is established by these sources. They justify modeling questions, not deployment-frequency claims. H, S and P are independently reverified at the stated access levels; P remains a concrete literature gap rather than proof of either novelty or non-novelty.

## Independent eight-assumption findings — six fields each

### 1. Complete future opportunity calendar

1. **Real application fidelity:** Defensible for installed reservations/known cells; weak for opportunistic mobility or future radio availability. A known opportunity is not a known successful transfer.
2. **Evidence:** D0 `actions` tests the complete configured `opportunities`; all planners receive it. W supplies a legitimate scheduled-link example; T supplies a contrasting intermittent-contact model.
3. **Why near optimal / no causal proof:** Exact outage endpoints make ordinary list forecasts valuable. QECT reaches the C3 reference under that information, but no matched known/unknown-calendar intervention was run; four cases cannot attribute its quality to foresight.
4. **Meaningful relaxation:** Specify either scheduled opportunities with uncertain delivery, or causally observed contacts with a forecast distribution/error. Never reveal realized future contacts to a deployable policy. Removing calendar information from one comparator only is invalid.
5. **Mature coverage:** Resource calendars, list insertion and stochastic-contact offloading already cover the basic ideas (S,T); merely making windows uncertain is not a contribution.
6. **Cheap CPU validation:** First a hand-derived pair of histories identical now but differing in future availability, with a single common causal action. Later, if independently admitted, one bounded paired information-contract test against calendar/queue policies; no broad sweep.

### 2. Tiny exact loss prior

1. **Real application fidelity:** Useful finite diagnostic; no evidence that two equal-weight tick-loss scripts describe a deployed channel. It gives the scheduler more distributional certainty than an estimated wireless model.
2. **Evidence:** D0 beliefs enumerate scenario-index/state atoms. V3 validates one/two uniform scenarios with loss ticks chosen in advance, not measured estimates.
3. **Why near optimal / no causal proof:** Such a small support permits exact forecasting and sometimes rapid scenario identification. It can also make anticipation more important, not always easier. No prior-support or misspecification intervention isolates an effect on policy regret.
4. **Meaningful relaxation:** Separate data-generating law from policy's estimated law; keep common causal observations. A small uncertain parameter or independently specified misspecification interval suffices; arbitrary state explosion does not.
5. **Mature coverage:** Bayesian filtering, POMDP planning and robust/stochastic scheduling are mature; P also challenges broad partial-observation/offloading novelty, at limited access.
6. **Cheap CPU validation:** Algebraic action-ranking sensitivity under a prior probability parameter, including a possible interval on which no ranking changes. A later bounded mismatched-prior fixture must report prediction calibration and objective regret separately. No adaptive support search.

### 3. Every retry succeeds

1. **Real application fidelity:** A major reliability idealization. Reliable completion means recovery can continue; it does not guarantee success on the first recovery attempt.
2. **Evidence:** D0 `lost = not retry and t in loss_ticks` exempts every retry from loss. Q2 contradicts using that exemption as transport fidelity.
3. **Why near optimal / no causal proof:** It bounds total sends and makes recovery duration predictable, but can either reduce uncertainty or create a strong exploitable recovery action. No repeated-loss control establishes its causal role in QECT's regret.
4. **Meaningful relaxation:** Let the channel affect all transmissions, with explicit loss-detection semantics. Specify finite-horizon failure/censoring or an admissible completion condition; do not silently turn noncompletion into an arbitrary finite score.
5. **Mature coverage:** ARQ, congestion recovery, application priority and burst-channel modeling are established (Q0,Q2,Q8). A new retry law alone is model realism, not originality.
6. **Cheap CPU validation:** Hand-check one repeated loss, ACK loss, and successful recovery timeline before any performance question. A later tiny exact causal tree could distinguish retry/new-data choices with equal transport legality; correctness and all failed branches count within the 12-unit ceiling.

### 4. Exactly known CPU duration

1. **Real application fidelity:** Reasonable for a profiled stable fixed kernel only within error bounds; weak for input-dependent tools, shared hosts or changing capacity.
2. **Evidence:** D0 sets `end = t + model['cpu'][running]` deterministically and reports events on a fixed schedule. T explicitly models duration uncertainty; H uses workload estimates.
3. **Why near optimal / no causal proof:** Exact service makes release/reservation forecasts accurate and report absence diagnostic. This plausibly helps QECT, but no matched duration-error experiment proves it; deterministic cases can still defeat its restricted lists (C2).
4. **Meaningful relaxation:** One independently motivated service-time uncertainty variable or estimate interval, with completion observed causally. Do not give the realized service draw to the candidate or charge uncertainty twice.
5. **Mature coverage:** Nonclairvoyant scheduling, size estimation and stochastic offloading are established (T). “Unknown CPU” is not an uncovered subject.
6. **Cheap CPU validation:** Derive whether a specific adjacent-send ordering changes across a service-time interval and whether any change survives an earliest-finish/remaining-work control. Exact two-point service support can validate causality cheaply later; it cannot establish real error frequency.

### 5. Fixed smallest-ready-stage-ID CPU discipline

1. **Real application fidelity:** A possible deliberately configured serial executor, but no source identifies this numbering rule as the natural behavior of a real MEC application. It is neither FCFS nor general OS scheduling.
2. **Evidence:** D0 dispatches `min(ready)` nonpreemptively. S and H show different resource/action contracts; they do not validate D0's ID priority.
3. **Why near optimal / no causal proof:** All planners can forecast interference exactly; packet order can exploit numbering. Removing CPU action choices shrinks the search space. No ID-renaming or alternative-service control isolates how much any result depends on it.
4. **Meaningful relaxation:** Treat service discipline as an explicit executor contract. A sensitivity check may use fixed FCFS or fixed priority without granting CPU control. Joint CPU/network control is a new action/model contract requiring equally capable baselines.
5. **Mature coverage:** Priority queues, nonpreemptive precedence scheduling and calendar insertion are mature (S). New CPU controls require comparison to joint resource scheduling, including H, rather than weaker packet-only opponents.
6. **Cheap CPU validation:** Hand-audit a simultaneous-ready boundary and an ID exchange. Later one sealed discipline contrast could identify a modeling confound; it is not automatically a candidate mechanism or license to modify old D0.

### 6. Free, reliable transport and application feedback

1. **Real application fidelity:** Separate receipt from execution reports is sensible. Free fixed-delay reliable reports are an optimistic sensing channel; a custom edge status report is not a transport ACK.
2. **Evidence:** D0 schedules every transport result at configured delay and CPU start/finish reports at +2, without bytes, loss or reverse-path contention. Q0 establishes the relevant semantic/cost distinctions.
3. **Why near optimal / no causal proof:** Deterministic event timing makes both reports and their absence informative, allowing exact posterior filtering. That plausibly removes estimation difficulty. No feedback-cost/noise intervention establishes that this caused QECT's quality; extra sensing can help every policy.
4. **Meaningful relaxation:** Define report producer, content, sequence/version, enqueue time, link capacity, loss/recovery and observation delay. Charge control bytes and scheduling CPU. Compare a finite-cost status mechanism with periodic/piggyback/no-extra-report controls under identical capacity.
5. **Mature coverage:** ACK scheduling, telemetry sampling, piggybacking and value-of-information control are established. Application-state reporting may create a useful specific joint design question, but “event-triggered feedback” alone is insufficient.
6. **Cheap CPU validation:** Before proposing an algorithm, hand-derive whether two latent CPU/receipt states have identical transport history yet different optimal legal packet choices, and whether a realizable paid report can distinguish them before that choice. If yes, compare best possible information value with at least one report's opportunity cost. If the upper bound cannot pay that cost, stop the mechanism without a run.

### 7. Every input exists at time zero

1. **Real application fidelity:** Valid for a static batch's independent side inputs/code/configuration. Invalid for a successor input that is actually an ungenerated output, future sensing sample or future tool result. Precedence readiness and physical input existence are different.
2. **Evidence:** D0 initializes six unsent packets and permits all at tick0, even successor-stage objects; CPU readiness still requires the predecessor. H supplies an application model where work/data is revealed during execution.
3. **Why near optimal / no causal proof:** Prefetch can fill a known gap and reduces the need to model revelation. It can also be an essential legitimate optimization. Existing cases do not distinguish independent side inputs from generated outputs and provide no release-time ablation.
4. **Meaningful relaxation:** Annotate each object's provenance and release event at its actual device. A predecessor-produced output exists only after that predecessor; candidate and every baseline must obey the same rule. New exogenous arrivals must not be announced before revelation.
5. **Mature coverage:** Online release dates, DAG data availability and dynamic workflow scheduling already exist (H,S). “Dynamic inputs” alone is not a new method.
6. **Cheap CPU validation:** Draw a concrete application DAG with object provenance, then check a single prefetch action for physical feasibility. Later a paired independent-side-input/generated-output example can identify the boundary; merely delaying an input until the old benefit disappears is not an original E1 hypothesis.

### 8. Two tiny workflows, four CPU stages, six equal packets

1. **Real application fidelity:** Good for exact counterexamples and independent event checks. Unsupported as a representation of workload mix, object sizes, concurrency or deployment frequency.
2. **Evidence:** Literal D0 object/stage constants and V3's four fixtures. QECT scores four fixed lists; C2 remains suboptimal. A1's extra state savings did not improve matched CPU/RSS against action-only in its one diagnostic.
3. **Why near optimal / no causal proof:** Few interactions can make a restricted list family nearly exhaustive in effect, while the exact reference is tractable. There is no scaling curve or theorem tying small size to QECT regret. “Mature methods nearly solve the whole topic” is unsupported.
4. **Meaningful relaxation:** Select a concrete concurrency/heterogeneity structure with an identified mechanism, rather than increasing counts to manufacture hardness. Keep exact small anchors and use a separately justified bound/reference at larger sizes.
5. **Mature coverage:** Approximate scheduling and compact planning are extensive fields. Mere enlargement of M0, more lists, A1 caching or rollout depth is expressly frozen and supplies no distinct hypothesis.
6. **Cheap CPU validation:** First a symbolic obstruction or minimal structural witness beyond a fixed list's expressive power, plus a source-level cost argument. Only an admitted method with that distinction deserves fresh size conditions; no automatic scaling test is justified here.

## Initial scientific judgment, sealed before crossreading

The old positive mechanism is ordinary input prepositioning and queue/calendar completion prediction in a highly specified causal model. QECT's C3 equality does not establish general optimality; its C2 failure does not establish a new mechanism. Assumptions interact: deterministic service plus exact reliable reports can collapse hidden-state uncertainty, while a known calendar plus time-zero inputs enables prefetch. Single-factor language is unjustified without a discriminating comparison.

The most useful zero-experiment follow-up is a concrete application's **object-provenance and observation contract**, followed by a hand-derived value/cost boundary for additional receiver/executor status. This is a model question, not an authored replacement policy, and I do not approve it as my own method. An independent scientist could justify a substantive adaptation on that boundary. Reliability uncertainty is also meaningful if it changes a specific legal scheduling choice beyond ordinary ARQ/application priorities; dynamic-input realism must be distinguished from already-covered online DAG scheduling.

At Gate1, neither lack of deployment traces nor lack of a finished theorem/full paper is an automatic NO-GO. A source-grounded small synthetic E1/E2 with a specific effect, nearest-work distinction and mature control is legitimate. Conversely, these permissive criteria do not compel inventing or executing a proposal. Initial judgment: **REVISE application/model contract; INCONCLUSIVE substantive V4 mechanism; permit bounded independent design clarification, no execution recommendation yet.** Do not spend units just because 49 remain.

END INITIAL SEALED POSITION. Subsequent scientist comparison, if any, is appended below; the preceding independent findings are preserved.

## Post-seal comparison with Scientist A — paid feedback

I subsequently read all of A's sealed report. Its zero-submission decision is reasonable **as an author decision that no specific mechanism has been formulated**. The distinction between transport receipt and executor progress matches D0 and Q0. I independently checked the [ROS2 Actions design](https://design.ros2.org/articles/actions.html), PARTIAL_FULL_TEXT server/client roles, Feedback Topic and topic-overhead discussion: feedback content/frequency is application-controlled, QoS is configurable, and multiple-client feedback has a real interface cost concern. That validates an implementable reporting surface, not a shared-airtime workload or a measured benefit.

A properly identifies passive/piggyback, receiver event push, periodic and pipelined on-demand reports as essential early challengers. Full-duplex reports must not arbitrarily consume uplink slots. Receiver-known state can drive a receiver trigger; it cannot be used by the sender before delivery. Its optional 12-row mature-policy audit has **no candidate slot** and consumes the entire shared ceiling, so cannot be treated as an approved new-method experiment or added to another lane's plan.

Stage calibration: A's closing request for documented or measured timings should not become a mandatory prototype gate. A protocol-defined message format, sourced order-of-magnitude range, explicit synthetic mapping and sensitivity can justify an initial model study. The useful distinguishing prediction can be modest: a specified optional status report changes a causal input choice early enough to repay its report cost against a strong passive/event control. That is an eligible question if an independent author specifies a substantive adaptation or model result. It is not currently submitted, and this auditor does not supply/approve its policy.

## Post-seal comparison with Scientist B — reliability

I read B's sealed complete report. Its strongest contribution is the explicit reliability contract: eventual exact bytes, timely radio delivery, recoverable computation and whole-workflow completion must not be equated. Permanent failure with nonzero probability makes unconditional ordinary completion time infinite unless the model specifies a legitimate fallback/recovery/objective. A finite horizon cannot silently certify completion. These are correctness prerequisites, not final-paper gates.

B documents mature recovery, dependency-sensitive protection and coded-computation challenges with different objectives/actions. I have not independently reopened its newly added five manuscripts and do not promote their detailed findings to my own full-text verification. Its honest source levels and specific comparison are useful evidence for admission reviewers. P's unresolved body cannot certify that every joint reliability model is covered.

**Qualification:** B's wording to “kill immediately” any dynamic-criticality weight, conditional expected-completion rule or ordinary risk adaptation is too categorical if interpreted literally. The user allows substantive mature-tech adaptation. A specific reliability-preserving adaptation, model boundary or guarantee can be incremental even when it uses these tools. What fails today is an absent formulated distinction, not the use of a familiar criterion itself. Nor does a sound fixed-CPU result have to outperform a different CPU-control system at E1: parity and explicit scope are mandatory; alternative-discipline checks determine robustness and generality. No broad “reliability exhausted” conclusion follows.

## Post-seal comparison with Scientist C — generated inputs

I read C's sealed complete report. Its correction is supported. I independently inspected [edgeSLAM2's primary paper](https://tns.thss.tsinghua.edu.cn/~danyang/assets/pdf/edgeSLAM2-TMC.pdf), PARTIAL_FULL_TEXT pp.12986–12988 and12989: local mapping/loop detection precedes map streamlining/compression and edge upload; it also has event-responsive synchronization. This is real generated-object provenance, and already an application-specific joint design. I also checked [Zhang et al.'s author body](https://arxiv.org/html/2502.16495v1), PARTIAL_FULL_TEXT abstract and III-B scheduling-state passage: input processes, links and server queues appear explicitly. I did not independently verify that preprint's journal-version theorem or acceptance metadata in this audit.

C correctly distinguishes descriptor revelation, physical bytes and scheduler knowledge; a known program template need not imply known future outputs. The optional 12-row matrix tests model relevance using five mature policies, with no new mechanism; its mere feasibility is no reason to run it. “No mature insufficiency established” is acceptable as the author's reason not to nominate a method; it must not become a demand to prove all mature families inadequate before E1. A targeted model-level counterexample or a particular adaptation's falsifiable boundary could qualify, with a stated useful implication. At present C supplies no such nominated result beyond a well-supported model mismatch. Zero experimental units remain defensible.

## Final model judgment and distinguishing feasible evidence

|Required review field|Post-comparison finding|
|---|---|
|Covered claim|Dependencies, dynamic revelation, completion-aware calendars, application priorities, recovery and costly information acquisition all have mature precedents. The exact eight-assumption M0 intersection is not demonstrated to be a new contribution.|
|Remaining space|A concrete observation/provenance/reliability contract could support a useful incremental adaptation or structural model result. No report proves that mature methods solve every resulting contract.|
|Technical/model defect|D0 is internally explicit, but it cannot validate repeated-loss reliability allocation, paid feedback, generated-output availability or general runtime. A result in M0 cannot simply be relabeled as one of these application claims. No new runtime defect is asserted.|
|Resolving evidence|An independent author must nominate a precise information/action/cost or guarantee distinction and prediction against an essential strong control. Freeze application object provenance, executor contract, report transport and objective before independent Designer conditions. Synthetic grounding is acceptable for scoped E1; hardware causal claims need hardware evidence.|
|Cheapest validation|Zero-unit hand-derived causal/action and value-versus-cost boundary first; check whether a proposed effect is already predicted by passive/queue/calendar/recovery controls. Only a surviving independently admitted claim warrants a complete charged ≤12-unit shared discrimination design. Do not revive old methods or read reserved payloads.|
|Current-stage decision|**REVISE model/application specification; INCONCLUSIVE distinct V4 method opportunity. Zero submitted candidates and zero recommended new executions are justified now.** This is neither topic-wide NO-GO nor GO-CONFIRM/SCALE/SUBMISSION, and does not close an independently justified future incremental E1/E2 within the original budget/deadline.|

I do not convert the three authors' agreement into majority-vote scientific rejection. Their reports supply useful negative/coverage knowledge, and none actually submits a new mechanism to assess. If reviewers reinterpret their strict phrasing as a final-paper novelty gate, that interpretation should be rejected. Equally, relaxing an unrealistic assumption or filling unused units is not a substitute for a falsifiable claim. No executable design, new source/config or target call is approved here. No experiment units were consumed; no public V4 push occurred.
