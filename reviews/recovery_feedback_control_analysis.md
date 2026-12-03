# Independent matched-feedback control analysis

## Scope and order of evidence

Read Z raw result/config first, then independently read paired H raw result/config/final_record/code_manifest and compare physical traces before reading `research/recovery_A_feedback_control.md`. No target source import/execution, simulator, tests, server calls, new physics units, source/config/raw changes or subagents. Only this separate report written; earlier online analysis remains unchanged.

Distinct local analysis CPU portions: initial Z read .056791s; H/Z raw hash/identity/pair/action inspection .250987s; post-preregistration detailed trace inspection .224647s; pending-state/first-divergence inspection .226695s; Z closure/metric recomputation .056270s. Total **.815390 CPU seconds**, separate from earlier .818091s charged analysis. These are read-only calculations, not environment evaluation units.

## Integrity and matched input checks

All16 H/Z final-record declared raw_hashes independently recomputed without mismatch. Canonical manifest, label-excluded config hash and identity agree. Frozen source SHA256 `49306ff48939194ba6680f20521a5d9e039f5da0f27f0e5d330f7fee12b1abbb`, manifest `83cc181151afe685a0127b0b60a5a766f9db89fff0fb359ff67e315c15f9ad42` throughout. Paired configs have same seed and substantive payload except feedback_delay .08→0; case/hypothesis/label distinguish the diagnostic. Task traces are byte-identical by ID, including actual CPU/propagation, and physical rate histories agree on their entire common absolute-time prefixes. No retuning/version change evidenced.

Each Z run COMPLETE,30 tasks/bindings/CPU starts/completions. Independently recomputed flow sum and absolute misses agree. Input+header bytes equal upload bytes; feedback256B×3 per remote task, generated and received counts close; zero extra delay still leaves downlink serialization, with received=down_end. This diagnostic retains the frozen model's correctness/overhead limitations documented in the original analysis.

## Paired outcomes and exact action comparisons

Mean is CPU-completion flow seconds, not output delivery latency. Completion equality below means exact entire recorded task-completion dictionary equality, not rounded means.

|Pair/method|H misses,mean|Z misses,mean|Changed task routes|Completion vectors equal?|Planning calls H→Z|
|---|---|---|---|---|---|
|1 G|6,.729308903|6,.729308903|29|Yes|30→30|
|1 P|6,.718231346|6,.718231346|29|Yes|57→57|
|1 S|5,.710198126|5,.710198126|none|Yes|30→30|
|1 I|7,.725782903|7,.725782903|none|Yes|57→57|
|2 G|14,1.059072690|14,1.059072690|none|Yes|30→30|
|2 P|7,.817407849|7,.817407849|11,12|Yes|105→106|
|2 S|7,.864582940|7,.864582940|none|Yes|79→79|
|2 I|7,.845026920|7,.835256275|12,13|No: only12|98→100|

Exact binding dictionaries and (decision clock,action) sequences match in1S,1I,2G,2S. They differ for1G,1P,2P,2I. Accepted binding times nevertheless match within1e-8 for every task in all eight pairs. All task CPU completion times match exactly in seven pairs. In pair2I only task12 completion changes, from4.736706468140439 to4.443587138350728, a .293119329789711s improvement. Dividing by30 gives mean reduction .009770644326324s, **1.156252%**, with7 misses unchanged. This is one task's contribution in one matched episode, not30 independent positive observations.

## Causal explanation from the first route divergences

There is no different action under an identical full observation hash in any H/Z pair. That is expected for the unchanged deterministic policy. The relevant causal comparison holds exogenous physical input and past bindings constant until different received information changes a subsequent action; it must not pretend the full public histories remain identical after altering feedback delivery.

Pair2I provides a clear bounded example. At t=3.947733138350728, H and Z have identical released jobs, current/past link history and prior bindings. Task9 on edge1 physically finished at3.9211919324083326. Its finish feedback finishes serialization at3.9217039324083327, received then in Z, but only at4.001703932408333 in H. Thus Z already has task9's positive finish confirmation while H does not. Task11 occupies edge2 from3.859206468140439 to4.360456468140439; its ready/start confirmations have reached both controllers by this decision.

