# V6 learned baselines — independent raw-first analysis

All 43 newly supplied calls are retained: 20 held-out offline accuracy calls and 23 ACTUAL_WALL downstream episodes. All downstream episodes complete 40/40 jobs and pass the exact holding/flow identity. Actual MLP and PPO training occurred, but the frozen learned policies do not improve on ALL_LOCAL in any evaluated downstream cell. MLP and PPO initializations 1/3 choose all local throughout; PPO initialization 2 chooses three edge1/edge2 routes and is worse. Some learned outcomes beat CPU_ONLY or AVG in selected smooth cells; all such comparisons are retained below. Offline prediction improvement is narrower than routing improvement: ridge has the best aggregate MAE/RMSE, MLP improves aggregate accuracy over the zero-fit reference yet chooses all local in downstream tests.

This report issues no execution, method, confirmation or stage approval. It nominates no new algorithm or parameter. Only standard-library raw JSON arithmetic, text inspection and report/summary writing were performed; no model loading/forward, project import, environment call, replay, package action, server call, source/raw/state/budget/registry edit or sealed-condition access. Earlier learning analyses were not read. Analysis/tool/provider CPU is unmetered, not zero; the wait4 CPU quoted below is measured target-process cost, not this report’s cost.

## Check 1 — Raw identity and scope

For each of the 43 calls, result passed_execution and final SUCCEEDED/returncode=0 agree, config byte hash matches result execution_contract and final-record config_file_sha256, and frozen source ID is 99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0. The 23 downstream raw results independently satisfy sum(job.flow_ms)=holding_job_ms and J=holding/40=stored mean_flow_ms; complete return_seconds also agrees with −J/1000. Every learned episode has the same visible release/work realization as its corresponding ALL_LOCAL episode. Downstream/offline model weight input hashes match the respective final fit/checkpoint evidence hashes. This is a targeted science/lineage check, not an exhaustive runner or checkpoint-tensor audit. No checkpoint was deserialized.

MLP has one frozen fit and two development worlds per cell. PPO has three separately initialized and trained lineages evaluated on the same V6_DEV_1 world per cell. Their training environment schedules also differ, so spread mixes initialization, training worlds and stochastic evaluation; it is not three independent evaluation worlds or an isolated initialization experiment. Statistical downstream controls were prospectively limited to D/V6_DEV_1. No missing MLP initializations, PPO stream 2 or statistical A/B/C cells are fabricated, nor does the report select a favorable subset.

## Check 2 — All downstream objectives and matched mature-control gaps

J is ms/job; all differences are learned J minus the named comparator J, so negative favors the learned policy. Holding is integer job-ms and all displayed J/differences are exact to 0.001ms. Each paired comparator uses the same physical seed, cell, actual-wall clock and action/information contract.

|Family|Init|Stream|Cell|Holding|J|ΔALL_LOCAL|ΔAVG|ΔCPU_ONLY|ΔSEPARATE|
|---|---|---|---|---|---|---|---|---|---|
|MLP|1|1|A|6757|168.925|0.200|-0.725|-9.750|-0.750|
|MLP|1|1|B|6764|169.100|0.375|-0.125|-18.225|-0.225|
|MLP|1|1|C|6756|168.900|0.175|7.800|5.425|3.275|
|MLP|1|1|D|6756|168.900|0.150|1.225|-5.125|0.900|
|MLP|1|2|A|6557|163.925|0.100|-0.675|-6.475|-0.375|
|MLP|1|2|B|6557|163.925|0.075|0.050|-7.975|0.050|
|MLP|1|2|C|6563|164.075|0.200|3.825|10.250|10.600|
|MLP|1|2|D|6559|163.975|0.125|0.150|4.725|4.925|
|MEAN|1|1|D|6759|168.975|0.225|1.300|-5.050|0.975|
|EWMA|1|1|D|6753|168.825|0.075|1.150|-5.200|0.825|
|RIDGE|1|1|D|6714|167.850|-0.900|0.175|-6.175|-0.150|
|PPO|1|1|A|6798|169.950|1.225|0.300|-8.725|0.275|
|PPO|1|1|B|6794|169.850|1.125|0.625|-17.475|0.525|
|PPO|1|1|C|6796|169.900|1.175|8.800|6.425|4.275|
|PPO|1|1|D|6800|170.000|1.250|2.325|-4.025|2.000|
|PPO|2|1|A|7263|181.575|12.850|11.925|2.900|11.900|
|PPO|2|1|B|7376|184.400|15.675|15.175|-2.925|15.075|
|PPO|2|1|C|7164|179.100|10.375|18.000|15.625|13.475|
|PPO|2|1|D|7171|179.275|10.525|11.600|5.250|11.275|
|PPO|3|1|A|6795|169.875|1.150|0.225|-8.800|0.200|
|PPO|3|1|B|6792|169.800|1.075|0.575|-17.525|0.475|
|PPO|3|1|C|6802|170.050|1.325|8.950|6.575|4.425|
|PPO|3|1|D|6792|169.800|1.050|2.125|-4.225|1.800|

