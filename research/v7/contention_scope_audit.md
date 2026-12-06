# Frozen V7 workload contention scope audit
Read-only diagnostic of the existing mature84 development panel. This is not a new physical experiment, a general novelty verdict, or authorization to change the frozen model. D240 logical training is unaffected. No simulator, model, policy, fit, forward or project module was imported; no target, training, counterfactual or sealed-payload call occurred. Only the two assigned audit artifacts were written.

## Finding and validity scope
MobileNet ALL_LOCAL stays near94–95ms because increasing nominal load mainly reduces an already regular per-device arrival interval toward a narrow CPU demand, while creating little actual local CPU backlog. Each of20 devices owns its own continuous local worker. There is no shared local CPU queue across devices and no periodic local quota. At rho.2 and.6 both worlds have exactly zero enqueue-to-dequeue wait for all200 jobs. At rho.9 mean wait is only0.605/0.545ms (max8ms). This is a real limitation of the frozen finite workload as a stress test of local queue variability, not evidence that load has no effect generally.

The model still exercises shared network contention and some capped edge contention under the matched MobileNet AVG_EFT/SEPARATE controls. Gray exposes command-batched local enqueue contention but these strong controls choose all-local, hence it does not exercise joint placement/upload competition in those records. These are application- and policy-specific validity boundaries to retain in the final interpretation, including any final negative result. No post-hoc redesign, new V8, arrival-law replacement, speed change or automatic additional experiment is recommended or authorized here.

## Source, lifecycle and accounting checks
Read AGENTS.md, MODEL_V7.md, WORKLOAD_CALIBRATION.md, simulator/v7_application_workload.py, lifecycle portions of simulator/v5_kernel.py and checked v7_fast.py for CPU lifecycle overrides (none). Read the existing results/v7/processed/application_load_summary.json combined84 table, then full_result.json, physical_config_recipe.json and source_manifest.json for all12 ALL_LOCAL records and every matched M0_COMMON AVG_EFT/SEPARATE record (24more;36total). This fixed selection covers both apps × three rhos × two worlds without favorable-case selection. M1 records were not needed for this limited contention check. Every selected record is COMPLETE with200jobs, and raw per-job mean flow equals the processed J. The three inspected physical-source hashes match all36 recorded manifests and current files. The JSON audit records source and raw hashes.

Kernel command delivery sets local_ready and enqueues the local app (v5_kernel.py:224–230); delivered edge input sets edge_ready and enqueues the edge app (:239–243). CPU dequeue sets cpu_start (:314–325), and completion sets cpu_complete (:189–201). Thus **queue wait = cpu_start − local_ready/edge_ready** is supported. This excludes descriptor/command/input delay before ready and result-return delay after CPU completion. cpu_start is dequeue, not a guarantee of positive service on a capped edge; **CPU residence = cpu_complete − cpu_start** can include cap stalls. Local completion immediately makes the result usable, so local post-CPU result wait is zero. Report tasks share FCFS queues; their wait is not relabeled as command delay.

Source law: local peak=continuous0.25 reference-work/ms at host1. Edges peak0.625/1/1.5, each with ideal50ms/100ms caps and hidden phase. Peak edge/local ratios are2.5/4/6; ideal cap-average ceilings relative to local are1.25/2/3 before reports, quantization and idle opportunities. These are synthetic reference-host multipliers, neither measured phone/edge rates nor guaranteed Linux service windows. CPU reports consume their own worker time; local service is never described as periodic.

The measured stdlib JSON/arithmetic pass used 1.624385 processCPU seconds and 1.681448 wall seconds. This measures only that pass; earlier inspections, report generation and tool/model/provider CPU are not fully metered and are not zero. There were zero new model executions or budgeted physical evaluations.

## Actual per-device arrival and service variation
The source uses r[u,k]=floor(stagger[u]+k×meanIA+jitter[u,k]), stagger uniform over one meanIA and bounded jitter±5%meanIA; meanIA=E[work]/0.25/rho (v7_application_workload.py:57–74). Successive intervals therefore differ by two small bounded jitters plus rounding. Nominalrho is an offered mean-load parameter; it is not arrival CV, measured utilization or a stationarity guarantee. Cold queues,10jobs/device, phase-dependent caps and full finite drain are retained. A finite panel cannot establish long-run stationary stability.

