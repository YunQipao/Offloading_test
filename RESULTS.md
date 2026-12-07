<!-- V7-FINITE-RESULTS -->
# V7 已完成有限评价结果（最终审查已签结）

主矩阵67次物理尝试及C额外1臂：64完成全部200任务，4截断；另3个固定时钟先验结果为实际成功构成策略的严格派生，不新增运行或独立世界。全表见results/v7/processed/final_matrix_with_prior_projection.json，独立raw核验见research/v7/final_independent_{value_a,reliability_b}.md。

MN/.6固定时钟：全本地95.515、AVG/M1 89.270、B-MLP89.495、D-PPO24095.515；MN/.9相应94.930、98.780、96.745、94.930。ACTUAL MN/.6：100.905、106.975、175.910、110.255；MN/.9：100.335、118.495、167.540、107.090。全部单位为合成模型ms；ACTUAL含实测控制器时间的模型演化，不是真实无线部署。

C相邻配对分解M0 114.520→127.870，71回调×3edge无相位支持收缩。B三CPU截断无最终J；CELL实际步数截断的累计holding给出任何保持该历史的完成扩展J≥883.425ms，最终J仍未知。D实际240episode/234001推进，一seed；B三模型实际拟合，不是未训练。尚无候选GO-CONFIRM或GO-SCALE。

以下保留旧阶段结果及本轮早期时序记录，不将“未执行”等旧状态解释为最终状态。

---

# V6最终运行状态：非活动诊断归档

V6全部110普通计费单位与9个实际拟合/训练启动完成。普通组成：6正确性、1成本诊断、12数据、48基线、20离线准确性、23下游评价；不把基础设施检查冒充科学实验。

实际下游：MLP8条件全部本地，测得比ALL_LOCAL高0.075–0.375模型ms/任务（微小差异不作显著性结论）。PPO1/3四条件全部本地；PPO2四条件37本地+1edge1+2edge2；全部12结果未胜过ALL_LOCAL/AVG/SEPARATE。C/流2成熟SEPARATE153.475 vsAVG160.250 vsMLP164.075，说明部分时机收益已有简单解释。所有不利/有利对比详表保留。

离线MAE ZERO91.697/MEAN129.948/EWMA132.335/RIDGE62.954/MLP79.777；只对同4个独立accuracy episode的选中完成路线成立，不证明反事实排序。当前NO-GO学习管线晋级，广义问题INCONCLUSIVE；无封存确认/规模/真实部署结果。

详细完整矩阵、原始证据路径与局限见[V6_REPORT.md](V6_REPORT.md)和research/v6/{learned_results_analysis,final_value_review_a,final_reliability_review_b}.md。

---

以下保留历史阶段记录，其状态不代表当前运行状态。

# 核实结果

## 原始实验与预算

受控执行器共有10次启动：9项基础设施探针+1次固定C01；C01含17次event与7次CPU参考求值，故保守计24单位。加1次脚本尚未部署时的失败准备调用，累计34/200实验计费单位。原始10受控run的30事件保持不变，PREP补记独立追加。重复配置拒绝没有启动新实验。

实测受控实验child CPU=1.537069秒（基础设施1.441646+C010.095423），峰值RSS=19,693,568bytes（约18.78MiB）。分析Agent原始JSON解析另记录0.014512CPU秒。准备失败未计量，CPU为null，单独暂预留10秒；该预留不是实测、也不是已证明上界。不能把上述数字叫全部科研/LLM消耗。GPU0。服务器项目磁盘约17,072KiB（C01后观测，含venv/归档，最终同步会变化）。

全部82个受控run所声明原始哈希，以及159文件只读审查快照清单，已由独立实例复核；PREP日志哈希另核对。失败、超时和最初代码快照全部保留。预算按每个唯一run最后记录加总，不能把STARTED/结束行重复计CPU。

## C01固定核查

raw ID：20261203T134356-f6dbe1f0；results/raw/该ID/result.json。11个入口检查全部通过，含24子评估，逐个有父ID/E###、输入hash与原始JSON pointer。17个event结果的任务CPU、区间容量、trace与链路服务积分均由Analyst复核；7个CPU参考的start/release/executed/cleanup字段与配对主实现一致。源码、配置、code/data版本和命令可从registry追溯。

