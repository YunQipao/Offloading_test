# V6 factorial diagnosis — independent raw-derived analysis

Status: COMPLETE raw-first analysis of all 48 prespecified baseline episodes; schema in Checks 1–4 was frozen before outcomes. Checks 5–10 report results. This is scientific diagnosis, not execution or stage approval.

The fixed-clock AVG interaction is 7.225/4.100ms per job across the two streams, so the matched synthetic factors affect these policy outcomes. SEPARATE’s fixed reset-cell gains range from 0.075 to 7.775ms, while operational results include losses and gains. Concurrent batches exist (maximum six heads), but routing is overwhelmingly local/edge3. Eligible-upload/mask histories are unavailable. These results diagnose a scoped temporal opportunity and mixed heuristic performance; they do not establish a new joint algorithm or broad model claim.

## Check 1 — Scope and contrasts

Analyze all 32 ACTUAL_WALL cells (four policies × A–D × two streams) and all 16 FIXED_5MS cells (AVG_EFT/SEPARATE × A–D × two streams). No favorable subset, new parameters, algorithm, physical evaluation, source execution/import, replay, server call or sealed/reserved-condition access. Only this report is authored. Root retains state/budget/stage ownership.

A/B/C/D mean smooth CPU+stable radio, smooth+Markov, reset-cap+stable, reset-cap+Markov. For each mode/policy/stream use exact J=holding_job_ms/required_jobs and cross-check sum(per_job.flow_ms), mean_flow_ms and complete status. Censored outcomes retain unfinished IDs and restricted lower bounds; they do not receive completed J or success-only aggregation. Record run/config/source/law identities and hash the raw bytes actually read.

For each actual policy and each fixed-clock policy compute I=J_D−J_C−J_B+J_A, radio effects B−A and D−C, and CPU effects C−A and D−B. Positive I means an additional cost interaction for this policy in this pair of synthetic worlds; it is not a proof that joint optimization helps. Preserve per-stream values; n=2 worlds is insufficient for broad significance or population inference. Jobs share queues and radio and are not independent replications.

For each mode/stream/cell compute gap=J_SEPARATE−J_AVG_EFT (negative favors SEPARATE). For AVG_EFT and SEPARATE compute clock effect=J_actual−J_fixed per cell and stream. Actual I and clock gaps include endogenous planning delays and resulting state/action changes; fixed I uses the common declared 4+1ms clock and retains all other frozen model differences. No subtraction is labeled pure additive inference cost. ALL_LOCAL remains a required practical reference; CPU_ONLY omits radio in location scores, while networking is still physically paid. AVG_EFT includes both resources. These are not symmetric algorithm-factor ablations.

## Check 2 — Raw-only opportunity and timing schema

For every cell report final routes (local/edge1/edge2/edge3), proposed assignment heads, committed assignment heads from explicit committed=true records, invocation/public/skipped counts and delay mean/max/quantiles. Compare first action divergence by aligned invocation start when available, distinguishing changed actions from changed schedules; also compare final route map by job ID and committed substantive action sequence. A score is not a physical counterfactual.

Multi-unbound proxy: number of invocations proposing >1 binding and maximum proposed batch size. Full-batch source contract makes this informative about delivered unbound concurrence, but rejected/no-legal/action-failure observations require qualification. Exact public unbound snapshots, feasible masks and eligible uploads are available only if serialized; absence is unavailable, never zero. BaselinePolicy stores last_batch/last_radio/last_scores in memory, and ordinary v6_entry eval serialization appears to retain only episode_result plus aggregate policy evidence. Do not reconstruct missing eligibility from a report snapshot or infer sparse opportunity merely from missing telemetry.

Compute per-job ready→CPU-start using local_ready_ms for local and edge_ready_ms for edge; separately report release→ready, CPU-start→CPU-complete and CPU-complete→usable. These endpoints distinguish queue waiting from transport and result/report delay but service elapsed time includes report/preemption/throttle effects. CPU capacity accounting retains job/report CPU, occupied slots, quantization waste, own throttle and reset discard. A command-issuance stage can be recovered only from explicit committed assignment time, not inferred receipt/ACK times.

## Check 3 — Capacity and claim boundaries

Host=1 gives matching nominal saturated CPU offer: smooth fractions (0.2,0.3,0.4) versus Q=(20,30,40), P=100ms. Q/P is an upper quota fraction; positive backlog service comes from the synthetic host law, not a Linux guarantee. Initial full buckets/hidden phases, reports consuming whole slots, unused capacity and quantization change useful finite-prefix service. Stable radio (3400/5100 bytes/ms) matches the stationary arithmetic mean of base (5000/7500)×Markov factors with mean 0.68; finite paths, harmonic transfer cost and scheduler-selected users need not match throughput. No deployment frequency/hardware fidelity claim follows.

All actors bind locations in the same oldest-first full batch, use virtual reservations and share the scalar upload/idle continuation. Learned policy claims concern location control conditional on that radio rule, with paid commands/ACKs/results/reports and measured evaluation delay. Neither a baseline failure nor a nonzero I identifies learning both action factors as necessary. Frozen neural features omit an explicit CPU/radio regime flag despite public law rights; any learning result is conditional on this compression. Twenty private local workers and edge speeds make nominal three-edge topology insufficient evidence of three consequential competitors.

Distinguish (i) factor relevance under this matched synthetic law, (ii) this policy approximation's measured failure or benefit, and (iii) model/information/action identifiability. A zero I or equal routes cannot establish physical independence or policy-map equivalence; a large I cannot establish a useful new method. Preserve mixed/negative outcomes and model limitations. No final gate disposition is issued here; fresh A/B review remains separate.

## Check 4 — Access and provenance

Read AGENTS.md, research/v6/model_contract.md, post_probe_design.md, resume_diagnosis.md and text of simulator/v6_workload.py, v6_env.py, baselines/v6_policies.py, methods/v6_features.py, v6_hybrid.py plus relevant v5_kernel.py and scripts/v6_entry.py serialization/timing fragments. No project imports, packages, tests, fitting, simulations or server calls. Analysis/tool/provider CPU is unmetered, not zero. Native shared-filesystem independence is procedural, not OS isolation.

## Check 5 — Complete raw panel and objective identity

Completed raw-first analysis on 2026-12-05 after the Director reported all 48 baseline runs synced. All 48 result/final records say COMPLETE/SUCCEEDED, return code 0, 40 required and completed jobs, zero unfinished IDs, one physical evaluation and zero replays per run. For every episode, sum(flow_ms)=holding_job_ms and holding/40 equals stored mean_flow_ms exactly. Config byte SHA agrees with result execution-contract and final-record SHA; all report frozen source 99f4600f7341014f4da93d7162875b45789ac4aecc223e7a26cee9da3a0832b0. Six analysis-relevant source files in each frozen snapshot match their manifests and the text inspected earlier; this is a targeted check, not exhaustive runtime/source/resource certification. Visible job ID/user/release/actual-work arrays match across every cell/policy/clock within each stream. No other analyst outcomes were read before these calculations.

