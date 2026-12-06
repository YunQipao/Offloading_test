# V7 application/model novelty boundary — targeted primary-source update

Independent Literature Agent, 2026-12-06. Scope: literature and source inspection only. Read `V7_LITERATURE.md`, `RELATED_SOLUTIONS.md`, `simulator/v7_application_workload.py`, `research/v7/benchmark_prospective_contract.md`, and repository `AGENTS.md`. No simulator imports, target execution, training, sealed/confirmation access, method approval, or modifications outside this report. Source code and prospective contract are specifications, not validated outcomes.

## Finding

There is a plausible **incremental joint-model/adaptation opportunity**, conditional on the benchmark demonstrating causal, cost-inclusive scheduling headroom. There is no supported claim of an original algorithm yet. Multiuser offloading, dynamic compute, channel allocation, historical-state prediction, partial observations, asynchronous decisions, and even task-value-driven paid status updating are already represented in primary sources below. Their natural combination is legitimate research scope; its scientific value must come from a demonstrated interaction, useful solution or characterization, and honest cost accounting. Renaming a calendar, adding a neural network, changing objective weights, or finding no paper with identical terminology supplies none of that evidence.

The defensible current question is narrow: **When irreversible device/edge assignment controls which finite jobs subsequently compete for a shared resumable uplink and FCFS periodic CPU budgets, how much can a causal controller improve all-required flow using only delayed, physically costly reports, after its own control latency is counted?** This is an investigation boundary, not a first-in-literature statement.

## Actual search and access audit

Fresh targeted searches included both required DOIs; offloading plus preemptive transmission, delayed state, monitoring cost, periodic server availability, and partial observability. References below were opened on primary publisher, author, arXiv, university or kernel sites. Search indexing found several secondary mirrors; those were discovery aids only. The IEEE TC page failed direct opening, but a subsequent targeted search retrieved its publisher abstract and metadata. No licensed PDF was saved or redistributed.

`FULL` means the complete body was actually read; **no paper receives FULL here**. `PARTIAL` means specified body/model passages were retrieved and inspected. `ABSTRACT` and `METADATA` do not establish absent mechanisms. `INFERENCE` marks our model comparison or proposed scientific test rather than a paper's result. This targeted review is not an exhaustive novelty clearance, and it does not inherit earlier full-reading claims.

## Five nearest inspected works

### 1. Resource-constrained MEC and selective communication

