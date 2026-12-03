# Final Independent Reviewer B：有限可靠性、理论与原始证据复核

2026-12-03。唯一写入物为本报告。未运行 simulator、测试套件、实验或服务器命令，未派生代理，未修改任何 source/config/raw/被审文档。只用只读文件读取、已有 JSON 的算术重算、哈希和静态推理。证据根：`work/final_reliability_snapshot`；C01 为 `20261203T134356-f6dbe1f0`。先读实现、CPU reference、配置和原始模型，再核查原页与 raw，最后阅读 `reviews/model_b.md`、`reviews/infrastructure_b.md`。阅读顺序局限：`research/THEORY_INHERITANCE_AUDIT.md` 曾随原始模型先于 DGOLB 图片打开，因此 DGOLB 部分不声称完全盲审；随后目视原页并独立计算两张表，未凭其他 reviewer 的 GO 作结论。

## 分层结论

| 审查对象 | 决定 | 精确含义 |
|---|---|---|
| C01 已保存的固定有限核查 | **GO，限局部证据** | 11 check、17 event + 7 CPU reference 共24子评估的输入、结果、资源及追溯一致；未发现阻断这些具体结果的错误 |
| 最终状态/归档文字一致性 | **REVISE** | 有明确“未执行/零用量”滞后和过宽 coverage 文字，需由 Director 另行更正，不改快照/raw |
| 完整128集及一般端到端模拟器正确性 | **INCONCLUSIVE** | 未实现/未运行独立网络参考和完整覆盖；局部 GO 不开放这些门 |
| 真实移动系统中问题存在性与显著性 | **INCONCLUSIVE** | 合成例证明语义可不同，没有应用取消分布、无线/设备测量和经校准效应频率 |
| 目前 L4 理论原创性/主创新 | **NO-GO** | 资源恒等式、条件 δ 界及已知取消开销语义差异不足以建立新理论贡献 |
| DGOLB 一般证明缺口 | **GO，限 proof-gap** | 有限性不能单独推出纯NE、实际更新终止或社会最优；特定算法反证仍 **INCONCLUSIVE** |
| IEEE TMC 投稿准备度 | **NO-GO** | 当前是有限正确性工件与负面知识；无足够原创问题、机制、校准和强基线研究证据 |

## 检查一：代码、配置、数据与 raw 追溯

`SNAPSHOT_MANIFEST.json` 的159个文件全部存在且 SHA-256 一致。10个 run 的最后 registry 行均逐对象等于其 `final_record.json`；每个 `raw_hashes` 指向的文件存在且哈希匹配，包括早期记录中的隐藏 sidecar。每个源码 manifest 内所有复制源码均匹配；canonical JSON 重算的 config_hash、code_hash、identity 全部一致。C01 manifest 中8个 Python 文件也与快照根当前实现逐字节相同。

C01 code hash：`174ae068531026435a75a6d52fa07e0c4327e0805c91a3bfa4e7215073613139`；config hash：`1c30bddea3a2ab5765f0033057e55bce60fdd2d59895197065a9607a9c8f7a15`。保留的 result.json SHA-256 为 `b4ded9fa8bfd176b3ac523374b5e71dbb4a50d6b2538f71543fa3aa10e7cfc21`。源码复制执行路径与 snapshot cwd/PYTHONPATH 绑定，runner 84–111、131–134行可核查。commit 标签只作辅助，实际执行证据以复制源码哈希为准。

10份 config 的 data_version 均为 none、seed=null；外部 data 被 runner 92行拒绝。C01 外部 config 只指定固定 suite，其具体17个 event 配置及7个参考输入均保存在 `/evidence/N`；不是从未知数据生成的工作负载。对24条 subevaluation 逐条重算 input_hash，与实际 config 或 tasks/options 对应；ID E001–E024、JSON pointer 和执行成功标记均一致。执行成功是调用完成，不等同于研究假设成立。

## 检查二：10 launches、33 run units 与资源累计

