# C0 静态 reset offset 外覆盖：独立源码理论复核

2026-12-07。Theory Reviewer；SOURCE-ONLY。只作数学分析，不批准实现/实验，不消耗候选 revision，不审批本人编写的候选。未导入或执行模型、filter、物理环境、测试、训练或 replay；未访问远端/目标进程；未读 sealed/reserved payload、raw、B/D设计；只写本文件。已读 AGENTS.md、指定 triage、下列源码及其必要 public-law/bridge 片段。工具阅读/写作成本未完整计时，不声称 CPU 为零。

## 单独核查一：审查对象与题述更正

Director已确认原任务中“整数 phase-credit bitset”为任务描述误写，实际对象为当前 `methods/v7_route_c.py` 的 `Fraction` 区间算法：`project_credit`、`current_projection`、`CreditHistory`。没有bitset或整数credit枚举；本报告只审实际代码，不为不存在的版本设阻断。该文件git status无本地修改，最近文件提交为 `3a1bcd1`。

读取时 SHA256：

|文件|SHA256|
|---|---|
|methods/v7_route_c.py|ec42ca109d69bd1dda0304900ff6e5b85736e6535bf3e83d84b30f67b31e8579|
|simulator/v5_kernel.py|8fc640da04f988c8265e8e30d3b04684433784662d6057b2bda50cbd3fb4e394|
|simulator/v7_application_workload.py|db597b2ed35d1774672dbf5c8991ce00aaca9fbb388dbdf5a6589f32b9bb451b|
|simulator/v7_public_api.py|575c98703135b5da8633fc24b89e34a8bce9d9a5cd011feab3ec4a61a694bf79|
|baselines/v6_policies.py|963ceb9cbdbb8452dfcc714114bc683df0ec3a3a79fb582e60f5b6ae047b4903|
|simulator/v7_platform/actor_only_baseline.py|15a485edc6c71ea85e8a5d7f9e7632d48f25012e53951c5436dcc4053a382b16|
|research/v7/temporal_revision_triage.md|6cf1cc7de7ee88b3d3bb8728169d78a3a51a567e67ebfc4067312486307b91fe|

范围说明：以下是源码数学保证；不是 hidden-label 实测 coverage，不把以往“无矛盾”作为证明。未独立复核 triage 引用的499行数值及文献主张。

## 单独核查二：生产者契约与必要条件

1. `v5_kernel.py:100–108` 初始化 usage=0、bucket=Q，blocked=False。`v7_application_workload.py:93,110,119–127` 冻结 edge Q=50、P=100、整数 phi∈{0,…,99}、delta=1、host=1、ideal_bucket。`v5_workload.main_public_law` 经 `v6_workload.public_law` 继承公开全100相位、quantum=.001、reports_cpu_ms=.1。不能推广到未知初始 credit、host>1、非整数 reset、smooth/CFS。
2. `v5_kernel.py:314–362` 每slot单record，consumed=min(host*delta,bucket,remaining/speed)。usage和bucket以Fraction记录，app与report都消耗同一bucket；report speed=1。完成尾slot的剩余容量不转给下一个record。实际work/credit通常非整数；应用的规范值是JSON float的十进制文本转Fraction（application:65–71），不等于整数毫秒。
3. `v5_kernel.py:265–290` 先 finalize，故report在边界b采样；随后 `_release` 执行b处reset。故相邻pre-reset snapshots a→b的reset归属为 **[a,b)**；b处reset不在本次观测差中。当前callback在 `_boundary` 后（603–619），所以current credit应包含now处reset。phi=0时初始化和0处reset均为满Q，不冲突；phi>0时首次reset为phi，之前也有初始满Q。
4. `_report:165–176` usage=floor(1000*真实累计usage)/1000，包含刚完成report CPU；snapshot不是generation或received时间。public wire经plain转float、public bridge JSON，当前范围内`.001`量化值以规范十进制数传递；证明以恢复后的counter等于该量化值为条件。若更换编码/尺度导致量化值不能准确恢复，应重新向外放宽，不能沿用本证明。
5. `_serve_cpu:328–334` blocked是slot开始时current非空且bucket==0。own_throttle_ms累计这种完整slot；own_throttle_count是blocked false→true次数。它不等于reset次数；闲队列、reset后的尾量slot、report、跨slot blocked连续性都可能影响它。`v7_public_api.py:20`无nr_periods；私有completed_periods不是合法输入。
6. 对真实stream，序号随单worker非抢占服务顺序递增，snapshot递增；累计usage/throttle/count单调。迟到/重复报告不回卷只丢弃信息，不会添加错误相位约束。缺失报告不影响下面证明，只需相邻已接受snapshot的累计量化差。