Li et al., *Computation Offloading in Resource-Constrained Multi-Access Edge Computing*, IEEE TMC 23(11), 10665–10677 (2024), [DOI and university record](https://repositum.tuwien.at/handle/20.500.12708/202601?mode=full), [author-hosted paper](https://dsg.tuwien.ac.at/~sd/papers/Journal_paper_2024_SD_Computation.pdf). **PARTIAL:** pp.1–5, selected pp.8–9, especially §II task/communication model, §III objective (3), §V encoder/scheduler passages.

It already couples multiple devices/edges, atomic local/edge assignment, communication allocation, energy constraints, and delay. SMDRL encodes partial observations and selects communicating agents using TopK. Resource-constrained coordination and selective information sharing are therefore occupied claims. Its inspected compute delay is cycles/frequency; subchannels use fading-dependent rates; returned-data delay is neglected. The inspected model does not supply V7's consumption-dependent periodic CPU residual state, finite resumable-upload scheduling, or explicit report CPU work and actual-byte queues. That is a scoped difference, not proof of absence throughout the literature. Essential comparison: a legal same-information communication-aware offloading adaptation, without inheriting its reported guarantees.

### 2. Dynamic compute, FCFS, historical prediction and offloading

Sohaib, Jeon and Yu, *Hybrid Online–Offline Learning for Task Offloading in Mobile Edge Computing Systems*, [author preprint v2](https://arxiv.org/html/2402.11743v2). **PARTIAL:** §II-A–C, §III-A/B, selected §IV and computation-delay formula passages; not a full algorithm/proof audit. Journal DOI 10.1109/TWC.2023.3335362 is inherited from the starting inventory, not freshly publisher-mapped here.

This is a particularly close model ancestor: random multiuser tasks, multiple servers/channels, atomic assignment, FIFO queues and general piecewise time-varying server compute capability. A history-based DNN predicts delay for online DRL; the signaling procedure requests capability history, queue work and rate from nearby servers. Consequently dynamic service plus queue prediction plus learned placement is already covered. An exogenous periodic compute calendar fits naturally within general time-varying service. The inspected model assigns server/channel on arrival; it does not establish joint revisable ordering among unfinished uploads on one shared airtime resource. V7 must substantiate its residual-budget/action interaction and delayed physical telemetry costs, not merely substitute a periodic rate into this framework. Selected-route regression accuracy alone cannot establish that improvement.

### 3. Packet-progress-aware local/offload delay scheduling

Liu, Mao, Zhang and Letaief, *Delay-Optimal Computation Task Scheduling for Mobile-Edge Computing Systems*, ISIT 2016, [primary preprint](https://arxiv.org/pdf/1604.07525), [publication DOI metadata](https://arxiv.org/abs/1604.07525), DOI 10.1109/ISIT.2016.7541539. **PARTIAL:** pp.1–3, §II–III task buffer, local CPU state, transmission-unit packet progress, and stochastic scheduling formulation.

The two-timescale placement/transmission issue is old: queued jobs may enter local CPU or transmission, while input packets advance under channel conditions. Its MDP state includes queue length, transmission progress and local execution progress. Hence retaining unfinished upload work is not itself a novelty. The inspected system concerns one device with concurrent multicore remote execution and constant result-feedback delay. V7 instead has multiple users competing for airtime and finite FCFS budget-limited edges. A modern joint policy must beat a fair queue/progress-aware adaptation; comparison only with FIFO transmission would understate mature alternatives. This paper does not demonstrate arbitrary multi-job upload switching in V7's action space.

### 4. Decision-oriented status updates jointly with offloading

Qi et al., *Update for Decisions, Not Freshness: Goal-Oriented Status Updating and Selective Offloading at the Network Edge*, [arXiv:2609.01082v1](https://arxiv.org/html/2609.01082v1), submitted 1 September 2026; preprint status, not a verified journal publication. **PARTIAL:** introduction, §III-A–D model/observations/events/objective, selected §IV-F and update-cost definitions.

CoSMO already combines FCFS local/remote execution, delayed cached remote status, asymmetric observations, asynchronous task/update events, and joint update/offloading decisions. Its updater chooses send/no-send and next interval; routing includes rejection. Update cost is charged per semantic dimension in a net-utility objective. Broad claims of “value of information for offloading,” “costly delayed telemetry,” or “asynchronous joint status/offload learning” are therefore unsafe. V7's all-required finite-flow objective, consumption-dependent caps, resumable shared-upload selection and reports consuming actual modeled CPU/bytes provide narrower potential differences. V7 currently has fixed periodic reporting: treating telemetry cost correctly does **not** mean it optimizes sensing. New update-control rights would require a separate model/API gate. No performance number or guarantee transfers from CoSMO.

### 5. Stale broadcast information and lightweight predictive adaptation

Hamid, Boujelben and Zarai, *Exploiting and Mitigating Staleness in Distributed Edge Offloading via Predictive Load Awareness*, Network 6(3), 69 (28 August 2026), [publisher body/DOI 10.3390/network6030069](https://www.mdpi.com/2673-8732/6/3/69). **PARTIAL:** §3 network/load, delay/broadcast and objective definitions; §4 local state and predictive asynchronous server selection; selected discussion.

Periodic delayed broadcasts, asynchronous server selection and lightweight EWM/AR/Kalman load prediction are explicit. Thus “stale information plus prediction” is insufficient originality. The model uses aggregate assigned demand, server-load QoE and migration decisions, rather than V7's finite job CPU/upload queue mechanics and irreversible placement. It is closer on information than on scheduling. An equal-history filter/forecast baseline is essential; predictive sophistication must earn its cost. The paper's equilibrium/convergence setting and simultaneous-agent effects should not be imported as V7 mean-flow guarantees.

## Required mature and system neighbors

**DROO.** Huang, Bi and Zhang, [author preprint](https://arxiv.org/pdf/1808.01977), DOI 10.1109/TMC.2019.2928811. **PARTIAL:** pp.1–4, §3.2–3.4 and framework description. It jointly handles binary local/offload decisions and continuous airtime under wireless power, maximizing processed data. Edge computation and result download are explicitly neglected. Learned discrete candidates followed by numerical allocation are mature; importing this template is adaptation. Finite flow queues and report costs require a changed model and fresh evidence.

**LyDROO.** Bi et al., [primary preprint](https://arxiv.org/html/2010.01370v3), DOI 10.1109/TWC.2021.3085319. **PARTIAL:** §II queue, binary mode and TDMA equations; §III overview and actor/optimizer description. Causal stochastic arrivals/channels, coupled queues, shared airtime, and drift-guided learning/optimization are covered. Stability/throughput under average power is different from finite all-required flow. Queue stability alone neither optimizes individual completion time nor proves V7 drain behavior. Use a derived legal adaptation, not borrowed optimality language.

**Collaborative asynchronous TC2026.** Luo et al., *Collaborative Asynchronous Task Scheduling and Resource Allocation in Dynamic Heterogeneous Edge Computing Systems*, [IEEE publisher abstract](https://ieeexplore.ieee.org/abstract/document/11724593), DOI 10.1109/TC.2026.3741599, early access 7 October 2026, pp.1–14. **ABSTRACT/METADATA:** publisher search extract; body inaccessible through direct open. OATS combines trajectory, task offloading and resource allocation through PPO, dueling DQN and bisection with asynchronous multiscale coupling and delayed reward. Asynchronous joint hybrid optimization is occupied broadly. Its abstract cannot establish its exact preemption, observation, report-cost or quota model; narrower differentiation remains unverified.

**CPU limits.** Shetty et al., *CPU-Limits kill Performance: Time to rethink Resource Control*, SoCC 2025 vision paper, [author PDF](https://sarthak-chakraborty.github.io/publications/YAAS_SoCC25.pdf), DOI 10.1145/3772052.3772219. **PARTIAL:** pp.1–4, quota/throttling description and illustrative queue schedules; selected YAAS discussion on p.6. It supports the systems relevance of throttling and latency, and challenges the necessity of limits for latency-sensitive services. It does not calibrate V7's devices, phase distribution or service guarantee. V7 may investigate tenant decisions under a fixed imposed cap, but cannot claim that cap is an optimal operator choice or real deployment law.

[Linux CFS bandwidth documentation](https://docs.kernel.org/scheduler/sched-bwc.html). **PARTIAL:** opening, management, slice/statistics and hierarchy passages. Quota is a limit on consumption, with runtime transferred to CPU-local silos; statistics expose throttling aggregates. It is not guaranteed first-Q execution in each period, nor a tenant-visible exact remaining-credit oracle. No physical quota experiment was performed in this review.

Additional inspected discovery: Deng, Yu and Yuan, [*Task Offloading Optimization ... Uncertain Processing Cycles and Intermittent Communications*](https://arxiv.org/pdf/2309.04204), **PARTIAL**, pp.1–3, §4.1–4.4. D2D task/helper assignment with uncertain compute and intermittent contacts is covered; the first-contact preparation-capacity and success-probability objective differs from V7's persistent shared-upload/CPU queue evolution. This is an uncertainty neighbor, not the closest comparator.

## Can the periodic cap be reduced to an availability calendar?

**INFERENCE from the specified ideal-bucket semantics; not a checked theorem about the simulator.** Distinguish three models:

1. An externally specified on/off server calendar is simply time-varying availability. Substituting that calendar into standard joint scheduling is a model instance, with limited standalone novelty.
2. A periodically replenished CPU consumption budget has residual credit `b(t)=Q−CPU_consumed_since_reset`, bounded at zero and reset at period boundaries. If work and reports consume credit only when served, their arrival/idling changes the time credit is exhausted. Known phase therefore does not in general make the entire on/off calendar exogenous. Under continuous saturation and deterministic consumption, it can collapse to a fixed service pattern; for a fixed candidate schedule, its future service can be calculated by ordinary budget-aware simulation.
3. Hidden phase and delayed observations add belief/state-estimation uncertainty. They do not make the known periodicity itself novel. Distinguish uncertainty about reset phase, residual workload, and consumption already incurred. Evidence must show which uncertainty changes a feasible decision.

Thus a phase-aware budget/queue predictor and reservation/EFT scheduler are mandatory scientific challenges. If those attain the relevant finite optimum, the current model has exposed a useful simple solution, not a reason to add learning. No privileged Linux inference or replacement of a cap by promised service is justified.

## Specific remaining opportunities and falsifiers

These are questions to inform later independent Scientists **after benchmark readiness**, not admitted methods or launch instructions.

|Opportunity|What must be scientifically different|Cheapest discriminating evidence / falsifier|
|---|---|---|
|Placement–upload interaction|A location decision changes the value of later upload ordering, through shared airtime and downstream budget/FCFS queues|A legal small exact anchor and same-information placement-only, ordering-only, separate and joint contrasts. If mature separate scheduling matches joint, retain that negative result.|
|Residual-credit inference|Delivered history permits useful causal discrimination that average service and age alone miss|Matched-history phase-agnostic versus phase/budget-belief reference; no hidden phase/credit features. If uncertainty cannot alter route/order or costs erase benefit, reject this opportunity.|
|Physical cost coupling|Reports and commands consume constrained CPU/network/clock service and change the best feasible task decision|Account actual resource path and waiting, compare the same legal controller under prescribed costs; do not infer deployable benefit from free-information or oracle gaps. Fixed reporting permits response to cost, not active sensing claims.|
|Application pair structure|Input/work/result combinations change which resource limits end-to-end completion and which joint actions are useful|Preserve measured pairs, MobileNet primary and Gray negative control; explain input-versus-compute waiting and choices. Uniform synthetic mark frequencies and reference-host scaling cannot establish population prevalence.|

The MobileNet marks change input size substantially while using roughly similar measured warm compute and a fixed 4000-byte result; Gray uses a much larger fixed result with very small warm compute. These are application-grounded synthetic task contracts, not measured phone/edge ratios or wireless traces. Their role is to test resource interaction, not establish algorithm novelty. Changing mark weights or scales to favor a policy would not create a contribution.

## Boundary for the next gate

**Covered claim:** ordinary joint offloading/resource scheduling, packet-progress state, dynamic FCFS compute, historical prediction, stale broadcast adaptation, and decision-oriented costly updating.

**Remaining space:** a useful incremental causal solution/characterization for assignment plus resumable shared-upload ordering under consumption-dependent periodic caps and fully accounted delayed telemetry/control. Distinct rights and objectives must be stated explicitly.

**Technical/model risk:** exogenous-calendar substitution, hidden-state leakage, conflating fixed report overhead with sensing optimization, and mistaking action-space access for algorithm gain. Costly decisions and return delivery can make all-local or simple decomposition sufficient.

**Resolving evidence:** independently checked legal action/observation/cost semantics; demonstrable simultaneous upload alternatives; finite exact or tight reference anchors; mature equal-information baselines; factor contrasts and retained negative controls. Two development worlds remain diagnostics.

**Cheapest validation:** the already prospective benchmark gate and structural anchors, without new methods, training or parameter search. No additional execution is approved by this report.

**Current-stage decision:** **CONDITIONAL support for completing benchmark/model validation; novelty remains unproven and no method admission is issued.** A meaningful natural coupling can warrant incremental research without a breakthrough in every component. If usable headroom survives mature controls, four later Scientists should formulate distinct falsifiable hypotheses around the specific opportunities above; none should claim originality merely from shared weights, generic RL/optimization composition, or the new application name.
