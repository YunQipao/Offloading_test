# 独立 Research Analyst：C01 原始结果核对

分析日期：2026-12-03。角色只分析，不执行实验、不访问服务器、不修改方法/代码/raw，不作科学 GO 或论文价值审批。唯一写入文件为本报告。

## 阅读顺序与分析开销

先读快照中的 `AGENTS.md`、`EXPERIMENT_REGISTRY.jsonl`、`results/raw`、C01 配置、`tests/check_correctness.py`、`tests/cpu_tick_reference.py`、`scripts/run_experiment.py`、`simulator/run.py` 和 `baselines/simple.py`；完成第一轮哈希、预算及逐项结果核对后，才读 `SYSTEM_MODEL.md`、`SIMULATOR_VALIDATION.md`、`research/model_and_prereg.md`、`research/INFRA_PREREGISTRATION.md`。未读 root RESULTS 解释或其他结果分析，未运行主引擎或 CPU 参考。

五次本地 Python 进程只解析既有 JSON、重算 SHA256、对账原始区间和轨迹，未导入仿真器、生成工作负载、抽样、扫描或新增 run。各自被测分析代码段 `time.process_time()` 为 0.004578、0.002991、0.003132、0.003083、0.000728 秒，合计 **0.014512 秒分析 CPU**，单独记为分析开销，不是新 experiment，也不混入原注册表的运行 CPU。这是被测代码段，不包括解释器启动、工具/壳层、人工阅读与推理的全部开销。

## 原始哈希与证据完整性检查

- 注册表共有 30 行、10 个唯一 run_id。逐 run 的 `final_record.json` 与注册表该 ID 最新行逐对象相等。
- 重算全部终态记录声明的 **82 个 raw_hashes**，缺失 0、内容不符 0。早期保留的 AppleDouble 文件也按原声明检查，没有删除。
- 每个 run 的 code manifest 中的 source 文件都存在且逐文件 SHA256 匹配；manifest 的规范 JSON SHA256 与该 run `code_hash` 相同；排除 display label 后的配置规范 JSON SHA256 与 `config_hash` 相同。
- C01 的 source manifest 含 8 个文件；`result.json` 的哈希在其 raw_hashes 内。`final_record.json` 本身不在该记录的 raw_hashes 中，因为 runner 在生成 final_record 前计算 raw hashes，不能声称它有自认证哈希。
- 上述结论是当前快照与其登记哈希一致。它不能独立证明原机器执行来源、快照前没有修改、研究假设为真，或抵御共享写权限下恶意同时改内容和哈希。

## 唯一预算单位与 CPU 不重计检查

按每个 run_id 的最新记录计费，不把 launch 前 STARTED、记录 PID 后 STARTED、终态三行当成三次运行。10 个 run 的 identity 也均唯一，没有最新状态仍为 STARTED 的悬而未决运行。

| run_id | 配置用途 | 终态 | 预算单位 | 子进程 CPU 秒 |
|---|---|---|---:|---:|
| 20261203T131615-542c2a10 | smoke | SUCCEEDED | 1 | 0.056230 |
| 20261203T131653-5116ec5c | intentional fail | FAILED | 1 | 0.057388 |
| 20261203T131654-330ed240 | wall timeout | TIMEOUT | 1 | 0.052135 |
| 20261203T131654-e0064037 | memory bound | SUCCEEDED | 1 | 0.056664 |
| 20261203T131654-5c067552 | CPU bound | FAILED | 1 | 0.995090 |
| 20261203T132404-402b8db2 | smoke，新代码版本 | SUCCEEDED | 1 | 0.057752 |
| 20261203T132405-ba9d3fd2 | absolute-entry smoke | SUCCEEDED | 1 | 0.056829 |
| 20261203T132405-7cd577f0 | memory bound，新代码版本 | SUCCEEDED | 1 | 0.055911 |
| 20261203T132405-a525ecc2 | wall timeout，新代码版本 | TIMEOUT | 1 | 0.053647 |
| 20261203T134356-f6dbe1f0 | C01 deterministic_v1 | SUCCEEDED | 24 | 0.095423 |
| **合计** | **9 infra + 1 correctness launch** | | **33** | **1.537069** |

Infra CPU 小计 1.441646 秒，C01 小计 0.095423 秒。C01 的 24 个子评估是在同一个进程内串行执行，其 CPU 都已包括在 0.095423 秒内；不得再将这项 CPU 乘 24，亦不得将事件任务的仿真 CPU-time 当成真实机器 CPU 秒相加。保守预算单位 24 与 1 次 OS launch 是不同计数。

