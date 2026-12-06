# V7 Reviewer B：exact reference 静态可靠性审查

2026-12-06。独立 native reviewer；只读源码/配置后读作者分析，未导入、编译、运行模型，未读任何 sealed/reserved_confirmation，未改被审源文件或 raw。不是执行证明或完整 TMC 创新评判。

## 已读证据及范围

先读 AGENTS.md；simulator/v7_exact_reference.py、configs/v7/exact_anchor.json；其 v6_env.py、v6_workload.py 依赖；v5_kernel.py 的初始化、消息交付、boundary、CPU/network 服务、公开 observation、validate/prepare/commit/invoke 相关实现，v5_workload.py 的 buffer 声明；再读 research/v7/oracle_initial.md。另读 TRAINING_BUDGET_V7.json，只核对规则/hold，不把动态用量快照作为最终账本。没有运行输出可供本次审查。

## 单次 branch 0 成本/正确性探针

**阶段决定：CONDITIONAL-ADMIT，仅一次 branch0；实际 launch 仍 HOLD，须 Root 完成精确代码/输入/资源门。** 这不是 MODEL/BENCHMARK/LEARNING-READY，也不授权其他161分支。

覆盖 claim：index0 由源码静态确定 routes=(0,0,0)、priority=(0,1,2)。它等所有描述符到达后统一绑定，所有任务本地运行。可用最低成本验证 callable driver、固定4+1ms控制、完整 holding/reward、原始输出和计费管道。它不测试 remote upload priority、暂停恢复或网络调度正确性。

剩余空间：探针完成后 fresh raw 审查；remote 路径须另行挑选并授权最小判别分支，不能把 all-local 成功当作 M1 upload 证书。

技术/模型缺陷：配置声明30 CPU秒/60 wall秒，而本次任务上限是90/120；采用更严30/60即可，没有扩限必要。源程序仅靠 launch_authorized 布尔并自填计费字段，没有资源约束、累计账本、独占锁或失败收费能力，必须由外层已审 wrapper 保证。审批前冻结全部实际依赖代码和 exact_anchor 输入，不只 v7 文件。Root 已告知正在补输入 hash、固定 argv 和更严限额；本审查不把未读的拟修复视为已完成。

解决证据：单核亲和/等价约束、1GiB内存上限、30CPU/60wall超时、线程限制、新鲜资源预检/锁、原子预扣1 ordinary+1 CF、wait4/子进程计时、峰值RSS/磁盘/退出状态、失败与超时原样保留。不得直接修改 launch_authorized 后裸执行。

最便宜验证：仅 branch0 一次，0 training starts/configs；实际 environment steps、控制次数、位置头、ticks 独立记录，不把 steps 记成训练或伪装零。失败也收费且不得静默重跑。

## 162分支策略类与可比性

27=3^3位置向量，6=3!固定上传优先级；index//6、index%6是一一映射，162个**参数化成员**成立。不同优先级在全本地等路由中行为相同，重复行为不损害穷举参数类正确性，但不可称162个互异行为。

类内所有成员同物理 fixture、jobs、CPU FCFS、buffer、固定控制延迟、信息和时间网格，只有静态 route/rank 不同；足以构成匹配的小锚点。首次统一绑定、eligible中最高rank、无主动等待/自适应次序、无不同绑定时刻、无CPU控制均是类限制。继承 buffer 远大于本fixture最多3000bytes预约，正常此fixture不应因容量拒绝三次绑定。报告必须检查 proposed/prepared/committed 一致，不能将 silent repair 自动视为合法策略输出。

**当前不批准正式完整穷举结论。** summarize 的109–118行只核对 schema、重复index、config/spec hash，且信任 complete 布尔。它不核对 status==COMPLETE、routes/priority与index相符、完整 mean_flow=holding/3、full_result/branch_result关联、源代码/输入lineage及实际已收费终态。相同config/spec但不同policy代码的记录可以混合并得到 EXHAUSTIVE_RESTRICTED_CLASS。正式证书应关联冻结manifest及append-only run记录，逐项核验这些一致性；这是 author/Root 修复项，reviewer不修改后自批。此问题不阻断仅生成待审原始证据的branch0探针。

