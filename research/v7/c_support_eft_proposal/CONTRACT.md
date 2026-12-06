# C-support-EFT 唯一修正契约与隔离源码提案

2026-12-07；C作者。**SOURCE PROPOSAL / NOT ADOPTED / NOT TESTED / NOT PROMOTED。** 独立A/B已支持窄Conditional GO-RESEARCH/source proposal；这不授权运行。本文及同目录源码供fresh技术审查。现C仍rev0/1；只有Director采纳新policy时记唯一rev1/1。不会为负结果再换权重、估计器、G/PBQ或cache重构。live MF538源在当前D第一同源训练段结束及后续明确promotion gate前均不改动，绝不替换远端源码。

本目录仅有提案、契约、未激活预登记与读字节生成的hash/diff；未导入、编译、AST检查、测试、调用actor/filter、replay、fit、physics或bench。未访问远端、账本/raw/任何sealed或reserved payload；未读B/D方法设计。本契约不会写TB/STATE/LOG。工具阅读/写作成本未完整计时，不称零CPU。

## 授权与科学边界

依据research/v7/c_temporal_revision_admission_value.md、c_temporal_revision_admission_reliability.md、temporal_outerset_theory_review.md。外覆盖证明是在指定C0 Fraction投影及冻结full-origin、host1、单worker、ideal_bucket、规范量化wire、pre-reset snapshot/post-reset callback条件下的归纳证明。实际网络/FCFS/report轨迹包含在允许任意idling的外放松中，不需G/PBQ已知；不能新增饱和、最小消费、silence、似然约束。coverage=null的旧诊断并未转成实测真值覆盖。

phase key始终是静态reset offset phi；当前位置为(now-phi)%P，未来评分以(at-phi)%P计算。冻结报告无nr_periods；blocked上升沿计数不能替代。真phi保留不保证旧_bucket_proxy的中点准确，也不保证survivor均值更好。等权只是固定评分近似，不是posterior/条件期望；原完整PBQ优越性主张放弃。此方法是成熟history Calendar的信息适配与消融，不预先声称新算法。

## 唯一接口：只读评分view adapter

`proposal.py`提供：

- `CSupportEFT()`：每个episode新实例，唯一运行时actor入口`__call__(delivered_public)->{assignments,uplink_job_id}`。不接受seed、配置recipe、eval state、真实phase/credit或reward；没有reset复用、训练或参数载入入口。
- `make_full_calendar()`：直接返回既有`ActorOnlyBaseline('SEPARATE','M0_COMMON')`，不是强迫C始终fullsupport的替身。
- `support_temporal_eft(base_view,job,d,supports)`：唯一评分注入点。local/原smooth路径直接调用原函数；edge fullsupport（tuple逐项顺序相等）**直接调用原temporal_eft(base_view,job,d)**。partial时创建局部`_PhaseScoringView`，只覆盖law的phase_support_ms/phase_probabilities，survivors依原100phase顺序、weights=1.0/len(S)。仍调用原函数，完全不复制其CPU/network/return公式。

该facade的law是MappingProxyType包裹的浅层本地副本；底层base/public law、scalar.law、state、rates、masks、builder都不写。其他属性经__getattr__转到同一个base_view。partial分数计算内部的_bucket_proxy仅看到相位域替换，原公开history照用；所有virtual_commit、finish/M0都在base上调用，facade不进入上传。不是patch全局函数、不是修改一个edge后污染其他edge，也不新建第二套队列。fullsupport不重建.01权重，不改sum顺序/EPS/tie。

每次callback：原`common.begin_view(public)`一次→静态producer guard→全部edge报告ingest/支持投影→（正常或已锁定AVG）原oldest-first full-batch score/_best/virtual_commit→原finish/M0→原upload_choices guard。不先运行baseline得到动作，不双begin，不多一次物理观察，不在同一candidate callback计算shadow Calendar。late legality、clock、physicalproducer/API全沿用；wrapper没有计时器，外部已审ACTUAL guard计完整必要回调。

## 滤波必要状态抽取与逐源审查义务

`PhaseSupportHistory`不直接实例化PublicTemporalReplay/CreditHistory，避免把replay的conservation表、EWMA prequential误差、latest-only comparator与width diagnostics当部署必要工作。它**直接复用冻结C0的number/project_credit/current_projection/Contradiction函数**；保留初始满Q、Fraction interval、量化差分、throttle一致性检查、逐phase投影、去重与旧报告不回卷。支持投影只以原support顺序返回keys，不把credit端点传给scorer。

