# Independent Reviewer A3 — primary raw-first Phase 1

Status: **PHASE1_COMPLETE**. Scope: source/model/public rights/cost clock and the actual 28-run rho=.6 application panel. No method-admission or method-value decision is made in this phase.

## Independence and access order

This fresh reviewer first read the project AGENTS.md (including the authoritative V7 tail), then the six assigned source files, the application panel manifest, and manifest-selected raw records. I have not read `research/v7/methods_first_round/`, any `method_admission*.md`, `application_panel_analysis.md`, other agents' analyses/reviews, or any sealed/reserved confirmation payload. No method proposal has been read. No primary literature was needed to establish these code/raw facts; no novelty/full-text claim is made.

Assigned sources read in full: `simulator/v7_application_workload.py`, `simulator/v7_public_api.py`, `simulator/v7_joint_env.py`, `simulator/v6_env.py`, `baselines/v7_policies.py`, and `scripts/v7_application_benchmark.py`. Additional explicit source inspection: full `simulator/v7_fast.py` and `baselines/v6_policies.py`; relevant observation, validation, commit, invocation and CPU-service sections of `simulator/v5_kernel.py`, and common-radio sections of `baselines/v5_simple_controls.py`. I also inspected narrow Git history/diffs for the benchmark file to reconcile its run-time hash. No broad research-directory reads occurred.

For every one of the 28 IDs in `configs/v7/application_panel_manifest.json`, I parsed `receipt.json` and `target/{target_spec,result,full_result,physical_config_recipe}.json`; one target source manifest was additionally inspected. Full-result JSON was parsed for per-job, decision, policy-trace, payload-window and transition checks; this is not a claim to have manually inspected every physical trace line. All computations were read-only Python standard-library JSON/arithmetic/hash operations. No project simulator, model, target or policy imports/execution, no new target runs, no training, no source/raw/budget modification. Only this report is written. Native-context/file ownership is procedural independence, not OS isolation. Parent-provided whole-phase counters and running extension status were not independently audited here; the 28 rows below are the sole empirical panel examined.

## Model and application assumptions checked

The instrument is an application-grounded **synthetic E2 workload**, not phone measurements or real Linux quota service. It fixes 20 users, 10 jobs/user, three edges, integer 1 ms physical ticks and 10 ms control opportunities. Every panel recipe has rho=.6, ideal-bucket service, variable synthetic radio, and FIXED_5MS control. Nominal rho is based on each user's reference local mean service/interarrival ratio; it is not an aggregate edge utilization measurement.

One work unit is a warm process-CPU millisecond measured on one reference host. MOBILENET uses paired input/work marks: 13,439/123,121/232,962 input bytes, 18.88578724/20.29681274/21.44867028 work ms, and 4,000 result bytes. The 1/3 mark probabilities are synthetic, not observed deployment frequencies. GRAY uses 921,600 input bytes, 1.181673758 work ms and 307,200 result bytes. The source retains batch-total/call provenance, but this review did not reopen calibration measurement runs or licensed papers. MOBILENET begins from already encoded JPEG and excludes pre-release encoding; its warm resident full output differs from a top-k label task. GRAY starts from raw RGB8.

Local speed .25 and edge speeds .625/1/1.5 are synthetic reference-host multipliers. Edge Q/P=50/100 is an ideal cap with cold full buckets and hidden phase; host availability is fixed at one. No GHz/IPC conversion or measured device speed is warranted. Synthetic uplink scales alternate 5,000/7,500 B/ms with persistent keyed Markov factors .2/.6/1; result and control traffic remain paid. Estimated and actual application work are equal in these recipes, so this panel does not test execution-demand prediction error. Buffers scale to the finite workload maxima rather than creating meaningful admission pressure. The cap is a support-based planning envelope; it is not a guarantee against arbitrary-policy censoring.

## Public information and action rights checked

