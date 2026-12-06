# Reviewer A：V7 restricted-class reference 执行前价值审查

2026-12-06；独立静态审查。只写本报告，未导入/执行模型、实验或训练，未读取任何 sealed/reserved_confirmation。原生子上下文独立，不宣称操作系统身份隔离。

## 原始证据与覆盖结论

按顺序读 AGENTS.md；simulator/v7_exact_reference.py、configs/v7/exact_anchor.json、simulator/v6_workload.py 的 fixture 实际构造；MODEL_V7.md、WORKLOAD_CALIBRATION.md、V7_LITERATURE.md；最后读 research/v7/oracle_initial.md。另读 TRAINING_BUDGET_V7.json 与成本运行器源码核对资源/授权边界。文献只使用既有报告记录的访问级别，本轮未另行全文核验；不据此出原创性证明。

**当前阶段决定：CONDITIONAL GO-EXPLORE，仅支持先 branch0 的 1 ordinary + 1 CF 成本/可执行性探针，之后以实测成本及独立正确性审查决定是否完成总计162分支。** 这是有价值且预算可承受的必要小参考，不应因其尚非完整论文或完整 M1 最优而否决。此决定不开放执行 hold，不授予 MODEL/BENCHMARK/LEARNING-READY，也不允许算法搜索或正式训练。

覆盖主张：枚举27种不可逆目的地向量×6种固定上传优先级，共162个确定策略，在共同公开确定世界及共同5ms控制成本下比较最终全任务流时间。只有全部162个记录均完整且物理/配置哈希一致时，才有该受限类内最优值。已完成部分的最佳策略只是可行上界，optimistic_lower_bound 是另一放松下界，两者不能混称完整 M1 oracle。

## 实际参数与参考价值

fixture 是三个用户各一个任务，释放0/10/20ms，工作4/5/6参考ms，输入/结果各1000字节；两个 edge 的 speed=1、Q=3/4ms、P=20ms、phase=0、host=1；各用户 local speed=0.5。网络上下行及 fabric 速率1000字节/ms，传播与反馈各1ms；决策间隔10ms、物理步长1ms、固定4+1ms控制、报告周期10ms/CPU0.1ms、200ms截断。它不是校准后的手机/容器/5G实测负载。

策略等到全部描述符送达后一次绑定，固定优先级只在公开已ACK且未完成输入中选首个，允许必要暂停且保留上传前缀。这保留真实协议与 FCFS/cap 影响，能发现跨目的地/上传顺序的实现错误，提供随后小型 E1 动作价值比较的共同标尺。已知确定工作/释放/相位是明确公开的参考子模型；该公开条件不支持将同一最佳决策称为随机延迟反馈环境的同信息最优。

## 技术/模型弱点与所需证据

1. 162完整也只穷举一个人为策略类：不含不同绑定时机、逐到达绑定、自适应上传排序或有输入可传时主动暂停。等待全部任务会人为增加先到任务流时间，因而不能据类内最优的绝对值评价完整 M1 的头部空间。这个限制应保留在每个结果摘要中。
2. branch0 为全local、优先级(0,1,2)。它验证运行管道、奖励积分与全local路径，不会触发远端上传排序/暂停恢复，也不能代表162分支的最慢成本或证明联合动作有价值。完成探针后仍需独立检查远端分支与同相位控制事件、ACK、固定优先级跳过未就绪项及保留前缀的轨迹；有必要时另计一个远端成本探针，不可免费暗跑。
3. reward identity 是同一实现内部恒等检查，完整枚举仍共享 V6Stepper/内核，不是独立物理正确性证明。至少用手算可核验的小轨迹、已审查协议不变量和 lower-bound <= 可行完整值交叉检查；截断/失败保留，禁止只平均完成任务。
4. 此 fixture 每用户仅一任务且三任务错时释放，上传排序可能很少发生实质竞争。不同优先级相等应报告为该 fixture 不能区分上传价值，而不是将重复策略当162个独立样本。需要记录实际同时eligible数、有效上传切换/暂停/恢复及不同优先级结果，才能解释动作价值。
5. 代码自身不核验外部预算/资源并不构成授权：run_one 仅检查 launch_authorized，源码所列 cost_limits 不会自行强制执行。正式释放前必须由独立审过的单分支运行器对 ordinary 与 CF 原子预收费、锁/资源上限、hash、失败及wait4计量执行保护。当前 spec=false、budget hold=true，禁止直接调用绕过。
6. summarize 检查索引唯一/哈希相同/完整数，但报告还应核对索引与routes/priority一致、原始完整结果及runner receipt一致，防止把手填记录当已执行证据。没有完成结果或物理下界不一致时先判诊断失败。

## 成熟 baseline 补充要求

第一层 E1 必须同配置、同控制成本、同公开信息：ALL_LOCAL；固定上传规则下27种 location 的最优作为 location-only 对照；固定 location 下6种 priority 的对照；完整162 restricted-joint。明示固定规则/固定location如何预先选定，不能在同一个fixture上挑弱对照后宣称联合增益。比较固定location与固定order只能识别该策略类内因子，不提供全 M1 分解证明。

下一层 benchmark 再补逐到达的 FCFS/FIFO、短输入优先或公开预计服务时间排序、队列/公开cap估计的最早预计完成时间路由、简单可解释的联合贪心和成熟分离式策略；必要时使用已知确定世界的小型穷举/分支定界作更强离线参考。全部共享合法上传动作、协议及固定CPU。无需在 branch0 前复刻3–5篇完整成熟学习法，但不能在之后研究/晋级时跳过这些低成本强挑战者。文献指出 broad history+prediction+offloading 及 hybrid 模板已有成熟工作；本参考不提供创新背书。