原始例E014：A执行3单位并在t3释放；B在deadline3移除，未启动、未完成。E015诊断性即时释放使A执行1、B在t2交付。E017自然完成对照使A在t2释放，无cleanup，B在t3按期交付。E018取消传播后A到t2才停止，B在t3交付。这些是固定合成案例；不能外推真实移动系统中的发生率或效果大小。

独立复核发现E019/E020确有两个worker在t3同刻自然释放/交付。尚未覆盖的是双槽同刻释放后两个已ready后继队列的dispatch及独立CPU对照；不能笼统说从未出现同刻释放，也不能据这两条轨迹宣称完整覆盖R05。

## 科研结论的边界

已得到有限正确性规范和已知取消语义的可重放反例。没有真实移动trace、应用失效率测量、强基线论文数值复现、原创机制比较、随机独立确认或规模实验；没有效应置信区间/显著性主张。固定任务不是独立随机统计样本，不能用24条求值造CI。

独立Reviewer A两批均未批准TMC科研主线；独立Reviewer B对有限raw核查GO，对真实问题INCONCLUSIVE，对原创性/投稿准备NO-GO。16项候选没有被实验全部证伪。L4只重现已有取消开销/记账机制，应停止论文扩张。详细逐例核对见research/result_analysis.md。


## 恢复后24项E1实际结果（2026-12-03，独立复核）

上文34单位与10s预留为历史时点，当前核账以STATE/BUDGET_RECONCILIATIONS为准。新24项均SUCCEEDED，每项一个固定环境×一个策略；累计58/200单位、34受控启动+1准备失败。受控child实测CPU3.210759s，另外明确记录分析0.034406s；PREP实际仍null，69248s容量包络并非测量。有效扣费69251.188935s≈19.236441coreh，剩76.763559coreh，GPU0。失败与超时旧记录完整保留。

I0-A（raw 20261203T144833-*至144837-*）：目标(违约数,ΣC)。D1标量(1,22)、到达感知贪心(1,19)、固定EDF上传日历路由(1,19)、联合batch参考(0,17)；D2依次(0,20)/(0,19)/(0,18)/(0,18)；N0四者均(0,7)。独立Analyst从raw及源码先审，另以独立数学枚举79个有限动作验证D1/D2参考最优，N0手算下界7。支持已知batch内上传排序/CPU耦合，不能证明异步确认区间的价值、真实频率或新算法原创；D2简单日历已足够。

B2-B2（raw 20261203T145242-*至145246-*）：修正后的正传输时长源22ea4209才首次执行B。D1全部ΣC15；D2普通criticality/lastblock/因果参考实际20，新one_step21；N0普通/参考8、新one_step9。四singleton使两普通方法完全相同，不能充两种机制。参考按prior优化；D2期望18不等于实际20。独立解析两隐藏分支得普通期望18、新one_step20。新启发式丢失串行CPU排队外部性，且在延迟app消息下双计早期stage价值。保留反例，当前方法REVISE；不把完整可靠输入/CPU协调假设判为全称失败。

两份raw-first独立报告：reviews/recovery_A_analysis.md与recovery_B_analysis.md。全部12A及12B原始hash/config/源快照匹配；资源/任务/通信守恒与正时序核查通过。24不是随机独立重复，不能给CI/p值/现实收益。尚未执行在线E2、独立场景确认或完整强基线实验。


## 冻结在线验证完成：8新契约E1＋24在线E2（非重复基础设施）
源码49306ff48939194ba6680f20521a5d9e039f5da0f27f0e5d330f7fee12b1abbb，manifest83cc181151afe685a0127b0b60a5a766f9db89fff0fb359ff67e315c15f9ad42，运行前已双审并冻结，D/H/N之间无代码/参数调整。8契约检查全部通过，C1/C2同公共历史与动作、实际ready不同；C7/C8退化轨迹/目标相同。24E2每次30在线任务，四个基础随机种子、D/N配对，不作任务级独立CI/p值。

