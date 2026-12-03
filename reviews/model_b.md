# Independent Reviewer B — 有限模型、继承理论及工程代码审查

状态：2026-12-03，独立只读审查；本报告是唯一写入物。未运行模拟器、测试、实验、随机扫描或服务器操作；未修改模型、方法代码或原始结果；未派生代理。工程最终复核对应干净专属工作树提交 `fdbe576b58b2964632a89f1768530dccb62d38ab`；本报告的GO只许可下述固定有限核对启动，不声称执行已经通过。

## 任务1：有限模型与预注册 — 理论可接受；128运行门 REVISE

先读 `work/agents/model_and_prereg.md` 原文，未先读他人评审。有限因果范围清楚：同址双worker、完整上传后edge分派；源端真值不交给edge策略；cancel到达前不能提前释放；服务/cleanup区分；同刻批次次序明确。它是合成正确性模型，尚不能据此断言真实移动应用存在显著问题或IEEE TMC新意。

命题A（原文62–68行）在其互斥、完备状态假设下成立，是指示函数积分的资源恒等式。字节分解还必须落实有效性标签时间点；只核对总字节或最终任务数不能替代这个分解。h=0是当前解析边界，不能延伸为实际决策开销为零。

命题B（70–74行）成立。固定共同FCFS序列下，若前项完成差在[0,δ]，则 `max(a,x+e)-max(a,x)` 也在[0,e]；再加相同服务时间后保持该界。初始可用时间差δ给出归纳基。无空隙时差恰δ；相同固定输出延迟不改变差。按期分类只可能在 `Cinstant ≤ d < Cinstant+δ` 区间改变（等号规则正确）。它不证明动态拒绝、期限删除、多次取消、网络争用或一般调度下的界。

**Case2修订与命题B相容。** Case2（52行）实际启用期限清理：A占CPU[0,3)，B在t=3仍为ready，先做deadline清理再调度，故B被删、CPU=0、无实际完成时刻。完整系统“最早可能完成4”是不用期限删除的反事实。命题B明确关闭期限删除并以潜在完成时间C为对象，不能把它写进Case2实际日志。这里δ=2，潜在B完成为4与2；实际B只有简化语义完成2。没有必要为保留δ证明而伪造完整系统的B运行[3,4)。

其余手算CPU事件一致：Case1完成(2,3)；Case3 A自然完成2先于checkpoint3，无cleanup，B完成3；Case4 B未启动且已知取消，CPU=0；Case5收到控制2才可停，不能在源端发出1时停；Case6上传与cancel同刻不应插入dispatch。Case6的自然完成/交付deadline正例及同刻supersession负例须以明确fixture冻结；概念描述不能替代实际配置及预期日志。

128配置（82–86行）是7个二元轴，确为128个配置，每配置比较两语义。arrival=(0,1)固定，ready由共享上行重算，消除了原本ready/upload混用；零字节上传是退化，cancel仍是1单位packet，control propagation之后才通知edge。data传播固定0与control传播可为1是实质约束，工程接口必须分别表达。不能把source cancel时刻直接喂给CPU参考冒充网络参考。

批准范围仅能是修订完成后的固定手算、128微例及资源守恒/解析对账；不批准随机性能扫描、新算法、校准测量或论文扩张。128集缺独立端到端参考，其运行门为 **REVISE**。Director随后将零执行前范围收窄为少量手算、CPU参考与固定容量案例；这一局部范围的最终决定见任务3，不改变128原设计或声称其通过。

## 任务2：DGOLB原始逻辑与继承审计 — GO保留限定的逻辑纠错；特定算法反例 INCONCLUSIVE

阅读顺序：先目视 `work/papers/dgolb-page-8.png`（原始DGOLB本地PDF物理p8/刊p1651），并读原页对应文字/式(20)–(22)、Lemma1、Proposition2和紧随段落；之后才读 `outputs/Offloading_TMC_Research/research/THEORY_INHERITANCE_AUDIT.md`。PDF阅读采用pdf skill，只读。访问级别为 **PARTIAL_FULL_TEXT**：仅上述相关页，不声称完整审阅特定DGOLB算法、全部可行域或作者实现。

