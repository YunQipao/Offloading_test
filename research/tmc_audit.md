# 独立 TMC 文献核查与继承审计

核查日期：2026-12-03。角色：独立目标期刊分析 / Research Scientist Agent。未读取其他 Agent 的结论；未执行性能实验；未改动 `/Users/palma/Offloading`；只生成本笔记。

## 1. 结论与证据范围

本地七篇 PDF 均可确认为 IEEE Transactions on Mobile Computing（TMC）2024–2026 卷期论文。必须同时保存卷期年与首次在线发表日期：例如 SITOff 为 2025 年卷期、2024 年首次在线；DGOLB、LSCI、MobiSplit 为 2026 年卷期、2025 年首次在线。不能用 DOI 中年份直接判断卷期年。

已用 bundled Python 3 + pypdf 6.21.4 读取本地正文，且用 IEEE Xplore、作者/机构网站等网络证据交叉核查。下文“正文级”指实际读取所列物理页的文本，并非所有页面都已精读。公式来自文本提取，未做逐式图像校核；疑似排版或符号问题只列为待核事项，不能直接认定为论文错误。未下载或运行任何作者代码。

关键发现：七篇材料以解析建模和网络仿真为主。真实地图、SUMO 轨迹、具体手机/GPU型号，或真实模型/API调用，均不能直接写成已完成真实 MEC 原型。PRAISE 和 SITOff 明确承认缺少真实 testbed。LSCI 使用 GPT-3.5-turbo API，不是验证了该闭源模型在边缘服务器本地部署。

## 2. 本地七篇真实论文元数据

