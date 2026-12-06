# Curve100 stored callback timing review — Reviewer B

## Counts and descriptive summaries check

PASS the numerical stored-timing summaries in results/v7/processed/d_curve100_callback_timings.json, inspected SHAe9d01e1a63549be47c49be76653946f783077d062ca3a1ab7e3535bcc66d17f6, with the source-scope clarification below. Independently read all251decision rows from the three actual physical_result files and recomputed all four timing groups: count present/missing, first recorded value, median, nearest-rank P95 (sorted index ceil(.95n)−1), maximum and recorded sum. Every reported value agrees within floating representation tolerance. No row was rescored, replayed or newly timed.

| World | Callback rows | Inclusive wall median, ms | Inclusive wall P95, ms | Inclusive wall maximum, ms | Late rows present/missing |
|---|---:|---:|---:|---:|---:|
| MN06 |144|10.903191|16.701672|53.435585|143/1|
| MN09 |99|11.336841|16.829423|44.062629|99/0|
| GRAY09 |8|18.4452655|24.900616|24.900616|7/1|

All251wall_ns/cpu_ns values are present. Missing late-validation wall and CPU fields occur only at MN06invocation144and GRAY09invocation8: both final, uncommitted terminal callbacks. They remain missing; neither zero filling nor dropping the callback itself is justified. Their first-stage times remain in inclusive callback summaries. Small GRAYn=8makes nearest-rank P95equal the maximum; it is a descriptive statistic, not a reliable population-tail estimate.

Recorded inclusive wall sums are1621.859675/1142.688825/137.903301ms; inclusive CPU sums1352.608259/952.885703/113.418959ms. Summing floating millisecond conversions accounts for the tiny displayed representation differences. The first callbacks3.126896/3.163931/3.055650ms are simply the first observed controller invocations. Model/artifact load and actor construction precede the episode loop; these samples are not cold model-load/startup measurements, and the early callback may have no route bindings. They do not define warmed steady-state inference latency either.

## Source timing boundary check

Actual unchanged simulator/v5_kernel.py::_invoke starts monotonic/process CPU timing before observation construction, then includes the policy path and action validation. Under the shared JointEpisode adapter, that path includes the protected public_view/bridge, detached policy input, method features/history/actor-only forward and public action/mask/schema validation. It is not an isolated NN timer.

Crucial scope clarification: when fresh-state _prepare runs later, source explicitly ADDS late_wall_ns and late_cpu_ns into the original decision record's wall_ns/cpu_ns, while retaining separate late_validation_wall_ns/cpu_ns fields. Therefore persisted “measured_inclusive_callback” values include the first stage PLUS any performed fresh late-validation stage. Terminal callbacks lacking that stage contain only the first part. JSON callback_scope wording should explicitly mention the already-included late stage; its current short public/snapshot/features/actor/schema label is incomplete if interpreted as first-stage-only. Numerical summaries are correct. Do not add the separate late sums to these inclusive sums again or call their difference a measured NN-only component.

Late wall sums4.195344/3.113828/0.509666ms are positive for all249present late callbacks. Late CPU zeros occur142of143MN06rows,99of99MN09and7of7GRAY09; the remaining MN06row records2.074473ms. Median/P95late CPU values are0as stored. These literal observations do not establish zero CPU work, precise nanosecond component attribution, or where clock-resolution/accounting carry belongs. The source uses process_time_ns, but a nanosecond-valued field does not independently certify nanosecond measurement precision or additive component accuracy under the runtime's effective accounting. Retain zero samples as observed and missing samples as missing; do not invent a positive subdivision or infer a free validator.

## Fixed-clock interpretation and cost limits check

These episodes use FIXED_5MSwith declared4ms initial plus1ms late stage. The physical commit timeline and task Juse that structural contract, not the recorded real wall durations. A median observed inclusive wall time exceeding5ms is therefore an implementation-cost observation, not a recomputation of recorded95.515/94.93/21.08ms task flow. No observed timing subtraction, replacement or offline arithmetic supplies an ACTUAL_WALLquality/net-latency result. A separately gated physical ACTUALrerun with both correctly rounded paid stages is required for that inference.

Record totals cover the retained controller invocations, including terminal proposals as stated; they exclude cold load/setup, physical simulation outside the callback and final artifact logging. Receipt target CPUalso includes those other charged activities and must not be replaced by summed callback CPU. Matched policy comparisons need the same shared boundary; no free candidate feature extraction or candidate-only subtraction is admitted. These measurements alone establish neither RLbenefit nor an efficacy stopping rule. Active100→120and the principal240endpoint remain unchanged.

## Preserved analysis failure and decision

The derived JSON explicitly preserves the first read-only analysis KeyError caused by assuming terminal late fields existed, with its partial CPUmarked unmetered, not zero. The corrected present-field filter reproduces all counts and summaries without fabricating terminal zeros. This was an administration analysis failure, not a failed physical evaluation, extra forward or experiment; no new ordinary/start/step is inferred from it. Existing actual experiment/runner costs remain owned by their receipts.

Covered claim: arithmetic correctness and source meaning of these stored descriptive timings. Remaining limitation: inclusive mixed-stage boundaries, effective CPUclock precision, small samples and absent actual-clock net results. Resolving evidence: explicit scope wording and, only under separate existing gates, actual-clock matched physical evidence. Cheapest validation here was read-only recomputation of existing records. Decision: PASS descriptive summaries with explicit late-stage inclusion; no NN-only/cold-start/ACTUALnet-latency/efficacy conclusion.

Measured partial own stdlib verification CPU0.062940s, excluding imports/startup, initial source/JSON reads, tool/provider/teardown and report write. Final report-writing command emits its own partial prewrite CPU separately; other administration remains unmetered, not zero. Wrote only this assigned report. No project/Torch import, NNforward, target, physics, model rescore, process action, source/raw/derived-JSON/budget/old-sealed-report edit or secret payload access.