|episode|G违约/均值秒|P点两步|S成熟场景两步|I保守两步|
|---|---|---|---|---|
|D1|10/.708084|10/.708084|10/.704788|10/.708084|
|D2|13/1.279258|13/.943824|10/.853826|11/.883996|
|H1|6/.729309|6/.718231|5/.710198|7/.725783|
|H2|14/1.059073|7/.817408|7/.864583|7/.845027|
|N1|10/.708084|10/.708084|10/.704788|10/.708084|
|N2|13/1.279258|13/.943824|10/.853826|11/.883996|

独立Analyst从raw/source先读，全部hash/identity/30任务闭合、CPU/链路/控制守恒及公共信息边界通过。S在H1少1miss，但H2同miss而均值增加5.7713%，超过预注册非伤害5%线；I两H未满足积极条件。每种方法的D/N绑定与完成逐字一致，不支持当前参数族中的反馈年龄因果收益。最早D2 P/S差在t0没有pending；不得用整体收益认定在途状态贡献。H2确有未收到finish时的同历史动作差，但单任务改善不能取代全episode失败。

G/P/S/I六episode的planner wall合计.014093/.082677/.141424/.113148秒，对应模型固定binding delay均仅.018秒；wait有实际规划成本却无模型延迟。CPU-completion收益不是部署净收益。CPU/wall短调用有计量分辨率差异，不能用CPU0说免费。输出下载被忽略，不能叫完整端到端用户时延。

裁决：A当前迟延反馈/新保守方法REVISE/INCONCLUSIVE，暂不GO-RESEARCH，不改H判据、不追加扫种子求正值。保留“普通两步比单步有效”“某些条件场景状态比点日历有效”的有限证据，成熟S解释最强改进。详见reviews/recovery_online_analysis.md。


## 定向H/Z配对控制8项（源码不变，先注册再运行）
H1/H2各4方法只将feedbackdelta80ms→0，CPUerror25%、任务、网络和种子不变。独立分析全hash/identity与外生流配对通过。7对完成向量逐字相同；Z2-I均值.835256275 vs H2-I .845026920，均7miss，唯一任务12少等.2931193298秒，episode均值下降1.156252%。对应task9 finish更早可见，I将task12从edge2改edge1避开edge2等待。若只说其他轨迹全同则错误：另有若干route变化却完成不变。
这确认有限模型内反馈年龄在有CPU误差时能够影响控制及一个任务等待；不证明CPU误差必要或现实普遍。Z2-I仍比点P慢2.18354%，原H非伤害/方法晋级失败不改。没有借新控制重写旧成功标准。报告reviews/recovery_feedback_control_analysis.md。

## B2-B2最后rev2：12项实际E1（d0ab6493/code6ce7e7ad）
全部SUCCEEDED，一次actual轨迹/单位；prior为共同belief模型计算期望，不是第二次实际分支测量。独立Analyst核204原始hash、身份/时序/资源、N0手算下界10及D2事件。

|环境|criticality prior/actual|lastblock prior/actual|two-step prior/actual|causal reference prior/actual|
|---|---|---|---|---|
|R2-D1|20/21|20/21|15.5/16|15.5/16|
|R2-D2|27.5/34|28.5/36|24/27|24/27|
|R2-N0|12/12|12/12|10/10|10/10|

预注册kill通过两D1/D2且N0不退化。D1无损另一支候选15对普通19，D2无损另一支全21；D2收益来自loss分支，不能将D1说成loss-only。D2同时改慢反馈/空档/burst为结果启发的诊断，不是现实频率或独立发现；旧singleton负面12不动，新旧模型不能横比百分比。
暖cache：prior预测先填selector缓存，actualdecision CPU记0，不能宣称在线免费。12runner总CPU1.050507s、wall1.572287658s、最大RSS28,033,024B；target内部计时不额外重复扣。零控制费用/准确先验/必成功重传仍是E1理想化。
独立新Reviewer A要求objective-aligned workflow-SRPT/CPU+输入剩余工作基线；普通criticality长任务优先可能对ΣC不利，N0简单输入大小排序即可解释。当前只有GO-EXPLORE，需先6个冻结强简单对照，不以E1正值直接晋级。