J below is ms/job, exact to the displayed 0.001ms (all underlying values are integer holding/40). A–D and stream labels are the full prespecified panel; no episode is removed or pooled as independent jobs.

|Clock panel|Stream|Policy|A|B|C|D|I|
|---|---|---|---|---|---|---|---|
|OPERATIONAL|1|ALL_LOCAL|168.725|168.725|168.725|168.750|0.025|
|OPERATIONAL|1|AVG_EFT|169.650|169.225|161.100|167.675|7.000|
|OPERATIONAL|1|CPU_ONLY|178.675|187.325|163.475|174.025|1.900|
|OPERATIONAL|1|SEPARATE|169.675|169.325|165.625|168.000|2.725|
|OPERATIONAL|2|ALL_LOCAL|163.825|163.850|163.875|163.850|-0.050|
|OPERATIONAL|2|AVG_EFT|164.600|163.875|160.250|163.825|4.300|
|OPERATIONAL|2|CPU_ONLY|170.400|171.900|153.825|159.250|3.925|
|OPERATIONAL|2|SEPARATE|164.300|163.875|153.475|159.050|6.000|
|STRUCTURAL|1|AVG_EFT|170.775|170.450|161.975|168.875|7.225|
|STRUCTURAL|1|SEPARATE|170.775|170.450|161.900|168.075|6.500|
|STRUCTURAL|2|AVG_EFT|165.325|164.950|161.225|164.950|4.100|
|STRUCTURAL|2|SEPARATE|165.325|164.950|153.450|158.975|5.900|

## Check 6 — Matched factor effects and policy/clock gaps

|Panel|Stream|Policy|Radio B−A|Radio D−C|CPU C−A|CPU D−B|
|---|---|---|---|---|---|---|
|OPERATIONAL|1|ALL_LOCAL|0.000|0.025|0.000|0.025|
|OPERATIONAL|1|AVG_EFT|-0.425|6.575|-8.550|-1.550|
|OPERATIONAL|1|CPU_ONLY|8.650|10.550|-15.200|-13.300|
|OPERATIONAL|1|SEPARATE|-0.350|2.375|-4.050|-1.325|
|OPERATIONAL|2|ALL_LOCAL|0.025|-0.025|0.050|0.000|
|OPERATIONAL|2|AVG_EFT|-0.725|3.575|-4.350|-0.050|
|OPERATIONAL|2|CPU_ONLY|1.500|5.425|-16.575|-12.650|
|OPERATIONAL|2|SEPARATE|-0.425|5.575|-10.825|-4.825|
|STRUCTURAL|1|AVG_EFT|-0.325|6.900|-8.800|-1.575|
|STRUCTURAL|1|SEPARATE|-0.325|6.175|-8.875|-2.375|
|STRUCTURAL|2|AVG_EFT|-0.375|3.725|-4.100|0.000|
|STRUCTURAL|2|SEPARATE|-0.375|5.525|-11.875|-5.975|

|Stream|Cell|Actual SEP−AVG|Fixed SEP−AVG|AVG actual−fixed|SEP actual−fixed|
|---|---|---|---|---|---|
|1|A|0.025|0.000|-1.125|-1.100|
|1|B|0.100|0.000|-1.225|-1.125|
|1|C|4.525|-0.075|-0.875|3.725|
|1|D|0.325|-0.800|-1.200|-0.075|
|2|A|-0.300|0.000|-0.725|-1.025|
|2|B|0.000|0.000|-1.075|-1.075|
|2|C|-6.775|-7.775|-0.975|0.025|
|2|D|-4.775|-5.975|-1.125|0.075|

The fixed-clock panel supplies evidence that these temporal factors affect this synthetic location-control problem even after the measured controller clock is neutralized: CPU-reset cells improve AVG flow relative to smooth by 8.800/4.100ms in stable radio and 1.575/0.000ms in Markov radio (streams 1/2); radio effects depend on CPU mode, giving positive I=7.225/4.100ms. This is policy-conditioned cost interaction, not evidence that adding variability must always hurt. Cold buckets and burst service can help isolated jobs despite the same nominal long-run CPU offer. Markov radio also changes chosen routes and has finite-path/service-time effects.

SEPARATE has small fixed-clock C/D gains in stream 1 (0.075/0.800ms), larger gains in stream 2 (7.775/5.975ms), and exact equality with AVG in smooth A/B. Its operational C/D result is mixed: stream 1 loses 4.525/0.325ms while stream 2 gains 6.775/4.775ms. Thus this approximation is neither uniformly useless nor uniformly beneficial. The actual-minus-fixed effect is usually negative because the actual average rounded delay is below 5ms, but stream-1 C SEPARATE has a +3.725ms total clock penalty and three changed final destinations. No result is a pure overhead subtraction, and wall-time variability is not independently replicated here.

ALL_LOCAL remains competitive: actual J is approximately 168.7ms in stream 1 and 163.8ms in stream 2. AVG is worse than local in A/B in both streams, better in C, and essentially tied or better in D. CPU_ONLY pays a noticeable smooth-cell transport penalty but can beat AVG in reset cells in stream 2. These are observations of frozen controls, not a new best-policy selection or learned-policy finding. The near-zero ALL_LOCAL I is a useful negative control, not proof of resource independence: radio carries even local commands/descriptors/reports and actual timing varies.

## Check 7 — Opportunity, routing, and actual controller delays

Across all 48 episodes, exactly 40 proposed assignment heads and 40 explicitly committed assignment heads appear; no proposal is silently scored as a commit. Every stream-1 episode has six invocations with >1 proposed binding, every stream-2 episode five, and the maximum batch is six throughout. This confirms some concurrent location decisions under the frozen full-batch contract. It does not measure concurrent eligible uploads. Per-invocation eligible lists, route masks, scores and feature heads were not serialized for these baseline evals; exact eligible-upload and feasible-head counts are unavailable. All event trace arrays are empty. No missing field is counted as zero.

