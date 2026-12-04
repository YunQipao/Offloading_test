# V5 E2 practical raw-first analysis

PRIVATE. Independent Research Analyst; not author, executor, approver or Director. Evidence: ten imported raw run directories identified in the companion metrics JSON. Read raw/config/result/final record/source hashes/commitments first; no other analyst, author or Director interpretation was read. No hidden/sealed/confirmation payload was accessed.

## Outcome and paired criteria

All ten runs are uncensored COMPLETE with all40 usable results each. Principal practical rule: **FAIL**; cheap-control safeguard: **FAIL**. These are scoped frozen-instrument findings, not universal rejection of joint offloading. Means include actual two-stage controller wall delay and paid physical reports/transport.

|Stream|Calendar − separate ms/job|Calendar − all-local|Calendar − AVG_QUEUE_EFT|Calendar completed delay>5ms / skipped|
|---|---|---|---|---|
|1|6770.425|7634.475|7634.375|15 / 1880|
|2|21063.625|22509.200|22518.050|17 / 3831|

Negative principal difference below−1ms is required on BOTH streams. The safeguard requires each cheap difference <=1ms on EACH stream. There is no replacement of the predesignated calendar by the best observed controller. Both cheap controllers dominate calendar by>1ms on BOTH streams. Neither cheap controller matches calendar within1ms on both streams; this does not establish necessity when practical benefit fails.

## Provenance, pairing and accounting

All 350 recorded raw-file hashes match; complete raw hash coverage excludes final_record itself. Every29-file snapshotted source manifest matches the prospective source freeze and canonical SHA256 `5f53fbefceb5ddf6fa6778c2f992dea408440fc4118e4d1eca4c345469bdc0a3`. Config byte hashes match prephysical/result/final contracts and corresponding frozen actual configs; canonical config/identity hashes independently recompute. Each final record matches its append-only registry final entry (two STARTED records followed by SUCCEEDED) and every imported source/raw/final byte matches its returned archive copy. Freeze/model/amendment byte hashes match payload references. Verification errors: [].

Within EACH stream all six full-horizon prephysical component hashes (jobs, edges, local, network, reports, buffers) and public-law hashes match across all5 families. Observable per-job IDs/users/releases/true work also match. This verifies committed pairing; no generator was rerun and hash preimages were not independently reconstructed. The static generator specifies time-indexed stable component tags through a common60000ms cap; prephysical records report0 entries before commitment. Stop times differ, as expected. Policy-dependent reports/queues are not required to match.

Exactly10 physical evaluations,10 billable units,0 independent analytic evaluations; one physical/unit in each raw contract and final record. No fits, training, reset or replay is recorded. Sum actual target process CPU 230.911394s; sum target wall 232.197477s; maximum per-process peak RSS 124.355MiB. All below per-run600sCPU/wall,1GiB,1CPU/GPU0 limits. Summed wall is ten serial process durations, not queue overhead. Provider/tool/read-only inspection overhead is unmetered, not zero.

## Complete practical results

All values ms unless labeled; tail=p95 nearest-rank (38th of40), p99=max. All40 jobs remain in the denominator; direct sum(usable−release) equals holding_job_ms and40×reported mean for every row. No censored lower bound or successful-only mean is ranked.

|Stream/controller|Mean|Median|p95|Max|Done|Local/edge|End|
|---|---|---|---|---|---|---|---|
|S1 ALL_LOCAL|179.375|178.5|282|333|40|40/0|5094|
|S1 AVG_QUEUE_EFT|179.475|179.0|283|334|40|39/1|5095|
|S1 SEPARATE|1043.425|988.0|1782|2491|40|34/6|6430|
|S1 MATURE_CALENDAR|7813.850|10096.5|14622|15622|40|36/4|18957|
|S1 ACTION_CONDITIONED_PREDICTOR_ZF|996.625|785.0|1798|2264|40|34/6|6366|
|S2 ALL_LOCAL|190.300|180.5|284|334|40|40/0|5000|
|S2 AVG_QUEUE_EFT|181.450|180.0|285|335|40|37/3|5000|
|S2 SEPARATE|1635.875|1772.5|2639|4109|40|33/7|6920|
|S2 MATURE_CALENDAR|22699.500|32156.5|35005|37033|40|36/4|38484|
|S2 ACTION_CONDITIONED_PREDICTOR_ZF|1325.475|1349.0|2084|2312|40|34/6|6452|

## Runtime and invocation exposure

Cold=first invocation actual wall; steady=mean later actual wall (including final pending work). Applied delay summarizes only committed, validated invocations. C/P=committed/pending counts. Actual process CPU/wall comes from final wait4 records, not simulated workers.

