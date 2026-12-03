# B2-B2 rev2 独立 Reviewer A：新颖性／价值 Gate1

日期：2026-12-03。结论：**GO-EXPLORE，仅限所冻结12-unit诊断；novelty 2/5（成熟技术适配的暂定评价），不是GO-RESEARCH或执行授权。** 原one_step性能主张NO-GO；可靠多块对象问题本身仍INCONCLUSIVE。rev1已用1/2，rev2仍须Director决定是否正式占用最后实质修订。

## 证据、独立性与阅读范围

先读项目AGENTS恢复条款；再实际纯JSON读12个 `results/raw/20261203T1452*` 的config/result，核读其中共同源文件全部B状态、动作、转移、solver、choose和execute；然后读 `work/recovery/B_rev2_proposal.md`，最后读 `B_analysis.md`。12个raw source独立SHA256均为 `22ea4209c095b857372acc21c05f3d8d745d52893fb7673236fd4035f5110a52`。没有重验分析报告全部180项hash，不借其结论冒称独立认证。只写本文件；没有运行、导入target、编译、模型调用、实验、服务器或子代理。新工程目录在本次检查时尚未存在，本报告只审提案；精确新source/config认证归独立模型Reviewer B。

实际访问一手来源，均为PARTIAL_FULL_TEXT，不宣称穷尽全文：

