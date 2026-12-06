# C 相位外集接入 Calendar：独立 primary 查新

2026-12-07；Literature Agent；SOURCE/LITERATURE ONLY。结论：**当前应按成熟 Calendar/EFT 的历史信息适配与消融归类；尚未建立独立新算法贡献。** 有条件外覆盖与一般预测有实质信息差别，但“集合过滤”“周期资源”“预测辅助卸载”各自已有成熟来源。有限检索没有找到完全相同的信息契约组合，不能据此宣称首次，更不能以 Linux 与抽象模型的字段差异制造创新。本报告不批准实现、rev1、实验或研究晋级。

## 单独核查一：范围、证据等级与检索边界

已读本项目 AGENTS.md、temporal_revision_triage.md、temporal_outerset_theory_review.md；仅定向读 MODEL_V7.md 的 CPU/public observation 段、SYSTEM_EVIDENCE.md 的 CPU/Linux 段，以及 simulator/v5_kernel.py:314–340 的 blocked 生产者片段。未读 B/D 方法设计，未读任何 sealed/reserved payload、raw 或模型标签；未运行、导入模型、physics、filter、replay、训练或测试；未访问服务器。只写本文件。阅读/工具成本未完整计量，不声称 CPU 为零。

以下 FULL_TEXT 表示正文全读，PARTIAL_FULL_TEXT 表示实际读过指定正文段落，ABSTRACT 表示仅摘要，METADATA 表示仅题录；INFERENCE 为本人跨来源推断。此次没有论文被标为 FULL_TEXT。HTML 使用章节/式号与本次网页行定位，PDF 使用论文页码；这些不是全文访问声明。

检索窗口重点为 2024–2026（截至本次日期），另追溯经典文献。实际公开检索词包括 `mobile edge computing task offloading CPU quota prediction resource availability 2024 2025`、`CPU quota offloading`、`quota-aware offloading`、`offloading CFS quota scheduling 2024 2025 2026`、`periodic resource model unknown phase resource supply bound function identification`、`periodic phase set-membership identification`、`network calculus service curve estimation passive measurements periodic service`。另按已知论文原题追溯。未把本项目源码、数据、候选名称或未发表公式传到搜索引擎。

检索限制：这是有边界的 primary 筛查，未覆盖付费数据库全部引文图。没有核实到三篇“未知重置相位 + 量化累计 usage + 任意 idling + 部分识别 + MEC EFT”完全同契约研究；下面三篇是实际核读正文的最近**信息利用/决策接口**对手，并明确其模型差别，不能冒充三篇直接先占该窄组合的论文。

## 单独核查二：近三年最接近的三篇 primary 正文比较