## causal=offline 的严格范围

在这个完全公开、确定、固定时钟的有限静态类中，没有私有随机未来；离线预选一个成员也可作为预先固定的因果策略运行，所以类内两个最小值可相等。v7_known_jobs公开实际work的同值是**改变信息契约**，只适用于已声明的确定锚点，不能移植到一般随机 delayed-feedback 环境。FixedJointPolicy实际不读取这些已知未来；公开它们也不使此类变成完整M1因果策略类。汇总的true字段只能伴随该严格限定，不能用于主benchmark oracle或一般因果最优性声明。

## 物理 lower bound

静态推导有效，限当前非拆分、非流式、不可复用的store-and-forward anchor。对每job，local下界W/s_local；remote下界 input/uplink + W/s_edge + result/downlink。每项是严格串行的必要服务，删除fabric传输、传播、控制、排队、报告和quota只会乐观。host=1、constant rates且无额外uplink_series，公式采用的速率在该fixture有效；不是quota均值替代瞬时服务。逐job取最小再平均仍是mean-flow下界，不需再加release，因为目标是flow。由4/5/6 work、1000bytes、1000bytes/ms得到逐job6/7/8ms，均值7ms（手算，非实验）。此松下界不代表可实现因果策略，也不证明162类紧致。若将来改成variable rate/host>1/streaming，须重审，不能泛化调用当前函数。

## Reward、censoring与计数

v6 advance在每1ms累加所有released且未usable任务的holding，reward=-增量/N；固定N=3，完整终态mean_flow=holding/3，usable而非CPU完成是终点，所有控制/等待/报告干扰均计入。episode_result在arrival window关闭后核对sum(flow)=holding；未完成时mean_flow=None，restricted holding/N是截尾年龄下界。run_one只对COMPLETE校验累计reward身份，且未保存累计reward rational；建议所有终态都校验 -sum(reward)*N==holding，并输出该精确值，censored保留unfinished与status，不入完整最优成员。这里censored数学处理没有发现错误，缺的是导出与完整校验。

每分支按任务指示保守双计1 ordinary+1 CF，162分支若另行获准总162+162；零训练启动/配置不等于零environment steps。程序中的charged字段只是声明，不能代替外层原子预扣；sum读取已有记录不启动新物理episode，可作只读管理工作，但实际CPU不能伪称零。一次probe不能自动授权最大总量。当前完整策略类枚举属于REVISE，单branch最低成本探针在上述运行门满足后可进行。

## 单次 generic wrapper 补审（Root 后续请求）

追加静态阅读 scripts/v7_run_single.py 当前稿。其固定operation到模块argv、核验anchor输入hash、全代码manifest、Linux单核affinity、RLIMIT_AS=1GiB、RLIMIT_CPU=30和wall60（anchor）/10和30（API）、线程环境、锁、双预扣、失败终态、wait4、RSS均支持低成本单probe设计；无需完整平台或新颖性作为probe前提。已审目标不生成子进程，故这里wait4直接target可覆盖目标CPU；不泛化承诺未审的子进程工作负载。

发现一个应先修的具体账本缺陷：预扣cpu_reserved_seconds加130，终态只减120，每次无故残留10；必须释放本次同一个130预留，保留此前原有预留，不可人工清零历史。另wrapper不汇总target实际environment_steps/physical_ticks到durable receipt/ledger；应读取并记录准确值，eval transitions单列也可以，但不能把training_steps=0解释成无环境交互。一次branch0无需以此扩成完整训练门。该两点是作者修复项，本reviewer未修改wrapper。

Root 通知源实现已补 reward_integral 和 summarize 校验；未以通知替代逐行复核，也未撤销初稿缺陷历史。初步单branch0许可不依赖正式162最优证书；待Root修上述wrapper收费与step记录后，可冻结单branch0精确manifest并由Director决定launch，不能将本报告当任意run approval。

## 修复复核与限定执行许可（最新结论）