## 最便宜验证与预算

读到的账本为1 ordinary 已用、0 CF，ordinary总600、confirmation reserve150，因此非reserve尚449。branch0收费后 ordinary=2、CF=1。若成功后继续其余161个且不重复branch0，总新增162，最终ordinary=163、CF=162，非reserve还287；不会侵占150 reserve。若branch0失败后修复重跑，原失败仍计数，不能声称总成本仍162。不得批量合并策略/隐藏episode；确定环境也须记录无随机seed的明确合同。

总162占非reserve初始450的36%，不是零成本，但对E1正确性和动作空间锚合理。每分支CPU30s、wall60s的目标限额对应总target CPU上界4860s=1.35h、串行wall上界2.7h；这些是配置拟议上限而非实测，runner/管理开销另计，不能用branch0外推所有路由均同成本。48CPUh中保留12CPUh，现有实测和保留费用也需继续累计。先一分支、再精确资源/时限审查，是合理便宜路径；不应直接无条件释放全部162。

## 不同失败的范围

- 探针超时/计量或资源约束失败：执行与成本可行性问题；先修复/缩小已授权验证，不能据此否定M1或研究主题。
- 物理/协议/奖励/下界矛盾：参考及相关模型正确性门关闭，停止推广相应结果；不是新机制的性能结论。
- 162未全完整：仅可行incumbent及失败记录，不可宣布类内最优。
- joint与固定order相同、排序从未有竞争：只否定此三任务已知路径上的受限动作价值/判别能力，不能否定部分可观测、重载、多任务M1。
- 成熟简单策略追平类内最好：不否定参考的正确性价值；削弱在该场景上的复杂机制必要性，后续必须证明不同的实质机会而非改名调参。
- 正向差值：仅支持此E1类内动作机会；不证明新方法优越、原创、真实发生频率、全M1最优或TMC投稿准备度。

剩余空间：独立模型正确性与运行器审查、经过成本实测的远端分支及完整枚举、同信息部分可观测小案例、代表性负载与强baseline。以上是分阶段补证要求，不能倒置成拒绝当前低成本必要参考的论文级门槛。

## 后续独立释放复审：branch0 原始证据后

本节替代前文“只先释放branch0”的阶段建议，不改写原审查历史。先看 results/v7/raw/V7_EXACT_ANCHOR_B000/target/branch_result.json、full_result.json 与 receipt.json，随后核对22个V7_PUBLIC目录target.log、当前预算以及v7_run_single.py收费/约束相关源码。仅用Python标准库读取JSON；没有导入模型或执行实验。

原始结果：branch0 COMPLETE，routes=[0,0,0]；5 environment steps、3 location actions、0 upload proposals；reward=-37、holding=111、J=37模型ms，下界7。三任务release=0/10/20、usable=45/47/49，flow=45/37/29，其均值37；共同local_ready/cpu_start=37，服务8/10/12ms，与工作4/5/6及local speed0.5一致。receipt为SUCCEEDED/exit0/no timeout，target CPU0.114547s、wall0.156586416s、RSS24039424bytes。22项API原始日志均PASS，但标明physical_simulation_calls=0，是公开接口构造案例的证据，不能代替物理pause/resume执行证明。该区别不妨碍释放此必要参考。

**决定：RELEASE，GO-EXPLORE，允许 Director 在另一独立正确性/运行安全审查通过后，按冻结源码/config和逐分支收费运行剩余index1..161，总161ordinary+161CF。无需先追加一个远端成本探针才允许整类；branch0虽不代表远端最慢成本，但每个分支30CPU秒/60wall秒硬限额、独立计费与错误即停足以限制风险。** 不因缺少论文级成熟baseline或完整M1 oracle阻止此有限枚举。此为Reviewer A科学价值释放意见，不是直接修改hold/签发运行权限。

预算原始usage=24ordinary、1CF。完成剩余161后为185ordinary、162CF，总600中仍留415，其中150确认reserve完整，非reserve还265。拟议新增target CPU最坏161×30=4830s；即使另加每分支130s保留额度作保守上界，20930s也低于非reserve CPU129600s，现有 measured约15s及240s未计量tail保留应另计。branch0实测仅证实极小运行成本，不能声称其线性外推为远端成本保证。失败、超时和重跑都不得隐去收费；不得把161分支隐藏为一个episode。index0已完成不能重复消费来重置证据。

**强制解释约束：所有用来估计该参考“动作价值”的对照必须共同等待全部三描述符送达，在相同首次调用一次绑定，固定CPU/5ms付费、同信息、同网络/报告/缓冲及截断规则。** 将即时all-local或逐到达绑定同wait-all joint混比，会混入绑定时机效应；可以另报这些更强成熟可行策略，但必须明确额外动作自由，不可拿差值当上传权限的因果效应。固定order的27location对照可直接来自枚举子集，无需额外目标运行；固定location的6order也如此。相同结果不是独立统计重复。

完成后只许称“已知确定三任务路径、等待all-batch、静态location+priority受限类内精确参考”。完整162且全部完整、hash可比才有类内最优；未完成只有incumbent。不得推广为未来自知随机世界、延迟反馈同信息最优、完整M1最优、真实部署频率或原创性。即便上传次序没有收益，本参考仍有正确性和该fixture判别能力诊断价值；不启动改参救场。遇协议/奖励/下界矛盾立即停余下队列并交独立审查，保留所有失败。本轮不授予MODEL/BENCHMARK/LEARNING-READY、不放行学习或扩展场景。
