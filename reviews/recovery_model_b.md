# Independent Reviewer B — 有限模型与因果验证审查

日期：2026-12-03。本报告是独立审查，不参与方法设计，不自批作者修订。仅写本文件；未执行实验、测试、服务器命令或派生代理。已读当前项目AGENTS.md与work/recovery/reassessment_scientist.md。初次检查engineering目录尚未出现；以下先形成模型审查，待spec/source到齐追加精确代码结论。没有用Gate3要求否定Gate1。

## I0-A rev1（六字段）

1. **覆盖主张**：两至三项已提交任务的有限、同信息、同动作路由与发送排序可做E1精确验证。枚举当前batch已知任务并非偷看未知未来。若实现只含固定输入、确定上行、已知CPU工作量、无异步反馈，则它覆盖的是确定性batch联合调度子命题，并不覆盖完整rev1的ACK迟延、到达区间、不确定CPU承诺机制。
2. **剩余空间**：标量预约与到达时间轮廓的差异可检验；是否需要复杂区间控制仍开放。简单同信息滚动联合枚举若取得全部价值，应保留相应等价/支配边界；不能因为它强而强行淘汰有限模型问题。
3. **技术/模型缺陷**：目前未见可审查spec/source，尚不能认证动作、事件顺序与基线公平。固定batch所有未来任务不得扩写为在线未知到达；无反馈模型结果不得归因ACK区间。各方法必须有相同绑定、已发字节不可免费迁移、CPU纪律、local选项（若纳入）、上传带宽和目标破同分规则。
4. **解决证据**：冻结任务与环境、状态/观测/动作定义、CPU及链路事件顺序；记录每方法可见信息；给出逐任务到达/完成、违约数和总完成时间。独立手算应与参考一致。全枚举有限当前batch可作为相同已知信息下的精确解，但须完整列清动作空间和最优性范围。
5. **最廉价验证**：3固定环境×4methods=12最终evaluation；含一负对照和两个有辨别力点。先做下列独立手算验收，再解释效果。内部排列/路由枚举计states、CPU与wall，不算独立样本；不可隐含额外负载/seed。
6. **当前阶段决定**：**GO-EXPLORE（精确有限模型验证方向）**；源码级launch结论暂为**REVISE/待审**。这不是NO-GO，也不是完整异步rev1已实现。

## B2-B2 rev1（六字段）

1. **覆盖主张**：相同发送机会、可靠输入和CPU语义下，新字节与已声明恢复债务的联合次序可做E1。sender只能见历史ACK/loss声明/收到的ready消息，不能见损失真实实现、receiver-ready或未来ACK。receiver评分器与CPU执行可使用接收真值，但不得泄漏给发送策略。
2. **剩余空间**：标准动态criticality、重传优先、最后缺块优先与显式状态规划是否有差可廉价辨别。若实现简化为“丢失声明后已知债务的确定性排序”，只支持恢复债务排序子命题；不能否定或证实整个不确定ACK/ready错位假设。若未建多对象阶段依赖，也不能声称验证完整工作流解锁。
3. **技术/模型缺陷**：尚无spec/source。最大风险是按固定loss trace分别挑动作，将隐藏真实状态或未来损失当已知；另一风险是ACK时刻当CPU ready时刻。对声明前不可知的两个场景，同一可见历史必须采取相同动作。已声明丢失后的重传可以作为抽象代理协议明确授权动作；此结论不能直接写成某QUIC实现已有合法接口。不得更改CC发送机会、可靠最终语义或给某方法额外连接。
4. **解决证据**：显式观测函数；sender与receiver状态分离；loss位绑定同一发送机会，非对象ID；逐事件日志含send/receive/loss-declare/ACK/ready/CPU；若是随机策略优化，先验分布和belief转移固定，策略跨隐藏分支共享，而非每条trace先知最优。若只做确定性已知债务模型，必须在标题与结论直接标注范围。四方法应纳入足够强的正常恢复规则，不能只赢RR/SRPT便支持新机制。
5. **最廉价验证**：3固定环境×4methods=12最终evaluation；至少无丢包负对照、声明后债务竞争、可揭示盲目重传局限的对照。内部DP转移/解析搜索只是states与CPU，不伪作样本。对隐藏状态做独立观测等价反例审查，不通过便暂停效果解释。
6. **当前阶段决定**：**GO-EXPLORE（精确有限模型验证方向）**；源码级launch结论暂为**REVISE/待审**。缺可用QUIC接口只限制E2可部署主张，不自动否定E1抽象问题。

