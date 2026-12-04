# V5 E2 fixed-clock structural raw analysis

PRIVATE. Independent Research Analyst; not method author, executor, approver or Director. New raw/config/result/final record/commitment/source evidence was inspected before any new interpretation. All10 new run IDs and paired actual IDs are preserved in the companion metrics JSON. Only these two new structural artifacts were written.

## Prespecified structural result

All10 structural cells are COMPLETE with all40 usable results. The fixed-clock calendar-versus-separate numeric rule (>1ms/job gain on BOTH streams): **FAIL**. The structural cheap safeguard: **PASS**. These are conditional artificial5ms-clock findings. The already observed actual-clock practical failure remains unchanged.

|Stream|Calendar − separate ms/job|Calendar − all-local|Calendar − AVG_QUEUE_EFT|Predictor − calendar|
|---|---|---|---|---|
|1|0.000|-1.175|-0.575|0.000|
|2|0.000|-21.975|-12.400|0.000|

Neither cheap controller matches calendar within1ms on BOTH streams or dominates it. AVG_QUEUE_EFT matches within0.575ms on S1, but is12.4ms slower on S2; all-local is1.175/21.975ms slower. The cheap safeguard therefore passes, without establishing necessity of joint temporal/complex planning. SEPARATE and predictor already match calendar exactly. No substitution of predictor or the observed best controller for the predesignated calendar is permitted.

## Provenance, pairing and exact clock

All350 new recorded raw-file hashes match with full coverage except final_record itself. All29source files match frozen canonical source `5f53fbefceb5ddf6fa6778c2f992dea408440fc4118e4d1eca4c345469bdc0a3` and the earlier actual source; no source changed after original seed opening. Raw config byte hashes match current frozen files and every prephysical/result/final contract; canonical config/identity hashes independently recompute. Every final equals its append-only registry final (two STARTED, then SUCCEEDED), and every raw/source/final byte equals its imported return copy. Freeze/model/EPA1 byte references match. Reverified all recorded raw hashes for all10 actual runs. Verification errors:[].

Within each stream all six component commitments (jobs/edges/local/network/reports/buffers) agree across all5 families and BOTH clock modes. Per-job ID/user/release/truework and seed identity also agree. Components are full60000ms-horizon commitments, not policy-dependent prefixes. Hashes are verified against preserved records; no generator or physical replay reconstructed preimages.

Static public-law metadata is identical after deleting only `declared_controller_cost_regime` and `fixed_reference_stage_budgets_ms`; normalized canonical SHA256 `227cf96a9b0d6c2bb4b1b16597cba5d424ca7ba67afb3b52a5b039a3fd68b180`. Manual transcription of the public distribution/capacity dictionary from unchanged static source reproduces actual-law hash `da91da5968bc234f063c390274e1ceb4d030c15807bc51f250799ee5c5829cfb` and fixed-law hash `371ba8c9f0d9a5a18b106a8d46ea624ff091a10fb83064fa17507ef159b9238b`. The two additions are ACTUAL_WALL/None versus COMMON_FIXED_5MS/[4,1]; no sampled jobs/path generation is performed.

Every validated structural invocation has initial delay4ms, fresh validity at start+4ms, late delay1ms, and apply=start+5ms. Every committed invocation therefore has exactly5ms applied delay. Any unvalidated pending invocation retains the initial4ms scheduled marker; it is not an applied action. BC1 summaries forecast the declared5ms delay from the first visible forecast. The source leaves the old action active during both stages and performs no fresh search in feasibility validation.

Strict commitment uses `validated_action` AND `apply_ms < end_ms`; completion breaks before `_invoke`, so equality remains pending. Actual `wall_ns`/`cpu_ns` already include late validation and are summed once. The artificial clock does not advance simulation by actual planner wall/CPU. These measurements remain paid physical process work and are not claimed to be deployable5ms latency.

## All-job objectives and assignments

Tail=p95 nearest-rank (38th of40); p99=max. Direct sum(usable−release)=holding_job_ms=40×mean on every complete row. No successful-only mean or censored lower bound is ranked.

