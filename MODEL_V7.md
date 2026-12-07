<!-- V7-FINITE-EVIDENCE-SUMMARY -->
# V7 已执行证据更新（最终独立审查已签结）

已完成限定E2模型审查和实际运行：20用户×10任务、3边缘节点、两种CPU任务及三档名义负载。不是Linux真实quota服务校准或真实移动部署。M1共用位置与合法可暂停上传动作，M2未开放。完整200任务最优未解。下文早期pending为历史，实际范围以TRAINING_BUDGET_V7.json gates和独立报告为准。

以下为保留的历史提案、协议及证据。

---

# V7 shared model — independent proposed contract (not frozen)

Status: scoped E2 MODEL-READY granted by independent A/B for S20×10/L3×2; application-grounded extension is pending review. BENCHMARK-READY/LEARNING-READY remain pending. Earlier draft gaps below are preserved with explicit current corrections. Old M0/source/results remain immutable. New code must be V7-specific. No algorithm or training may adopt this draft silently.

## Objective and lifecycle

Minimize mean all-required-job flow time `J=sum_i(C_i-r_i)/N`, from release to usable returned result. Descriptor, binding command, receipt ACK, input serialization and propagation, queueing, CPU execution, reports/feedback and output return are paid. Report unsatisfied/censored jobs explicitly; no success-only mean. Fixed FCFS CPU discipline and one executor per local/edge worker initially; no M2 controls. All-local remains legal.

## M0 and M1

M0 is the exact V6 location-only controller plus its common fixed upload rule. M1 controls location AND the active payload among currently acknowledged, legitimately available inputs. Retain already delivered progress on pause/resume. No future task or not-yet-generated input may upload. No CPU priority/active idle/placement migration powers are implied. A location binding is irreversible after its documented command commitment; it reserves buffers consistently. Real control changes must traverse the same paid protocol as baseline controls.

The inherited kernel already has `_eligible`, `active_payload`, partial upload and progress feedback; M1 can expose these pre-existing physical actions to ALL baselines and candidates. However this is not yet a verified new interface: command timing, stale eligibility, same-tick completion and pause/resume behavior need targeted tests. M1 gain over M0 is action-permission value, not candidate originality. No decision-depth or old-calendar rescue is authorized.

## CPU semantics

The inherited `_serve_cpu` consumes `min(host availability, remaining ideal bucket)` and resets bucket at hidden phases. It is a useful stylized single-worker cap, not faithful CFS. Kernel slices, residuals, ancestor throttling and contention can alter time structure. For the first executable model choose ONE explicit abstraction prospectively: cap plus latent host availability under a known law, or measured trace replay with no future policy access. Until real calibration, state the former as E2 platform-inspired synthetic. Do not claim a guaranteed initial Q-ms compute window in each period.

Quota/period configuration, measured cumulative own counters and report age may be public if the application contract provides them; exact remaining bucket/host phase/current hidden service and future radio are evaluator-only. Cumulative counters cannot determine instantaneous budget exactly. Per-worker telemetry needs paid generation/delivery; public CPU_start is FCFS dequeue, not proof of positive CPU service.

## Public API and action contract

Public Observation: current controller time; descriptors already delivered; acknowledged bindings; delivered byte progress with service/report timestamps; actual controller-owned reservations; last delivered CPU statistics and age; public configuration and distribution laws; legal past observations. Never evaluator seeds, unreleased tasks, true remaining work, hidden phase/budget, undelivered completion or future sample paths. History rights are common to all methods, even if different methods summarize differently.

Action API: ordered subset (possibly empty) location choices for delivered unbound jobs, updated virtual reservations, plus zero/one eligible upload target or explicit idle. Mask distinguishes current observed feasibility and late physical revalidation; it cannot encode hidden state as an extra information channel. If the controller law permits holding an upload choice until next decision, all methods have that ability. Log location decisions, upload decisions, actual change/resume, no-op transitions separately.

