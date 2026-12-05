# V6 fresh final Reviewer A — novelty and scientific value

PRIVATE. Preliminary evidence checkpoint, 2026-12-05. Final stage recommendation is deliberately pending the three complete PPO training records and all 43 preregistered offline/downstream evaluation records. This report does not authorize target execution, confirmation, scale, publication or method changes.

## Independence and actual reading order

I first read `AGENTS.md`, then current primary implementation and its model/runner contracts: `simulator/v6_workload.py`, `simulator/v6_env.py`, `methods/v6_features.py`, `baselines/v6_policies.py`, `methods/v6_ppo.py`, `methods/v6_supervised.py`, `methods/v6_hybrid.py`, and the collection/fit/PPO/evaluation portions of `scripts/v6_entry.py`. I read the three frozen80-episode pending configs and completed fit configs. I inspected inherited V5 physical reset, CPU service, observation, validity and invocation timing methods as text. Runner inspection was contract/source-interface scoped, not an independent complete infrastructure certification.

Before reading another agent's analysis, I directly parsed every completed baseline result/config/final record (32 OPERATIONAL,16 STRUCTURAL), all12 dataset results and coverage, the actual two-episode PPO probe and MLP probe, and all four final supervised fit manifests/receipts. The 48 baseline result/config/resource-attestation hashes match their final records; records show SUCCEEDED, complete counts, unchanged executed source/inputs. Nine relevant current source files byte-match the immutable MLP-fit snapshot. This is a bounded integrity check, not a hostile-code or full-file audit. No source import, model load/prediction, training, replay, simulator execution, package setup, server call or active training log was performed.

I then independently searched/read the three primary sources below. Only afterwards I read `work/v6/post_probe_design.md`, `work/v6/full_ppo_freeze.md`, `work/v6/runtime_literature_update.md`, and `work/v6/literature.md`. A Director message relayed Reviewer B's timing/statistics cautions after my source/raw-first checkpoint. No sealed/reserved confirmation values or directory contents have been read. Context separation shares a filesystem and is procedural, not OS isolation. Only this assigned report is written. Provider/search/edit/data-processing CPU is unmetered, not zero.

## Primary nearest-work check

This is a targeted two-paper plus one official-document check, not a field resurvey or novelty clearance. Access below means actual specified body portions; no paper is claimed read in full.