| ID | 题名与作者 | 卷期、页码 | 首次在线发表 | DOI 与外部证据 |
|---|---|---|---|---|
| P1 | **Distributed Task Offloading and Resource Allocation for Latency Minimization in Mobile Edge Computing Networks** — Minwoo Kim, Jonggyu Jang, Youngchol Choi, Hyun Jong Yang | 23(12), 15149–15166, Dec. 2024 | 2024-09-10 | [10.1109/TMC.2024.3458185](https://doi.org/10.1109/TMC.2024.3458185)；[作者仓库明确引用该论文](https://github.com/mwkim00/mec_uara) |
| P2 | **Dependency-Aware Task Reconfiguration and Offloading in Multi-Access Edge Cloud Networks** — Chuan Feng, Pengchao Han, Xu Zhang, Qihan Zhang, Yejun Liu, Lei Guo | 23(10), 9271–9288, Oct. 2024 | 2024-02-01 | [IEEE Xplore 10418555](https://ieeexplore.ieee.org/document/10418555/)；[10.1109/TMC.2024.3360978](https://doi.org/10.1109/TMC.2024.3360978) |
| P3 | **Computation Offloading in Resource-Constrained Multi-Access Edge Computing** — Kexin Li, Xingwei Wang, Qiang He, Jielei Wang, Jie Li, Siyu Zhan, Guoming Lu, Schahram Dustdar | 23(11), 10665–10677, Nov. 2024 | 2024-03-29 | [作者公开全文](https://dsg.tuwien.ac.at/~sd/papers/Journal_paper_2024_SD_Computation.pdf)；[机构元数据](https://repositum.tuwien.at/handle/20.500.12708/202601?mode=full)；[10.1109/TMC.2024.3383041](https://doi.org/10.1109/TMC.2024.3383041) |
| P4 | **SITOff: Enabling Size-Insensitive Task Offloading in D2D-Assisted Mobile Edge Computing** — Zheyuan Hu, Jianwei Niu, Tao Ren, Xuefeng Liu, Mohsen Guizani | 24(3), 1567–1584, Mar. 2025 | 2024-10-28 | [IEEE Xplore 10736958](https://ieeexplore.ieee.org/document/10736958/)；[10.1109/TMC.2024.3483951](https://doi.org/10.1109/TMC.2024.3483951) |
| P5 | **Distributed Optimization of Task Offloading and Resource Allocation for Mobile Edge Computing With Multifactorial Uncertainty** — Bin Xu, Honggen Bian, Qiulan Cui, Xiaohui Yu, Jin Qi, Yimu Ji | 25(2), 1644–1659, Feb. 2026 | 2025-08-26 | [IEEE Xplore 11142343](https://ieeexplore.ieee.org/document/11142343/)；[10.1109/TMC.2025.3603064](https://doi.org/10.1109/TMC.2025.3603064) |
| P6 | **Joint Inference Offloading and Model Caching for Small and Large Language Model Collaboration** — Xinyi Xu, Gang Feng, Yijing Liu, Shuang Qin, Jian Wang, Yunxiang Wang | 25(2), 2691–2706, Feb. 2026 | 2025-09-10 | [IEEE Xplore 11154975](https://ieeexplore.ieee.org/abstract/document/11154975/authors)；[10.1109/TMC.2025.3608303](https://doi.org/10.1109/TMC.2025.3608303) |
| P7 | **MobiSplit: Mobility-Aware Inference Partitioning and Offloading for Efficient Edge Intelligence** — Peng Wang, Wen Sun, Yi Yang, Dusit Niyato, Dapeng Oliver Wu | 25(3), 3969–3984, Mar. 2026 | 2025-10-13 | [10.1109/TMC.2025.3620438](https://doi.org/10.1109/TMC.2025.3620438)；本地 PDF 首页为一手来源；[DBLP 卷期交叉核对](https://dblp.org/rec/journals/tmc/WangSYNW26) |

注：P7 的 DOI 网页本轮工具无法打开，不能假称已读其 IEEE 在线页面；卷期/在线日期主要依据本地正式 PDF 首页，DBLP 仅交叉验证书目。IEEE 直接打开部分页面遇到 JavaScript/反机器人页，搜索索引可见摘要不等于已获取在线全文。

## 3. 优先正文精读：P2 / PRAISE

**实际读取**：PDF p1、p3–16，对应刊物 p9271、9273–9286。系统 p3–6；重配置 p6–9；放置/资源分配 p9–12；仿真和限制 p12–16。

**问题与机制**：在线到达的多组件 DAG 任务，联合放置子任务、路由依赖边，并在计算/带宽/时间槽三维分配资源，以最大化服务提供者的收益减资源成本。所谓“非破坏重配置”包含分层、通过合并子任务消除非相邻层依赖，以及阈值限制的顺序/并行合并；随后启发式选择节点和路径，对固定放置下的资源问题做凸优化（CVX）。应区分“固定放置资源子问题的最优解”和整个 MINLP 的全局最优解。

**核心假设**：首尾子任务固定本地；任务不可由其他用户设备执行；子任务原子且不可抢占；无环 DAG；BS 与近端服务器短线传输忽略；同一服务器上的依赖边传输为零；已知 DAG、计算量、传输量、deadline；算法需要全局网络状态（p16 作者明确承认这限制了分布式控制部署）。合并意味着把原任务置于同服务器，保留功能不等于保留全部调度可行域和最优解空间。

**基线**（p13）：PRA（无部分重配置步骤）、BAISE（重配置 + 最大二部匹配）、BA（无重配置 + 二部匹配）。主要是内部模块/替代放置基线，不能表述为已覆盖所有强 DAG 调度器。对继承项目，应另建小规模 MILP/穷举下界或最优解，以及适用的经典 DAG 调度方法；需在相同 DAG、路由和资源模型下比较。

**仿真**（p12–16）：11 边缘服务器 + 11 用户、11 无线与26有线链路；无线1 Gbps、有线10 Gbps；用户50 Gcycles/s、服务器96 Gcycles/s；每任务6–8子任务，边数5–17，子任务1–6 Mcycles，边数据1–8 Mbits；常规请求数10–100，另测540–700请求；到达率0.5–4；指标为收益、成本、接受率、运行时间。p15报告100任务时总算法运行时间12.99 s，不能把这个批处理时间当作每个实时请求决策时间。p16明确没有 testbed。

**可继承**：依赖的资源占用应按实际执行区间记账；用重配置/合并减少管理和通信成本的机制可解释。**必须核查**：合并前后关键路径/并行性和 deadline 可行性、时间槽取整、单位与资源价格、route 跳数记账、拒绝请求收益计算、全局状态收集代价。本文对6节点简图和8节点图的收益不同，提醒不能只用一种随机小 DAG 宣称普遍性。

## 4. 优先正文精读：P4 / SITOff

**实际读取**：PDF p1、p4–12、p15–17；另检索过p13–14相关段落。系统与动作 p4–7；图表示/mean-field/注意力交换 p8–10；理论与复杂度 p11–12；仿真 p12、15–17。

**问题与机制**：一个 BS/边缘服务器 + 移动异构设备的 D2D MEC。每个任务按比例分给本地、一个邻居设备和边缘服务器，并选择邻居与发射功率，最小化加权时延/设备能耗。局部图表示把变长邻居集合压成固定维度知识；注意力知识交换（AKE）扩展感知；共享 actor/critic 架构和参数；以 mean-field 近似降低图计算代价。中心 critic 的固定输入尺寸导致现有 CTDE 方法对设备数变化敏感，是其主要定位；这不是任务数据大小不敏感。“Size-insensitive”指系统设备数量变化。

**核心假设**：设备同时支持蜂窝与 Wi-Fi Direct/Bluetooth，允许同时 D2D/D2E；OFDMA 子信道互不干扰；每槽每设备一个任务；本地、D2D和边缘部分可并行，任务时延取三者最大；FCFS等候；服务器计算/回传能耗忽略；所有 MD 共享全局即时奖励（p10），局部策略通信不等于整个训练系统完全无需全局统计。若真实分布式训练，应说明全局奖励如何构造、同步和传输。

**基线**（p12）：MDOff（MADDPG/集中critic分散执行）、MPOff（MAPPO）、CDOff（集中DDPG，设最大设备数并zero-padding）。前两者用30设备训练，执行时比较20/30/40设备；本实验主要衡量跨规模泛化，不能混写为每个规模都充分重训后的最优性能比较。继承时同时报告同规模重训、冻结策略跨规模、在线适应，并纳入本来支持变长输入/共享参数的强图MARL基线。

**仿真与开销**：p12采用曼哈顿1×1 km地图，内部0.5×0.5 km服务区、OpenCellID基站位置、SUMO轨迹，Python3.6/PyTorch1.10，在Xeon Gold5218 + RTX3080桌面训练执行；默认30 MD，厚/薄设备2/1 GHz、比例1:1。p15区分mean-field与原图计算，RTX3080上图计算约6–7 ms级，不是手机端实测。p16对速度、设备数、任务量、带宽突变后继续学习并恢复；这证明带适应训练的鲁棒性，不能当作零样本稳健保证。课程学习30→80设备；直接80设备训练60k epochs仍难收敛。p17真实testbed列为未来工作。

**指标风险**：p12平均成本仅统计成功epochs，另报TSR与ESR。继承时必须同时保留失败率、失败惩罚和无条件成本，防止仅成功样本的选择偏差。通信开销应包含邻居状态、Q/V知识、多个AKE轮次、全局奖励，而不是只报神经网络计算时间。p11的O(1/T)驻点性质不能写成原始受约束卸载问题的全局最优收敛；要核对引用假设是否覆盖实际非平稳共享actor训练。

## 5. 优先正文精读：P5 / DGOLB

**实际读取**：PDF p1、p3–15，对应刊物 p1644、1646–1658；重点为p3–6模型、p6–10算法、p10–15仿真。

**问题与机制**：多设备/多MEC服务器，任务可本地、合作设备、服务器执行或丢弃，优化设备总能耗并满足时间/能量/计算资源约束。所谓多因素不确定性主要体现为能量采集随机量、同目的地传输相互干扰、服务器竞争负载。先用deadline计算各执行模式最低计算频率并过滤不可行模式，按可行模式少者优先；构造低能耗卸载；再做迭代博弈与按0.6/0.9容量阈值迁移负载。每轮只更新能耗降幅最大的设备，再广播状态。

**与其他“不确定性”概念的边界**：本文主要对随机环境与状态相关干扰做模型化和仿真，并未从已读正文证明分布鲁棒、机会约束或最坏情形不确定集合保证。不能把标题的 uncertainty 自动当作未知分布下安全保证，也不能说其他论文没有考虑动态性。

**基线**（p11）：BiJOR（蚁群+单调优化）、DTSO（排队/序列二次规划）、DAEE（扰动Lyapunov）、MESON（DDPG）、EPD（概率deadline）。每次仿真30次运行取均值。仿真（p10–15）：MATLAB R2021a/Win11/i7-11800H/32GB；5km×5km区域、BS覆盖300m，设备随机置于服务器附近；默认100设备、10服务器，设备0.6–1GHz、服务器50GHz；任务100–1000 Mcycles、输入60–120KB、输出0.1–10KB，deadline1s；带宽10MHz；最多0.05J能量采集；设备数测至300。无真实原型。比较迭代次数不等于相同墙钟时间、采样预算或训练计算预算，尤其不能直接与DDPG训练epoch作同单位比较。

**应优先人工核查的理论/模型风险**（文本审计，未数值复现）：以下两项首要质疑——均衡/收敛推理、drop可行域——均为待独立核验事项，尚未核对原页图像、全部引用假设或作者实现，不能写作已推翻该论文或已证伪其算法。

1. p8 Lemma1/Proposition2以参与者和决策有限来论证NE，随即推到迭代停止和总能耗最小。有限博弈的一般存在性定理保证允许混合策略的NE；不能仅凭该定理推出纯策略最佳响应收敛，更不能推出社会能耗全局最小。参见[John Nash, Non-Cooperative Games, 1951 原论文](https://irving.vassar.edu/faculty/gj/FTU/io/literature/Nash51.pdf)。继承理论需要补纯策略结构、势函数/单调性和迁移步骤是否破坏它的证明；不要照抄“NE即最优”。
2. p5–6：drop模式设计算/传输时延与能耗为0，目标仅能耗最小，而式(12)又规定任务能耗严格大于0。需澄清drop的可行域、是否仅在不可执行时被动允许、显式丢弃惩罚或最低完成率约束。不能一边把任意drop放进自由优化，一边默认能耗最小不会全部drop。
3. p5合作能耗包含两设备收发及计算，但能量更新记账需逐设备核对；能量上界、采集时序、容量截断都应在实现中闭合。
4. 可行模式过滤依赖干扰和剩余资源，之后其他设备更新会改变这些量，需在最终决策重新验证可行性。p7“严格缩小”依赖至少一种模式确实不可行，不能当作对所有实例必然严格缩小的普遍定理。
5. “无全局信息”仍需每轮选择最大改善者、服务器任务迁移与广播；应计量实际通信、同步和状态新鲜度。

## 6. 其余四篇的正文核查摘要

### P1 / Kim et al.：可优先考察的公开代码基座

读取PDF p1、p3–4、p10及p11前半，并检索p12–16相关段落。二元全任务卸载/用户关联，联合计算与带宽分配，考虑电池；Amdahl定律区分可并行部分；闭式资源分配 + 价格/对偶分布式关联。假设邻近时刻信道变化小、服务器分开频带；每设备前任务完成立即产生下一任务，属于持续饱和负载。p10使用3GPP小小区模型、20–160设备、4–20服务器；以Llama2-7B和视觉模型设定负载及终端/GPU规格，但本文语境明确为仿真，不能把Galaxy/iPhone/RTX型号写成已搭建这批硬件。基线：Random、Max SINR、Max Compute、Combined，并允许固定概率本地执行；另扫描本地比例做Pareto比较。

论文p10给出[作者仓库 mwkim00/mec_uara](https://github.com/mwkim00/mec_uara)，本轮已实际打开：README准确对应论文，公开Apache-2.0，含configs、agent.py、env.py、main.py、run.py等，以及代码/论文符号差异说明；没有运行、未确认输出复现程度。适合后续先做静态审计及原图复现候选，但不能据此跳过场景匹配和强基线更新。其对偶界和离散原问题间的关系需保留原始限定。

### P3 / SMDRL：受限协调通信已有覆盖

读取PDF p1、p3与p10；其余系统页仅检索相关段落。虚拟能量队列处理长期能耗，消息编码/调度与TopK广播选择帮助多agent协调。原子二元任务，Rayleigh/正交子信道，不计信道干扰。p10 TensorFlow1.15仿真：20终端、8边缘节点、350m×350m；终端0.5–3.5GHz、边缘31.5–51.5GHz、带宽4–20MHz，任务100–1000KB、deadline5–30s；超过10次运行取平均并归一化。基线LC、EC、SAC、MADDPG。它已覆盖“学会只让关键agent发消息”这一宽泛命题；新工作若也用TopK/注意力压通信，必须指出机制层面新增什么，且不能只用相同无通信MADDPG作弱对照。

### P6 / LSCI：模型/API验证与网络仿真的边界

读取PDF p1、p3–5、p10–11，并检索p12–13性能段落。大时间尺度DDQN选缓存SLM，小时间尺度belief propagation分配本地/D2D/边缘推理；SLM预测及置信度 + 公共标注例子构造LLM in-context prompt，并非把一个LLM按层拆开。默认一BS/一边缘服务器、3UE、100m×100m；p4忽略下行返回时延，槽内信道固定。p11用户侧用BERT-large/base，分别在GLUE的SST-2/CoLA微调，以CoLA/SST-2/QNLI测试任务；GPT-3.5-turbo实际通过官方API调用。应写“真实文本模型/API级验证 + MEC仿真”，不能写“GPT-3.5在本地edge GPU部署”。API版本/调用日期、请求输出、分词和token长度、上下文样本数、失败重试、网络/API延迟均影响可复现性。

基线SIRB、SLWP、LSRG分别拆解SLM-only、无plug-in、贪心卸载；侧重内部消融。论文p11只说明loopy BP在稀疏长环情况下实践收敛较好，不应提升为所有拓扑都保证收敛。GPU缓存参数量限制不是服务器实际能耗测量。首页称有补充材料；本轮未获得、未确认其中是否代码。

### P7 / MobiSplit：移动性已是直接近邻

读取PDF p1、p4–5、p9–10、p14。DNN前缀本地/后缀edge，连接时间约束下优化时延+能耗，并用分布式拍卖协调。p4–5主要用CPU cycles/GHz解析推理成本；连接时长为(dmax−d)/v的恒速线性简化，并忽略干扰。p10 SUMO生成城市场景轨迹，30–100设备、5–25服务器、速度20–90km/h；模型AlexNet/ResNet18/VGG16/GoogLeNet，CIFAR-10；明确为仿真。基线列表正文实际列四项：Local-only、MCAIO、MSDA、TARFO，尽管引导句写“五个”。该差异应按实际实现/图例核对，不能补造第五个基线。

本文不能支持“中间特征天然有隐私保证”；正文只给解释性动机，未读到攻击验证或形式化隐私保证。继承前还应逐式核对任务前后缀覆盖约束、server容量是否为总和约束、用户关联索引，以及auction在异构资源需求和多卖家选择时的truthfulness条件。p5提取到的C7带全体双重求和≤1，很可能有符号/排版歧义，必须人工对原PDF并结合代码核对，不据此直接判定算法无效。首页摘要60%/20%是作者在其情景内报告的相对结果，不可外推为我们可达到的数值。

## 7. 开源与复现核查清单

| 论文 | 本文可见代码/补充入口 | 本轮实际核查程度 |
|---|---|---|
| P1 Kim | 正文明示GitHub | 已打开作者仓库、确认README/许可证/文件树；未运行、未做图表复现 |
| P2 PRAISE | 已读正文未见代码入口 | 检索精确标题/简称+github/code，未核实作者代码；不等于不存在 |
| P3 SMDRL | 已读正文未见代码入口 | 标题+github搜索未确认作者实现；有作者公开PDF |
| P4 SITOff | 已读正文未见代码入口 | SITOff/完整题名+github/source code，未确认作者实现 |
| P5 DGOLB | 已读正文未见代码入口 | 精确标题/Multifactorial+github，未确认作者实现 |
| P6 LSCI | 首页说明有supplementary material | 尚未获取补充材料，标题+github/code未确认作者实现 |
| P7 MobiSplit | 已读正文未见代码入口 | MobiSplit+offloading+github未确认2026论文代码；搜到旧网络协议同名与Kindle工具，不能误认 |

基线名称已经从实验设置读取；除P1自己的仓库外，本轮均未验证各基线作者仓库、依赖环境或代码对论文的一致性。“算法名已核实”与“复现已核实”分开记录。

## 8. 本地七篇之外的近三年补充检索

这是定向补查，不是完整系统综述，也不据此声称空白已穷尽。以下技术摘要仅依据所注明证据层级，未读实验正文。

| ID | 真实书目信息 | 阅读层级、相关性与边界 |
|---|---|---|
| E1 | Longbao Dai, Fanzi Zeng, Haoran Kong, Jianghao Cai, Hongbo Jiang, Keqin Li. **Throughput-Aware Cooperative Task Offloading in Dynamic Mobile Edge Computing Systems**. TMC 24(12):13276–13292, 2025. DOI [10.1109/TMC.2025.3592450](https://doi.org/10.1109/TMC.2025.3592450) | [作者公开PDF首页/摘要](https://www.cs.newpaltz.edu/~lik/publications/Longbao-Dai-IEEE-TMC-2025.pdf)级：LyFOTO结合扰动Lyapunov、FL、actor-critic，最大化长期吞吐并控制队列/能量；摘要称simulation。基线/开源未核实；不能将“动态+FL+队列”当作新命题。 |
| E2 | Ling Hou, Shi Li, Zhishu Shen, Jing Fu, Jingjin Wu, Jiong Jin. **Energy Efficient Offloading Policies in Multi-Access Edge Computing Systems With Task Handover**. TMC 25(7):9419–9436, 2026. DOI [10.1109/TMC.2026.3655433](https://doi.org/10.1109/TMC.2026.3655433) | [作者arXiv摘要](https://arxiv.org/abs/2306.15185)级 + [DBLP卷期](https://dblp.org/rec/journals/tmc/HouLSFWJ26)；预印本2023首次、2024末修订，不应当作2026首次提出的想法。RMAB处理异构用户与任务handover，两个可扩展online策略，数值仿真。正式版技术差异/基线/代码尚未核实。 |
| E3 | Zekai Sun, Xiuxian Guan, Zheng Lin, Yuhao Qing, Haoze Song, Zihan Fang, Zhe Chen, Fangming Liu, Heming Cui, Wei Ni, Jun Luo. **RRTO: A High-Performance Transparent Offloading System for Model Inference in Mobile Edge Computing**. TMC 25(11):19559–19576, Nov.2026. DOI [10.1109/TMC.2026.3712271](https://doi.org/10.1109/TMC.2026.3712271) | [作者机构页面](https://ro.ecu.edu.au/ecuworks2022-2026/9066/)摘要级，卷页由IEEE索引与机构PDF首页搜索结果交叉核对。record/replay合并逐算子RPC，重构静态算子序列，属于实现系统路线。不能只凭摘要宣称已核查其硬件/统计/基线。公开[arXiv 2507.21739](https://arxiv.org/abs/2507.21739)为2025预印本，正式版2026；作者代码本轮未核实。 |

E3部分二级学术聚合器把相邻文章的页码/DOI串到了RRTO：不采信这些错配。采用作者机构页面明确给出的3712271、IEEE摘要索引的19559–19576及机构PDF首页。补查结果也说明TMC同时存在算法/系统论文，但不能把样例推成“官方统一需要多少baseline/一定要原型”的投稿要求。

## 9. 建议采用的研究质量门槛（内部准则，不是TMC官方规定）

1. **问题先于算法**：先定义任务语义、观测信息、执行/通信时序及实际不可忽略的成本；用测量或原始材料证明瓶颈。不能仅因现有论文没同时堆叠若干关键词就断言有研究空白。
2. **继承公式必须闭合**：所有任务的完成/丢弃/截止状态、能量按物理节点记账、带宽/CPU总量、队列演化、迁移成本和状态时效都能落到实现。二元执行、可分割任务、DAG、DNN分割、LLM路由是不同对象，不能混用。
3. **可证明的范围说清**：凸子问题最优、原问题可行、驻点收敛、NE、近似比、统计改善分别标注。NP-hard不能只写变量类比，NE不能等同全局最优；理论引用假设须与实际算法一致。
4. **基线以能力和信息匹配**：至少包含适用的经典/强优化方法、同范式强方法、相关最近文献和关键消融；不同信息范围、重训条件、预算和失败处理须公开。具体数量取决于问题，不设TMC统一个数。
5. **报告无条件结果**：成功率/违约/丢弃、尾延迟与能耗一起看；成功样本均值不足。多种子、置信区间、训练与推理代价、墙钟时间、通信字节数、可扩展性和分布外变化应与主张对应。
6. **仿真与实现分层**：网络仿真、trace-driven仿真、真实模型profile、API实验、真实设备小原型各自能支持什么写清。若主张移动/真实时延/节能优势，至少校准影响结论最大的模型量；是否完整testbed由具体主张与资源决定，不能假称TMC一律要求。
7. **复现资产可审计**：记录论文版本、数据/模型revision、license、seed、依赖、配置、基线来源、图表生成与原始日志。存在GitHub不等于复现通过，未搜到代码不等于作者未开源。

## 10. 对下一步的限制性建议

先在现有工程和研究材料中逐项映射：它属于P1的全任务关联、P2的DAG/3D调度、P3/P4的受限分布式协调、P5的随机资源与博弈、P6的LLM路由/缓存，还是P7的移动分割推理；核对是否已经混入不兼容任务语义。当前尚没有证据支持直接另起一个“GNN+RL+移动性+不确定性”大框架。

优先形成三个可审查产物再选题：现有实现与公式的对应表、最接近论文在相同假设下的差异表、一个能展示主张边界的最小反例或小规模正确性验证计划。本轮不执行性能实验；特别是DGOLB的理论/丢弃记账、SITOff的全局奖励与通信代价、PRAISE的合并可行性，应在继承时优先核实。

## 附：本地原始资料路径

所有原文均只读，文件名前缀唯一：

- P1 `/Users/palma/Offloading/Distributed_Task_Offloading_and_Resource_Allocation_for_Latency_Minimization_in_Mobile_Edge_Computing_Networks.pdf`
- P2 `/Users/palma/Offloading/Dependency-Aware_Task_Reconfiguration_and_Offloading_in_Multi-Access_Edge_Cloud_Networks.pdf`
- P3 `/Users/palma/Offloading/Computation_Offloading_in_Resource-Constrained_Multi-Access_Edge_Computing.pdf`
- P4 `/Users/palma/Offloading/SITOff_Enabling_Size-Insensitive_Task_Offloading_in_D2D-Assisted_Mobile_Edge_Computing.pdf`
- P5 `/Users/palma/Offloading/Distributed_Optimization_of_Task_Offloading_and_Resource_Allocation_for_Mobile_Edge_Computing_With_Multifactorial_Uncertainty.pdf`
- P6 `/Users/palma/Offloading/Joint_Inference_Offloading_and_Model_Caching_for_Small_and_Large_Language_Model_Collaboration.pdf`
- P7 `/Users/palma/Offloading/MobiSplit_Mobility-Aware_Inference_Partitioning_and_Offloading_for_Efficient_Edge_Intelligence.pdf`

