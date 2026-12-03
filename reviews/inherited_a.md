# Independent Reviewer A：继承候选独立审查

审查日期：2026-12-03。对象仅为 I0-A 在途承诺感知异步卸载、I0-B 跨边缘部分上传进度复用、I0-C 版本有效性驱动撤销与复用。审查者没有参与这三个候选的生成，也未批准自己生成的 idea。先独立联网查最近论文和协议，再读 `literature_lifecycle.md`、`literature_mobility.md`，没有读取其他 Agent 的创意或审查结论；未做实验、未派生候选、未改被审查文件。

**没有一个候选已有充分证据可直接 GO。** 这里的 NO-GO 针对当前宽泛创新主张，不等于证明任何未来严格定义的窄问题都已被解决；REVISE 也不等于批准进入实现或实验。

| 候选 | 当前判定 | 被否定的宽泛主张 | 尚未排尽的范围 |
|---|---|---|---|
| I0-A | **REVISE** | 首次发现派发到兑现的延迟；首次将已派未到任务纳入状态；首次用预留防止并发超配 | 有限无线/CPU承诺、阶段性释放等具体联控是否有独立结构：**INCONCLUSIVE** |
| I0-B | **NO-GO，按当前核心表述** | 跨切换不从零上传、记录 offset/chunk、保留原执行锚点本身构成核心创新 | 独立服务器间、受限回传与分散输入下的特定在线问题：**INCONCLUSIVE**，尤其 CANDLE 正文未排尽 |
| I0-C | **REVISE** | 时间有效期复用、过期重算、新版本替代旧任务、等待后撤回本身构成创新 | 语义依赖版本导致执行中部分失效、保留仍有效工作等严格机制：**INCONCLUSIVE** |

## 核查一：I0-A 在途承诺感知异步卸载

### 直接证据