30条 registry event 按 run_id 取最后一条，得到10个**实验进程启动**，不是把三次 STARTED/终态重复计作30次。9次 infrastructure 各1 unit，C01 24 units，总33。最终状态共6 SUCCEEDED、2 FAILED、2 TIMEOUT，无残留 STARTED。

| run 后缀 | 类型/状态 | child CPU 秒 | units |
|---|---|---:|---:|
| 542c2a10 | smoke / SUCCEEDED | 0.056230 | 1 |
| 5116ec5c | deliberate fail / FAILED | 0.057388 | 1 |
| 330ed240 | wall timeout / TIMEOUT | 0.052135 | 1 |
| 5c067552 | CPU cap / FAILED | 0.995090 | 1 |
| e0064037 | memory / SUCCEEDED | 0.056664 | 1 |
| 402b8db2 | smoke / SUCCEEDED | 0.057752 | 1 |
| 7cd577f0 | memory / SUCCEEDED | 0.055911 | 1 |
| a525ecc2 | wall timeout / TIMEOUT | 0.053647 | 1 |
| ba9d3fd2 | smoke absolute entry / SUCCEEDED | 0.056829 | 1 |
| f6dbe1f0 | C01 / SUCCEEDED | 0.095423 | 24 |

原始浮点小尾差四舍五入后总和为 **1.537069s**，其中 infrastructure 1.441646s；四次失败/超时合计1.158260s，确已包含，未丢弃。C01 CPU只计父实验进程一次，未乘24。C01 wall=0.13690707366913557s、peak RSS=19,693,568 bytes；总实验 wall=1.9805681146681309s，与 STATE 一致。

wait4/rusage 记录的是被监督的直接实验子进程 CPU，不是LLM、reviewer算术、runner本身或所有工具/系统总CPU。“10 OS launches”宜明确为“10 experiment launches”，不应解释为整个项目所有 OS 进程数量（runner 107行本身还可调用 git）。这不影响当前明确的实验子进程账本。

smoke/memory raw result 显示 affinity=[0]、threads=1、AS=128MiB、OMP=1、CUDA为空。故意fail的 traceback保留；CPU loop约1 CPU秒被杀，两个 wall probe被标记TIMEOUT。runner持锁串行、启动前fsync registry、Linux affinity/rlimits、snapshot执行、已存在identity拒绝和异常状态阻断均有静态依据。不能从这些推到敌对代码沙箱、GPU设备隔离、cgroup有效容量、后代进程计账、主监督器硬崩溃后的自动恢复。duplicate拒绝、硬崩溃、malformed-evidence与超额子评估分支并无这份raw中的动态覆盖；保持 **INCONCLUSIVE/静态支持**，不冒称已实测。

## 检查三：原始事件、CPU参考与资源守恒

没有只信顶层 passed。对全部17个 event结果重算：每区间长度正、每node单槽无重叠；各任务 running/cleanup 区间积分等于 executed/cleanup；总busy=execution+cleanup；四CPU类别与idle构成 mT；两链路按interval积分的服务字节等于 message.sent及保存的certificate；所有message最终sent=total、remaining=0、phase=arrived。所有开始执行任务满足 start≥ready。17份均通过这些已有数据的算术核对。对7份integer reference逐任务重算tick intervals，executed/cleaned一致；与其7个对应event结果的start/release/executed/cleanup全部精确一致。没有运行任何实现来产生新结果。

重点原始轨迹（C01 result.json 的 JSON pointer 为稳定定位）：

| 子评估 / pointer | 独立核对的事件与结论 |
|---|---|
| E001 /evidence/0 | upload0–2、传播到3、CPU3–5、downlink5–6+传播到7；deadline等号交付成功 |
| E002 /evidence/1；E004 /evidence/3 | physical A执行0–4/cleanup4–6、B6–7；instant A0–1、B1–2；历史CPU保留 |
| E006 /evidence/5 | A packet0–4不能被1时cancel抢占；cancel4–5；B data5–6；A CPU4–8/cleanup8–10、B10–11；上行6字节 |
| E007 /evidence/6 | natural completion与cancel receipt同刻2；先自然释放、无cleanup，交付判定discard；B交付3 |
| E012 /evidence/11 | 两worker分别A0–3、B0–4、C3–5；busy9，无超容量 |
| E014 /evidence/13 | A安全停3；B于3 deadline从ready删除，start=None、executed=0、delivered=None |
| E018 /evidence/17 | source cancel1、edge receipt2，A不得在1提前停；B2–3 |
| E019–E020 /evidence/18–19 | 已排队B取消，上传字节保留；同刻upload/cancel不插入CPU dispatch；CPU0 |