- [He等，2026](https://arxiv.org/html/2610.29337v1)：HTML无固定页码，读摘要、§III-A通信、III-B、III-C、IV-A/IV-B（网页行44–75、120–188、192–219）。
- [Lou等，SDTS，TMC 2024作者稿](https://www.zhiqingtang.com/wp-content/uploads/2024/01/TMC2024.pdf)：PDF第1、4–7页（印刷1586、1589–1592），摘要、模型和算法段；未完整审15页或实验真实性。
- [Amer等，Partial Order Transport](https://www.eecis.udel.edu/~amer/PEL/poc/pdf/IEEE.ACM.paper94.pdf)：作者站PDF第1–2页，摘要/引言。
- [Marasli等，Optimizing Partially Ordered Transport](https://www.eecis.udel.edu/~amer/PEL/poc/pdf/mmm96.pdf)：作者站PDF第1–2页，摘要/引言。
- [RFC9000](https://www.rfc-editor.org/rfc/rfc9000.html#section-2.3)：§2.2–2.4；[RFC9218](https://www.rfc-editor.org/rfc/rfc9218.html#section-12)：§1、10、12。这些支持接口边界和成熟机制挑战，不是已验证某个库的API。

## 1. 已覆盖主张 covered claim

原raw事实：D1四法ΣC=15；D2 one_step=21、两normal/reference=20；N0 one_step=9、两normal/reference=8。reference prior expected依次15/18/8，不能把D2实际20与期望18混比。singleton时两个normal的选择key逐字相同。原分数 `unlock + critical` 把当前stage CPU又计一遍，并把迟到app完成反馈当作前驱完成预测门槛；它没有用真实单CPU最终完成成本吸收排队外部性。负结果不应被rev2抹掉。

He已有动态workflow、通信引起下游ready、criticality、历史条件Bellman和lookahead；其§III信息含ready/finished和剩余工作，控制placement、RB与edge CPU，通信是按RB服务递减的工作量。读到的模型没有本提案显式的sent/ACK/receiver收齐分离、宣告loss后块选择及延迟CPU消息belief。**这是读过模型的具体差异推断，非断言全文绝无相关机制。** 不能宣称workflow-aware联合控制或lookahead新颖。[He](https://arxiv.org/html/2610.29337v1)

SDTS已有startup下载、依赖数据与计算完成日历的联合安排，使用downstream rank与云克隆；给定DAG和传输时间，目标makespan。读过段落没有延迟ACK多块恢复belief；新提案固定单CPU、无placement/clone，目标ΣC。不能把日历预测、就绪或联合调度本身算新。[SDTS](https://www.zhiqingtang.com/wp-content/uploads/2024/01/TMC2024.pdf)

部分有序对象、可靠对象服务以及选择发送次序改善应用延迟已有长期先例；本候选也不允许对象丢弃，不能把“部分对象未齐”误称新partial-reliability。[Amer](https://www.eecis.udel.edu/~amer/PEL/poc/pdf/IEEE.ACM.paper94.pdf)、[Marasli](https://www.eecis.udel.edu/~amer/PEL/poc/pdf/mmm96.pdf)。HTTP优先级与非增量消费已有成熟概念，RFC9218 §12更直接讨论重传与新数据竞争及按应用优先级选择；这是强覆盖挑战，故“应用优先重传”绝不是剩余新颖点。[RFC9218](https://www.rfc-editor.org/rfc/rfc9218.html#section-12)

## 2. 剩余空间 remaining space

可探索的命题很窄：sender在相同公开历史/先验、固定receiver CPU纪律和外生发送机会下，利用多块收齐与CPU队列的belief预测，两次决策rollout能否降低最终ΣC，超过全重传优先及ACK证明的last-block恢复。新对象(3,1,1,1)使“其余块已ACK”成为非平凡条件；直接用完成成本替代双计CPU分数是明确的目标修复。它是成熟belief/rollout向该可靠对象控制的适配，不是新Bellman算法或保证。

本次查阅没有证明“同一问题+相同信息+相同合法动作”已被某近邻完整解决，亦没有证明这种适配值得TMC。单凭算法家族成熟就拒Gate1，或要求现在拿Gate3论文深度，均不符合恢复规则。2/5足以容许低成本、有杀死条件的一次诊断。

D2的纸面见证可独立核查：normal先发0,1,2,3；tick0,1,3新尝试失、2成功。tick8全部ACK/loss均已到，欠0,1,3；obj0尚缺0和1，obj1的singleton3为已声明最后缺块。criticality同task排序先0，last-block先3。两normal确有可达分歧，不再只是名称。此见证没有计算候选收益，不是实验结果。

## 3. 技术／模型缺陷 technical/model defect

D2是看到旧12点无收益后新设计，明确是outcome-informed机制诊断。反馈+4、发送空档、burst三项一起变，不能从正例拆出单一因果效应；更不能据此声称普通蜂窝/MEC人群经常出现或稳健获益。尚无参数经验来源、真实接口和成本证据。不过设计目的可明确追溯到“同时形成多个恢复债务以区分normal”，无扫描结果、无可调rollout权重、D1/N0及CPU家族保留。故我接受为**披露后的一次结构性反例检验**，不认定为已获支持的参数钓鱼研究结果。

D1/N0仍是控制但不完全复现旧环境：六包非对称对象、机会16、deadline30都改变；N0不再是完整问题对称负控。重传永成功、两点完美共同先验、固定服务/CPU纪律、零反馈字节与成本、work-conserving且无主动等待都很强；结论只限此动作集。reference最优不代表现实最优。候选两步后固定尾策略，闭环重规划也无单调改进保证。其功劳不能只是修复原错误one_step；必须胜过较好normal。

“packet”必须解释为可控协议中的可靠对象块。合法研究假设可以是自定义消息协议，暴露块ACK、loss声明、下次可发块和receiver应用反馈；不能声称普通TCP socket允许应用挑选下一重传包。QUIC标准建议应用stream优先级，但不定义通用精确包重传API，stream/frame/packet也不是同一边界；RFC不等于实现已验证。[RFC9000 §2](https://www.rfc-editor.org/rfc/rfc9000.html#section-2.3) 实际接口未核实不会自动杀Gate1模型，但阻止当前部署收益主张。

## 4. 解决证据 resolving evidence

先由独立B与Director审精确实现，确认收齐全部块才ready、正时长和事件边界、机会空档无发送、loss只作用新尝试且不读未来、同公共观测历史共用后续动作、权重条件化、最终任务C仅计一次、reference相同合法动作。两normal有相同信息权限；不需强迫其使用全部belief，但不得剥夺消息。算法内部scenario递推须标规划成本，不是隐藏的环境重放。

冻结全部12结果和失败，不额外种子/分支重跑；比较所有法统一prior expected ΣC，另列唯一实际分支ΣC、开销与完整事件。接受提案kill：D1/D2均不能严格优于较好normal则停止此方法；N0比normal差则停止；同normal到reference则复杂化失据。正确性bug只能暂停修复，不能换horizon/尾策略/参数；cap超限是INCONCLUSIVE，不能以未完成计算冒称科学失败。

正结果若**只在D2**出现，唯一许可表述为“预先冻结的发送空档+较慢反馈+burst债务累积条件存在策略差异”；不得称普通真实场景总体改善。若D1也有益，只能分别报告固定机制点。E1单独不能升正式Gate2。

## 5. 最便宜验证 cheapest validation

先零环境unit：手算上述D2分歧；查同观测两分支动作一致；独立手算含收齐/CPU占用/空档的一段。随后最多三配置×四法×seed0=**12科学units**，一次实际轨迹/评价；任何executor重放应另计并重新审额度。所有等待、失败、超时保留，无第13个“顺便”评价。本报告没有执行这些步骤。

以后最便宜E4（不属本次授权）不是大规模部署：选定一个可改端系统协议或真实库，先只读核对其块/stream优先级、ACK/loss与应用反馈API；再另审一个两端小型trace，注入固定loss/空档，记录选择请求、真实线速发送、块收齐、CPU事件、反馈字节/处理耗时与拥塞/流控。若不能控制所需粒度，需明确研究自定义协议成本或停止该接口主张。此E4验证合法动作及可观察性，不证明现实频率；频率与净收益还需后续工作。

## 6. 当前阶段决定 current-stage decision

**GO-EXPLORE（有界模型探索资格）**：提案存在明确状态恢复和目标修复，有可区分normal、共同信息reference及有限杀死标准；批准理由是可检验的成熟技术适配，非宣称全面新颖或已有收益。**执行仍HOLD**，等待独立B精确code/config正确性和Director资源/账本/队列/whitelist批准。工程提交不能自批。

**NO-GO范围**：原one_step优越性、应用优先重传/critical path/rollout本身新颖、TCP精确重传API、E1代表现实人群/自动Gate2。**未决范围**：rev2实际是否胜normal、是否值得继续研究、协议净成本与实际频率。最后实质rev2用后不再凭失败换第3套科学参数；保持旧失败和新失败可审计。