All eight MLP outcomes are 0.075–0.375ms/job worse than ALL_LOCAL. Smooth-cell advantages over some offloading rules are compatible with avoiding unprofitable transfers; they do not show a learned joint-resource gain. In reset C/D, the MLP misses the stronger controls’ useful edge choices. All twelve PPO outcomes lose to ALL_LOCAL, AVG and SEPARATE; several beat CPU_ONLY, whose frozen transport-ignoring heuristic is weaker in those cells. PPO init 2 is materially worse than init 1/3, so reporting only the all-local lineages would hide meaningful failure.

For the only matched statistical downstream cell D/stream 1:
|Family|Init|J|ΔMEAN|ΔEWMA|ΔRIDGE|
|---|---|---|---|---|---|
|MLP|1|168.900|-0.075|0.075|1.050|
|PPO|1|170.000|1.025|1.175|2.150|
|PPO|2|179.275|10.300|10.450|11.425|
|PPO|3|169.800|0.825|0.975|1.950|
|MEAN|1|168.975|0.000|0.150|1.125|
|EWMA|1|168.825|-0.150|0.000|0.975|
|RIDGE|1|167.850|-1.125|-0.975|0.000|

Ridge D1 J=167.850ms improves over MLP/MEAN/EWMA and ALL_LOCAL, but is 0.175ms worse than AVG and 0.150ms better than SEPARATE in that one world. This is not evidence for statistical four-regime dominance. Mean and EWMA also choose all local. No broad ordering of statistical families is inferred from one downstream cell.

Operational learned factorial contrasts I=D−C−B+A are descriptive total-clock effects only:
|Family|Init|Stream|I ms/job|
|---|---|---|---|
|MLP|1|1|-0.175|
|MLP|1|2|-0.100|
|PPO|1|1|0.200|
|PPO|2|1|-2.650|
|PPO|3|1|-0.175|

Near-zero interaction for an all-local learned route map is an observed policy behavior, not a proof that physical CPU and radio factors decouple. There is no additional fixed-clock learned panel, so physical/clock mediation is not identified.

## Check 3 — Offline prediction accuracy and coverage

Each of the five scorers uses exactly the same immutable dataset and completed chosen routes within each A/B/C/D held-out episode. Each episode has 40 completed labels and zero censored labels. Reweighting the route MAEs by raw route counts reproduces each stored episode MAE; per-row residuals are not serialized by offline_eval, so the stored per-episode RMSE is not independently recomputed through forbidden model forwards. Accuracy remains conditional on behavior-chosen routes and subsequent contention, with no unchosen counterfactual labels.

|Scorer|Cell|Completed|Censored|MAE ms|RMSE ms|
|---|---|---|---|---|---|
|ZERO_FIT|A|40|0|111.499|223.954|
|ZERO_FIT|B|40|0|103.305|215.568|
|ZERO_FIT|C|40|0|81.509|162.188|
|ZERO_FIT|D|40|0|70.474|136.232|
|MEAN|A|40|0|168.272|310.239|
|MEAN|B|40|0|108.072|178.807|
|MEAN|C|40|0|106.007|181.979|
|MEAN|D|40|0|137.442|228.855|
|EWMA|A|40|0|205.663|422.729|
|EWMA|B|40|0|139.930|251.278|
|EWMA|C|40|0|91.767|151.166|
|EWMA|D|40|0|91.979|147.951|
|RIDGE|A|40|0|80.906|160.432|
|RIDGE|B|40|0|72.065|124.931|
|RIDGE|C|40|0|49.508|103.188|
|RIDGE|D|40|0|49.337|83.626|
|MLP|A|40|0|122.393|261.473|
|MLP|B|40|0|91.431|186.186|
|MLP|C|40|0|56.374|114.190|
|MLP|D|40|0|48.908|81.541|