实现用源端valid划分评估CPU类别与判定交付（run.py 143、243行），FCFS/EDF排序只读ready_at/deadline/index（baselines/simple.py 4–8行）；取消停止依cancel_seen或本地已知deadline（run.py174–188、262–267行）。未见未来arrival/cancel-in-flight用于策略选择的路径。所有任务先放事件堆是离散事件驱动外生输入，不能仅因这一点称oracle。固定task.node是fixture路由假设，不是在线路由决策性能。已知大小和h=0均明示理想化。

零字节data/result不传播看似可疑，但README32–34行明确是立即数学退化；zero-byte cancel仍按control_propagation传播，实际实现120–130行相符，故不是本范围缺陷。CPU参考不导入主实现且算法结构不同，但同作者，不是独立作者端到端复现；网络只有少量手值。128格、有效/无效逐字节标签、完整partial-buffer/阶段数certificate、真实取消分布均缺coverage；不得从局部GO扩大推断。

## 检查四：δ命题与deadline删除的区别

独立证明：设共同固定顺序的前项完成差e∈[0,δ]，则 `0≤max(a,x+e)−max(a,x)≤e≤δ`；两边加相同p保持区间。初始可用时间差δ给出归纳基。若都已ready且无idle则每项差恰δ。相同固定输出延迟保持差；共享竞争网络、依状态改序/拒绝/路由、多次取消不能直接套用。按期改变只能落在 `Cinstant≤d<Cinstant+δ`；d等于完整完成时仍算成功，严格上界正确。资源分解命题同样只是在互斥且完备状态假设下积分指示函数，成立但无原创性。

`research/model_and_prereg.md`70–74行已明确关掉deadline删除，把C定义为潜在完成时间，故δ证明内部成立。Case2（52行）和E014实际开启deadline清理，B于3被删，不存在实际完成4；“完整系统最早可能完成4”是关掉该删除的反事实。不能给实际raw补写B在[3,4)运行，也不能把潜在C的界强行施加给None。E014/E015以及CPU参考E016支持这个区分。

## 检查五：DGOLB原页与两个有限博弈逻辑例

实际目视本地 `work/papers/dgolb-page-8.png`，物理p8/印刷1651，读取式(20)–(22)、Lemma1、Proposition2和随后段落；访问级别 **PARTIAL_FULL_TEXT，仅该页**。式(22)写确定策略向量的偏离条件，未给混合概率；证明仅凭有限参与者/任务/四种模式推出NE，随后推到多次迭代不变和最小总能耗。因此当前展示的论证确有纯/混合存在、动态终止、社会效率三者未分开的缺口。

独立算表1：AA→AB→BB→BA→AA，各步某玩家成本1降0；每个纯状态都有严格改善者，无纯NE。双方1/2混合时任一纯动作期望成本1/2，故混合NE存在。表2：对每人B在对方A/B下分别有1<2、4<5，B严格占优，唯一纯NE为BB、总成本8；四状态总成本4、6、6、8，AA社会成本4更低。两例均正确，足以否定所用一般蕴涵。

尚未将任一成本表嵌入DGOLB特定Ei、可行容量、资源分配和load-balancing更新式；这些例子**不证明**DGOLB具体G无纯NE、具体算法循环或其具体输出非最优。某个特定结构仍可能补足原证明，须核查势函数/实际更新规则等。有限博弈例也不构成新卸载理论。对drop模式/正能耗约束没有完成原域审查，仍INCONCLUSIVE。

## 必须修复的归档文字与精确coverage边界