C01 记录：wall 0.13690707366913557 秒，peak RSS 19,693,568 bytes，disk_bytes 225,497，GPU 0。disk_scope 明确只含 final_record 和共享 registry 写出前的 raw payload，不能称全部项目磁盘占用。CPU 由 wait4/rusage 计子进程，不等于全部 runner、Git 检查和分析总开销。

## C01 全部子评估检查

C01：`20261203T134356-f6dbe1f0`。返回码 0，顶层 passed=true，11 个 check 均 passed=true；check 1/2 名为 lambda，在源码中分别是 physical/instant cancellation，不能仅凭名称误读成重复实验。

24 个 `subevaluations` 的 experiment_id 唯一且连续 E001–E024；逐一重算 input_hash，核对 raw_json_pointer `/evidence/0`–`/evidence/23`、implementation、EXECUTED 状态和 `included once in parent process resources`，全部匹配。实际为 **17 event + 7 independent_integer_cpu**，与预留 24 一致。不是 11 个统计样本，也不是 24 个独立随机重复。

下表将 E 号绑定到 C01 `result.json`，E001 对应 `/evidence/0`，依次递增。所有时间/工作量为该固定数学配置的 caller-consistent 单位；不能擅称移动网络实测毫秒。

| check | 子评估 | 原始任务时间线 / 对账事实 |
|---:|---|---|
| 0 | E001 event | A 上传 2；ready/start=3，CPU [3,5)，release=5，delivery=7，deadline=7，useful=true；上行 2，下行 1，busy=2。 |
| 1 | E002 event、E003 CPU ref | physical：A [0,4) 执行、[4,6) cleanup、release=6；B ready=1，CPU [6,7)，delivery=7；busy=7=execution5+cleanup2。 |
| 2 | E004 event、E005 CPU ref | instant：A [0,1) 执行并 release=1；B [1,2) 执行并 delivery=2；cleanup=0，busy=2。 |
| 3 | E006 event | 不可抢占包：A data [0,4)，cancel [4,5)，B data [5,6)；A start=4、cancel_known=5、safe_stop=8、release=10；B [10,11)，delivery=11；上行总6，busy=7。 |
| 4 | E007 event | A work=2；自然完成/取消接收同刻 2，release=2、executed=2、cleanup=0，state=discarded，无 delivery；B [2,3)，delivery=3；上行 cancel=1，busy=3。 |
| 5 | E008 event、E009 CPU ref | FCFS：A [0,5)、B [5,7)、C [7,8)，全部 useful；busy=8。 |
| 5 | E010 event、E011 CPU ref | EDF：A [0,5)、C [5,6)、B [6,8)，全部 useful；busy=8。 |
| 6 | E012 event | 两个固定 worker：node0 A [0,3)、C [3,5)；node1 B [0,4)；busy=9、并发不超过2，三个 delivery=3/4/5。 |
| 7 | E013 event | A work=2、deadline=2；B 同 stream 于 2 supersede A。A release=2、discarded、无 delivery；B [2,3) useful。相同期限完成并不覆盖同刻失效。 |
| 8 | E014 event | Case 2 physical：A [0,3)，B 从未 start，deadline=3 时 release/cancel；全部 useful_delivery=false，busy=3。 |
| 8 | E015 event | Case 2 instant：A [0,1) release；B [1,2)，delivery=2，useful=true；busy=2。 |
| 8 | E016 CPU ref | 与 E014 的 start/release/executed/cleanup 对齐；B start=null、executed=0、release=3。 |
| 8 | E017 event | Case 3：A [0,2) 自然完成并 discarded，cleanup=0；B [2,3)，delivery=3、deadline=3、useful=true；busy=3。 |
| 9 | E018 event | propagation：source supersession=1、cancel_known=2；A [0,2)、release=2，B [2,3) useful；busy=3。 |
| 9 | E019 event | queued cancellation：A node0 [0,3)；B 上传 [0,1)、ready=1、cancel/release=2、start=null、executed=0、uploaded=1；C node1 [2,3) useful；busy=4。 |
| 9 | E020 event | upload/cancel tie：B 上传 [1,2)、ready=2、cancel/release=2，start=null、executed=0、uploaded=1；A/C 同 E019；busy=4。 |
| 10 | E021 event、E022 CPU ref | 逆序输入 z,a；FCFS 实际 A [0,1)、Z [1,2)，词典 id tie，全部 useful。 |
| 10 | E023 event、E024 CPU ref | 逆序输入 z,a；EDF 同 A [0,1)、Z [1,2)，全部 useful。 |

