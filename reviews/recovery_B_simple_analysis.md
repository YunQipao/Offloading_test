# B2 rev2：六个成熟简单基线的独立结果分析

2026-12-03；FreshIndependentResearchAnalyst。**D1 的 prior 优势消失，N0 的优势被 total-work 完全解释；D2 仍有 prior ΣC 24 对27的有限差距。** 因此原先相对两个正常恢复规则的表述必须收窄。当前只保留 D2 诊断条件下继续 GO-EXPLORE 的依据，不能把此结果升级为 Gate2、通用算法优势或 TMC 价值认证。

## 读取顺序与权限边界

先直接读新 adapter 源码、六份 raw config/result/final_record 和事件，再读取 `work/recovery/B_rev2_baselines/spec.md`。独立从原12份 raw 重读 candidate/reference/normal 结果，不采用 Director 口述数字；未依赖作者的预期结果表。只读取、解析和检查既有文件，未导入目标、调用 transition/execute、编译/测试、生成新物理轨迹、访问服务器或新增配置/环境单位。唯一写入为本报告。无 revision3；候选、参考、基础物理模型和其界限均未改动。

## 源码、依赖、身份与配置检查

adapter 的 SHA256：`4e069a493c49be92bcdb8ead55615ff6c901edcd67099ef83573cd980f4138d8`。base 保持 `d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee`；新完整 manifest 规范哈希为 `ad7e88668ee4d20877b1fd8fdc8218453999feff196fe6dc36fb882c1f162430`。

六份快照均包含 adapter 和 base 两个依赖，且分别与当前源文件及结果的 adapter_sha256/base_code_sha256 匹配。全部 final_record 列出的 **108项原始文件字节哈希**通过；重新计算六份 runner manifest/config/identity，以及 target config/input/evaluation_identity，全部匹配。target identity 明确包含 payload、adapter code 与 base_code，未只冻结入口遗漏 import 依赖。

逐份比较同 case 旧 candidate 配置：科学 payload 除 policy 外完全相同；wrapper 除 entry、label、payload 外完全相同。机会表、先验、实际分支、CPU、ACK/app 延迟、种子、deadline、对象结构、资源均未改变。六份均 COMPLETE/SUCCEEDED、returncode0、actual_evaluation_calls1、各一单位。base 的固定 horizon48、reference_state_cap150000 未扩大；候选/reference 源码和原12份结果没有重新执行或替换。新基线自身不调用 reference/rollout，相关计数0，不能据此声称新跑了六个精确参考。

## 两个简单规则与信息合法性

CPU-SRPT 对每个 workflow 的两 stage 计算条件期望剩余 CPU：预测完成计0、预测在运行计剩余end−tick、未启动计完整服务。total-work 再加该 workflow 在预测 receiver 处仍缺少的包数，每包一单位。二者对所有合法首传/重传同时排名，先看 workflow 期望工作、再 workflow ID、再该 workflow 内已公开 loss 重传优先及 packet ID；没有全局强制 retransmission-first 限制。

它们读取的是所有与共同公开历史相容的预测 receipt/CPU 状态；不读取实际 receiver 私态，也不接收 realized_scenario。整数和与期望有相同正分母，避免浮点 tie 改规则。base 的 belief 过滤、公开观测分组、expected() 和单次 execute 原样继承。validate 仅在拷贝中替换 policy 做冻结 schema 检查，不改变实际 payload/模型。

一个需要澄清的公开信息细节：D2 新基线在 tick3 已经只剩 loss scenario，虽然第一个 transport ACK/loss 要到4。原因是 no-loss 分支的 packet4@0 会使 stage2 在1开始、app-start于3公开；实际 loss 分支没有该消息，因此到3时公开 app 状态（包括预期消息的缺席）已经区分两支。raw posterior 记录与此一致。spec 对“4前没有 loss/ACK”的字面描述成立，但若解读为“3时仍必须两支均权”则不成立。源码没有这种错误。candidate 的 packet4在2才发送，stage2于3开始，app-start直到5，因此 candidate 的 D2 tick3 仍两支均权。不同自身动作造成不同信息到达时间是允许的，不是额外私态权限。

