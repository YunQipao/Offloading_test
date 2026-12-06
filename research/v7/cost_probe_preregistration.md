# V7_COST_LOCAL_MEDIUM_1 — preregistered before execution

Purpose: determine whether inherited physics can support a representative 20-user/200-task episode within CPU/memory budget. This is not a scientific headroom or algorithm comparison and does not grant MODEL-READY. Single deterministic synthetic stream710001, one ALL_LOCAL/FIXED4+1ms episode. No training, no cloned branch. Charge one ordinary evaluation even failure/timeout; no automatic retry.

Load: 10 jobs/device, each50CPUms, local0.3CPUms/ms, release k*278+user ms. Nominal steady offered local rho≈0.5995 excluding overhead; not inferred from application measurement. Inherited network, queue, paid control/results/report logic unchanged, deterministic mark law declared and rehashed. 60s model cap. All 200 jobs remain required.

Metrics: whole target+descendant CPU via wait4, wall, RSS; internal build+run cost separately; physical ticks/public advances/location heads. Main success: COMPLETE200, exact all-job holding=-reward*200, raw per-task record saved before completion assertion, target<=90CPU s/120wall/1GiB. Failure: any assertion, timeout, nonzero exit, resource failure. Insufficient: completed feasibility does not establish faithful quota or M1, upload control absent in ALL_LOCAL and untested. Retain failures.

Independent reviewers: research/v7/cost_probe_review.md (Oracle), research/v7/cost_probe_model_review.md (System). Exact final code/config/runner gate required; current config false is proposal only. Fresh single-core affinity/resource preflight and locked V7-only ledger; no V6 accounting/source mutation. Remaining150 confirmation evaluations untouched.
