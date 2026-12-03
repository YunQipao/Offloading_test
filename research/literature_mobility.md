# 独立文献核查：移动切换下的上传进度复用、迁移与结果交付

检索日期：2026-12-03。首轮独立完成，未读取其他创意 Agent 的结论；未运行实验、未连接服务器。仅写本报告。检索覆盖 2024–2026 年 TMC/邻近论文、经典 Follow-Me Cloud 和成熟传输/上传协议。

## 结论与可信度

**“跨边缘节点复用已上传部分，避免移动后从零上传”本身不是可靠的新颖性主张。** 同一逻辑服务的断点续传早已成熟；接入点改变也不等于计算服务必须改变。真正换到独立边缘机器时，QUIC/MPTCP 不会自动搬运应用数据，但 chunk/offset + 旧节点转发/共享存储已构成直接的工程解法。将这些机制接入现有卸载优化，再加 DRL，不足以证明强 TMC 创新。

**可保留为待证假设**：在不共享存储、回传受限、任务可跨多个接触窗口且已有输入分散在多个节点时，输入放置、执行位置和结果路由的在线联合决策可能有价值。但本轮没有找到“真实系统在采用强续传/转发基线后，仍因这个耦合产生显著损失”的直接测量证据；不能宣称 gap 已成立。另有 2026 CANDLE 的摘要直接提出可续传 custody token 和 RSU handover，必须作为阻断式近邻核查。

## 协议核查（区分连接迁移与应用状态迁移）