1. `SIMULATOR_VALIDATION.md:7`仍写“NOT YET EXECUTED”，与已保存C01冲突；`STATE.json:46`写runtime unexecuted却在48行写11 checks/24 evaluations passed。需记录已执行raw ID、代码hash、独立复核结果并保留早期文字为有日期历史，不能让同一当前状态互相矛盾。
2. `DASHBOARD.md:5–7`仍当前stage0、实验0/200、CPU0、批次0；与STATE的stage2、33units/10launches/1.537069s、2batches不一致。`DATASETS.md:5–7`仍“all executed probes infrastructure-only/pending L4”，应将已执行的合成C01与infra区分。`research/INFRA_RESULTS.md`标题v1可作为历史记录保留，但不能当作最终总账。
3. `SIMULATOR_VALIDATION.md:7`笼统称未覆盖two-worker simultaneous release，既有model_b也有相近保守文字；**原始E019/E020的A(node0)和C(node1)确在t=3同刻自然完成、释放并交付**。因此“从未有同刻释放轨迹”不准确。实际缺的是两个已ready后继任务在双槽同刻释放后的双队列dispatch、及该场景的独立CPU参考对照。应准确描述这一窄缺口；不要将现有轨迹夸成已完整验证R05。

这些是归档解释层 **REVISE**，没有发现需要否定已保存24次局部结果的source/raw阻断缺陷。更广正确性与真实研究仍缺证据，必须保留INCONCLUSIVE；不得用本报告的局部GO替代问题/创新/性能/投稿门。

## 追加复核：最终归档、准备失败补记与停止/恢复边界

本节是Director完成归档修订后的只读复核；前述159文件快照及原报告不改。另读取最终 `outputs/Offloading_TMC_Research` 的 STATE、DASHBOARD、SIMULATOR_VALIDATION、DATASETS、RESULTS、FINDING、REVIEW、THEORY、PREP日志/registry末行及当前runner。未执行runner、--inspect、仿真或任何新实验；只解析已有JSON、重算哈希并静态比较源码。

### 归档一致性修订复核

原先指出的SIMULATOR_VALIDATION“NOT YET EXECUTED”、STATE runtime unexecuted、DASHBOARD stage0/0用量、DATASETS全部执行仅infra等问题均已修正。当前明确C01已执行且仅有限局部GO，真实问题INCONCLUSIVE、原创/投稿NO-GO。SIMULATOR_VALIDATION:9与RESULTS:17已准确区分E019/E020的同刻自然释放轨迹和未覆盖的双后继队列dispatch/独立CPU参考；RESULTS:15、FINDING:11的E014/E015、E017、E018映射与原始结果一致。THEORY保留潜在完成/实际删除及DGOLB proof-gap/特定算法反证的边界。

此次初读仍发现 `STATE.json:99` 的batch2_status写“independent novelty review running”，与STOPPED、agents_active=[]和REVIEW中的已完成第二批审查矛盾，已单独告知Director。**原三项主要归档REVISE已关闭；这一残余字段在本次初读时仍需修正，最终关闭须以随后重读为准。** 本人不据独立A的0/8结论替代本报告的可靠性分层，也未重新审核第二批新颖性。

### PREP补记与最终34单位

最终registry为31行、11个唯一登记ID。前30行与历史snapshot的30行逐对象相同；原10个controlled run的82个raw_hash全部仍匹配。最后新增 `PREP-0001-missing-runner`，PREPARATION_FAILED、budget_run_units=1；故最终 **34=33+1**。10个受控实验进程启动保持不变，另有1次未进入已部署runner的准备失败调用，不能把它说成第11次受控实验。

`logs/preparation_failure_0001.json` SHA-256为 `99281f4cb8421a9317c6d8c1b727cd94464bbebfcb4dd00d37b4fbdf7cc1b577`，与registry末行相同；日志内容等于该行去掉raw_hash_base/raw_hashes元数据的对象。记录明确session96861、Python exit2、missing runner、准确发生时间未知而只给UTC范围、CPU/wall/RSS=null。它是事后恢复记录；本人没有重新取得原session的原生工具输出，因此此处支持**补记内部一致性及可追溯性**，不声称独立还原了当时完整资源用量。source/config hash为null而非编造值，合理。