|Scorer|Equal-episode MAE|Mean episode RMSE|Root equal-episode MSE|
|---|---|---|---|
|ZERO_FIT|91.697|184.485|188.075|
|MEAN|129.948|224.970|231.144|
|EWMA|132.335|243.281|267.667|
|RIDGE|62.954|118.044|121.436|
|MLP|79.777|160.848|175.158|

The third column averages the four episode RMSEs. The fourth takes the square root after averaging episode MSEs; with equal 40-row episodes it also equals pooled completed-row RMSE. The distinctions prevent silently changing an aggregation rule. Equal-episode and row-weighted MAE coincide here because all episodes have 40 labels. Ridge is best on both aggregate metrics. MLP is worse than ZERO_FIT in A and better in B/C/D MAE; it slightly beats ridge in D and loses to ridge elsewhere. Mean/EWMA worsen aggregate MAE, while their individual errors vary by cell. All negative and positive cells remain visible.

|Accuracy cell|Local labels|Edge1|Edge2|Edge3|
|---|---|---|---|---|
|A|22|9|2|7|
|B|25|4|2|9|
|C|29|1|5|5|
|D|28|3|4|5|

|Scorer|Cell|Local MAE|Edge1 MAE|Edge2 MAE|Edge3 MAE|
|---|---|---|---|---|---|
|ZERO_FIT|A|18.596|377.788|212.610|32.222|
|ZERO_FIT|B|29.529|204.445|578.400|157.710|
|ZERO_FIT|C|19.914|168.973|340.639|162.135|
|ZERO_FIT|D|20.545|139.514|209.460|197.466|
|MEAN|A|54.101|498.340|167.467|102.952|
|MEAN|B|48.109|420.500|332.500|85.904|
|MEAN|C|57.428|753.979|283.293|80.880|
|MEAN|D|70.038|680.646|273.500|80.133|
|EWMA|A|49.364|723.413|75.805|68.315|
|EWMA|B|69.698|528.071|332.500|119.720|
|EWMA|C|62.226|210.857|273.839|57.214|
|EWMA|D|65.571|137.524|311.097|37.241|
|RIDGE|A|21.920|276.486|14.881|33.694|
|RIDGE|B|34.593|256.781|118.275|83.790|
|RIDGE|C|21.459|326.375|170.321|36.009|
|RIDGE|D|20.121|235.021|78.088|78.532|
|MLP|A|23.662|455.369|30.614|30.802|
|MLP|B|27.681|408.484|175.666|108.884|
|MLP|C|25.053|75.253|205.365|85.266|
|MLP|D|28.339|23.874|73.310|159.595|

Sparse per-route groups (including one edge1 label in C) cannot support reliable route-specific population claims. TRAIN coverage is 197 local, 48 edge1, 30 edge2 and 45 edge3 chosen routes across 320 completed rows/eight episodes; it is behavior dependent. Offline local/remote error mixtures and feature extrapolation can differ from policy-selected routing. Thus aggregate error improvement does not establish ranking accuracy or useful counterfactual routing; all-local downstream behavior is direct evidence of the limited decision result, while its exact score/mask cause remains unavailable in baseline-style eval serialization.

## Check 4 — Actual training, complete curves and measured cost