MobileNet warm service marks locally are75.54314896,81.18725096,85.79468112ms, with equal synthetic mark probability. Across these two finite worlds, actual mean demand is80.2502/81.0057ms and population CV0.0541/0.0527; those keyed marks are reused across all rhos. Input sizes13,439/123,121/232,962B vary much more: finite mean111,104.475/127,017.905B and CV0.8312/0.7198. This byte variation can create network opportunity even when local CPU demand varies little. Gray has one4.726695032ms local demand mark (CV0),921,600B input and307,200B result. Its occupied app residence rounds to5ms on the1ms physical grid.

Each row below contains180 within-device interarrival intervals and200 service demands. CV uses finite population SD/mean as description only. These are two paired worlds/cell, not200independent experimental replicates, and the same keyed worlds are reused across rho. Per-device9-interval means/CVs are stored in JSON; pooled CV is not substituted for independent-world uncertainty.

|App|rho|World|Mean IAT ms|IAT min–max ms|IAT CV|Mean local demand ms|Demand CV|Demand/IAT|
|---|---:|---:|---:|---|---:|---:|---:|---:|
|GRAY|0.2|710201|23.672|21–26|0.0424|4.727|0.0000|0.1997|
|GRAY|0.2|710202|23.628|21–26|0.0474|4.727|0.0000|0.2000|
|GRAY|0.6|710201|7.872|7–9|0.0643|4.727|0.0000|0.6004|
|GRAY|0.6|710202|7.894|7–9|0.0647|4.727|0.0000|0.5987|
|GRAY|0.9|710201|5.261|4–6|0.0859|4.727|0.0000|0.8984|
|GRAY|0.9|710202|5.250|4–6|0.0917|4.727|0.0000|0.9003|
|MOBILENET|0.2|710201|404.761|366–442|0.0374|80.250|0.0541|0.1983|
|MOBILENET|0.2|710202|404.044|366–439|0.0421|81.006|0.0527|0.2005|
|MOBILENET|0.6|710201|134.906|122–147|0.0373|80.250|0.0541|0.5949|
|MOBILENET|0.6|710202|134.689|122–147|0.0421|81.006|0.0527|0.6014|
|MOBILENET|0.9|710201|89.950|81–98|0.0372|80.250|0.0541|0.8922|
|MOBILENET|0.9|710202|89.783|81–98|0.0426|81.006|0.0527|0.9022|

At rho.9 MobileNet only4/7of180 adjacent pairs have the prior ideal CPU demand larger than the next release gap (minimum gap minus prior service−2.795/−1.795ms). At rho.2/.6 no such pair exists. At rho.9 per-device mean demand/mean IAT ranges0.8696–0.9174 and0.8676–0.9271; these means do not measure queue tails or stability. In contrast, Gray interval rounding and10ms control batches create local-ready bunching even where the underlying4.727ms ideal service remains shorter than most release gaps.

## ALL_LOCAL CPU waiting and actual overlap: all12 records
Release overlap counts adjacent next releases before the prior usable result; ready overlap counts adjacent next local_ready before the prior CPU completion, both out of180pairs. Positive wait counts all200jobs and can include a first job queued behind a report. Release overlap is not CPU queueing: it includes descriptor/command waiting. Pre-ready means release-to-local_ready; residence means dequeue-to-complete.

|App|rho|World|J ms|Pre-ready mean ms|CPU residence ms|Queue mean/max ms|Jobs waiting /200|Release overlap /180|Ready overlap /180|
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|
|GRAY|0.2|710201|18.575|13.575|5.000|0.000/0|0|2|0|
|GRAY|0.2|710202|18.530|13.530|5.000|0.000/0|0|2|0|
|GRAY|0.6|710201|19.415|13.405|5.000|1.010/5|42|180|40|
|GRAY|0.6|710202|19.630|13.605|5.000|1.025/5|45|180|40|
|GRAY|0.9|710201|20.860|13.435|5.000|2.425/6|114|180|95|
|GRAY|0.9|710202|20.935|13.490|5.000|2.445/6|116|180|97|
|MOBILENET|0.2|710201|94.055|13.325|80.730|0.000/0|0|0|0|
|MOBILENET|0.2|710202|95.145|13.665|81.480|0.000/0|0|0|0|
|MOBILENET|0.6|710201|93.990|13.260|80.730|0.000/0|0|0|0|
|MOBILENET|0.6|710202|94.795|13.315|81.480|0.000/0|0|0|0|
|MOBILENET|0.9|710201|95.365|14.030|80.730|0.605/8|25|145|23|
|MOBILENET|0.9|710202|95.285|13.260|81.480|0.545/8|24|145|18|