## 独立手算验收（正确性夹具，不是新增效果环境或参数搜索）

### I0-A：当前batch精确联合解

t=0已知A、B两任务，单上行速率1，非抢占整对象发送，输入大小A=1、B=2；两个相同独立空CPU，服务A=4、B=1；绑定不可迁移，CPU一旦ready即按既定纪律运行。无控制/ACK成本。若A先发且分配不同边缘：A到达1、完成5；B到达3、完成4；ΣC=9。若B先发且不同边缘：B完成3、A完成7；ΣC=10。若同边缘：A先发得到完成5、6，ΣC=11；B先发得到完成3、7，ΣC=10。枚举两种顺序与四种路由，最优ΣC=9；对称节点有两种等价路由。deadline A=5、B=4时，最优0违约；B先发不同边缘有A一项违约。若代码允许分块/抢占，这个完整最优结论须改为对应动作契约下核对，不能盲套。

此夹具证明事件计算与已知batch最优，不证明区间承诺必要。

### B2-B2：receiver-ready不能等于sender ACK

一个对象1块，唯一任务CPU=2。首次发送[0,1)，若成功则receiver-ready=1，任务完成3；即使ACK在t=3到sender，也不可把CPU推迟到3并算完成5。若首次丢失、t=3才声明、合法重传[3,4)成功，则receiver-ready=4、完成6；重传ACK若t=6到达，也不可把完成写成8。丢失分支在t=3前不得驱动sender动作。

两条隐藏分支在t<3给sender相同可见历史（成功分支的ACK也延至3）：策略在该区间必须采取相同动作，即使真实receiver-ready不同。以receiver真实缺块数或完成标志选动作即泄漏。这是源代码/日志核查要求；无需新增运行负载来确认。

### B2-B2：无丢包CPU服务记账

两个单块对象A、B各解锁一个独立任务；CPU分别4和1，单CPU非抢占、无既有队列；每发送占1，成功后即ready。A先发：A在1–5执行、B在5–6执行，ΣC=11。B先发：B在1–2执行、A在2–6执行，ΣC=8。若CPU纪律与对象依赖不同，应明确对应夹具不适用；不得由此把ACK策略收益与普通短作业排序收益混为一谈。

## 参数、指标与预算

无量纲E1参数是机制设计点，不是移动边缘实测分布。须在结果出现前冻结3环境及全部方法、deadline/ΣC主次目标、tie-break、负对照和解释规则。3点不足支持概率置信区间或部署频率。E1出现严格可解释差可支持存在性；无差仅约束此有限族，不是完整rev1被否。

每题12、共24是方法×固定环境的最终评价单位。剩余166含历史34已耗、不重置；本批若全部24完成则算术剩余142，失败/超时也照账。内部解析/DP/枚举应报展开states、transition、CPU、wall及峰值内存，不能既当免费计算又隐含多环境扫描。正确性手算不消耗模拟evaluation；任何实际新增策略/配置最终评分均须事先在单位内说明。资源/runner/whitelist/哈希审查由相应工程与Director单独通过，本审查不越权认证。

## 工程spec v0追加只读审查

已读work/recovery/engineering/spec.md。此时仅spec可见，未见source/config，因此以下批准模型边界而非批准代码或launch。

**I0-A：接受限定子模型进行精确验证。** 已提交有限batch、整对象非抢占上传、FCFS、本地/两边缘、已知背景占用与CPU工作构成一致的确定性E1。允许该限制，不要求Gate1先实现任意分块或完整异步区间。四方法均在相同信息下，batch_exact联合枚举的未来是当前已知batch，不是未知未来oracle。calendar_route固定上传序比batch_exact少动作，差距只能解释为受限上传次序/联合调度价值，不能解释为一个新算法超过同动作最优。scalar_history明确是有限标量挑战，并非RJSQ等原论文复现。

