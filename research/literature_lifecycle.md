# Literature Agent：在途承诺与版本有效性窄范围查新

检索开始：2026-12-03 13:08:16 UTC（Asia/Shanghai 21:08:16）；检索日期截至 2026-12-03。独立原生 Literature Agent；实际调用联网检索与打开正文，没有运行实验、使用 GPU、付费 API 或改动服务器。本报告是有限范围查新，不是系统综述或录用预测。

## 证据分级与来源访问

- F：全文可访问，已读与本问题相关的模型/机制/结论段；不表示逐行验证全部证明。
- P：搜索索引实际返回了正文片段，但直接全文打开失败；不冒充全文阅读。
- A：只核实摘要和书目信息。
- M：只核实元数据；不据此断言机制不存在。
- I：本 Agent 的推断，不是原论文声称。

实际来源触达：IEEE Xplore document/9925099 与 document/10018567 返回 JavaScript/反机器人验证；GLOBECOM document/11432155 直接打开报工具不可访问，但 IEEE 自身搜索索引返回完整摘要、DOI、会议日期和入库日期。ACM DL 两个 DOI 页面均报不可访问；随后读 SIGOPS 和 MIT 作者/教学存档正文。arXiv abs、HTML、PDF 多次成功。DBLP 主站部分详情页失败，Dagstuhl 镜像 Han 2023 详情页成功，另有作者目录索引成功。PolyU TMC 2025 摘要页成功、PDF 两次失败。IRIS TMC 2024 直接 PDF 和摘要页失败，但搜索返回了该机构正文第 2 页、第 15 页及封面元数据。失败均视为访问限制，不能算“没有该工作”。

主要检索式包括：`computation offloading in-flight task reservation delayed information cancellation task age version freshness 2024 2025`；`load balancing delayed information jobs in transit reservations cancellation hedged requests paper`；`"task offloading" "cancellation"`；`"age of task" offloading`；`"computation reuse" "validity" edge`；`"Freshness" "preemptive" "computation offloading"`；对发现的题名、DOI、作者再定向检索。2024–2026 优先，沿正文参考文献回溯。

## 核查一：在途上传/资源承诺感知的异步卸载

**建议：REVISE。** “把已发送未到达任务加入状态”“延迟反馈下扩充状态/历史”“预留队列位置避免竞争”均已有直接先例。尚未据本轮证据确认的是：面向有限无线/CPU资源，显式区分上传剩余量、已承诺尚未兑现算力、撤销传播中的资源，并在任务版本失效时联合控制。这是待证研究问题，不能直接宣称文献空白。

### 1. Abe & Phung-Duc, 2026（F，极近，在途状态）

