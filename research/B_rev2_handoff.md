# B rev2 engineering handoff

Final source: `recovery_b_rev2.py`, SHA256 `d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee`.

Review artifacts: `spec.md` full state/information/action/CPU/cost contract; `expected_refs.json` nonexecuted paper references; `configs/` exactly12 wrappers; `config_manifest.json` source/config/payload/approval hashes; `static_audit.json` AST/call inventory. `prepare_configs.py` authors configs/hashes and AST-audits source WITHOUT importing/compiling/running it.

Two authoring-only invocations used0.006315+0.006072=0.012387 process CPU seconds. This excludes shell/tool/editor overhead and is not a total session CPU claim. First source hash6fb5fc03... was superseded only by conservative terminal-state accounting: final reference cap includes terminal beliefs among150000 unique expanded states; terminal results are memoized in reference/rollout/policy expectation. Policy, case table and wrappers did not change. Zero environment evaluations, zero tests, zero target imports/compilation. No server/project/raw/state changes. No author scientific self-approval.

Both independent reviewers received exact final source/config/spec paths. The model reviewer provided paper N0 and D2 witnesses before target execution; they are recorded as nonexecuted references and were never used to tune the frozen cases. Independent final reviews own correctness/novelty decisions.

Execution HOLD: supplied wrappers intentionally contain single_process_reviewed=false. Director must obtain independent A/B decisions, stage the exact approved source, set reviewed attestation only after evidence, regenerate final config/approval digests, reconcile cumulative90/200 units, whitelist exact hashes and complete fresh resource/queue checks before any launch. This proposes12 additional units maximum, each1CPU/256MiB/30CPU-seconds/45wall/GPU0. Any source/payload change requires renewed relevant review. No autoexecution is present.

Prior expected costs of ALL four policies are pure same-policy closed-loop recursion, not physical replay. A COMPLETE wrapper calls executor exactly once. Algorithm states/transitions and predictionCPU are counted separately from physical ticks; actual decisionCPU benefits from prediction-warmed memo and cannot support uncached online cost claims. PARTIAL before execution can have actual_evaluation_calls0 while its reserved scientific unit remains charged. Reference horizon48 or cap150000 failure gives PARTIAL; no truncation/tuning/retry authorization. See spec for frozen kill/hold criteria and retained prior failures.
