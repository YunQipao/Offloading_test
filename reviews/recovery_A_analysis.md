# I0-A recovery E1 独立阶段分析

日期：2026-12-03。角色：全新 Research Analyst。只写本报告；没有运行新实验、原模拟器、服务器命令或新方法，没有修改raw/source/config。先读取registry筛选20261203T1448*的12个SUCCEEDED，逐个读取config/result及源快照，再读scientist、engineering spec及两份阶段review。没有使用A_summary.json作为证据。以下区分实测原始结果、独立数学核查及未证主张。

## 1. 输入、代码与资源真实性核查

12个run均为I0-A、seed0、data_version=none、每次1unit、一个物理执行轨迹。3环境×4策略，没有重复随机样本。全部raw_hashes列出的文件逐字节SHA256复核通过；进一步独立复核canonical manifest→code_hash、去label的canonical config→config_hash、registry identity，以及result中的config_sha256/input_sha256，全部一致。共同manifest hash为`87da2324d20094ac753b34942baac4878b3e92c72d03b40be70b598231e33d78`，A-only入口hash为`3f103e477ca4bab6fa72f84f3083ed3f330dec1a9be4b13421bf2e384adad2dc`。这是保存了B修正前函数的A-only源；本分析不替其B行为背书。root_source_hashes_unchanged均true。哈希说明一致性和可追溯性，不独立证明当时系统状态或防恶意篡改。

12次原实验合计CPU=0.834897秒、wall=1.3031300315633416秒、最大RSS=20,496,384字节。每次限制为1逻辑CPU、30CPU秒、45wall秒、256MiB、GPU0；源码runner Linux affinity锁到预检可用第一核，RLIMIT_CPU/AS/FSIZE及wait4/rusage计费。入口仅stdlib、单进程；不见扩展线程/子进程。preflight可用128核并不表示给本实验128核。共同上传为速率1、单资源整对象非抢占；CPU0本地、CPU1/2边缘各单worker，背景分别占用[0,a_j)。所有策略相同容量和背景，控制成本显式为0。

按run_id去重后的当前registry为23次记录、46units；此前34units加这12units恰为46，不把多条STARTED重复计费。状态18 SUCCEEDED、2 FAILED、2 TIMEOUT、1 PREPARATION_FAILED，没有未终结STARTED。测得CPU合计2.371966秒；旧preparation按批准的541×128=69,248 CPU秒容量包络计费，覆盖其中已测0.056230秒，不能再加一次。加STATE原有local分析0.014512秒，当前重算总计69,250.330248秒=19.2362028467 core-hours；没有未协调unknown CPU项。该包络是保守计费而非实际CPU测量；其有效性依赖原批准条件，本分析没有独立观察旧远端过程。

本次独立解析枚举/全12轨迹与哈希计算的一个分析进程测得0.003181秒，另一次全局账目解析测得0.001242秒，合计可明确量到的本地analysis CPU=0.004423秒（0.0000012286 core-hours），实验unit增加0；Director应另记入local分析账，不混入原12次CPU。其余只读文件打印工具开销未逐进程计时，不能称已完整计量；若要求全部工具CPU闭合，应保留这一限制并由Director按现行分析计费规则处理，不能虚构精确数。

## 2. 每策略轨迹、目标与容量守恒

目标为字典序(超deadline任务数, Σ完成时刻)，不是单独最小ΣC。deadline等号算按时。表内C依任务a/b/c，N0仅a/b；routes为0本地、1/2边缘，order为上传任务ID。

|run后缀|环境/策略|routes；order|C|目标|
|---|---|---|---|---|
|144833-e181c14f|D1 arrival_greedy|111；cab|6,10,3|(1,19)|
|144833-867264f8|D1 batch_exact|112；bca|7,5,5|(0,17)|
|144834-755d8562|D1 calendar_route|012；bc|9,5,5|(1,19)|
|144834-10c2b2dd|D1 scalar_history|112；abc|5,9,8|(1,22)|
|144834-1c3d5700|D2 arrival_greedy|201；ca|7,8,4|(0,19)|
|144835-3f6ae24e|D2 batch_exact|201；ac|5,8,5|(0,18)|
|144835-a754b516|D2 calendar_route|201；ac|5,8,5|(0,18)|
|144835-a8de754b|D2 scalar_history|211；abc|5,6,9|(0,20)|
|144836-d896e16d|N0 arrival_greedy|12；ab|3,4|(0,7)|
|144836-fa9a8a97|N0 batch_exact|12；ab|3,4|(0,7)|
|144836-01c7e97c|N0 calendar_route|12；ab|3,4|(0,7)|
|144837-93d47752|N0 scalar_history|12；ab|3,4|(0,7)|

