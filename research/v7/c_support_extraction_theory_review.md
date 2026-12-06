# C0 必要状态隔离抽取：独立 source-only conformance

2026-12-07；独立 Theory Reviewer。仅复核已证明的当前 Fraction C0 被抽取后是否保留必要状态/转移；不重开一般数学审查，不审批本人代码。未导入、编译或执行proposal/filter/tests/model/physics/replay；未读raw、sealed/reserved、B/D设计，未访问远端/目标进程，只写本报告。538核心未修改；未promote，C revision仍0/1。本报告无执行/测试/采纳授权；工具阅读写作成本未完整计时，不声称CPU为零。

## 单独核查：版本与范围

实际定向读取 `proposal.py`、`c0_state_extraction.diff`、`CONTRACT.md`，逐行对照冻结 `methods/v7_route_c.py`，并追读既有public/common报告入口的必要片段。未将作者提供diff当作唯一证据。

|对象|SHA256|
|---|---|
|methods/v7_route_c.py|ec42ca109d69bd1dda0304900ff6e5b85736e6535bf3e83d84b30f67b31e8579|
|work/v7_learning_proposals/c_support_eft/proposal.py|f02de38dda2f2aa003a427798953c0b7165f6049804914ddfaca49dbf8fb3c75|
|同目录/c0_state_extraction.diff|32f1d475908d68a529f7da3edd7ba2f12ae17d9934aa1781b3d16b8d5b29c4db|
|同目录/CONTRACT.md|719efa0169628ea1ea924b6caa5756c188c52111614617c4d847f0321e08e258|

外覆盖证明沿用 `research/v7/temporal_outerset_theory_review.md`：满额origin、host1、单worker、ideal consumption cap、Fraction消费、规范量化wire、pre-reset snapshot与post-reset callback。它不是实测hidden-label coverage，不证明评分收益、后验概率或Linux部署。全support/partial facade数值与行为的主要审查由独立B承担，本报告不重复替代其范围。

## 单独核查：必要状态与逐报告转移

**结论：在合法冻结producer流上，PhaseSupportHistory与C0 history分支源码等价，外覆盖前提保留。**

- proposal:9–11直接导入原 `number/project_credit/current_projection/Contradiction`；没有复制修改投影，也无整数credit替代。
- proposal:22–31的intervals、last_snapshot、last_usage、last_sequence、last_throttle、last_throttle_count、seen、older_unseen与C0必要状态对应。`number(0)`与`F(0)`同为精确Fraction零；去掉initial副本后仍对每个静态phi初始化[Q,Q]，不丢初始credit条件。
- proposal:33–56检查顺序与C0相同：identity→duplicate→seen.add→旧snapshot/sequence不回卷→累计usage/throttle/count单调与elapsed检查→首次origin或后续量化差分。首次low=du，后续low=max(0,du−q)，high=du+q；没有额外silence、饱和、最小消费、queue或nr_periods约束。
- proposal:57–70以相同(last_snapshot,at,phase,Q,P,low,high)调用同一project_credit，构造同样next_intervals、同样空集Contradiction，再提交同样last状态。只有排版/局部赋值变化；不影响数学状态。accepted report转移之后，两个类的这些必要状态相同。
- proposal:72–84等于C0 `projection(now)`的keys，按public_order排列。增加now≥last_snapshot检查与空support异常，没有对非空投影再加credit筛选。actor guard固定public_order=0..99且history由该同一support初始化，故不会因第二个列表遗漏真phi。直接裸调用类若传不完整public_order，当然不受actor保证；运行时调用未这样做。

初始状态相同、每次合法accepted转移相同，重复/旧报告分支相同，因此按报告序列作简单状态归纳，必要状态相同。support调用不写回current credit，下一次报告仍从pre-reset snapshot interval继续：这与C0相同，也是保持报告边界语义所必需。

## 单独核查：bootstrap、reset边界与static phi

t=0 report demand=.1、host1、Q50。取phi=2，t=1 pre-reset report usage=.100、credit49.9；两个类均得到首次消费[.100,.101]及credit[49.899,49.9]。取phi=0，helper处理[0,1)中的0处reset，得到相同包含关系；初始满Q与0处reset无冲突。取phi=1，t=1 snapshot先于reset，因此history仍含pre-reset49.9；support(now=1)调用原current_projection，now处reset返回[Q,Q]，不会把旧snapshot当post-reset。

