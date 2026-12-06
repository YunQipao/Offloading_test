# Reviewer A：完整28基准门及全负载冻结设计

2026-12-06。先逐manifest读取全部28 raw result/full_result/receipt与physical_config_recipe，用标准库逐条核算，再读application_novelty_update.md和既有reference_design。未读正在撰写的application_panel_analysis，未执行/导入模型、改方法/raw或访问封存条件。这里只独立评估，不自批作者方法。

## 原始结果与可辨别性

28个run均SUCCEEDED、COMPLETE200任务；逐任务flow和等于summary holding。四个app×seed组内七策略完整private recipe完全相同，配对外生配置成立，无失败被排除。结果J如下，单位模型ms：

|应用/seed|AL|AVG M0|AVG M1|CPU M0|CPU M1|SEP M0|SEP M1|
|---|---:|---:|---:|---:|---:|---:|---:|
|MobileNet201|93.990|84.480|85.335|125.240|124.195|89.890|88.735|
|MobileNet202|94.795|88.465|88.980|125.945|126.650|92.270|92.060|
|Gray201|19.415|19.415|19.415|182.665|173.450|19.415|19.415|
|Gray202|19.630|19.630|19.630|206.160|216.720|19.630|19.630|

MobileNet AVG M0相对同seed AL分别改善9.51/6.33ms；两个world的M1 AVG却分别差.855/.515ms。SEP M1优于SEP M0分别1.155/.210ms，但均未胜AVG M0。CPU_ONLY在两app均表现较差，Gray的CPU_ONLY发送16任务远端、产生370/345或411/454次多候选竞争而明显恶化；其余Gray五种策略一致全local。MobileNet AVG远端60–72、SEP67–75任务，各有59–96次多候选竞争；CPU_ONLY亦非零远端并有158–168次竞争。故此基准能辨别通信忽略、不同成熟队列/上传规则及应用边界，不是“所有策略同一动作”或无竞争的无效基准。

但当前没有新方法数据，没有同一location轨迹下纯上传因果增益证明，更没有完整M1最优gap。一个简单AVG规则已改善AL是已有基线有效，不是原创；SEP/SRPT不胜AVG也不证明所有改进无空间。不能把CPU_ONLY的巨大Gray损失作为复杂新算法的主收益。两个配对world是开发诊断，不以每world200依赖任务作独立样本。

## 阶段裁决与scope

**支持 BENCHMARK-READY，限定已冻结应用E2/FIXED_CLOCK/rho.6/20×10/两开发world、合法公共API与成熟七基线的诊断使用。** 这里READY表示可解释地承载后续假设的基准基础，不承诺完整M1最优、真实手机/无线/cgroup或统计确认。已有paired causal reference与物理/协议下界路线满足当前最低参考框架，不要求200job exact或投稿级系统实证。

**完整light/mid/heavy分布尚CONDITIONAL：支持预登记56calls的设计GO，当前不能直接执行。** 需要将driver单一.6限制明确扩为原已冻结.2/.6/.9集合，新建56 inner/outer/manifest并经精确源码/config独立审查再放行；不改generator、adapter、marks、倍率、radio、报告、控制成本或七策略。不得在此步骤隐含新方法/训练授权。GO-CONFIRM/SCALE/LEARNING仍closed。

## 为什么先56轻重载而不是现在设计训练

用户要求light/mid/heavy；现中载只能判rho.6。S/L经验不能替代新应用全负载合同。固定mark/work/bytes而改变前瞻lambda，观察轻载是否所有规则足够、重载是否上传/edge排队改变排序效应，是自然且可证伪的机制区分，能避免后续方法只在中载有利时定义分布。选择已经登记的.2/.9不构成针对新方法收益调参，因为尚无新方法且参数不动。

56=2apps×2loads×2同paired development seeds710201/2×7，0CF/训练。各load生成的release/horizon不同，即使seed相同也不是同一物理world；只能同app/load/seed内配对策略，负载间是固定law的配对开发因素。全部结果/删失/失败保留，不能只保留高收益load。执行前以最高成本条件做资源风险审查但不暗加未收费probe；原180CPU240wall1GiB是保护限额，不保证所有light/horizon或heavy队列完成。若必须扩限或新增probe，单独审明确预算，不自动重试。

当前233ordinary，非reserve217；56后289ordinary，保留150后非reserve161，费用可容纳且不挤确认。target cap上界56×180=10080s=2.8CPUh，runner另计；这是预留风险量级，不是已发生/预期实耗。已见中载多数目标约.7–9.4s，但Gray CPU_ONLY可24.5–32.2s，不能以ALL_LOCAL成本替代所有分支预计。CPU reserve/尾预留/期限以最新账本重新核验。

## 参考边界与未闭合项

每个world从保存recipe actual_work_ms规范十进制/release/rate重算物理与protocol/grid LB，锁其hash，不能套用costseed或tiny27。LB只放松、不可达gap不等于learner空间；对所有固定causal policy逐个报告，不把posthoc七策略min当单一deployable reference或随机最优上界。共享airtime/FCFS/cap/report贡献需分项解释，不能用平均Q/P当瞬时最大供给来造过高下界。

