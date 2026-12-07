<!-- V7-CURRENT-CLOSURE-BOUNDARY -->
## V7 实际方法执行汇总

四路线均已实现：A有限队列外部性联合调度；B物理残差Ridge/CELL/小MLP；C历史相位可行支持；D模仿初始化标准掩码联合PPO。B/C/D各一次科学修订已用；没有第五路线，未挽救旧Rollout/A1/增强日历。240episode与三项拟合是实际训练，不把它们称为只设计方案。完整下游结果见V7_REPORT.md。当前没有候选通过GO-CONFIRM，不能仅凭预测误差或训练loss开放确认。


---

# V6最终运行状态：非活动诊断归档

当前实际工具为固定32/16 MLP选中路线剩余时延回归+同一argmin，及24维路线actor/16维critic、64×64隐藏层、11138参数的标准MaskedPPO。3个80episode训练副本，完整episode后更新、gamma1、GAE.95、clip.2，超参数不经开发成绩调整；部署评价使用固定末轮权重。它们不是新的基础学习算法，混合预测替换也不因组合而自动创新。

MLP20epochs/100更新、PPO240episodes/3920更新实际完成；没有科学机制修订。MLP/PPO冻结，NO-GO当前收益主张/GO-CONFIRM，广义A-QN1未决。原Rollout/A1/QECT/增强日历仍冻结，无改名延伸或局部救援。

详细完整矩阵、原始证据路径与局限见[V6_REPORT.md](V6_REPORT.md)和research/v6/{learned_results_analysis,final_value_review_a,final_reliability_review_b}.md。

---

以下保留历史阶段记录，其状态不代表当前运行状态。

# V3 candidate methods

Only A1 is proposed for restricted implementation triage. Full 14-field sealed specification: research/v3/scientist_a.md. Independent value/proof reviews: research/v3/method_review_a.md and method_theory_review_b.md.

A1 preserves the full joint posterior with exact weights, absolute clock, CPU identities, pending-feedback law and observation partitions. One common within-object packet permutation acts across every atom; fresh and declared-loss actions stay distinct. Only value memoization is canonicalized; actual causal actions must lift to legal original IDs. No per-atom permutation, marginal-only belief, future-loss disclosure or CPU-control extension is allowed.

Three separately charged C2 solvers are the maximum initial experiment: shared-kernel unpruned exact reference, action-only representatives, and joint quotient plus representatives. Cold CPU/memory, expansions/transitions and canonicalization overhead are attribution endpoints; equal complete optimum28.5 and causal/legal policy are correctness endpoints. The original rev2/2 rollout remains byte-frozen. Incremental utility beyond action-only is unknown. If canonicalization dominates or action-only explains savings, stop the efficiency/originality claim and classify as reference engineering.

Actual three-way C2 triage completed: all exact28.5; joint1269states/0.091711s versus action-only1856/0.063996s. See MECHANISM_ANALYSIS.md and raw records. Both final reviewers grant no GO-CONFIRM/GO-SCALE; original author stops distinct-method claim after zero-run revision assessment, no new design and0/1 revisions. Bounded method search stopped.
# V5 independent first-method designs (private, before targets)

Original reports and source-access evidence: research/v5/method_optimization.md, method_learning.md, method_hybrid.md; independent six-field reviews research/v5/method_admission_review_a.md and method_admission_review_b.md. All first designs sealed before peer cross-reading. No target calls or trained weights exist in this phase yet.

|Route|Concrete proposal|Current disposition|
|---|---|---|
|Optimization|Screened pairwise blocking compression; estimator/search not fully specified|No extra nominee. Counterexample refutes exact pair additivity, not every useful approximation. Mature joint calendar retained as essential study tool.|
|Learning|L-PG1,40-parameter masked linear REINFORCE, one40-job trajectory/terminal update|Ordinary baseline; inadequate evidence for competitive learning, default defer. Optional cost-only probe needs a concrete decision and fresh exact gate; no claim RL generally fails.|
|Hybrid|HDC interval-derived residence prediction inside a joint calendar|Conditional mature reference/adaptation. Remaining-time/censor-likelihood/forecast/count closure and data lineage unresolved; possible baseline duplicate. No fit or distinct-route approval.|

Question/model exploration remains conditional GO-RESEARCH. Familiar solvers alone do not invalidate a meaningful joint model. No original method, measured advantage, GO-CONFIRM or GO-SCALE is established. Preserve the original distinct-method criterion and separately preregister any model-level claim before outcomes. Optional route cells stay unspent; do not force weak training to fill a slot.
## V5 final checkpoint — 2026-12-04

Zero distinct original methods implemented/validated; five mature controls tested. Pair-additivity exact screen has a counterexample, not a general approximation impossibility. L-PG1 untrained/untested; HDC unimplemented/unfitted with unresolved labels/endogeneity/remaining time. CPU learning allowed; no training-failure claim. FinalA/B find no clear different evidence-grounded supplemental mechanism; zero supplemental round. Prefix implementation repair is not new method or Rollout/A1 revision.

Earlier entries above are preserved history; old launch plans do not authorize new calls.


## V6 进行中补充

V6新增（源码草稿，未运行）：实际小MLP路线完成时间预测、标准Masked PPO全批次位置决策、预测+共同合法argmin混合。成熟算法名不算原创贡献，但允许实际训练。每种至多一次科学修正；当前接口缺口修复发生于任何目标结果之前，不作为事后调参。各稿及独立审查见research/v6/。

## V7 one D revision / necessary mature B challenger
Drev1/1 is now adopted at source only: critic network outputs seconds, physical forward multiplies1000 and critic MSE divides1000²; all environment rewards/returns/raw advantages remainmodelms, standardizedadvantagesdimensionless. C3BC+jointPPO/C4scratch new logical identities and fresh seeds; no old critic migration. This is numerical conditioning of a mature PPO baseline, not an originalRLcontribution. Affected model audit and actual revised training pending; D0C1prefix12 immutable.

B includes λ0 weighted minimum-norm support-key CELL as a mature identifiability-aware fixed-effect challenger; comparisons use the same support+component mask for CELL and CELLZERO, support-only mask for Ridge/MLP and theirZERO. It adds no research route or new originality claim. Ridge/MLP fixed settings unchanged; no fitting has occurred. Narrow wrapper whitelist/solve-accounting changes independently reviewed. Whole-dataset support and finite exact fits remain separately gated.

## Actual post-D source epoch
Full80entry source550b is now applied locally/server after firstD240 freeze; oldD actor7552b6b9c8f60785e59d9e98eaacf90f048b1f27d686cb8a1f0b46fc5c1c331b and MF538 unchanged. B seed/provenance v2 readiness and C narrow actor/audit/telemetry are activated as source only, not research-effect conclusions. ExactRidge/CELL/MLP31001 fits remain before first training starts; Caffected and alldeployment/confirmation are separately held. No physics/kernel/baseline or Dnumeric behavior changed.


## V7 actual finite-screen checkpoint

V7 actual update: RIDGE/CELL/MLP31001 full20 fits all COMPLETE underMF550b. MLP100epochs/600updates, selectedepoch1. SharedsupportZERO operative identity verified on actual artifacts; CELLowncomponentZERO remains required. Drev1 first240complete/frozen, ownBC retained. These are actual trained mature tools/candidates, not efficacy claims. B first FIXEDMN06closedloop hit300CPU cap, incompleteJ; no method revision or capraise adopted. Remaining57 andCpair gated separately.
