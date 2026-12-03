# B2-B2 E1 独立机制复核

角色：全新 Research Analyst / 机制复核。2026-12-03。仅写本报告；不改 raw、code、方法或参数，不运行/导入原 simulator，不调用 b_advance/b_solver/b_execute，不访问服务器，不派生代理。顺序：先 registry 中 B2-B2 的12个 SUCCEEDED scientific runs 及其各自 raw config/result/source，再读正时长 spec、scientist 和 review。未使用 root/A 分析结论作为结果来源。

## 原始证据与 hash 核验

12个run如下；每个都是一个已执行的科学评价，不把planner transitions当独立样本。

|case|one_step|reference|criticality|last_block|
|---|---|---|---|---|
|D1|20261203T145242-2ba41d1d|20261203T145242-2d3b6fae|20261203T145243-ef45691b|20261203T145243-88ad93e2|
|D2|20261203T145243-046b5776|20261203T145244-6448436d|20261203T145244-196bef00|20261203T145244-710d9886|
|N0|20261203T145245-4ab7b370|20261203T145245-574e6e5c|20261203T145246-8d1e7e9d|20261203T145246-9333a521|

全部 registry raw_hashes 共180项（含config/result/source/manifest/stdout/stderr）逐文件SHA256匹配。entry source均为 `22ea4209c095b857372acc21c05f3d8d745d52893fb7673236fd4035f5110a52`；manifest canonical hash均为 `3823428ead0dad5421ae39b364f759b264c11b85f2e1485e75e1a2e8fcb19a0e`。12个config identity、code hash与runner定义均匹配；registry config_hash是删除label后的canonical JSON hash，不能拿文件字节SHA直接比较。result的input_sha256与canonical payload一致。12 run均COMPLETE、actual_evaluation_calls=1、seed0；已记录runner CPU合计0.838793秒。

本报告的纯解析/哈希/日志断言脚本CPU分别0.007257、0.002532、0.003078、0.002604秒，合计0.015471秒；另前置registry读取及shell/工具开销未独立计量，故不声称这是分析总CPU。以上仅分析CPU，0个新环境run。手推无代码执行模型。

## 正传输时长与状态隔离检查

对12 traces逐事件核对：packet占用[start,start+1)，成功receipt恰在finish，lost则无receipt；CPU开始不早于自身receipt且奇数stage不早于前驱完成；stage服务恰等于冻结CPU，cpu_start/finish一致，所有CPU区间无重叠。ACK/loss各在对应send-start+2，app start/finish消息各在真实事件+2。ΣC等于stage1与stage3真实完成tick之和；CPU service+idle=horizon；12=sent+unused。未发现未收齐输入执行、虚假CPU并行或反馈提前。CPU与网络并行是模型允许的资源重叠，不是CPU自重叠。

source先用public_model排除realized_scenario；b_choose得到的tuple删除receiver bits、CPU私态和pending真值；公共观测仅tick、transport及已到app状态。belief由共同先验、自己的动作和公共反馈预测，按下一公共观测分组后共享下一动作。scenario-private预测状态保留历史信息合法，不等于读取实际隐藏状态。D2在send@0之后tick1的收包/CPU启动可不同，但ACK/loss/app都未到，策略此时不得分支；当前递推满足。D1 send@1之后tick2同样不能分支，到tick3的ACK/loss才识别。result日志中lost字段是事后记录，未回流到policy。

参考Bellman累计成本仅在奇数stage完成时加tick；按等权当前belief平均即时成本并以观测组大小加权后续值，是该有限确定性场景prior的正确条件期望递推。terminal按延迟公开完成，延迟drain不重复加完成成本。参考与执行共享转移实现，所以这不是独立第二套全模型求解器认证；这里额外提供独立事件手推及N0下界。全局最优只限既定合法动作集合与固定CPU纪律。

4 singleton导致criticality_recovery与last_block_first源码比较key完全相同，不能计作两个独立机制或样本；本轮无法隔离多块对象最后一块恢复。只发现三种不同决策规则，不能靠改CPU或loss把退化藏起来。

## D1：正时长重叠存在，但新控制优势未见

冻结CPU=(4,1,1,2)，prior无loss或tick1丢失，各1/2，实际为后者。四法真实发送均为 packet0@0、packet1@1(丢)、packet2@2、retry1@3、packet3@4；成功收齐分别1、4、3、5。独立按单CPU最小ready ID推：stage0[1,5)，stage1[5,6)，stage2[6,7)，stage3[7,9)，所以C=(6,9)，ΣC=15，miss0。输入2虽tick3 ready，不能抢占stage0；retry1在tick4收齐赶上stage0完工边界，恢复延迟被长CPU遮蔽。

one_step在tick0的unlock+critical分数为stage0=9、stage1=5、stage2=4、stage3=3；tick1包1分数5高于包2的4，即使双方成功概率都1/2也保序。tick3已知loss后retry1仍高于packet3。它在此没有额外收益。

手推未执行的无loss分支：one_step/两normal仍发0,1,2,3，成功到达1,2,3,4，同一CPU区间与C=(6,9)。由两条分支分别手推可得它们该prior下期望15；这一步不是由单条实际轨迹相等推出期望相等。reference raw另报prior expected15，实际15。未另行穷举reference其他root动作，故独立证明力度是递推正确性+实际轨迹+对照策略两个分支，不冒称重建全部DP。

