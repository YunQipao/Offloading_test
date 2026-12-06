# V7 application benchmark author handoff — unexecuted proposal

2026-12-06. Author only, not approver. Wrote only `work/v7_application_workload_proposal.py`, `work/v7_application_panel_proposal.py`, and this handoff. No model/experiment/import test, target call, training, live-runner edit, sealed/confirmation read, or readiness/novelty decision. No performance outcomes from this application model have been seen. Existing S/L source/laws/results remain unchanged.

## Measured application contract

Read the actual `target/batch.json` and `target/result.json` under each `results/v7/raw/V7_MOBILENET_CPU_{SMOOTH,MIXED,NOISE}_1`, plus `V7_RGB_GRAY_BATCH_1/target/result.json`; also read AGENTS.md V7 tail, latest_measurements_value.md and application_parameter_evidence.md. These exact raw sources, not rounded review-table values, define demand:

|Mark|Input bytes|Output bytes|Reference warm process CPU ms|
|---|---:|---:|---:|
|smooth|13439|4000|944289362 / (50 × 1000000) = 18.88578724|
|mixed|123121|4000|1014840637 / (50 × 1000000) = 20.29681274|
|noise|232962|4000|1072433514 / (50 × 1000000) = 21.44867028|
|Gray|921600|307200|1181673758 / (1000 × 1000000) = 1.181673758|

Classification starts with existing encoded JPEG; pre-release generation/encoding is excluded. Warm resident model performs full decode/transform/forward/softmax/serialization. Output is full 1000 little-endian float32 softmax, 4000B, not top5. Gray begins with existing 640×480 raw RGB8 and returns full GRAY8. Routes share the same warm contract; cold model initialization is not selectively charged to local. The classifier's three measured input/work/output pairs have exact synthetic uniform 1/3 mark selection; Gray has one measured pair and is a negative control. Repeated operations establish batch means, not independent devices/environments or per-task CPU/P95 distributions. Synthetic image content is not a natural deployment distribution.

`estimated_work_ms == actual_work_ms` is an explicit deterministic per-mark reference-demand assumption; no sampled hidden demand distribution is invented. Exact batch totals/call counts remain in the law; JSON float decimal is the normative simulator value. The existing kernel rationalizes that decimal without integer truncation. Exact Fraction arithmetic is used for mean-load/release/envelope construction; float conversion is limited to declared numeric wire fields. The 1ms physics/10ms opportunity/fixed4+1ms control grid stays unchanged: Gray's short demand is deliberately sensitive to quantization and control, which must be reported rather than repaired after results.

## Prospective scaling and physical law

Unique version `v7-application-referencehost-pairedmarks-v1`, nested v7 and inherited v6 law hashes, explicit 20 users × 10 jobs and 3 edges. Referencehost multiplier1; local .25 and edge .625/1/1.5 are frozen synthetic multipliers of measured reference CPU work. They are not measured phone/edge speeds or GHz/cycle/IPC calibration. Cross-literature provenance: SITOff p12 supports nominal local2 abstraction; Hybrid TableI supplies edge5/8/12. Peak execution edge/local ratios are 2.5/4/6; with idealcap50/100 and host1, long-run nominal supply/local ratios are 1.25/2/3 before report CPU. Hybrid did not establish local2, and this is not a reproduction of one study. No phantom reference cycles field is introduced. All ratios are chosen before this model's policy-performance results.

Uniform hidden edge phase0..99, ideal Q/P50/100 and host1 remain explicit assumptions; a ceiling is not a real Linux service guarantee. Shared uplink airtime uses per-user nominal40/60Mbps, frozen Markov factors .2/.6/1, pi .2/.4/.4, persistence .8 and 20ms state steps; downlink100Mbps/fabric1Gbps remain inherited. The same exogenous radio/phase/release keyed primitives are used for all policies in a paired stream. No future seed, phase realization, radio sequence/recipe, or private workload enters public law or policy. Full private config is saved only as a lossless recipe, not mislabeled as eager arrays. Lazy proposal dependencies still require separate review/promotion/equivalence and recipe round-trip checks before execution.

