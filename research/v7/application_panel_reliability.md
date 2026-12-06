# 应用E2成本raw及28项诊断matrix分阶段独立可靠性审查

2026-12-06，Reviewer B。先raw-first读V7_APP_COST_{MOBILENET,GRAY}_1的receipt、target result/full_result/physical_config_recipe；纯JSON/hash核来源、recipe、reward和任务/计数。随后静态读application_panel_manifest、28个outer及28个inner spec、新driver授权门与runner固定panel分支。未运行目标/模型、未改代码/raw/根状态、未读sealed数据。

## 两cost实际结果

|app|status|required/completed|holding job-ms|mean flow model-ms|steps/ticks|targetCPU秒|wall秒|peakRSS bytes|
|---|---|---|---:|---:|---|---:|---:|---:|
|MOBILENET|COMPLETE|200/200|19078|95.39|146/1453|7.061530|7.220818|59219968|
|GRAY|COMPLETE|200/200|3891|19.455|11/102|0.715921|0.860295|29294592|

outer均SUCCEEDED/exit0；200任务全部destination0，无unfinished，sum各job flow精确等holding。reward分别-9539/100和-3891/200，独立Fraction核-reward×200等19078/3891。各200位置proposal也全部commit；upload_proposals0、eligible/truecompetition0，与ALL_LOCAL一致。controller invocations146/11，commits145/10少一次属于终止前pending，不可把末次调用时间当已执行commit；所有实际validated动作与proposal一致。

private_recipe checksum独立重算成立，完整配置jobs200、localhost1/speed.25及application标识正确，输入measurement hashes均吻合。receipt旧driverSHA d5dc18ddc4a25be881fc133e12271488cbb753cb640c07832a4a55196f1aaec9、旧runner15bc3e5730329c3ffc720b93124f07949383a1ebf38d589e4d42e2b03a8c00bb，正是此前独立终核版本。当前全源码对比只有这两已明确新增panel授权/路径门的文件不同，其余physics/actor/generator/measurement全部逐文件hash吻合；不能声称旧raw用的是当前新hash，也没有意外重写旧source证据。

两次新增targetCPU合计7.777451s，Root给549.032252s为V7累计targetCPU，不混称两cost耗时。实际成本足以支持低成本远端smoke，但不能据ALL_LOCAL运行成本担保其他scalar策略开销/完成时长相同。cost尚未检验remote协议适配。

## 28矩阵静态完整性

28=2app×2配对development seeds710201/710202×7唯一成熟策略：ALL_LOCAL/M0一项，AVG_EFT、CPU_ONLY、SEPARATE各M0/M1两项。管理脚本核28条组合唯一，无缺失/重复；所有outer target_spec精确等固定app_panel_<runid>.json；每inner target的app/seed/family/rule与manifest吻合，20×10/rho.6、cost_onlyfalse。每项ordinary1/CF0、180CPU240wall、1GiB，全部当前held，inner panel_authorizedfalse。source_inputs当前逐文件hash均匹配。

同app/seed的七项使用同jobs/marks/hostphase/radiopath生成参数，只有算法选项不同，符合paired development对照；两个app不是相同物理工作负载，不以crossapp差直接推机制效应。M0/M1对比改变上传规则但API权限共同合法，不能把权限价值自动写成新方法创新。SEPARATE仍是声明的周期算术近似，不是已证exact calendar或隐藏phase读取。V6 legacy featurevectors仅传统scalar诊断，不能据本panel标学习schema可用。

## 当前执行许可：只释放两条远端smoke

**GO-SMOKE：仅V7_APP_PANEL_MOBILENET_S1_AVG_EFT_M0_1和V7_APP_PANEL_MOBILENET_S1_AVG_EFT_M1_1各一次，共2ordinary/0CF/0training。** 它们属于28矩阵，后续不得再跑一次同配置称formal panel；剩余26仍held，需smoke raw独立gate再决定。当前205ordinary背景下两条后207；未来若26另获准总233，150confirmation reserve保持，但实际预算/CPU/deadline需每run新鲜检查，本报告不直接释放剩余26。