## 原始结果与最强已测简单对手

CPU 表示 expected_remaining_cpu_srpt，total 表示 expected_remaining_total_work。下表 prior 是相同冻结闭环规则在共同模型上的递推期望，实际是每单位唯一选中分支；不能拿两列混比。

|case|方法|prior expected ΣC|实际 C_A,C_B|实际 ΣC|raw ID|
|---|---|---:|---|---:|---|
|D1|CPU|15.5|11,6|17|20261203T154432-319cbbe5|
|D1|total|15.5|11,6|17|20261203T154433-337ff322|
|D2|CPU|27|17,18|35|20261203T154433-b97074d7|
|D2|total|27|17,18|35|20261203T154433-ea6019f7|
|N0|CPU|12|5,7|12|20261203T154434-19dccf19|
|N0|total|10|7,3|10|20261203T154434-bb133917|

直接重读原12份 raw，candidate 的 prior/actual 依次为 D1=15.5/16、D2=24/27、N0=10/10；reference 相同。原 criticality/last-block 的 prior 则为 D1=20/20、D2=27.5/28.5、N0=12/12。因此目前**每点最好已测简单对手**的 prior 是 **15.5、27、10**；不能继续只拿旧20、27.5、12计算成熟基线差距。

D1 candidate 与两新增简单规则 prior 完全相等，实际16对17不构成 prior 严格优势。N0 total-work 与 candidate/reference 都达到既有独立下界10；CPU-only12是忽略输入不对称性的 proxy 缺点，不能据此宣称需要更复杂 rollout。D2 candidate 的 prior24仍严格优于最好简单对手27；新简单规则实际35也劣于旧 criticality 的实际34，但 prior27优于旧27.5，所以不能在先验比较中挑旧 criticality 代替更好的新基线。

## D1 的17与另一先验分支：手算纠正

两新基线实际均发送4@0、5@1（失）、0@2、5重传@3、1@4、2@5、3@6。stage2在1–2；packet5重传占[3,4)，只能在4收到，故 stage3在4–6，C_B=6。stage0三个输入在6才收齐，运行6–10；stage1在10–11，C_A=11，ΣC=17。**不能写成16：那等于让@3的重传在3即收包/启动，丢掉了一个传输 tick。** 原 candidate 的16另有合法时间线：其先发4@0、0@1（失）、5@2，stage3可在3–5；并非新基线同一时间线的算术版本。

未执行 no-loss 分支，仅纸面核对：新规则无损发4,5,0,1,2,3于0..5，stage2 1–2、stage3 2–4，C_B4；stage0 5–9、stage1 9–10，C_A10，ΣC14。故(14+17)/2=15.5。candidate 原 no-loss纸面15、实际loss16，也均为15.5。candidate 是损失支少1、无损支多1的风险分配，D1 的相对简单规则 prior 收益归零。不能以选中 loss 分支的16救活一个不存在的期望差距。

## D2 的剩余差距：CPU日历、已知空档与未来损失联合

两新基线实际初始发4@0、5@1、0@2、1@3，只有0成功。tick8时先恢复4，receipt9，stage2运行9–12；随后5@9、1@10、2@11、3@12。stage2在12完成，恰逢 obj0 在12收齐。固定最小 ready ID CPU 纪律选择 stage0 而不是已 ready 的 stage3：stage0 12–13；输入3在13到达，继续优先 stage1 13–17；stage3最终17–18。C=(17,18)，ΣC35。记录与手算一致，所有机会/CPU权限不变。

candidate 实际初始0,5,4,1，将 stage2 输入4放到安全的 tick2；stage2在3–6完成，于发送空档内消化CPU。5@8重传后 stage3在9–10完成，之后A的stage0 12–13、stage1 13–17，ΣC27。两新规则虽准确推断剩余CPU/缺包，却以标量剩余工作排序，未比较初始动作如何把不同 workflow 的CPU塞进已知发送空档，以及固定 ready-ID 排队怎样延迟 stage3。total-work也不是完成日历，只把CPU和缺包相加；网络与CPU可重叠，工作和不等于完成时间。

