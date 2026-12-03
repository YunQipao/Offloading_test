# B2-B2 最后一次有限修订提案：多块恢复与belief条件化CPU日历

2026-12-03；全新 Research Scientist。**建议将rev2交独立A/B与Director审批，尚未占用、批准或实施rev2。** 不自批，不启动实验，不改公共代码、raw、服务器或其他文件。本报告是可审查的有限方案，不是新颖性或性能认证。

## 阅读证据与已覆盖主张

按指派先读 `work/recovery/B_analysis.md`，再读现存B12 raw config/result/source、`work/recovery/engineering/spec.md`、`work/recovery/reassessment_scientist.md`及项目AGENTS。用纯JSON解析逐个读取12份result/config，核实实际发送序列和ΣC；未导入、运行或调用模拟器。source核读b_initial/b_observation/b_actions/b_advance/b_solver/b_choose/b_execute。未重做180项哈希认证；引用B分析的认证范围，不能声称本作者独立重验全部哈希。没有新环境评价、搜索参数或未来轨迹试算。

原失败永久保留：D1四法实际15；D2 one_step21、两normal及reference20；N0 one_step9、normal及reference8。参考prior值依次15/18/8；不能拿realized20与expected18混比。singleton下两normal源码完全相同。原one_step使用 `unlock+downstream` 重计CPU工作，并把迟到的应用完成消息当成预测前驱状态的必要条件；单CPU排队外部性没有进入目标。这足以停止原one_step性能主张，不足以否定尚未测试的多块可靠对象问题。

## 剩余空间与实质修订

值得一次受界限rev2的理由不是换CPU/loss找到正例，而是：原实现没有表达rev1明确提出的多块收齐/最后缺块，且原评分在无loss负对照已显现目标错配。修订同时恢复该状态，并用同信息、非双计的短时域完成时间规划替换即时CPU分数。技术挑战是：sender只有ACK/loss/app历史，CPU是否可用、前驱是否已完成须由共同模型与自身动作推断；后续动作必须依未来**实际可见观测**分组，不能对隐藏scenario逐条独立优化后再平均。

不宣称新算法：这是有限belief rollout向可靠对象调度的适配。核心可证伪问题变为：在固定CPU纪律、同样发送机会下，短时域接收/CPU预测是否严格优于两条正常恢复，并接近小型因果参考；若没有，则成熟恢复足够解释这组模型，停止复杂化。

候选冻结为“两次合法发送决策的belief lookahead + 固定criticality_recovery尾策略”。每次在共同belief B上比较合法首动作；到下一次合法机会，按截至该时的完整公开观测历史分组，每组共用一个第二动作；随后所有分支都执行下述固定normal尾策略到终止。代价只在任务最终stage真实完成时计一次C_i，规划根前已完成的常数可删除；中间CPU工作、unlock和尾部不再加奖励。只执行首动作并在下次机会重规划。第二动作不可因尚未观察的loss、receipt、CPU私态分支。空档期间照常演进CPU/反馈，没有自由发送。所有合法首/次动作枚举，无可调权重、无按结果选择尾策略、无自适应延长horizon。尾策略同样只能消费公开历史。该rollout不保证闭环优于尾策略；任何退化照报。

共同belief保留各scenario下由历史动作重建的收包位、CPU stage/结束时刻和待发消息，按真实收到的公共消息过滤；先验均等时被过滤后按条件概率归一。预测是合法模型计算，实际receiver/private/pending字段不得交给任何决策入口。两normal得到同样公共模型、先验、历史及可计算belief接口；其选择规则虽不使用CPU日历，也不能被人为剥夺ACK或应用消息。reference使用完全相同合法动作的完整belief Bellman，不能使用realized scenario。

## 正常对手、参考与last-block可区分性

四policy固定为：

