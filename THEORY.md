<!-- V7-CURRENT-CLOSURE-BOUNDARY -->
## V7 数学结论与边界（当前证据）

没有新原创定理或通用稳定性/最优性保证。完整轨迹满足样本路径恒等式J=N⁻¹∫n(t)dt=N⁻¹Σ(C_i−r_i)。截断时累计积分只给出保留该必需任务历史的完成扩展下界；CELL ACTUAL MN/.6的176685 job-ms/200=883.425模型ms不是最终J、成功任务均值或惩罚分。三个CPU截断没有足够奖励数据，不虚构同类下界。

小型3任务合法M1锚点达到物理下界J=27，只对该实例有证书。200任务完整同信息因果最优未解；受限策略类、全知Oracle与可部署因果策略严格区分。反事实B标签来自一个配对外生实现及固定后续策略，不是条件期望最优Q。经典PPO、BC、残差回归及成对比较不是新理论贡献。

C可行支持在允许主机闲置的必要条件下成立，不是后验概率、精确剩余quota或Linux服务保证。已测71回调三个节点均完整相位支持，源码全支持路径回到普通SEPARATE评分；不同ACTUAL时刻的动作差异不能被直接归因为历史推断。具体静态推导及独立复核保留在research/v7/，不把经验结果推广为定理。


---

# V6最终裁决

实际MLP与3个PPO80训练及110普通评价已完成；当前方法NO-GO晋级，广义A-QN1 INCONCLUSIVE/非活动归档。无GO-CONFIRM/GO-SCALE，封存确认未打开。详细完整矩阵、原始证据路径与局限见[V6_REPORT.md](V6_REPORT.md)和research/v6/{learned_results_analysis,final_value_review_a,final_reliability_review_b}.md。

以下保留早期预登记/源码/运行中记录，未执行等字样为当时状态。

---

# V6 数学与解释边界（私有运行更新）

本轮没有新增已证明的原创定理。以下是样本路径恒等式、模型条件及有限合成对照的解释，不能包装为新的稳定性、竞争比、最优性或收敛保证。

设任务到达A_i、可用结果时刻C_i，n(t)=sum_i 1{A_i<=t<C_i}。完整排空时 J=(1/N) integral n(t)dt=(1/N)sum_i(C_i-A_i)。截至T的积分只给出截断下界，未完成任务的最终C_i未知；不能把其尾部代价置零。训练采用完整episode且gamma=1，累计奖励为-J/1000（模型毫秒换算为秒）；.95的GAE是经典的有偏低方差优势估计，不是原目标改成折扣目标。

V6理想供给模型统一host=1。周期cap Q=(20,30,40)CPU-ms/P=100ms与平滑Q/P有相同长期饱和潜在供给率；初始满桶、隐藏相位、报告、空闲与量化会改变有限窗口的有效执行量。这不是Linux最低服务保证，真实CFS还有层级/每CPU运行切片残留等机制。无线常数速率匹配Markov平稳算术均值.68倍基速，不代表每条轨迹或每次上传时长相等。

预登记交互 I_pi=J_pi(D)-J_pi(C)-J_pi(B)+J_pi(A)。固定4+1ms时钟的AVG_EFT在两条流上I=7.225/4.100模型ms/任务，说明这两个合成因素会交互影响该策略的结果；它不证明联合决策相对最优分解具有多少收益。ACTUAL_WALL的I还包括控制耗时引起的状态/动作变化。实际时钟减固定时钟也不是可直接相加的纯推理开销。

CPU_start_ms在FCFS出队时赋值，可能早于配额实际允许服务；ready到start为零不能证明没有节流等待。平滑模式reset_discarded_cpu为继承记账变量，不能解释为丢失的平滑物理服务。详见research/v6/factorial_analysis.md；仿真流时间本身不依赖该解释性统计。

尚无实现/运行完整同信息精确最优参考；不能声称简单策略接近因果最优。PPO/MLP训练成功也不提供算法最优、通用增益或TMC创新证明。所有训练与运行效果需由实际留出评估和独立审稿判定。

以下保留历史推导及其原证明状态。

---

# 理论状态

资源指示函数分解与单次取消δ界已由独立B复核。δ界仅对固定FCFS顺序、固定服务、无后续取消/自适应路由、无竞争网络或固定输出延迟的潜在完成时间成立。证明见research/model_and_prereg.md §4。实际deadline删除的任务没有完成时刻；不能把反事实C填成已完成。紧deadline反例说明任意小δ可改变分类，不能推出真实频率。上述为解释/正确性引理，无原创性主张。

对DGOLB物理p8，Director和全新独立Reviewer B分别目视核查。两个有限cost表分别否定“有限性必有纯NE/最佳响应终止”和“纯NE必为社会全局最优”的一般蕴涵；证明/表见research/THEORY_INHERITANCE_AUDIT.md。没有嵌入DGOLB特定成本、容量及更新式，因此特定算法无纯NE/循环/非最优仍INCONCLUSIVE。未认定其整个算法已被推翻。drop疑问仍未完成原域/代码核验。