|原始研究与实际阅读|模型、信息、动作、机制|与当前窄 C 的覆盖与差别|
|---|---|---|
|Muhammad Sohaib, Sang-Woon Jeon, Wei Yu, **Hybrid Online–Offline Learning for Task Offloading in Mobile Edge Computing Systems**, arXiv:2402.11743v2，2024-02-27。**PARTIAL_FULL_TEXT**：II-B、II-C、III-A、III-B，HTML 123–245，式(9)–(20)、Algorithm 1。[作者 primary 全文](https://arxiv.org/html/2402.11743v2)|多用户多服务器；CPU 能力是分段更新的时变函数，FIFO 排队。报告当前/历史 CPU 能力、已分配 CPU 工作量、任务及链路信息。离线监督 DNN 预测完成延迟，服务器延迟排名及过去动作送入在线 DQN，选本地/边缘。|明确覆盖“利用历史 CPU 信息预测延迟，随后改变卸载”的宽贡献。其输入直接含能力历史与当前队列工作量；所读段落没有当前 C 的稀疏累计计数约束与确定性相位外集。C 信息更弱、输出是集合，但这不自动使其优于 DNN。不能把该方法原样置于 C 的 API 后再称公平比较。|
|Sawsan Ali Hamid, Yassine Boujelben, Faouzi Zarai, **Exploiting and Mitigating Staleness in Distributed Edge Offloading via Predictive Load Awareness**, *Network* 6(3):69，2026-08-28，doi:10.3390/network6030069。**PARTIAL_FULL_TEXT**：3.1–3.5、4.1–4.5，HTML 225–441，式(1)–(19)。[期刊 primary 正文](https://www.mdpi.com/2673-8732/6/3/69)|玩家需求汇成服务器 load；周期广播经随机延迟到达。PDASS 用收到的历史 load 作 EWM、标量随机游走 Kalman 或滚窗 AR，再按延迟/负载 QoE 成本进行异步迁移；计算迁移后的负载。|最直接占据“延迟资源反馈 + 轻量历史估计 + 分布式选择”。它预测的是分配负载，目标不是有限任务全 flow，动作含迁移；不是未知 quota reset。EWM/Kalman/AR 因此是成熟估计类别，文中收益不能转移为 C 的预期收益。|
|Wen Chen, Sibin Liu, Yuxiao Yang, Wenjing Hu, Jinming Yu, **Dynamic Edge Loading Balancing with Edge Node Activity Prediction and Accelerating the Model Convergence**, *Sensors* 25(5):1491，2025-02-28，doi:10.3390/s25051491。**PARTIAL_FULL_TEXT**：3.1–3.3、5/Algorithm 1 中活动预测与动作段，HTML 222–312、476–508。[期刊 primary 正文](https://www.mdpi.com/1424-8220/25/5/1491)|多用户多边缘；任务传输/计算 FIFO 队列，计算时间为需求除分配算力。LSTM 根据历史负载预测节点活动，结合 DRL 选卸载、资源分配；设备交换卸载任务信息。|进一步覆盖 history→隐藏当前活动预测→卸载/分配。所读模型并非按未知相位重置的 Q/P 上限；也无量化计数 outer containment。其通信、训练及资源控制权比当前 C 更大，应作近工作映射，不能直接用不同权利的结果宣称击败。|

三篇共同否定“历史可改善卸载”作为独立新颖性；三篇均未在所读段落给出当前 C 的特定 containment 结论。这是 **PARTIAL_FULL_TEXT 范围内的区分**，不是全文排除证明。以上不转述其数值收益，也不评价实验可信度或论文录用概率。

## 单独核查三：quota 关键词的真实近工作与误匹配

Minh-Ngoc Tran, Younghan Kim，**Hybrid Resource Quota Scaling for Kubernetes-Based Edge Computing Systems**，*Electronics* 14(16):3308，2025-08-20，doi:10.3390/electronics14163308。**PARTIAL_FULL_TEXT**：Introduction、3.3、3.4，HTML 157–172、240–290、Algorithms 1–2。[期刊 primary 正文](https://www.mdpi.com/2079-9292/14/16/3308)。它根据预测需求、集群资源及部署失败，调整联邦 namespace quota、启停 worker；该 quota 属于部署/资源额度管理。它不是从累计 CPU usage 识别固定 100ms 周期内余额或 reset offset，且其动作可以改变资源。仅因题名同时含 edge/quota，不能把它当直接先占，也不能称“quota-aware 是空白”。

直接检索 CPU quota/CFS/offloading 未得到已核实正文的更贴近 2024–2026 论文。结果包含云账户 vCPU 数量配额、网络流量配额和非 primary 页面，均未充作证据。该访问/查全限制必须保留；不等价于“近三年没有 CPU quota-aware MEC”。

## 单独核查四：经典 periodic resource / SBF / 系统辨识的先占范围

1. **周期资源与完成时间换算已经成熟。** Insik Shin, Insup Lee，**Compositional Real-Time Scheduling Framework with Periodic Model**，*ACM TECS* 7(3), Article 30，2008，doi:10.1145/1347375.1347383。**PARTIAL_FULL_TEXT**：论文 30:6 的 resource supply 定义、30:9–30:10 的 §3、式(2)–(6)，以及 30:11 开头 EDF 条件。[作者 primary PDF](https://www.cis.upenn.edu/~lee/09cis480/papers/08April-ACM-TECS-ShinLee.pdf)。该工作用周期和分配时间抽象资源，给 SBF 与 service-time bound；2003 RTSS 的 **Periodic Resource Model for Compositional Real-Time Guarantees** 为前身，本次对 2003 原文仅 **METADATA**，不冒称已读。周期可用性、最坏 blackout、从供给量到时间边界本身不是 C 新贡献。这里的供给承诺与 Linux 的最高消费额度不同，不能把其 SBF 保证直接套入 quota ceiling。
2. **bounded-error 可行集/outer bound 不是新范式。** H. Piet-Lahanier, E. Walter，**Exact recursive characterization of feasible parameter sets in the linear case**，*Mathematics and Computers in Simulation* 32(5–6):495–504，1990，doi:10.1016/0378-4754(90)90005-4，**ABSTRACT**：[publisher primary 摘要](https://www.sciencedirect.com/science/article/pii/0378475490900054)。摘要明确以数据、上下误差界与结构一致的全部参数集合为目标。E. Walter, H. Piet-Lahanier，**Estimation of parameter bounds from bounded-error data: a survey**，同刊 32(5–6):449–468，1990，doi:10.1016/0378-4754(90)90002-Z，**METADATA**：[publisher 页面](https://www.sciencedirect.com/science/article/pii/037847549090002Z)，直接打开失败；第三方镜像不用于 technical 结论。不能声称已核对其全部 nonlinear/interval 算法与 C 等价。
3. **累计轨迹→服务推断已有直接系统理论。** Jörg Liebeherr, Markus Fidler, Shahrokh Valaee，**A System Theoretic Approach to Bandwidth Estimation**，arXiv:0801.0455（2008 预印本）。**PARTIAL_FULL_TEXT**：时钟 offset 段、§V-A、Lemma 1、式(8)–(10)、被动测量局限，HTML 170–264。[作者 primary HTML](https://arxiv.org/html/0801.0455)。其 min-plus 线性假设下，从累计 arrival/departure 反卷积服务；低激励限制识别，非线性时结论受限。它不是 quota 相位估计，却足以要求 C 交代 idle/低激励/时钟与模型类。仅 usage 没有完整 arrival/departure、且 cap 是需求相关时，不能直接照搬其服务保证。

**INFERENCE：** 当前按有限 phi 枚举、用合法计数误差界保留可行辅助 credit 区间，再投影到 phase support，是成熟 set-membership 思路在已知重置系统中的具体实现。特定边界/量化 containment 推导可能是有用的技术说明或适配贡献；仅“有归纳证明”不把成熟方法自动变成新算法。上述经典文献并未被证明逐式覆盖当前 Fraction 实现，本报告也不声称存在一篇完全相同的论文。

## 单独核查五：真实 Linux 计数器不能代替模型 blocked 上升沿

本次实际读过 **PARTIAL_FULL_TEXT** 的 [Linux CFS bandwidth 官方文档](https://docs.kernel.org/scheduler/sched-bwc.html)：mechanism、Statistics、Hierarchy、Quota caveats（网页 8–12、66–106）；[cgroup-v2 CPU 接口](https://docs.kernel.org/admin-guide/cgroup-v2.html) 的 cpu.stat（528–547）。Q/P 是带宽上限，runtime 经 per-CPU slice 分发，祖先可限制子组，残留 slice 使理想 reset bucket 并非真实 CFS。usage 不是余额寄存器。

为避免仅凭文档名称推断，又读 **PARTIAL_FULL_TEXT** 的固定版本 [Linux v6.12 fair.c](https://raw.githubusercontent.com/torvalds/linux/v6.12/kernel/sched/fair.c)：`do_sched_cfs_period_timer`，行5881–5935；`start_cfs_bandwidth` 6187–6196。`nr_periods += overrun`；有 throttled runqueue 时才走 `nr_throttled += overrun`；idle 且无 throttled runqueue 可停 timer。**INFERENCE：** 不能无条件用墙钟整除公式恢复 nr_periods，更不能把 nr_throttled 当任意 blocked false→true 次数。v6.12 是此次核读版本，不表示服务器正在用它。

本地 `_serve_cpu` 的 own_throttle_count 恰为“record 非空、edge ideal_bucket、bucket==0”从 false→true 的次数；own_throttle_ms 累计这种 slot。独立理论审阅指出 count 当前只作一致性审计，不参与逐 phi 淘汰。冻结 API 无 nr_periods；不得通过私人 completed_periods、report sequence 或适配器补造。这些不一致削弱 Linux 移植外推；不是 C 的文献创新证据。

## 单独核查六：已覆盖、可能窄空间与最简单成熟对手

|拟主张|本次判断|尚需证据|
|---|---|---|
|“周期配额/CPU历史辅助卸载”|宽主张已有上述 primary 及经典体系覆盖|不能作为当前独立贡献|
|“不确定性集合而非点预测”|set-membership 范式成熟|只能主张具体信息约束下的适配与必要证明|
|“稀疏量化累计 usage、付费延迟时间戳、任意 idling 下，保真 phase 外集支持现有 EFT”|**可能的窄适配空间；INCONCLUSIVE**。已读近作未逐项同构，未证明首次|需精确信息契约、可识别性限制、与普通 history-calendar 的闭环差异及实际成本|
|“真实 Linux 剩余预算/相位重建”|当前未支持|内核版本/层级/切片与实际测量契约；本报告不请求新增部署实验|
|“更窄集合必更好、survivor 等权是后验”|不成立为现有证据结论|集合没有概率似然；覆盖不推出期望 EFT 或全 flow 改善|

最先挑战者是**既有同历史 Calendar/EFT**：同公共处理/上传/债务/arrival proxy，仅把 support 恢复为全相位；这比复制复杂 DNN 更直接隔离 C 的增量。其次为固定 EWMA 的 usage 差分服务代理接同一 EFT，以及普通 AVG-EFT。usage rate 混合 idle 与供给，应把它称经验代理，不能宣称真实 capacity；alpha/下界必须事前固定，不能按新结果挑优。若需更强历史挑战，普通周期点拟合/多候选 calendar 也是成熟类别，但不得因此擅自新增一条方法路线或扩大执行额度。

原始研究中的 DNN/LSTM/PDASS 是相关参考，不是当前最便宜、同权利的首轮对手。复制它们时必须匹配信息、动作和训练/通信成本；直接拿它们的公开数值作本项目 superiority 比较无效。

## 最低验证价值与六项交付

1. **覆盖主张：** 只评估 C0 support 对成熟 Calendar 的历史信息增量；不涵盖完整 PBQ、精确预算、通用最优卸载或 Linux 部署。
2. **剩余空间：** 若部分可识别相位确实导致非 tie 排序变化，并在包含过滤成本后改善全任务 flow，可以保留有意义的成熟技术适配贡献。当前文献证据不排除它，也不认证它。
3. **技术/模型缺陷：** ideal reset 与 CFS 不同；部分识别不等于唯一恢复；等权不等于 posterior；低激励可能使信息无用。独立理论报告的条件性 containment 不能换成价值证明。
4. **解决证据：** 首先 source-only 核对唯一 support 注入点、全支持等价、同因果信息与空集规则；由他人独立审查。该检查仍不需要新模型计算。
5. **最便宜验证：** 若 Director 以后另行放行，预先冻结同世界 C-support 与全相位 Calendar 两臂即可首先辨别增量；记录相位删减→score/rank margin→非 tie 动作→全 flow 与 ACTUAL 总成本。若仅比 AVG 好而不胜 Calendar，价值属于成熟 Calendar；仅集合缩小或预测 MAE 好不算调度收益。此处只说明证据价值，**不授权运行、不规定追加额度**。
6. **当前阶段建议：** 文献层面 **INCONCLUSIVE（窄适配价值），REVISE（主张与对照封口）**；不认定新算法，不作自我准入或执行批准。若独立门要求当前必须已具新机制，现有材料不满足；若允许成熟适配探索，本查新未提供一票否决整个 temporal 方向的依据。

本报告保留访问不足与未找到完全同契约工作的限制，不估计 TMC 录用概率。