|Stream/controller|Mean|Median|p95|Max|Done|Local/edge|End ms|Fixed − actual mean|
|---|---|---|---|---|---|---|---|---|
|S1 ALL_LOCAL|180.450|179.5|284|335|40|40/0|5094|1.075|
|S1 AVG_QUEUE_EFT|179.850|179.5|284|335|40|39/1|5094|0.375|
|S1 SEPARATE|179.275|178.5|284|335|40|36/4|5057|-864.150|
|S1 MATURE_CALENDAR|179.275|178.5|284|335|40|36/4|5057|-7634.575|
|S1 ACTION_CONDITIONED_PREDICTOR_ZF|179.275|178.5|284|335|40|36/4|5057|-817.350|
|S2 ALL_LOCAL|191.325|181.5|285|336|40|40/0|5000|1.025|
|S2 AVG_QUEUE_EFT|181.750|180.5|285|336|40|37/3|5000|0.300|
|S2 SEPARATE|169.350|155.5|285|336|40|26/14|5000|-1466.525|
|S2 MATURE_CALENDAR|169.350|155.5|285|336|40|26/14|5000|-22530.150|
|S2 ACTION_CONDITIONED_PREDICTOR_ZF|169.350|155.5|285|336|40|26/14|5000|-1156.125|

## Measured computation and artificial delay

Cold=first invocation, steady=mean of all subsequent invocations including pending work. C/P=committed/pending. Actual process CPU/wall/RSS are wait4 resources; simulated worker use is separate.

|Stream/controller|Cold wall/CPU ms|Steady wall/CPU ms|C/P|Skipped/public|Actual CPU/wall s|Peak MiB|Actual committed wall>5ms|
|---|---|---|---|---|---|---|---|
|S1 ALL_LOCAL|1.417/0.000|2.436/2.447|509/1|0/510|9.043/9.152|41.58|0|
|S1 AVG_QUEUE_EFT|2.180/4.001|3.160/3.080|509/1|0/510|9.597/9.699|69.42|1|
|S1 SEPARATE|5.189/4.002|38.653/38.552|506/0|0/506|27.365/27.483|47.76|503|
|S1 MATURE_CALENDAR|5.331/4.001|39.508/39.390|506/0|0/506|27.849/27.970|47.43|503|
|S1 ACTION_CONDITIONED_PREDICTOR_ZF|5.322/4.002|38.869/38.862|506/0|0/506|27.579/27.724|47.75|503|
|S2 ALL_LOCAL|1.556/0.000|2.467/2.371|500/0|0/500|8.980/9.073|41.51|0|
|S2 AVG_QUEUE_EFT|2.067/0.000|3.258/3.359|500/0|0/500|9.600/9.694|68.79|1|
|S2 SEPARATE|5.231/4.001|37.635/37.223|500/0|0/500|26.493/26.910|47.25|499|
|S2 MATURE_CALENDAR|5.526/3.723|37.804/37.639|500/0|0/500|26.717/26.836|47.27|499|
|S2 ACTION_CONDITIONED_PREDICTOR_ZF|5.318/4.001|36.836/36.784|500/0|0/500|26.242/26.373|47.39|499|

Panel totals:10physical/10billable units/0independent analytic evaluations; actual CPU199.465034s, serial process wall200.913725s, maximum per-process RSS69.418MiB. Every run remains below600sCPU/wall and1GiB,1CPU/GPU0; no fit, training, reset or replay. Queue administrative CPU3.397838895s and previous actual-analysis0.212956s were already charged once by Director; neither is recharged here.

## Worker queues, reports, caps and work

Release→command uses validated committed assignment application. Ready→CPU start is physical local/edge FCFS waiting. Descriptive release/ready endpoints do not reveal every descriptor-known time. All per-job values, per-user mean/max, worker details, byte/airtime counters, preflight and complete controller work counters are in JSON.