|Stream/controller|Cold/steady wall ms|Applied median/max ms|C/P|Skipped/public|Actual CPU/wall s|RSS MiB|History bytes|
|---|---|---|---|---|---|---|---|
|S1 ALL_LOCAL|1.505/2.431|4.0/5|509/1|0/510|9.059/9.158|41.67|625052|
|S1 AVG_QUEUE_EFT|2.096/3.143|4.0/6|509/1|0/510|9.591/9.691|69.29|7186850|
|S1 SEPARATE|5.235/177.282|48.0/1188|35/1|607/643|15.244/15.379|43.91|527022|
|S1 MATURE_CALENDAR|5.243/1256.653|203.0/9504|15/1|1880/1896|42.216/42.378|74.35|430839|
|S1 ACTION_CONDITIONED_PREDICTOR_ZF|5.407/192.726|71.5/1174|32/1|604/637|15.139/15.273|42.04|523601|
|S2 ALL_LOCAL|1.474/2.466|4.0/11|499/0|1/500|8.997/9.101|41.45|613291|
|S2 AVG_QUEUE_EFT|2.160/3.230|5.0/6|500/0|0/500|9.583/9.692|68.79|7053997|
|S2 SEPARATE|5.220/377.203|181.0/1142|18/1|673/692|16.275/16.389|43.87|472330|
|S2 MATURE_CALENDAR|5.213/2258.148|48.0/31362|17/1|3831/3849|89.368/89.594|124.36|452611|
|S2 ACTION_CONDITIONED_PREDICTOR_ZF|5.344/331.617|154.0/1253|19/1|626/646|15.439/15.544|42.57|522075|

Per-invocation CPU can be0 in the raw process-time clock; it is not evidence of cost-free work. Pending invocations have already incurred measured work but have not committed actions. Invocation wall/CPU sums, stage statistics, resource preflight load/memory/disk, all counters, per-job and per-user mean/max, resource airtimes and worker details are retained in the JSON. `wall_ns`/`cpu_ns` already include late-validation cost; late fields are not added a second time.

After sealing initial raw findings, a factual boundary check was requested without other reports being disclosed. Independent source inspection confirms `run()` checks completion and breaks before `_invoke()` can commit an action at that boundary. Hence commitment requires `validated_action` and `apply_ms < end_ms`, not equality. S2 predictor's validated empty action at6452ms remains pending when its last job becomes usable at6452ms:19committed/1pending, not20/0. Its committed delay median is154ms and p95 is1253ms. This correction changes no job outcome, principal difference, safeguard or calendar trigger exposure. Other equality records in S1 cheap runs lack validation and were already pending.

## Waiting, control/report cost and work limits

Release→command is reconstructed from committed validated assignment times. Ready→CPU start is local/edge FCFS waiting. These do not identify descriptor-delivery time or known-job waiting separately. Reports continue during long scheduling delays; longer runs accrue more paid report traffic and CPU.

|Stream/controller|Release→command mean/max|Ready→start mean/max|Report CPU ms|Report occupied slots|Report bytes created/serialized|Commands/ACK/delivery ACK bytes serialized|Search/branches/world slots|
|---|---|---|---|---|---|---|---|
|S1 ALL_LOCAL|9.9/16|0.9/36|234.3|4493|300544/300544|2560/1280/1248|0/0/0|
|S1 AVG_QUEUE_EFT|10.7/16|0.0/0|234.3|4493|300528/300528|2560/1280/1248|0/0/0|
|S1 SEPARATE|806.5/1836|0.0/0|296.2|4892|379760/379760|2560/1280/1248|726/1356/360932|
|S1 MATURE_CALENDAR|7379.4/15353|9.5/246|874.0|13440|1119368/1119368|2560/1280/1248|1913/3280/795638|
|S1 ACTION_CONDITIONED_PREDICTOR_ZF|790.7/1748|0.0/0|293.8|5128|376688/376688|2560/1280/1248|726/1356/366897|
|S2 ALL_LOCAL|10.4/18|9.7/162|230.0|3850|295072/295072|2560/1280/1280|0/0/0|
|S2 AVG_QUEUE_EFT|11.1/17|0.0/0|230.0|3850|295040/295040|2560/1280/1280|0/0/0|
|S2 SEPARATE|1268.5/2127|0.5/21|318.7|4997|408544/408544|2560/1280/1216|712/1312/328213|
|S2 MATURE_CALENDAR|21528.6/34736|27.9/310|1771.0|27810|2267640/2267512|2560/1280/1248|2798/5140/1252318|
|S2 ACTION_CONDITIONED_PREDICTOR_ZF|1069.4/1945|0.0/0|297.8|4748|381792/381792|2560/1280/1216|700/1288/331410|

Worker CPU closure independently holds: sum usage=job+report, and sum per-job consumedCPU=worker jobCPU; recorded completed edge periods stay within their20/30/40ms quotas. The raw runtime reports exact-fraction conservation at each boundary, observation allowlist and holding identity. Worker quota discard/throttling, quantization waste, application/report occupied slots and report-positive slots are preserved in JSON; occupancy and consumed CPU are different quantities.