FIXED_CLOCK: same frozen observation/feasibility/control timing for training and structural evaluation; physics progresses during control delay with old action. ACTUAL_CLOCK: timer includes public feature/snapshot, actor-only inference or optimization, schema/legality and shared control; no train-only critic or optimizer. Cold load measured separately. Returning an action after the fact and subtracting measured CPU from a completed simulation is invalid.

## Required pre-freeze tests

Preserve task/data/work/airtime/buffer invariants, causal order and all-job reward integral. Add public hidden-field invariance, stale mask/command tests, actual start versus dequeue, cap-zero and pause/resume progression, same-policy old/new API equality, clone/replay with keyed exogenous draws, save/load action equality and fixed-clock train/eval identity. Counterfactual branches consume budget each, use same external stream and frozen continuation; labels are continuation-policy values, not global optimum. Reference tests must distinguish omniscient and same-information causal policies.

## Evidence gaps and stage recommendation

Specific M1 optimization space remains unverified; exposing more actions does not establish gain. CPU/application calibration remains incomplete; local safe Linux execution is unavailable in this read-only inspection. These do not prove the question has no value. Recommend a bounded model/benchmark preparation gate with explicit limitations, not formal learning or MODEL-READY self-approval. Director and independent A/B reviewers decide whether an explicitly E2 model is adequate and what exact correctness/headroom runs may be released.


## Concrete E2 candidate envelope after independent parameter review
Actual code simulator/v7_workload.py, source evidence research/v7/application_parameter_evidence.md. Two paper-driven SYNTHETIC families; not hardware calibrated. S: 24/132/240 referenceCPUms (10^6 modeled cycles/ms), input100k/550k/1M bytes, local2,edges32/40/48 effectiveGcycles/s. L:7000/7500/8000 workms, input1/1.25/1.5MB,local2,edges5/8/12. Correlated three marks .25/.5/.25; all outputceil(input/3) synthetic. quota50ms/100ms, fixedFCFS, host1, unknownphase uniform; shared radio40/60Mbps×hiddenMarkov or stable.68, downlink100Mbps. rhos .2/.6/.9 defined via mean local service and bounded jitter/stagger. Public deadline uses distribution support, never realized future max. Finite buffers sized to all required jobs, overflow invariants retained. No same-model comparison against V6 different resources allowed.
Only S20×10/L3×2,rho.6 variableFIXED5 ALL_LOCAL have cost evidence:200/6complete,28.01355/11.59875targetCPU seconds,87.081/45.195MB peakRSS (decimal). L20×10 cost-only result now completes200jobs with375.884875CPU seconds; baseline headroom remains unverified. This concrete candidate requires final scoped MODEL-READY, not certified by the cost result alone. No formal training.


## Verified scope correction after latest raw reviews
Reviewers A/B independently certify deterministic matched anchor J*=27 only in invocation-time PublicPolicyGuard M1 rights, fixed4+1ms/10ms grid, given fixture. Local per-job bounds25/27/29 achieved; remote optimistic bounds37/38/39. This is not a general stochastic causal optimality theorem. Ordered subset binding and deferral are legal; mature full-batch binding is a policy choice, not an API requirement. The older37 result remains a valid restricted-class optimum.
CPU app raw measurements are verified, but application workload scaling/arrival/benchmark contracts remain prospective and separately reviewable; no automatic rewrite of S/L parameters.


## Prospective application extension admitted for cost validation
Independent A/B application_cost_value/reliability support scoped application-grounded E2 MODEL-READY and exactly two ALL_LOCAL20×10rho.6 cost calls. Versionv7-application-referencehost-pairedmarks-v1, source simulator/v7_application_workload.py; actual warmreferenceCPU and input/output pairs retained. Peak syntheticedge/local2.5/4/6, nominalcap-average1.25/2/3beforetelemetry. No measuredphone/quota/networkclaim; oldS/Lfrozen. Shared invocation-time guard, exact calibration source hashes, wholeflowreward and counters. Source-only alias/settlement bug fixed before target; no result selected or omitted. 28panel/learning remain closed pending actualcost and independentrawreview.