## 强简单基线6项完成：优势收缩至特定条件
独立source/raw-first审计108哈希、三payload等价、adapter与base依赖及标准身份通过。新六项CPU0.443187s（不再加target内部），累计116/200。

|case|CPU-SRPT prior/actual|CPU+输入totalwork prior/actual|原候选 prior/actual|
|---|---|---|---|
|R2-D1|15.5/17|15.5/17|15.5/16|
|R2-D2|27/35|27/35|24/27|
|R2-N0|12/12|10/10|10/10|

D1期望优势消失：简单策略无损14对候选15，而选中loss分支17对16，均prior15.5。N0由普通输入大小感知排序解释。D2简单策略无损19对候选21、loss35对27，prior27对24；候选用无损退化换burst分支改善，不能把actual8tick差当prior8tick收益。当前最强成熟prior为15.5/27/10而非原20/27.5/12，只保留D2条件性3tick差。

纠正作者baseline spec的隐含解释：D2新SJF策略p4@0若无损，CPUstage2@1开始、APP-start@3应到；实际APP缺失使共同belief在t3已辨识loss，早于transport@4。这是合法公开正/负消息证据，不是读取实际隐藏分支。代码正确；历史文字中“尚无loss/ACK”不能理解为prior一定仍0.5。候选自身不同prefix在t3确仍混合。审计报告reviews/recovery_B_simple_analysis.md。

新独立Designer完全未读结果，封存四条件24unit提案作input-domain confirmation；尚未执行，方法/基座/短工作基线均不改，no revision3。只有精确harness和A/B准入后才允许，结果仍标E1，不能借24重复变E2或真实普遍性。


## 2026-12-04 最终封存确认与阶段裁决
24全部COMPLETE/SUCCEEDED。每格为prior期望/单一选中branchΣC；均无量纲E1。

|case|criticality|lastblock|CPU-SRPT|totalwork|候选|因果参考|
|---|---:|---:|---:|---:|---:|---:|
|C1|22/22|22/22|24/26|24/26|22/22|22/22|
|C2|32/36|32/36|31/34|30/32|30.5/29|28.5/32|
|C3|24/29|24/29|24/31|24/31|20.5/23|18.5/19|
|C4|20/20|20/20|15/15|15/15|15/15|15/15|

字面预登记bounded数值条件满足（C1胜两objective-aligned、设计均值22胜最好固定simple23.25）；密集场景胜四simple的更强主张不成立，C2期望回归保留，C3是唯一新全简单分离。参考优化共同prior而不是选中branch，所以C2候选actual29<ref32不意味着“胜最优”。此表无CI/人口均值，四条件平均只描述封存设计，不是真实频率。

全新Reviewer A/B均从raw/source开始，实际读近邻/模型后再看他人分析，支持条件GO-RESEARCH，广泛必要性/净系统收益/规模/投稿保持REVISE或INCONCLUSIVE。B核456新raw_hashes＋1394旧项、所有24事件与旧registry字节前缀，无失效缺陷。完整证据reviews/recovery_final_value_a.md、recovery_final_reliability_b.md。


## V3 eight seen mature-baseline diagnostics (2026-12-04; preliminary raw extraction)
All eight completed; source/config/raw manifest-bound, one physical executor per unit. Values below are finite-prior exact model expectations in dimensionless ticks, not measured wireless latency. C1-C4 are development conditions and cannot count as independent confirmation.

|Case|Old best simple|Frozen rollout|CAL|QECT|Frozen causal exact|
|---|---:|---:|---:|---:|---:|
|C1|22|22|24|22|22|
|C2|30|30.5|31|31|28.5|
|C3|24|20.5|23|18.5|18.5|
|C4|15|15|15|15|15|

QECT meets the predeclared C3 threshold and exact reference, removing that condition's evidence for complex rollout necessity. This does not prove every calendar/list heuristic optimal in general; C2 residual remains. Independent raw/event analysis is pending. Cold timer fields include zeros and must not be presented as zero online cost; old warmed timings cannot provide a speedup denominator. No model tick/host-second net benefit claim.