原页定义的式(22)直接约束确定的策略向量Oi，没有引入混合概率。Lemma1/Proposition2仅用有限参与者、有限任务及四类决策推出NE；随后把它连到迭代策略不再改变与总能耗最小。有限性本身无法承担这三个不同的结论。

独立手核cost表1：AA=(0,1)时玩家2转B，1→0；AB=(1,0)时玩家1转B，1→0；BB=(0,1)时玩家2转A，1→0；BA=(1,0)时玩家1转A，1→0。因此无纯NE，且交替严格最佳响应存在AA→AB→BB→BA→AA循环。两人各1/2混合时，每个纯动作期望成本均1/2，故该例有混合NE。审计表格与结论均正确。

独立手核cost表2：对玩家1，列A下B成本1<2，列B下B成本4<5；对玩家2，行A下B成本1<2，行B下B成本4<5。因此B严格占优，唯一纯NE为BB，总成本8。四状态总成本依次为4、6、6、8，AA为全局社会成本最小，低于NE。因此纯NE存在、甚至严格改善可终止，仍不能直接推出社会最优。审计表格与结论均正确。

这些是**一般推理不足的反例**。尚未证明这些cost表可由DGOLB特定Ei/资源分配/容量可行域产生，故不能写成“DGOLB没有纯NE”“DGOLB必循环”或“特定实现失败”。真正证明其特定G性质需要额外结构（如势函数）、更新规则、容量耦合与load-balancing迁移分析。现审计明确限定，故 **GO保留逻辑纠错**；**特定DGOLB算法反证仍INCONCLUSIVE**。本审查不扩展drop模式疑问。

## 任务3：工程实现与独立参考 — 最终局部 GO；128及完整仿真继续关闭

先检查源实现和参考，再接受工程变更说明；未运行任何代码。首次读取的未提交代码存在可手算的传播字段混同、discard预期、tie顺序和证据别名问题，已逐项向Director报告。随后复读干净专属工作树 `/Users/palma/.codex/worktrees/offloading-simulator/Offloading_TMC_Research` 的冻结提交 **`fdbe576b58b2964632a89f1768530dccb62d38ab`**（前序实现提交c7a4a04、runner包装7885c64）。以下判断取代初版工程REVISE，仅适用于此提交的固定suite。

### 修复与独立性证据

- `simulator/run.py` 37、52–53、87、127、215行已将control_propagation与data的up_propagation区分，符合微例定义；最多3任务由59–60行强制限定。
- `tests/check_correctness.py` 124–130、154–159行已把同刻自然完成/取消后的结果写为discarded、delivered_at=None。自然完成先释放、control再通知、交付判定最后发生，符合冻结契约。改变的是先前不一致的测试预期，不是为了收益更改模型。
- `tests/cpu_tick_reference.py` 11行先按task id排序，使62–64行的index tie与主实现99行及契约一致；`check_correctness.py` 208–216行新增倒序输入[z,a]的FCFS/EDF例子，按手算a在0开始、z在1开始。
- `check_correctness.py` 76–77行比较改为严格相等；主实现Fraction及EPS=0在25–31、22行，整数/有理对账无浮点容差。
- `run.py` 81行deepcopy原始config；`check_correctness.py` 23–55行保存每个主实现/CPU参考配置、完整或部分证据；255–262行在finally写新文件并fsync。`frozen_model_cases`后来修改ts不会再改写早先结果内的原始配置。
- `run.py` 325–335行检查CPU类别+idle容量恒等式和两链路service积分=sent bytes；350行后的运行中检查限制单槽、先上传后CPU及已执行量。当前仍未实现完整valid/stale/control字节标签分解、partial input存储和独立阶段数证书，故这些完整模型主张仍关闭。