|Panel O/S|Stream|Cell|Policy|Routes L/E1/E2/E3|Invocations|Commits|Public opps|Skipped|Delay mean|Delay p95|Delay max|
|---|---|---|---|---|---|---|---|---|---|---|---|
|O|1|A|ALL_LOCAL|40/0/0/0|513|513|513|0|3.735|4|8|
|O|1|A|AVG_EFT|33/0/0/7|512|512|512|0|3.809|4|7|
|O|1|A|CPU_ONLY|26/0/1/13|512|512|512|0|3.865|4|5|
|O|1|A|SEPARATE|33/0/0/7|512|512|512|0|3.859|4|8|
|O|1|B|ALL_LOCAL|40/0/0/0|513|513|513|0|3.737|4|8|
|O|1|B|AVG_EFT|39/0/0/1|513|513|513|0|3.737|4|9|
|O|1|B|CPU_ONLY|26/0/1/13|513|512|513|0|3.902|4|6|
|O|1|B|SEPARATE|39/0/0/1|513|513|513|0|3.788|4|7|
|O|1|C|ALL_LOCAL|40/0/0/0|512|512|513|1|3.682|4|11|
|O|1|C|AVG_EFT|32/0/0/8|510|510|510|0|3.824|4|6|
|O|1|C|CPU_ONLY|25/0/1/14|510|510|510|0|3.878|4|8|
|O|1|C|SEPARATE|24/0/1/15|510|510|510|0|3.951|5|7|
|O|1|D|ALL_LOCAL|40/0/0/0|512|512|513|1|3.721|4|11|
|O|1|D|AVG_EFT|39/0/0/1|513|513|513|0|3.823|4|9|
|O|1|D|CPU_ONLY|26/0/1/13|510|510|510|0|3.967|4|9|
|O|1|D|SEPARATE|30/0/0/10|510|510|510|0|4.016|5|8|
|O|2|A|ALL_LOCAL|40/0/0/0|500|500|500|0|3.714|4|7|
|O|2|A|AVG_EFT|36/0/0/4|500|500|500|0|4.318|6|7|
|O|2|A|CPU_ONLY|27/0/0/13|500|500|500|0|3.850|4|6|
|O|2|A|SEPARATE|36/0/0/4|500|500|500|0|3.806|4|6|
|O|2|B|ALL_LOCAL|40/0/0/0|500|500|500|0|3.788|4|5|
|O|2|B|AVG_EFT|40/0/0/0|500|500|500|0|3.760|4|5|
|O|2|B|CPU_ONLY|27/0/0/13|500|500|500|0|3.820|4|6|
|O|2|B|SEPARATE|40/0/0/0|500|500|500|0|3.716|4|5|
|O|2|C|ALL_LOCAL|40/0/0/0|500|500|500|0|3.672|4|8|
|O|2|C|AVG_EFT|36/0/0/4|500|500|500|0|3.814|4|6|
|O|2|C|CPU_ONLY|26/0/0/14|498|498|500|2|4.116|6|12|
|O|2|C|SEPARATE|22/0/0/18|500|500|500|0|3.904|5|7|
|O|2|D|ALL_LOCAL|40/0/0/0|500|500|500|0|3.816|5|8|
|O|2|D|AVG_EFT|40/0/0/0|500|500|500|0|3.760|4|8|
|O|2|D|CPU_ONLY|27/0/0/13|500|500|500|0|3.854|4|6|
|O|2|D|SEPARATE|31/0/0/9|500|500|500|0|3.860|4|7|
|S|1|A|AVG_EFT|33/0/0/7|512|512|512|0|5.000|5|5|
|S|1|A|SEPARATE|33/0/0/7|512|512|512|0|5.000|5|5|
|S|1|B|AVG_EFT|39/0/0/1|513|513|513|0|5.000|5|5|
|S|1|B|SEPARATE|39/0/0/1|513|513|513|0|5.000|5|5|
|S|1|C|AVG_EFT|32/0/0/8|510|510|510|0|5.000|5|5|
|S|1|C|SEPARATE|25/0/0/15|510|510|510|0|5.000|5|5|
|S|1|D|AVG_EFT|39/0/0/1|513|513|513|0|5.000|5|5|
|S|1|D|SEPARATE|30/0/0/10|510|510|510|0|5.000|5|5|
|S|2|A|AVG_EFT|36/0/0/4|500|500|500|0|5.000|5|5|
|S|2|A|SEPARATE|36/0/0/4|500|500|500|0|5.000|5|5|
|S|2|B|AVG_EFT|40/0/0/0|500|500|500|0|5.000|5|5|
|S|2|B|SEPARATE|40/0/0/0|500|500|500|0|5.000|5|5|
|S|2|C|AVG_EFT|36/0/0/4|500|500|500|0|5.000|5|5|
|S|2|C|SEPARATE|22/0/0/18|500|500|500|0|5.000|5|5|
|S|2|D|AVG_EFT|40/0/0/0|500|500|500|0|5.000|5|5|
|S|2|D|SEPARATE|31/0/0/9|500|500|500|0|5.000|5|5|

Delays are applied simulation ms, summarized over committed invocations, including no-ops; p95 is nearest rank. A final pending no-op can be uncommitted, so invocation and commit counts can differ without losing any of the 40 location heads. For actual evaluation means are approximately 3.7–4.3ms and maxima 5–12ms. Fixed means/maxima are exactly 5ms. Skipped counts remain small (0–2), so the V5 long-planning-collapse diagnosis does not transfer to these cheap V6 controls.

No job uses edge1 in any of the 48 episodes. Edge2 is used by at most one job per episode; edge3 is the principal remote competitor. Batch concurrence therefore does not establish strong competition among all three edges. AVG/SEPARATE route only 0–1 jobs remotely in Markov smooth B, versus 4–7 in stable smooth A. SEPARATE routes 9–18 remotely in reset-cap C/D. There is a meaningful binary local/edge3 location contrast, with limited evidence about multiedge scheduling.

|Panel|Stream|Cell|First proposed action/start divergence ms|Changed final routes|Job arrays equal|Worker arrays equal|Report arrays equal|
|---|---|---|---|---|---|---|---|
|O|1|A|equal|0|False|True|False|
|O|1|B|equal|0|False|True|False|
|O|1|C|20|13|False|False|False|
|O|1|D|20|9|False|False|False|
|O|2|A|equal|0|False|True|False|
|O|2|B|equal|0|True|True|True|
|O|2|C|40|16|False|False|False|
|O|2|D|10|9|False|False|False|
|S|1|A|equal|0|True|True|True|
|S|1|B|equal|0|True|True|True|
|S|1|C|20|13|False|False|False|
|S|1|D|20|9|False|False|False|
|S|2|A|equal|0|True|True|True|
|S|2|B|equal|0|True|True|True|
|S|2|C|40|16|False|False|False|
|S|2|D|10|9|False|False|False|

The divergence check aligns proposed actions by invocation start; a missing invocation also counts. It excludes apply-time differences, so equal proposed sequences can still produce different trajectories. Full (start, committed_ms, validated_action) sequences are the appropriate additional clock-aware representation, not policy-map equivalence. Fixed A/B equality extends to job, worker and report arrays, consistent with the source making SEPARATE call AVG in smooth mode. Actual A/B can have equal proposals and routes but different outcomes because apply times differ. C/D differ substantively in destinations in both clocks. Across actual versus fixed, all AVG final route maps agree, and all SEPARATE maps agree except stream-1 C (three jobs).

## Check 8 — Lifecycle and CPU accounting