*Load balancing in parallel infinite-server queues with action delay via phase representation*. arXiv 提交 2026-07-30；未核实为已审稿期刊。DOI [10.48550/arXiv.2607.27976](https://doi.org/10.48550/arXiv.2607.27976)；[摘要](https://arxiv.org/abs/2607.27976)，[全文](https://arxiv.org/html/2607.27976v1)。已读 §1–3、§6。

§2 定义 `Z_{i,l}` 为已路由到服务器 i、仍在动作延迟第 l 相位的任务；§3 状态含 Q 和所有 Z，式(2)–(4)显式描述在途任务流入、相位迁移、到达服务。Poisson 到达、两节点、无限服务器、指数服务、Erlang 动作延迟。路由式(1)依当前 Q 的 multinomial-logit，并未直接以 Z 修正决策。§6 将利用分派器已有信息、部分观测延迟阶段列为未来方向。

撞车风险：**高**，若贡献仅是发现动作延迟与信息延迟不同、追踪在途任务或展示振荡。**I：** 有限 CPU 承诺与版本撤销联控未被此模型直接解决；不能把无限服务器模型说成已解决真实 MEC 排队。

### 2. He, Yang & Yu, 2025（F，极近，远端有限服务站）

*Randomized Routing to Remote Queues*. arXiv 提交 2025-05-08；DOI [10.48550/arXiv.2505.04942](https://doi.org/10.48550/arXiv.2505.04942)；[全文](https://arxiv.org/html/2505.04942v1)。已读引言、相关工作、机制论述。

远端站点有 travel delay，JSQ 导致羊群与振荡；RJSQ 以大部分容量比例随机路由、少部分送最短队列，在其重载缩放下实现资源池化。引言明确其策略只用当前队长，不用历史分派；讨论即使记录历史也未必显著改进。模型并非只把上传当固定零成本：它正面分析到达服务站前的延迟。

撞车风险：**高**，若仅以“上传未到导致 JSQ 过载”为问题发现。**I：** 必须比较 RJSQ 等简单强基线；仅比同步/贪心 JSQ 可能夸大改进。具体版本失效或复用机制在已读段落未见，不能据此断言全文绝对没有。

### 3. Ousterhout et al., SOSP 2013（F，极近，reservation + cancellation）

*Sparrow: Distributed, Low Latency Scheduling*. DOI [10.1145/2517349.2522716](https://doi.org/10.1145/2517349.2522716)；[SIGOPS 正文](https://sigops.org/s/conferences/sosp/2013/papers/p69-ousterhout.pdf)；[ACM DL（本轮访问失败）](https://dl.acm.org/doi/10.1145/2517349.2522716)。读 §2、§3.5–3.6、§4。

§3.5 worker 收到探测后，将 reservation 放到队尾；轮到时再向 scheduler 要具体任务，先响应的 m 个执行，其余收到 no-op。§3.6 主动撤销剩余探测/reservations，考虑额外 RPC 与释放收益。适用短任务、常驻 executor、任务描述较小；正文指出网络延迟和任务时长相当时 late binding 不划算。§4 明示未支持运行中优先级抢占。

撞车风险：**很高**，若“资源承诺”实为占队列位置/晚绑定/取消冗余预留。**I：** 无线大输入上传、版本语义与部分结果复用可构成不同约束，但需实质机制和证据，不能只迁移名词到 MEC。

### 4. Tahir et al., IEEE TC 2023（F，延迟反馈）

*Load Balancing in Compute Clusters With Delayed Feedback*. 72(6):1610–1622；DOI [10.1109/TC.2022.3215907](https://doi.org/10.1109/TC.2022.3215907)；[arXiv 全文](https://arxiv.org/pdf/2109.08548)，[IEEE 页面](https://ieeexplore.ieee.org/document/9925099)。读 §4.1–4.4。

有限 FIFO buffer、异构服务站；增强状态为 `[b_i,x_i,y_i]`：当前队长、已完成但未被观察的 ACK 数、当前观察 ACK 数；用动作—观测历史/粒子 belief 与 Monte Carlo tree search 决策。其核心是完成反馈延迟，并非显式上传相位；所读队列式中派发项直接加入队列。ACK 独立延迟假设被作者指出为限制。

撞车风险：**高**，若只是用 POMDP、历史动作或 pending ACK 来弥补异步观测。不能误将 x_i 写成“上传中的任务”。

### 5. Xie et al., IEEE TMC 2025（A + P，目标期刊近邻）

*Computation Offloading and Resource Allocation in LEO Satellite-Terrestrial Integrated Networks With System State Delay*. 24(3):1372–1385；DOI [10.1109/TMC.2024.3479243](https://doi.org/10.1109/TMC.2024.3479243)；[PolyU 摘要及书目](https://ira.lib.polyu.edu.hk/handle/10397/109475)，[作者 PDF（本轮失败）](https://ira.lib.polyu.edu.hk/bitstream/10397/109475/1/Xie_Computation_Offloading_Resource.pdf)。

摘要明确 Delay MDP 转标准 MDP、扩展状态 DDQN，以及 RAMLFQ 计算分配；索引正文首页提到 state/action delays。**未读完整模型，不确认上传中的算力承诺或撤销是否建模。** 撞车风险：**高（问题设定/方法），具体机制尚 INCONCLUSIVE**。不应再以“首次考虑卸载中的系统状态/动作延迟”作主张。

### 6. Atar & Lipshutz, Mathematics of Operations Research 2021（A，经典估计路由）

*Heavy Traffic Limits for Join-the-Shortest-Estimated-Queue Policy Using Delayed Information*. 46(1):268–300，online 2020；DOI [10.1287/moor.2020.1056](https://doi.org/10.1287/moor.2020.1056)；[出版摘要](https://pubsonline.informs.org/doi/abs/10.1287/moor.2020.1056)。

迟延队长 + 过去分派估计当前队列，并作重载分析；本轮只摘要，另由 Lipshutz 2019 的公开正文与 He 2025 相关工作交叉确认历史分派机制。撞车风险：**高**，若“承诺负载 = 旧队长 + 自己已派任务”就是全部算法。其缩放和假设不能未经核对移用于有限资源 MEC。

## 核查二：版本有效性驱动撤销/复用

**建议：REVISE；若仅时间新鲜度+旧任务丢弃/TTL缓存，则 NO-GO 作为独立核心新意。** 需要区分时间过旧、被更新版本支配、输入依赖变化导致语义失效三种情况。前两者已有大量 AoI/抢占/复用工作；第三种在本轮只能说未获直接覆盖证据，不能据此给 GO。

### 7. Han et al., IEEE TWC 2023（F，撤回卸载近邻）

*Impatient Queuing for Intelligent Task Offloading in Multiaccess Edge Computing*. 22(1):59–72；DOI [10.1109/TWC.2022.3191287](https://doi.org/10.1109/TWC.2022.3191287)；[NEC 作者全文](https://neclab.eu/fileadmin/user_upload/Impatient_Queuing_for_Intelligent_Task_Offloading_in_Multi-Access_Edge_Computing_pre-print.pdf)，[DBLP 镜像核实](https://dblp.dagstuhl.de/rec/journals/twc/HanSXFS23.html)。已读 §III 与引言结论性论述。

§III-A 为 G/G/1/∞ FCFS 非抢占队列，传输/信令以最小开销 τ0 表示；用户排队期间可随时撤回未服务任务并改为本地计算。效用随时延下降，目标含 outage risk；讨论完整/不完整队列信息与重新决策。它并非“运行中任意撤销”模型，也未在已读模型里给版本依赖或中间结果复用。

撞车风险：**很高**，若提案只是“发现等待太久就取消改本地”。**I：** 基于版本失效的撤销条件与基于剩余等待风险不同，但需证明这种区别改变最优动作，并计入撤销成本。

### 8. Zhu & Gong, IEEE/ACM ToN 2024（F，极近，freshness + preemption）

*Optimizing Peak Age of Information in MEC Systems: Computing Preemption and Non-Preemption*. 32(4):3285–3300；[arXiv DOI 10.48550/arXiv.2404.02700](https://doi.org/10.48550/arXiv.2404.02700)，[全文](https://arxiv.org/html/2404.02700v1)。期刊 DOI 10.1109/TNET.2024.3384706 本轮由引用检索得到、未成功直达出版页，引用时宜再次核对。读 §I–II 与主要定理描述。

单源 generate-at-will、随机传输与计算；feedback 传输时间忽略；非抢占为单位队列，抢占模式新包到达即丢弃正在计算旧包。非抢占任意分布下证明固定阈值最优，指数计算时证明 transmission-aware 阈值。作者强调抢占并不总更好。

撞车风险：**很高**，若“版本”仅是更新包的生成时间序号、新来即废旧。**I：** 部分旧结果对新版本仍可复用、无序返回/撤销 ACK 与有限多用户资源承诺，可能超出其模型，但不是自动成立的创新。

### 9. Amadeo et al., IEEE TMC 2024（P + A，极近，限时有效复用）

*In-Network Placement of Reusable Computing Tasks in an SDN-Based Network Edge*. 23(2):1456–1471；DOI [10.1109/TMC.2023.3237765](https://doi.org/10.1109/TMC.2023.3237765)；[机构记录](https://iris.unirc.it/handle/20.500.12318/132532)，[索引返回正文的 PDF](https://iris.unirc.it/retrieve/1b6271e5-71a7-4ceb-8d8a-7ef4960b73e9/AMADEO_2023_TMC_IN-NETWORK_postPrint.pdf)，[IEEE](https://ieeexplore.ieee.org/document/10018567)。

摘要研究输出在有效期内缓存、多消费者复用，SDN 控制器做 ILP/启发式放置。实际索引第15页“Time validity estimation”讨论：输入环境突然变化可使有效期缩短，输入源可给有效期及 no-cache/must-revalidate 指令；进一步研究信令/时延/结果准确性权衡。**直接全文失败，因此不能宣称已完整排除其内部机制。**

撞车风险：**很高**，若只是缓存结果加 TTL、过期重算或验证有效性。**I：** 依赖/版本事件驱动的执行中撤销与保留可用子结果仍须定点核对；本文已触及突然失效与重新验证，不能写成完全忽略语义变化。

### 10. He et al., GLOBECOM 2025（A，2026 入库，近邻）

*Diffusion Model-based Graph Reinforcement Learning for Task Offloading in Computation Reuse-Enabled Industrial Edge Networks*. DOI [10.1109/GLOBECOM59602.2025.11432155](https://doi.org/10.1109/GLOBECOM59602.2025.11432155)；[IEEE 摘要](https://ieeexplore.ieee.org/abstract/document/11432155/)。IEEE 索引确认会议 2025-12-08 至12，Xplore 添加 2026-03-19。

摘要明确只有结果仍在有效期且输入相似度超过阈值才复用；联合卸载、资源分配、结果检索与缓存，目标时延和能耗。**仅摘要，不能确认是否有执行中版本事件/撤销。** 撞车风险：**很高**，若新意是“复用需考虑时效和输入相似度”；以扩散/GNN/RL 算法换皮不能避开问题重叠。

### 11. Song et al., 2019（F，AoT 经典近邻）

*Age Based Task Scheduling and Computation Offloading in Mobile-Edge Computing Systems*. DOI [10.48550/arXiv.1905.11570](https://doi.org/10.48550/arXiv.1905.11570)；[全文](https://arxiv.org/pdf/1905.11570)。本轮仅核实 arXiv 版本，未补全会议出版 DOI。读模型、时隙约束与 AoT 定义段。

单 MEC、一移动设备、多应用；AoT 衡量未完成任务积累的时效损失；联合调度、能耗与分割卸载。任务选中后连续分配时隙直到完成，不能把 AoT 一概解读成“更新包取消旧任务”。撞车风险：**高**（新时效指标包装），**低于上述文献**（具体撤销/版本语义）。

### 12. Dean & Barroso, CACM 2013（F，hedged/tied requests）

*The Tail at Scale*. 56(2):74–80；DOI [10.1145/2408776.2408794](https://doi.org/10.1145/2408776.2408794)；[Google 论文页](https://research.google/pubs/the-tail-at-scale/)，[MIT 正文存档](https://people.csail.mit.edu/matei/courses/2015/6.S897/readings/tail-at-scale.pdf)。已读 pp.77–78。

hedged request 延后复制、首结果返回后取消其他副本；tied request 在开始执行时跨服务器取消排队副本，并明确存在 cancellation message 在途时双方同时开始执行的窗口。较适合只读/松一致数据和相对不相关的迟延。

撞车风险：**很高**，若“异步并发/冗余卸载+赢家保留+其余撤销”被当成新机制。**I：** 它处理相同请求副本，不能直接等同不同版本结果的有效性；必须说明版本间什么可共享、什么需撤销。

### 13. Lee, Pedarsani & Ramchandran, IEEE/ACM ToN 2017（F，撤销开销经典）

*On Scheduling Redundant Requests With Cancellation Overheads*. 25(2):1279–1290；DOI [10.1109/TNET.2016.2622248](https://doi.org/10.1109/TNET.2016.2622248)；[IEEE 摘要](https://ieeexplore.ieee.org/document/7765055/)，[作者期刊稿全文](https://web.ece.ucsb.edu/~ramtin/mm2mc_ToN.pdf)。另读到 Allerton 前版，最终以上述期刊稿为依据。

§III-C 将取消时间设为指数分布；取消中占用资源、延误其他排队任务。研究 FCFS、work-conserving、非抢占策略，重点 M/M/2；动态复制阈值依系统任务数。结论是即使小撤销开销也可能改变最优策略。

撞车风险：**很高**，若只宣称“首次计入取消不是瞬时释放”或取消期间有幽灵占用。**I：** 无线取消消息、抢占点、版本依赖和可复用部分工作可能需要更细模型，但应与此类取消开销策略作实质对照。

## 机制覆盖与剩余问题（I：综合判断）

| 拟议元素 | 最直接已知覆盖 | 查新判断 |
| --- | --- | --- |
| 老队长不能代表决策兑现时负载 | He 2025；Abe 2026；Atar–Lipshutz | 已知问题，不能当发现 |
| 已分派未到达任务进入系统状态 | Abe 2026 的 Z 相位 | 已有直接状态建模 |
| 队列位置承诺/预留，迟绑定 | Sparrow | 已有完整系统机制 |
| 反馈迟延，历史动作/belief 增强 | Tahir TC；Xie TMC | 已有近邻 |
| 等太久撤回卸载转本地 | Han TWC | 已有 MEC 直接先例 |
| 新样本到达废弃旧计算 | Zhu–Gong ToN | 已有 freshness 抢占 |
| 并发复制、获胜后取消 | Tail at Scale | 成熟机制 |
| 取消非瞬时、释放延迟影响后续任务 | Lee ToN | 已有排队优化 |
| 缓存结果 TTL、时效与相似度约束 | Amadeo TMC；He GLOBECOM | 已有直接覆盖 |
| 语义依赖版本变化→只撤销无效子工作，同时保留仍有效结果，并考虑上传和释放时延 | 本轮未找到全套同模型直接覆盖；Amadeo 已讨论突然失效/重验证 | INCONCLUSIVE，需严格收窄与验证，不能判新颖 |

对目标 TMC 的建议：以 **REVISE** 进入下一轮，不以“异步+生命周期+版本”作为宽泛贡献包。可以审查的窄命题应明确：版本是否只按时间递增；旧输入/模型/依赖哪一项变化会使什么结果失效；是否允许旧版本结果仍服务某些请求；每个阶段撤销何时真正释放无线和 CPU 承诺。若这些退化为 last-update-wins、TTL 或 pending jobs 计数，核心新意应判 NO-GO。

最低限度对照应包含：历史分派估计/commitment accounting、RJSQ、reservation/late binding、freshness 抢占、带非零取消开销的撤销，以及有效期+相似度复用。不是建议现在开展实验，而是说明何种已有机制必须在概念上被击败。最有价值的继续查新步骤是获取 Amadeo TMC 与 Xie TMC 完整模型，对表检查其状态、动作、资源占用和有效性假设；本轮访问受限意味着这两篇尚未完成全文排重。

未将搜索返回的非原始聚合摘要、AI论文解读、主题无关或未核实 2026 条目计入上述 13 项。没有声称 exhaustive 或“检索无结果即不存在”。