I0-A_N0可用工程实际fixture直接验收：两任务b=1,c=2，local背景20，两空边缘，deadline20。两任务分配不同边缘并依次上传：C_a=3,C_b=4（或对称），ΣC=7，miss=0。两任务分到同边缘会得到3、5，ΣC=8。本spec四方法均应选分边，得到ΣC=7、0miss，上传2、CPU服务总4；exact的route/order最终tie-break须遵从tuple规则。该结论来自独立手算，未执行代码。

**B2-B2：方向GO-EXPLORE，实际实现继续REVISE。** spec承认rollout评分与belief更新尚未定义、完整causal reference未实现，因而不能授权B启动，也不能将全部24单位写为就绪。隐藏fixture只给评估器、共同prior、loss绑定opportunity tick、DP不读隐藏实现、重传仅loss声明后合法、receiver能早于ACK执行CPU，这些信息/动作边界合理。固定3条realization不是来自共同prior的统计样本；DP期望最优也不保证逐fixture实现最优，spec已经正确区分。不能在结果里按实现轨迹超过DP便称参考错误，亦不能将参考名称误标“每场景oracle”。

尚须在source前冻结：同tick CPU完成、到达、ready形成、CPU选队、反馈投递、策略决策之间的完整顺序，以及app-ready反馈所载字段。该事件契约会影响阶段ready与ΣC。rollout评分与DP belief转移仍属待审算法；本Reviewer不参与补写后自批。若DP难以实现，可交Director明确缩成合法子命题重新审查，不能悄换为已知loss实现的最优。

B_N0在“同tick已完成阶段可解锁后续阶段、成功包即时可用”的明确契约下，给定发送顺序T1o1@0、T1o2@1、T2o1@2、T2o2@3：CPU依次[0,1)、[1,2)、[2,3)、[3,4)，任务完成2、4，ΣC=6。这是固定无loss轨迹上的正确性手算；不是共同p=1/4先验下因果DP应输出6的断言，也不要求所有方法取同顺序。

目前模型级结论：I0-A可GO-EXPLORE exact validation（源码/配置仍待独立审）；B2-B2可继续有限模型探索，**完整方法与reference未齐，B launch REVISE/HOLD**。没有声称任何科研效果已被证实或否定。

## 精确source/config启动审查（后续版本，取代上文“源码未齐”快照）

本次只读检查engineering/spec.md的更新正文（标题仍写v0）、recovery_e1.py全部源码、prepare_configs.py、24个JSON wrapper、config_manifest及static_audit。仅以ast.parse检查语法、json加载核24个case-policy唯一组合及文件哈希；未import实验源码、未调用任何规划/转移/执行函数、未运行测试或服务器。审查期间工程师补充receiver-ready日志，现最终已补读的source SHA256为 **3f103e477ca4bab6fa72f84f3083ed3f330dec1a9be4b13421bf2e384adad2dc**。static_audit已相应更新。24个现有配置文件均与manifest文件哈希相符；均1单位、single_process_reviewed=false、无data_files、GPU=false。Director后续将false改true必改变wrapper哈希，须重算并白名单，不能复用旧批准digest。

### I0-A exact launch — GO-EXPLORE

