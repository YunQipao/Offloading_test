# Reviewer A：最新实测价值及正式benchmark选择

2026-12-06。先读matched、MobileNet smooth/mixed/noise、Gray batch的target原始result/receipt，matched另读full_result；再核对旧Gray原始记录、v7_mobilenet_measure.py、work/v7_baselines_proposal.py及正确路径research/v7/baselines_proposal_handoff.md。仅标准库JSON读取，无实验/模型导入、源数据修改或封存访问。本人未编写所审方法/应用。

## matched锚：实际27与严格边界

matched receipt SUCCEEDED、exit0，targetCPU .115527s、wall .157129s。三任务实际local_ready/cpu_start17/27/37，服务8/10/12ms，usable25/37/49，flow25/27/29，均为local；总flow81，J27。原始result记录early_unknown_binding_rejected=true，5environment steps、3location actions、0upload proposals。这与此前独立时序下界一致：local逐任务25/27/29，remote即使忽略竞争也至少37/38/39。

在**调用时必须经公共API验证、确定path fixture、10ms控制、固定4+1ms付费、不可提前绑定未见描述符、不可拆分/迁移/复制、原网络和FCFS**的域内，AL同时达到每任务任意合法route的下界，故此tiny M1因果及合法离线最优均为27。不是仅接受result中的certificate字符串。结论不含任意raw Kernel wire、S/L、实际时钟或一般部分可观测问题。

ordered subset绑定合法，等待all-batch也可行；旧162的37是静态waiting类最优及较松可行上界（wrapper未实测要保留），不是被API强制立即绑定排除的非法结果。37到27是启动/绑定时机差，不能算上传联合贡献。

## CPU应用原始结果能校准什么

|应用输入|wire输入B|结果B|连续batch processCPU均值ms|batch wall均值ms|
|---|---:|---:|---:|---:|
|MobileNet smooth|13439|4000|18.885787|19.024050|
|MobileNet mixed|123121|4000|20.296813|20.461740|
|MobileNet noise|232962|4000|21.448670|21.530535|
|Gray raw RGB|921600|307200|1.181674|1.185577|

三classifier case各1warmup+20逐操作+50连续batch，共71task calls/独立进程，各receipt成功，target CPU6.536847/4.503521/4.596403s，RSS约365/365/368MB。50次batch的rusage CPU均值18.93948/20.36176/21.45092ms，与processCPU量级一致。三case是三张合成内容/压缩特征不同JPEG，不是三真实场景分布或多个手机；task repetitions非独立环境/种子。decode/softmax等短段CPU零不能解读为零工作，batch只提供均值，无per-task CPU P95。

Gray新增1000连续操作+1warmup，processCPU总1.181674s、rusage总1.182743s，receipt成功targetCPU1.433194s/RSS43.68MB；输入输出hash与旧Gray一致。旧逐操作CPU均值.275281ms、median0存在短段计量问题，应保留原记录但不要作为CPU demand主标尺；新连续batch均值更适合当前reference demand。不能把batch内1000次称1000独立评估，也不能把rusage与外层wait4重复加账。

**重要合同纠正：实测分类输出是完整1000个float32 softmax概率、little-endian共4000B，不是top5。** 源码104–107行与raw一致。若正式benchmark改top5，必须作为新前瞻合同另审，不能声称当前测量已覆盖top5；建议保留已测4000B避免无必要改动。

以上可冻结“这一host上该实现的warm参考CPU需求+具体input/output配对”，Gray1.18ms与分类约19–21.5ms均有正实测支撑。不能校准手机性能、有效GHz/IPC、edge/local比例、quota/无线、自然图像分布或S/L循环数。应用输入生成/JPEG encoding在release前完成并排除task时，正式合同须明确任务从已有encoded JPEG开始；若想包括采集/编码，应另定义，不能免费混配。模型常驻、cold load分开，各route相同；不拿local每任务cold而edge warm制造收益。

## 正式主线选择

**建议先冻结CPU应用主线：MobileNet分类主任务+Gray负对照；S/L保留为独立文献量级E2边界，不自动启动原84面板。** 用户要求真实CPU应用，现已有实际实现与输入输出证据；此选择发生在任何baseline性能panel之前，可按应用合同和证据充分性作出，不必要求正收益或新方法原创。三张合成图像的内容仍必须标为synthetic，不能写成真实部署dataset。

应用主线只能称application-grounded synthetic E2：reference host时间进入参考work单位，local/edge scaling及理想cap仍是明确外部假设。建议reference-host倍率设1，手机/edge相对倍率只取此前文献支持且独立冻结的范围，列出来源；不可将单机ms乘GHz比声称已测手机。S/L所有cost、tiny负例与scope原样保留，既不倒填应用数据为S/L校准，也不因应用可执行而授予LEARNING-READY。

## 最小公平且可支付headroom设计

先前baselines adapter仅接受v7-SL-e2版本/S或L，因此应用generator与合法adapter还没有获审，**不能现在直接运行**。先冻结三个classification配对marks的均匀权重（各1/3是合成选择，无实测频率依据），Gray固定mark；不依据性能删smooth/noise或扩大某一图权重。参考work取连续batch完整任务均值，input/output保持实测配对；prospective到达rho根据该app参考local service推导。原1ms physics与5ms控制对Gray约1.18ms很粗，应明确量化/控制开销边界，不能事后免费降低时钟以救结果。先收费一个目标20用户×10任务应用规模成本/正确性probe，包含radio arrays、长drain与输出buffer，独立审核内存与时间上限。

最低有解释力的第一stage为**7非重复成熟baseline×2apps×rho.6×2配对development streams=28ordinary**，FIXED_CLOCK、20×10（以目标规模cost门通过为前提），无CF/训练。7策略为ALL_LOCAL及AVG_EFT/CPU_ONLY/SEPARATE各M0/M1，ALL_LOCAL上传版本去重。先一套完整配对流可成本分段执行，失败仍计，不改对照和mark分布；28是诊断而非充分统计确认。若要负载判断，预注册后续rho.2/.9另56ordinary作为条件扩展，总84；不能凭中载正收益再改参数，扩展只按预注册成本/判别性条件释放。S/L此时不并行再跑另84，L20成本门只有决定继续L性能层时才必要。

原M0 common上传**已queue-aware并可能主动idle**，不能称naive FIFO，也不能把M1 remaining-airtime赢M0解释为“首次联合队列”。M0/M1相同物理权限与因果信息，只固定不同upload算法；对照差是这两规则选择的价值，不是广义算法原创。若将M0视为限制上传控制的行为子类，动作自由差应单独叫action-permission价值，不能算新算法提升。两者都走公共mask，M0过滤为None计数并解释；有序subset合法但这些成熟策略通常全批绑定，共同binding规则必须保持一致。当前len(mask)>1仅代表至少一个非None候选，不能称多个输入竞争。记录真竞争>=2、proposal/effective switch/pause/resume、deadline截断/全任务流时间与控制开销。

如果7策略都追平ALL_LOCAL，保留该应用条件下无复杂机制必要性的结论；不调参追收益，不据此否定所有M1。任何正结果也仍须强同信息baseline、实际时钟、独立确认与原创审查；28次panel不自动开放训练。预算按最新ledger冻结并留150确认units，测量/正确性/失败全部另计，未测providerCPU不得假零。

当前决定：matched27在限定域可认证；应用证据足以支持前瞻应用主线冻结准备；当前不自动84运行、不修改旧S/L、不授LEARNING-READY，训练仍HELD。
