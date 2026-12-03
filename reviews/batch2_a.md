# 第二批独立 Reviewer A：原创性与研究价值筛选

审查日期：2026-12-03。对象为最终 `ideas_batch2a.md`（A1–A4）和 `ideas_batch2b.md`（B1–B4）。审查者未参与创意生成，先按主题独立检索，再读候选；没有运行实验、启动服务器、改 raw 或候选文件、派生代理。本报告只写当前文件。第一批报告仅用于理解已经否定的重复机制及统一评分，未将第一批失败作为第二批的否定证据。

**本批 GO for validation：0/8；GO for TMC 科研主线：0/8；GO for submission：0/8。** 这是当前投入决策，不是八个假设均被证伪。最值得补只读证据的是 B2、B1、B3；其余方向也保留明确未决问题。“最多三项”不是应当填满的名额。A4 的无线闭环最贴 TMC，但当前资源不足；B2 最容易在 CPU 上做出正结果，也最容易只重现 DAG 排程常识。

阅读标记：**F局部**＝取得可解析原文并核读列明部分；**A**＝原始摘要；**D**＝官方机制文档；**索引正文**＝搜索服务显示原始正文段落，但整页打开失败。它弱于直接全文。F局部不表示全文逐行阅读，A/索引正文不用于断言某机制不存在。以下没有给录用概率，也没有把候选自己的预设百分比当作实测。

## 六维评分

权重严格为创新0.25、重要性0.20、深度0.20、可行性0.15、TMC契合0.15、清晰度0.05；各1–5，高分较好。创新分评目前证据支持的区别，深度分评值得追求的实质深度，非已经完成的定理；可行性含当前设备、数据与权限限制。没有额外设置总分录取线。

| 候选 | 创新 | 重要 | 深度 | 可行 | TMC | 清晰 | 加权/5 | 当前裁决 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| A1 数值决策执行契约 | 2 | 3 | 4 | 2 | 3 | 4 | 2.85 | REVISE；移动需求/自然分歧未定，不验证 |
| A2 派生撤回负债与放置 | 2 | 4 | 4 | 2 | 2 | 4 | 2.90 | REVISE；业务与MEC增量未定，不验证 |
| A3 实际输入计划预检 | 2 | 3 | 3 | 3 | 3 | 4 | 2.80 | REVISE；高度可能是既有runtime接口集成，不验证 |
| A4 上传反作用于无线感知 | 2 | 4 | 4 | 1 | 5 | 4 | 3.20 | 当前资源下NO-GO主验证；科学假设INCONCLUSIVE |
| B1 客户端冻结与完成可见性 | 2 | 4 | 3 | 2 | 5 | 5 | 3.20 | REVISE；规范后台API之后的剩余损失未定 |
| B2 CPU解锁驱动输入传输 | 2 | 4 | 4 | 3 | 4 | 4 | 3.35 | REVISE；先有真实应用依赖证据，不验证 |
| B3 quota时间结构与卸载 | 2 | 4 | 4 | 3 | 3 | 4 | 3.20 | REVISE；真实edge配额及信号价值未定 |
| B4 effect恢复边界与分割 | 2 | 4 | 4 | 3 | 3 | 4 | 3.20 | REVISE；成熟机制组合之外的区别未定 |

“清晰”高分说明作者准确承认了问题和停止条件，不会自动提高创新分。B1/A4移动契合高，也不能抵消缺少手机/无线因果证据。

## 五类风险