对全部17个event，分析程序独立从既有 intervals 重算：区间连续、每段非负；同 node 无双占用且总并发不超 nodes；逐 task running/cleanup 积分匹配 executed/cleanup；汇总 busy=execution+cleanup；四种 CPU 类别积分匹配 conservation；busy+idle=nodes×horizon；上下行服务积分匹配 service_bytes 与 sent_bytes；start 不早于 ready。所有非空 ready/start/release/delivery 字段都在既有 event trace 找到对应同刻记录；trace 时间不倒序，useful 总数等于 task 标志之和。未发现差异。

对7个CPU参考配对，额外逐任务比较 start、release、executed、cleaned 四字段：E002/E003、E004/E005、E008/E009、E010/E011、E014/E016、E021/E022、E023/E024 均无差异。此参考没有导入 event Engine，但由同一代码作者编写，不能称为不同作者的完整网络实现；它只接受整数 edge-ready/cancel 时刻，不校验完整网络、源端 supersession 或交付语义。

## 手算 Case 2 的具体原始值与限制

E014/E015 固定参数：单 node，FCFS，A arrival=0/work=4/deadline=10，B arrival=1/work=1/deadline=3，同 stream，上传/结果/cancel 字节及传播均0，checkpoint_period=3，cleanup=0。B 的 source 在1使 A 失效，cancel_known(A)=1。

物理语义 E014：A useful-running [0,1)，known-stale-drain [1,3)，safe_stop/release=3，executed=3。B ready=1；在3先有 A safe_stop/release、再 deadline(B) cancel/release；没有 cpu_start(B)，start=null、executed=0、delivery=null。原始 intervals 为 [0,1)、[1,3)、空闲 [3,10)，busy3、idle7、capacity10。**B 实际没有完成时刻4**；4只是忽略期限删除而继续服务的潜在完成时间，不能写入 actual logs。

瞬时诊断 E015：A [0,1) 耗费仍保留，release=1；B [1,2) 并 delivery=2，useful=true；busy2、idle8。可以陈述“在这个固定实例及明定事件契约下，更改运行任务释放语义改变了 B 的交付结果”。不能将0对1个有效交付换算成具有代表性或统计显著性的系统增益，更不能把 instant_release 当可部署算法。

## 手算 Case 3 的具体原始值与限制

E017 保留 Case 2 的 B，A work 改2、cleanup 改2；checkpoint=3。A cancel_known=1、stop_at 预定3，但自然完成事件在2发生，A executed=2、release=2、state=discarded，cleanup=0、delivery=null。B start=2、executed=1、release/delivery=3、useful=true。区间 [0,1) A useful-running、[1,2) A known-stale-drain、[2,3) B useful-running、[3,10) idle；busy3，cleanup0，idle7。

这里 stop_at=3 是已安排但被失效过滤的未来停止事件标记，不是实际释放时间。不能把 A 机械算成3停止再cleanup到5；也不能声称所有取消必然额外支付κ。Case 2 与 Case 3 同时改了 A work 和 cleanup，二者差异不是单一 cleanup 因素的因果效应估计。

## 传播及排队取消的具体原始值与限制

E018：A work4、B arrival1/work1/deadline3，同 stream；q=1、κ=0、control_propagation=1；data/result/cancel bytes均0。source supersession 在1，cancel_known(A)在2、safe_stop/release在2。A [0,1) useful-running、[1,2) stale-before-notice；B [2,3) useful-running，delivery=3、useful=true。原始类别是 useful_running=2、stale_before_notice=1、known_stale_drain=0、cleanup=0；CPU busy3，horizon100、idle97。**不能把 source 时刻1当 receipt 时刻2，也不能把 [1,2) 分类为 known-stale-drain。** 这里控制消息不占上行传输字节，只有显式传播延迟；非零控制包的竞争只在另一个固定 E006 中核对，未覆盖一般组合分布。

E019：B 的1 byte [0,1) 上行历史仍计费；ready=1、排队至2被取消，CPU0、cleanup0。[1,2) input_bytes=1，其后释放为0。E020：B 的1 byte [1,2) 发送；t=2先source(C)/packet_done/data-arrive再cancel_known(B)，之后才dispatch，B不启动。两例证明这两个固定时序下不会让已取消 queued B 复活，不能代替任意部分缓冲生命周期证明。

## 失败基础设施是否如实保留

是：intentional fail、两次wall timeout与CPU-bound failure均留有完整终态记录和资源费用，未从总账删除。intentional fail returncode=1 且 stderr 保留 RuntimeError；两次 TIMEOUT returncode=-9，wall 分别0.1605745694和0.1759170974秒，对应配置墙钟上限0.15秒，保留轮询/杀进程开销；CPU-bound returncode=-9、CPU0.99509秒、上限1秒。timeout/CPU-limit 的 stderr 为空，不能杜撰诊断信息。