|Stream/controller|Release→command mean/max|Ready→CPU mean/max (positive jobs)|Report CPU ms|Report occupied slots|Report bytes created/serialized|Score/branches/world slots|History bytes|
|---|---|---|---|---|---|---|---|
|S1 ALL_LOCAL|11.03/16|0.90/36 (1)|234.3|4493|300544/300544|0/0/0|625145|
|S1 AVG_QUEUE_EFT|11.03/16|0.00/0 (0)|234.3|4493|300528/300528|0/0/0|7187027|
|S1 SEPARATE|11.78/41|1.15/40 (2)|234.6|4496|300960/300960|1544/3084/925255|1509165|
|S1 MATURE_CALENDAR|11.78/41|1.15/40 (2)|234.6|4496|300960/300960|2484/3176/943389|1509424|
|S1 ACTION_CONDITIONED_PREDICTOR_ZF|11.78/41|1.15/40 (2)|234.6|4496|300960/300960|1544/3084/925255|1509188|
|S2 ALL_LOCAL|11.43/16|9.78/163 (3)|230.0|3850|295072/295072|0/0/0|612308|
|S2 AVG_QUEUE_EFT|11.43/16|0.00/0 (0)|230.0|3850|295040/295040|0/0/0|7087090|
|S2 SEPARATE|11.43/16|0.00/0 (0)|230.0|3810|295040/295040|1514/3020/889248|1421583|
|S2 MATURE_CALENDAR|11.43/16|0.00/0 (0)|230.0|3810|295040/295040|2545/3140/912617|1422038|
|S2 ACTION_CONDITIONED_PREDICTOR_ZF|11.43/16|0.00/0 (0)|230.0|3810|295040/295040|1514/3020/889248|1421606|

All worker CPU sums close:usage=job+report and job use equals summed per-job CPU. Recorded completed edge periods stay within20/30/40ms quotas; quantization waste, throttle and discarded allowance remain in JSON. Raw invariant flags report exact arithmetic, per-boundary conservation, observation allowlist and holding identity. These checks support consistency, not kernel-fidelity certification.

Frozen limits are60000ms cap,2,000,000kernel events,40jobs; histories/summaries4096 and retained64MiB; forecast score+prefix cache32MiB/4096entries;2,000,000score calls,20,000,000explicit world slots and20,000,000combined calendar/terminal events. All10complete without recorded limits/failures. Actual report/control paths remain paid, unlike the artificially common controller clock. Command, commandACK, deliveryACK, descriptor/progress/payload/result bytes and worker cap details are retained individually in JSON.

## Separately requested action and stage equivalence check

After the initial raw findings were sealed, a further raw-only comparison checked complete validated action sequences, not just their means. Within EACH fixed stream, SEPARATE, MATURE_CALENDAR and predictor have **identical realized decisions and recorded job histories**:506committed invocations each in S1 and500each in S2, with no pending invocation in these six rows. There is no first action or job-stage divergence.

The action projection includes start, fresh-validation and application timestamps, both declared stages, proposed assignments/uplink selection and full validated actions. Canonical `jq -S -c` projection SHA256 (including its trailing newline) is `26f817ffad523add8161918671225925f0952e26b1c8a7195e27c4ddbf0265a5` on S1 and `2b9142e507ded3a63c8688d1188b6ee76b81bab25ea339880ecfb20de0a93c13` on S2, equal across all three families.

The complete40-job raw arrays also match byte-for-byte after canonical projection, including destination, upload/ready/CPU-start/CPU-complete/usable timestamps, work and flow:SHA256 `5728bbf88c2afa821ed745a693dbdbab183fb932fe874860fc6d81817f7360bf` on S1 and `fe5d972b68c076b9e4231f90fef5fc676a6e2f763834545f467183b6f409f7d7` on S2. A further projection of all report snapshots, full worker records, resource airtimes, created/serialized bytes, holding integral and end time is identical across the three families in each stream; hashes are retained in JSON. Actual planner timings/search counters differ and are not included in this physical-history equality.