| 候选 | 撞车风险 | 模型风险 | 假设真实性风险 | 理论风险 | 复现风险 |
|---|---|---|---|---|---|
| A1 | 很高：CoMPAQt、LLM-42、跨平台数值研究 | 高：参考一致≠正确；经验ε≠证明界 | 高：自然CPU离散分歧可能罕见 | 高：只剩margin引理/纠正成本加网络 | 高：两个真实栈与可用界未落实 |
| A2 | 很高：lineage遗忘、DELF、失效协议 | 高：闭包删除/独立来源重算语义 | 很高：无目标业务撤回trace/期限 | 高：在线放置可能只是已知失效成本优化 | 高：真实DAG、撤回率与清除成本缺失 |
| A3 | 很高：GetCapability、shape检查、分桶 | 高：metadata形状与值依赖混淆 | 高：成熟admission是否已阻止失败 | 中高：不可判定常识或查表容易被包装 | 中高：CPU不能代理专有NPU回退成本 |
| A4 | 很高：SenCom、ISCC、非均匀采样修复 | 很高：上传可增加CSI；因果掩码难识别 | 高：匹配拓扑与短任务损失未知 | 高：自选信息代理可能循环论证 | 很高：匹配trace/CSI硬件均未落实 |
| B1 | 高：Android后台API、完成契约、切回优化 | 高：用户返回等待与用户可消费时点定义 | 高：目标CPU任务是否跨冻结窗口 | 高：缺OS保底供给，不能给硬保证 | 高：多Android/OEM设备与真实操作trace |
| B2 | 很高：SDTS、QUIC依赖、coflow、DAG | 高：暴露的动态信息可能只是标准优先级 | 高：真实任务能否部分输入到齐即启动 | 高：弱排序反例易，在线实质新界难 | 中高：CPU能复现，真实输入解锁/qlog仍缺 |
| B3 | 很高：periodic supply、CFS、SoCC25、NSDI26 | 很高：quota上界被误当保底；相位伪精确 | 高：目标edge真实限额普及度未知 | 高：只有上界时无一般完成上界 | 中高：父quota、并发、telemetry权限与开销 |
| B4 | 很高：RIFL、Beldi/Boki、CloneCloud | 很高：effect与日志原子性/可恢复adapter | 高：真实应用effect密度与CPU收益未知 | 高：已有不可能性与受约束分割再组合 | 中高：小状态机容易，移动收益和适配成本难 |

## 重点比较一：B2 输入传输解锁

这是本批相对最高分，原因是可观察动作、可靠性约束和端到端目标明确；不意味着已经找到新问题。独立检索补出的 SDTS 是候选必须处理的直接卸载近邻，不能只用网页传输和coflow对比。

