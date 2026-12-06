# V7 cost runner static handoff

Experiment Engineer implementation only; NOT executed, compiled or self-approved. File scripts/v7_run_cost_probe.py. Root must obtain independent static review and seal exact source/config before using.

One allowed run ID V7_COST_LOCAL_MEDIUM_1, seed710001, one ordinary (including fork/child failure), ALL_LOCAL,20users×10jobs, FIXED_5MS, CPU90s/wall120s/AS1GiB/affinity1. No learning/counterfactual. Config must have launch_authorized:true only after review. Target output results/v7/raw/V7_COST_LOCAL_MEDIUM_1/target; parent registration/receipt/log in its run root, existing root/registry ID forbids replay.

## Exact approval schema

TRAINING_BUDGET_V7.execution hold=false, approved_code_hashes=[source_sha256], approved_config_hashes=[config_sha256], run_approvals={"V7_COST_LOCAL_MEDIUM_1":{"seed":710001,"source_manifest":manifest,"source_sha256":source_sha256,"config_sha256":config_sha256,"code_version":"<actual commit or exact manifest description>"}}.
Manifest = all existing *.py recursively beneath simulator,baselines,methods,scripts plus requirements-v6-lock.txt; mapping relative path→SHA256. source_sha256 = SHA256(json.dumps(manifest,sort_keys=True,separators=(',',':')).encode()). Runner itself included. No model imports during administrative validation.

Whole invocation holds exclusive nonblocking experiments/v7/COST_RUNNER.lock. Checks legacy file hashes/deadline/reserves/no active run, exact config and source before allocating. Fresh proc memory/disk/load/affinity; min2GiB free memory and1GiB disk. Child stdlib module launch with no PYTHONPATH, no bytecode, threads1/GPUempty. Known child PID only timeout kill; no process matching or global modifications. Scientific target is expected single-process; descendant accounting is wait4 and child-waited descendants, not a guarantee for daemonized descendants. Reviewed target must not daemonize.

Budget ordinary increment and130CPU-second reservation persisted before STARTED append; interrupted partial registration/output is a blocker requiring manual inspection, never replay. FINAL fsync append then budget update; any crash between remains conservative active/reserved rather than automatically replayable. Target wait4 and parent process_time separately recorded; parent post-sample writes have10s conservative reservation, NOT measured; outside startup/SSH/tool CPU unmeasured. Root must reconcile via enclosing wait4 administrative receipt. Unknown child CPU retains original reservation and active blocker. Failure still counts one ordinary; no implicit retry. No training/confirmation reserve consumed.

Limitations: loadavg only observed, not host exclusivity. Core current project serialization uses this lock; Root must verify no other V7 launcher active and legacyV6 held. No task quality certificate from probe. Config describes synthetic nominal workload, not application calibration or MODEL/BENCHMARK readiness. Root source/config checks and reviewer gate remain required before target.
