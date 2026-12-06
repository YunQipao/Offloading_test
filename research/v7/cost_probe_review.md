# V7 cost-only probe independent static review

Reviewer: native v7_oracle, 2026-12-06. No execution/import/model construction. Inspected scripts/v7_cost_probe.py and configs/v7/cost_probe.json and inherited source paths referenced below. This is scoped preflight review, not MODEL/BENCHMARK-READY, no claim of workload realism or algorithm value.

## Conditional limited approval, specific repairs before hash approval

Proposed 20-device ×10 jobs, deterministic work50CPUms, local speed0.3 and interarrival278ms gives nominal local load (50/0.3)/278=0.59952 per device before control/result/report effects. All200 jobs have release<=2521ms, arrival closure2800ms. Positive local speed with no host outages and 60s physical cap should permit drain; enforce actual completion rather than assume. Existing 1ms physical ticks and 10ms public boundaries unchanged. Memory/cost unknown until paid probe.

Code correctly raises both physical jobs_max and public required_jobs to200; public hash recomputed and physical law hash updated. V6Stepper only validates required grid/regime/law identity, not a fixed40 task count. Exact Fraction accumulation implies -reward*200==holding. episode_result independently checks sum of all job flows equals holding after arrival closure. 200 per-job rows required. All_LOCAL callable receives only allowlisted observation; no actual future realization/hidden work input.

**Before execution:**
1. Public law still contains inherited first/second release support and stochastic mark/work metadata, contradicting deterministic10-job/50CPUms generator. Remove old support fields or clearly overwrite as probe-specific deterministic release law and single mark/multiplier support. Recompute hash after edits. No inherited simulator source edit needed.
2. Preserve full episode_result (including censored/failed work, decisions/resource/clock evidence) BEFORE asserting COMPLETE. Existing result file only records 200completed after assertion; failure should not erase the physical result. Write full_result.json using existing JSON plain output before assertions. Also record build/config hash and seed.
3. Config launch_authorized=false is a hold, not permission. Director should approve exact postrepair source/config hashes and execute only through fresh preflight, project lock, wait4/resource accounting, hardwall/rlimit/affinity and append-only unique run ID. Do not treat this report as runner gate override.

After those changes, allow **ONE** cost-only ordinary evaluation, no training/CF or policy comparison: 1 logical CPU,1GiB,90CPU sec/120wall. A timeout/failure is still charged and preserved, no automatic rerun. CPU/wall/peakRSS measured by runner; probe internal wall excludes interpreter/import startup and does not replace outer resource receipt. These limits may be insufficient; feasibility is the question being measured.

Buffer model: device input2MiB vs maximum released10×250k is not globally guaranteed for all policies, but here local service166.7ms<278ms and prompt control drains input, so this cost probe has low expected pressure; invariant must remain active. No transfer is selected, therefore eligibility/pause/resume cannot be validated by this probe. It does not grant M1 correctness.

## Smallest additional M1 implementation after probe

1. Keep frozen V5 physical core; add new V7 wrapper rather than mutating old code. PublicAPI builds immutable mask/history only from delivered descriptors/commands/progress; supports same assignments and uplink_job_id already accepted by kernel.
2. Add per-public-step location_count/upload_choice_count/noop_advance_count and proposed/effective actions/rejection reasons. Report exact physically elapsed time and holding increments.
3. New upload policy selects from public mask; old commonradioaction kept as M0. Shared late feasibility stays physical; hidden invalidity is never input to actor.
4. Three *affected* new fixtures: switch/resume byte preservation; grant-delayed not eligible; stale public feedback does not reveal hidden upload completion. Reuse old unrelated V6 correctness; no duplicate cost for rechecking unchanged infrastructure.
5. Snapshot/branch service remains offline evaluator-only and separate budget; no online clone Kernel access. Single-state counterfactual fixture required before labels/oracle calls.

Source anchors: v5_kernel.py367(_eligible),392(_serve_network),425(_buffers),438(_invariants),462(observation),505(_prepare),523(_commit); v6_env.py89(advance) and135(episode_result).

## Repair follow-up (same pre-execution review)

Re-read revised probe after Director edits: obsolete first/second release support removed; input/result/work marks now deterministic three identical classes, work multiplier exactly1; initialization explicitly marks cost-only exception. Complete episode_result now saved before completion/reward assertions. These two script defects are FIXED by static inspection; no execution verification claimed. Conditional single cost-only script approval becomes **APPROVE-ONE-PROBE subject to separately reviewed runner, fresh resource checks and exact source/config hash gate**. No M1/model/headroom/training permission.

## Runner independent static review

Re-read scripts/v7_run_cost_probe.py after engineering handoff; no compilation/import/run. **APPROVE ONE scoped cost-probe attempt**, subject to Director exact approved manifest/config and fresh isolated-env check. Full-invocation flock, active/blocking refusal, per-run source/config/seed seal, immutable legacy hashes, unique run/output refusal, reserve protection, registration fsync, one ordinary charge before fork, and durable active reservation precede target execution. Child has one CPU affinity,1GiB RLIMIT_AS,90CPU sec, thread caps, no GPU; parent enforces120wall and kills only its exact child PID. wait4 supplies child CPU/RSS, parent process_time separately recorded, failures counted. No model imported in runner; module launch from ROOT resolves simulator imports without custom PYTHONPATH.

Limitations to preserve in interpretation:
- Parent startup/import and final post-sample bookkeeping are not fully measured by its process_time interval;10s tail is a conservative reservation, NOT measured CPU. Parent itself has no hard RLIMIT_CPU; outer administrative measurement should reconcile or retain reserve. For this one stdlib script no unbounded solver exists, but do not reuse as general training runner without aggregate enforcement.
- Resource preflight available memory/disk/load and actual one child enforce project target limits, not an exclusive reservation against unrelated tenant jobs. Director verifies zero other project targets before release.
- A crash between budget and registry writes deliberately leaves active state/reservation; reconcile manually, never retry automatically.
- No new M1 correctness, causal-optimality or scientific improvement evidence follows from an ALL_LOCAL cost probe. Success means script completed and stored results only.

No numerical performance statement is made in this review. Probe source and runner immutable hashes must be sealed after this text review; no test charge was incurred by author.

## Manifest portability repair, before first target

Director reported first runner call refused before target allocation/ordinary increment because the server retained an AppleDouble `scripts/._run_experiment.py`; source modules themselves matched. Static re-read confirms only comprehension filter `if not p.name.startswith('._')` was added to Python source manifest enumeration. This excludes macOS resource-fork metadata, not Python-importable module names; normal `.py` module contents remain individually hashed. No physics, policy, resource enforcement, limits or counting behavior changes. **APPROVE same one cost-only attempt after resealing exact manifest/config**, not an extra target allowance. Keep refusal as administrative history; do not claim it as a physical experiment failure or hide CPU overhead. No target was executed by this reviewer.