|Fit|Rows|Sample presentations|Gradient steps|Epochs|Parameter L2 change|wait4 CPU s|Whole wall s|Final weights SHA|
|---|---|---|---|---|---|---|---|---|
|MEAN|320|320|0|0|None|0.262|0.519|c386457addda6fb1907524a89bc15a769e62a8705f3b75d73ab01735a5309a98|
|EWMA|320|320|0|0|None|0.211|0.320|69a50a1da680402991e5863784f2f0d09fc9b59da77934c1b538b9e8bac49062|
|RIDGE|320|320|0|0|None|0.216|0.531|6788a2f890c28fd26b42955b2cfdb5b0817497c55625f31f9b3334ccf70bd167|
|MLP|320|6400|100|20|1.7355569003274094|3.912|6.239|a1eb5d85ffbfb98c169e8d6070e47665ceffdb45fcae54d468ad6d9b58dd8480|

The MLP performed 100 gradient steps/20 fixed epochs/6400 sample presentations on all 320 completed training rows. Its standardized-log training MSE decreases from 1.114778256 to 0.204636562; parameter L2 movement is 1.735556900 and export parity maximum absolute standardized-log difference is 2.024629375e−7. These certify recorded actual training behavior, not generalization or convergence. Mean/EWMA/ridge are actual statistical fits with no gradient updates; missing parameter_delta is not zero movement. Their final model bytes were used downstream; no probe checkpoint substitutes for final training.

|PPO init|Complete episodes|Actual interactions|Location heads|No-head/nop steps|Optimizer steps|Actor L2 change|wait4 CPU s|Whole wall s|Peak RSS MiB|
|---|---|---|---|---|---|---|---|---|---|
|1|80|40711|3200|38404|1300|3.3008088371290834|695.326|861.562|314.363|
|2|80|40820|3200|38546|1308|3.069802956803041|709.507|907.515|314.832|
|3|80|40995|3200|38704|1312|3.857080797151146|704.863|876.454|314.898|

PPO has 80 complete episodes per lineage, 20 ABCD cycles and fixed final checkpoints; all 240 curve returns equal negative mean flow. Environment interactions include no-head/no-op control intervals, not just 3200 destination heads per lineage. Nonzero actor and critic parameter movement and 1300/1308/1312 optimizer steps establish real PPO learning updates. Three whole fits cost 2109.696 wait4 CPU seconds and 2645.531 summed serialized wall seconds. These numbers include target imports/threads/physics/training instrumentation once. They exclude separate dataset generation, probes, evaluation and parent administration; no full-phase budget reconciliation is claimed here. MLP and PPO training exposure and objectives are not matched.

|PPO init|Episodes 1–20 mean J|21–40|41–60|61–80|Final episode J|
|---|---|---|---|---|---|
|1|515.040|301.991|215.571|190.518|180.900|
|2|569.960|376.468|204.374|204.776|180.175|
|3|522.839|364.452|216.886|185.195|206.325|

All three fits improve across these descriptive training blocks, while init2 flattens between the last two blocks. Each block is regime balanced but uses new worlds and evolving weights, so there is no paired no-learning control or convergence/optimality inference. The final episode is one changing-world training observation, not a chosen evaluation score or best checkpoint. The processed JSON retains all 80 per-episode records per lineage; no unfavorable episodes are discarded. The final downstream controls, rather than training return alone, determine the comparative result.


Disjoint measured target-cost scopes (already ledgered run receipts, not new analysis charges):

|Scope|Records|wait4 CPU s|Summed process wall s|
|---|---|---|---|
|offline20|20|3.524|6.405|
|downstream23|23|210.096|248.224|
|supervised_final_fits4|4|4.603|7.610|
|PPO_full3|3|2109.696|2645.531|

These scopes exclude their cost probes, dataset generation, mature baseline calls and parent administration. Whole-process and internal fit/callback timers overlap and are not added together.

## Check 5 — Routing, action changes and controller cost