Eight new controlled runs: child CPU0.768984s; raw records20261204T034757-9d606452,034758-f7b2d42a,034759-37f5f003,034759-b808ebd0,034800-f9cd5981,034800-d8d5c1e6,034801-218ddda9,034801-2101d988 (all date20261204). Cumulative148/200 units; no automatic replay, confirmation or scale.


### V3 A1 three-way C2 cost triage
All three separately charged solvers complete exact value28.5. Full/action-only/joint: expanded states5411/1856/1269; transitions10216/2753/2073; cold-root CPU0.228755718/0.063995878/0.091710642s. Joint saves work beyond action-only but is slower and uses more peak RSS in this single diagnostic. No incremental runtime/online latency claim, no repetitions/CI, no confirmation. Details MECHANISM_ANALYSIS.md; raw IDs20261204T035228-1f0ba18f,20261204T035228-380dabdb,20261204T035229-ed89b4cf. Cumulative151/200;49 remain,16reserved.


## V4 private analytical model result (not an executed experiment)
One application-backed generated-input/sharedlocalCPU question was clarified after independent reviewers corrected initial question/method gate mixing. Fixed-order reducedcontract maps local M/D service to encoderK, materialization r, nextinstalledsend n(r), thenidleedgeCPU. Hand arithmetic: residualpriorlocaljob0or1, pM=pD=k=u=1,pE=2, starts0..3then7+: r3or4, upload3or7, edgecompletion6or10. C(r)=n(r)+u+pE; this is ordinary resourcecalendarcomposition, no new theorem/algorithm. No stochasticsamples/realCPU/networkmeasurement/populationfrequency.

Primaryapp supports real localgenerated map versions and sharedCPU work; an eventtrigger mayselect alreadyexistingbytes, so newmaterialization must use explicitversionedprovenance. ToyoneeffectiveCPU/encoder/calendar is notedgeSLAM2hardware reconstruction. Allmethods must obey physicalrelease; an advancecopy/copyauthorization at0 is a separately labeled counterfactual, notcausalbaseline.

No V4 targetcalls/implementations/simulatorcorrectness runs have occurred. Historical151units/49remaining/16reserve unchanged; finalindependent analyticalreviewpending. Do not count this paperwitness as simulation or independentconfirmation.

V4 finalA/B source/paper reviewconfirms handwitness andordinaryearliestcalendar bound under itsdeclared fixedcontract. No empiricalcounterexample/reference run needed; no newmethod validated. FinalDecisionB INACTIVE ARCHIVE,0newexperimentalunits,151total. Old empiricalresults andCPUledger unchanged.
# V5 actual controlled correctness observations (private)

These are synthetic model-time correctness checks, NOT offloading performance comparisons, measured network latency, model prevalence or novel-method evidence. Both exact source/config gates were approved independently before execution. Full frozen manifest3d3efbca, source checkpointc7b0b99; preserved raw paths below include exact source/config/seed/preflight/limits/PID/status/resources/hashes.

|Run|Required usable-result times (model ms)|All-job flow sum|Actual CPU|Actual wall|Peak RSS|
|---|---|---|---|---|---|
|results/raw/20261204T085924-ea2c7c86 (C1)|14,25|39 job-ms|0.101642s|0.182571s|22,974,464B|
|results/raw/20261204T085950-f5083ae8 (C2)|13,14,4|31 job-ms|0.093637s|0.161146s|23,064,576B|

Each performs exactly one scripted physical evaluation and one evidence row with nested assertions; all assertions passed. C1 checks quota-spanning work, paid reports and delayed report sampling. C2 checks host stalls, shared reverse traffic and local readiness. C2 hand-table readiness was corrected prospectively to6/8ms because the mandatory local completion ACK consumes uplink airtime; both reviewers independently accepted this before launch. Raw results preserve that correction. Combined controlled CPU0.195279s; two charged units, cumulative153/200,47 remain,>=16 confirmation reserved. Accounted remaining CPU approximately76.759208core-hours includes historical capacity envelope, not all measured CPU.

