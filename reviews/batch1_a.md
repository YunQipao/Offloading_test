# Independent Reviewer A：第一批八候选筛选

日期：2026-12-03。审查者未参与 B1-L1–L4、B1-M1–M4 的生成；只读候选、独立联网查新和写本报告，没有实验、代码改动或派生候选。本报告不把创意作者列出的近邻自动当作已核实证据。F=可读相关正文，A=原始摘要，D=官方机制文档；F不表示逐行核查全部证明。访问失败只降低证据强度，不证明论文未覆盖。

**当前仅批准 B1-L4 做一个严格限缩的低成本守恒/解析对账验证。其他七项不进入实验。八项全部 NO-GO for submission；没有一项已获 TMC 科研主线批准。** “最多三项”是上限，不是必须填满的名额。

## 统一加权评分

严格采用用户权重：创新0.25、重要性0.20、深度0.20、可行性0.15、TMC契合0.15、清晰0.05；各项1–5，分数越高越好。加权分用于比较当前材料，不另造分数通行线。创新分是目前证据支持度，非乐观潜力；深度分是可追求的实质深度，非已经完成的贡献。

| 候选 | 创新 | 重要 | 深度 | 可行 | TMC | 清晰 | 加权/5 | 当前处置 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| L1 共享工作拆分 | 2 | 3 | 4 | 3 | 3 | 3 | 2.95 | REVISE，不验证 |
| L2 付费验证或重算 | 2 | 3 | 4 | 3 | 3 | 4 | 3.00 | REVISE，不验证 |
| L3 兼容快照卸载 | 2 | 4 | 4 | 3 | 4 | 4 | 3.35 | REVISE，不验证 |
| L4 在途/撤销评价语义 | 2 | 4 | 3 | 5 | 3 | 5 | 3.35 | **GO for validation，仅对账/证伪** |
| M1 结果缓冲与启动 | 2 | 3 | 4 | 3 | 4 | 4 | 3.15 | REVISE，不验证 |
| M2 物理取消成本 | 2 | 3 | 3 | 2 | 3 | 4 | 2.65 | NO-GO，当前独立主线 |
| M3 卸载内存干扰 | 2 | 3 | 4 | 2 | 3 | 3 | 2.80 | NO-GO，当前独立主线 |
| M4 可达性假设审计 | 2 | 4 | 3 | 4 | 4 | 5 | 3.35 | REVISE，先完成模型证据映射 |

L3/L4/M4同分不代表等价：L4的正确性检查可用CPU小实例和独立解析参考完成；L3缺应用容忍度证据，M4缺忠实原架构映射，不能用人为构造代替。

## 五类风险，逐项列出

高/中/低是风险，不是分数；低风险也不证明创新。理论风险指计划中的阈值、界或因果结论能否成立；复现风险包括数据、设备、公开代码与独立参考的可得性。

| 项目 | 撞车风险 | 模型风险 | 假设真实性风险 | 理论风险 | 复现风险 |
|---|---|---|---|---|---|
| L1 | 高：coalescing/广播排程 | 高：兼容性与拆分后保留工作未定义 | 高：共享率/分叉率未知 | 高：分组动作指数、容易只得DP枚举 | 中：两用户可解，真实共享轨迹缺 |
| L2 | 高：付费感知/一致性/缓存更新 | 高：验证时点与交付风险、查询仍会过时 | 高：转移核已知及可校准性 | 高：belief维数、概率保证易失真 | 中：小MDP容易，正确oracle难 |
| L3 | 高：alignment sets/流式join | 高：时间窗与版本规则可能人为 | 高：补偿后是否仍不可融合 | 中高：精确小例不等于一般结果 | 中：公开特征可用，应用容忍度未给 |
| L4 | 高：取消开销/模拟器验证 | 中：契约统一可能改变策略本义 | 中高：现实释放范围未校准 | 低于其他项：局部守恒可证明，普遍排序难 | 低（限缩验证）；扩展时高 |
| M1 | 高：finite-buffer/背压 | 高：DRAM常驻、spill、大小预测 | 高：真实输出byte-seconds未知 | 高：通用BBS/BAS/MaxWeight可能足够 | 中高：小例容易，真实瓶颈难 |
| M2 | 很高：抢占/合作取消 | 高：RPC、GPU完成、共享batch计费混淆 | 高：真实失效率与取消率未知 | 中高：不可中断段调度已有大量研究 | 高：GPU/驱动/事件追踪依赖 |
| M3 | 很高：I/O DDR调节/EdgePace | 高：CPU、温控、复制与DMA混杂 | 高：无线速率是否足以造成DDR瓶颈 | 高：服务曲线需真实外部流量界 | 高：至少两UMA平台及PMU权限 |
| M4 | 高：会话连续性/迁移权衡 | 很高：把不同架构误当同一模型纠错 | 高：论文接触窗口可能就是应用deadline | 中：局部反例容易，排名外推难 | 中高：至少3个忠实实现尚无证据 |