1. **覆盖主张**：批准该source下3固定环境×4方法、共12evaluation的确定性已提交batch精确验证。整对象、非抢占、固定local-ID顺序、remote到达顺序FCFS、已知背景与CPU；同信息。不是任意分块、迟延ACK区间、未知未来到达或完整rev1。
2. **剩余空间**：可判断标量历史、到达感知贪心、固定顺序calendar路由与完整当前batch路由/排序之间的有限族差异；calendar_route与batch_exact的差只支持上传次序/联合动作空间价值，不能称胜过同动作最优。
3. **技术/模型缺陷**：未发现阻止该12evaluation的数学/因果缺陷。a_cost与独立逐任务execute均实现max(到达,CPU可用)+服务。batch_exact遍历全部3^n路由及相应remote排列；local固定ID次序无需排列。arrival_greedy仅允许最小remaining ID走local，确保预测与执行local顺序一致，属该贪心的额外动作限制，报告需保留。没有ACK模型，不能从结果归因ACK信息。
4. **解决证据**：现源码与配置满足先前模型边界；A_N0独立手算ΣC=7、miss=0；scalar在A_D1应为routes=(1,1,2)、C=(5,9,8)、ΣC=22、miss=1，上传6、CPU服务(0,5,2)。这是直接按冻结规则手算，非模拟结果。
5. **最廉价验证**：保持12最终evaluation。planner候选计数可额外核对：n=3的scalar=9、arrival_greedy=15、calendar=27、batch_exact=79；n=2分别6、8、9、13。这里candidate是计算次数，不是额外环境评价或独立样本。
6. **决定**：**GO-EXPLORE / exact launch GO（模型、source与科学配置层面）**。限定上述source hash及payload；Director还须完成当前资源preflight、staging后source hash、wrapper attestation/哈希白名单与队列记账，不由本报告替代。

### B2-B2 exact launch — GO-EXPLORE（严格缩小的子命题）

1. **覆盖主张**：批准3固定环境×4方法、12evaluation，仅覆盖“四singleton对象、两阶段任务、固定stage-ID CPU、work-conserving发送、声明后可选择重传、重传必成功、两等权隐藏loss情景（N0单情景）”下的因果belief排序子问题。结果可辨正常恢复规则与有限信息规划是否在这个小族不同；**不能辨多块last-block价值、一般QUIC恢复接口、完整rev1或部署频率**。
2. **剩余空间**：loss信息迟延、CPU执行先于sender ACK、app反馈迟延均真实存在于有限代理；允许精确因果参考，不要求Gate1先扩大为一般随机信道。last_block_first在singleton下等于重传优先+ID，不能把该名称包装成已验证“缺最后一块”的独立机制。
3. **技术/模型缺陷**：未发现阻止这12evaluation的futurestate泄漏。b_observation仅tick/transport/public-app；b_choose收到剔除receiver等private字段的tuple；public_model剔除了realized_scenario。参考初始每scenario一份独立物理状态，之后按已采取动作与可见反馈重建，而非读取真实receiver。solve对每belief共同选action，successor按观测分组；等权先验且情景内转移确定，分组后等权平均/组大小权重就是正确条件后验。memo包含scenario-private predicted state可保留不同历史的belief，不是泄漏。已实现事件顺序为：规范化tick状态→可见信息选动作→即时收包→若CPU空闲按ready最小stage ID启动→时间+1→CPU完工→transport/app反馈投递。模型与execute一致。
4. **解决证据**：独立核对reward仅在奇数stage完成时加当时tick，故累计正是ΣC；public terminal延迟2tick不会重复加成本；stage依赖检查前驱已完成且自身包真收齐。仅declared-lost/unsent可发，重传成功，12tick后无新发送；发送机会按tick绑定，两种scenario共享同一动作直到观测分叉。给定共同动作，后验按真实观察过滤，实际hidden realization只出现在物理advance调用；policy/planner不接触该字段。cap150000与24tick超限保留PARTIAL，不许无登记重试。
5. **最廉价验证**：保持12evaluation；B_N0可独立预言：criticality_recovery、last_block_first按包0,1,2,3得到任务C=(2,4)、ΣC=6；causal_reference亦应ΣC=6（先验只有无loss，最早首任务完成≥2、全部四单位CPU最早结束≥4，给出下界6并可达到）。causal_one_step因app反馈迟延会按0,2,1,3发，C=(3,4)、ΣC=7。故N0不应强行要求四法相等。prior_expected_sum_completion必须与realized_sum分开；D1/D2参考只保先验期望最优，不保所选loss轨迹逐条最优。planner states/transitions报计算，不能当样本或额外免费环境扫描。
6. **决定**：**GO-EXPLORE / exact launch GO（模型、source与科学配置层面）**，同上exact source hash和当前payload。此前因方法/reference未齐的HOLD已被此轮只读源码审查解除；资源与Director精确runner/哈希门仍另行通过。实际完成/失败结果都计单位，不能将异常解释成科学假设被否。