Independent runtime reviewer B c322bf50 rechecked all28 assertions, raw hashes, source/config identities and accounting: PASS onlyC1/C2. Constant-only fixtures do not validate new Markov generators, general finite-buffer saturation, E1 exactness, practical planner costs or representative performance. Execution gates were closed immediately afterward. No V5 method or model has achieved GO-CONFIRM/SCALE.
# V5 P1 actual failed cost diagnostic — retain negative result

Raw results/raw/20261204T092928-9b942386, source checkpoint7ea0b69/full22-file manifestf81f8052, canonical config5b1dceaa, fixed seed3819525115838345977, MATURE_CALENDAR only. Two independent source reviews approved exactly this timing-v2 cost diagnostic before launch. No comparator or performance ranking was run.

Status FAILED: `ForecastLimit: explicit_world_slots ceiling reached`, actual counter20,000,001. The predeclared computational ceiling stopped the call; it was not a GPU/memory shortage or600s timeout. Measured child CPU200.550984s, wall201.000780s, peak RSS44,957,696B, GPU0. Exactly one physical evaluation, no reset, replay, fit or checkpoint evaluation; one charged unit. All raw bytes/source snapshots and failed prefix are preserved.

The prefix reached model13800ms with40 required jobs. Its all-job restricted holding lower bound is9143.975 model-ms/job; completed mean is null. This incomplete lower bound MUST NOT be ranked as achieved mean latency. Controller counters report1472 score calls,2529 quadrature branches,9213846 forecast reports and839 cache hits; counts are not per-function CPU profiling. Independent raw analysis is pending. The observation demonstrates an implementation/computation limitation, not that the joint question is false, not a comparison against mature opponents, and not a novel negative theorem.

Cumulative154/200;46 remain,>=16 confirmation reserved. V5 three physical calls total (two scripted correctness passes, one failed cost diagnostic); no representative performance comparison, no learned training, no independent confirmation and no GO-CONFIRM/SCALE. Gates remain closed; any finite repair requires explicit technical grounds and new exact review, not a raised ceiling or favorable workload search.


## V5 P1 prefix retry and prospective E2 amendment (2026-12-04)
Raw `20261204T101108-2313cd18` completed all40 required jobs: mean13710.2 synthetic ms, end29007ms; CPU66.153053s/wall66.595771s/RSS104820736B. 38 jobs stayed local and2 used edge3. This is one already-seen development cost diagnostic, not comparative gain or independent confirmation. The previous failed run remains preserved and its partial lower bound cannot be ranked against this completed mean. Controller cost dominated admissions: summed local creation-to-ready512846job-ms.

Independent A/B adequacy review requires essential cheap ALL_LOCAL and AVG_QUEUE_EFT in addition to SEPARATE/MATURE_CALENDAR/ACTION_CONDITIONED_PREDICTOR_ZF. EPA1 prospectively reserves10 practical cells (5families×2 unopened exploration streams); at most10 matched hypothetical fixed5ms cells only after complete practical raw review and a separate conditional release. Fixed costs use fresh-state causal4+1ms stages and cannot rescue a failed practical net-benefit claim. Seeds stay closed until five-family source/design freeze and independent reviews. Each cell is1 physical call/1unit, failures included. No fitted model, training, new original algorithm or scale/confirmation gate has been approved.

Budget now157/200,43remaining including16reserved confirmation; measured controlled CPU286.250966s. Historical69248s capacity envelope remains explicitly unmeasured. Latest separately timed raw-analysis CPU0.028388s is charged once; accounted total69536.133092s. Exact E2 execution gates remain CLOSED.


## V5 E2 actual-cost comparison — all10 completed (2026-12-04)

Code frozen before exploration seeds:29-file manifest `5f53fbefceb5ddf6fa6778c2f992dea408440fc4118e4d1eca4c345469bdc0a3`. Independent pre-seed and exact-config reviews are in `research/v5/e2_*review_*.md`. Raw IDs are listed in STATE.v5.e2_practical_run_ids. Every cell completed all40 required jobs; full raw/config/source hashes were verified on import. Within-stream time-indexed exogenous commitments match. These are10 paired treatments on only2 independent exploration streams, not10 independent replications or confirmation.