|Family|Init|Stream|Cell|Routes L/E1/E2/E3|Changed vs local|Changed vs AVG|First proposed divergence vs AVG ms|Proposed heads|Committed heads|Invocations|Skipped|
|---|---|---|---|---|---|---|---|---|---|---|---|
|MLP|1|1|A|40/0/0/0|0|7|20|40|40|511|2|
|MLP|1|1|B|40/0/0/0|0|1|150|40|40|512|1|
|MLP|1|1|C|40/0/0/0|0|8|20|40|40|512|1|
|MLP|1|1|D|40/0/0/0|0|1|150|40|40|512|1|
|MLP|1|2|A|40/0/0/0|0|4|10|40|40|499|1|
|MLP|1|2|B|40/0/0/0|0|0|4820|40|40|499|1|
|MLP|1|2|C|40/0/0/0|0|4|10|40|40|499|1|
|MLP|1|2|D|40/0/0/0|0|0|4820|40|40|499|1|
|MEAN|1|1|D|40/0/0/0|0|1|150|40|40|512|1|
|EWMA|1|1|D|40/0/0/0|0|1|150|40|40|512|1|
|RIDGE|1|1|D|39/0/0/1|1|0|4720|40|40|512|1|
|PPO|1|1|A|40/0/0/0|0|7|20|40|40|512|1|
|PPO|1|1|B|40/0/0/0|0|1|150|40|40|513|0|
|PPO|1|1|C|40/0/0/0|0|8|20|40|40|513|0|
|PPO|1|1|D|40/0/0/0|0|1|150|40|40|512|1|
|PPO|2|1|A|37/1/2/0|3|10|20|40|40|513|0|
|PPO|2|1|B|37/1/2/0|3|4|60|40|40|512|1|
|PPO|2|1|C|37/1/2/0|3|11|20|40|40|508|5|
|PPO|2|1|D|37/1/2/0|3|4|60|40|40|513|0|
|PPO|3|1|A|40/0/0/0|0|7|20|40|40|513|0|
|PPO|3|1|B|40/0/0/0|0|1|150|40|40|511|2|
|PPO|3|1|C|40/0/0/0|0|8|20|40|40|513|0|
|PPO|3|1|D|40/0/0/0|0|1|150|40|40|513|0|

All learned episodes commit all 40 location heads. MLP, MEAN, EWMA and PPO lineages 1/3 choose local for every job. PPO lineage 2 uses 37 local/1 edge1/2 edge2/0 edge3 in all four evaluation cells; ridge uses one edge3 job in its single D1 test. These are legal sampled evaluations under the frozen shared radio continuation, not failed model loading. They show a restriction of learned behavior, not a demonstrated structural optimal action. Scores, masks and per-invocation eligible upload lists are not serialized here, so why a neural head preferred local cannot be causally decomposed from these records. No new counterfactual environment calls were made.

|Family|Init|Stream|Cell|wait4 CPU s|Whole wall s|Startup wall s|Callback wall sum s|Callback CPU_ns sum s*|Zero CPU_ns records*|CPU_ns>wall records*|Applied mean ms|p95|max|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|MLP|1|1|A|6.740|8.258|0.131|1.135|0.356|203|4|3.740|4|14|
|MLP|1|1|B|9.088|10.383|0.153|1.127|0.362|223|6|3.719|4|13|
|MLP|1|1|C|6.980|8.263|0.155|1.112|0.317|243|3|3.682|4|13|
|MLP|1|1|D|9.262|10.643|0.126|1.114|0.344|216|3|3.707|4|13|
|MLP|1|2|A|6.551|7.741|0.143|1.091|0.307|230|2|3.643|4|13|
|MLP|1|2|B|8.856|10.151|0.151|1.095|0.326|239|2|3.647|4|13|
|MLP|1|2|C|6.983|8.249|0.234|1.121|0.352|218|1|3.693|5|13|
|MLP|1|2|D|9.211|10.572|0.130|1.101|0.328|232|1|3.687|4|13|
|MEAN|1|1|D|9.288|10.561|0.125|1.121|0.326|224|2|3.709|4|13|
|EWMA|1|1|D|9.754|11.256|0.211|1.134|0.309|231|1|3.732|4|13|
|RIDGE|1|1|D|9.820|11.089|0.129|1.146|0.296|258|0|3.787|4|13|
|PPO|1|1|A|8.328|9.942|1.847|1.229|0.380|211|5|4.051|5|10|
|PPO|1|1|B|10.704|12.456|1.992|1.251|0.389|200|3|4.060|5|6|
|PPO|1|1|C|8.677|10.477|2.129|1.231|0.410|193|1|4.037|4|8|
|PPO|1|1|D|11.020|13.110|1.809|1.281|0.418|201|0|4.105|5|11|
|PPO|2|1|A|9.109|13.567|5.289|1.297|0.458|174|2|4.064|5|7|
|PPO|2|1|B|10.691|12.393|1.810|1.287|0.432|203|2|4.084|5|10|
|PPO|2|1|C|9.422|11.074|2.037|1.297|0.453|202|5|4.157|5|12|
|PPO|2|1|D|11.092|12.886|1.692|1.301|0.420|191|2|4.099|5|9|
|PPO|3|1|A|8.518|10.156|1.665|1.303|0.442|200|2|4.140|5|6|
|PPO|3|1|B|10.593|12.312|1.774|1.243|0.385|213|1|4.061|4|12|
|PPO|3|1|C|8.588|10.299|1.785|1.231|0.414|193|6|4.031|4|7|
|PPO|3|1|D|10.821|12.385|1.673|1.236|0.374|210|1|4.035|4|6|

