# V6最终运行状态：非活动诊断归档

本轮已实际执行，而非仅有方案。CPU-only MLP完整20epochs/100次梯度更新、320TRAIN样本；3个独立MaskedPPO各80episode，合计240episode/122526交互/3920更新。PPO2episode探针另有1024交互/32更新，MLP探针4更新，权重均未用于正式评价。均值/EWMA/ridge实际拟合。全部完整训练均成功，曲线与参数非零变化/最终权重/资源回执已核验。

20离线评分+23下游调用全部完成。MLP8条件与PPO1/3四条件都选择全部本地，PPO2四条件各有3个不利远程选择；没有MLP/PPO下游胜过ALL_LOCAL。Ridge聚合MAE62.954，MLP79.777，ZERO_FIT91.697模型ms；准确性收益未变成调度收益。训练成功与方法获得科研增益是两个独立结论。当前管线NO-GO晋级、广义问题INCONCLUSIVE，不证明RL普遍无效。

三训练副本同时变化初始化和训练轨迹，PPO测试只有DEV1一个世界×四条件；MLP仅1次完整拟合×2世界。80episode没有收敛证明。PPO回调含critic/记录，不是必要actor-only最低成本；短时CPU计时异常不能宣称零成本。没有修改已冻结的学习参数或扩动作。训练配置6/6、启动9/18、训练交互123550/100万，GPU0；确认预留未消费。

详细完整矩阵、原始证据路径与局限见[V6_REPORT.md](V6_REPORT.md)和research/v6/{learned_results_analysis,final_value_review_a,final_reliability_review_b}.md。

---

以下保留历史阶段记录，其状态不代表当前运行状态。

## 私有运行恢复：2026-12-05 实测更新

此前“尚未训练”为封存源码阶段的历史状态，保留如下。当前六项正确性检查已双独立原始数据审查通过；标准Masked PPO已实际完成2个episode、1024次训练交互、32次Adam更新，actor参数L2变化0.368190637、critic0.168880451。wait4实测22.633826 CPU秒、33.833314墙钟秒，峰值RSS324296704字节。探针仅证明真实训练发生及成本可行，不证明收敛、性能改进或创新；权重为evidence_only，不用于最终测试。训练配置/原始证据见results/v6/raw/V6_RESUME_PPO_PROBE_INIT_1。

完整训练将按探针成本一次性冻结80episode（4倍保守估计3621.41216 CPU秒/163840步，分别低于6000秒/240000步上限）。三个独立初始化，不按开发结果延长或调参；A/B成本探针不能保证C/D成本，运行器硬上限仍有效。48次普通评估、6CPU小时、5次训练启动和25万训练步确认预留保持关闭。新成果未获公开授权。

# V6：真实学习实验状态

**当前状态：实现草稿已形成，尚未拟合、训练或做运行成本探针。** 不以源码中的Adam/backward语句充当实际训练证据，不把服务器不可达当作强化学习无效。

监督路线：同一公开24维路线特征，小型32/16 ReLU MLP、20轮Adam，与均值、EWMA、ridge及零拟合EFT比较。标签只取实际选中且物理提交路线的“决策快照至可用结果”时长；未选路线没有反事实标签，未完成标签为null。完整轨迹按外生随机流分割，不能按相关任务随机拆分。部署使用NumPy冻结前向；真实成本必须包含特征构建、候选评分及共同上传规则。

强化学习路线：标准Masked PPO，24维路线共享64×64网络、独立16维全局critic，按批次自回归绑定全部合法待分配任务；所有对照同样可批量绑定。训练采用固定4+1模型毫秒；每episode完整排空后才更新，gamma=1，奖励为负未完成任务数积分除以40。零动作步也计交互，内部1ms微步另记，不把episode当成一步。训练要保留真实optimizer计数、参数变化、曲线和成本；探针权重不可冒充最终模型。

混合路线：用实际拟合的完成时间预测替代昂贵队列推演，再用共同argmin与合法性检查；预测误差小不等于系统流时间改善。不会模仿已失败的旧复杂日历并包装创新。

独立A/B审查支持这些成熟算法作为实际工具，不要求探针前完成论文原创性认证；但发现训练seed与四格轮换、零拟合离线接口需在数据采集前修复。脚本未经运行正确性认证。先核对Linux安装回执与资源，再做6个必要物理检查、1个旧仪器分析及真实训练成本探针。详见research/v6/{deep_learning,rl_learning,hybrid,preflight_review_a,preflight_review_b}.md。