已测controlled child CPU仍 **1.537069s**。PREP CPU为未知，绝不能叫实际0秒；另记10秒仅是预算暂预留，**不是测量值、不是严格上界，也不保证覆盖全部未知开销**。registry的已知实测加预留为11.537069s。STATE的11.551581s还加入Analyst自报的0.014512s被测JSON解析代码段；算术一致，但后者不是完整分析进程/LLM/工具成本，本人只核对报告和加总，没有重新测量该历史代码段。两个数字scope不同应保持明示。reviewer本次解析、shell/传输/解释器启动等其他开销仍未成为已审计总CPU。

### 当前runner增量与恢复限制

与历史snapshot源码逐行比较，当前runner仅在55–57行增加已知实测/未知预留分开加总，并在64行的inspect输出区分registered_attempts与controlled_launches。按现有JSON静态重算应为11 registered、10 controlled、34units、1.537069已知实测、10预留；没有实际运行--inspect。科学执行仍要求experiments_allowed、exact config whitelist及code whitelist；当前false、两个list为空。新runner自身字节改变不会追溯改变旧C01的snapshot/hash。

**停止是当前授权/状态边界，不是所有入口的全面硬隔离。** runner65–68行仍只对非infrastructure检查experiments_allowed；72–76行阻断STARTED及contract/evidence失败，但不会自动因PREPARATION_FAILED或cpu_seconds=null停止未来infra。因此不能写成“代码已禁止所有基础设施调用”或“未知CPU已被自动恢复/结清”。现范围为停止且不运行，可以保留此静态限制；任何恢复，包括infra，都应先经Director明确重新批准并保守复核未知账本，不能仅将10秒预留当真实上界而自动放行。若未来要求可执行的全面STOP或自动recovery保证，须另改代码、冻结hash和独立复核，当前不授予该保证。Linux有效资源/cgroup、监督器硬崩溃、后代计账等原限制也继续存在。

有限C01原GO和真实问题INCONCLUSIVE/原创及投稿NO-GO不因这次追加改变。历史snapshot33单位结论在其取证时点仍正确；最终总账必须使用34单位并显式披露未知CPU。

### 最终增量关闭确认

Director随后修订当前STATE与runner，本人再次只读复核。`STATE.json:99`现为“COMPLETE:8 independently screened,0 GO for validation/mainline/submission”，旧running字段已消除；原先列明的**归档一致性REVISE现已关闭**。这只确认归档准确反映审查状态，不重新审批其新颖性。

最新runner SHA-256：`ee9147804246abfdd6f2dc03069619f1a678a64761661a6b9a2e51adc1da35e8`。65–68行新增两个条件，均在inspect返回之后、任何launch路径之前：STOPPED前缀状态阻断所有kind；最新registry记录含cpu_seconds=null且cpu_reconciliation_approved不是true时也阻断所有kind。STATE当前STOPPED且cpu_reconciliation_approved=false，所以基础设施也不能通过该runner新增launch；只读inspect仍可走提前返回。此静态代码结论取代本节前面针对较早增量的“infra入口未硬阻断”描述；未动态执行这些路径，不声称OS级防绕过或完整崩溃恢复认证。

README现明确停止、未知CPU人工核对、禁止自动C01/128/seed重跑和新证据复审边界；GPU或预算扩张仍需用户授权。registry暂记11.537069s与STATE含独立分析代码段的11.551581s按各自scope可一致解释，不能把任一暂记值当完整实测或严格上界。恢复必须处理未知账本、明确重新授权、保留旧期限/用量与代码config gate，不能只把STOPPED字段或reconciliation批准位改成可运行来冒充证据完备。

截至这次重读，159个历史快照文件仍全部匹配原hash；未运行任何新实验，未修改source/raw/被审档案。最终可靠性判断：**有限C01局部GO；最终归档一致性GO（原REVISE已关闭）；广泛仿真/真实问题INCONCLUSIVE；原创与投稿NO-GO。** 新停止/未知CPU保护仅获静态窄范围确认，没有扩大实验授权。