1. **Sohaib, Jeon and Yu, Hybrid Online–Offline Learning for Task Offloading in Mobile Edge Computing Systems**, DOI [10.1109/TWC.2023.3335362](https://doi.org/10.1109/TWC.2023.3335362). Title/authors/related journal DOI verified from the [official arXiv record](https://arxiv.org/abs/2402.11743), v2,27February2024; publication-year labels differ between online/journal metadata, so no new issue-date claim is needed. **PARTIAL_FULL_TEXT**, [author preprint](https://arxiv.org/pdf/2402.11743), printed pp3–6 and10–11: network/FIFO model, §§III-A/B, eqs13–16, evaluation/training setup. It already learns completed chosen-task delay from task/channel/queue/history inputs and inserts predictions in online offloading. **INFERENCE:** neural completion prediction plus routing is occupied. V6's hidden quota supply and fully paid timing contract are narrower candidate differences; this read cannot clear their originality. The paper is the closest concrete collision for the current supervised substitution.

2. **Li et al., Computation Offloading in Resource-Constrained Multi-Access Edge Computing**, IEEE TMC23(11),10665–10677, DOI [10.1109/TMC.2024.3383041](https://doi.org/10.1109/TMC.2024.3383041). Metadata/DOI verified in the [author-hosted paper](https://dsg.tuwien.ac.at/~sd/papers/Journal_paper_2024_SD_Computation.pdf) and institutional record. **PARTIAL_FULL_TEXT**, printed pp10665–10668: contributions, resource/communication model and offloading constraints. It combines distributed learned offloading/resource allocation and restricted communication. Its inspected formulation uses processing rates and neglects result-transfer time. **INFERENCE:** resource scarcity, partial communication and learned joint control are not new. V6's mandatory result completion, FCFS periodic cap and paid stale observation/control are specific differences to test, not a complete contribution by enumeration.

3. **Linux kernel, [CFS Bandwidth Control](https://docs.kernel.org/scheduler/sched-bwc.html)**, living official documentation, no DOI. **PARTIAL_FULL_TEXT**, opening, Management, Statistics, Hierarchy and Quota Caveats (HTML lines8–12,27–65,66–102). Quota/period throttling is real; per-CPU slices, hierarchy and residual bursts complicate an ideal reset model. **INFERENCE:** V6 has a defensible idealized temporal-cap question, but currently no Linux fidelity or deployment-frequency evidence. The document does not provide a guaranteed lower service rate under arbitrary host contention.

The pre-existing literature reports contain additional closer uncertainty/masked-learning works and unresolved access levels. I did not replace their qualified access claims with a false universal originality certificate. A small MLP or PPO can supply useful incremental problem/method/cost evidence without a new neural architecture. Conversely, familiar architecture plus more state factors is insufficient by itself.

## What the implementation actually tests

There are20 users,3 shared edge workers,40 required independent jobs, one event release and one background release per user, paid descriptor/command/ACK/report/input/result paths and fixed FCFS service. A/B/C/D cross constant/Markov radio with smooth/periodic CPU; host supply is fixed1. Phases and realized work/radio are evaluator-private. The shared full-batch interface and virtual commitments give every method the same location rights; all use the same mature scalar upload/idle rule. Thus the learned action is **location control conditional on a common radio rule**, not a newly learned joint radio scheduler.

The causal distinction is plausible: upload arrival time determines which part of a periodic CPU window a request encounters. But this familiar compositional coupling must have exploitable value beyond average-rate queueing and competent separate temporal approximations. A nonzero four-cell interaction for a fixed policy establishes neither an optimality gap nor that learning captures the interaction.

The source keeps reward/evaluator evidence outside the deployment callback, and PPO weights stay fixed during each episode. Completed reward equals all-job flow, with gamma1; censored episodes are rejected for complete-return updates. Supervised rows use only the physically committed chosen route and usable completion minus decision time; absent counterfactuals are not fabricated. These are appropriate safeguards.

The predictor has24 route features. The PPO actor also consumes route features; its16 global features feed the critic only. CPU executor mode and radio regime are not explicit route inputs; history is compressed into delivered reports/debts, and there is no recurrent latent-state inference. Such a representation can miss useful information early in an episode. This limits the tested model, not all lawful learning. Log-target squared-error regression is also a prediction surrogate rather than direct expected all-job-flow minimization. Selected-route prediction under the logging controller does not identify outcomes under all alternative future queue interactions.

## Completed raw evidence before final learning evaluations

All48 baseline episodes and all12 data episodes completed. Training has320 observed chosen-route rows from8 independent episodes, route counts197/48/30/45; accuracy has160 rows from4 other episodes. There is no censoring in these actual datasets, so survivor bias is presently a methodological risk rather than an observed missing-data loss. Action/queue coverage is still sparse and selected-route distribution shift remains.

The full MLP genuinely trained:20 epochs,100 gradients,6400 sample presentations, finite parameter delta1.7355569003, standardized log training loss1.1147783→0.2046366, export discrepancy2.03e-7. Its whole target receipt is3.912355CPU seconds and303165440-byte peakRSS; the4-gradient probe used4.489523CPU seconds. The probe is slower in whole-process time, illustrating import/startup variation rather than a scaling law. Mean/EWMA/ridge also actually fit; their target CPU is0.262301/0.211459/0.216491s. None of this establishes held-out accuracy or routing improvement.

The actual PPO probe completed2 episodes,1024 public steps,10229 microticks,80 location factors,32 optimizer steps and finite nonzero actor/critic movement. Target CPU22.633826s, peakRSS324296704bytes.966 of1024 decisions were NOP batches. Returns0.750075/0.894475 seconds are pre-update training outcomes on different worlds/regimes, not a learning curve or independent policy comparison. The final80-episode ×3 training schedule is frozen before development result selection. Final training results remain pending here.

### Factor and simple-alternative value

For fixed5ms AVG_EFT, I=J(D)−J(C)−J(B)+J(A) is7.225/4.1ms across development streams1/2. For SEPARATE it is6.5/5.9ms. These support policy-dependent temporal interaction in this synthetic model, not frequency in deployment or a universally beneficial joint mechanism.

|Fixed5ms paired comparison (lower flow is better)|Stream1|Stream2|
|---|---:|---:|
|AVG_EFT minus SEPARATE, A|0|0|
|AVG_EFT minus SEPARATE, B|0|0|
|AVG_EFT minus SEPARATE, C|0.075ms|7.775ms|
|AVG_EFT minus SEPARATE, D|0.8ms|5.975ms|

Operational D results are AVG_EFT167.675/163.825ms, SEPARATE168/159.05ms and ALL_LOCAL168.75/163.85ms. One stream's periodic approximation loses slightly; the other helps. ALL_LOCAL is a substantive competitor, not a straw man. In stable smooth A and variable smooth B, the operational average-aware rules often lose slightly to local execution. CPU_ONLY generally over-offloads and loses, with exceptions in stream2 periodic cells. Its inferiority cannot prove temporal joint novelty because this ablation ignores network costs rather than constituting a competent separate temporal solver.

Operational callback delay means are roughly3.7–4.3ms for the existing controls, with individual maxima5–12ms. These include snapshot/common feature/control work. Fixed-minus-actual comparisons can change actions because previous delay is itself a feature; they are total clock effects, not an additive estimate of inference alone. The source's PPO evaluation also executes its critic and records training-shaped decision tensors within the timed callback. Eventual cost comparisons describe that instrumented implementation and must not be called an inherent lower bound on RL inference cost.

## Failure attribution and pending final gate

No current evidence establishes scientific failure of the broad quota/network topic. Nor does completion of gradients establish success. A poor final result can reflect the specific algorithm/representation, selected-route prediction under queue shift, finite training, the synthetic workload's strong local alternative, or implementation overhead. It must be assigned to the observed scope rather than retroactively conflated with universal impossibility or lack of novelty.

The inherited raw field `cpu_start_ms` is set on FCFS dequeue before checking a blocked bucket; it is not guaranteed first positive execution. Smooth-mode reset/discard statistics are not quota-capacity measurements. These source-level semantics matter for mechanism explanations, although mean usable flow remains the primary result. No source repair or retuning is proposed/approved by this review.

**Pending:** inspect the actual3 final PPO raws and43 offline/downstream evaluation raws first, then check any new analysis against them. Report all replicate outcomes, not a best seed. The three training replicates vary initialization AND training worlds, so their spread is joint training-run variation. PPO currently has one development world; MLP has two development worlds and one trained initialization. Jobs within a shared episode are not independent policy replications.

A-QN1 remains an interpretable bounded research question awaiting those outputs; no GO-CONFIRM, GO-SCALE or TMC readiness is issued here. C-WSC stays dormant/read-only because no fresh admission or complete application/resource contract follows from this audit. A final six-field decision will be appended only after the missing evidence is available.

## Addendum — all three completed PPO training raws, before learned evaluations

After the Director's complete-training handoff I first read the actual `results/v6/raw/V6_PPO_FULL_INIT_{1,2,3}/{result.json,config.json,final_record.json,progress.jsonl}`. I byte-hashed each result/config/progress/final checkpoint against its stored receipt, without loading checkpoints. All three show SUCCEEDED,80 complete episodes, no truncation, one final checkpoint, complete counters, unchanged input/source/config snapshots, and source99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0. No newer learned analysis or active evaluation result was read first. No model call occurred.

|Training run|Public steps|Optimizer steps|Actor delta L2|Target CPU seconds|PeakRSS bytes|
|---|---:|---:|---:|---:|---:|
|INIT_1|40711|1300|3.300809|695.326229|329633792|
|INIT_2|40820|1308|3.069803|709.506772|330125312|
|INIT_3|40995|1312|3.857081|704.862532|330194944|

Actual full training totals240 episodes,122526 public steps,3920 optimizer steps and2109.695533 targetCPU seconds, excluding separately accounted probe/parent/setup work. This is genuine completed CPU PPO training, not a source-only promise or an incomplete tiny update. Each run has20 complete rollout updates and3200 route factors. Training curves were read in full. First16→last16 episode mean-flow averages are542.694→189.823ms,620.397→205.942ms and549.850→186.166ms; the public A/B/C/D composition is balanced within these blocks. These are descriptive on-policy changes while both worlds and policy evolve. They suggest that learning improved sampled training behavior; they are neither paired held-out gains nor convergence certification.

Approximate conditional entropy falls from1.8568→0.3527,1.9870→0.6224 and1.8379→0.0834 across first/last update summaries, and value losses fall. All parameter movements are finite/nonzero. An adverse later evaluation therefore cannot be reported as “PPO was not actually trained.” It can only support a result for the frozen80-episode configuration, representation, stochastic evaluation rule and instrumented implementation. It would not establish failure after arbitrary convergence or impossibility of a better learning method.

The three frozen training replicates jointly vary initialization and training-world namespace. The second is not a same-world initialization repeat. No further starts, schedule extension, greedy-policy switch or checkpoint selection is proposed. The43 learned evaluations remain unavailable at this checkpoint; final stage decision remains pending.

## Final addendum — all43 actual learned evaluation raws and stage decision

The Director supplied completion, not metric rankings. Before reading any new learned-result analysis, I directly parsed all20 `V6_OFFLINE_{ZERO_FIT,MEAN,EWMA,RIDGE,MLP}_{A,B,C,D}_1` records, all8 MLP downstream records, all3 statistical D1 records and all12 PPO downstream records. I inspected config, actual result, execution contract, final receipt, resident startup, decisions, completed per-job destinations and controller evidence. For all43, config/result/input-manifest/attestation byte hashes match receipts; status SUCCEEDED, complete counts, unchanged source/input/config and source99f agree. Every downstream declared model/metadata input also byte-matches its frozen source artifact. No model import/load/forward, physics, replay, server or seal access occurred. No new peer/root learned analysis was needed for this conclusion.

All23 physical downstream episodes completed all40 jobs; all20 offline evaluations score the same160 completed chosen-route rows in four distinct episodes, with zero censoring and no physical replay. These are real, final evaluated weights. Earlier “pending” text remains the chronological evidence trail and is superseded by this addendum.

### Final offline accuracy check

Each cell is MAE / RMSE, milliseconds. Final columns are equal-episode mean MAE and pooled160-row RMSE; every episode has40 rows, so row-weighted MAE is identical here.

|Frozen scorer|A|B|C|D|Mean MAE|Pooled RMSE|
|---|---:|---:|---:|---:|---:|---:|
|ZERO_FIT|111.499 /223.954|103.305 /215.568|81.509 /162.188|70.474 /136.232|91.697|188.075|
|MEAN|168.272 /310.239|108.072 /178.807|106.007 /181.979|137.442 /228.855|129.948|231.144|
|EWMA|205.663 /422.729|139.930 /251.278|91.767 /151.166|91.979 /147.951|132.335|267.667|
|RIDGE|80.906 /160.432|72.065 /124.931|49.508 /103.188|49.337 /83.626|62.954|121.436|
|MLP|122.393 /261.473|91.431 /186.186|56.374 /114.190|48.908 /81.541|79.777|175.158|

Ridge beats MLP on aggregate and in A/B/C; MLP narrowly wins D accuracy. MLP improves aggregate error over zero-fit, but loses A. This is useful evidence that cheap fitted prediction can improve chosen-route accuracy; it does not show that a nonlinear model is needed, that unchosen routes are accurate, or that a predictive controller improves flow. Mean/EWMA are honest negative simple statistical controls. Since all labels complete, observed degradation cannot be blamed on actual censoring in this data.

### Final matched downstream check

Mean usable flow, milliseconds; lower is better. All four controls are included, so the best mature control is visible per cell. A dash is unallocated, not failure or missing-result deletion.

|World/cell|ALL_LOCAL|AVG_EFT|CPU_ONLY|SEPARATE|MLP|PPO_1|PPO_2|PPO_3|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|DEV1 A|168.725|169.650|178.675|169.675|168.925|169.950|181.575|169.875|
|DEV1 B|168.725|169.225|187.325|169.325|169.100|169.850|184.400|169.800|
|DEV1 C|168.725|161.100|163.475|165.625|168.900|169.900|179.100|170.050|
|DEV1 D|168.750|167.675|174.025|168.000|168.900|170.000|179.275|169.800|
|DEV2 A|163.825|164.600|170.400|164.300|163.925|—|—|—|
|DEV2 B|163.850|163.875|171.900|163.875|163.925|—|—|—|
|DEV2 C|163.875|160.250|153.825|153.475|164.075|—|—|—|
|DEV2 D|163.850|163.825|159.250|159.050|163.975|—|—|—|

MLP chooses0 offloads in all8 cells and loses slightly to ALL_LOCAL in every cell. It misses the periodic CPU opportunity exploited by mature controls, most visibly DEV2 C (164.075 versus153.475ms). It occasionally improves AVG_EFT in smooth cells because local execution is a strong alternative, but that is not a gain over the stronger local control. A headline choosing only AVG_EFT would be misleading.

PPO_1 and PPO_3 choose0 offloads in all4 cells, while PPO_2 chooses3 in all4. Every PPO cell is worse than its best mature control, and every cell is worse than ALL_LOCAL. PPO_1/3 behavior is near the simple local alternative; it provides no positive evidence of quota/network exploitation. PPO_2's extra offloads hurt rather than producing a hidden joint advantage. The3 trajectories are training-run replicates, not3 independent development worlds, and cannot be pooled with within-world jobs as large-n evidence.

|Additional downstream D/DEV1 scorer|Mean flow ms|Offloaded jobs|
|---|---:|---:|
|MEAN|168.975|0|
|EWMA|168.825|0|
|RIDGE|167.850|1|
|MLP|168.900|0|
|AVG_EFT reference|167.675|1|

Ridge's improved accuracy and D1 result are worth preserving. It improves the other fitted scorers in that cell but does not beat AVG_EFT; this single cell cannot establish global superiority or a publishable new method. No best-initialization selection, greedy PPO replacement or extra training is used to rescue the result.

### Actual decision cost and startup check

The whole target CPU receipt includes imports, resident setup and simulation; it is not inference time. Resident setup occurs before the traffic epoch and is reported separately, not inserted into flow. Timed decision work includes snapshot/features/common radio/schema, and PPO additionally runs the current evaluation critic/recording path. The following are ranges across allocated cells; p95 uses nearest-rank per-episode decision samples.

|Frozen implementation|Mean applied delay ms|Per-episode p95 applied ms|Largest applied delay ms|Resident wall seconds|Whole-target CPU seconds/cell|PeakRSS bytes|
|---|---:|---:|---:|---:|---:|---:|
|MLP (8)|3.643–3.740|4–5|14|0.126–0.234|6.551–9.262|53186560–54009856|
|PPO (12)|4.031–4.157|4–5|12|1.665–5.289|8.328–11.092|246898688–247414784|
|MEAN D1|3.709|4|13|0.125|9.288|54218752|
|EWMA D1|3.732|4|13|0.211|9.754|54042624|
|RIDGE D1|3.787|4|13|0.129|9.820|54509568|

MLP timed wall means are2.171–2.246ms; PPO2.399–2.552ms. Baseline ALL_LOCAL pooled timed wall mean2.219ms, AVG_EFT2.320ms, CPU_ONLY2.413ms, SEPARATE2.352ms; these are descriptive mixtures of their allocated episodes, not randomized latency trials. Existing ALL_LOCAL startup wall is0.029–0.038s and peakRSS39960576–40710144bytes; AVG_EFT startup0.030–0.039s and peakRSS40112128–40919040bytes. Thus the tested MLP has similar warm callback cost, higher startup/memory, and no demonstrated flow gain over simple local execution. PPO has larger tested warm/setup/memory cost with no gain. Jitter and per-ms rounding mean tiny latency differences should not be given causal precision.

PPO final checkpoints are226790bytes each; full MLP export8198bytes. Actual final PPO fitting costs2109.695533 targetCPU seconds total; MLP3.912355s and ridge0.216491s, excluding separately recorded probes/parent/setup. Learned downstream target CPU totalsMLP63.670969s and PPO117.563283s for8/12 cells. These counts are real costs, not a claim that the phase's entire CPU usage equals their sum. The experiment demonstrates CPU feasibility and the cost of these specific implementations. It does **not** establish a minimum possible PPO inference cost: critic/training-style records are not necessary to every deployed actor. No actor-only repair was performed or approved.

### Novelty, value and failure attribution

The strongest positive new result is a reproducible diagnostic: temporal supply changes some simple-policy outcomes; cheap regression improves logged chosen-route prediction; fully trained lightweight MLP/PPO is feasible; neither frozen learned policy turns this into a downstream advantage. That answers the authorized training question honestly. It is scientifically useful negative evidence and an implementation/data artifact, but not yet a positively supported TMC method contribution.

Sohaib et al. already occupies learned completed-task delay prediction feeding offloading; SMDRL occupies learned resource/communication-aware offloading. The present implementation adds a specific idealized periodic-cap/paid-history/serial-cost setting, and its causal safeguards improve interpretability. Those can support a meaningful incremental contribution if future evidence shows why the distinction matters and a useful method/cost frontier. The present results do not. No blanket demand for novelty in every component, a new architecture, full theory and deployment data simultaneously is being imposed. The immediate failure is empirical against included simple alternatives, not rejection because PPO/MLP are standard.

Failure labels must remain separate:

- **Current algorithm/model:** no measured downstream win for frozen MLP/PPO; all-local-like behavior and missed periodic gains are directly observed. Selected-route log-regression and compressed actor features are plausible limits, not proven causes. Ridge's accuracy advantage weakens any claim that nonlinear prediction alone is necessary.
- **Finite training:**80 complete episodes and3920 real updates across3 runs are substantive. They do not prove convergence. Training/world variation, shrinking entropy and surrogate losses do not certify that a globally useful quota-aware policy was found. More training is a hypothesis requiring a new admitted design/budget, not an automatic explanation or repair.
- **Implementation:** all43 records succeed with the frozen source and no censored work. This establishes execution success under recorded contracts. Evaluation overhead is implementation-specific; `cpu_start_ms` and smooth reset statistics retain the earlier semantic qualifications. No fatal mean-flow implementation defect was established in this novelty/value review.
- **Evaluation:**2 development worlds for baselines/MLP,1 for PPO,1 downstream cell for statistics, no learned structural panel and no new confirmation. That limits universality and mechanism decomposition. It does not erase the observed losses or entitle selection of a favorable result.
- **Topic:** temporal CPU/network interaction exists for some fixed controllers in this synthetic setting, with a strong local alternative and heterogeneous separate-policy benefit. The broader A-QN1 opportunity and its originality remain uncertain. This is not evidence that all joint offloading methods or applications fail.

### Six requested final decision fields

1. **Covered claim.** FrozenV6 source99f, actual20-epoch selected-route MLP and three80-episode masked PPO training runs,20 offline scores and23 operational downstream episodes. The covered positive claim would be a useful completion/cost improvement over included legal mature controls. It is not supported. Actual-training/CPU-feasibility and bounded negative comparative results are supported.
2. **Remaining space.** A narrower causal information/temporal-supply question may survive; cheap calibrated prediction and stronger lawful temporal control are legitimate generic alternatives. No new candidate is nominated. The exact quota/network/paid-timing nearest-work distinction is not cleared globally. C-WSC remains dormant/read-only, with its application/preparation/reuse contract unresolved; these negatives do not admit a second platform.
3. **Technical/model defect.** No fatal primary-flow defect was found here. Representation compression, unobserved counterfactual routes, behavior-dependent queue labels and a predictor objective different from the all-job objective limit the tested methods. Instrumented PPO cost cannot represent an inherent RL minimum. Synthetic host1/ideal reset service is not a measured Linux deployment. These limits prohibit broad success or impossibility claims.
4. **Resolving evidence.** To support a future positive method, need a predeclared concrete advantage beyond ALL_LOCAL/AVG_EFT/SEPARATE and cheap fitted prediction, under matched rights; mechanism showing useful temporal information rather than only average offload penalty; genuinely held-out exogenous conditions and repeated training runs; implementation cost appropriate to the claimed deployment; and a precise closest-work comparison. Independent confirmation is warranted only after such positive development evidence, not to search the reserved seal for a reversal.
5. **Cheapest validation.** Preserve current source/configs/final weights/raws and produce a complete diagnostic account using existing data. No new target is required to establish the present negative decision. Any future representation/actor-timing/training change needs separately admitted scientific scope and independent exact review; I do not change then approve a method. Do not open the48-call confirmation payload or consume its budget now.
6. **Current-stage decision.** **NO-GO for retaining either current frozen learned method as a positively supported gain method or advancing it to GO-CONFIRM/GO-SCALE. No GO-RESEARCH for a new positive algorithm claim follows from these results. A-QN1 as a broader topic is INCONCLUSIVE**, suitable for a diagnostic archive with its unresolved narrow question recorded, not a universal topic rejection or automatic next experiment. **C-WSC remains dormant. GO-SCALE/GO-SUBMISSION are not supported.** This scoped decision is based on completed actual learning/evaluation, not an early Gate3 originality rejection of baseline training.

### What is still missing for TMC

A useful incremental method/model/cost contribution over closest research and strong simple controls; a defensible real offloading application/interface bridge for the temporal-cap setting; mechanism/uncertainty bounds or comparably deep systems evidence; representative sensitivity and scale beyond the current20-user/3-worker/40-job cold synthetic instrument; independent confirmation and training/world robustness; and an appropriately broad formal research comparison. A tiny oracle/exact anchor could later quantify opportunity under its explicit finite contract, but its absence did not prevent authorized baseline training. None of these missing pieces justifies fabricating novelty clearance, convergence failure, deployment prevalence or submission readiness. The current deliverable is a completed learning diagnosis and preserved negative evidence.