没有NP-hardness、竞争比、regret、全局最优/收敛、移动系统稳定性的新定理。研究意义需要超越已知机制与模型事实，当前不具备投稿级理论贡献。


## 恢复E1的独立有限证书（非原创定理）
A的独立Analyst不调用原sim：对本地集合、remote上传全排列及两边缘路由枚举，n=3动作数Σ_k C(3,k)2^k k!=79。D1有local必miss，六remote序中最优(0,17)；D2含local各子集与六remote序都不能优于(0,18)。N0最早完成下界3+4=7。这仅认证冻结有限动作族，不能推出一般在线最优或区间承诺价值。完整证书reviews/recovery_A_analysis.md。
B的N0独立下界3+5=8，普通策略达到、one_step为9；D2两隐藏分支手推普通prior18、one_step20。因果belief参考递推在冻结有限状态/固定CPU纪律内正确，但与执行共享transition，不能充独立二次全模型实现。没有新理论保证或普适最优性主张。


## 条件均值压缩的解释引理（经典Jensen效应，独立复核GO）
给定同一公共历史，已有FCFS工作清空时间F取l/h、概率1−p/p，新任务固定输入到达u、服务c，且l<u<h。真实期望边缘完成De=(1−p)u+ph+c；点代入Dp=max(u,(1−p)l+ph)+c。J=De−Dp=min((1−p)(u−l),p(h−u))，最大p(1−p)(h−l)在u=E[F]；若F始终在u一侧则J=0。Dp<L<De时点策略选边缘但期望最优本地，例l=.05,h=.25,p=.5,u=.15,c=.1,L=.28，期望regret=.02。deadline版本须另看风险及tie，不能由均值证明lexmiss最优。
独立Theory Checker证书reviews/recovery_point_compression_theory.md。条件固定u/c、F不受当前任务影响且不能越过已有工作；随机相关(U,F)须联合模型。此经典max凸性不是原创定理，也不证明E2模型收益或MPC方法新颖；只提供可检验边界解释，未调整任何在线参数或策略。


## 两步rollout相对自身尾策略的经典保证（独立复核）
独立Theory Checker核源与手推：在完整有限先验belief、无cap截断且所有合法policy按期终止条件下，闭环两次发送rollout期望ΣC不大于自己的criticality-recovery尾策略μ。设R1为一次发送lookahead后接Vμ，R2为两次；R2≤R1≤Vμ。sending state上Tπ₂R1=R2，forced tick上为R1而非R2，均≤R1；有限后向归纳得Vπ₂≤R1≤Vμ。详证reviews/recovery_B_rollout_theory.md。
这是经典policy-improvement，不是新定理/对更强SRPT保证/逐样本支配/模型外保证。纠正旧作者提案“不能保证闭环优于尾策略”的过宽否定，旧原文保留、不改算法。浮点半整数费用和当前有限可终止族满足核查条件；新conditions需单独确认properness，不无条件推广。


## 恢复最终检查点（2026-12-04）
终审B独立重证有限properbelief下Vrollout≤Vcriticality尾，forcedtick上TπR1=R1而非R2；与先前独立证明一致。无对更强SRPT或reference的一般近似界、无新复杂度/稳定性定理。未来结构命题先推导后独立复核，不能把待证明agenda写为贡献。


## V3 independently reviewed structural inquiry
Sealed source-based admission theory: research/v3/theory_admission.md. Computation unlock is an ordinary precedence readiness/resource state in M0; no independent new state theorem is established. C3 hand exchange compares final-input recovery now versus one more upstream input under the same legal actions, explaining a conditional scheduling difference. It does not prove novelty or general optimality.

A1 proposed full joint weighted future-law plus one global within-object packet permutation quotient; the separate method Theory Reviewer found no value-preservation defect in the written definition. Absolute time, pending law, CPU identity and public observation partition must remain. Generic symmetry/belief-abstraction principles are mature. The technical pass is not a new general theorem or scalable-solver claim; exact code and incremental cost remain to be checked. Counterexamples to independent per-atom permutations and unsafe clock deletion are preserved in research/v3/method_theory_review_b.md.


V3 final: restricted exact equivalence accepted by source/theory reviewers; no novel general theorem established. Additional memo reuse is real on C2, with no live atom-support compression or net incremental CPU/memory benefit. Author declines substantive revision; preserve theory mapping as reference engineering, no scale or complexity guarantee.