同一helper保留[a,b)中的a处reset、排除b处reset；current再单独纳入now处reset。多reset、missing sequence、now=s与无新报告均没有新增实现分支；直接继承原证明。上述是手工代入与源码比较，未执行fixture。

keys一直为静态offset phi，support只输出原key且保留公开顺序，不变换成elapsed/remaining phase。scorer仍把它交给原temporal_eft/helper；当前位置是(now−phi)%P，未来评分位置为(at−phi)%P。没有把filter credit端点传给bucketproxy，也没有把可行集变成posterior。

## 单独核查：删除诊断是否损害证明

`initial`独立副本仅供latest-only从origin重算，必要history已拥有相同满Q起点。latest_only不反馈next_intervals；EWMA、anchors、width/evidence不反馈history。删除这些对象不改变上述转移。

原latest-only有独立空集异常。合法冻结流中，原外覆盖证明已给出真phi及真实credit作为其非空见证，所以删除该诊断不会让合法流中原本拒绝的history被部署接受。对任意伪造/不满足producer条件的输入，异常行为可以不同；本报告不声称两者任意输入全行为等价。

`committed_app_debt`是原PublicTemporalReplay外层的独立守恒诊断，不是CreditHistory的phase约束或投影输入。移除它没有扩大history的相位筛选强度，因而不破坏外覆盖；但部署actor不再输出这项审计，也不能声称保留了完整replay诊断。CONTRACT对此已明确。

## 单独核查：producer guard、current与fallback latch

common.begin_view先验证公共law/hash、时间单调、维度/speeds/Q/P/ideal mode及clock；proposal:143–161再锁MN/.6/ACTUAL、host1/delta1、完整静态support、.001量化、.1报告和满额初始化描述。helper仍来自上述冻结hash；promotion时需依赖bundle/hash锁定，当前没有动态校验helper hash的新承诺。

报告按原(snapshot,kind,id,sequence)排序，并以snapshot/received≤now检查。合法edge按自己的history消费；local不进入edge filter。非法worker并非依赖_prepare_supports自行完整检查：实际调用链common.begin_view→scalar._ingest中的 `baselines/v5_simple_controls.py:96–102` 已验证kind及edge/local范围并抛异常；proposal外层将其terminal re-raise。由此未发现CONTRACT所述非法worker fail-closed的实际缺口。

共同入口比裸CreditHistory对异常报告更严格，例如same identity内容变化、same-worker FIFO倒退会先拒绝（simple_controls:101–110）。这不破坏合法冻结producer的coverage；也不能把裸filter对旧报告的容忍误述为整个actor对所有重排输入的承诺。

_prepare_supports在所有virtual_commit之前完成（proposal:192–205，首virtual_commit:218）。只有Contradiction被捕获并永久latch AVG；失败时last_supports为None，audit_status的mechanism_valid=False。此前某些edge已更新、seen已写入并不被回滚，但latch后不再滤波/使用这些状态，也不恢复C机制，故不会把部分更新伪装成有覆盖的正常support。其他异常由外层terminal re-raise；新调用拒绝。current投影异常不会在部分virtual batch之后触发重算。该结论是source order判断，不是fault-injection运行证据。

## 六项结论

1. **覆盖主张：** 指定proposal hash的必要状态抽取，在冻结合法producer条件下保留ec42 C0的静态phi外覆盖；SOURCE-ONLY CONFORMANT。
2. **剩余空间：** 可继续独立审查窄支持评分注入；不证明收益、精确credit估计或后验识别。
3. **技术/模型缺陷：** 本次抽取未发现必须返作者修改的coverage缺口。删除诊断意味着不再具有完整replay的诊断/任意伪造输入异常等价，作者契约已披露。
4. **解决证据：** 本报告以源码状态对应和原helper复用建立conformance；未来任何改变量化/起点/reset/phase列表或反馈诊断到筛选的修改必须重新审查。独立B负责的facade数值/动作问题不由本报告盖章。
5. **最便宜验证：** 若Director后续另行授权affected data-only检查，可按契约手工fixture比较必要状态/支持；当前未执行，无PASS测试或hidden containment实测。
6. **当前阶段判断：** 抽取理论conformance通过，继承原条件性外覆盖证明；无新增修法要求。仅此不等于采纳/运行/GO-CONFIRM，不消耗revision，不解除538 freeze或后台同源段限制。