The following per-episode means use all 40 completed jobs. Commit time is explicit committed_ms for the accepted assignment; ready means local_ready_ms for local, edge_ready_ms for remote. All stage orderings are checked. Dequeue→done elapsed time includes throttle/report interruption and service quantization; it is not consumed CPU. Ready→dequeue is the raw cpu_start_ms endpoint gap, not time to first positive service.

|Panel|Stream|Cell|Policy|Release→commit|Commit→ready|Ready→dequeue|Dequeue→CPU done|CPU done→usable|Edge throttle sum|All report slots|All occupied-slot waste|Edge reset discard|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|O|1|A|ALL_LOCAL|9.775|2.000|0.450|156.500|0.000|0|2365|1925.533|N/A*|
|O|1|A|AVG_EFT|9.875|13.475|0.000|145.600|0.700|0|2369|1928.333|N/A*|
|O|1|A|CPU_ONLY|9.850|29.950|0.000|137.475|1.400|0|2369|1926.700|N/A*|
|O|1|A|SEPARATE|9.925|13.450|0.000|145.600|0.700|0|2369|1928.333|N/A*|
|O|1|B|ALL_LOCAL|9.750|2.000|0.475|156.500|0.000|0|2365|1925.533|N/A*|
|O|1|B|AVG_EFT|9.775|4.400|0.000|154.950|0.100|0|2365|1925.533|N/A*|
|O|1|B|CPU_ONLY|9.875|38.575|0.000|137.475|1.400|0|2369|1926.700|N/A*|
|O|1|B|SEPARATE|9.850|4.425|0.000|154.950|0.100|0|2365|1925.533|N/A*|
|O|1|C|ALL_LOCAL|9.750|2.000|0.475|156.500|0.000|0|2365|2141.833|4559.500|
|O|1|C|AVG_EFT|9.950|15.100|0.000|135.250|0.800|150|2346|2124.433|4236.367|
|O|1|C|CPU_ONLY|9.825|31.450|0.000|120.700|1.500|335|2346|2123.233|3969.700|
|O|1|C|SEPARATE|11.275|31.675|0.475|120.600|1.600|429|2346|2125.133|3936.367|
|O|1|D|ALL_LOCAL|9.800|2.000|0.450|156.500|0.000|0|2365|2141.833|4559.500|
|O|1|D|AVG_EFT|9.800|4.400|0.000|153.375|0.100|0|2365|2141.833|4517.833|
|O|1|D|CPU_ONLY|9.875|38.625|0.000|124.125|1.400|345|2346|2126.000|4011.367|
|O|1|D|SEPARATE|10.950|23.325|0.000|132.725|1.000|168|2346|2125.433|4196.367|
|O|2|A|ALL_LOCAL|10.175|2.000|0.000|151.650|0.000|0|2300|1872.667|N/A*|
|O|2|A|AVG_EFT|10.550|8.225|0.000|145.425|0.400|0|2300|1872.267|N/A*|
|O|2|A|CPU_ONLY|10.250|25.200|0.000|133.650|1.300|0|2300|1871.067|N/A*|
|O|2|A|SEPARATE|10.250|8.225|0.000|145.425|0.400|0|2300|1872.267|N/A*|
|O|2|B|ALL_LOCAL|10.200|2.000|0.000|151.650|0.000|0|2300|1872.667|N/A*|
|O|2|B|AVG_EFT|10.225|2.000|0.000|151.650|0.000|0|2300|1872.667|N/A*|
|O|2|B|CPU_ONLY|10.175|26.775|0.000|133.650|1.300|0|2300|1871.067|N/A*|
|O|2|B|SEPARATE|10.225|2.000|0.000|151.650|0.000|0|2300|1872.667|N/A*|
|O|2|C|ALL_LOCAL|10.225|2.000|0.000|151.650|0.000|0|2300|2082.667|4470.100|
|O|2|C|AVG_EFT|10.225|8.225|0.000|141.400|0.400|90|2300|2082.567|4303.433|
|O|2|C|CPU_ONLY|10.375|30.275|0.000|111.775|1.400|139|2300|2083.067|3891.767|
|O|2|C|SEPARATE|11.400|37.025|0.575|102.675|1.800|234|2360|2083.000|3758.433|
|O|2|D|ALL_LOCAL|10.200|2.000|0.000|151.650|0.000|0|2300|2082.667|4470.100|
|O|2|D|AVG_EFT|10.175|2.000|0.000|151.650|0.000|0|2300|2082.667|4470.100|
|O|2|D|CPU_ONLY|10.275|28.250|0.000|119.425|1.300|206|2300|2082.667|3971.767|
|O|2|D|SEPARATE|11.300|12.450|0.000|134.400|0.900|179|2300|2082.800|4180.100|
|S|1|A|AVG_EFT|10.975|13.500|0.000|145.600|0.700|0|2369|1928.333|N/A*|
|S|1|A|SEPARATE|10.975|13.500|0.000|145.600|0.700|0|2369|1928.333|N/A*|
|S|1|B|AVG_EFT|10.975|4.425|0.000|154.950|0.100|0|2365|1925.533|N/A*|
|S|1|B|SEPARATE|10.975|4.425|0.000|154.950|0.100|0|2365|1925.533|N/A*|
|S|1|C|AVG_EFT|10.975|15.050|0.000|135.150|0.800|146|2346|2124.533|4236.367|
|S|1|C|SEPARATE|10.975|30.400|0.450|118.575|1.500|306|2346|2125.367|3961.367|
|S|1|D|AVG_EFT|10.975|4.425|0.000|153.375|0.100|0|2365|2141.833|4517.833|
|S|1|D|SEPARATE|10.975|23.375|0.000|132.725|1.000|168|2346|2125.433|4196.367|
|S|2|A|AVG_EFT|11.300|8.200|0.000|145.425|0.400|0|2300|1872.267|N/A*|
|S|2|A|SEPARATE|11.300|8.200|0.000|145.425|0.400|0|2300|1872.267|N/A*|
|S|2|B|AVG_EFT|11.300|2.000|0.000|151.650|0.000|0|2300|1872.667|N/A*|
|S|2|B|SEPARATE|11.300|2.000|0.000|151.650|0.000|0|2300|1872.667|N/A*|
|S|2|C|AVG_EFT|11.300|8.200|0.000|141.325|0.400|87|2300|2082.567|4303.433|
|S|2|C|SEPARATE|11.300|37.250|0.550|102.550|1.800|229|2360|2080.700|3758.433|
|S|2|D|AVG_EFT|11.300|2.000|0.000|151.650|0.000|0|2300|2082.667|4470.100|
|S|2|D|SEPARATE|11.300|12.450|0.000|134.325|0.900|176|2300|2082.800|4180.100|

CPU_start_ms is assigned when a record becomes current, before the cap check. Therefore the many zero ready→dequeue gaps do not establish zero CPU waiting: own-throttle can accrue after that timestamp inside dequeue→CPU-done. For example actual stream-1 C SEPARATE has 429 summed edge throttle ms and stream-2 C SEPARATE 234ms. These worker sums may include report as well as app throttle and can overlap across workers; they are not added to job flow or interpreted as a global elapsed time. Report occupied slots total 2300–2369 over the entire episode, including workers idle of application work; this is paid full-lifecycle telemetry, not necessarily a bottleneck.

