# V7 shared model — independent proposed contract (not frozen)

Status: draft submitted for independent review; MODEL-READY NOT granted. Old M0/source/results remain immutable. New code must be V7-specific. No algorithm or training may adopt this draft silently.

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

Action API: ordered full-batch location choices for delivered unbound jobs, updated virtual reservations, plus zero/one eligible upload target or explicit idle. Mask distinguishes current observed feasibility and late physical revalidation; it cannot encode hidden state as an extra information channel. If the controller law permits holding an upload choice until next decision, all methods have that ability. Log location decisions, upload decisions, actual change/resume, no-op transitions separately.

FIXED_CLOCK: same frozen observation/feasibility/control timing for training and structural evaluation; physics progresses during control delay with old action. ACTUAL_CLOCK: timer includes public feature/snapshot, actor-only inference or optimization, schema/legality and shared control; no train-only critic or optimizer. Cold load measured separately. Returning an action after the fact and subtracting measured CPU from a completed simulation is invalid.

## Required pre-freeze tests

Preserve task/data/work/airtime/buffer invariants, causal order and all-job reward integral. Add public hidden-field invariance, stale mask/command tests, actual start versus dequeue, cap-zero and pause/resume progression, same-policy old/new API equality, clone/replay with keyed exogenous draws, save/load action equality and fixed-clock train/eval identity. Counterfactual branches consume budget each, use same external stream and frozen continuation; labels are continuation-policy values, not global optimum. Reference tests must distinguish omniscient and same-information causal policies.

## Evidence gaps and stage recommendation

Specific M1 optimization space remains unverified; exposing more actions does not establish gain. CPU/application calibration remains incomplete; local safe Linux execution is unavailable in this read-only inspection. These do not prove the question has no value. Recommend a bounded model/benchmark preparation gate with explicit limitations, not formal learning or MODEL-READY self-approval. Director and independent A/B reviewers decide whether an explicitly E2 model is adequate and what exact correctness/headroom runs may be released.