两smoke用seed710201、MOBILENET/20×10/rho.6、对应两上传规则，固定5ms、单核1GiB180CPU240wall，每case预扣1ordinary与220CPU秒容量、wait4记实耗/管理CPU并明确tail非实测。失败/timeout/非法PublicAPI均保留、照收、不自动重试或换seed；若算法全选local没有positive remote服务，应报告smoke不具有远端判别力，而不是假称remote链路已验证。

统一PublicPolicyGuard调用时detach验证保留，不能提前给未descriptor/未ACK remote payload增权；共同记录publicmask、评分、proposed/latevalidated/commit、selectiontransitions及实际payload windows/fulltrace。smoke raw必须具体检查remote任务至少一个真实upload/forward/CPU/result完整链、bytes conservation、200全流/reward积分/censoring、提案与有效动作差、公共估计/真实竞争计数、实际开销。mask有candidate并不证明有payload服务，单candidate不是真competition。

## source/runner门及封印

driver新增：cost_only不为true时必须panel_authorizedtrue，否则拒。runner paneltrue时required固定configs/v7/app_panel_<runid>.json，target_spec必须与固定路径相同；不允许任意argv/spec路径。exact spec+measurement hashes、全实际代码manifest、独占锁/不可重复run、fsync证据、postwait错误仍核CPU账的保护保留。修改仅授权门，不改变物理/actor/目标参数；旧成本source身份保留。

当前driverSHA98995b068e1a75c4f8fe71542e832c076b5127e5121ca3fc1014a52f0fbe596c；runnerSHA965dce2916c089af666dd18e1e96da51f3d3350c073f06959c2042d4cce1c542；manifestSHA95d755bb52d45f29a6936dcbd1e018ffb37141ca704c77a1f96541f33503bedf。Root可以只对两smoke把inner launch/panel flags及review元数据改true后重封innerSHA、outerinputs/config和runapprovals；不得将其余26一并开放或改seed/评分/ratio沿用本许可。

本stage不授予BENCHMARK/LEARNING-READY、真实phone/cgroup/network校准、一般headroom或新算法正收益。只在smoke实际合法完成并经过独立raw审查后，才可讨论余26这一个冻结development矩阵；不允许以看到smoke效应后调协议/权重/参数并仍称原预注册panel。

## 两远端smoke raw复核与余26限定释放

2026-12-06后续，先读两smoke raw receipts/target summary/full_result/physical_recipe及public_policy_trace，再审协议bound设计。未执行目标、生成radio或修改源/raw。纯JSON/hash/代数检查是管理审查。

|MobileNet seed710201 AVG_EFT|M0_COMMON|M1_REMAINING_AIRTIME|
|---|---:|---:|
|required/complete|200/200|200/200|
|holding job-ms|16896|17067|
|mean flow ms|84.48|85.335|
|remote jobs|72|70|
|uploaded payload bytes|2064428|2037550|
|steps/ticks|142/1419|142/1419|
|eligible/single/truecompetition calls|112/52/60|115/49/66|
|nonNone upload proposals|112|115|
|targetCPU seconds|6.951729|6.877868|
|wall seconds|7.120605|7.069884|
|peakRSS bytes|59899904|59904000|

两outer SUCCEEDED/exit0、target COMPLETE，完整per_job各200，sum flow等holding，reward分别-2112/25、-17067/200满足-reward×200=holding。200location全部commit；三方payload一致：sum perjob uploaded==bytes_created.payload==bytes_serialized.payload；两run全部remote jobs都有真实first_payload→edge_ready→CPU→usable链及完成输出，不是仅有mask/非None提案。各102个actual_payload_intervals，完整trace约42070/42062events。

两private physical_recipe结构**完全相同**，包括jobs/releases/marks、phase、radio seed/recipe、buffer和所有物理参数，构成真正同外生流paired对照。全部receipt source/input hashes与当前实际files吻合，未发生模型/actor偷偷修改。所有拟议upload都在调用时保存public_choices中，统一guard版本相同，没有unknown job提案。