### 仍须保留的限制与非阻断事项

- 参考与执行共享b_advance，不能把“共享代码一致”冒充独立实现复核；本报告提供的是独立事件公式、belief递推核查和N0手算。运行后的严格效果差仍需逐事件独立复核。
- B的两场景先验只允许局部模型期望解。已选realization并非随机抽样，3个fixture不能提供概率置信区间或期望收益估计。
- 150k是state上限，不保证30CPU秒/256MiB内完成；若资源上限触发，记PARTIAL和实耗，不扩预算/偷偷简化reference。这类运行结果意味着计算可行性待定，不是机制NO-GO。
- 当前程序主入口的evidence_level用“dimensionless deterministic E1”概称；B应在研究报告中明确其“隐藏场景prior规划+固定realization评分”的双重性质，避免误称一般确定性无不确定模型。
- 总预算口径仍为历史34已记、剩余166；本批上限24，完成/失败均计，内部states与CPU实报；不得重置预算或添加新seed。

## B物理正时长纠正审查——撤回上述B exact launch GO

Director指出的时序问题成立。我先前接受了spec的instant-receipt限制，却未充分区分“单位tick发送容量”与“非零包传输时长”，上一节对B的启动批准过宽，应撤回。没有任何E1运行，此修正不改写实验结果。A采用bytes耗费实际上传时间，其独立批准不受此问题影响。

1. **覆盖主张**：现B source的b_advance在t设置rx并允许CPU同t启动；它严格实现的是每tick一个可瞬时交付的容量脉冲，加两tick反馈。作为纯离散抽象可自洽，但不是发送[t,t+1)的正传输时长模型。以前的B_N0 ΣC=6/7只属于该瞬时抽象。
2. **剩余空间**：非零serialization与异步ACK下的上传/CPU重叠仍可在相同4singleton有限模型中验证，无需把问题扩大成完整rev1。pulse模型最多支持“瞬时服务机会与迟延反馈下优先排序”的子命题，不能据此解释持续上传、尚未交付字节和CPU解锁耦合；不建议为保已有批准而转移研究目标。
3. **技术/模型缺陷**：若一次发送被解释为占用一tick链路资源，则在t即可收齐并执行CPU，相当于在上传完成前使用输入。问题不在belief信息泄漏；隐藏状态与策略观测隔离原静态结论仍有效。它是物理事件映射缺陷，不能靠把instant写进spec就取得原卸载模型的证据效力。
4. **解决证据**：应先冻结并实现正时长契约：t选择发送，服务区间[t,t+1)，成功输入最早t+1可收齐和ready；CPU不能在t依赖该包执行。ACK/loss仍t+2可合法理解为交付后额外1tick反馈；应用反馈仍从实际start/finish起延迟2。同边界的完工/交付/ready/CPU选择/反馈/发送决策顺序须唯一确定；所有方法、belief transition与物理执行使用同一时序。修后source/spec/hash应重新独立静态核查，不能只改日志。
5. **最廉价验证**：无需增加环境或seed，沿用3×4；先手算B_N0正时长应为：criticality_recovery和last_block_first发包0,1,2,3，CPU[1,2)、[2,3)、[3,4)、[4,5)，任务C=(3,5)、ΣC=8。无loss单情景reference亦应ΣC=8：首任务完成不早于3，最终任务不早于5，且该顺序达到下界。若one-step评分与app反馈规则不变，发包0,2,1,3，CPU stage0[1,2)、stage2[2,3)、stage1[3,4)、stage3[4,5)，C=(4,5)、ΣC=9。旧6/7不得用于正时长新版本验收。以上为手算条件期望，不是运行结果；修后须按最终确切事件契约再复核。
6. **当前阶段决定**：**B：GO-EXPLORE方向保持；exact launch改为REVISE/HOLD，等待正传输时长源码/spec重审。A：原12evaluation exact launch GO保持（另受Director资源/白名单门约束）。** 这是可修复正确性缺陷，不是科学假设NO-GO；未发生运行，不增加已耗evaluation单位。仅追加本报告，未改方法、配置或raw。

