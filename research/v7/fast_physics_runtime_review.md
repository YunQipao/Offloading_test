# V7 buffer聚合实现：四项运行等价独立复核

2026-12-06，Reviewer B。raw-first读取results/v7/raw/V7_FAST_EQ_{PATH,STALL,CENSORED,S20}_1/target的result/full_result/actual_projection及receipt；用纯JSON/hash管理脚本独立比较冻结参照，核实际source_manifest、input SHA及run config SHA。未导入或运行模型/实验，未改源/raw，未读sealed数据。结论不依赖作者PASS摘要。

## 实际证据

|case|status|holding job-ms|mean model-ms|steps/ticks|targetCPU秒|wall秒|peakRSS bytes|
|---|---|---:|---:|---|---:|---:|---:|
|PATH|COMPLETE|120|40|7/67|0.175459|0.221129|26091520|
|STALL|COMPLETE|120|40|7/67|0.168329|0.258478|25952256|
|CENSORED|CENSORED|87|null|4/40|0.155640|0.208624|25960448|
|S20|COMPLETE|15995|79.975|124/1240|27.777059|27.903739|56156160|

四个outer receipt均SUCCEEDED/exit0，内部result均PASS；每个actual_projection自行canonical编码SHA等于冻结reference的独立重算SHA，并与result记录两SHA一致，非仅“hash字段互相相等”。PATH/STALL/CENSORED使用旧_v6_checks冻结投影，包含public observation hashes、policy actions、Fraction完整终态/事件物理状态和规范时间；S20直接原完整full_result仅去四个实际timing字段，与旧V7_WORKLOAD_COST_S_1精确结构相等。没有重跑original。

逐run source_manifest全部实际文件byte SHA匹配当前源，source_manifest canonical SHA匹配receipt；所有spec/参照物理cfg/projection/result的input SHA均吻合；四个精确run config byte SHA也吻合receipt。源码/输入未在这四次中混用不同版本。receipt保存evaluation计数，PATH/STALL各3location、2upload proposal，CENSORED3/1，S20200/0。

各raw的sum(per_job.flow_ms)分别120/120/87/15995，均等holding；CENSORED mean为null且unfinished=[0,2]，没有把截尾当完整成功目标；该case的equivalence PASS只表示两个实现同样截尾。入口已审Fraction累计reward恒等式断言在各run成功执行，未另加未计费rollout核验。no_action_advances字段含义仍“无controller调用advance”，不能泛称所有空动作数。

## 实现准入及不扩展的结论

**GO：允许V7BufferAggregatedStepper作为后续已审同模型FIXED5 benchmark的实现替换。** 依据不仅四条样本轨迹，还包括前轮对每bucket原filter与单遍聚合同项同序的静态代数证明；这四项关闭了指定fixtures及S20实际入口的回归门。well-formed inherited integer用户/目的地、完整字段/非负整数bytes范围内，重构不增加actor信息、动作或改变buffer容量/物理服务。源proof、caller约束和fixture证据必须一起保留，不宣称运行穷尽所有可达状态。

此准入不授予BENCHMARK-READY或任意新run，不扩大用户/任务规模、CPU/network参数、M2权限或正式训练预算；具体baseline/计时/entry仍需其各自gate。S20/L3已审E2 FIXED合同可使用该实现；L20是否模型准入仍由独立L20 raw/model评审决定，而不是由本小S等价自动推定。未来改_fields、cached counters、lazy paths或public schema要重审。

S20 targetCPU27.777059 vs原28.01355，仅单次差约0.236491s（约0.84%），没有重复/同负载控条件/分段profile。**不作显著加速、主要瓶颈占比或策略性能声明。** 两实现保持同一物理目标79.975ms，程序CPU差异不能称offloading算法收益。RSS数值也仅各次receipt，不解释为已证明内存复杂度改善。

没有实现/验证同信息clone/restore、ACTUAL_CLOCK时序等价、学习step/save-load、critic隔离、RL训练或真实CFS服务；实际clock下更快检查可能合法改变延迟轨迹，不能强求同trace或以本结果证明相等。后续可由Root在这次raw gate结束后修改genericwrapper加独立app operation，但新的wrapper必须另封hash/静态审；本报告不预批未来修改。本reviewer未操作服务器。
