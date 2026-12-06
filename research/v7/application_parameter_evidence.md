# V7 application/parameter evidence and prospective E2 envelopes

2026-12-06, independent Literature Agent. No experiment, model import, measurement, fixture execution, training or sealed-condition access. This is a concrete preregistration proposal for review, not an approved physical model, a result-selected workload, or a claim that CPU cycles transfer between architectures.

## Directly checked evidence

1. **SMDRL / Kexin Li et al., TMC2024, DOI10.1109/TMC.2024.3383041.** User-supplied extracted body `work/papers/Computation_Offloading_in_Resource-Constrained_Multi-Access_Edge_Computing.txt`, PDFp10/printed10674 §VI-A (text lines907–925) actually re-read, plus p4/10668 return-data assumption. Simulation:20devices/8edges; device capability0.5–3.5Gcycle/s; edge31.5–51.5Gcycle/s; input100–1000KB; work10–50cycles/bit; channel bandwidth4–20MHz. Return delay is neglected; **no exact output size is supplied by these passages**. [Author PDF](https://dsg.tuwien.ac.at/~sd/papers/Journal_paper_2024_SD_Computation.pdf). These are paper simulation settings, not measured mobile/edge speeds or quota tests. KB convention is not resolved by passage; proposed V7 below chooses decimal explicitly.
2. **Hybrid Online–Offline, Sohaib/Jeon/Yu.** Fresh partial-body retrieval [§V and TableI](https://arxiv.org/html/2402.11743v2): input8–12Mbit, work7–8Gcycles, edge5–12Gcycle/s,15servers,20MHz/server,10channels. The inspected table does not give a local-rate value: **do not attribute a guessed local2GHz to this paper**. These are simulation precedents. Output bytes not established. CPU capability is effective service-model cycles/s, not a guarantee about hardware clock or IPC.
3. **SITOff**, DOI10.1109/TMC.2024.3483951, supplied body PDFp12/printed1578 §VI-A lines1095–1155 re-read: default30devices, equal proportions1 and2GHz classes. This grounds a local2Gcycle/s nominal abstraction, not a measured instruction-throughput benchmark.
4. **PRAISE**, DOI10.1109/TMC.2024.3360978, supplied body PDFpp12–13, text1048–1098 re-read:50/96Gcycle/s user/edge, wireless1Gbps and wired10Gbps, intertask1–8Mbit and1–6Mcycle/subtask. This is a separate DAG simulation, not a transferable per-independent-job measured profile. Do not mix those tiny subtask cycles with Hybrid input as though one real application supplied both.

The existing V5 parameter ledger is inherited provenance only; the above relevant body passages were independently re-read. No licensed PDF is newly redistributed.

## Concrete family S: short generic compute jobs (SMDRL-driven synthetic)

Proposed future frozen E2 settings, not runtime-approved:

|Quantity|Value and attribution|
|---|---|
|Users / edges / jobs|20 users,3 edge workers,20 required jobs/user. Scale reduction from published20/8 and user V7 recommended scale; not a reproduction.|
|Local service|2Gcycle/s per user. Falls inside SMDRL range and corresponds to SITOff nominal thick class. One FCFS worker/device.|
|Edge peak capability|32/40/48Gcycle/s, within SMDRL31.5–51.5 envelope. One logical FCFS execution worker per edge; these are aggregate effective cycle rates, not literal single-core GHz.|
|Quota abstraction|Q/P=50/100ms on each edge; unchanged100ms period across all panels. This .5cap is an engineering tenant-share assumption, NOT from SMDRL or a Linux minimum-service guarantee. Ideal offered nominal rates16/20/24Gcycle/s exceed local2 by8/10/12, while host contention can reduce actual service.|
|Input marks|100000/550000/1000000 decimal bytes, probabilities1/4,1/2,1/4; center/endpoints from SMDRL envelope, discrete law is V7's declared synthesis.|
|Work marks|10/30/50cycles/bit with probabilities1/4,1/2,1/4, independent of input mark; expected task work=8×550000×30=132Mcycles. Exact task work=input_bits×selected_cycles_per_bit. No sampled cycles exposed to policy beyond declared public estimate unless separately contracted.|
|Result bytes|For generic synthetic compute only, choose ceil(input_bytes/3) integer bytes as a conservative non-negligible return-volume stress assumption. This is NOT SMDRL's measured/published output ratio and NOT proof this computation is RGB conversion. Include result transfer in every policy/oracle; no post-result tuning. If a named application is required, use the separately specified RGB contract below and measured CPU work, rather than labeling these generic cycles as an application measurement.|
|Network panel|Shared aggregate usable uplink100/300/600Mbit/s stable anchors, constant downlink600Mbit/s, fabric1Gbit/s; provisioned synthetic rates below PRAISE1Gbps precedent. They are **not** rates derived from SMDRL4–20MHz. All actors share each aggregate limit; do not give each user the full rate simultaneously. Dynamic matched-law radio should be frozen separately before outputs, including its mean/airtime definition.|

Expected no-queue local job service66ms. Define **nominal local offered load** rho=lambda_user×.066 (application work only; reporting CPU adds actual load). For rho .2/.6/.9, per-user mean interarrival times are330/110/73.333333ms, respectively. Independent per-user renewal streams (e.g. exponential intervals), fixed20jobs, must be generated from separate exogenous seeds; expected mean rate is a planning quantity, finite realizations need not match exactly. Do not force every device to be idle. Arrivals stop after its required jobs are released, then drain; tail censor handling remains mandatory.

Analytic planning check, not simulation: aggregate offered input is approximately267/800/1200Mbit/s at rho .2/.6/.9. Thus100Mbit/s is a deliberate communication-bound countercondition,600Mbit/s is less severe, and **not all traffic can offload at any load**. At rho .6, all-edge offered work24Gcycles/s versus nominal edge total60Gcycle/s would fit CPU but not necessarily wireless; all-local application load .6 is also feasible. A learned method cannot claim gain merely from removing ALL_LOCAL. Shared-upload selection and backpressure have actual competing costs here. If three rates exceed budget, retain100 and600, without seeing policy outcomes.

## Concrete family L: long generic compute jobs (Hybrid-driven synthetic)

A complementary, fully specified proposed E2 stress boundary prevents choosing only a model aligned with100ms quota effects:

- Same20users/3edges,20required jobs/user and local2Gcycle/s; edge peaks5/8/12Gcycle/s taken within Hybrid range. Q/P50/100ms gives nominal2.5/4/6Gcycle/s, so even the smallest edge exceeds a single local device before contention. This lower effective ratio is declared, not an accidental V6 inversion.
- Input8/10/12Mbit, work7/7.5/8Gcycles, same1/4,1/2,1/4 marginal probabilities; independent V7 discrete law. Result=ceil(input_bytes/3) integer bytes is again an explicit return-volume assumption, not a paper value. Computation is generic literature-driven workload, not named real image inference.
- Expected local service3.75s. rho .2/.6/.9 means per-user mean interarrival18.75/6.25/4.166667s. Aggregate input planning rates10.667/32/48Mbit/s. Stable aggregate uplink20/80Mbit/s, downlink100Mbit/s and fabric1Gbit/s are independent provisioned synthetic conditions; source TableI's20MHz is bandwidth, **not20Mbit/s throughput**.
- Edge nominal aggregate12.5Gcycle/s versus local40Gcycle/s makes scarce edge capacity consequential; no all-edge dominance is assumed.100ms temporal granularity is small relative to multi-second work, so this family can legitimately show little temporal-quota opportunity. Retain that negative boundary; do not shrink work later to make timing visible.

All resource ratios must be frozen before new baseline/teacher outcomes. These two families intentionally bracket communication/computation balance using published workload magnitudes. They are not distributions inferred from mobile deployment. Family S/L are not algorithm routes or extra learning configurations; nevertheless each physical run/seed remains independently ordinary-chargeable. Initial costs should decide whether both fit budget, not their apparent gains.

## Concrete named application and CPU-only measurement contract

If final MODEL-READY requires a named workload rather than generic E2 tasks, use **uncompressed RGB8→GRAY8 image preprocessing**. [OpenCV4.13 color conversion documentation](https://docs.opencv.org/4.13.0/de/d25/imgproc_color_conversions.html), RGB↔GRAY section actually read, specifies the transformation and COLOR_RGB2GRAY API. V7 selects640×480 pixels: exact payload input640×480×3=921600bytes; output640×480=307200bytes, excluding protocol headers. This byte calculation is deterministic, not a dataset statistic. Do not use JPEG compression without separately defining and measuring codec/quality effects.

Prospective one-host measurement (NOT executed here): fixed generated RGB8 fixture with content hash; isolate1CPU/1thread; preserve library/version/CPU model and flags; preallocate buffers, measure cold start separately; predetermined30transforms per process with individual wall/CPU durations and output shape/hash check. One independently launched measurement configuration/process is one ordinary unit; repeated transforms are intra-process measurements, recorded individually and not independent devices. Use3separately launched processes only if budget permits, each charged; no silent environment loops or package installation. Include load condition and peakRSS; don't claim30frames are30independent experimental seeds.

This provides actual host CPU work seconds and exact bytes only after execution. It **cannot** establish mobile versus edge speed ratio from one machine, and cannot measure cgroup effects if no delegated safe scope exists. Choose nominal local/edge scaling as explicit E2 assumptions informed by above literature; report host timing and model scaling separately. Do not assign132M/7.5Gcycles to grayscale as if measured. A scalar Python loop versus optimized OpenCV is not a fair mobile/edge hardware comparison.

## What can be frozen now / what remains review-dependent

Concrete S and L local/edge/input/work/load proposals can be frozen for literature-driven E2 after independent model/design review, without pretending a missing physical calibration or output measurement. The approximate one-third result ratio in generic families is a disclosed engineering assumption; the RGB contract offers a verifiable alternative if needed. CPU quota only constrains maxima, all control/feedback/upload/queue/execution/result costs stay included. Host contention law, public reports, clock, buffering, finite horizon and dynamic radio matched-mean definition still need a single consistent model freeze. No proposal here grants readiness or authorizes execution.
