# 独立资源/恢复审查 B

审查日期：2026-12-03。只读核查当前 STATE、完整31行 registry、PREP日志、runner源码、首probe原始final_record与既有reviews；本报告是唯一写入物。没有联服务器、运行runner/实验或派生代理。未将既有review的GO直接作为本次证据。检查源码SHA-256：`ee9147804246abfdd6f2dc03069619f1a678a64761661a6b9a2e51adc1da35e8`。

## 检查一：账本与容量包络

独立按run_id取最后event得到11个登记ID：10次受控launch加1次PREP；6 SUCCEEDED、2 FAILED、2 TIMEOUT、1 PREPARATION_FAILED，没有残留STARTED。计费34 units（9 infra+24 C01+1 PREP）；已测实验child CPU=1.537069s。PREP必须保留，实际CPU/wall/RSS继续null。0.014512s是已记录分析代码段CPU，非完整分析/工具CPU。

**GO：接受下述有边界条件的保守计费策略，替代未证明10s暂预留；当前文件尚未实施，因此当前可执行恢复状态仍为REVISE。**

PREP日志已声明窗口 `[2026-12-03T13:07:16Z, 2026-12-03T13:16:15Z]`，跨度539s。以服务器在整个窗口最多128个逻辑CPU可运行、项目CPU全部在该服务器且PREP活动完全落入该窗口为条件，该窗口内服务器上本项目的全部CPU时间不超过 `128×539=68992 CPU秒=19.1644444444 coreh`。即使未受控准备过程违反项目8核软约定，这个全机包络仍保守；因此不能用8×539替代，除非另有该窗口全过程的强制affinity/cgroup证据。128核观测及首probe的128项affinity提供容量佐证，不是对全过程硬件不变的直接监测，需明确接受“单固定服务器容量不增加”条件。

68992s是**预算扣减/容量上界**，绝非实际CPU测量或PREP精确耗用。它覆盖窗口内该服务器的准备进程、传输/解释器/runner等项目CPU，不能再另加该窗口内已测CPU；记录仍可保留用于展示，但计费须归入同一覆盖组。它不涵盖其他主机、本地机器、远端LLM推理、文献工具服务，亦不涵盖窗口结束后未记录的runner/工具CPU。不得将此称为整个项目全部CPU已测清。

核查发现一个时间精度差异：首probe run_id为`20261203T131615-542c2a10`，但其实际preflight=`13:16:16.008750Z`，started_at=`13:16:16.087239Z`。因此“13:16:15是首probe精确启动时间”不成立。539s来自PREP日志的明确上界，并非首probe真实启动timestamp。如怀疑日志上界只是秒级近似，建议采用扩展到`13:16:17Z`的541s包络：`128×541=69248s`（19.2355555556 coreh）。此方案多扣256s且消除约1秒间隙；首probe已于13:16:16.158413Z结束，故它的0.056230s归入包络，不能再额外计费。无需虚构更紧CPU；现有证据不足以用exit2推导10s、1核或确定Python启动CPU。

采用原539s日志边界方案，当前已知预算扣减应为 `68992+1.537069+0.014512=68993.551581s`，即19.1648754392 coreh，96coreh剩余76.8351245608coreh（276606.448419s）。这仅是上述计费范围之内的剩余值。34/200不变，剩166；72h起点13:07:16Z、截止12-06T13:07:16Z不变，不重置已过wall时间。若采用541s扩展方案，则扣减`69248+(1.537069−0.056230)+0.014512=69249.495351s`，剩76.7640290692coreh。分析代码段在窗口外的前提应记录；若无法定位其执行时点，保守另加0.014512s仍安全但应称“保守额外扣减”，不能声称完全无重叠。

## 检查二：落地证据与恢复规则

现runner把`measured_cpu+reservation`相加，未加入STATE中的分析0.014512s；null CPU仅由全局`cpu_reconciliation_approved`布尔位豁免。这不足以支撑完整恢复。建议Director实施最小而可审计的修订：

1. 原PREP JSON和原31行registry保持逐字节不变。新增独立有ID的reconciliation记录/账本事件，绑定PREP ID、原记录hash、窗口/主机、128核容量条件、覆盖组、上界、批准依据和被替代10s。PREP的`cpu_seconds=null`不改变，原10s作为历史值保留，生效计费中被替代；不得把68992写成实测CPU。
2. 使用同一个计费函数供`--inspect`、预算预检、STATE/dashboard报告调用。支持“测量值展示”和“生效预算扣减”分离；覆盖组中的测量只扣一次。保留34units和全部失败数。全局布尔位只能表示核对完成，不能作为任意未来null CPU的通行证；逐ID确认有有效reconciliation，任何新未知/STARTED仍阻断。
3. 将本次用户授权写成带时间、原stop reason和新恢复范围的事件；旧STOPPED停止事实保留在历史。状态可改为`ACTIVE_REVIEW_ONLY`或同等可审计状态，解除旧“两批后停止”的自动拒绝仅限本次明确恢复。不要直接删除所有STOPPED检查：未来紧急/预算/安全STOP仍必须阻断。更稳妥是明确检查当前`execution_hold`，历史status仅记录历史。
4. 保持`experiments_allowed=false`、科学exact config/code白名单为空，直到另行通过科学门。恢复资源审查/文献工作不自动批准实验，不重新跑C01/128/seed。原runner对infrastructure豁免config/code白名单；若恢复只允许核查，则不能借kind=infrastructure绕过，infra也应有独立明确批准的exact config+code集合或统一套用exact门。
5. 不移动/绕过flock、registry解析失败拒绝、latest-event聚合、STARTED阻断、BUDGET_CONTRACT_FAILED/INVALID_EVIDENCE阻断、identity去重、不可变snapshot执行与哈希、失败/超时单位、CPU/AS/affinity硬限制、单进程/线程环境、fresh preflight、deadline检查及每次新run worst-case CPU预留。未来锁/配额/可用资源检查仍必要；本包络不证明当前服务器资源可用，不授予后代进程计账或crash透明恢复能力。