逐一核对：CPU事件finish−start=service且start≥arrival，工作总量为D1/D2各7、N0为4；每资源的背景服务+新增任务服务+idle=H；uplink busy+idle=H，所有上传区间串行，duration=bytes。没有本地任务漏计或背景服务被当免费。D1 exact新增CPU服务(0,5,2)、背景(8,0,3)、idle(0,3,3)、H8；D2 exact新增(1,2,4)、背景(7,2,0)、idle(0,4,4)、H8。本地b在D2只能[7,8)执行，C_b=8符合deadline8；D1本地a为[8,9)，所以calendar_route确有一次miss。多个local任务按ID顺序累计，不是各自从同一background重新开始。

N0的H=20由尚未结束的本地背景决定，而所有新增任务4时已完成；(0,18,18)idle不是新增任务持续20tick的执行时延。不能拿这个horizon直接解释应用完工利用率。控制字节0是抽象假设，未代表实际控制免费。主机planner CPU和模拟CPU服务量为不同单位，均应分报。

## 3. 独立最优性证书：D1和D2

没有import原代码，也没有调用a_cost/a_execute；只用独立数学枚举当前冻结动作空间。对每个local集合L，local按ID累加C_i=a_0+Σ前序local c；对每个remote上传排列π，A_πk=Σ前k b。每个边缘依π子序计算C_i=max(A_i,该边缘上一完成或a_j)+c_i。对remote路由二选一的每个组合计算字典序目标。n=3完整候选数Σ_k binom(3,k)2^k k!=79，n=2为13，与原计数相符。这是有限解析证明核查，不是新增workload评测，也不是扩大行动集的oracle。

**D1全remote**：各上传序在8种边缘路由上的最小目标为abc(1,22)、acb(1,22)、bac(0,19)、bca(0,17)、cab(1,19)、cba(0,17)。凡有local任务，其完成至少9，三个deadline最大8，必有miss，不能胜已有0miss解。故全空间最优恰为(0,17)。bca、routes112达到：b上传[0,1)→CPU1[1,5)；c上传[1,2)→CPU2[3,5)；a上传[2,6)→CPU1[6,7)。完成(7,5,5)。cba另有routes121亦达(0,17)，但route tuple112更小，故原batch_exact最终tie-break正确。

**D2全remote**：六序最小目标abc(0,20)、acb(0,18)、bac(1,23)、bca(1,24)、cab(0,19)、cba(1,22)。local集合a,b,c,ab,ac,bc,abc的各自最优目标依次(1,22)、(0,18)、(0,20)、(2,27)、(2,29)、(1,23)、(3,37)。所以全空间最优为(0,18)。原选routes201、上传ac：a[0,1)→CPU2[1,5)；c[1,3)→CPU1[3,5)；本地b[7,8)，即C=(5,8,5)。全remote也有(0,18)，但local b使routes201比211字典序更小，正确。exact并未必须付出比calendar_route更多网络资源：两者都只上传3字节；贪心也同为3字节但顺序ca导致a7、c4，ΣC多1。

N0最早第一任务完成3；第二个上传最早2、处理2，所以第二完成至少4；不同边缘达到3+4=7，与全部四方法相符。全序列、local子集证书给出全空间最优，而不只是复述发现某个可行计划。

## 4. 同信息公平性与简单方法限制