The kernel constructs a detached delivered observation; V7's public guard builds legality before policy invocation can mutate that observation. The API positively lists descriptor, command, gateway status, progress, report, reservation and queue fields. It rejects sampled seed, phase, bucket, actual work, hidden radio/host series and evaluator/reward keys. The actor's original public law contains more declared constants than the narrower V7 action view; declared support/prior/constants must not be confused with realized future samples. Public stale report/progress facts are permitted; public masks do not assert current private feasibility.

All four location families and both upload choices share destination and upload/pause authority. Binding is a public oldest-release/id ordered subset with sequential reservation-capacity validation. A location is chosen once; no CPU migration/reordering action is exposed. New offloads cannot upload in the same batch: delivered command ACK is required. Upload choices include pause and publicly ACKed incomplete jobs; pause preserves bytes. Paid late validation can remove a stale choice. The inherited fixed physical commit changes bindings and selected upload only after the control delay.

M0_COMMON is the inherited scalar shared-path radio rule with an idle comparison, **not FIFO**. M1_REMAINING_AIRTIME chooses the minimum publicly estimated remaining-input airtime with release/id tie breaks; it is an ordinary causal SRPT-like comparator. SEPARATE averages approximate periodic-cap service across public phase hypotheses; it is not a true phase posterior or exact optimizer. CPU_ONLY changes location scoring while physical network/control/results remain paid. The application adapter explicitly validates its own 20x10 application law; it does not relabel an old S/L law. Legacy V6 compatibility vectors do not establish V7 learning normalization/readiness.

## Raw-run consistency and provenance check

The manifest is exactly 2 applications x 2 paired development seeds (710201, 710202) x 7 unique controls, with confirmation=false, 28 ordinary, zero CF and zero training. All 28 receipts say SUCCEEDED, exit 0, no timeout, no postprocess error. All target results say COMPLETE with 200 usable jobs, no unfinished jobs, one physical episode, no CF branch or training. For all 28, the sum of 200 recorded flows equals holding; mean flow equals holding/200; and the exact reward fraction times -200 equals holding. Each run has 200 committed location heads. Decision counts agree with controller invocations and public policy-trace lengths.

Within each app/seed group the entire serialized physical recipe is identical across the seven controls (one recipe digest per group). All 28 receipts have source aggregate hash `9bef0ae7e26b00b71c8eccda2a384de2c3f04e46660345fc5d38f982bd88ef89`. Five of the six named current source files match their receipt source hashes exactly. The benchmark file requires a transparent reconciliation: run-time hash `98995b068e1a75c4f8fe71542e832c076b5127e5121ca3fc1014a52f0fbe596c` differs from current `cfb212e4144693bf00fb8374314714e37334e261900159756959d867e576ac4b`. Replacing only current rho acceptance `.2/.6/.9` and its error message with the earlier rho=.6-only check reproduces the recorded run-time hash exactly. Thus the observed delta is an admission-range change, not evidence that this rho=.6 panel used modified physics/scoring. This was reconstruction in memory, not a source edit. I did not independently rehash every receipt dependency or certify the full runner/resource-enforcement chain.

## Actual results check

Mean all-job usable flow in milliseconds, transcribed from and checked against raw holding/200. Columns are the four application/seed pairs; each cell represents one actual run. M0/M1 abbreviate the upload rules above.

| Control | MOBILENET 710201 | MOBILENET 710202 | GRAY 710201 | GRAY 710202 |
|---|---:|---:|---:|---:|
| ALL_LOCAL M0 | 93.990 | 94.795 | 19.415 | 19.630 |
| AVG_EFT M0 | 84.480 | 88.465 | 19.415 | 19.630 |
| AVG_EFT M1 | 85.335 | 88.980 | 19.415 | 19.630 |
| CPU_ONLY M0 | 125.240 | 125.945 | 182.665 | 206.160 |
| CPU_ONLY M1 | 124.195 | 126.650 | 173.450 | 216.720 |
| SEPARATE M0 | 89.890 | 92.270 | 19.415 | 19.630 |
| SEPARATE M1 | 88.735 | 92.060 | 19.415 | 19.630 |

