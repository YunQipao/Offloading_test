# 完整28项应用E2基准阶段独立可靠性审查

2026-12-06，Reviewer B。严格raw-first：读取manifest全部28行及各receipt、target full_result/result/physical_config_recipe，独立JSON/hash核source/input、paired recipes、全任务reward/bytes/guard evidence；随后只重读先前独立application_reference_design协议bound推导。没有读取Analyst新analysis、运行目标/生成器/实验、改源/raw/根状态或访问sealed数据。

## 当前阶段决定

**GO：scoped BENCHMARK-READY，限当前应用grounded E2、20×10、rho.6、FIXED5、两个development worlds/每app和七个已冻结成熟策略。** 它已能支持可解释的受控比较及明确负对照，足以开展最多4条路线的独立设计/可证伪预注册；不等于4条方法获执行或训练授权，也不保证学习必要性/算法创新。全分布light/heavy扩展可先预登记并完成，随后再冻结路线研究问题。

clone/restore完整环境、训练actor-only计时/保存加载、学习schema及LEARNING-READY仍OPEN；它们不是本BENCHMARK阶段必须假装已通过的门。无LEARNING/CONFIRM/SCALE/SUBMISSION许可，原训练0、确认reserve150不动。tiny27证书仅旧确定fixture/API合法类；应用没有exact optimum。

## Raw完整性与公平性

28个run均SUCCEEDED/exit0/COMPLETE，各200required/per_job且无unfinished；sumflow=holding、精确Fraction reward×-200=holding全部通过。source_manifest和exact inputs SHA逐项与当前真实文件吻合，没有漏项/额外重复run或模型/actor/资源变化。2apps×2seed×7唯一组合覆盖manifest；每个app/seed的七份private physical_recipe结构完全相同，包括完整job/mark/release/phase及radio recipe，paired exogenous stream成立。

所有proposed upload都在当次保存public mask内；全部735个跨策略remote任务有positive payload→edge_ready→CPU→usable完整因果链，bytes_created/serialized.payload与逐jobuploaded和一致。232次late-validation差异全部是payload已在latevalidation前完成后uplink过滤None，assignment原样，无新ID/提前remote增权。保留原proposed/validated/commit/actualpayload证据，不能仅看算法mask或proposal数。

28targetCPU合计223.811928s（约3.73分钟CPU），含首两smoke，其余26不另重复加。每episode实际CPU约.662–32.211秒，最高在Gray CPU_ONLY adverse cases，远低180硬上限，但不能借此担保未来更轻负载长horizon或新算法CPU。233ordinary累计由Director账本负责，此审查不改账。

## 辨别力：有真实比较，也有负边界

|app/seed|ALL_LOCAL|AVG M0/M1|CPU_ONLY M0/M1|SEPARATE M0/M1|
|---|---:|---|---|---|
|MobileNet710201|93.990|84.480 / 85.335|125.240 / 124.195|89.890 / 88.735|
|MobileNet710202|94.795|88.465 / 88.980|125.945 / 126.650|92.270 / 92.060|
|Gray710201|19.415|19.415 / 19.415|182.665 / 173.450|19.415 / 19.415|
|Gray710202|19.630|19.630 / 19.630|206.160 / 216.720|19.630 / 19.630|

数值为mean all-required flow模型ms，**两个whole worlds是配对development样本，200job不是200独立replicates**。MobileNet远端路由/上传确实被行使，AVG/SEPARATE上传选择有真competition（约59–96次/episode）；固定成熟规则显著区分结果，但M1并不自动更优：AVG M1两world均略差，SEPARATE M1两world略好，CPU_ONLY正负混合。不能将轻微差异称统计显著或新算法机会定论。

Gray的AL、AVG、SEPARATE五个成员完全同值/全local，是合理的returnbytes/network负对照；CPU_ONLY各16个remote且劣化严重、truecompetition345–454，显示忽略通信的代价与实际remote路径。这里不能声称Gray是富上传次序优化benchmark；它可作为应用负边界保留，不得删它只报MobileNet。七成员是四种位置家族加三个上传变体，不是七种独立研究算法。

这足够支持scoped benchmark辨别力，不支持必有新路线/学习增益、最优接近度、一般rho鲁棒性或真实手机/edge收益。四路线设计需明确相对已执行强成熟策略的可证伪信息/行动/机制区别，不能只为战胜CPU_ONLY或AL而忽略AVG/SEPARATE，不准救援冻结calendar/Rollout或按这两seed拟合权重。

## 下界独立范围核验

先前physical/协议bound推导在本same contract下有效：slot1ms、binding调用grid10ms、固定4+1、descriptor/ACK各至少1slot+prop1、公开合法调用禁止未知ID/未ACK payload、store-and-forward，每stage ceil及瞬时peak速率。quota/report/queue/competition删去只乐观；不能用quota平均代替瞬时速度、不能在rawKernel猜ID域套API协议界。

本次独立从四份已存panel world recipe纯代数重算协议meanLB：MobileNet710201=61.385ms、710202=64.240ms；Gray710201=18.405ms、710202=18.605ms。它们与cost world710101/2不同，不能混算gap。Gray AL相对有效界只剩1.010/1.025ms绝对松界差，这限制该world进一步可改善上限但不证明AL全局最优；MobileNet剩余差较大可能主要是竞争/协议松弛，**不是在线方法可达机会**。不需要为BENCHMARK额外付费枚举应用exact solver，亦不授权reference文中可选12/12 package。