## 重点近邻比较一：L3 兼容快照卸载

独立检索发现候选漏列的非常近原始研究，不能再把“各路新鲜仍可能组合无效”作为新发现。

| 真实近邻与可见性 | 已直接覆盖 | 仍不能据此认定覆盖全部候选 |
|---|---|---|
| Kuhse等，**Sync or Sink? The Robustness of Sensor Fusion against Temporal Misalignment**，RTAS 2024，F：模型与鲁棒性段 | 明确定义时间错配、应用损失、不同鲁棒性，并评价camera–LiDAR；直接约束随意设兼容窗的做法 | 研究融合鲁棒性，不等于已做无线/CPU联合调度。[作者全文](https://daes.cs.tu-dortmund.de/storages/daes-cs/r/Bilder/Beschaeftigte/Daniel_Kuhse/RTAS24_Kuhse.pdf) |
| Kuhse等，**Alignment Sets for Sensor Fusion Against Temporal Misalignment**，ECRTS 2026，F：§4–6 | 应用显式指定跨样本对齐关系，容许有意offset、多频率和共同时间平移；camera–LiDAR验证。比“同时间戳才兼容”更强 | 未据该文证明有限无线上行调度已解决。其alignment set是应继承的语义工具。[DROPS原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.8/LIPIcs.ECRTS.2026.8.html) |
| Murray等，**Naiad: A Timely Dataflow System**，SOSP 2013，A及原始系统说明 | 逻辑时间戳、轻量协调、输入轮次完成通知；“版本一致输出/知道某轮何时完整”不是空白 | 它不自动替代移动机会下的任务选择，但候选必须先胜过正常join/progress管理。[原文存档](https://web.eecs.umich.edu/~mosharaf/Readings/Naiad.pdf)，[作者项目](https://www.microsoft.com/en-us/research/project/naiad/) |

**REVISE，不批准当前反例实验。** 两分支、旧组将完成却被latest-first毁掉的反例可能严格且容易重现，但它只否定一个忽略join的弱策略。若watermark/兼容组EDF马上修复，就应得到“已有组级机制足够”的结论，不能把该反例当TMC潜力证据。材料尚未给出应用容忍窗或正常补偿基线，故先补证据，不能由审查者自行发明约束。

## 重点近邻比较二：L4 在途/撤销语义有效性

| 真实近邻与可见性 | 已直接覆盖 | 候选必须额外交付的内容 |
|---|---|---|
| Lee/Pedarsani/Ramchandran，**On Scheduling Redundant Requests With Cancellation Overheads**，ToN 25(2):1279–1290，2017，F：相关模型/摘要 | 非瞬时取消及其资源占用会改变最优策略；“小取消成本也会改变结论”已有直接证明 | 无法把同一现象再包装为发现；适合作为独立模型退化参考。[作者期刊稿](https://web.ece.ucsb.edu/~ramtin/mm2mc_ToN.pdf) |
| Abe/Phung-Duc，**Load balancing in parallel infinite-server queues with action delay via phase representation**，2026预印本，F | 已派未到人口显式进入状态；动作延迟与信息延迟区分已有建模 | 有限资源实现是否遵守契约，不等于新排队概念。[原文](https://arxiv.org/html/2607.27976v1) |
| Souza等，**EdgeSimPy**，FGCS 148:446–459，2023，A/P：出版社贡献与验证说明 | Docker式应用生命周期、细粒度资源管理、实现verification均已有 | 必须超出“再造模拟器/加状态”，给可独立对账的失效条件。[出版社](https://www.sciencedirect.com/science/article/pii/S0167739X23002340) |
| Zhang/Kim，**SMEC**，NSDI 2026，F：§5.1、§7–8 | 真实MEC RAN/edge竞争、协调反馈延迟及请求剩余预算已直接测量和处理；不是此前研究都忽略竞争 | 不能以仿真语义发现代替部署证据；SMEC还明确限制其移动覆盖范围。[原文](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf) |

**GO for validation，且只批准候选已有的守恒/精确对账部分。** 它的收益首先是防止后续研究在错误评估器上消耗时间。创新分仍为2，不会因验证容易变为4。

本次许可边界：一个小实例、一份固定事件契约、一个与调度器实现独立的手算/枚举或既有解析参考。核对累计派发、到达、在途、完成/取消终态的任务守恒，以及实际服务/取消占用是否超过资源容量；同一任务的时间线必须因果有序。允许零上传/零取消成本等退化对账，但“把参数设成零”本身不是新定理。若两种实现输出不一致，应先定位实现/契约差异，不能报道为算法排名发现。

可靠负面知识可以是：某一明确假设下两个状态/记账实现等价；某策略优势完全源于提前释放；或在**事先固定的有限实例集合**中校正没有改变结论。最后一种结论不能外推为“所有现实参数都鲁棒”。单个排序反例只推翻通用断言，不能证明频率、重要性和TMC发表价值。禁止为得到反转而反复搜参数并回写门槛；沿用候选的≤5%停止规则，明确分母和范围，零基数指标不得算比例。

若本轮只重现Lee的已知取消开销现象，或只找出一个代码bug，停止独立论文扩张，保留核对结果。**GO for validation ≠ GO for research program ≠ GO for submission。**

## 重点近邻比较三：M1 输出存储寿命

| 真实近邻与可见性 | 已直接覆盖 | 尚未排尽的具体点 |
|---|---|---|
| Awoyemi/Hlophe/Maharaj，**Dynamic resource provisioning in containerized edge systems with reconfigurable edge servers**，JWCN 2025:25，F：§2.3及模型 | 明确有限Qin和Qout；“首次加入输出队列”不可成立 | 不能据图中Qout认定已做输出byte-seconds/启动控制；需逐式排重。[原文](https://link.springer.com/article/10.1186/s13638-025-02450-3) |
| Aljobory/Yazici，**Edge Server Selection with Round-Robin-Based Task Processing in Multiserver Mobile Edge Computing**，Sensors 25(11):3443，2025，F：§3 | 移动后查询用户新位置，经回传与新BS交付结果；式(9)计结果下行 | 未由相关模型证明有限缓冲寿命优化，但下载与转发不是新增动作。[原文](https://www.mdpi.com/1424-8220/25/11/3443) |
| Lou等，**Startup-Aware Dependent Task Scheduling With Bandwidth Constraints in Edge Computing**，TMC 23(2):1586–1600，2024，F：§IV–V | 联合启动、传输、执行及有限并行度，sink在移动设备；完成是结果到sink | 未见相关模型按结果驻留字节做缓冲，但不能宣称首次端到端完成排程。[作者全文](https://www.zhiqingtang.com/wp-content/uploads/2024/01/TMC2024.pdf) |
| **Petri net modeling and scheduling for cyclic job shops with blocking**，C&IE 34(2):281–295，1998，A：原始出版社摘要 | 有限缓冲、阻塞、准入顺序和结构分析是成熟排程对象 | 场景不同，不能直接判完整撞车；它说明“算完输出堵住下游”不是新的排程结构。[出版社](https://www.sciencedirect.com/science/article/abs/pii/S0360835297003252) |

**REVISE，不验证。** 该候选比“加下载时间”更明确，但目前正常DRAM/SSD配置下瓶颈存在性完全未证。其最小证伪需要真实输出/常规spill的寿命数据；单用极小缓冲做枚举只会重现finite-buffer常识。没有应用输出材料与存储层级前，不批准启动运行时。未知输出大小也不能先用oracle，后把oracle增益当可部署收益。

## 重点近邻比较四：M4 覆盖与逻辑可达性

| 真实近邻与可见性 | 已直接覆盖 | 对M4的约束 |
|---|---|---|
| Lim等，**An Empirical Study of 5G: Effect of Edge on Transport Protocol and Application Performance**，TMC 23(4):3172–3186，2024，A/F入口可读 | 运营5G的上下行、不同服务器位置与应用收益实测 | “edge未必更快/架构与协议重要”不是新发现；不等于它已审计卸载策略排序。[作者原稿](https://mcyphi.org/anhnguyen/papers/TMC-22-AnhNguyen.pdf) |
| Mostardinha等，**Dynamic edge orchestration with cross-domain actions for edge offloading in 5G networks**，Computer Communications 260:108679，2026，A：出版社摘要/贡献 | UE/RAN/edge遥测、主动复制与inter-gNB handover保持连续性，并称真实测试床验证 | 无线切换与服务放置分层已是实践问题；本轮没读完整控制协议，不断言已覆盖通用审计。[出版社](https://www.sciencedirect.com/science/article/pii/S0140366426002690) |
| Aljobory/Yazici，Sensors 2025，F：移动例子与式(9) | 即使计算期间换BS，原ES仍经回传向当前位置交结果 | 直接反证“所有现有卸载都假设离开即失败”。M4须指向明确、忠实的特定模型。[原文](https://www.mdpi.com/1424-8220/25/11/3443) |
| Taleb等，**Follow-Me Cloud**，TCC 2019/early access 2016，A：原始预印本摘要 | 移动服务连续性、迁移成本与体验权衡是经典机制 | 不能把保留会话或一个break-even式当理论新意。[作者预印本](https://arxiv.org/abs/2201.05068) |

**REVISE，目前不验证。** 候选承认限制，方向可作为假设边界审计，但没有可核实的“原论文把蜂窝可达原服务错误当断开”的样本。接触窗口可能是无线直连能力，也可能就是任务应用期限；改掉后者会变成另一个问题。先列原文架构、允许路径和期限定义，映射无误才能重新评审。一个“可达就多完成任务”的解析例子几乎必然成立，不能说明算法排名在真实部署中会反转。常规转发足够则停止主创新，不据此自行声称TMC潜力。

## 其余四项的定点否定检查

**L1：REVISE。** [Reservoir正文](https://arxiv.org/html/2112.12388v1)的PIT已聚合在途相似任务；[He/You/Quek 2024正文](https://arxiv.org/html/2401.03620v1)已联合计算复用、缓存与调度；[Scheduling broadcasts with deadlines](https://www.sciencedirect.com/science/article/pii/S0304397504004220)已有一个服务满足多客户、各自截止期/退出的排程。三者都不能仅凭摘要判定已解决版本分叉。当前最致命问题是“拆分”到底复制什么：需求变成不同输入时，普通按key分离已经自然产生第二任务；如有可共享前缀，其状态与重用规则需先定义。反例若只体现错误引用计数，属于修bug，不批准实验。

**L2：REVISE。** [Cosandal/Ulukus/Akar正文](https://arxiv.org/html/2411.07179v1)已经有非零传输时延、受预算约束的pull和联合age-state belief；[Gray/Cheriton leases原文](https://www.andrew.cmu.edu/course/15-440/assets/READINGS/gray1989.pdf)直接研究一致性检查/消息成本权衡；[Liu等信息更新成本原稿](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/a/136919/files/2023/01/IoTJ2023.pdf)已有更新代价与新鲜度的MDP/阈值结构。加上先前核实的Amadeo有效性/重验证讨论，新增“查询与重算共链路”可能是具体耦合，也可能只扩大标准POMDP动作集。本轮未排尽，不能NO-GO所有窄模型，但未达到当前验证优先级。两状态DP能求出来不等于证明创新。

**M2：当前独立主线 NO-GO。** [gRPC官方取消语义](https://grpc.io/docs/guides/cancellation/)明确handler需合作停止；[Hummingbird 2026正文](https://arxiv.org/html/2601.04071v2)已有SLO导向细粒度GPU抢占；[Apto 2026正文](https://arxiv.org/html/2611.01859v1)直接含cancellable tail racing；前述Lee论文已有非瞬时取消改变调度。它们不证明所有移动取消问题都解决，但当前候选没有超越“正确核算+已有边界停止”的明确机制。GPU测量成本高，不能先用错误的即时释放基线制造收益。它可给L4提供真实语义参考，不能把这一用途冒充独立新研究批准。

**M3：当前独立主线 NO-GO。** [Zini等SPE正文](https://onlinelibrary.wiley.com/doi/full/10.1002/spe.3053)直接分析Ethernet/DMA与CPU/加速器共享DDR及QoS调节；[EdgePace原始摘要](https://arxiv.org/abs/2610.37307)已有slack/内存压力保护前景期限与新鲜度；候选自己还列MemPol调节。换成卸载数据路径不能单独构成创新。真实网络路径是否足以使DDR受限尚无证据，两平台/PMU依赖也未落实；一个内存压测反例不能证明卸载造成干扰。保留严格未排尽声明，不据此说移动数据路径“永无研究价值”。

## 筛选执行结论

1. **只允许L4进入最低成本的固定语义守恒与独立参考对账；不构建完整模拟器，不训练学习策略，不扫大规模参数，不占GPU。** 若没有独立参考就不能以两个共享同一错误的实现互相“验证”。
2. L3、M4、M1是当前最值得补证据的三个方向，但都不是本轮额外获批验证项。补的是原文映射、应用语义或已有输出资料，不能由审查者改造为新的idea。
3. 所有原候选的5%等kill规则仍是待预注册规则，没有被本报告当作实测；本报告不提高/降低门槛来保留项目。即使L4检查通过，也只说明评估器更可信，不能说明其研究假设成立。
4. **NO-GO for submission：8/8。** 当前能可靠获得的优先价值是避免错误计费和错误架构推断，而非证明已找到可投TMC的创新。缺全文、缺真实测量和缺反例都不得被转写成“已有工作没有解决”。
