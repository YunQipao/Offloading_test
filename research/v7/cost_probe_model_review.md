# V7 cost-only probe — independent static model review

Reviewed 2026-12-06 by System Modeling Agent. **No execution performed.** Scope is exactly `scripts/v7_cost_probe.py` + `configs/v7/cost_probe.json`; inherited `V6Stepper`, public-law validation, `SimpleController(ALL_LOCAL)`, CPU execution and buffer checks read before peer reports. No MODEL-READY, BENCHMARK-READY, LEARNING-READY or scientific performance approval is granted.

## Disposition

**CONDITIONAL GO for one cost-only ordinary run** under an independently enforced single logical CPU, 1GiB memory, 90 CPU seconds and 120 wall seconds; zero counterfactual branches, zero training. Director must seal the exact final source/config and release only this unique run ID. `launch_authorized:false` currently prevents treating the config itself as authorization. The target script has no resource limiter; a reviewed outer runner must enforce affinity/threads/address-space or equivalent memory protection/CPU/wall limits and preserve its resource/exit receipt. No direct unguarded launch is approved.

## What is sound in the corrected source

- Exactly 20 users ×10 tasks; IDs `10*u+k` are unique and copied user IDs remain consistent. Last release is `9*278+19=2521ms`, before the declared 2800ms window. Cap remains inherited 60000ms, allowing a complete drain; truncation fails the COMPLETE assertion and must remain a counted failed call.
- All task sizes/work are explicitly deterministic (250000 input bytes, 5000 result bytes, estimated=actual 50 reference ms). Public mark values and multiplier law now agree, and obsolete first/second release supports are removed. Recomputed public-law hash is checked by V6Stepper. Hidden radio paths/edge phase stay evaluator-only; ALL_LOCAL uses the delivered observation, not future task realizations.
- Nominal local service is `50/0.3=166.667ms`, interarrival interval per device 278ms, hence long-run offered local CPU demand approximately `0.59952`. This excludes paid controls/report CPU, finite-window effects and queue transients. It is a disclosed synthetic moderate-load cost probe, not application-calibrated rho or measured utilization.
- Reward accumulation is exact: `advance` returns Fraction of holding increment divided by N=200; initializing with integer zero preserves Fraction arithmetic. `-reward*200 == holding` is therefore an exact identity, not float equality. COMPLETE plus 200 per-job records is required, and the inherited result verifies all-job flow/holding equality after the arrival window.
- Full physical result is written BEFORE completeness/identity/count assertions; a failed scientific assertion therefore retains censoring/result evidence when that result was reached. A resource kill earlier may prevent that file: parent logs/exit/partial files remain authoritative, never fabricate a completed summary.

## Buffers and controlled limitation

`jobs_max` is changed in both physical and public buffers to 200. Each user's accumulated result bytes are at most 50000, below inherited 1MiB device-result cap. ALL_LOCAL makes no edge-input/gateway reservations. The inherited 2MiB device-input cap accommodates eight outstanding 250000-byte jobs but not all ten (2500000 bytes). Under nominal local service <278ms one expects no sustained CPU backlog, but static review does NOT prove a control/telemetry delay cannot accumulate nine outstanding local-input owners. The kernel retains local input ownership through completion and asserts the cap every boundary.

For this cost-only attempt it is acceptable to retain that cap **only if** a buffer assertion is treated as a failed counted probe with no retry hidden under the same ID and no silent input dropping or overflow bypass. A prospective alternative before freezing is to disclose a per-device cap >=2500000 bytes in BOTH config/public law, enough to hold the entire finite workload; do not change it after seeing results and call the earlier attempt free. No method comparison or headroom claim may be drawn from either choice. The probe is not a complete 200-task model certificate.

## Residual metadata / interpretation

The inherited V6 law/version remains as a driver schema even though arrivals/marks differ; explicit `arrival_rule`, `initialization`, purpose and exact config hashes identify the special V7 probe. Do not use its result to certify the V6 distribution or claim general M1 behavior. The common upload policy is irrelevant here because all-local sends no payload; this probe cannot validate upload pause/resume, counterfactual cloning or upload scheduling headroom. It measures feasibility/cost of one existing driver at 200 tasks only. No code/module was executed by this reviewer.