memory probes 的状态为 SUCCEEDED 是探针捕获预期 MemoryError 后完成，不表示256MiB分配在128MiB限制下成功。smoke/memory 结果记录 affinity=[0]、threads=1、AS limit128MiB、OMP=1、CUDA visibility为空。只能据此支持被测单进程配置的局部基础设施核对；RLIMIT_AS 是地址空间限制，不能称精确RSS配额；没有因此验证敌意/多进程/通用系统隔离。

## 统计、因果与科学证据边界

1. **可以支持**：冻结 deterministic_v1 的11项测试及其24个原始子评估完成；17条event轨迹与所测守恒/手算值一致；7个CPU参考配对在列明字段一致；这个快照的哈希和唯一计费一致；确定性 Case 2 展示了已知释放语义区别，Case 3/propagation阻止特定错误解释。
2. **不能支持**：真实移动系统存在实质性问题、自然失效率/取消延迟分布、算法收益/策略排序、实测部署性能、128微网格完成、全仿真器正确、一般部分缓冲与逐byte有效性证书、两worker同时释放覆盖、任意有理非整数边界全覆盖、TMC新意或投稿准备度。CPU类别中的 useful_running 是服务当时有效，并不等于最终成功交付CPU。
3. 没有随机样本、独立episode、抽样总体、估计方差或预设统计检验；不计算CI、p值、效应分布，不把任务或子评估当IID。11/11与24/24是固定断言/执行计数，不能包装成成功率泛化置信区间。
4. E014/E015只在同一固定外生配置下替换释放语义，可作该模型实例内部的确定性对照。它不估计物理政策的因果收益，因为instant本身改变可实现资源约束，且没有应用校准或强基线比较。
5. 模型文档的条件性δ完成时间界要求单worker、固定共同顺序、后续不再取消/改路由/复制、无竞争网络或固定相同输出延迟，并为分析保留潜在服务而不deadline删除。C01实际启用deadline清理；不能直接将Case2不存在的B完成时刻代入该定理，亦不能由有限测试“验证”一般证明。
6. 模型文档已有的取消开销先验意味着这些手算现象不是创新证据。保留的负面知识是：取消不应凭空返还历史服务；自然完成可免除专属cleanup；通知前与通知后无效CPU必须分开；排队取消可以零执行但历史字节仍在；简单模型修正本身不足以成为新算法/论文贡献。没有未来应用/新颖性证据时，不能靠扩大仿真器或造更紧期限继续推出科学结论。

## 报告一致性提示与未审批结论

`SIMULATOR_VALIDATION.md` 仍写“NOT YET EXECUTED”，且模型报告含DESIGN ONLY/未来128集文字。它们保留了执行前状态，可用作预注册/审查历史，不能当作C01执行后的最终结果状态；应由文档所有者将其与C01已执行的原始证据明确区分。分析者未改这些文件。

本报告仅提供证据核对与外推限制，没有批准 H-CON-1、L4研究主张、论文GO或下一轮实验。后续是否有值得研究的剩余问题，应由独立评审及Director结合文献和应用证据决定；本次固定正确性通过不自动触发该判断。

## 独立快照报告完成后的准备失败补记检查

以上33单位与1.537069秒结论严格针对首次独立读取的 `work/final_reliability_snapshot`，不覆盖后来补入的历史准备调用。Director随后告知一次遗漏的更早准备失败，并允许读取最终输出项目的补记。本人读了 `outputs/Offloading_TMC_Research/logs/preparation_failure_0001.json` 与最终 registry 的末行，并以shasum核对该日志SHA256为 `99281f4cb8421a9317c6d8c1b727cd94464bbebfcb4dd00d37b4fbdf7cc1b577`，与新增行 raw_hashes 一致。没有修改任何旧记录。

补记 ID `PREP-0001-missing-runner`、状态PREPARATION_FAILED、单位1、observed_tool_session96861、exit_code2。日志保留的输出是Python无法打开尚未部署的 `scripts/run_experiment.py`，没有运行实验child或simulation；精确发生时间未知，只登记UTC界[2026-12-03T13:07:16Z, 2026-12-03T13:16:15Z]。这是一条事后恢复记录，本人没有取得并重放原session，不能独立补造时间、当时CPU、RSS或wall。

因此最终保守账应写 **34单位=快照33+准备失败1**，controlled launches仍为10；原10run测得CPU合计仍是1.537069秒，另有未计量的准备调用CPU。补记的10秒是保守预算预留，**不是测量值，也不是已证明的实际CPU上界**。可以将11.537069秒称为“已测CPU+未知准备失败的10秒预算预留”，不能称为全部实测CPU或严格资源消耗上界。准备阶段的shell/传输/分析等其他未计量费用也不能藉此变成已审计总CPU。最终registry这项cpu_seconds=null的语义应保留，不能当成实际0秒。