与C0 CreditHistory的显式删除：`initial`独立副本、`latest_only` relaxation及其空集诊断、`FixedEWMA`、16 report anchors和evidence表。latest-only是独立较弱松弛，不是history更新所需约束；其诊断移除应由fresh reviewer证明在满足外覆盖前提时不影响history支持/输出。不能仅因使用同名helper便宣布conformance通过。抽取保留的逐报告检查顺序相同；C0最初`initial`用满Q建interval，在本类只建一次interval。报告排序同C0 `(snapshot,kind,id,sequence)`；同序号忽略，旧未知序号计older_unseen但不回卷。源比较附`c0_state_extraction.diff`，只是review材料，不是live patch。

没有修改C0 helper或其理论所用信用表示。抽取的history并未执行过；额外conformance风险须由本次有限affected checks解决，而非捆绑重做14/84无关检查。

内存**不是16anchors常数**：本filter.seen保存每episode各edge所有distinct sequence，O(R_seen)；intervals O(EK)，common builder的usage_history每worker H<=16但其它public scalar job/command状态O(N)，总O(EK+EH+R_seen+N)（更一般加local worker数量的H项）。没有剪seen、更改去重语义或新cache。首次filter initialization O(EK)，更新O(KR_new)，报告排序O(R_visible log R_visible)，即使重送报告也支付扫描O(R_visible)；current support O(EK)。partial score局部law copy O(L)，phase membership检验当前tuple实现O(K²)，原_bucket_proxy扫描H且phase平均O(KH)，故每edge查询O(L+K²+KH)，完整批次O(BE(L+K²+KH))。fullsupport直接delegate仍有tuple构造O(K)。K=100/L固定只描述冻结尺度，不抹掉开销；没有已测净加速。Fraction位宽/JSON范畴是冻结有限episode下假设，不作无限精度常数时间论断。保持可审查的朴素实现，不在提案阶段做优化救援。

## 故障契约：不可在部分virtual bindings后假装重算

|故障|行为|科学/账务解释|
|---|---|---|
|schema、law/hash/producer不匹配、future report、非法worker、程序异常|terminal_fault=True并原异常re-raise；未发action|fail-closed，保存失败，不能改法则后重试|
|filter Contradiction（包括空support）|仅`_prepare_supports`且**所有virtual_commit之前**捕获；记录首错invocation/time/reason，永久latch AVG；同一已创建view上做AVG/M0|当前及以后episode动作是fallback；mechanism_valid=False，证据无效，不拓宽/恢复滤波|
|评分NaN/-inf、_best全inf、算术或virtual_commit/finish异常|terminal/re-raise，丢弃本次未提交action；已发生的virtual mutation不回卷、不重begin、不跑AVG重算|已支付时间/失败保留，整run不可解释为成功C|
|合法单route +inf|沿用原_best有限route处理|不是噪声修复或伪造优分|

wrapper没有物理binding提交权；返回action之前仅view内virtual_commit。外层现有guard负责物理提交；若callback异常，必须按外层失败契约保留，不能将wrapper的内部virtual进度解释为已发部分动作。terminal后再次调用会直接拒绝，不把新public输入当clean restart。只有Director另起已登记episode方可新建实例；当前probe无自动retry。

`audit_status()`只返回已算出的公开support与latch/terminal状态，不重新打分、不replay、不含hidden。是否调用与如何持久化必须由外部runner独立审查，成本显式登记；该方法不是已完成trace/coverage系统。必要两条physical run不在candidate内做昂贵shadow控制；baseline保持原薄接口。grouped actor计时可沿用，filter单独耗时未测就写未测，不能用whole-target CPU冒充actor latency。

## 单独检查设计：fullsupport与唯一注入点

**仅设计，未运行。** 后续由非作者审核精确source/config后、分别登记CPU/wall的data-only affected audit，不导入physics/no new world。不是14/84机械重跑。

1. 构造共同已交付public fixture，涵盖无unbound、无upload、多个oldest-first virtual positions、local/edge masks、M0 idle及near-EPS/tie。在相同base view和虚拟批次副本，fullsupport走原函数，要求score逐位/float完全相等、最终完整action相等，调用次数begin=1/virtual=N/finish=1；同一视图上不连续跑两批而污染state。
2. credit width收缩但phase keys仍0..99的fixture必须仍delegate，score/action与原Calendar相等。partial fixture核验survivors只取静态phi且保留顺序；两个edge不同support、future input arrival跨reset，不可相互污染。局部facade前后public law/base.law/scalar.law序列化或深比较不变。不能通过改变原function返回值构造“收益”。
3. partial scorer与手工仅替换phase loop的reference数值相等；应诚实报告能否产生非tie score/rank/action witness。这个手工fixture见证是接口见证，不证明实际world出现。原_helpers/hash不变，local/standing/tax/network/return/M0 formula不变。

## 单独检查设计：抽取conformance/信息边界