Rho .2/.6/.9 is nominal per-user application load: interarrival = uniform reference-work mean / .25 / rho. It excludes extra telemetry CPU. Bounded ±5% keyed jitter and keyed uniform stagger preserve inherited ordering; finite realized load can differ. First cost and panel use rho .6. Per-user buffers use jobs_per_user × actual maximum input/output; shared buffers use total_jobs × those maxima. Classification output capacities use4000, Gray307200, never ceil(input/3). Horizon uses support-only arrival bounds, serialized slowest nominal CPU, worst supported radio, actual result reverse/downlink volume and quota/control headroom. It is a conservative planning envelope, not an arbitrary-policy drain theorem; intentional idling can censor. Long cap and lazy-cache/trace memory remain cost-review items.

## Public mature controls and proposed driver

Application feature adapter explicitly validates the new version, integer public dimensions200/20/10/3, regimes, rates and law hashes. It does not relabel the law as S/L or call V6FeatureBuilder.begin with its fixed20/40 assertion. Traditional scalar location rules are reused unchanged. Legacy clipped feature vectors are compatibility diagnostics only; no learning validity is claimed. Seven unique policies are ALL_LOCAL once, plus AVG_EFT/CPU_ONLY/SEPARATE each with M0_COMMON and M1_REMAINING_AIRTIME. Ordered full-batch binding is common to all. M0 already accounts for public queues and can actively idle; no naive-FIFO characterization. M1 is ordinary public remaining-input-airtime SRPT with the same report-derived radio estimate. SEPARATE remains an approximate phase-averaged arithmetic proxy, not hidden-phase inference.

All seven use the exact live `V7JointStepper` / `PublicPolicyGuard`, inherited invocation timing, `build_view` and `validate_action`. No raw config/seed/evaluator is given to actors. Same information, reservations, actions, control cost and whole-flow objective. The new target function is source only and has no entrypoint; it does not change a runner or grant approval. It supports one ALL_LOCAL cost target or one nominated mature panel policy; no train/CF/loops over specs. Existing runner still owns admission, immutable manifests, source/config/data hashes, ordinary reservations, fresh resource preflight, affinity/thread/rlimit enforcement, locking, timeouts and wait4/rusage/CPU/disk accounting. Probe failures and timeouts count; provider CPU is not assumed zero.

Before physical execution, the target saves the whole private config recipe and explicit target spec via a required durable append/fsync writer. Result preserves full physical trace, proposed/validated/committed actions, per-job flow, unfinished/censored evidence, worker/quantization/control costs and policy evidence/score trace. A closed workload checks sum(all required job flow/age) == holding integral; censored runs retain `mean_flow_ms=None` and their restricted lower bound, never terminal zero or completed-only averages. Upload counters distinguish eligible>=1 nonNone, single candidate==1, and true competing choices>=2; None is not a candidate. Inherited misleading `upload_nontrivial_heads` is removed from reported evidence. Committed selection transitions distinguish start/pause/switch/resume and are explicitly not positive payload events; evaluator-only actual upload deltas per10ms interval plus the full physics trace support retrospective adjudication without feeding private state to actors. Trace collection is included in whole process CPU and actor logging is inside timed invocation.

## Deferred gates and finite panel

1. Root freezes immutable source/config/raw-measurement/dependency hash manifests, obtains independent author-external static model/API/float/buffer/horizon/recipe reviews, and promotes only the accepted exact source. Current files are not MODEL-READY or BENCHMARK-READY certificates.
2. After exact cost/correctness authorization and fresh resources, charge TWO target-scale cost/correctness calls: one MobileNet ALL_LOCAL and one Gray ALL_LOCAL, 20×10, rho .6. Check full flow/censoring, peak memory, lazy radio prefix growth/recipe restoration and long drain. ALL_LOCAL cannot validate an exercised remote path; remote payload/pause/resume/complete result/censored correctness still needs existing fixture evidence plus any separately admitted exact application-facing correctness call. Do not disguise such an additional call inside a cost run or panel count.
3. Independent raw/source review must release the first diagnostic panel with target-scale runtime/memory limits. `prospective_first_panel` proposes exactly 2 apps × rho .6 × 2 paired fresh development streams × 7 unique policies =28 ordinary calls. Seeds are supplied/frozen by Root, never read from sealed confirmation. One seed/run ID/physical call, failures included. The two prerequisite cost calls are additional, not hidden in28.
4. No automatic84. Rho .2/.9 would add56 only after a separately preregistered conditional cost/discrimination gate; no parameter/mark-weight/speed/radio rescue following observed gains or ties. S/L is not run concurrently by this plan. Protect150 V7 ordinary confirmation units and remaining current ledger allocations. Nothing here opens learning, proposes a new learned candidate, grants GO, or claims TMC novelty.