## 单独核查三：当前 Fraction 区间版的完整外覆盖推导

记真实静态offset为phi，pre-reset时刻a的真实credit为c∈[l,h]⊆[0,Q]。区间[a,b)真实累计CPU消费x；每slot消费在[0,1]内，因此任何整段长度L的消费≤L，消费不超过该段可用credit。允许任意idling是一种放松：实际网络到达、FCFS、report尾slot浪费产生的消费序列是其子集。证明只需包含真实轨迹，**不需**构造所有放松解都可由真实队列实现。

### 量化差分包含真实 x

令公开u(t)=U(t)−e(t)，0≤e(t)<q。两次真实snapshot a,b满足x=du+e(b)−e(a)。首次a=0且U(0)=u(0)=0，故x∈[du,du+q]；以后x∈[max(0,du−q),du+q]。C0:130–132正好使用这些闭区间，闭端点仅额外保留不可能的边界，不会删真值。再与[0,b−a]相交仍含真实x。记相交后为[d_l,d_h]。

### [a,b)没有reset

真实c_b=c−x≥0。因此

`c_b ≥ max(0,l−d_h)`，`c_b ≤ h−d_l ≤ Q`。

且真实x≤min(c,b−a)≤min(h,b−a)，所以代码的 infeasible 条件 `d_l>min(h,b−a)` 对真phi必为false；`d_h<d_l`亦不成立。代码:45–48返回区间包含c_b。

### [a,b)至少有一次reset

设first=r1、last=rn、count=n。最后reset前真实消费z满足

`z ≤ A = min(r1−a,h)+(n−1)*min(P,Q)`。

首段只有初始credit且长度r1−a；任意两个reset间长P且最多Q；即使真实队列不能把容量用满，这仍是上界。最后reset到b真实消费y满足

`0≤y≤min(b−rn,Q)`，`x=z+y`。

于是

`max(0,d_l−A) ≤ y ≤ min(d_h,b−rn,Q)`。

真实y是此区间见证，因此代码:52–55的上下界不会倒置；reset覆盖旧credit，`c_b=Q−y`，正好落在代码:56返回区间。r1=a时首段长度0正确；rn<b，故b处reset不被提前使用。该证明不要求x、c、y是整数，也不要求饱和。

### 时间归纳、latest-only与current

初始真实c_0=Q，真phi在公开support中，故初始字典对应区间包含真实credit。以上两分支说明每次接受有效报告后真phi仍在字典，真实pre-reset credit仍在其区间；归纳成立。`latest_only`从同一满额origin到当前snapshot重做单次外投影，也包含真phi。旧报告不回卷不会破坏归纳。

`current_projection`从最后snapshot s到now使用未知消费[0,now−s]；以上证明再次适用。若now本身是reset，则代码:67–68将投影替为[Q,Q]，与callback时刻的post-reset真实值一致；否则保留pre-reset投影。now=s且恰为reset时，空区间投影先保留旧值，再替为Q，正确。无新报告时同样成立。

因此，在上述冻结生产者/编码条件下，**当前指定hash的Fraction区间版**对每个有效已接受报告与callback保留真实静态phi，并且该phi的相应credit区间含真实credit。其他假phi可以存活；这不是精确可行集、唯一识别、概率coverage水平或posterior定理。

### throttle一致性与额外入口检查不会否定真实stream

真实blocked slot消费为0，其余slot消费≤1，故x+Δthrottle≤b−a。由d_l≤x，代码 `low+dth>dt+q` 不会对真实数据触发；dth≤dt及累计count单调也成立。count不参与逐phi筛选，既不强化上述coverage也不能冒充nr_periods。