1. 对C0.CreditHistory与PhaseSupportHistory逐个喂相同合法**手工**报告序列，比较history intervals、lastsnapshot/usage/sequence/throttle及projection keys（忽略被明确删除诊断），覆盖first report .100/.001、phi=0/1/2、reset恰在a/b/now、now=s、多reset、idle、missingsequence、重复与late旧报告。不以运行结果替代已给定的条件证明；本检查只验证抽取/adapter。
2. 新类只读的public字段与C0相同；无nr_periods/seed/hidden phase/credit输入，static guard检查冻结producer。hidden-invariance只在已有public bridge字段拒绝框架内做，不能把隐藏值传给actor再宣称不使用。
3. source-only外覆盖推理继承原helper而非旧_bucket_proxy。若另行批准在同两个physical worlds由evaluator读真phi/credit核验，只许evaluator单向输出审计结论；不进入actor/audit_status/phase weights，不增加world。该hidden audit目前没有实现/执行授权。

## 单独检查设计：fallback/故障/内存与时钟

1. 注入`Contradiction`于首次/后续ingest及support空集，验证它只在绑定前锁定AVG，当前view begin一次、未来保持latch、不再filter；与该同一publicstate上全新common AVG链的完整action比较。记录mechanism_invalid，不能当positiveC。
2. 在第0和第2个virtual position注入评分异常/NaN、以及finish/commit异常，要求terminal re-raise、没有返回动作/AVG重算/第二begin；后续调用拒绝。+inf单route与allinf分别沿用原_best处理。invalid producer/schema独立fail-close，不混成filter fallback。
3. 逐episode report数增加时检查seen增长，不能把H16误作总内存上限；不为测试剪seen。reset用新对象而非复用旧状态。计时由已有ACTUAL hook覆盖bridge、filter、scoring、schema与late validation；没有timersubtraction、无candidate+shadow循环、无批外免费profile。测试fixture/调用次数/CPU时间须另行预算封口；提案不预先占用测试额度。

## 预登记：最多两个ACTUAL ordinary attempts，未激活

配套`probe_preregistration.json`固定世界为PUBLIC validation列表中**第一个MOBILENET/rho=.6**：seed783974200425960，200 required jobs。此world在旧A等诊断中已曝光，明确是seen development；不是确认/独立新test，也不能因C未见closed-loop标签便改称未见。选择规则来自public顺序，不看C收缩/flow；不能失败换seed。

最多2 attempts：顺序1 untouched thin SEPARATE/M0 Calendar，顺序2本提案C-support-EFT；相同冻结application recipe/exogenous world、ACTUAL_WALL、原sharedcontrol+latevalidation。先baseline顺序避免事后选择顺序；单pair存在OS时序/顺序混淆，不能作效应精估。无其他AVG/EWMA物理arm、CF、training、重复seed或自动retry；受影响审计独立计量但不偷偷增加physical worlds。未填预算release/runID等activation字段；Director只有D当前同源段完成、队列状态安全及剩余额度/当前确认保留 **180 ordinary /43200 CPU seconds /750k steps**/资源核对后，才可申请独立exact source/config/runner gate。用户hard floor为150 ordinary；它只是不可低于的底线，**不是将当前180 ordinary保留额自动释放到150的授权**，也不自动释放43200 CPU seconds或750k steps保留。当前fixed source及D同源段约束继续有效，不能active切树。现在不能运行此JSON。

既有producer/API/clock、application marks/speeds/net/cap/reward、fixed baselines全部不动。需要隔离immutable source bundle与dependencies hash核对后才可promote，不能趁训练空档替换共享tree。Cold import/startup和actor回调成本分开报告，原始失败计账，不把两个物理runs并作一个unit。

主输出：全200 required jobs完成/未完成、all-job J、actual callback及applied delay分布、route/upload有效行为、fallback/terminal/support排除情况。先有support排除与非tie接口见证才谈机制线索；实际run里未收集same-publicstate排名归因时必须直说。**两个closed-loop runs不同历史，不能当作同state反事实**；外部如需保存public views再比较同stateCalendar分数，必须另行批准/计费data-only诊断，不把额外shadow计算塞进candidate timer，且不额外启动物理suffix。提案没有实现这样的诊断，不能伪造raw trace或免费见证。

停止：无phase排除/无决策见证，或C未改善complete J/成本抵消，停止自动扩展；任何矛盾/containment缺陷使mechanism解释无效，不能以flow好掩盖。单seen-world小tick差异、runtime噪声、无归因的胜差均INCONCLUSIVE。即使有利也只支持有限机制线索；不证明赢EWMA/PBQ/ALL_LOCAL/prior，不GO-CONFIRM/SCALE。唯一revision采纳后不再重构/调参救回。

## 交付与未完成验证

目录SHA256 manifest与新文件diff是字节级来源材料，不是测试PASS。请fresh reviewer审：抽取是否保持C0必要规则、readonly facade是否确实只影响两个phase字段、fullsupport direct delegation、fault/latch顺序与一次begin、复杂度和timer边界。作者不批准自身源码；当前没有运行证据、syntax/import PASS或性能数据。
