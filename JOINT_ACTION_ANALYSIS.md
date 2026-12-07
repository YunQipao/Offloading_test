<!-- V7-FINITE-EVIDENCE-SUMMARY -->
# V7 已执行证据更新（最终独立审查已签结）

M1位置与上传控制已在共用信息、动作、物理及成本契约下实际运行。MN/.6固定时钟AVG M0→M1为89.410→89.270，Separate为91.000→90.680模型ms；MN/.9并非一致改善。它说明特定动作权限有条件性价值，不证明候选算法原创或一般收益。ACTUAL需要重新评价，不能从固定时钟提升直接扣计算成本推导。

以下为保留的历史提案、协议及证据。

---

# V7 joint action contract — prospective draft

Status DESIGN ONLY; no optimization-space result or platform approval.

M0: position output plus common frozen upload selector. M1: exactly the same physical states, information, CPU discipline and cost model; algorithm also chooses one currently legal upload or pause. Existing v5_kernel.py already exposes {assignments:[{job_id,destination}], uplink_job_id:int|None}. This is an inherited physical capability; original V6 learning fixed the second part via commonradioaction. No CPU rescheduling/power/frequency actions (M2 closed).

## Public APIs

PublicObservationV7: inherited allowlisted observations; history bounded by declared retention; delivered report timestamp/age; known job descriptors; issued/granted commands; acknowledged uploaded progress; public resource law and reservations; gateway queues. Never attach actual hidden remaining work, unreported bucket balance, future arrival/Markov sample/seed.

ActionV7: bind each currently known unassigned job to a legal destination (or explicitly defer if admitted equally to ALL baselines); choose upload ID from published mask or PAUSE. Masks derive only from same public facts, including delivered grant acknowledgement and upload completion progress. Late feasibility remains physical safety validation and must record reason, not leak private validity to the actor before commit. Fixed action application latency means old action runs until commit.

Pause preserves delivered input prefix and all incurred control costs. Resume requires current eligibility; control bytes/airtime for switching must follow actual agreed interface, not invented zero-cost TCP packet preemption. If deployment can only preempt at chunks, all models use identical chunk boundaries; full-byte arbitrary preemption is a controlled simulation abstraction until protocol evidence supports it.

## Factorial action-space comparison

At identical physical config/information and frozen FIXED_CLOCK:
- AVG_EFT + common upload (M0)
- AVG_EFT + mature upload (M1)
- SEPARATE + common upload (M0)
- SEPARATE + mature upload (M1)
- mature joint position/upload rule (M1)
- causal reference (M1)
- ALL_LOCAL (same common controller convention; no payload upload)

Do not credit M1−M0 gain to new algorithm originality. Candidate vs strongest M1 baseline is algorithm comparison. If a candidate uses richer history, provide that same history to a mature estimator/control. ACTUAL_CLOCK requires a separate paid replay per method/world; never subtract times from FIXED results.

## Counters

Every public env step: elapsed_ms, reward integral, no-action advance, observations. Every actor invocation: mask hash/content, legal location and upload option counts, proposed/effective actions, rejection reason, action-repeat flag, per-component wall, separately actual location heads and upload selections. Log CPU/critic/actor updates separately. A PAUSE is a genuine upload choice if alternatives exist, not a successful byte transmission. Snapshot bookkeeping outside rollout does not invent a physical evaluation.


## Observed action-factor evidence, with limits
Under paired FIXED application worlds, expanding upload choice is not uniformly beneficial: MobileNet medium AVG/M1 J85.335/88.980 versus AVG/M0 84.480/88.465; SEPARATE/M1 88.735/92.060 versusM0 89.890/92.270. This is a named rule comparison, not optimal M1 versus optimal M0 (legal superset cannot worsen the ideal optimum). Full7×12conditions and actual payload competition witnesses are in research/v7/application_load_analysis.md.
RouteA's independently inspected medium validation factorial is AVG89.41, placement86.91, upload89.40, both87.045 FIXEDmodelms; interaction +.145 is not evidence of a useful synergistic improvement there. Its actual-cost outcomes107.39/139.82/153.33 for AVG/placement/both withdraw this implementation's practical claim. Do not infer all joint control is useless or alter the frozen distribution after outcome.
B1040branches include legal submitted route/upload combinations with allrequired downstream costs;72late adjustments are retained, not counted as guaranteed payload actions. D actually trains both location and upload heads under common M1 API; its family binds all pending routes and does not represent every possible deferral policy. No full M1 policy-optimality claim is made.