## V4 independently checked elementary model boundary
OnefixedFIFOlocalproduction+encoder,oneupload,knownstarts,idleedge: r=bB+pM+pD+k; n(r)=first legalstart>=r; C=n(r)+u+pE. Anylawfulstart>=n(r); earlieststartattainsbound forstatedsingleobject/no-loss/noCPU-controlcontract. Handinstance r3/4 n3/7 C6/10. Withfixedpriorbusyedgeuntilq, C=max(n(r)+u,q)+pE; notageneralhiddenqueueformula. ReviewedindependentlyA/B. Ordinaryprecedence/calendar algebra, notnewtheorem/TMCinnovation, no softwareexperimentorworkflowfrequencyproof. Advancecopycounterfactual alsoadvancesauthorization, notpuregenerationcausality orfairbaseline.
# V5 independent analysis of the unexecuted exact-reference proposal

Independent report research/v5/terminal_theory_review.md (SHA4fb64ac8), read actual public law before other analyses. No E1 solver or reference evaluation was executed. A causal all-local policy has a conservative pathwise summed-flow upper bound180job-ms for the declared tiny support, including descriptor/command/fixed decision delay, local reports and at most40ms local application work. This is a feasibility bound, not an optimal policy or new theorem.

The proposed H=400ms argument was insufficient: one world with unfinished work costs at least H-25, but an EXPECTED-cost policy can incur that cost only rarely. A pathwise upper bound does not compare those expected costs. Conditional on a completely frozen finite-world law with minimum positive mass p_min, nonnegative costs and an appropriate deterministic policy class, p_min(H-25)>180 is a sufficient exclusion inequality. The proposed256 equiprobable worlds additionally requires explicit cross-component independence; current public JSON alone does not settle all of it. Do not silently assert that prior or claim H400 exactness. The old proposal is preserved in historical documents; the Designer's new amendment withdraws its sufficiency claim.

Reference remains INCONCLUSIVE/unimplemented/unapproved. This correction does not invalidate the separately passed C1/C2 physical traces or prohibit a separately gated mature-controller model study. The holding-integral identity and arithmetic bounds are classical/scoped analysis, not an original TMC theoretical contribution.
## V5 final checkpoint — 2026-12-04

No new V5 theorem established. Holding/flow identity and upper-cap versus lower-service distinction are classical; hidden zero host episodes give no positive deterministic service/hard-delay guarantee (finalReviewerB primary definitions). E1 H400 expected-optimum certificate remains invalid/unexecuted; p_min(H-25)>180 is conditional on frozen finite joint prior. Pairwise exact additivity is refuted, not every approximation. Fixed schedule equality is empirical on two streams, not optimality/theorem; one prefix fixture is not universal proof.

Earlier entries above are preserved history; old launch plans do not authorize new calls.


## V7 routine relaxed bound — independent proof review pending
For this single-worker ideal reset cap ONLY, work w/s requires d CPUms. In any interval lengtht, at most ceil(t/P)+1 reset budgets intersect, hence consumed service <=min(t,2Q+(Q/P)t). Therefore its execution duration >=max(d,max(0,d-2Q)P/Q). This is an optimistic upper-envelope inversion, NOT a minimum-service guarantee, and not asserted for arbitrary Linux CFS bursts/silos/hierarchy. Ignore report work/control/queues/fabric/propagation and use maximum realized physical uplink rate and constant downlink: remote flow lower bound b/Rmax+executionbound+o/Rdown; minimum over local w/s_l and remote destinations, then average across required tasks, remains a lower bound for the abstract nonstreaming, no-splitting model. Actual work/future path only enter this offline evaluator calculation, NEVER policy features. Loose gap does not imply reachable online improvement. Not a claimed original theorem. See results/v7/processed/optimistic_workload_bounds.json; no physical rollout occurred for this algebra.

## V7 temporal outer-set clarification — independent source derivation
The actual frozen C0 is the Fraction-interval implementation ec42ca109d69bd1dda0304900ff6e5b85736e6535bf3e83d84b30f67b31e8579, not an integer-bitset implementation. A Director task-description error was corrected before review; no nonexistent version is used as evidence. Fresh independent derivation in research/v7/temporal_outerset_theory_review.md shows outer containment of the true STATIC reset offset and credit under its stated frozen full-Q bootstrap/host1/single-executor/quantized-counter/reset-order conditions. Snapshot credit is before same-boundary reset, current credit after reset. Unknown arrivals/queue service can be relaxed by arbitrary idling, so lack of G/PBQ alone does not invalidate outer containment. It still prevents interpreting the set as an exact posterior/queue predictor and proves no flow benefit or real-Linux equivalence.

This is a code/model correctness derivation, not a newly claimed general scheduling theorem. API own_throttle_count counts ideal worker blocked rising edges; it is not Linux nr_periods (absent from the API) or an automatically interchangeable cpu.stat field. Both independent admission reports support investigating one narrow phase-support-conditioned Calendar/EFT adapter. Crev1 has not yet been adopted or executed; isolated source extraction and scoring/fallback correctness remain under separate review. Prior C0 replay results/limitations are retained.