CPU参考是整数tick扫描，主实现是事件堆；参考不导入主transition/scheduler/metrics，故**算法结构独立**，但两者来自同一工程作者，必须表述为“同作者、结构不同、经独立review”，不能称独立作者复现。它只接受edge ready与cancel receipt，不负责网络；本局部GO只在zero-upload或明确手算给定的CPU输入上使用它。固定task.node是fixture路由，不能称新调度算法。未发现策略读取未来到达或未来取消的证据；源端valid真值主要用于评估分类，不用于ready任务排序。h=0仍只限解析fixture。

### 手算覆盖与精确预期

冻结入口为 `tests/correctness_suite.json` 的deterministic_v1；`check_correctness.py` 219–234行共11个check入口，正常路径含**17次event实现 + 7次CPU参考 = 24个子评估**。它们应在运行证据和资源账本中列明，不能以11个check冒充128配置，不能隐藏函数内部子评估。下列预期由本reviewer读参数及事件契约手算，未执行：

| 固定例（检查文件行号） | 独立手算关键预期 |
|---|---|
| single_pipeline 80–88 | 上传0..2、传播到3、CPU3..5、下行5..6+传播1，ready/start/release/delivery=(3,3,5,7)，上行2、下行1、CPU2，deadline等号成功 |
| cancellation 91–108，两语义 | physical A执行0..4、cleanup4..6、B6..7；execution=5、cleanup=2、busy=7；instant A0..1、B1..2，busy=2；参考比较start/release/executed/cleanup |
| packet_nonpreemption 111–121 | A packet0..4，cancel4..5，B upload5..6；A CPU4..8/cleanup8..10，B10..11；cancel receipt=5、上行6、CPU busy=7 |
| natural_completion_tie 124–130 | A自然完成2，cleanup0，控制在2先于结果判定，A discard且无delivery，B交付3 |
| local_queue_orders 133–143，两纪律 | FCFS starts A0/B5/C7；EDF starts A0/C5/B6；两者CPU总量8；主实现与CPU参考比较start/release |
| two_finite_workers 146–151 | A在worker0占0..3，B在worker1占0..4，C在worker0占3..5；busy=9，任何区间最多2槽；本例未覆盖双worker同刻释放 |
| same_time_supersession 154–159 | t=2新视图先使A无效，A自然完成后discard、无交付，B有效 |
| frozen_model_cases 163–182 | Case2 physical A执行3/释放3，B从未开始、CPU0；instant A执行1/B在2交付；Case3 A自然释放2/cleanup0/discard，B在2..3完成且deadline等号成功 |
| propagation_and_queued_cancel 186–204 | Case5 control传播1使receipt2，A执行2/释放2，B交付3；Case4 B ready1、取消释放2、CPU0且上传1；Case6 B上传到达与cancel同刻2，ready2/release2、未开始、CPU0 |
| reverse_id_tie 208–216，两纪律 | 输入[z,a]仍a先0..1、z后1..2，与CPU参考一致 |

这些预期与当前代码路径相符，未见阻断此固定集合启动的剩余静态冲突。**局部GO：只允许Director按既有preflight、锁、immutable hash、预算及失败保留规则运行本冻结deterministic_v1固定集合**，覆盖R01/R02所指手算/CPU对账及R05的固定容量部分。执行后仍须独立复核保存的资源证书和事件轨迹；本GO不是“测试已过”，也不授予扩展参数的权利。若R05需要双worker同刻释放，须另冻结该具体fixture后再review，当前不能称覆盖。

R03/R04的128例及其网络独立对账继续关闭；无需为当前局部GO扩建完整网络参考。valid/stale字节分解、partial buffer、网络逐事件独立复现和更广资源证明也未获认证。当前局部对账即使全通过，结论至多为若干合成配置的资源/事件正确性；不能称真实移动问题、已校准效果、DGOLB特定反例、L4主创新或TMC贡献，也不批准随机性能扫描/新算法。