| 机制与一手来源 | 已直接解决 | 没有直接解决 / 需要附加条件 | 可见性 |
|---|---|---|---|
| [RFC 9000 QUIC](https://www.rfc-editor.org/rfc/rfc9000.html)，2021，§9、§9.6 | 客户端换 IP/端口、网络路径验证，连接与流连续 | QUIC v1 不支持任意连接中途换服务器地址；新机器若接管，需要传输/应用状态协同，不能仅凭 Connection ID 假定数据已在那里 | 读规范相关正文 |
| [RFC 8684 MPTCP](https://www.rfc-editor.org/rfc/rfc8684.html)，2020，§2.4、§3.3 | 多子流共用数据序列号和接收缓冲，失效路径数据可经另一子流发送 | 多地址属于同一逻辑端点；不负责把已接收数据从 E1 搬到独立 E2 | 读规范相关正文 |
| [tus resumable upload 1.0.0](https://tus.io/protocols/resumable-upload.html)，2016 | HEAD 取 Upload-Offset，PATCH 从 offset 继续；concatenation 支持部分上传合并/非连续块 | 规范不强制后端布局；跨机器须让 upload URL 能解析到同一上传状态，或迁移已有内容 | 读核心及扩展正文 |
| [Amazon S3 multipart upload](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html) | upload ID + part number，暂停/恢复、并行、只重传失败 part，完成时组装 | 这是对象服务语义，不自动选择 MEC 执行节点，也不免费复制跨边缘状态 | 官方文档正文 |
| [Google Cloud Storage resumable upload](https://docs.cloud.google.com/storage/docs/resumable-uploads) 与 [区域约束](https://docs.cloud.google.com/storage/docs/access-control/signed-urls) | session URI 可在通信失败后继续；已持久化字节无须重传 | 上传 session 固定于初始请求区域，说明“续传”与“把服务搬近移动用户”是不同问题 | 官方文档正文 |
| [IPFS content addressing](https://docs.ipfs.tech/concepts/content-addressing/)、[CID 规范](https://specs.ipfs.tech/cid/) | 分块、内容标识和完整性校验，提供块级去重/缺块获取的基本工具 | CID 不代表数据已经可达，也不决定何处缓存/计算；节点需能找到持有块的提供者 | 官方文档正文 |

**不能采用的推理**：“QUIC 不自动迁移服务器，所以字节级复用是新贡献。”规范只划定一层职责，不能排除应用层续传、代理、共享对象存储、状态迁移等成熟组合。

## 近邻论文：正文核查

### 1. MobiSplit（2026 TMC，本地最终刊版）

Peng Wang, Wen Sun, Yi Yang, Dusit Niyato, Dapeng Oliver Wu. *MobiSplit: Mobility-Aware Inference Partitioning and Offloading for Efficient Edge Intelligence*. TMC 25(3):3969–3984, March 2026；online 2025-10-13。[DOI](https://doi.org/10.1109/TMC.2025.3620438)。本地 PDF 共 16 页，已直接提取并阅读 III-A–E（刊页3971–3973）、算法与评价相关页；不是仅凭摘要判断。来源路径：`/Users/palma/Offloading/MobiSplit_Mobility-Aware_Inference_Partitioning_and_Offloading_for_Efficient_Edge_Intelligence.pdf`。

- 正文：本地执行前缀，上传中间特征，边缘执行后缀；以任务完成时间不超过终端与服务器连接时间约束可行性。连接时间用距离、覆盖半径和恒速线性运动估计。传输成本按中间数据量除以速率建模。
- **核查所得**：相关模型没有以“各节点已收到哪些输入块/offset”为决策状态，也没有单任务跨接触窗口续传协议。它主动避免任务超出连接窗口，并非证明切换后必须重传。
- 评价：正文说明以 synthetic/SUMO mobility 和仿真为主；不能从其“任务中断”动机推导出已有部署普遍丢弃部分上传。单次窗口约束是建模范围，不等于现实系统限制。
- 创新风险：仅放宽其连接时间约束，再允许续传，是自然扩展。若仍做相同的分割、服务器选择、延迟能耗目标，差异可能过小。

### 2. MCSA / MLi-GD（2025 TMC）

Xin Yuan, Ning Li, Kang Wei, Wenchao Xu, Quan Chen, Hao Chen, Song Guo. *Mobility and Cost Aware Inference Accelerating Algorithm for Edge Intelligence*. TMC 24(3):1530–1549, March 2025；online 2024-10-25。[DOI](https://doi.org/10.1109/TMC.2024.3484158)；[作者预印本全文](https://arxiv.org/pdf/2312.16497)；[作者机构元数据](https://researchportal.hkust.edu.hk/en/publications/mobility-and-cost-aware-inference-accelerating-algorithm-for-edge/)。已读预印本动机、网络模型与 §5 mobility（PDF页10–12）；17页预印本与20页刊版可能不同，未声称读过最终刊版全文。

- 明确列出移动后的三种选择：重新计算模型分割/资源分配；把推理任务经新 AP 转回原服务器；把原服务器后缀模型迁到新服务器。正文因模型迁移成本与分割不适配，最终优化前两种。
- 原服务器路径的代价包含中间数据和最终结果的路径变化，并用 hop/带宽刻画。
- **边界**：已读模型关注连续推理与切换策略，没有看到单任务输入在多个节点上的部分上传集合。但“转发回原服务器并交付结果”已直接存在，不能作为新动作。
- 其简单强机制已经是“重新放置 vs 保留执行锚点”的成本比较。研究必须区分输入数据迁移、模型迁移和正在执行的计算状态迁移。

### 3. SR-CL（2025 TMC）

Zheyi Chen, Sijin Huang, Geyong Min, Zhaolong Ning, Jie Li, Yan Zhang. *Mobility-Aware Seamless Service Migration and Resource Allocation in Multi-Edge IoV Systems*. TMC 24(7):6315–6332, 2025。[DOI](https://doi.org/10.1109/TMC.2025.3540407)；[作者预印本全文](https://arxiv.org/pdf/2503.13494)。已读 §3系统/迁移/通信/计算模型、§4核心方法与 §5.3 testbed；PDF页眉仍标XX2024，不能据此误标发表年。

- 系统明确区分当前接入边缘 i 与服务实例所在 j；离开 j 后仍可经稳定回传把任务送到 j。每时隙产生新任务，迁移代价由服务数据量、回传带宽、hop 构成，整任务通信量 D/r 单独计入。
- **核查所得**：没有把正在上传输入的已收字节作为状态；结果下载因数据小而忽略。不能泛称它忽视迁移—通信—计算耦合，该三者正是优化目标。
- 验证称“testbed”，具体是 PC 上 OMNeT++/INET/Simu5G、两 gNB 和移动 UE 的仿真测试床，不是物理路测证明。
- 剩余问题若强调结果交付，必须证明目标工作负载的结果既大又会跨窗口；简单分类推理很可能不满足。

### 4. AI-enabled spatial-temporal migration（2024 TMC）

Chenglong Wang, Jun Peng, Lin Cai, Hui Peng, Weirong Liu, Xin Gu, Zhiwu Huang. *AI-Enabled Spatial-Temporal Mobility Awareness Service Migration for Connected Vehicles*. TMC 23(4):3274–3290, April 2024；online May 2023。[DOI](https://doi.org/10.1109/TMC.2023.3271655)；[作者全文](https://www.ece.uvic.ca/~cai/tmc24-migration.pdf)。已读 §III系统与能耗、预测错误代价相关正文，全文17页可见。

- 切换后所有上下行数据经回传继续访问 source server；QoS 不足才迁移，迁移中也用 handover 保持服务。迁移时本地复制共同应用数据、传送用户私有数据。
- 直接连接/转发/迁移三种状态均建模，分别计上传、下载、私有状态和本地复制成本；还考虑提前、迟到、错误迁移。
- **判断**：不是字节块级优化，但已否定“基站切换使上传状态自然消失”的叙事。它提供可复用的强基线：继续锚定原服务器，按成本和 QoS 决定是否迁移。

### 5. INP / MDP / MUP（2025 TMC，协议级近邻）

Shouxi Luo, Peidong Zhang, Xin Song, Pingzhi Fan, Huanlai Xing, Long Luo, Hongfang Yu. *Domain-Specific Transport Protocols for In-Network Processing at the Edge: A Case Study of Accelerating Model Synchronization*. TMC 2025。[DOI](https://doi.org/10.1109/TMC.2025.3552220)；[作者全文](https://shouxi.name/publications/tmc25-inp.pdf)。已读 §IV–V进度同步/缓存/可靠上传、§VI-B移动失败讨论、§VII验证方法，17页作者接收稿。

- 将上传拆为设备—edge box—FL server 两阶段，边缘保存收到未发送/已发未确认 chunk，并控制缓存、流量和进度同步；MUP 客户端维护未成功上传集合。
- §VI-B 的 mobility/failure 主要以 top-k/deadline FL 容忍与 timeout 发送部分聚合结果处理；已读内容没有展示单设备在多个 edge box 间接管输入块的 handover 协议。
- **风险**：笼统主张“首次在边缘保存部分上传/以 chunk 进度为状态”明显过强。这里的 progress synchronization 是多个设备为提高聚合/缓存利用而对齐进度，与移动单任务续传不同，但底层积木高度接近。

## 经典、2026 与可见性较低的高风险近邻

### 6. Follow-Me Cloud（经典服务连续性）

Tarik Taleb, Adlen Ksentini, Pantelis A. Frangoudis. *Follow-Me Cloud: When Cloud Services Follow Mobile Users*. TCC 7(2):369–382, 2019；DOI/early access 2016。[DOI](https://doi.org/10.1109/TCC.2016.2525987)；[作者全文](https://www.eurecom.edu/publication/4897/download/comsys-publi-4897.pdf)；[可读预印本](https://arxiv.org/pdf/2201.05068)。注意 arXiv 2022 是上传时间，不能当作新论文发表年。读了服务连续性与 §6 SDN/LISP 实现部分。

它以 MDP 权衡迁移代价与用户体验，SDN/LISP 保留服务会话，并展示 VM live migration。SDN 实现保持 VM IP/配置，测试床使用共享存储和 VMotion。因此“服务跟随移动用户、会话不断”是经典问题；此架构不等于独立边缘之间免费续传，但会话/状态保留不能视为空白。

### 7. CANDLE（2026，必须追加全文核查）

Muhammad Ali, Tariq Qayyum, Zouheir Trabelsi. *CANDLE: Connectivity-Aware Semantic Delegation for Energy-Budgeted Agent Reasoning in Intermittently Connected Vehicular Networks*. IEEE Open Journal of Vehicular Technology，early access 2026-09-28，1–16。[DOI](https://doi.org/10.1109/OJVT.2026.3737480)；[IEEE摘要](https://ieeexplore.ieee.org/abstract/document/11710314/)；[作者机构记录](https://research.uaeu.ac.ae/en/publications/candle-connectivity-aware-semantic-delegation-for-energy-budgeted/)。

**仅摘要与元数据可见，未取得正文**。摘要直接说：多步推理任务的连通窗口可在单任务内出现/消失，联合决定 placement（local/V2V/edge/cloud/deferral）和语义 fidelity，以 Lyapunov 控制预算；使用 resumable custody tokens 使在途推理步骤跨 coverage gaps 与 RSU handovers 生存。其“token”到底保存逻辑任务、chunk还是offset不能从摘要断言。它已经足够阻止“首次支持跨切换任务续传”的宽泛新颖性表述。

### 8. Task completion-oriented migration（2026）

Jing Liu et al. *Task completion-oriented service migration for connected autonomous vehicles in multi-server edge computing*. Computer Networks 287:112533, September 2026。[DOI](https://doi.org/10.1016/j.comnet.2026.112533)；[出版社摘要/预览](https://www.sciencedirect.com/science/article/abs/pii/S1389128626005451)。仅摘要、引言和 section snippets；未读系统模型全文。它联合任务紧急程度、完成率、时限、迁移能耗与成本；两阶段任务卸载与迁移优化。不能据摘要判定是否支持字节级进度，但“完成率+迁移+多约束”同样不是独有组合。

## 最强简单机制：应当先默认它存在

以下是本报告的系统设计推断，不是某一论文已验证的结果。

1. 为每个不可变输入分配 task ID + version + offset/块 bitmap；服务器持久化确认后的输入。用 tus 或 chunk upload 实现续传，保留终端原输入至完成确认。更换无线接入点时，优先继续向原逻辑服务上传，QUIC/MPTCP 或重建应用会话都可作为传输层选项。
2. 有回传可达性时，新接入节点只做代理，原节点保留输入和执行；结果经新节点转发。服务位置与接入位置解耦。
3. 真要将执行改到 E2，只缺多少取多少：E1 转发已收部分，终端发送剩余部分；若 E1 链路更慢，也可选择终端重发。分块哈希/bitmap 可避免重复和识别输入版本；它们是实现工具。
4. 用预计完成时间在“留在 E1”“复制进度到 E2”“从终端重发至 E2”间做阈值比较，并加入队列等待、剩余计算和输出路由成本。单任务、已知速率、少数节点时，枚举成本即可；不能直接跳到复杂学习器。

示意：若总输入 B、E1 已有 p，迁至 E2 的输入准备时间在两路并行且无共享瓶颈时可粗估为 `max(p / backhaul_E1E2, (B-p) / uplink_E2)`。这只是用于暴露假设的近似；共享链路、队列、流水执行和重复确认会改变它。把 p 引入延迟式本身是自然建模，不等于新算法。

## 问题真实性：已有证据与缺失证据

**已有支持**：协议文档证实断连中途续传有实际需求和成熟实现；上述 TMC 正文确认远端锚定会增加回传代价、服务迁移有额外状态传输成本。MobiSplit 与 CANDLE 的问题设置表明有限连接窗口确实是研究关注点。

**缺失且不能补写的证据**：本轮未获得实际 MEC 应用的包/块级测量，无法给出切换时未完成上传比例、块在多节点分布的频率、生产系统重传字节量、或强续传基线后的性能损失。MobiSplit 的仿真任务大小/时限和 SR-CL 的 Simu5G 验证不能替代这些测量。因论文不建模 chunk，不代表真实系统没有 chunk。

**必要边界**：若逻辑上传服务/共享存储稳定、原节点仍可达、结果很小，则进度复用只是成熟续传，联合结果交付可能收益有限。若任务必须在一次窗口内结束，跨窗口复用也不一定增加有效完成数；如果输入随时间变更，旧块可用性需要版本语义，而不能把旧字节一律算作“可复用进度”。

## 创新风险与停止条件

- **高风险/不建议单独推进**：首次部分上传复用；首次移动后续传；首次把上传/迁移/执行延迟相加；首次结果转发；仅为模型增加剩余数据量状态，再换一个 DRL 算法。
- **可能但未证实**：在同一任务跨窗口、输入副本分散、回传和存储受限的场景，是否存在强简单策略无法处理的在线结构，以及可证明的代价/期限保证。应先证明该场景真实且非极少数；仍必须与 CANDLE 全文和现有数据放置/服务迁移研究对齐。
- **停止条件**：若 offset/chunk + 继续锚定原端 + 缺块转发的强简单机制已接近上界，或输出成本可忽略，应该放弃把它包装成 TMC 主创新；可作为系统实现能力或其他更强问题的支撑机制。

本轮结论：**找到真实问题部件和大量直接覆盖机制，尚未找到足以支持强新颖性声明的空白。** 可继续核查 CANDLE 全文和真实工作负载，但不应凭“几篇论文未显式写 offset”制造研究 gap。