判定：收齐/ACK错位及CPU重叠子机制为正；“显式复杂控制优于成熟恢复”在该case为负；普遍等价或现实价值未决。

## D2：one_step的早期stage诱惑与单CPU排队

冻结CPU=(1,4,3,1)，prior无loss或tick0丢失，各1/2，实际为后者。one_step tick0分数包0=1+5=6、包2=3+4=7，故先发2并丢；tick1发0；tick2在收到loss后发retry2；tick3发1；tick4发3。收齐包0@2、包2@3、包1@4、包3@5。独立CPU为stage0[2,3)，stage2[3,6)，stage1[6,10)，stage3[10,11)，C=(10,11)，ΣC21。

reference及两normal发0@0(丢)、1@1、retry0@2、2@3、3@4；收齐1@2、0@3、2@4、3@5。CPU stage0[3,4)，stage1[4,8)，stage2[8,11)，stage3[11,12)，C=(8,12)，ΣC20。one_step使T2完成提前1，但使T1延后2，总成本净增1；这是sum-completion的串行排队外部性，不能只看“先解锁更多CPU”或末任务早1就宣称更好。

reference prior expected18与其实际20不是同一量。独立手推normal无loss分支：发送0,1,2,3；CPU0[1,2)、1[2,6)、2[6,9)、3[9,10)，C=(6,10)，ΣC16，故normal prior期望(16+20)/2=18，确与raw reference prior18一致。one_step无loss分支仍发2,0,1,3；CPU2[1,4)、0[4,5)、1[5,9)、3[9,10)，C=(9,10)，ΣC19，故该冻结policy的手推prior期望(19+21)/2=20。此为未执行分支的解析推论，不是额外环境评价，亦不从一条实际轨迹推全prior等价。

判定：one_step对normal在实际case和解析两分支均负；normal已取得参考prior值，该有限case不支持独特恢复控制。统计或现实频率未决；没有数值正确性故障证据。

## N0：负对照直接暴露一阶评分缺陷

全CPU为1，无loss。normal及reference发送0,1,2,3，收齐1,2,3,4，CPU依次stage0[1,2)、stage1[2,3)、stage2[3,4)、stage3[4,5)，C=(3,5)，ΣC8。首任务最早3完成（两个串行CPU和输入时长）；所有4 CPU单位最早从1连续到5，所以ΣC至少3+5=8，此序达到，独立证得该N0参考最优值8。单scenario使expected=realized合法。

one_step在tick1还没有stage0完成公开反馈，因此packet1 unlock=0、critical=2，packet2 unlock=1、critical=2，偏好2；后发1、3。CPU0[1,2)、2[2,3)、1[3,4)、3[4,5)，C=(4,5)，ΣC9。两任务最终完成max仍5，但首任务被推迟1。未来可知的模型约束与已经到达的应用完成消息不是同一回事：当前评分机械等待后者，且给早期stage双计自身CPU（unlock+downstream），偏向扩散执行而非尽快完成一个任务。N0的对称性不能迫使四法同值。

判定：normal/reference正确性与下界为正；one_step性能为负（+1，12.5%，仅此toy绝对比较）；负对照不应调参抹平。没有loss却失败，表明当前缺陷不只是恢复策略。

## 已验证子命题、最低成本修订空间与阶段判断

本次已验证：正时长异步ACK/application feedback有限模型可自洽；因果belief参考不会读取实现分支；简单正常恢复在本3点达到报告参考值（D1/D2的prior比较有上文解析分支支持，N0有下界）；所提one_step既未严格胜normal，又在D2/N0输。这是对当前明确冻结heuristic和toy family的否定证据，不是对所有延迟反馈/可靠传输联合控制的全称否定。

失败机制不是信息泄漏，而是评分丢失单CPU后续占用、完成目标与stage即时工作量之间的区别：D2高即时CPU价值阻塞长尾任务，N0 app确认滞后又错误压低已有前驱任务的下一对象。最低成本修订空间是作者先在纸面说明应否用同信息的模型预测前驱状态/CPU队列，以及该规则如何处理完成任务价值；然后冻结至多一次有记账的实质rev及独立审批。普通任务完成优先/带CPU日历的简单规则必须作为对手。这里不实现、不命名新方法、不代作者修改后自批，也不把“换一个loss/CPU就变正”当修复。

scientist所列近邻已覆盖动态workflow、criticality与下游ready，可靠恢复/ACK路径策略亦非空白；本次未重新全文检索，近邻归属只按其带证据级别的报告作为待核文献边界，不认证全新颖性。尚存可探索区别是端系统合法恢复动作、receiver收齐与sender观察错位对同信息决策是否带来严格价值；当前singleton模型与两个同一normal策略没有证明该区别产生收益。

Gate1先前允许该E1探索合理，不能用Gate3完整论文门槛反向宣布探索无效。当前结论：**REVISE当前one_step；B2-B2未获得GO-RESEARCH/E2方法性能实验或正式主线升级。** 可保留受界限的只读E2接口/文献机制核查（先查恢复字节是否真可被应用优先级控制）；这不是新环境run授权。若接口不支持，收缩可部署动作集并记实质修订；若支持，也须作者提出能在原反例上解释改进且与最近工作有具体区别的新子命题，再交独立审批。只因参考DP能运行、或当前case正常恢复达到参考，均不足以支持系统实现扩张。保留这12条负/等值证据，不改loss、CPU、目标函数或N0定义追求正面结果。