四策略都读同一个已提交batch、CPU需求、deadline和背景；不读未知未来，没有异步ACK/接收真值状态可偷看。exact是同信息当前batch参考，并非可部署未知未来最优。calendar_route只枚举路由、固定deadline/ID上传序，故D1输exact主要是其上传动作受限，不能包装为胜过同动作最优算法。scalar_history刻意压缩为即时CPU债务且固定ID上传；可作标量挑战，不能当RJSQ/普通reservation原论文复现。当前实现没有测试scientist最强版本的“同信息两步滚动/EDF插入”对手；arrival_greedy是单步个体(miss,done)优先，缺少对后续任务影响的评分。exact赢它支持单步局部选择不足，不等于证明新复杂区间控制必要。

arrival_greedy额外限制：只有min(remaining)可走local。这在一般实例确实收窄贪心候选，spec已披露；不能称四者完全相同的算法行动搜索。理由是避免贪心先承诺高ID本地、执行又按低ID先行导致预测/执行冲突。但这不是唯一可能的简单实现，后续强基线可保留local ID语义并做有限lookahead/插入评估，需作者冻结而非Reviewer自行改方法自批。

对本次三点，该限制不解释exact优势。D1初步被排除的local b/c完成12/10，比已选c远端3差；下一步被排除local b12，比a远端6差。D2初步被排除local b/c完成8/9，比c远端4差；接着local b8比a远端7差，最后b合法local8。N0被排除第二任务local22亦不竞争。即使当步额外放开这些local候选，也不会改变这几步获胜者；但这只是本三点的限制不生效证明，不能外推全部实例。

## 5. 六字段阶段意见

1. **覆盖主张**：确定、已知有限batch中，单步个体贪心/标量史账可能错过上传和CPU重叠的全局收益。D1由(1,19)改善到(0,17)，D2由(0,19)改善到(0,18)，最优性独立成立。阴性对照全同。满足继续低成本机制探索的结构信号。
2. **剩余空间**：D2现成calendar_route已取得全部值，N0所有简单方法足够；D1尚不能排除简单两步lookahead、有限滚动联合枚举、Johnson类启发或常规预约取得全部价值。应记录这个有限族的等价/不足边界，不否定全部rev1，更不否定卸载方向。
3. **技术/模型缺陷与限制**：未发现阻断本12结果的资源守恒或最优性错误。主要限制是非抢占整对象、固定FCFS/local-ID、零控制代价、准确已知工作/背景、仅三个人工点、无异步ACK/ready/区间不确定性；原science的EDF、分块、延后等动作已明确收窄。不能由这些结果断言区间承诺必要、真实出现频率、估计稳健性、部署收益或新算法原创。
4. **解决证据**：先要求作者澄清候选当前究竟主张“确定batch联合排序的增量算法”，还是“异步确认下区间承诺”。前者需正面核对已知联合通信计算调度及tandem scheduling，尤其Cang2024等直接MEC联合先例；后者需保持sender/receiver分离、同可见历史同动作，实际引入非退化反馈/到达不确定性。不能把已有联合调度说成首次。本轮对最近工作只审阅提供的literature/scientist/reviewer对照，并未独立阅读全文，所以不提供原创性证书。
5. **最廉价下一验证**：先零实验成本冻结一个真正同信息且不被local提交顺序人为限制的简单两步/滚动calendar对手及目标；用D1解析检查它是否已能达到(0,17)，不按结果再改变方法。若已全解决本族，保留有限边界并停止在该确定族增加复杂度。若要继续rev1，在新预注册E2内只改一个候选特定因素：例如同上传/CPU比例下反馈年龄从0到非零，设置两种对sender历史不可区分的接收/CPU状态；明确正控制成本、CPU误差范围与简单同信息预测对手，并含零延迟/无竞争负控。先验证动作/信息可实现，再做很小的邻接参数点，不先大扫找胜点。该建议不是我替作者改好方法或新launch许可。
6. **当前阶段决定**：**GO-EXPLORE，允许作者提出有界E2/补齐简单挑战；暂不GO-RESEARCH。** 理由是独立证实了严格且可解释的E1差，足够早期探索；未晋级原因是当前差仍可完全来自成熟联合排序、最致命简单lookahead尚未检验、异步ACK区间核心尚未被测试及最近工作差异未完成，不是要求Gate1先提交Gate3全套证据。若简单方法解决三点，只关闭“本确定族需要复杂控制”的主张。GO-RESEARCH须在实际候选机制及近邻逐维差异上给出新增证据后再独立判断。