|Controller|Stream1 mean flow (synthetic ms)|Stream2 mean flow (synthetic ms)|
|---|---:|---:|
|ALL_LOCAL|179.375|190.3|
|AVG_QUEUE_EFT|179.475|181.45|
|SEPARATE|1043.425|1635.875|
|ACTION_CONDITIONED_PREDICTOR_ZF|996.625|1325.475|
|MATURE_CALENDAR|7813.85|22699.5|

The preregistered practical principal criterion fails on BOTH streams: calendar minus separate = +6770.425/+21063.625ms per job (positive is worse). The cheap-control safeguard also fails by a large margin. This rejects net-benefit support for the frozen calendar instrument under this synthetic law; it does not establish that every joint optimization method or quota/network regime is useless. No favorable controller is substituted as the principal. No post-result source/method/parameter change, seed replacement or confirmation access occurred.

The ten targets used230.911394 measured CPU seconds; queue administrative CPU3.615741808s was measured separately and charged after subtracting the same already-registered target CPU. Cumulative167/200 units,33remaining including16reserved. All launch gates CLOSED. Independent raw-first Analyst/A/B are assessing timing, causal interpretation, specific novelty and whether the prespecified optional fixed5ms panel is informative. That panel is not authorized or executed by this record.


## V5 fixed5ms final result -- all10 complete

|Controller|Stream1 mean synthetic ms/job|Stream2|
|---|---:|---:|
|ALL_LOCAL|180.450|191.325|
|AVG_QUEUE_EFT|179.850|181.750|
|SEPARATE|179.275|169.350|
|ACTION_CONDITIONED_PREDICTOR_ZF|179.275|169.350|
|MATURE_CALENDAR|179.275|169.350|

All40jobs complete in each cell. All3BC1 controls have identical complete committed proposed/validated actions/timestamps, job arrays, workers and reports within each stream. Principalgain0/0 FAIL; cheapguardPASS. Fixed5ms is artificial4+1ms, not measured5msexecution, and cannot rescue actual failure. Newtarget199.465034CPU/200.913724585wall seconds. All source/raw/config/clock/pairing checks pass. E2total20cells=only2independentstreams, no confirmation.

Final177/200,23remainincluding16reserved; controlledCPU716.627394s; historical69248s capacity(notmeasured), extra9.475137703s; accounted69974.046301703s. No GO-CONFIRM/SCALE. Allraw IDs inSTATE.v5, independent Analysts/finalA-B inresearch/v5, fullscope V5_REPORT.md.


## V6 进行中补充

V6新增状态：目标物理评估0、训练启动0、环境交互0、GPU0；这些0仅指未启动的目标任务，不表示管理/编辑CPU为0。隔离CPU环境安装已启动，2400CPU秒暂预留，其真实回执因服务器连接超时未取回。未产生新预测误差、学习曲线、任务性能或净收益数据。历史177账本及原结果不变。

V6资源核对补充：隔离安装未知CPU容量包络已由2400秒纠正至3300秒（并非实测）；4次SSH超时。本机Docker仅发现客户端，Linux守护进程未运行，未启动或重配虚拟机。源码级手工时序新增path/local job1：release10、ready/start27、usable37、flow27模型ms，尚未经过运行数据验证。


V6最终：11新文件AST语法通过，仅静态解析CPU0.017269秒实测入新账；0目标仿真、0训练启动、0训练环境步。安装未知CPU容量预留3300秒与静态实测分列；不得合称实测训练成本。旧177注册表SHA、29继承Python源保持原样。


## V7 first cost-only result — 2026-12-06
V7_COST_LOCAL_MEDIUM_1 succeeded:20users×10tasks=200 COMPLETE; fixed4+1ms ALL_LOCAL; exactholding/reward identity passed. Measured targetCPU12.659606s, wall12.730264s, peakRSS35139584bytes. Meanflow 180.5 MODELms; not a baseline victory, calibrated application, Linux quota validation or headroom estimate. 1ordinary/0CF/0training; runnerCPU0.037709177s plus10s unknown-tail reservation NOT measured. Initial manifest refusal happened before target allocation due AppleDouble resource-fork metadata; zero model start then, preserved as admin issue. Legacy budgets/registries unchanged.