新代码会改变完整code_manifest哈希；旧C01 code批准不得照搬，任何实验白名单必须指向新完整manifest及exact config。只读资源恢复本身不需实验launch验证；若做最小纯JSON/计费函数检查，应显式不启动runner/远端进程。

## 决定

- **资源计费方法：GO（条件明确）**。539s×128方案可保守覆盖PREP声明窗口，实际CPU保持未知。为避免日志秒级上界与首probe时间混淆，推荐541s扩展包络并扣除首probe覆盖重叠；两者均远小于96coreh。
- **当前可执行恢复：REVISE**。尚缺append-only核对事件、覆盖去重计费、逐ID未知CPU放行及明确新的恢复状态/旧stop授权记录。仅改status与bool不合格。落实后可对资源/研究准备恢复给GO，毋须扩预算或清除失败。
- **科学实验：未批准**。资源GO不改变novelty、problem validation、simulator/性能/投稿门，不批准任何新launch。

## 追加检查：541s方案落地补丁

再次只读检查当前 `scripts/budget_accounting.py`、`scripts/run_experiment.py`、单条 `BUDGET_RECONCILIATIONS.jsonl` 与 STATE。仅在本地内存调用纯account函数做已有JSON加总和两个构造账本的拒绝条件检查；未运行runner、实验或服务器命令，未写任何原始/公共代码。当前accounting源码SHA-256为`af8540592c99bdf1f1f4cf73e00c00a88aec4d5f488878ed9996819834ae23c9`，runner为`b85e4fc66718b7906f7b92db6a9da07ec576afbd91cf1e44e576584726852a85`。

**GO，限当前单个固定541s reconciliation和资源/研究准备恢复；科学实验仍关闭。** 原先要求的计费实施阻断现已解除：新journal绑定PREP原记录canonical hash，明确actual=null、541s×128=69248，覆盖首probe且检查其开始/结束都落入窗口；原PREP日志SHA-256仍为`99281f4cb8421a9317c6d8c1b727cd94464bbebfcb4dd00d37b4fbdf7cc1b577`，当前registry仍31行。纯函数实际重算结果与STATE.accounting_summary完全相等：34units、11登记/10launch、1.537069s测量展示、69249.495351s预算扣减、PREP仍列unknown_actual但unreconciled为空。删除内存中的reconciliation后PREP立即成为unreconciled；添加另一个null CPU测试行，该新ID也保持unreconciled，不受历史bool=true豁免。这些是纯JSON函数检查，不是动态实验恢复/锁/超时测试。

runner inspect与预算判断都使用同一account函数；每个kind均执行exact config、code gate；execution_hold默认true，并保留STOPPED拒绝。当前STATE hold=true、experiments_allowed=false、白名单空，故资源核对GO不会意外启动实验。deadline、run units、CPU预留、STARTED和证据失败阻断、flock、去重、snapshot及既有强制限制保持在launch路径内。旧停止记录和新的恢复授权同时保存；当前ACTIVE_RECALIBRATION表明研究准备恢复，不代表科学批准。

发现一处需要Director修正的实际状态文字错误：`usage.cpu_budget_accounting_scope`仍沿用“+10s provisional”旧表达，与当前69248s包络矛盾。应写明`69248 + (1.537069 − 0.056230) + 0.014512`的扣减范围，并保留跨主机/LLM/后续未测开销不在包络内的限制；resume_next“Implement approved...”也可更新为已实施后的核查说明。这是状态文案REVISE，不推翻当前固定JSON算术或资源恢复代码GO。

通用性限制：account目前用target_run_id字典保留最后一条reconciliation，未拒绝同target冲突的多条批准；未检查多包络彼此重叠及某reconciliation target同时被另一包络覆盖；未拒绝NaN/Infinity或负extra等非正常数值。当前只有一条固定有限正值reconciliation，全部窗口/数值已独立检查，这些分支不会改变本次正确结果，因此不阻断本次窄GO。未来新增/变更reconciliation之前必须独立检查，或先加入明确事件版本/冲突拒绝、包络互斥和有限非负数校验，不能把本报告扩大成通用任意恢复账本认证。未知实际CPU继续未知，不能称“总项目CPU全部测清”。