Root 请求后再次静态读取当前 v7_run_single.py、v7_exact_reference.py，并读 scripts/v7_public_audit.py、v7_public_api.py header/import/契约字段、v7_run_cost_probe.py 的共享 atomic/append/sha helpers、public_cases 的22个case ID。未运行任何代码。先前历史段落保留，以下为当前判断。

**GO：允许下一步由Director冻结并授权 branch0 一次，以及22个API case各一次；仅成本/正确性探针，不是READY，不自动扩到162分支。** exact branch每次1ordinary+1CF、1核1GiB30CPU/60wall；API每case1ordinary+0CF、1核1GiB10CPU/30wall。完整限定集合最多23ordinary+1CF，失败照收、同run不得静默重试。实际执行仍须每run已存在且与当前manifest/inputhash吻合的精确config、run_approval、hold和新鲜资源检查；本次读取时configs/v7/V7_EXACT_ANCHOR_B000.json尚不存在，不能凭本报告裸启动。

费用预留澄清：Root 说明原净留10是刻意保守runner tail，而非实测；初稿将其单称账本缺陷不够精确。当前代码显式释放130、另加10，逐run runner_tail_reservations和receipt.note明确UNMEASURED_UPPER_BOUND_NOT_ACTUAL，保留历史预留且计入剩余预算，已消除混淆；并未冒充测量结果。原有10不能无凭据清掉。

当前branch所有终态核验reward identity，保存精确rational reward；censored mean仍null。summarize已补index到route/rank、complete/status、reward/holding、完整mean和删失null、单一v7 source hash验证。这些修复可接受。完整穷尽证书仍须外层全依赖manifest/raw/charge lineage关联；只hash v7文件不足单独认证全依赖一致，本轮不要求其先成为完整平台才准探针。

当前branch记录environment_steps/location_actions/upload_proposals/no_action_advances，wrapper将成功branch聚合到evaluation_*；training_steps=0符合非训练评估，评估推进不需要伪装成training。两个计数解释须保留：location_actions是提出的位置头数，未必已commit；no_action_advances按controller_invocations==0计算，准确含义是“无控制调用的advance”，不覆盖“调用了policy但action为空”的情况。不能把它报告为所有空动作数。full_result decisions保留提案与实际commit证据，branch0成本探针不因此阻断。失败/超时没有完整interaction_counts时须标为未观测/不完整，不填假0；既有STARTED/target日志和保留预留需要人工审查，禁止无声继续。

public_audit每次只匹配一个case；仅纯数据build_view/validate_action，不调用物理Kernel，不训练不克隆；检验expected字段白名单、逐项assert覆盖、拒绝/接受、输入/视图/动作不被突变、非法额外expectation失败，CLI异常返回非零。22case应逐case受wrapper约束和收费，不能把一次调用批跑全部。该判断依赖另位独立reviewer对API/fixtures语义的已完成审查；本报告不代替该审查。API执行PASS只证对应纯数据断言，不证明物理mask/late-validation/上传系统正确。

资源与流程：当前源码范围无target子进程，单核affinity/AS/CPU/wall限制与wait4、新鲜mem/disk/load预检、串行锁、不可覆盖输出/registry、fsync登记、先扣再fork、失败也终结计费足以支持这一有界scope。代码使用assert门，正式命令必须是普通Python模式（不得-O/PYTHONOPTIMIZE禁用assert）；Director封命令/环境时应保证。后续环境或目标发生变化需要重审，不能借此许可调用未审generic任务。

## Raw-first 23任务复核与剩余161分支准入

2026-12-06后续请求：先读22个V7_PUBLIC_*/target.log及receipt、branch0/target/branch_result.json和receipt，再用仅JSON/hash的管理脚本交叉检查full_result、physical_config、当前源manifest与输入；没有导入或执行simulator/实验。第一次管理命令的`python`不可用，随后用python3完成同一纯JSON读取；不是目标失败/重跑。

22个literal target日志均是PASS，case ID集合精确等于tests/v7_public_cases.json的22个ID，无漏项；22个receipt均SUCCEEDED/exit0。receipt全使用source_sha256=4ff18be4421f39880c6a4bac496cdb638fb8e5b3697060e74374b784e24fbf6e，API输入文件逐项byte hash吻合当前fixture。branch0的receipt source manifest每个实际代码文件均与当前本地byte hash吻合，manifest canonical hash吻合receipt source_sha256；branch0配置文件byte hash、exact_anchor输入byte hash也吻合。并非仅听取作者的成功摘要。