AVG_EFT M0 is the smallest observed mean in both MOBILENET development groups. In GRAY, AVG_EFT and SEPARATE choose all 200 jobs local and exactly match ALL_LOCAL; CPU_ONLY offloads 16 jobs per run and performs much worse. These are observed development comparisons, not confirmation, statistical generalization, ex-post causal-oracle performance or evidence of a universally optimal policy. M1 helps some family/seed combinations and hurts others; it does not uniformly dominate M0. Closed-loop location assignments can change when the upload rule changes, despite identical exogenous recipes.

All-local has no eligible upload competition. MOBILENET nonlocal controls have 59–168 decisions with at least two non-None upload candidates; GRAY CPU_ONLY has 345–454, whereas GRAY AVG_EFT/SEPARATE have none. These are public mask competition counts, not positive service or forced causal benefit. For each run, summing actual positive payload-window deltas equals the total input size of its offloaded jobs. MOBILENET has 1–7 jobs/run with positive payload windows separated by a gap while prior accumulated input is incomplete (nonlocal controls); this confirms interrupted/resumed physical payload at 10 ms aggregate resolution. It does not by itself identify whether an interruption was a selected pause, a switch, or another physical traffic constraint. Committed selection transitions and per-job payload windows must remain distinct; no policy-value conclusion is inferred just from their counts.

## Cost clock and objective check

The physical objective is the integral of every required released-live job until usable result, divided by all 200 jobs. It includes command/ACK/report/input/return traffic and unfinished holding, rather than completed-only latency. Reward/info remain evaluator/trainer-only. All runs complete here, so the recorded restricted lower bound equals the completed mean; the source preserves CENSORED with mean_flow=None for a different incomplete run.

Across this panel there are 3,972 decision records, of which 3,960 commit. Every committed decision has exactly 4 ms first-stage plus 1 ms late-stage nominal delay. Twelve final invocations remain uncommitted when the workload becomes complete; nine have only the initial 4 ms scheduled stage and three finish late preparation but terminate at the 5 ms boundary before commit. The inherited boundary-first termination behavior explains this; they are not missing completed jobs or zero-cost invocations.

Actual recorded combined decision wall time ranges 1.419830–60.359540 ms, median 18.5174815 ms; 3,790/3,972 records exceed 5 ms. Total recorded decision wall is 64.522012116 s and recorded decision CPU 64.372092698 s. Eighteen decision CPU records and 3,923 late-stage CPU readings are zero; these must not be interpreted as zero work. Late wall is positive and runner child CPU is separately measured; this review makes no unsupported clock-resolution calibration claim. The maximum first-stage wall is 60.328776 ms and late-validation wall .179296 ms. Nominal 4+1 does not reproduce measured delay, so the table establishes only common fixed-clock performance. Measured overhead depends on episode duration and the paid guard/features/logging work, including for ALL_LOCAL; no actual-clock ranking was executed.

Receipt totals: measured target CPU 223.811928 s, runner CPU 1.256176414 s, wall 228.488473445 s; maximum receipt RSS 145,727,488 bytes. These are panel-only measured costs, not whole-phase accounting or evidence of zero unmetered reviewer/provider CPU. No new target budget is charged by this read-only inspection.

## Phase boundary

Facts above support a narrow raw/model understanding: two synthetic application marks/settings, two development seeds each, rho=.6, ideal CPU bucket, fixed nominal control clock, mature causal comparators and complete all-job outcomes. They do not establish real Linux quota guarantees, phone representativeness, deployment frequency, learned-method readiness, attainability of a physical lower bound, or novel method value. Prior frozen negative findings are not reopened or overwritten.

The separately authorized Phase 2 must read the four sealed method proposals and their novelty sources only after this primary report is complete, then judge bounded-exploration value against these facts. No proposal-specific admission/approval or new execution is authorized by this report.

**PHASE1_COMPLETE**