If all seven tie ALL_LOCAL, retain the application-condition negative finding. Positive M1-vs-M0 differences concern these two mature control rules under matched permissions; neither outcome establishes broad algorithm originality, deployment frequency or training need. Future actual-clock, strong research comparators, mechanism admission and independent confirmation remain separate decisions.

## Verification performed

Text/source/raw JSON inspection only. No Python syntax/import/model test or experiment was executed. Successful Python invocations only edited proposal text as plain files; it imported only pathlib and did not import/evaluate authored source. All live simulator/baseline/workload/runner files remain untouched by this author. Independent review and authorized checks are still required.


## Promoted pending-review source — still unexecuted

Per Director's explicit follow-up instruction, promoted the application source and scalar baselines to the following live-path files for exact independent review. The original `work/` proposals remain unchanged historical drafts. Promotion is not approval or readiness and no authored source was imported/tested/executed. Live runner, ledger and Root state remain untouched by this author.

- `simulator/v7_application_workload.py`: same application law, uses `simulator.v7_lazy_radio`; no `work` import.
- `baselines/v7_policies.py`: all traditional logic copied unchanged from `work/v7_baselines_proposal.py`, introductory status text only revised. Its S/L feature guard remains S/L-only; the explicit application adapter in the driver supplies the new validated application feature builder.
- `scripts/v7_application_benchmark.py`: controlled positional `spec out` CLI, one physical episode only, formal simulator/baseline imports, actual generator dependency-byte hash validation and full source-input validation before model use. SOURCE_ONLY specs have `launch_authorized=false`; CLI refuses them. Later launch requires exact approved spec and all existing outer-runner gates. No automatic panel scheduling or84 expansion.
- `configs/v7/app_cost_MOBILENET.json` and `app_cost_GRAY.json`: seeds710101/710102, 20×10, rho.6, cost-only ALL_LOCAL/M0_COMMON, one ordinary/zeroCF/zero training. CPU180s/wall240s/memory1024MiB/one logicalCPU are protective maxima, not measured consumption. Launch/panel/training flags remain false.

The driver sums exact Fraction rewards from each `advance`, verifies `-sum(reward)*N == env.holding`, and retains all-flow and censored correctness. Durable output uses exclusive `mkdir`, exclusive `x` JSON records, flush+fsync and directory fsync; an existing output or record is never overwritten. Summary includes environment advances/steps, physical ticks, controller invocations, proposed/committed location heads, upload policy invocations, eligible/single/true-competition counts, physical commits and advances with no controller invocation. Full physical trace, public policy trace and evaluator-only payload intervals remain saved. Actual clock/CPU observations are descriptive accounting only in this FIXED4+1 stage; no actual-clock performance-cost claim.

Generator identity is canonical SHA256 of the actual path->SHA256 mapping for application_workload, lazy_radio, v5_kernel, v5_workload and v6_workload. The two configs also freeze driver, baselines, features, joint guard/API/fast/v6env and all four measurement identities (three MobileNet result+batch pairs and Gray result). The outer runner must lock this exact immutable manifest; measurement files are read only as identity bytes, never used to start app computation. Cost calls require fresh A/B source+config reviews and resource/runner release before launch; no new target has been run.

Promoted source/config SHA256 at handoff:

- `simulator/v7_application_workload.py`: `db597b2ed35d1774672dbf5c8991ce00aaca9fbb388dbdf5a6589f32b9bb451b`
- `baselines/v7_policies.py`: `255331acae977a890fba52ba2bb26a3d182337fb17575e113e5cd6559901d08f`
- `scripts/v7_application_benchmark.py`: `f078ab3c74f93b59339d49211096e7d276f1419263dea233eeffc59191a382a5`
- `configs/v7/app_cost_MOBILENET.json`: `266486e96aedfda6a47ede82c8bdadc8cc452ea42517ed0b16eb9c24ef75966c`
- `configs/v7/app_cost_GRAY.json`: `6633620ab721249e5f2d490c1aafec243289f9fba18fe6125b33f5c5d440fb2d`

Generator dependency identity: `dcd9f9f312627738b878b6ceaaec173741d38ce96358e37b9cc03848cf9906a8`. These hashes detect later changes; they do not replace independent review.