*Smooth A/B reset discard is deliberately N/A: the inherited _release loop resets the bookkeeping bucket and increments reset_discarded_cpu even for smooth mode, while only ideal_bucket execution decrements that bucket. Its nonzero smooth discard is not lost physical smooth capacity. Periodic C/D values are real remaining allowances at reset under this simulator, often idle rather than backlog loss. Quantization waste is only unused capacity in occupied slots, not all idle capacity. Job/report usage, report occupancy and reset bookkeeping cannot be blindly summed as useful saturated service. This limits interpretation, not the observed completed flow arithmetic. No new model repair was made.


### Additional committed-sequence and CPU usage detail

Committed-sequence comparison includes all explicit commits, even no-ops, as ordered (start_ms, committed_ms, validated_action). First mismatch below is the start time of the first differing element; unequal-length tails count. It is clock-sensitive and complements the proposed-action and final-route checks, without claiming equivalent decision maps.

|Panel|Stream|Cell|AVG vs SEP first committed-sequence mismatch|
|---|---|---|---|
|O|1|A|70|
|O|1|B|50|
|O|1|C|20|
|O|1|D|20|
|O|2|A|110|
|O|2|B|290|
|O|2|C|10|
|O|2|D|10|
|S|1|A|equal|
|S|1|B|equal|
|S|1|C|20|
|S|1|D|20|
|S|2|A|equal|
|S|2|B|equal|
|S|2|C|40|
|S|2|D|10|

CPU usage below sums the full 23-worker episode, with edge-only usage separately retained. The job+report identity holds per worker to floating serialization tolerance 1e-8. These are CPUms in the simulator, not measured controller/process CPU and not reference work units.

|Panel|Stream|Cell|Policy|All job CPUms|All report CPUms|Edge job CPUms|Edge report CPUms|
|---|---|---|---|---|---|---|---|
|O|1|A|ALL_LOCAL|6246.667|236.500|0.000|30.900|
|O|1|A|AVG_EFT|5371.667|236.900|291.667|30.900|
|O|1|A|CPU_ONLY|4605.000|236.900|558.333|30.900|
|O|1|A|SEPARATE|5371.667|236.900|291.667|30.900|
|O|1|B|ALL_LOCAL|6246.667|236.500|0.000|30.900|
|O|1|B|AVG_EFT|6121.667|236.500|41.667|30.900|
|O|1|B|CPU_ONLY|4605.000|236.900|558.333|30.900|
|O|1|B|SEPARATE|6121.667|236.500|41.667|30.900|
|O|1|C|ALL_LOCAL|6246.667|236.500|0.000|30.900|
|O|1|C|AVG_EFT|5246.667|234.600|333.333|30.600|
|O|1|C|CPU_ONLY|4480.000|234.600|600.000|30.600|
|O|1|C|SEPARATE|4380.000|234.600|633.333|30.600|
|O|1|D|ALL_LOCAL|6246.667|236.500|0.000|30.900|
|O|1|D|AVG_EFT|6121.667|236.500|41.667|30.900|
|O|1|D|CPU_ONLY|4605.000|234.600|558.333|30.600|
|O|1|D|SEPARATE|5126.667|234.600|373.333|30.600|
|O|2|A|ALL_LOCAL|6053.333|230.000|0.000|30.000|
|O|2|A|AVG_EFT|5553.333|230.000|166.667|30.000|
|O|2|A|CPU_ONLY|4608.333|230.000|481.667|30.000|
|O|2|A|SEPARATE|5553.333|230.000|166.667|30.000|
|O|2|B|ALL_LOCAL|6053.333|230.000|0.000|30.000|
|O|2|B|AVG_EFT|6053.333|230.000|0.000|30.000|
|O|2|B|CPU_ONLY|4608.333|230.000|481.667|30.000|
|O|2|B|SEPARATE|6053.333|230.000|0.000|30.000|
|O|2|C|ALL_LOCAL|6053.333|230.000|0.000|30.000|
|O|2|C|AVG_EFT|5553.333|230.000|166.667|30.000|
|O|2|C|CPU_ONLY|4318.333|230.000|578.333|30.000|
|O|2|C|SEPARATE|3918.333|230.000|711.667|30.000|
|O|2|D|ALL_LOCAL|6053.333|230.000|0.000|30.000|
|O|2|D|AVG_EFT|6053.333|230.000|0.000|30.000|
|O|2|D|CPU_ONLY|4558.333|230.000|498.333|30.000|
|O|2|D|SEPARATE|5183.333|230.000|290.000|30.000|
|S|1|A|AVG_EFT|5371.667|236.900|291.667|30.900|
|S|1|A|SEPARATE|5371.667|236.900|291.667|30.900|
|S|1|B|AVG_EFT|6121.667|236.500|41.667|30.900|
|S|1|B|SEPARATE|6121.667|236.500|41.667|30.900|
|S|1|C|AVG_EFT|5246.667|234.600|333.333|30.600|
|S|1|C|SEPARATE|4421.667|234.600|608.333|30.600|
|S|1|D|AVG_EFT|6121.667|236.500|41.667|30.900|
|S|1|D|SEPARATE|5126.667|234.600|373.333|30.600|
|S|2|A|AVG_EFT|5553.333|230.000|166.667|30.000|
|S|2|A|SEPARATE|5553.333|230.000|166.667|30.000|
|S|2|B|AVG_EFT|6053.333|230.000|0.000|30.000|
|S|2|B|SEPARATE|6053.333|230.000|0.000|30.000|
|S|2|C|AVG_EFT|5553.333|230.000|166.667|30.000|
|S|2|C|SEPARATE|3918.333|230.000|711.667|30.000|
|S|2|D|AVG_EFT|6053.333|230.000|0.000|30.000|
|S|2|D|SEPARATE|5183.333|230.000|290.000|30.000|

## Check 9 — Scientific interpretation and limits

The four cells are scientifically distinguishable under common nominal CPU/radio supply: measured fixed-clock effects and altered C/D routes provide evidence of a temporal offloading tradeoff in this synthetic law. The current controls reveal it with mixed magnitude and signs. They do not identify a universal network×CPU phenomenon, a causal-optimal gap, or a necessity for a joint learned controller. In particular CPU_ONLY is not a temporal-factor ablation, AVG already scores both resources, and SEPARATE is a public phase-averaged approximation. The common radio continuation is frozen for all policies, so any later learned gain concerns location decisions conditional on that continuation.