## 正时长修正版B精确重审——恢复有限子模型launch GO

已重新逐源读取更新b_advance及其全部B调用链，并读spec正时长契约/手算段；只以AST作旧新函数比较，无实验源码import、无规划/转移调用、无测试运行。当前source SHA256 **22ea4209c095b857372acc21c05f3d8d745d52893fb7673236fd4035f5110a52**；旧版 **3f103e477ca4bab6fa72f84f3083ed3f330dec1a9be4b13421bf2e384adad2dc**。独立AST比较确认唯一变化函数是b_advance。A原批准与其已执行结果不在本次重新评价范围；本次没有读取A结果以调整B。

1. **覆盖主张**：修正版允许验证正时长单包上传与有限CPU阶段/迟延反馈的联合排序子命题。限定仍为4singleton、两情景等权先验、work-conserving、固定stage-ID CPU、合法声明后选择重传、重传必成功；不能扩大到多块last-block机制、真实QUIC权限、完整rev1或现实损失分布。
2. **剩余空间**：在同信息下比较正常恢复/criticality、one-step与精确有限belief参考。当前last_block_first与criticality_recovery的key完全相同（恢复、-criticality、ID），是singleton退化下的同一策略；四方法是4次evaluation但只有3条不同决策规则，必须直接披露，不能当两份独立机制证据或性能样本。相等结果不是新发现，也不应促使临时调方法制造差异。
3. **技术/模型缺陷**：前述未完成上传先CPU的问题已修复。send动作只设transport in-flight并暂存incoming，不改变rx；时间先从t推进t+1，再处理旧CPU完工和成功包receipt、到期反馈，最后在t+1按实际ready选择CPU。因而依赖该包的CPU不可能早于t+1启动；已具备输入的CPU在前驱完工边界可立即续接，无额外空闲tick。ACK/loss仍t+2，start/finish app通知分别实际事件+2。没有发现新增数学/信息隔离阻断。
4. **解决证据**：b_advance中receive日志、CPU起止、reward与状态均用边界后时间；reward仅奇数stage完成加tick，仍累计实际ΣC。receipt仅在私有rx；发送策略仍收到sanitize public tuple且不含realized_scenario；belief仍从共同先验/自身历史推演，按observations分组后共享action。具体反泄漏检查：D2 send@0后t=1，无loss与loss分支分别可有receiver CPU已启动/未启动，但transport都in-flight且app消息都未到；该时刻必须同动作，当前grouping满足。D1 send@1后t=2也仍须共享动作，直到t=3 transport ACK/loss区分才可分叉。旧版信息隔离论证保留，正时长改动不读取future真实状态。
5. **最廉价验证**：独立重推B_N0：criticality及其singleton相同last-block按0,1,2,3发送，收包1,2,3,4，stage CPU依次[1,2)、[2,3)、[3,4)、[4,5)，C=(3,5)、ΣC=8；reference的任何可行解首任务≥3、末任务≥5，下界8且该顺序达到，prior expected与realized均应8。one-step在t=1尚无前驱完工反馈，优先新的stage2对象；t=2选择packet1，顺序0,2,1,3，C=(4,5)、ΣC=9。全部miss0；public completion horizon7、CPU service4、idle3、4成功唯一byte、4attempt、0retransmission，12slot=4sent+8unused。以上皆独立手算，无执行。维持原12evaluation、state/transition/CPU实报，cap/timeout失败照记PARTIAL，不增seed重试。
6. **当前阶段决定**：**B：GO-EXPLORE / exact launch GO恢复，仅限22ea4209…源码与已冻结payload的正时长子模型。** 它取代上一节B REVISE/HOLD，不能授权任何旧instant-receipt源码执行B。Director仍须核实staged exact hash、wrapper attestation/最终config hashes、资源preflight/queue/预算后启动；本报告不替代工程执行许可。若实际输出不满足8/9或容量/观测手算，先工程REVISE暂停效果解释，不判假设失败。