All rows exactly decompose J into pre-ready + enqueue-to-dequeue wait + CPU residence, with zero post-CPU delay. For MobileNet rho.9,145/180pairs release before prior usable, but only23/18pairs reach local CPU-ready before the prior CPU completes. Hence a high number of simultaneous outstanding jobs would overstate local CPU contention. The observed CPU queue adds only0.605/0.545ms despite increased nominal duty.

Report-slot coincidence is explicitly measured from raw cpu_slot trace within each local job wait interval, counted in task-ms rather than independent slots. MobileNet rho.9 has40/42 such task-ms out of121/109 total queue task-ms. Gray rho.6 has2/5 out of202/205, and rho.9 has34/36 out of485/489; all low-load cases are zero. These counts show the actual report contribution during waits without attributing all waiting to reports or estimating an unrun report-free counterfactual. Gray has real but bounded queueing; near-identical AVG_EFT/SEPARATE J there follows identical all-local placement.

## Matched network and edge contention check
Below are **all12 MobileNet M0** AVG_EFT/SEPARATE records, matched to the six local worlds above. Edge queue mean/max is only over edge-routed jobs. Uplink airtime/end is a finite-episode shared-resource occupancy ratio, including control/report traffic and idle/stagger/drain windows; it is neither steady utilization nor an overload proof. Public competition counts controller invocations with publicly competing candidates under the preexisting audit definition; positive-payload witnesses are conservative recorded witnesses, not independent trials.

|rho|World|Family|J ms|Edge jobs /200|Edge queue mean/max ms|Uplink airtime/end|Public competition|Positive-payload witnesses|Edge app cap-stall slots|
|---:|---:|---|---:|---:|---|---:|---:|---:|---:|
|0.2|710201|AVG_EFT|77.275|96|0.177/6|0.197|36|7|9|
|0.2|710201|SEPARATE|80.480|113|0.407/10|0.474|74|21|12|
|0.2|710202|AVG_EFT|81.870|88|0.273/11|0.290|39|13|0|
|0.2|710202|SEPARATE|85.510|93|0.204/6|0.472|66|29|5|
|0.6|710201|AVG_EFT|84.480|72|0.722/8|0.374|60|19|32|
|0.6|710201|SEPARATE|89.890|75|2.307/39|0.484|96|40|157|
|0.6|710202|AVG_EFT|88.465|66|0.318/6|0.489|69|23|69|
|0.6|710202|SEPARATE|92.270|67|2.612/41|0.547|82|29|152|
|0.9|710201|AVG_EFT|96.495|54|5.204/47|0.587|90|53|177|
|0.9|710201|SEPARATE|97.720|52|4.038/26|0.574|83|41|207|
|0.9|710202|AVG_EFT|96.840|45|3.356/29|0.607|85|51|87|
|0.9|710202|SEPARATE|99.020|44|4.841/43|0.585|82|42|130|

MobileNet shared-uplink occupancy is0.197–0.607 for AVG_EFT and0.472–0.585 for SEPARATE, with competing uploads already witnessed at every load. Edge queues grow from mean0.177–0.273ms at rho.2 for AVG_EFT to3.356–5.204ms at rho.9 (max29–47ms). SEPARATE also reaches4.038–4.841ms mean edge wait at rho.9. App-occupied slots with no positive CPU service document actual ideal-cap stalls, separately from queue wait; total worker throttle additionally includes reports (e.g. rho.9/world710201/AVG_EFT177app slots versus220total worker throttle-ms). These do not establish edge saturation, and the audit does not infer exact network waiting from first/last payload endpoints: admission/control, serialization and pause intervals have different definitions.

All12 matched Gray M0 AVG_EFT/SEPARATE records are included in the JSON and inspected: every one routes0/200jobs to edge, has zero public payload competition and zero positive-payload competition witnesses, and exactly matches its ALL_LOCAL J/queue values. Its uplink airtime/end is0.073–0.196 from protocol/report traffic. Thus the frozen strong-baseline Gray cells do not demonstrate a joint offloading contention opportunity. MobileNet demonstrates some such competition but only modest local-queue variability; that distinction bounds the workload claims without changing any frozen experiment.

## Interpretation for the frozen final evidence
The supported claim is a finite, synthetic, application-grounded comparison under regular staggered arrivals, narrow warm CPU marks, independent continuous local workers, shared paid communication and capped synthetic edges. It does not support a general bursty/mobile arrival claim, heavy-tailed service claim, stationary near-saturation claim, measured-device guarantee, broad joint-benefit claim across both apps, or a universal judgment on learning/novelty. Keep these limits alongside the ongoing frozen-model D240 outcome and preserve negative findings. No model change, train cancellation, extra physical experiment or new phase follows from this audit.