V7 targeted interface audit:22 independently charged literal cases PASS; these are pure-data tests, no physical episode per reviewed implementation. V7_EXACT_ANCHOR_B000: COMPLETE3tasks,all-local restricted-class J37MODELms,holding111job-ms,exactreward-37,5evalsteps/3locationproposals. Physical optimistic LB7ms hand/formula; not a measured headroom or complete causal optimum. Current24ordinary+1CF,0training. Whole162 enumeration and actual pause/resume not yet released.


## V7 latest actual measurements, independently checked
V7_MATCHED_ANCHOR_1 complete: flow25/27/29, J27modelms under API-at-invocation FIXED_CLOCK, attaining per-task bound. Old restricted waiting optimum37 retained; startup-binding gap is not algorithm originality.
Gray batch1000fullcalls CPU1.181673758s, selfrusage1.182743s; onehost onebatch. MobileNet50fullpipeline batch mean CPU18.885787/20.296813/21.448670ms for three synthetic JPEG inputs13439/123121/232962B, each returns4000B. Cold/import/encoding overhead scope separate; external trained task model is not offloading training. No phone/quota speed measurement or actual network data. All source and raw preserved.


## V7 反事实矩阵完成及续训状态
固定20个父世界（12拟合、8开发信号）全部完成：389个选定状态、1040个独立计费反事实分支、94604次新推进，标签目标进程累计CPU6063.344872秒。不是1040独立环境，也不是最优因果动作价值。完整raw已读回，本轮全矩阵审查正在进行，尚未拟合B模型。修正critic数值单位后的D实际12episode探针完成20754次推进、676次eligible Actor/676 Critic优化步骤、2400位置动作，目标CPU1657.410871秒；仅证明训练与计费正确，不证明有效。V7_D_C3_TO100_SEED1正从已验证clean12继续到绝对100，BC不重复，逻辑目标240不变。没有GO-CONFIRM/SCALE。

全20矩阵独立审查PASS：1040个分支全部200任务完成、389个anchor与父原始物理轨迹字节相同、1134对精确标签一致。TRAIN支持79键/41键达到至少3父世界；SIGNAL278个非anchor动作中208个满足support-only（125/163状态），CELL更严格保留202个（122状态）。覆盖不是全域保证。两位独立审查仅CONDITIONAL-ADMIT有限拟合数据，不代表模型已训练或获得GO-CONFIRM。

## V7 C3 cumulative100: first deployed curve, development only

The three preregistered FIXED_5MS actor-only evaluations all completed200required jobs. MN/.6:95.515ms, MN/.9:94.930ms, GRAY/.9:21.080ms mean all-task flow; seed IDs783974200425960/960675681931159/8714264879169262. All600 final routes were local/device_result, with zero uploaded application bytes or payload slots. This is observed deployment behavior at100, distinct from stochastic training entropy/action sampling; no cause or convergence claim follows. New evaluations used251advances,17.177841targetCPU seconds and.475515796runnerCPU seconds, billed3ordinary. Raw IDs V7_D_C3_CURVE100_MN06/MN09/GRAY09; independent reports research/v7/d_curve100_analysis.md and d_curve100_reliability.md. Historical same-world FIRST_AVG89.410ms is contextual only until exact reuse certification; full current matrix remains pending. No confidence interval/training-seed replication/independent confirmation is supplied by these3development worlds. Principal240unchanged, resource100→120active, no efficacy stopping/retuning.


## V7 actual finite-screen checkpoint

V7 first complete FIXEDMN06world seed783974200425960 (E2development,source550b): ALL_LOCAL95.515,AVG/M0 89.410,AVG/M1 89.270,CPU_ONLY129.485,SEPARATE/M0 91.000,SEPARATE/M1 90.680,D-ownBC95.515,D-PPO24095.515ms. Each200requiredtaskscomplete. RidgefirstrowFAILED/resourcecensored, Junknown andexcludedfromnumericalrankingbutfailurepreserved. Oneknownworld, noCI/confirmation/generalizationclaim; actual-clockmatrixnotyetrun. Source raw V7_DEV_*_MN06_FIXED,analysis research/v7/b_first_closed_loop_failure_analysis.md.