H-I chooses task12→edge2; Z-I chooses task12→edge1. Same upload starts3.9478331383507284 and ends4.057337138350729; physical receiver ready=4.067337138350728. In H, task12 waits for task11 until4.360456468140439, then consumes .37625s CPU, finishing4.736706468140439. In Z, edge1 is free, task12 starts at ready and finishes4.443587138350728. Task13 later uses the other edge but finishes identically at5.166180876731935. This directly traces the entire measured sum-flow difference to a feedback-age-dependent routing decision and subsequent CPU wait.

The first-scenario projection alone happens to show task9 finishing at3.9211919324083326 even in H, but H's other CPU-uncertainty scenarios lack the fixed finish confirmation. The selected worst forecast changes from11.524441417826 to11.011330088036 across H/Z action choices. Therefore the effect is not merely earlier sender triggering or a t=0 disagreement between methods: the task12 decision occurs at the same release clock and uses a newly available timestamp to fix uncertain CPU-calendar debt. The endpoint approximation remains a heuristic; this trace does not establish calibrated posterior or robust bounds.

Other action effects have zero completion value here. Pair1 G/P first differ on task29 at63.16565705512605: H lacks task28 finish confirmation and chooses edge2; Z has it and chooses edge1. Pair2 P first differs on task11 at3.7556024681404394: H lacks task9 finish confirmation and chooses edge2, Z chooses edge1; task12 later swaps as well. The workers are symmetric enough for these route changes to leave all task completions unchanged. These are genuine age-dependent control changes but not performance gains. S has no binding/completion change in either matched pair. Extra planning calls in2P/2I alone are not evidence of algorithm benefit.

## Preregistered interpretation and recommendation

The preregistered sole question is whether feedback age can affect control under CPU error25%, with matched H seeds/tasks/rates and no method change. The results answer **yes in this finite synthetic model**: several route changes occur and pair2I has a fully traceable nonzero CPU-flow cost from delayed confirmation. Earlier D/N invariance under zero CPU error therefore must not be generalized into global feedback-age irrelevance. The Z experiment identifies the delay intervention at the two fixed uncertain-CPU conditions. It does not identify a population-average interaction or prove CPU error is necessary, because the zero-error D/N conditions use different seeds than H/Z.

This is useful causal clarification rather than a rescue of the method. Original H failure remains: S improves H1 by1miss but harms H2 flow5.7713% at equal misses, violating its5% nonharm condition; I supplies no original H positive condition. Z-I also remains worse than Z-P at equal7miss, by2.18354% mean flow; Z1-I remains7 versus P's6miss. S/P outcomes and their original tradeoff are unchanged. The new age sensitivity supplies neither I superiority over P/S nor a new algorithmic novelty claim.

Current recommendation: **REVISE / INCONCLUSIVE for method advancement; retain a narrow positive causal finding worth conceptual investigation and fresh independent novelty review.** No automatic GO-RESEARCH, no automatic additional runs. Six-field assessment: (1) covered claim is feedback-age-dependent finite calendar routing and one task's waiting cost; (2) remaining space is a structural account of when uncertainty debt changes useful actions; (3) no new raw integrity defect detected, but endpoint/scaling/overhead/output omissions persist; (4) resolving evidence for research value is an independently reviewed mechanism/nearest-work distinction, not this isolated gain; (5) cheapest next work is a read-only mathematical explanation of the documented calendar threshold and why P/S already avoid any aggregate age cost here; (6) final stage decision remains director plus fresh independent reviewers.

Measured Z planner CPU/wall seconds remain separate from fixed .1ms modeled accepted-binding delay. For2I host planner wall=.034630629s with100 calls versus only .003s fixed binding delay; H2I wall=.034054007s with98 calls. These timings cannot simply be added to flow, and a .293119s single-task modeled gain is not a deployment net-benefit measurement. No task-level confidence intervals, p-values, P95, real occurrence frequency or end-to-end delivery claims are warranted.