必须保留晚验证差异：M0有12、M1有17次proposal uplink非None被late validated为None，location列表未改变。逐条核对应job last_payload_end_ms<=该decision.late_validation_ms，均属于调用时公开视图过期/5ms付费计算期间或此前已完成payload而在fresh state过滤；没有非法提前upload/late新增assignment。不能把这些差异删掉后声称proposal全都实际服务。真实remote链路与public stale mask过滤已在此scope得到证据；未穷尽所有动作/状态或环境clone。

M1在这个world比M0差0.855ms/job，并少2个remotejob。这不是要修掉的“失败case”，也不证明M1总差或无联合机会；上传变化会影响后续报告/评分/路由，两个规则不能在后果历史不同后强制路由相同。禁止根据首2结果改资源/权重/策略/seed或把它们再跑一遍称formal。

**GO-PANEL-REMAINDER：允许既定manifest减去首两smoke的余26个冻结development调用，各一次、各1ordinary/0CF/0training。** 不需额外重复original/smoke。保留app、seed710201/710202、7成员唯一组合、rho.6/20×10、fixed5和既定所有评分/上传规则；只改inner授权true/reviewmetadata及重封source/input/config/outerapproval。当前207ordinary背景下余26完成将233ordinary，150确认reserve不动；每case1核1GiB180CPU240wall，220CPU秒容量保护，26个targetCPU硬上限4680s另计真实管理/尾预留，启动仍逐run检查剩余CPU/截止/锁/资源。

任一失败/timeout/postprocess UNKNOWN/raw invariant异常保留并停止自动推进，由Director审查；不自动补seed/扩限/删成员。若完整完成，后续fresh raw审查再决定scoped benchmark状态；本次不授予BENCHMARK/LEARNING-READY、不准正式训练或新方法/确认调用。两smoke本身仍计入这28，不得重复收费执行。

## 独立数学附审：应用物理与协议grid下界

只读results/v7/processed/application_physical_bounds.json和research/v7/application_reference_design.md，再对两个已有cost physical_recipe用Fraction独立代数重算，没有physical rollout/生成器调用。结论：**下界式在本已声明API合法、非流式、1ms网格、fixed4+1及指定rate/host条件下有效**；processed平均数字一致。

物理界逐job取min：local=w/.25；remote=b/R+b/125000+w/s+o/125000+o/12500。串行upload/forward/CPU/reverse/downlink各是必要服务；R是公开支持peak5000/7500，s是瞬时peak .625/1/1.5，不能以Q/P均值替代max服务速率。忽略所有control/传播/queue/report/quota/competition非负成本只松弛。sharedradio/同edge多人竞争不可能使单job突破界，逐job min再平均仍有效，即使所有minroute不能同时实现。

协议界令B=10ceil((r+2)/10)。descriptor最早r+2，调用合法bind最早B，commitB+5、commandreadyB+7、ACK公开最早B+9，因此首次uploadcommit>=B+15。local C>=B+7+ceil(w/.25)；remote在B+15后按input/uplink、prop1、forward、prop1、CPU、reverse、prop1、downlink、prop1逐阶段ceil slots。每阶段store-and-forward且边界finalize后才可下一阶段，故不能将所有连续duration加完才ceil；paidcontrol不能与本job输入前置条件倒置。此前rawKernel猜ID漏洞仍被调用时PublicAPI排除，缺该动作合同不能用B界。

独立算得cost MobileNet物理mean37.67923503553333ms、协议3311/50=66.22ms；Gray物理4.726695032ms、协议3691/200=18.455ms，与JSON一致。MobileNet local-only协议95.39正好是该cost AL结果，Gray协议比AL19.455小1ms，这只是界的松紧，不证明其他route/queue无损最优。

这些是**cost seed710101/710102**的保存world算术，不是本smoke seed710201的界；不能直接用cost界减本smoke性能得“headroom”。应每个panel world用其保存cfg作标注清晰的离线代数评估，非新物理分支。physical bound甚至对全信息成立；protocol bound依赖API调用权限和fixedgrid。任何大gap都不是可达在线机会/学习必要性证据，小gap只在相应world与有效界下约束可改进上限。文中可选12ordinary/12CF correctness包未获本报告授权，无须为填quota额外跑参考；tiny27也不是200任务应用最优。
