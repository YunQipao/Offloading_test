# V6最终运行状态：非活动诊断归档

V6实际六项检查已双独立原始审查通过，三组legacy/stepper投影逐字节相同。PATH本地任务release10/descriptor12/invoke20/apply25/ready与CPU出队27/完成37/flow27/CPU消耗10；奖励holding恒等式与故意截断保留均核验。STALL只覆盖真实任务活动之前的零宿主/零无线路径，非任意执行中断证明。

随后12数据+48基线+23学习物理评价全量任务守恒/完成holding身份与配置来源核验，20准确性调用不另跑物理环境。未发现未来信息/目标/资源阻断。已知统计语义限制：CPU_start是出队前资源检查；smooth reset_discard不代表损失服务；小粒度CPU_ns零值/超过wall不作为精确成本，wall推进/整体wait4分别报告。无新模型修复或无关基础设施重复测试。

详细完整矩阵、原始证据路径与局限见[V6_REPORT.md](V6_REPORT.md)和research/v6/{learned_results_analysis,final_value_review_a,final_reliability_review_b}.md。

---

以下保留历史阶段记录，其状态不代表当前运行状态。

# 有限核查状态：已执行、局部GO

2026-12-03，C01 raw ID20261203T134356-f6dbe1f0。冻结源码fdbe576（集成main13cbfd5），17event+7CPU-reference=24子评估，11检查入口全部通过。配置hash1c30bddea3a2ab5765f0033057e55bce60fdd2d59895197065a9607a9c8f7a15；实际code manifest174ae068531026435a75a6d52fa07e0c4327e0805c91a3bfa4e7215073613139。完整源码副本、配置、rusage、失败日志和每个子ID在raw/registry中。

执行前独立model B逐fixture手算检查；执行后全新Analyst和Reviewer B再次raw-first核查。局部GO仅指声明的固定病例与CPU参考/容量检查。代码作者没有运行后自行认定科学假设成立。CPU参考由同一Engineer编写、算法结构不同；独立作者级参考实现尚无，网络主要由独立手算对账。

静态审查在首次执行前修复了传播字段、同刻取消/交付预期、ID tie、严格相等、配置deepcopy、失败trace保存和runner payload接口。没有根据性能结果调整门槛。ordinary失败保留部分轨迹；强杀/突然断电的完整恢复未动态验证。

E019/E020有t3双worker自然释放轨迹，但未覆盖双槽同刻释放后两个等待队列的dispatch及其独立CPU参考。R03/R04的128集合、完整byte效用标签、partial-storage守恒、所有异常路径、真实无线/移动负载、源端在途信用和策略性能仍UNRUN/INCONCLUSIVE。无“整个仿真器已证明正确”的结论。

独立最终审稿要求修正的过期状态已在当前STATE/DASHBOARD/DATASETS/本文件更新；原历史快照及审稿原文保持不变，便于追溯。


## 恢复E1新增限定审核
A12源3f103e4（仅A执行），B12正时长源22ea4209；raw-first独立Analyst核哈希/任务/链路/CPU守恒与因果时序。A独立解析全动作证书，B独立三配置手推/负控下界。B instant receipt物理缺陷在首次B运行前已修复，原源快照保留。四singleton导致两正常恢复完全相同已披露。此GO仅限24固定E1，不自动批准未来online或多块代码。新8micro是新增契约验证，不重复旧C01。


## 在线49306ff动态审核
8新契约E1成功＋Analyst独立raw手算、全部24E2逐事件CPU/网络/反馈/30任务闭合通过；source/config/identity和外生随机流配对一致。GO限当前有序到达/固定反馈延迟/有限场景代理；真实系统净收益因规划时延代理未闭合，不能声称动态正确性审核证明科学假设。


## 恢复最终检查点（2026-12-04）
终审对24确认的456raw哈希、源依赖/身份、全部事件与封存设计/原registry字节前缀复核通过；初始模型/算法函数冻结。共同transition的ref不是独立第二个最优求解器证明。GO仅有限域，实际冷规划/控制/硬件接口尚未验证。


## V3 targeted inheritance and adapter review
Frozen D0 physical kernel hash unchanged. Existing infrastructure/physics checks inherited; no unrelated infrastructure reruns. Two fresh static exact-source reviews verified new CAL/QECT adapter causal branching, global legality, same uniform posterior, cost accounting, strict whitelist, one actual executor and total caps. Eight scientific diagnostics provide completed self-consistency checks between exact charge and per-branch physical completion, not independent proof of arbitrary new simulator models. Raw-first independent reliability review remains required for conclusions.
# V5 two actual scripted trace checks

Static source gates: research/v5/kernel_source_review_a.md and kernel_source_review_b.md. Frozen source manifest3d3efbca; exact C1/C2 keys1b58120c/5188b7f0. Actual controlled runs20261204T085924-ea2c7c86 and20261204T085950-f5083ae8 both succeeded with all nested assertions and one physical call each. Holding sums39/31 match independent hand tables, including prospectively corrected C2 readiness6/8. Raw histories/source/config/resources preserved append-only. This is evidence for exactly these two deterministic paths, not all-case correctness.

New variable-rate/host generators, practical forecast/baseline interfaces, source changes, finite-buffer saturation and any exact policy solver require targeted new source/config review and appropriate validation. Do not repeat unrelated inherited infrastructure tests. Proposed E1 H400 certificate is not validated: a per-world all-local upper bound alone does not exclude a causal policy with an expensive rare branch from minimizing EXPECTED flow. No exact E1 result exists. Independent theory review is required before any exactness label or solver call.
## V5 final checkpoint — 2026-12-04

C1/C2 hand/physical checks passed; preserved ACK timing erratum and one artificial two-implementation prefix fixture are scoped correctness evidence, not general proofs. All20E2 source/config/raw/call/holding-flow/worker-work/clock audits passed,700 recorded raw-file hashes checked. Commit requires validated_action and apply_ms<end_ms; pending costs retained, late wall not double-added. No full per-slot trace, real Linux/network fidelity, exact-optimality or universal simulator certificate.

Earlier entries above are preserved history; old launch plans do not authorize new calls.