1. **Abe & Phung-Duc 2026，arXiv:2607.27976，已读相关正文。** §2–3 明确定义已路由到节点 i、尚处于延迟相位 l 的 `Z(i,l)`，状态同时含 Q 与 Z，式(2)–(4)跟踪流入、相位迁移和到达。因而“在途任务不能从状态里消失”已有直接建模。关键限制：两个无限服务器队列，路由式(1)依 Q 而非 Z；§6把利用分派器既有信息加权和部分观测列为后续方向。它不能被写成已解决有限 MEC 承诺控制。提交日期为 2026-07-30，当前是可核实预印本，未据此声称已获期刊同行评审。[原文](https://arxiv.org/html/2607.27976v1)

2. **He, Yang & Yu 2025，arXiv:2505.04942，已读模型、机制和历史信息讨论。** §1、§3 是远端单服务器站点和随机 travel delay，JSQ 造成羊群与振荡；RJSQ 以容量比例为主、少量最短队列路由。§6讨论完整历史的潜在改进上限，但结论依其重载缩放，不能推广为“承诺记录永远无用”。它既直接削弱问题发现新意，也提供不能遗漏的简单强对照。[原文](https://arxiv.org/html/2505.04942v1)

3. **Sparrow，SOSP 2013，已读 §3.5–3.6。** worker 先把 reservation 放入队列，到队头才取任务；最先就绪者获分配，剩余探测可主动取消。论文还明确分析取任务时空闲损失、取消 RPC 与预留已触发的竞争。若“承诺”就是占队列位置加晚绑定，核心机制已存在；它没有因此自动解决大输入无线传输、运行中语义失效。[原文](https://www.sigops.org/s/conferences/sosp/2013/papers/p69-ousterhout.pdf)

### 判决与边界

**REVISE；不可原样直接推进。** “异步”“加入 pending jobs”“承诺感知”不足以证明区别。至少要明确承诺到底锁定无线时隙、CPU配额还是队列位置，何时兑现、撤销后何时释放，以及这些区别为何不能由既有历史分派记账或 reservation 处理。这是对候选定义的证据要求，不是新的派生 idea。

两份被审查报告对上述三篇的覆盖基本准确。应特别保留 Abe 的“状态建模已有、控制策略未解决”界线，避免反过来把它判为完整撞车。强基线的概念比较必须包括 RJSQ、历史派发记账和 reservation/late binding；仅优于同步贪心队长不能支持研究价值。

## 核查二：I0-B 跨边缘部分上传进度复用

### 协议与端点锚定核对

- **tus：**核心协议对已有 upload URL 使用 HEAD 查询 Upload-Offset，再以 PATCH 续传；中断后复用确认进度已是明确协议语义。URL 后端如何保存或迁移状态不由核心规范强制。因此同一逻辑上传服务下更换无线接入点，不足以建立“部分上传消失”的前提。[官方协议](https://tus.io/protocols/resumable-upload)
- **QUIC：**RFC 9000 §9 支持路径迁移，§9.6明确 QUIC v1 不支持任意连接中途换服务器地址。保持连接身份与搬运 E1 已收应用字节是两件事。该限制只能证明 QUIC 单独不解决应用状态迁移，不能证明该迁移是新的研究机制。[RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html#section-9.6)
- **MPTCP：**RFC 8684 §1.4、§2所述是两个 hosts 间单一逻辑连接、多条 subflow 和连接级数据序列。它不自动把独立 E1 的输入状态放到 E2；多地址不能偷换为任意多个独立计算服务器。[RFC 8684](https://www.rfc-editor.org/rfc/rfc8684.html#section-2)

### 2026 阻断性近邻：CANDLE

已独立核实作者机构摘要与 IEEE 索引：*CANDLE: Connectivity-Aware Semantic Delegation for Energy-Budgeted Agent Reasoning in Intermittently Connected Vehicular Networks*，DOI 10.1109/OJVT.2026.3737480。摘要明确以可续传 custody token 让在途 reasoning step 跨 coverage gaps 和 RSU handover 存活，并联合 placement、fidelity 和能量预算。因而“首次让在途任务跨 RSU 切换继续”已不成立。[作者机构摘要](https://research.uaeu.ac.ae/en/publications/candle-connectivity-aware-semantic-delegation-for-energy-budgeted/)，[IEEE 摘要](https://ieeexplore.ieee.org/abstract/document/11710314/)

**访问级别仅 A（摘要）。** 本轮 IEEE stamp 正文入口失败；没有获得 token 的字段、持久化语义、块所有权、回传模型或接管协议。不能认定 CANDLE 已完整覆盖“跨独立节点的字节级进度复用”，也不能认定它没有。题名中的 agent reasoning 与泛型任务不同，不足以排除其机制相关性。

### 判决与边界

**当前核心表述 NO-GO。** 成熟续传机制足以否定仅以“不从零上传”为主贡献的叙事；这一判断不依赖把 CANDLE 摘要冒充全文。两份报告中的“继续访问旧锚点、需要时传缺块”属于必须默认存在的强工程对照；“QUIC不搬状态”不能成为反证式创新论证。

对于报告保留的受限回传、输入分散、跨窗口在线耦合，判 **INCONCLUSIVE**。目前未提供真实工作负载中强续传/旧锚点转发之后仍然显著损失的证据；未看到 chunk 状态出现在某篇优化论文里，不等于实际系统会丢掉 chunk。必须先完成 CANDLE 全文和既有放置/迁移方案的机制排重，才能重新评估，不能直接立项实验。

## 核查三：I0-C 版本有效性驱动撤销与复用

### Amadeo TMC：本轮成功读取相关正文

*In-Network Placement of Reusable Computing Tasks in an SDN-Based Network Edge*，TMC 23(2):1456–1471，2024，DOI 10.1109/TMC.2023.3237765。IRIS入口先失败，带 `#page=15` 的已索引入口后来成功，读到 §3.2–3.3、优化说明及结尾。证据级别可从原报告的 P+A 升为 **F（相关模型/讨论已读，不是逐行审计全部全文）**。[机构原稿](https://iris.unirc.it/retrieve/1b6271e5-71a7-4ceb-8d8a-7ef4960b73e9/AMADEO_2023_TMC_IN-NETWORK_postPrint.pdf#page=15)

模型将任务设为 atomic，在有效期内完整复用输出，否则重新取输入并从头计算；多输入的有效期取最低值。结尾明确环境/输入突然变化可能使结果提前失效，并讨论输入源宣布有效期及 no-cache/must-revalidate。后者是未来扩展讨论，不能写成已实现执行中撤销/部分成果保留；也不能说论文完全忽略输入变化。它直接否定“首次有效期感知复用”，未证明严格语义版本联控已全撞车。

### 撤销与新鲜度的独立交叉核实

- Han 等 *Impatient Queuing* 的作者机构/预印本摘要明确允许任务从 MEC 队列退出并选择本地计算；不能把“等待后撤回卸载”作为新机制。本轮独立只核到摘要，具体非抢占等模型细节仍按原报告的正文证据归属，不冒充自己重读。[作者机构](https://neclab.eu/fr/research-groups/6g-networks/publications)，[预印本](https://arxiv.org/abs/2105.11727)
- Zhu & Gong 的 *Optimizing Peak Age of Information in MEC Systems* 原摘要明确研究新到更新抢占旧计算和非抢占两种系统。因此将“版本”仅解释为更新包生成序号，且新来即废旧，会落入已有 freshness/preemption 问题。[原文及摘要](https://arxiv.org/html/2404.02700v1)

### 判决与边界

**REVISE。** TTL/相似度门控、最新版本胜出、取消旧计算三者的组合不能自动构成新颖性。若仅是上述含义，独立核心应判 **NO-GO**。

继承材料所指“依赖变化只使部分旧工作失效、其余仍可复用，并与在途撤销相耦合”的严格问题尚 **INCONCLUSIVE**。原因是候选没有可检验的有效性关系和完整动作语义，加之相关增量计算/依赖失效文献尚未被本轮系统排尽；不是因为已证明不存在前人。尤其不能以 Amadeo 使用 atomic task 为由就批准任何子任务版本方案。

## 独立审查的证据限制与最终处置

本轮直接证据足以拒绝三个宽泛首创表述，但不足以证明三个窄问题均完整撞车。A、C要求重写边界后再审；B按当前核心表述停止作为主创新。**没有 GO、没有推荐开展实验、没有确认 TMC 级研究空白。**

文献与协议真实存在、段落相关，不等于候选已有必要性和价值证据。下一次审查须能逐条回答：已知最强机制为何不能处理同一输入条件，候选新增语义是否改变可行集/最优动作，及其问题是否在真实工作负载发生。尚未取得全文的 CANDLE，只能标为阻断式近邻待排除，不能用来作“已全覆盖”的终局证据。