1. **criticality_recovery**：declared-loss重传优先；其后按该task尚未收到完成反馈的stage CPU总量降序，再packet ID。这是rev1的正常恢复/端系统criticality适配，不声称数值复现He。
2. **last_block_first**：优先“declared-loss且本对象其余所有包均已ACK”的包，再其他declared-loss，再同一criticality/packet ID。只有ACK证明其他包到达才标最后缺块；不把sent-all或隐藏收齐当证据。singleton时仍与原normal退化，这正是必须改变对象结构的原因。
3. 上述固定两次决策rollout。
4. 相同信息、相同CPU/发送动作限制的精确因果belief参考。

仅将singleton改成多块仍可能让两normal沿每条被测轨迹完全重合：dense发送、反馈2、遇到单loss立即重传常只有一个恢复债务。故第三方必须核查**实际可达的动作分歧**，不能用源码名字不同充数。本提案只引入一个未筛选的新结构条件：发送空档累积多个已声明恢复债务。它是诊断条件，不是对蜂窝网络出现频率的断言。

## 固定三配置：12units，无搜索

两任务各两stage，stage 0→1、2→3；对象分别供对应stage输入。对象包数统一 **(3,1,1,1)**，packet编号按对象连续分配：obj0={0,1,2}、obj1={3}、obj2={4}、obj3={5}。所有包单位大小、传输区间[t,t+1)，成功receipt只在t+1，收齐全部包才使对象ready。CPU非抢占、idle时选最小ready stage ID，CPU/网络允许重叠。重传必须先declared-loss，重传成功；无取消、复制、额外连接或自由CPU调度。所有已到达消息和CPU/receipt边界事件处理后再决策。app反馈仍真实CPU事件+2。每次机会有合法包则必须发，不能故意避loss；无机会绝不能发送。

|固定ID|CPU(stage0..3)|发送机会|ACK/loss延迟|共同先验loss ticks；实际分支|deadline|
|---|---|---|---|---|---|
|R2-D1|4,1,1,2|0..15|send+2|{} 或 {1}，各1/2；实际{1}|30,30|
|R2-D2|1,4,3,1|0,1,2,3,8..19|send+4|{} 或 {0,1,3}，各1/2；实际{0,1,3}|30,30|
|R2-N0|1,1,1,1|0..15|send+2|{}，概率1；实际{}|30,30|

D1保留原长stage、loss-tick1的家族，只恢复多包；N0保留原CPU对称/无loss控制，输入对象非对称是预先披露的改变，因此不能再强称全问题对称。旧singleton N0的9对8仍永久保留。D2保留原CPU并引入唯一未筛的“反馈较慢+预定发送空档+短burst”结构条件；三个变化共同定义债务累积，不解释成三个独立参数因果效应。数值是无量纲机制点，没有经验数据来源；30仅宽松次要deadline，主目标仍ΣC，旧deadline/raw不变。所有方法共享该外生机会表和loss-tick先验；loss只作用新尝试，绑定机会不绑定packet/方法。没有场景搜索、种子搜索或选择最好分支。

D2可区分性的**未执行纸面见证**：criticality先发task0的packet0,1,2,3；burst使0,1,3失、2成功。tick8时三项loss与ACK2均已公开，CPU0尚不能运行。normal按ID先恢复0；last-block因obj1为singleton，先恢复3，而obj0还同时缺0、1，不满足最后缺块。因此两条normal在同一个合法、共同历史下确实不同；这不是候选收益证明。其余策略是否经历该history由结果决定，不能强制它们重放normal动作。

每配置×四policy×seed0=12个独立评价；无额外seed、realized分支重放或压力网格。每个评价仅一个真实分支轨迹。所有policy的prior expected ΣC可通过其确定冻结策略在belief上的纯递推计算获得，必须统一记录这些算法转移及CPU开销，不能只给reference expected而拿其他方法realized比较。如果该实现实际调用环境executor重放先验分支，则每次另计unit并在运行前改审批；不得藏入12。纸面核查不是环境run。新完整参考horizon固定48、belief状态cap150000；超限PARTIAL并计unit，无未登记加cap/延时/重试。机会总容量都是16；最多6 unique+3重传=9成功所需attempts，配置在机会数上可行，但不据此预言每法完成值。

## 与近邻的具体差异及证据界限