Static bounded-work contract:60000ms simulation cap,2,000,000 kernel events,40 jobs,20 users/3edges. Controller histories/actions/summaries keep at most4096 records, common retained-history cap64MiB; mature/predictive score+prefix cache cap32MiB and4096 score entries. Forecast limits:2,000,000 score calls,20,000,000 explicit world slots and20,000,000 combined calendar/terminal events. No raw row reached a recorded limit or failed. These limits scope the instrument; no hidden source execution or fit was used here.

## Mechanism evidence and limits

|Stream|Calendar multi-job frontier summaries|Max known frontier|Release→command median/max|Ready→CPU mean/max|
|---|---|---|---|---|
|1|9|24|9935.0/15353|9.50/246|
|2|14|34|31747.5/34736|27.88/310|

Static `v5_controls.py:72–94` scores the sum of mean remaining completions over every known unfinished job, with four quadrature branches; summaries show multi-job known frontiers and projected per-job completions. This establishes implemented consideration/exposure of known-job externalities, not the realized marginal externality of each action. The practical records show large decision waits/skipped opportunities and release-to-command waiting, but these descriptive associations do not isolate controller delay from changed routing, transport/report queues or FCFS service.

**Exact per-slot causal replay is absent:** main workload freezes `record_trace=False`; all ten trace arrays are empty. Raw per-job endpoints, report snapshots and decision summaries cannot reconstruct every descriptor delivery, queue occupancy, resource event or two observationally indistinguishable states. Thus traced cross-job causal waiting is not established to the full EPA1 mechanism standard by these artifacts alone. No source rerun/replay or post-result tuning was performed. Forecast limitations remain four correlated atoms, stationary mean host, known-frontier-only reconstruction, finite explicit horizon and fluid terminal approximation; predictors are zero-fit/uncalibrated and none is exact.

## Exact EPA1 conditional structural-trigger facts

1. All10 practical cells have been attempted and inspected here. Cheap families and all BC1 families complete uncensored; provenance/pairing/arithmetic checks pass. This alone does not replace fresh software/physics/information/baseline review, nor independently establish pre-seed A/B chronology for both modes. Frozen static source supports both actual and4+1ms modes, but no structural execution has occurred.

2(a). Complete-comparison failure is True: the principal and cheap safeguard results above leave an unresolved scheduling-versus-applied-delay question. 2(b) is False: no cost-incomplete practical row exists.

3. Required complete-record clock exposure is True: BOTH calendar streams have completed applied delays>5ms and skipped public opportunities while the kernel run still required work. This is exposure, not causal attribution.

4. Fresh independent A/B judgment that the model question is live, informative despite shared forecasts, and free of overriding novelty/physics/reference defects is still required, along with separate Director release and current exact config/resource/deadline checks. **This analyst does not approve or launch Panel S.** Factual trigger2(a)/3 satisfaction is not authorization.

Budget supplied in RAW READY:167/200 charged,33remaining=17nonreserve+16reserved. The optional complete10-cell structural panel would leave7nonreserve+16reserve if separately authorized; reserve16 remains held. Queue CPU3.615741808s was already charged by Director separately; target CPU is not to be charged twice. This report does not edit/reconcile the ledger or release confirmation. No fixed-clock or confirmation target call is made. Structural positives, if later obtained, could not rescue this practical failure.

## Scope and analysis accounting

One stdlib-only raw-analysis process; no project source import, compile, kernel/controller/generator/replay/train/fit/experiment, remote/target or publication call. Only assigned output files written.
Independent units are two paired exogenous streams, not ten treatments or eighty jobs. No p-values, confidence bounds, population frequency, task-independent inference or post-result tuning.
record_trace=False and empty trace arrays prevent exact per-slot causal replay and report/descriptor delivery/known-wait reconstruction. Command issue times reconstructed from validated applied assignments; ready-to-start queues and completion timestamps are descriptive factual intervals.
Known-frontier sum-flow scoring explicitly includes other known unfinished jobs; observed multi-job frontiers support mechanism exposure, not identified causal improvement. No counterfactual decomposition of the practical loss is claimed.
Final invocation work is included in measured invocation sums even when pending at drain; applied-delay statistics include only validated decisions with apply_ms < end_ms. Cold is first invocation; steady is all subsequent invocations, a descriptive partition rather than warmed benchmark.
Process actual CPU/wall/RSS are outer wait4 records; invocation CPU samples are retained even when zero due to coarse process CPU clock. Simulated worker CPU is a different quantity.
Checks verify byte provenance and self-reported invariants, arithmetic closure and source consistency, not Linux fidelity, universal correctness, calibrated forecasts, exact causal optimum or novelty. All conditions are synthetic.

Explicitly measured raw-analysis CPU 0.212956s (user 0.150892, system 0.062064); wall 0.290656s; process lifetime peak RSS 80740352 bytes. Timer starts after stdlib imports and ends before final JSON serialization/writes; preceding and subsequent shell/jq/text/tool/provider inspection, boundary-correction checks and artifact edits are unmetered, not zero. This is actual read/hash/statistics CPU, not experiment or inferred controller CPU.