*Across the 23 episodes, 4908 invocation records have cpu_ns=0 and 55 have cpu_ns>wall_ns. This is flagged as timing-instrumentation resolution/anomaly, not interpreted as zero CPU use or literal fine-grained physical CPU demand. Whole-process wait4 is authoritative for target CPU accounting. The simulator advances using separately rounded measured WALL delay, not cpu_ns. Callback wall sums include observation, full policy, common radio, schema and late validation, including invocations with no location heads; their sums are observed callback work, not entire process wall or additive job delay. The small predictor-only aggregate (available for supervised models in processed JSON) times only the 40 four-route prediction calls and is already inside callback work; it must not be added again. Resident startup/import/load occurs before the traffic epoch and is separately reported, not included in job-flow physics. No fixed-clock learned evaluations exist to isolate the incremental operational overhead. Tiny all-local J differences therefore cannot be claimed as neural route-choice gains.

## Check 6 — Scientific assessment and limits

The user-required actual MLP/PPO baselines have been trained and measured with complete trajectories. Their completed training curves and nonzero updates refute any statement that these were merely proposals or failed to run. The current frozen learned policies nevertheless provide no positive downstream gain against the legal ALL_LOCAL reference in this development panel. Prediction accuracy can improve while full-flow routing fails to improve; this is directly exemplified by MLP. Ridge supplies a useful simple accuracy challenge and one-cell downstream result, not a universal winner. PPO’s strongest observed comparative benefit is against a weak transport-ignoring CPU_ONLY rule in some cells; the stronger practical controls remain necessary.

This is evidence about these particular fixed data/features/architectures/training schedules and the synthetic host1/shared-radio law, not a refutation of learning, joint optimization, the entire CPU×radio model or all predictive policies. Learning controls only locations under the same scalar radio rule, not both action factors. Capacity matching is nominal saturated CPU and stationary arithmetic radio matching; finite paths, startup buckets, report occupancy and service quantization remain. Chosen-route labels have no observed alternatives. Model information compression and sparse decision opportunities limit identifiable mechanism. Existing mature baselines are a finite set, not exhaustive nearest-policy coverage or a proven optimum. No deployment, Linux service guarantee, TMC readiness, convergence or global optimality claim follows.

Two MLP evaluation worlds with one fit and three PPO training lineages on one evaluation world are different uncertainty axes. Jobs share queues/radio and cannot be pooled as independent replicates. Four cells reuse each underlying stream and the actual runtime is observed once per configuration. No confidence interval/p-value or best-initialization selection is offered. All 43 planned learned/offline outcomes, all three complete PPO curves and all four statistical fits remain in the record. Confirmation and any later scientific decision belong to independent fresh reviewers and the Director; this report makes no GO/NO-GO disposition and proposes no new method search or additional physical evaluations.

## Check 7 — Raw provenance

The processed JSON lists the exact raw result/config hashes for all 82 records read: 43 new calls, 32 matched operational baselines and seven final training records. The remaining 16 fixed-clock baseline records were already analyzed separately and are not reused as learned-policy counterfactuals. Every raw source ID is unchanged; no comprehensive source-file hash audit is claimed here. All paths are project-local, no sealed/reserved directories were inspected. This analyst owns only this report and the processed summary.