This panel has two paired synthetic workload streams and one actual runtime observation per configuration. Shared jobs are correlated; four cells and policies reuse each stream, and initialization uncertainty is absent for these deterministic controls. Reported interactions are descriptive paired values, not independent eight-cell population samples or statistically established deployment effects. No p-value, confidence claim, job-level independence, Linux cpu.max guarantee, real-world workload incidence or broad TMC contribution is asserted. The two streams show materially different strength of the temporal heuristic; preserve both. Source-level public rights, feature compression, sparse edge diversity, finite-path matching and nonadditive clock effects bound model identifiability. Actual MLP/PPO training is a separate admitted baseline task; these outcomes neither certify nor prohibit its value. No new method/hyperparameter/source/config change, new physical evaluation, replay, package action or stage decision is proposed.

## Check 10 — Raw byte provenance

Exact run directories are results/v6/raw/<run ID>. Each row below hashes the result.json and config.json bytes read in this analysis and records the raw result public-law SHA. This report does not restate a 636-file resource/lineage audit. Raw final_record/config and six named frozen source files were read after raw results; only standard-library JSON/hash/rational arithmetic was run. No model/project import or simulator transition occurred. Report-writing/tool/provider CPU is unmetered, not zero.

|Run ID|Result SHA256|Config SHA256|Law SHA256|
|---|---|---|---|
|V6_OPERATIONAL_V6_DEV_1_A_ALL_LOCAL|844146c7e456b73d4fabb7d2465712f9768158fb42c0c4a88e792e1d641381ed|0924657267e36221997edebb1c65be6e74ece61641483f1e6ab27bee020a80f3|1c78d8fafe8667e5b12a9e1ba32b82b601a5f608ac653bb816157066ab0d113a|
|V6_OPERATIONAL_V6_DEV_1_A_AVG_EFT|2f53abf2e8bcfbd9ce94459ccfd88117997b045202afea247cdacc4e17867a24|a5f809ce031807cf04f9a2181793ce4356196e7964ac00b7da257dc11b78d233|1c78d8fafe8667e5b12a9e1ba32b82b601a5f608ac653bb816157066ab0d113a|
|V6_OPERATIONAL_V6_DEV_1_A_CPU_ONLY|5922f8ae9579ebd8720ca167e5639607914fb8c0e251c18dd7a7199862aa9fb0|16128b1584f4fa82805baecccff0491b29e8a6adabc26d05ed7a34d37ae2d7c9|1c78d8fafe8667e5b12a9e1ba32b82b601a5f608ac653bb816157066ab0d113a|
|V6_OPERATIONAL_V6_DEV_1_A_SEPARATE|2cab5c1baf799e72756f402669e57c7d9a96a0ca40411a204c1d6da5e6755aaf|32352808b4fb94f7ccd9adad5169ae505e53a8de80b34211e8d3c19c5f4d36ad|1c78d8fafe8667e5b12a9e1ba32b82b601a5f608ac653bb816157066ab0d113a|
|V6_OPERATIONAL_V6_DEV_1_B_ALL_LOCAL|c845df61e46c33928f2907e19219ed73f1a038d80856e3fe0f56f6750efbe90a|4792c10d7c633e0bf2164280a2484f17a45c7293430167850deebb6c0e02c247|0f66880a61e28f1fc85a00a75eec42ab30557bb7a359b0ffdecb04d086e49c13|
|V6_OPERATIONAL_V6_DEV_1_B_AVG_EFT|0d7baeff3d94da0d8211fd0dcd1abdc22e21ee618ef38f5fe911add11456f56f|37645b903c58d049f0f882765b3889a9e0db20584d70a8da183225086381da18|0f66880a61e28f1fc85a00a75eec42ab30557bb7a359b0ffdecb04d086e49c13|
|V6_OPERATIONAL_V6_DEV_1_B_CPU_ONLY|ff26de6d3e09942380d8f2932fa2f32b7e07866a13049e08ff28730c04584838|f3c74981472ae6a3a94cb41b6a49688641b50927fa993015c9daa031150e88ef|0f66880a61e28f1fc85a00a75eec42ab30557bb7a359b0ffdecb04d086e49c13|
|V6_OPERATIONAL_V6_DEV_1_B_SEPARATE|890a4ffdbe8bbac6269a586bda513920529b4a5b3d7476f4fab8f20c3266f650|c5625c47b597722b2de74dd2c89200edc021c9ad8795680ffc05d3a920c56d3e|0f66880a61e28f1fc85a00a75eec42ab30557bb7a359b0ffdecb04d086e49c13|
|V6_OPERATIONAL_V6_DEV_1_C_ALL_LOCAL|69b9c1d51c499139ad1dbbccfb475dd27ddebf00db0ec7174fe4b60a884d5b29|18d83665a971540bb7b7490a5a523297a01d1cf4b520cf410d992f0210813ec9|1cec1ad5fffdc145a37695f140101706c9a0ed34e2187cfe6a6c35414372dd0e|
|V6_OPERATIONAL_V6_DEV_1_C_AVG_EFT|c331001ef4652576380be50f8bb0d6a3f6343dee331d9ef50dc721aaaa752512|3ac5f5f50750c6f6c32dec41065baca2b525fa6e2db532c1291a101bc217eff8|1cec1ad5fffdc145a37695f140101706c9a0ed34e2187cfe6a6c35414372dd0e|
|V6_OPERATIONAL_V6_DEV_1_C_CPU_ONLY|284d952248bd039c3aa5b89fb411fbd56bbee94f8f5b16baa14a4b8405bbe3fd|bbf3d6c6835d453d75a6d44897cad8ce85b3140dd07b6a1770a7b4682d662632|1cec1ad5fffdc145a37695f140101706c9a0ed34e2187cfe6a6c35414372dd0e|
|V6_OPERATIONAL_V6_DEV_1_C_SEPARATE|c234d7cb679b33ba02675edd7548d7e426cf0578fa3d57173aa9af836c2c6ec9|66bcbffc9e5ca0b835e43b98730f20869b3bfc047a3ed0abdf1e35ccb6b0a6a2|1cec1ad5fffdc145a37695f140101706c9a0ed34e2187cfe6a6c35414372dd0e|
|V6_OPERATIONAL_V6_DEV_1_D_ALL_LOCAL|9d70ad4b22c0157fa0f9d04670e3a770a97bfd0c5f6b2720d6fbcf75bf12068c|750172ba4bab144f162bb5411e6d2ff541e1f8158a1199f29150a499620f138e|5c27309d23b1fd675536c1553466e1374c850e08fd28e2b3957e9fbbbe8bd07d|
|V6_OPERATIONAL_V6_DEV_1_D_AVG_EFT|e4bc9686cb50ecf5e9b4bbb5f148ef6fa046f1e81716b386ddc3b4ac3182ca97|98c0a84b4ec9092bd60deda80851ed5c16102c0e3a74720d3e04b548793e288c|5c27309d23b1fd675536c1553466e1374c850e08fd28e2b3957e9fbbbe8bd07d|
|V6_OPERATIONAL_V6_DEV_1_D_CPU_ONLY|f0085fa4937b4fbb8519a999850a93874ba0d29d249d578cb12a43bc9d768253|2b5ded76f4d5ff9f2a86dcab136e5a4ad0ae603d7aaa4b1288757b79703703a0|5c27309d23b1fd675536c1553466e1374c850e08fd28e2b3957e9fbbbe8bd07d|
|V6_OPERATIONAL_V6_DEV_1_D_SEPARATE|0701000ff7f681754e9f92315cb1a6952e4dbc8639611267e2f0c87f2959fab6|6fbb00b213332e694d7f9f76552fea17247431b2b52b3ec7a0dfcb6a03fa63f4|5c27309d23b1fd675536c1553466e1374c850e08fd28e2b3957e9fbbbe8bd07d|
|V6_OPERATIONAL_V6_DEV_2_A_ALL_LOCAL|494d39d7da428159351a5e47fef90893ad534d2d429a7b63cbc1ac10ba9d0b0e|832a768a90c79d6eedd4fd33765910e0422b90c49a8209d5e0e177b7ee573a77|1c78d8fafe8667e5b12a9e1ba32b82b601a5f608ac653bb816157066ab0d113a|
|V6_OPERATIONAL_V6_DEV_2_A_AVG_EFT|f396c99d6311d8016672525b17e467b45620327c47418113e42036321f0c63e7|fbd84c89d1fff5d1f640865a43a1cd4fd5f316ebf18caa022dd097b825cbcdde|1c78d8fafe8667e5b12a9e1ba32b82b601a5f608ac653bb816157066ab0d113a|
|V6_OPERATIONAL_V6_DEV_2_A_CPU_ONLY|be55137e4f88cb96568c62ee3ce3888acdefad9b53b0e99e0d6a0386e6fa035f|0225236c4edeb64b20b2062a00aa6ee95fa3b69a8e5197e9fc7ea88fecccedbe|1c78d8fafe8667e5b12a9e1ba32b82b601a5f608ac653bb816157066ab0d113a|
|V6_OPERATIONAL_V6_DEV_2_A_SEPARATE|71b5fa138a7b7e58eab324b03f4c9c44436896ddb59fcba07a8cb7743a5fd9db|b74684f3dde944635d056db39b7997921b38a78f70be6e1e7e6478b41167b836|1c78d8fafe8667e5b12a9e1ba32b82b601a5f608ac653bb816157066ab0d113a|
|V6_OPERATIONAL_V6_DEV_2_B_ALL_LOCAL|56f8ec2d7c083f716a5566d46893e5524c9f504dfebae9305894d932e11a554c|b4c55d5002faba84ed34b1c1c1a034bda62069b0c56b29dff2f1a1cf85b8ea29|0f66880a61e28f1fc85a00a75eec42ab30557bb7a359b0ffdecb04d086e49c13|
|V6_OPERATIONAL_V6_DEV_2_B_AVG_EFT|3952f356275c9689a74c4e1fc4426afd02b5d3f7603f4e08b2116d7e4af3b619|2eef278d8e831f595fa60af72357bf2881795291513965e7da8b74a81149d087|0f66880a61e28f1fc85a00a75eec42ab30557bb7a359b0ffdecb04d086e49c13|
|V6_OPERATIONAL_V6_DEV_2_B_CPU_ONLY|27a4a7044acb2b6768dd445569f85db06bf8a89150fff322e496050e2513e3ec|ee8dbd2a3c041a554d4bd9aa79c68998b5dc2834d406701810600e11329d669d|0f66880a61e28f1fc85a00a75eec42ab30557bb7a359b0ffdecb04d086e49c13|
|V6_OPERATIONAL_V6_DEV_2_B_SEPARATE|d051a65a49ae1223fd9fd89aaf443b12b702877faadb90dc3cc10ec275a4def8|96017f2d563ddbe3fd08d01aad7ebe014f13b30bda88e27aa502218b6d61e973|0f66880a61e28f1fc85a00a75eec42ab30557bb7a359b0ffdecb04d086e49c13|
|V6_OPERATIONAL_V6_DEV_2_C_ALL_LOCAL|37e194d489eae18ca48260ddde59025d6cab8adc942de784fe483f6591811951|186688bc17b2d890d6259c1c62c8264d0a6037aedb12de523bf935d8e40879d0|1cec1ad5fffdc145a37695f140101706c9a0ed34e2187cfe6a6c35414372dd0e|
|V6_OPERATIONAL_V6_DEV_2_C_AVG_EFT|456eb38591786dd1a14a5c4fc6f7d6dcacae50168eea64d27f764683a73a0c4e|9bd7c6cb57f56fb77749af2bf36c07e99a7fa3a33ed11afa4c27e604f537c8a9|1cec1ad5fffdc145a37695f140101706c9a0ed34e2187cfe6a6c35414372dd0e|
|V6_OPERATIONAL_V6_DEV_2_C_CPU_ONLY|406ac64ea67c55e6da51674192669f551df109ee971fde3323897f806eb02f4f|bdf6256a3f4f3720aa6a1ec93ccb146d11bec2010c0e30666403c28fdbcb0fb5|1cec1ad5fffdc145a37695f140101706c9a0ed34e2187cfe6a6c35414372dd0e|
|V6_OPERATIONAL_V6_DEV_2_C_SEPARATE|67757f9d4034e85dcb2141ab3d05b8af0030244f5e61623ea535671a17908d6a|9535ff8bb382e6b660406b6220a8da9008bfe468bdffcff3db6de52dcb32da5b|1cec1ad5fffdc145a37695f140101706c9a0ed34e2187cfe6a6c35414372dd0e|
|V6_OPERATIONAL_V6_DEV_2_D_ALL_LOCAL|639596475e9e9f959b958011385f072d33021811c7fd9bd8a2a7ab5fc011be5c|99a562dafb5ecf0ebfebceefad4f55716d77561bbf607cc8aba8d12aa44e7ed5|5c27309d23b1fd675536c1553466e1374c850e08fd28e2b3957e9fbbbe8bd07d|
|V6_OPERATIONAL_V6_DEV_2_D_AVG_EFT|8d8b851525a44a08ed8735eda72f70575c7ce9c7fc997484ac5c7fc8acb55b29|3279d513a8b0224b38eb06c4fe176376a9cdbcaa954c198bd74fa6d46f8ff9e9|5c27309d23b1fd675536c1553466e1374c850e08fd28e2b3957e9fbbbe8bd07d|
|V6_OPERATIONAL_V6_DEV_2_D_CPU_ONLY|387cb969b7c7a55ab49b7aae58696de442dfec1db4ff3dad855bb78d2ef3763f|4440931a0cca2d16077741f2cdc3cd1aaa1867d1d47c908a73c8438ccbf5c54c|5c27309d23b1fd675536c1553466e1374c850e08fd28e2b3957e9fbbbe8bd07d|
|V6_OPERATIONAL_V6_DEV_2_D_SEPARATE|bcaeb97eb23030e0212eaaf2232abc907027e4baadad3beedee3a2a4bdd28d56|5928259983e30b767d3026670b470de6ce37202a9005b0804034c9f284752d87|5c27309d23b1fd675536c1553466e1374c850e08fd28e2b3957e9fbbbe8bd07d|
|V6_STRUCTURAL_V6_DEV_1_A_AVG_EFT|72af6e83fc26ed3c4fffad1bf3fe4999e0f530a11257d70c0d0d42196f1e7c44|a4a9672608d6d4fc683f7821d11bbd46530b5592f9ae5c463c4dd3d7b07237dc|5e980eba974e1f7995f91220f130f0e12c4eeaba51308fb3cbf8ba03d9c4c7c9|
|V6_STRUCTURAL_V6_DEV_1_A_SEPARATE|eca429d5ea5645d03085cb33dee3e3e7b287a50af7ed2e96b75a812f9cefd8e7|08742442640f2637c2f84e1642559ff5078d371aa127b77a82af18e72df61cc1|5e980eba974e1f7995f91220f130f0e12c4eeaba51308fb3cbf8ba03d9c4c7c9|
|V6_STRUCTURAL_V6_DEV_1_B_AVG_EFT|2b4dc7b11d44cb706632da4b278ceaf303d13d7a1833141571b1b62351d93d48|f19657493d70204e4cd7d1d5112922f200623a0cf2aa1c3aecb8a294a9ea883d|b806eb1d04249ec838eae017f41757a1d76e1bfe547ac8bedf3507d01620464d|
|V6_STRUCTURAL_V6_DEV_1_B_SEPARATE|31487d473051af06818055269d5959214f862ffb86b2cd23d25fcc564ec8127b|c1b1e6ad07600cdc586046bad693a26de538b25b0ebd944de6e061def864020c|b806eb1d04249ec838eae017f41757a1d76e1bfe547ac8bedf3507d01620464d|
|V6_STRUCTURAL_V6_DEV_1_C_AVG_EFT|ef02a9277d4f6dc0eb47450081dd965e8952eebc0ab4173451e7e93959476744|1cb8ac852128d30eb1f18b119a877e89402e20d818b7e95f81b53e2930ed0831|5043d4abdf0e87aefdfbe20509924a337421cceca91a75613c658f502da1289b|
|V6_STRUCTURAL_V6_DEV_1_C_SEPARATE|960b82d2098e88a88c95f6e31981704406dec04f10f58368ead08a8b5abccda6|ee706ce152621b4b51a438263f04538f8d44aeaa68d5fc1a134c52f32b047a39|5043d4abdf0e87aefdfbe20509924a337421cceca91a75613c658f502da1289b|
|V6_STRUCTURAL_V6_DEV_1_D_AVG_EFT|dff067e6bd65897e66fa10d9ae35aabe7e56981c240e811b7027f5c2d787785b|cbe6bbfc3cd43bec516294afefd44428687e5ca27e057909310f8786daf8b8c6|bf05cb567a624c3934cd3cbbb3740c0dd9307486ec59d79f8fa543dd2bc107b2|
|V6_STRUCTURAL_V6_DEV_1_D_SEPARATE|911aa93bd97c159cc06d31b1618a5dc9b0a0a850ed9f7ba5ea76e72c2c07d282|3c0ae1280c94198af86005b4280f0bf4f7c76747e9693f10a7e2ef64bd5a4b85|bf05cb567a624c3934cd3cbbb3740c0dd9307486ec59d79f8fa543dd2bc107b2|
|V6_STRUCTURAL_V6_DEV_2_A_AVG_EFT|95e37d37ca725f242601ffe21d4a5f9560663298568806f05bd0df6d8769f807|8ce8f8ae8f022ca9cf26f12588bf15d38a74a749a58f32f4bf0a916080aa0f4c|5e980eba974e1f7995f91220f130f0e12c4eeaba51308fb3cbf8ba03d9c4c7c9|
|V6_STRUCTURAL_V6_DEV_2_A_SEPARATE|4b09632956966ea2d328d8e5c0ff77b0f6e50ee7b87e22f656b979e1a8a8164f|6b9f869db3181d231384eb4091a0f2ff79741f0a923430217fb55385ba6e3787|5e980eba974e1f7995f91220f130f0e12c4eeaba51308fb3cbf8ba03d9c4c7c9|
|V6_STRUCTURAL_V6_DEV_2_B_AVG_EFT|45dd59fbd45f59ee3f4f258b8d55e4ca732c0816129ebbed8b6b67fbe01adc9c|ecd76662c52a182341c65150b79631385b43e86199af1e58b2d5f1314d509928|b806eb1d04249ec838eae017f41757a1d76e1bfe547ac8bedf3507d01620464d|
|V6_STRUCTURAL_V6_DEV_2_B_SEPARATE|4d60811a0e2b19d0ea98769f86d1fb14e856a43d47d9b3eb0536fd799787f24a|a663f642cb39e8076ed0a5effebeefe5e31a7580a978150d2c1a85104db4d9e1|b806eb1d04249ec838eae017f41757a1d76e1bfe547ac8bedf3507d01620464d|
|V6_STRUCTURAL_V6_DEV_2_C_AVG_EFT|cef04d04c84fad90e4ce960cb59b6ca385d607ff9c7eedb6f8970c998fc0ce1e|4b50e4f9153ea3a9347d65085f269fb23f8efc18239029e6dcb45e62621a877b|5043d4abdf0e87aefdfbe20509924a337421cceca91a75613c658f502da1289b|
|V6_STRUCTURAL_V6_DEV_2_C_SEPARATE|6cafa5759bf9a1b4e76e774655b538f436de6e600a9f708b92f2f27bc850ea03|f2cbbdeeef0a4c302aacdc39f2f19c4cfd2f86d2aee28c996556c55850fe94f3|5043d4abdf0e87aefdfbe20509924a337421cceca91a75613c658f502da1289b|
|V6_STRUCTURAL_V6_DEV_2_D_AVG_EFT|7cd3d83cadf4ceea49aca4363a3e1ababc6732b859680deb242bb22cad4d0183|de1d51e7f2d06bab903c4586441e2b6a1ee5a578cd51393eaea9515d0fcc8eaf|bf05cb567a624c3934cd3cbbb3740c0dd9307486ec59d79f8fa543dd2bc107b2|
|V6_STRUCTURAL_V6_DEV_2_D_SEPARATE|29703a7aaf1f638bfc88d436c7934cd579efbea6cddd438dcbed7c85a427000d|d741774d37285e74463dfdd707e89213cb06dd9e9f1ab93ff4389faecbeae36b|bf05cb567a624c3934cd3cbbb3740c0dd9307486ec59d79f8fa543dd2bc107b2|