Thus the equal means are accompanied by identical realized actions and job stages, not merely coincident aggregate objectives. The declared separate control suffices to reproduce this calendar's realized schedule on these two fixed streams; no incremental calendar scheduling benefit appears here. This is a workload/clock-specific sufficiency boundary, not proof that the algorithms coincide on other histories. The check uses raw comparisons only, with no replay or new target call. Its subsequent shell/jq/hash CPU is unmetered, not part of the one timed raw-statistics process and not zero.

## Mechanism evidence and sufficiency boundary

|Stream|Calendar multi-job frontiers / max|Calendar queued jobs / max wait ms|Calendar report snapshots with multiple worker jobs|Calendar assignment changes from actual|
|---|---|---|---|---|
|1|219/6|2/40|0|4|
|2|205/4|0/0|0|12|

The frozen mature calendar scores summed projected remaining completions of all known unfinished jobs over four quadrature branches. Its multi-job known frontiers establish exposure to other unfinished jobs. S1 job22 is edge-ready at322ms and starts at362ms (40ms wait); local job29 is ready at2997ms and starts at3003ms (6ms wait). S2 has no positive ready→CPU-start job wait. Neither stream has a report snapshot simultaneously identifying multiple application jobs on one worker. Readiness waiting can reflect reports, cap or host availability as well as another application; these endpoints do not identify its cause. This supports implemented externality consideration and limited waiting evidence, not a per-action realized marginal cross-job causal externality or globally optimal schedule. Clock-mode differences also change assignments/histories and forecast timing law; gains cannot be attributed by simply subtracting planning wall from recorded flow.

**Exact per-slot causal replay remains absent:** all10structural `trace` arrays are empty under frozen `record_trace=False`. Per-job endpoints and selected report/decision summaries cannot identify every causal delivery/wait or a complete alternative-action trace. Thus the full traced cross-job causal mechanism requirement is not established by the arithmetic numeric comparison alone. Shared forecast limitations remain four correlated atoms, stationary mean hosts, known-frontier-only report reconstruction, finite explicit horizon and fluid terminal approximation; none of these controllers is a causal exact bound or calibrated posterior.

The five controllers are existing mature/cheap references, not newly admitted distinct methods. SEPARATE and predictor suffice to realize calendar's recorded schedule on both fixed streams; this panel exposes no incremental joint-calendar scheduling benefit. Cheap AVG_QUEUE_EFT is already within the1ms floor on S1 but has a12.4ms gap on S2. The actual-clock advantage of cheap controls remains the practical finding. None of these observations rescues the actual-clock principal/safeguard failures, proves operational5ms planning, establishes a novel method or infers environmental CPU×radio interaction.

## Scope, reserve and analysis resources

The independent stochastic unit remains the original exogenous stream,n=2. Five policies,two clocks,and40correlated jobs are paired treatments/descriptive jobs,not10/20/40independent replications. No significance/confidence bounds or population/deployment-frequency claim is made. No fit, extra seeds, parameter repair, new clock, replay or confirmation is authorized or performed.

RAW READY budget:177/200charged,23remain=7nonreserve+16reserve. All26V5newunits are accounted by Director. Reserve16 remains held; no state/ledger/source/raw edit or additional launch approval is made. GO-CONFIRM/SCALE/FULL-EVAL/SUBMISSION does not follow from this panel.

RAW-FIRST independent analyst; no new peer/author/Director interpretations read before raw findings; no hidden/sealed/confirmation payload read. Only the two assigned new structural files written; old practical reports remain frozen.
Exactly one stdlib raw-analysis process; no project source import/compile, generator/model/controller execution, replay, train/fit, additional seeds, target/remote/publication or state/source/raw edits.

Measured raw-statistics CPU0.310245s(user0.240454,system0.069791),wall0.419109s,lifetime peak RSS85114880bytes. Starts after stdlib imports and ends before JSON serialization/writes. Earlier/later shell/jq/text/tool/provider inspections and output writes are unmetered,not zero. This actual analysis CPU is separate from experiment CPU and the already charged practical analysis.