本作者本次未重新访问网页或全文，只据scientist已标阅读范围作候选边界，故以下为**INFERENCE/待独立复核**，不是新增FULL_TEXT查新认证。

- He等[2610.29337v1](https://arxiv.org/html/2610.29337v1)：已有动态workflow、在线criticality、下游ready及通信/计算调度；本候选不能再主张这些新颖。其已核读段落是BS观测下RB递减/全局资源，本候选固定CPU、不控RB，焦点是单sender共同belief中sent/acked/receiver-ready分离及合法恢复次序。若原文或其直接正常适配已含同信息恢复belief/日历并覆盖该问题，停止“新方法”主张。
- [SDTS作者稿](https://www.zhiqingtang.com/wp-content/uploads/2024/01/TMC2024.pdf)：已有联合启动/通信/执行与依赖调度，不能把联合规划或有限lookahead算新颖。拟区分仅是可靠多块收齐、延迟反馈和固定CPU下恢复/新字节选择；尚未全文排除其覆盖，不能据缺少已读信息宣布空白。
- 正常恢复已在旧三点达到参考；本次必须同时比较全重传优先和可区分最后缺块恢复。若两者足够，承认成熟恢复足够。候选CPU日历/rollout本身也是成熟技术适配；只有同信息可复核的结构差，才有后续研究空间。不能只赢旧错误one_step或RR。

## 最低成本验证、候选kill与本阶段决定

1. **先不花环境unit**：独立B核多包收齐、正时长、CPU边界；独立A核近邻和两正常策略权限。工程提交精确code/config/hash后，另核上述D2动作分歧、不同scenario同观测必须同动作、只在final stage计C一次。独立手算一段含loss/空档的时间线；不得靠候选作者给自己签正确性。
2. 只在A/B与Director批准、账本/资源/队列重新核实后执行12unit；保持旧B12全部记录不替换。记录公共历史、belief权重、每次候选动作与规划完成成本、真实收齐/CPU事件、ΣC/miss、unique/重传/总字节、16=发送+unused、CPU service+idle=drain horizon、算法states/transitions及runner资源。控制反馈费用仍E1抽象0，任何正结果不证明部署净收益。
3. **候选特定kill**：正确性通过后，若候选不能在预定义D1/D2任一点的prior expected ΣC严格优于两normal中较好者，停止该rev2控制方法；包括normal逐点达到reference的情形。只在actual selected loss分支占优、prior不占优，不算pass。若候选在N0严格劣于最好normal，且差来自短视/尾策略而非工程错，则视为原目标错配未可靠修复，停止当前候选，不再调horizon/尾策略。若严格差全由跳过多包语义、读隐藏状态、改变机会/CPU权限产生，则结果无效，不能宣称效果。
4. **REVISE限于正确性**：多包收齐/事件顺序/条件概率/成本重复的实现bug须暂停解释、留失败、审查后修正；不得借工程修复换算法、配置或损失先验。最后实质rev2若已使用，不再有rev3调参权。参考超过cap、接口不合法、资源无法核实或无法保证同信息，则保持INCONCLUSIVE/执行HOLD，不把计算阻断算科学NO-GO。
5. 若候选严格优于两normal且参考核验支持，N0不退化，只获结构性GO-EXPLORE继续证据资格，不自动GO-RESEARCH。优势若仅出现在D2累积债务条件，报告边界：D1无效、D2结构存在、现实频率/净控制成本未定；禁止挑邻点搜索后宣称稳健。下一阶段需另审合法栈接口、正反馈成本、估计误差与成熟预测CPU日历对手，不在本12unit中预支扩展。

**当前阶段建议：REVISE（提案待审），停止原one_step性能主张；完整B2-B2问题仍INCONCLUSIVE。** 这不是因Gate3不足拒绝探索；恰因存在可定位、可有限验证的状态与目标缺陷才提出最后一次机会。若独立A/B认为该修订完全等同成熟恢复/日历技术且没有值得辨别的结构命题，Director可不占rev2并停止当前方法；必须将“当前方法无进一步依据”与“所有可靠对象联合控制均被证伪”分开记录。