| 真实近邻与阅读层级 | 已直接覆盖 | 尚未据此排尽的差别 |
|---|---|---|
| Lou等，**Startup-Aware Dependent Task Scheduling With Bandwidth Constraints in Edge Computing**，TMC 2024，F局部：§IV、式(3)、§V | 显式依赖数据传输完成后才能启动CPU任务；联合启动、传输、执行和有限并行度，以应用makespan为目标。[作者原文](https://www.zhiqingtang.com/wp-content/uploads/2024/01/TMC2024.pdf) | 图预先给定、链路时间模型与候选在线可靠QUIC不同；但“为解锁CPU安排传输”已不是新结构。 |
| Wang/Gao/Xu，**A Multipath QUIC Scheduler for Mobile HTTP/2**，APNet 2019，F局部：§2、§3.1、§5 | 使用依赖树、流大小和优先级改变流交付顺序，协调ACK路径，并讨论移动带宽估计问题。[作者原文](https://ceca.pku.edu.cn/docs/20190924084555460396.pdf) | 它没有据所读部分给CPU阶段联合排程；不能把HTTP对象改名计算输入就视作新机制。 |
| **Multi-Source Coflow Scheduling in Collaborative Edge Computing with Multihop Network**，2024，F局部：§II假设及目标 | 已在edge联合来源和流顺序；原文明确静态参数已知、无线动态留待后续。[作者原文](https://arxiv.org/html/2405.19136v1) | 目标是coflow完成，不能据此断言所有动态任务解锁已解决；候选也不能仅用“在线”一词证明足够创新。 |

**REVISE，不进入验证。** 先要两个可指认的现有CPU工作流：输入对象、语义上最早ready条件、阶段CPU量、无需改语义即可提前执行，及正常runtime如何暴露它。录音+词典例子尚不是这类证据。若普通“动态critical-path优先级＋标准QUIC接口”已表达全部动作，研究机制剩余空间很小。即使能构造SRPT不如任务感知的两流反例，也只证明流目标与任务目标不同；SDTS已使这种动机不能单独支撑新意。真正未决的是不确定链路/执行时间下，需要何种额外信息以及其净收益，而非多写一个调度器。

## 重点比较二：B1 Android冻结与完成可见性

| 真实近邻与阅读层级 | 已直接覆盖 | 尚未据此排尽的差别 |
|---|---|---|
| **AOSP Cached apps freezer / Handle cached and frozen apps**，D：机制正文、callback策略 | 进程冻结、socket终止、冻结回调积压/过时均有官方说明；Android16已有冻结状态回调，官方还给drop/latest/all缓冲策略。[freezer](https://source.android.com/docs/core/perf/cached-apps-freezer)、[Binder处理](https://source.android.com/docs/core/architecture/ipc/binder-freezer) | 这证明机制和现成处理存在，没有量化卸载任务损失，亦不能把Binder本地回调行为直接等同网络RPC。 |
| **WorkManager long-running workers**，D：正文及Android16 note | 持久任务、前台服务与通知、job quota问题及适用替代API均已有规范路径。[官方说明](https://developer.android.com/develop/background-work/background-tasks/persistent/how-to/long-running) | 正确使用后是否仍需要位置/持久化时点联合选择未定。不能由cached socket关闭推断合法后台worker也必定相同。 |
| Challa等，**MemSaver**，ICPE 2024，F局部：摘要、引言 | Android后台内存治理与用户切回体验已有实证及优化。[原文](https://research.spec.org/icpe_proceedings/2024/proceedings/p267.pdf) | 其内存页/杀进程问题不等同冻结导致远端结果延迟；可说明“用户切回才是体验指标”并非新的评价思想。 |
| Cuervo等，**MAUI**，MobiSys2010，A＋引言 | 已有动态方法级卸载、网络和CPU成本、端到端设备能耗目标。[原文](https://www.microsoft.com/en-us/research/wp-content/uploads/2010/06/maui.pdf) | 无法由2010工作认定现代Android执行窗口已解决，但新增窗口必须贡献超过一个API选择表。 |

**REVISE，不进入验证。** B1具有明确现代平台事实，优于仅凭泛化模型编动机。但目前无法区分“本应使用后台框架的实现bug”“正常返回拉取已足够”“真正需要新增卸载控制”。应先只读锁定真实应用和合法API矩阵，确认目标任务跨10秒尺度、通知预算允许什么、现有结果持久化怎么做。没有多版本设备时，不批准桌面随机vacation队列代替问题验证。若只收集API行为，可保留工程知识，不升级科研GO。

## 重点比较三：B3 配额时间结构

| 真实近邻与阅读层级 | 已直接覆盖 | 尚未据此排尽的差别 |
|---|---|---|
| **Linux CFS Bandwidth Control**，D：period/quota、hierarchy、slice caveats | 预算按周期补充，耗尽后throttle；父quota可阻塞子组，CPU本地slice也使余额复杂。[官方原文](https://docs.kernel.org/scheduler/sched-bwc.html) | 明确反驳恒速vCPU近似，但没有替候选建立租户可用的相位估计。 |
| Shetty等，**CPU-Limits kill Performance**，SoCC2025，F局部：§2–3、Fig.2 | 直接画出请求在100ms预算内被截断、队列积累与尾延迟影响；发现配额非恒速或到达位置影响请求完成已非新发现。[作者原文](https://sarthak-chakraborty.github.io/publications/YAAS_SoCC25.pdf) | 论文主要针对云资源控制，不能据此说无管理权限的移动卸载已解决；但“加本地备选”本身也未构成新结构。 |
| Hall等，**Harvesting Spare CPU Resources in Container Systems**，NSDI2026，F局部：§2.1、Fig.2及系统贡献 | 分析cgroup按时间分割不足以保护短尾延迟，并通过内核/Kubernetes机制保护容器与收获空闲核。[原文](https://www.usenix.org/system/files/nsdi26-hall.pdf) | 候选限制不修改宿主，部署范围不同；权限受限是合理约束，尚不是原创机制。 |
| Shin/Lee，**Periodic Resource Model for Compositional Real-Time Guarantees**，RTSS2003；TECS2008扩展，A＋索引正文：供给模型、§2–3 | 周期资源、供给界和可调度性已有成熟理论。整页打开失败，不能声称核完所有定理。[RTSS机构原文入口](https://repository.upenn.edu/server/api/core/bitstreams/845021cc-0ad9-479c-80ee-f83dfc280b70/content)、[TECS作者稿](https://www.seas.upenn.edu/~lee/09cis480/papers/08April-ACM-TECS-ShinLee.pdf) | 它按明确供给假设分析，不能直接把CPU上限当其资源保底。候选“网络到达区间×周期供给”首先必须排重此理论。 |

**REVISE，不进入验证。** 最有价值未决事实是，在不读宿主状态、含父配额和普通竞争时，服务返回的可得统计能否提供历史分位数控制器没有的提前信息。cpu.stat累计量无法直接给精确余额；一个无人竞争的q/p例子并不回答它。需要目标edge部署清单或已有trace，才有理由人工设限做后续机制复现。若所有收益在缩短周期、线程数或普通黑箱P99控制后消失，应停止主线。不能以“存在等待75ms的相位”当新理论成果。

## 重点比较四：A4 上传改变感知采样

| 真实近邻与阅读层级 | 已直接覆盖 | 尚未据此排尽的差别 |
|---|---|---|
| He等，**Forward-Compatible Integrated Sensing and Communication for WiFi / SenCom**，JSAC2024，F局部：引言、§III、重采样与incentive策略 | 复用一般通信包、跨模式校准、非均匀采样修复、补包与通信损失权衡均已有真实原型。[作者原文](https://wands.hk/papers/JSAC_24_1.pdf) | 所读机制未等同“任务信息驱动卸载burst”；但候选必须在完整机制后证明残余效应。 |
| **Toward Integrated Sensing and Communication: Interference-Resistance Design for WiFi Sensing / IRSensing**，TMC2025，A：原始索引摘要；打开被验证页阻断 | 研究真实通信干扰下CSI质量和感知误差，说明通信流量—感知性能耦合已有直接研究。[出版社入口](https://ieeexplore.ieee.org/document/11005991/) | 它以CSI增强为主；未读全文，不能认定没有上传时序控制。 |
| Van Chien等，**Joint Computation Offloading and Target Tracking in ISAC Enabled UAV Networks**，2024，F局部：§II、目标 | 已让卸载比特长度决定观测与CRB，并联合卸载/位置优化；卸载改变感知能力不是全新因果思想。[作者原文](https://arxiv.org/html/2404.08396v1) | 其模型里上传可改善感知，和候选可能负向的WiFi采样掩码不同；不能直接全撞车，也不能忽略其对动机的约束。 |

**当前资源下NO-GO主验证，科学假设INCONCLUSIVE。** 这是最需要真实无线证据的一项：上传可能给对端或sniffer增加可用包，也可能使本端无法接收；拓扑、CSI位置、包方向与接口必须先固定。公开随机缺样数据只能测感知鲁棒性，不能证明“卸载动作→采样损失”。作者未确认匹配上传因果动作的trace或可用CSI硬件，故当前不批准CPU-only replay作为主问题验证。若以后确有匹配数据，再按原设门槛审查SenCom+pacing后是否还有任务收益；现在没有证伪负向因果效应。

## 重点比较五：A1 数值执行契约

| 真实近邻与阅读层级 | 已直接覆盖 | 尚未据此排尽的差别 |
|---|---|---|
| Schlögl等，**Causes and Effects of Unanticipated Numerical Deviations in NN Inference Frameworks**，NeurIPS2023，F局部：引言、CPU原因、缓解讨论 | 75平台差异、SIMD/卷积算法和缓解已有系统证据；引言同时明确label flip较罕见。[原文](https://papers.neurips.cc/paper_files/paper/2023/file/af076c3bdbf935b81d808e37c5ede463-Paper-Conference.pdf) | 提供发生机制，也对自然业务影响施加反证压力；非移动任务分布证据。 |
| Kabaha/Cohen，**CoMPAQt**，OOPSLA2 2025，F局部：§5.2、Algorithm2 | 可靠分类一致性界、运行时margin检查、逐级精度纠正与最终参考回退已实现。[作者原文](https://ddana.net.technion.ac.il/files/2025/08/CoMPAQt.pdf) | 量化与跨后端同精度不同；但不能把同一个检查/纠正流程加网络代价就当新机制。 |
| Gond等，**LLM-42: Enabling Determinism in LLM Inference with Verified Speculation**，2026，F局部：§1、decode–verify–rollback设计 | **候选遗漏的强近邻**：同模型快路径、固定形状验证、失败rollback，仅对需要确定性的请求付成本，且明确以调度实施。[作者预印本](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/03/2601.17768v2.pdf)、[官方项目](https://github.com/microsoft/llm-42) | GPU自回归确定性与移动CPU单次分类不同，未认定完整覆盖；但选择性数值契约＋纠正＋调度不再能作空白叙述。 |

**REVISE，不进入验证。** A1必须先确定真实应用到底要求“相同参考决策”还是普通准确率；再有未经边界筛选的自然输入配对证据。故意改变归约/编译器得到向量差异不够。CoMPAQt/LLM-42说明选择性纠正可以是成熟强基线，网络只是在纠正路径上加成本时，科研区别很可能不足。形式误差界若需完整本地参考，即可能抵消卸载收益；这仍是未决，而非本报告已证伪。不能转入大GPU LLM以规避当前CPU限制。

## 其余三项的定点审查

**A2：REVISE。** [Cao/Yang S&P2015原文](https://www.ieee-security.org/TC/SP2015/papers-archived/6949a463.pdf)（F局部：引言/lineage）已直接提出遗忘来源及派生影响；[DELF官方摘要](https://www.usenix.org/conference/usenixsecurity20/presentation/cohn-gordon)（A；PDF打开失败）已有注解、可靠异步删除、静动态检查及三种OSN部署；[2026派生记忆清除草稿](https://www.ietf.org/archive/id/draft-das-agent-memory-erasure-minimization-00.html)（F局部：状态声明、摘要及机制目录）公开列出闭包、独立授权保留、禁止复活和发布fencing。第三者是个人Informational Internet-Draft，明确非验证部署、非正式标准，本报告不据其文字证明工程成熟；它也不是本项NO-GO的唯一依据。剩余“未来撤回负债改变放置”有可研究的窄空间，当前无边缘业务合同/操作语义、撤回频率、清除成本，也未证明单敏感区域/本地保留不已足够。不能以法规名称直接补齐技术需求。模拟随机高撤回率只会验证所设成本函数，不批准。

**A3：REVISE。** [ORT EP文档](https://onnxruntime.ai/docs/execution-providers/)（D）已有GetCapability分配支持子图；[ORT Usability Checker](https://onnxruntime.ai/docs/tutorials/mobile/helpers/model-usability-checker.html)（D）明确动态shape限制、分区及检查局限；[W3C WebML 2026-06-04会议原文](https://www.w3.org/2026/06/04-webmachinelearning-minutes.html)（D：Dynamic shapes段）已报告实际输入下全图dispatch-time形状检查的O(N)原型；[Band机构摘要](https://snu.elsevierpure.com/en/publications/band-coordinated-multi-dnn-inference-on-heterogeneous-mobile-proc/)只按A记，不认定覆盖值依赖预检。候选区分metadata和值依赖是对的，但尚未给出一份普通应用图确实需要便宜前缀、又无法被model/version/shape表和正常admission处理。先审核真实图/算子/schema有辨别力；在CPU上随机删除算子再证明失败则没有。这个审查可产出部署检查知识，当前不足以批准新科研验证。

**B4：REVISE。** [RIFL原文](https://web.stanford.edu/~ouster/cgi-bin/papers/rifl.pdf)（F局部：目标/机制、§9）已研究完成记录、迁移、客户端丢状态的恢复边界；[Beldi原文](https://www.cis.upenn.edu/~sga001/papers/beldi-osdi20.pdf)（F局部：§3）明确逐步记录、效果与日志同原子域/DAAL和重执行；[CloneCloud原文](https://www.cs.columbia.edu/~coms6998-8/papers/clonecloud_eurosys2011.pdf)（F局部：§3.1）已按本地资源与共享native state约束合法分割并优化本地/远端代价。CloneCloud没有据所读部分解决任意外部exactly-once effects；本报告没有把二者错误等同。但“按语义约束选择可卸载代码＋复用持久工作流”高度接近成熟机制组合。候选尚无真实代码审计，无法知道effect是否早已在卸载边界外、手动分割/outbox是否已保留收益。[TASE2025机构摘要](https://researchwith.njit.edu/en/publications/fault-tolerant-mobile-service-offloading-in-mobile-edge-computing/)全文缺口仍保留；摘要不能证明它忽略effects。小模型证明任意不可查询非幂等RPC无法透明恢复，只会重现已知边界，不能当该应用的新需求证据。

## 验证门槛与连续两批的继续/停止建议

本轮不建议把任何一项推进到CPU实验、手机测量、无线试验或新模拟器实现。保留的三个优先“补证据”对象是B2、B1、B3，但它们均为**REVISE/INCONCLUSIVE，不是GO for validation**。可重新评审的材料必须具体：B2给现有应用依赖图/ready条件及标准优先级不足的代码路径；B1给真实应用合法后台API实现、跨冻结窗口的既有资料与可用设备清单；B3给实际edge容器配置、租户可见telemetry和可复用trace。材料不存在时应直说不存在，不生成合成结果代替。

连续两批已得到的可靠进展是排除弱动机、找到更强近邻与明确契约边界，**仍没有可靠的TMC主线原创性证据**。这不等于已经以实验否定16个方向；第一批L4获准的也只是已有资源语义的固定对账，而非科研GO。因此建议：**停止当前“再生成一批泛化候选→用小反例制造正收益”的循环，停止为本批投入实现。** 保留文献和未决清单；只有新增真实应用/平台证据能跨过上述门槛时才重启其中一个具体问题。若没有这类外部证据，当前计算卸载TMC选题探索应报告“未找到可负责推荐的主线”，而非通过叠RL、UAV、RIS或任意百分比优化继续包装。

第一批固定对账若仍有授权可以独立完成，它的价值是保护后续评估可信度；本批全未获GO不改变其边界，更不能把对账通过改称新颖性通过。本报告的停止建议针对当前选题生成/实现投入，不推断该领域没有未解决问题。