后续如提出真正依赖pause/resume/隐藏history推断的机制，需查其具体开放缺陷，按需补最小独立收费fixture，不自动强制12/12包或新穷举。全28成功不足以完成save/load、counterfactual clone服务或训练feature schema认证。当前audit logging在timed path，只允许FIXED分析；ACTUAL actor-only部署成本接口仍另审。以上是明确阶段边界，不应抬成当前BENCHMARK-READY的投稿门槛。

## 值得四独立Scientist设计的具体假设（非方法/训练准入）

建议在全负载冻结及raw审查后，各自给一个有清楚反例/最低诊断的设计，先独立封存再交叉阅读：

1. **消费型credit信息是否有用：** 公开累计usage/报告年龄/队列历史能否帮助预测consumption-dependent residual，使合法route或upload次序不同于AVG/SEP prior？对照必须同history权利，不能输入真实bucket/phase；若成熟简单belief/队列估计足够或成本吃掉收益，保留该否定。
2. **上行选择是否应考虑下游完成：** ordinary shortest remaining airtime可能把输入送向当时排队/预算不利edge；同信息简洁规则结合downstream debt/结果返回能否改善？必须区分后续location反馈与纯ordering作用，以AVG M0为强挑战而非只比CPU_ONLY，不先承诺新优化/学习复杂度。
3. **不可逆binding何时承诺：** ordered subset合法，现七基线统一立即全批；有界、付费的合法deferral是否在未来未知时减少错误承诺，同时不以任意等待损害flow？报告绑定机会/控制开销，对照共同权限；tiny37负例显示等待可以更差，不是重启旧calendar/tail调参许可。
4. **决策成本与状态压缩：** 在固定report权利下，何种简洁可部署状态/决策更新节奏可近似强成熟规则并减少实际计算，或者提高同预算决策质量？若涉及学习，先给标签/信息/环境步骤/starts成本合同与最便宜非学习挑战，不直接训练。固定报告不能被包装为主动VoI采样创新。

五近邻仅PARTIAL阅读已覆盖ordinary joint、packet progress、stale预测和VoI，窄“消费预算+上行交互”仍conditional，不能宣称无人做过或所有组件新。上述是独立设计的可检验问题，不是批准四新route、先验原创或学习优越。Scientist数量/槽位由Director按用户已授角色安排，本报告不自行派任务。

完整56若没有剩余可用空间，应保留轻中重范围内简单规则充分/复杂度不必要的证据；若存在空间，也只支持具体mechanism admission与后续成本/正确性门。BENCHMARK-READY与hypothesis设计空间不等于LEARNING/CONFIRM/SCALE，所有封存确认继续关闭。

## 56轻重载最终源码/config精确门复核

静态实算scripts/v7_application_benchmark.py SHA256=cfb212e4144693bf00fb8374314714e37334e261900159756959d867e576ac4b，与申请一致。run_target现在只接受预注册集合(.2,.6,.9)，没有增加新rho、改变actor、clock或目标逻辑；generator/adapter原已支持此集合，本次不是按方法收益重设分布。

逐项读取application_load_extension_manifest.json及56个held inner/outer：56唯一run ID，8个app×rho(.2/.9)×seed710201/710202单元各7策略；每条manifest与inner app/rho/seed/family/upload rule一致，固定20×10、cost_only=false。全部inner source_inputs的实际文件SHA均匹配（包括更新driver与原始应用证据）；outer对inner文件SHA全部吻合。各outer资源与收费均180CPU秒/240wall秒/1024MiB、1ordinary/0CF。所有56 outer launch、inner launch与panel_authorized仍false，未因本次审查自动打开。

**最终裁决：限定GO56。** Director结合另一独立技术审查与fresh资源/账本/锁门，仅更新这些56既定spec的launch/panel/review授权元数据，再重新封inner字节与outer输入hash及最终manifest后可依次执行；不要求重审无变化的物理实现，也不允许顺带改source/参数/marks/倍率/报告/上传规则。首阶段28保留，不再跑中载，56是完整轻/重扩展而非另加搜索或训练。

相同seed保留配对mark/phase/keyed radio构造，但rho改变release及访问物理时间，因此不能称跨load共享逐任务经历完全相同radio状态；只有每个app/load/seed内七策略的完整外生配置应相同。raw回收必须检查这一点、200required/完成或明确删失、reward/holding/flow、实际route/upload与成本。弱/负/tie结果全部保留，若某目标失败其收费计入56且不自动补跑，科学/计量矛盾停止相关队列定位。

预计ordinary233→289，保留150后非reserve161；CPU预留与measured分开，以实际wait4累计费用，不能把56×180上界当实耗。现有180/240/1GiB不自动扩大，失败不自动缩小任务/改horizon。应用E2比例/1ms与5ms量化和两开发world局限不变。本次GO只是冻结全light/mid/heavy开发分布的成熟基线诊断，不授GO-CONFIRM/SCALE/LEARNING、正式训练、ACTUAL部署成本或独立确认。