no-loss 纸面核对：新规则的4@0、5@1使 stage2 1–4、stage3 4–5，C_B5；obj0剩2@8、obj1的3@9使 stage0 9–10、stage1 10–14，C_A14，ΣC19。故(19+35)/2=27。candidate/reference 对应无损21、损失27，均值24。因此 candidate 并非逐分支支配：无损支比简单规则差2，所选 burst 支好8，均权先验净好3。

剩余差距的合法信息基础包含公开已知的机会 gap、共同 loss-tick 先验和固定CPU日历，不能全部归因为“更多包”或“更强SRPT”。candidate 没有读取实际未来损失，但会在已知共同概率律下预测未来 loss 风险。三点数据不能拆分 gap、burst、反馈时延和CPU排队各自的因果份额；也未排除成熟的风险感知 calendar/list scheduling、或更强短前瞻简单规则已能抹平D2差距。D2本身是结果知情后的诊断点，未提供现实频率、先验可获得性或稳健性证据。

## 物理事件、容量和计算资源检查

对六份既有记录检查发送[ t,t+1 )、成功receipt=t+1、失败无receipt、重传须已有公开loss、ACK/loss send+delay、app事件+2；CPU启动时输入及前驱完整、最小ready stage、服务时长和单CPU互斥；public_history长度/最后 observation、posterior归一；全部通过。ΣC只来自stage1/3，service+idle=horizon，16=used+unused，全部通过。D1每法7发送/1重传，D2每法9/3，N0每法6/0，unique均6；不借额外发送能力换收益。unused含终止后尚未使用机会。control bytes仍0的抽象，没有测部署净开销。

六条实际轨迹合计84个物理tick转移；236个共同模型预测转移不是额外物理评价。runner原始wait4资源合计 **0.443187 CPU秒**、wall合计 **0.7098436215892434秒**，最大RSS **21,041,152 bytes**；约束仍每次1CPU/512MiB/60CPU秒/75wall秒/GPU0。prior expectation先暖缓存，actual_decision_cpu_seconds均0不能解释为免费在线决策；也不能用计时分辨率下的 prior_prediction_cpu_seconds0否认规划工作。以上实验资源只计一次，不与嵌套target process再相加。

本次三段只读脚本分别用 time.process_time 测得：source/raw读取解析0.002052秒，哈希/身份/事件及旧配置比较0.008108秒，receipt/app/history补查0.001563秒，合计 **0.011723秒的已测分析CPU部分**。不含解释器启动、最初文件发现、spec的cat读取、编辑、工具/阅读推理的其他开销；这些部分未计量。不是整轮分析CPU总量，也不是0。没有为取得数字重跑环境。新增环境单位0；六个已授权实验单位由既有runner记录归账。

## 六项当前阶段判断

1. **覆盖主张：** 目标对齐的成熟简单规则足以解释 D1 prior 与 N0 优势，证明旧 normal 挑战仍不充分；D2仅剩对最好已测简单规则的3单位 prior差。
2. **剩余空间：** D2的公共风险预测、已知gap与固定CPU排队组合尚值得辨别，但尚未排除成熟日历/前瞻适配。精确因果reference在这个小模型同值，不是算法原创性证明。
3. **技术/模型缺陷：** 本次未发现新adapter/base公平性或致命记录错误。工作量代理没有日历外部性是其方法限制；确切先验、重传必成功、免费反馈等模型限制继续存在。不得以简单基线的限制扩大candidate权限或事后调规则。
4. **解决证据：** 六条新raw和原12条raw、双依赖快照与108项哈希、身份/配置一致、D1实际17及no-loss14手算、D2实际35及no-loss19手算，支持上述收窄结论；不是新独立部署复现。
5. **最便宜后续验证：** 先由独立近邻审查界定成熟风险/CPU日历方法是否已覆盖剩余命题，并明确D2诊断范围。仅在差异仍可辨别时另审更强简单日历对手和先验误差/正反馈成本验证，不能自动新增运行、改case或作revision3。
6. **当前决定：** 保留有明确边界的 GO-EXPLORE；不授予 GO-RESEARCH。若后续成熟日历已完全解释D2，应诚实停止当前控制方法贡献主张；当前六点本身尚不足以断言所有可靠多包联合控制无价值。