新增预算单独见TRAINING_BUDGET.json；旧177/200保持不变。监督数据生成、每模型每离线场景、所有失败启动、独立seed均明确计数，训练配置、启动、episode与累计交互另计。封存确认未打开。

配置计费补充：PPO两episode探针与64episode完整训练的计划长度不同，按运行器逻辑应计为两配置。均值/EWMA/ridge/MLP加这两项共6配置，不能宣称还留有第7配置用于修订。实际训练长度须由成本探针决定并在正式启动前冻结；未用训练预算不是自动加额许可。


V6源码收尾：A/B已验证报告的接口/源码安全缺口修复；实际成本探针和学习训练仍0。普通数据轨迹关闭全微步trace以控制文件/内存，但保留完整决策、任务、workers、reports和进度；不改变物理机制。


## V7 actual foundation (not formal training)
20teacher parents COMPLETE,12fit/8heldoutsignal,2374paid public advances. D composite audit V7_D_MODEL_AUDIT_1 PASS8assertions, actualBC10/PPO4/critic4syntheticupdates, CPU5.750428s/RSS312049664B. Auditartifact AUDIT_ONLY_NOT_A_RESEARCH_MODEL.pt is forbidden deployment. C1literalconfig8c74d305 and new48dimownassociation schema frozen. FreshA/B readiness scopes only one real12ep costprefix, full240/triple-seed/scratch stillheld pending actualcost. V6weights/runs immutable, no oldPPO/MLPrescue.


## V7实际更新：完整有限反事实数据与同源续训
B：20个预登记父世界全部成功，389状态/1040独立分支；12拟合与8开发验证整世界隔离。所有分支数据仍是原配对未来下固定AVG后续策略的实现代价，不是期望最优Q，8开发世界不是最终确认集。正在独立原始数据/支持覆盖审查，未开始拟合。
D：C3_PREFIX12真实完成12完整200任务episode；20754环境推进，676 eligible Actor步骤，676 Critic步骤，BC60。数值修正仅改变Critic单位和损失尺度；环境物理奖励仍以模型ms定义。独立raw审查后批准的C3_TO100已在授权服务器运行，resume12到100且不重复BC。100为资源结算边界而非完整效能训练或选优点；当前无性能优越、收敛或可扩展性结论。

## V7 C3 cumulative100: first deployed curve, development only

The three preregistered FIXED_5MS actor-only evaluations all completed200required jobs. MN/.6:95.515ms, MN/.9:94.930ms, GRAY/.9:21.080ms mean all-task flow; seed IDs783974200425960/960675681931159/8714264879169262. All600 final routes were local/device_result, with zero uploaded application bytes or payload slots. This is observed deployment behavior at100, distinct from stochastic training entropy/action sampling; no cause or convergence claim follows. New evaluations used251advances,17.177841targetCPU seconds and.475515796runnerCPU seconds, billed3ordinary. Raw IDs V7_D_C3_CURVE100_MN06/MN09/GRAY09; independent reports research/v7/d_curve100_analysis.md and d_curve100_reliability.md. Historical same-world FIRST_AVG89.410ms is contextual only until exact reuse certification; full current matrix remains pending. No confidence interval/training-seed replication/independent confirmation is supplied by these3development worlds. Principal240unchanged, resource100→120active, no efficacy stopping/retuning.

## Recorded deployment-work timing at100 (not ACTUAL physical results)
Independent review d_curve100_timing_review.md verifies all251recorded controller rows. Inclusive callback wall-time medians are10.903191/11.336841/18.4452655ms for MN/.6, MN/.9, GRAY/.9. These measurements include observation/public bridge, features, actor/action work AND any performed late validation already added to the inherited record; separate late-validation times are diagnostic subsets and must not be added again. Timing fields do not isolate NN forward time. First callback is not model/artifact loading and may have an empty action head. Recorded zero substage CPU samples do not establish zero work or nanosecond CPU precision. All task-flow values from these runs still use FIXED4+1; ACTUAL net-benefit requires fresh physical evaluation, never subtraction/relabeling. Two terminal late-validation records are missing because tasks finished first; they remain missing, not zero-filled.