## light/heavy冻结扩展：合理但不是即时launch许可

**支持预登记56个条件扩展scope：2apps×rho(.2,.9)×same2development seeds×same7policies，各一次、1ordinary/0CF/0training。** 理由是user要求light/mid/heavy，generator/adapter事前已声明.2/.6/.9，增加两既定负载而不改硬件/模型比例/评分/任务数/输出/传播，能检验中负载结论是否局限某个rho；应在新方法/训练前冻结完整分布，不能看某方法结果才挑负载。

预算算术：当前233，扩展56后289/600；扣150reserve后非保留可用由217降161，保留150不动。每case沿180CPU240wall/1GiB/1核，56target硬上限10080CPU秒（2.8coreh）另计管理/预留，原48coreh/72h及confirmationCPU/steps/start规则不变。实测现panel3.73分钟CPU支持“有限可承担”判断，不证明56能按均值成本完成；light因arrivals窗口更长，CPU_ONLY adverse或report增长可能更贵，失败/censoring真实保留。

没有发现阻断该扩展问题设计的统计/公平性缺陷，前提是：同app/rho/seed七项private world完全相同；rho之间使用same tagged exogenous streams是common-random-number配对，不将跨rho/app当独立seed；不把2seed写成确认或总体显著性；按app/rho/seed完整报告，不靠混合总均值掩盖adverse条件；不调基线/ratio/输出或换seed，所有失败也算原56，不自动补跑。

当前driver run_target仍只准rho.6，这是明确需要作者改的实现门；仅放宽到预定{.2,.6,.9}并锁56新manifest/spec/outerconfig、原physics/actor/source依赖和measurementhash后，须独立精确source/config终核。**本报告不凭设计论证裸释放尚未审到的56新调用**；先提交该唯一有限扩展，不改rho.6旧raw/重跑28。若具体资源或科学异常出现，停止自动矩阵推进、保留记录再审，不默默clip负载/缩任务或扩CPU。

## 最便宜后续证据与stage限制

已有28可作为中负载固定基准。下一步最省独立新信息是上述预先固定light/heavy条件，而非为已有问题额外追tiny oracle或重复旧case。四独立路线可先做不同因果机制/算法设计与failfast预注册，实际route calls/training必须等待相应独立科学/资源/LEARNING门；路线数≤4、各revision≤1照旧。此报告只一位Reviewer B可靠性结论，Director结合另一独立价值审查决定根状态，reviewer未自改门或方法。

## 56项light/heavy精确源码与配置终核

后续静态读取新的application_load_extension_manifest及56outer+56inner，检查current driver run_target负载门。所有56个组合唯一、完整覆盖MOBILENET/GRAY×rho.2/.9×seed710201/710202×既定7成员，outer paneltrue且target_spec固定app_panel_<runid>.json，inner明确cost_onlyfalse/20×10、资源180CPU240wall1GiB、ordinary1/CF0/training0。当前inner launch/panel flags和outer launch全部false，符合held状态。source_inputs逐文件实际hash核验无错误；相对旧rho.6 spec只有driver SHA改变，generator/physics/actor/API/measurements全部相同。

driver的执行门现`if spec['rho'] not in (.2,.6,.9): raise`，仅允许事前声明合法集，不再是首阶段.6-only；其余cost-only政策门/完整law校验/统一guard/持久化/计数/资源合同保持。wrapper本次未变，仍固定run_id派生spec路径、精确inputs+全source审批，不读取任意target argv。新manifest不是自动执行队列。

**FINAL GO-LOAD-EXTENSION：允许唯一这56个冻结development调用各一次，仍非训练/确认/规模授权。** Director只切inner launch/panel flags及reviewmetadata、重新封innerSHA与outerinput/config/actualsource approvals后逐run资源门执行，保留旧28原raw不重跑、不加其他rho/seed/策略/模型改动。每次1ordinary0CF/0training、1核1GiB180CPU240wall；150ordinary确认reserve不动。完整后普通累计289/600且161非reserve remaining的算术成立，实际CPU/deadline每次动态复核。任何失败/censoring/接口或资源异常按预审规则保存并暂停自动矩阵，不能秘密补跑或削任务使其PASS。

本次driver SHA cfb212e4144693bf00fb8374314714e37334e261900159756959d867e576ac4b；wrapper SHA965dce2916c089af666dd18e1e96da51f3d3350c073f06959c2042d4cce1c542；extension manifest SHAdbd3eb43ff2aa1bbc866fd797f13800da7ecf76eafedf12f4df3f8ab0db04c69。flags/reviewmetadata切换后的spec/manifest有新hash须以最终封印为准，不以旧hash绕门。

扩展完成前只继承rho.6的scoped BENCHMARK-READY，不能提前写light/heavy已验证；扩展raw审查后才决定全3负载scope。允许独立路线设计准备不解除任何方法调用/训练门，也不把light/heavy postdevelopment数据叫unused confirmation。此次未读Analyst新analysis，未执行任何目标或修改根状态。
