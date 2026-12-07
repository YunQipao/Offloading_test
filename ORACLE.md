<!-- V7-FINITE-EVIDENCE-SUMMARY -->
# V7 已执行证据更新（最终独立审查已签结）

小型3任务完整M1已获J=27模型ms证书；物理乐观下界有效。此前受限策略类/场景树不能冒充200任务完整同信息最优。没有把全知未来交给在线候选；Oracle差距与原创性/在线可用收益严格分开。正式因果最优仍是CONTROLLED_LIMITATION，不据此宣称成熟方法接近一般最优。

以下为保留的历史提案、协议及证据。

---

# V7 reference hierarchy — prospective draft

Status: DESIGN ONLY, independent v7_oracle, 2026-12-06. No computed optimum or measured gap. Source evidence research/v7/oracle_initial.md. Only reviewers/Director may approve benchmark execution.

## Level 1: valid optimistic lower bound

For job i, actual required reference work w_i, input b_i, output o_i, local maximum speed s_li, and each edge maximum speed s_e, define

l_i = min{w_i/s_li, min_e[b_i/Ru_max_i + w_i/s_e + o_i/Rd_max_i]}.
LB = (sum_i l_i)/N.

Use physical maximum instantaneous service rates, NOT mean or quota fraction as a guaranteed speed. Ignore all descriptor/command/ACK/fabric/propagation/queue/CPU caps/control costs and competition; each ignored nonnegative restriction makes a relaxation. Input must complete before remote CPU; output follows CPU; no task splitting/streaming/model-stage overlap assumed. Derivation: every legal local path spends at least w_i/s_li; every edge path has the three serial durations at rates bounded by maxima. Taking minimum over legal routes and then summing preserves lower bound. A zero rate makes that route infinity; optional general universally safe bound is compute-only min_e w_i/s_e. No learned predictor may receive actual w_i when only estimate is public. This is evaluator-only lower bound, not deployable decision.

If output is pipelined, compression/data reuse, partial computation or precomputed results are later allowed, this bound must be rederived; do not blindly inherit it. Time-grid rounding can be omitted optimistically. Do not add unproved shared-radio queuing terms to per-task minima.

## Level 2: offline full-information oracle

Start N=3 tasks, 2 edges, discrete 1ms physics and declared public control boundaries; inspect and count full joint location/upload choices. 3–8 is an envelope, not promise exact N=8 will fit. Offline evaluator knows full finite workload/realization. Enumerate valid joint actions only, exactly preserving delayed commands, buffer reservation, continuing old action during controller delay, report overhead, CPU order, and completion/flow integral.

A node is an independent physical branch continuation; count it as a counterfactual evaluation before execution, even if produced in one command. Branch-and-bound with lower bound and a fully drained feasible baseline incumbent. Log expanded/pruned nodes, lower/upper bounds, deadline, memory, branch budget. A feasible incumbent is an upper bound. Optimality only when entire tree is closed with valid pruning; otherwise report UB−LB, never label incumbent optimum.

Allow public action waiting/pause. Restricting these actions or scheduling times creates only a restricted optimum, not a full-action lower bound. Quantized M1 finite horizon is exact only for that declared model. At terminal cap unfinished work is NOT zero cost. If horizon cannot prove drain or valid terminal lower bound, mark incomplete, retain censored IDs and bounds.

## Level 3: same-information causal reference

Use a separately frozen tiny finite-support environment (e.g. N=3, 2 edges, 2 radio states, 2 hidden cap phases), not an approximation silently called exact for medium workload. Known public distribution, hidden realization. Maintain histories h_t of only Public Observation API outputs and own actions. Different hidden worlds producing identical public history MUST receive identical actions. Tree DP sums expected incremental live-job area plus future value. Hidden states can be grouped by public observation equivalence and their posterior masses; actor receives public history only. A branch-specific action chosen after looking at latent state invalidates causal exactness.

Exact rational probabilities and complete action enumeration are preferred; use observation canonicalization without stripping age/timestamps. Deterministic workload where all releases and rates are declared public can collapse information distinction, but does not validate partial-observation DP. Test a paired hidden-world fixture identical up to a delayed feedback event: prefeedback actions agree; postfeedback may differ.

Reference obeys same fixed control latency as other policies. Offline policy-table extraction and lookup can be fixed-clock cost-matched; actual solver online wall is reported separately. Finite-support optimal policy is exact ONLY for that support and action discretization. It provides no theorem of optimality on a 20-device stochastic test.

## Minimal correctness anchors before optimization claims

- Single local task analytic completion including commands/results.
- Single edge task analytic serialization/propagation/FCFS/cap case.
- Two uploads switched and resumed: byte/work conservation and no data reset.
- Delayed command: newly assigned task not upload-ready early.
- Hidden-world nonanticipativity counterexample.
- Bound <= every enumerated fully drained feasible cost; oracle <= baseline, causal expectation >= matching full-information expectation.
- Snapshot/restore equals uninterrupted trace under SAME policy/exogenous draws; action change cannot advance random counters. No model execution occurred during this design review.


## Application reference refinement
Independent design/derivation: research/v7/application_reference_design.md and processed/application_physical_bounds.json. Physical optimistic bound uses PEAK service/radio, actual measured input/output pairs and both fabric legs/downlink; protocol/grid refinement includes earliest descriptor, binding, ACK, eligible payload command and serial/propagation timing. IndependentB verified algebra. Cost seed bounds are not bounds for different panel seeds; recompute each paired configuration. Per-world best of seven policies is an ex-post portfolio envelope, not one causal deployable strategy or a same-info optimum. Keep fixed feasible policies individually. No144from-start enumeration: would count144ordinary as well asCF under inherited conservative policy; whole-env clone not certified. No medium exact optimum claimed.


## Nontrivial reference feasibility audit (unexecuted, no new optimum)
Fresh independent source audit research/v7/nontrivial_reference_feasibility.md confirms inherited exhaustive solver covers static route×upload-priority class; shared safe_clone/teacher bridge is certified only for20×10/3edges and a specificAVGcontroller. They do not implement a tiny full-action belief DP. No <=2000CF complete-tree bound or compatible inherited causal-optimum solver has been established. This is a CONTROLLED_LIMITATION, not an impossibility proof for all future solvers and not a reason to relabel the old restricted37cost as full optimum.
The suggested optional768CF/two-parent finite-class comparison would remain restricted and use a separately declared small finite-support law. Director does not release it now: it would not close the unrestricted-causal-reference gap or certify full200-task accessible headroom. No new physical/solver/CF evaluation occurred for this audit. Existing valid optimistic bounds and tiny attainedJ27 certificate remain exactly scoped; full200 optimum unresolved. Any future horizon derivation/solver would require exact nonanticipativity/terminal-cost/source/cost review before execution; no new theorem or proof is claimed here. Current scoped diagnostic training remains authorized and frozen; no extra route or model rewrite follows.