`PublicTemporalReplay`另外调用committed_app_debt。此条件与phase投影分开：在冻结工作相等、所有已发绑定与描述保留、单worker报告按序完成、无其他消费者的条件下，snapshot序号k意味着恰好k个报告完成，各消费.1；所以公开usage−k*.1是累计appCPU的向下量化，落在[−q,total_committed_appCPU]内，不触发该入口守恒检查。若以后只保留动作窗口/改变报告CPU/引入外部消费，该入口也需复审，即使phase投影代数仍正确。

## 单独核查四：Fraction与bootstrap报告的边界见证

冻结模型并不要求整数credit。取phi=2：t=0报告入队，host1、Q50、report demand=.1；[0,1)消费.1，t=1 finalize snapshot usage=.100、credit=49.9。当前代码首次观察区间为[.100,.101]，无reset分支返回[49.899,49.9]，包含真实值；不能把该值取整后再宣称本证明仍适用。phi=1时t=1 snapshot仍为reset前49.9，当前projection再应用t=1 reset得到Q；这同时说明snapshot/current不能混用。该见证仅手工代入源码公式，未执行。

## 单独核查五：C-support接入现SEPARATE的可信基础

C0字典key一直是绝对静态reset offset phi。当前周期位置是(now−phi) mod P；未来评分时应使用(at−phi) mod P。`_finish_periodic`以绝对offset计算下次reset；把key直接解释为当前elapsed或remaining-to-reset会错位。缺G/PBQ只影响队列/到达精确性与评分价值，**在上述任意idling放松下不构成误删真phi的理由**；若后来利用缺失G/PBQ臆造最小消费，则本证明失效。

`baselines/v6_policies.py:79–112`确有唯一局部相位平均环节107–109；公共网络路径97–100/111–112、standing与CPU demand102–104、bucketproxy32–66都可保持原样。`ActorOnlyBaseline.begin_view`提供一次公共预处理，virtual_commit保留旧顺序/债务，finish及M0_COMMON保留共同上传。故“只替换该循环的phase list/weights”的设计在接口层具有可理解的狭窄注入点，无需为此先补PBQ。当前没有该候选实现，不能认证接线、fallback、计时或逐动作等价。

全相位时数值等价仍需实现审查：既有probability为float .01，而候选若用`1/len(S)`及不同迭代/求和顺序，理论等权相同不等于浮点逐位相同；既有_best EPS=1e−9，需明确既定次序/原权重复用或解释其数值等价标准，不能空口保证所有tie边界动作完全相同。删相位后等权是人为评分规则；可行相位集合没有似然，不是条件后验。即使真phi覆盖正确，均值评分可能更差，不能推导J改进、置信度提高或复杂度净收益。

## 六项结论与当前阶段判断

1. **覆盖主张：** 当前hash的Fraction区间C0，在冻结初始满Q/host1/单worker/量化与边界条件下，静态phi及其credit外覆盖可由以上源码级归纳证明。
2. **剩余空间：** 支持排除可作为现Calendar的历史信息消融；不证明精确phase识别、Linux重建或独立新算法价值。
3. **技术/模型缺陷：** 题述误称已由Director更正，不构成方法缺陷；未来接线/数值等价未实现未审。nr_periods不存在、blocked计数不能替代、等权不为posterior。
4. **解决证据：** 本次Fraction版本coverage条件已给出，不需要拿无矛盾重做“证明”。候选实现由其他人员编写，fresh reviewer审唯一注入点、原共同链及数值等价。任何后续更换credit抽象都需要新的覆盖审查。
5. **最便宜验证：** 先完成接口设计封口，source-only；本报告不请求运行或免费replay。若以后另行授权，可由独立evaluator作hidden-label containment审计，actor不可获得hidden标签。
6. **阶段建议：** 对**指定Fraction版的外覆盖数学问题：条件性成立**。对窄C-support-EFT正式实现前准入：**REVISE（先封接口契约）**；当前区间外覆盖具备可信理论基础，可支持进一步独立设计审查。收益与独立贡献仍INCONCLUSIVE，不能据此直接GO-RESEARCH/执行。无证据支持NO-GO整个temporal领域。本报告不批准实现/实验，不改方法，不触碰后台队列。