branch0 raw：COMPLETE，end49ms；三job的(release,usable,flow)分别(0,45,45)、(10,47,37)、(20,49,29)。sum flow=111 holding_job_ms，mean=37ms，reward_integral=-37，-reward×3=111。5个environment advances、49physical ticks、3location heads、0upload proposals。LB逐job6/7/8，mean7ms，37>=7；可行解与乐观LB一致但gap30ms不能归因到某个可改善机制。physical_config canonical hash吻合branchrecord的9eeb1f92559da2dd8b05f2b82dd57a855961788244e50f975ad1639b2a718334；v7源文件hash吻合813b486f44b5ad02025f2b0891867b22588c6a08e70203cf72feb5bb560bbb76及receipt manifest。raw实测target CPU0.114547s、wall0.156586416s、peakRSS24039424bytes，仅branch0测量，不能担保remote分支相同成本。

**限定决定：GO-E1，允许Root一次性释放其余index1..161的既定类内枚举，逐branch独立wrapper登记/扣费/原始输出/资源门；不授权改策略类或批内调参，不授予BENCHMARK-READY或方法搜索准入。** 原因：27×6穷举的定义及物理LB静态成立，最低成本管道与22个纯数据契约case有真实成功证据，现有冻结已审纯stdlib源码，完成该有限锚点本身正是检验remote成员与类内headroom的低成本证据，无需先证明完整TMC贡献。

新额度为161ordinary+161CF，连当前24ordinary/1CF后应为185ordinary/162CF（假设无其他并发新费用）；保留150ordinary confirmation不动，远低600总额。每branch仍30CPU/60wall/1核1GiB；最坏CPU上限161×30=4830s，另计runner/tail预留及实测，不能只用branch0均值18.44s来承诺总成本。逐run旧130s预留及10s尾预留均受剩余CPU规则约束；不得把reserve或未测tail写成实耗。失败/timeout立即保留证据并停下来审查，不自动补跑或替换成员；汇总不完整时只报incumbent UB。remote成员若出现proposed/late-validated差异须查明，不能据silently repaired成功宣称合法actor或完整M1最优。最终162证书须逐项核对当前冻结全依赖manifest、同physical/spec与收费终态，不能只靠summarize自报。

## 新physical pause/resume提案独立静态附审

另读work/v7_physical_audit_proposal.py和work/v7_physical_audit_config_proposal.json，仅源码，不执行。该方案将三job input改50000byte，保留原CPU/网络与固定时钟，用PublicSwitchPolicy仅读公共view，在观察到部分进度后主动pause一次并resume；TracedStepper evaluator单独逐slot记录真实prefix；断言pause两个commit间active=None、prefix恒定、resume从相同prefix继续、至少两个job被选择、全部上传并完整flow/reward identity。这比纯JSON mask case能够提供实际物理证据， scope适合作独立1ordinary+0CF正确性fixture；没有actor看私有trace的明显泄漏。

**尚不可用当前wrapper直接启动**：现generic runner只接受public_audit/exact_branch两operation，不接受physical proposal模块/argv；须Root编写确定operation和input/source hash封装后另审，不能用任意命令注入绕过。90CPU/120wall/1GiB/1核是proposal声明，目标源码本身不enforce，也未用spec逐项核对input_bytes/cap/clock等；wrapper应验证精确固定声明，seed710002一个episode，失败收费。该新fixture改变输入只为正确性，不与原path做机制收益比较。其源码末尾以assert实现科学判据，必须确保普通Python无-O/PYTHONOPTIMIZE。建议receipt写出environment_steps、ticks、location heads与失败时的已知/未知推进数；finally已保留public_records和trace，但异常无full_result时不得把缺失当零。当前静态未发现阻断其科学问题设计的缺陷；具体运行封装未审，因此不包含在上述161branch许可里。
