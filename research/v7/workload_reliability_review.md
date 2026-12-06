# V7工作负载可靠性审查与物理问题关闭

2026-12-06，Reviewer B。raw-first读V7_PHYSICAL_API_PAUSE_1/target/result.json，再以纯JSON管理读取raw_trace/full_result/public_records和receipt；后静态读work/v7_workload_proposal.py、handoff及research/v7/application_parameter_evidence.md。没有导入/运行生成器或物理实验，未改被审源/raw，未访问sealed/reserved_confirmation。文献归因按提供的evidence ledger检查一致性，本轮没有重新取得论文全文。

## 真实API/pause问题的限定关闭

**可关闭本fixture范围的真实公共API集成和byte-preserving pause/resume问题。** 独立raw核验：public_records在30ms提出EXPLICIT_PAUSE/null，在40ms提出EXPLICIT_RESUME/job0；对应decision晚验证及实际commit为35/45ms。raw_trace在35..44全部10个network slot均active_payload=None，job0 before/after均9584bytes；45ms实际恢复job0，before9584/after10584，有真实服务增量。不是仅依赖mask或actor口述暂停。

full_result COMPLETE/end346，三任务uploaded_bytes均50000、flow227/276/326，合计829holding_job_ms，mean829/3=276.3333333333333ms。result记录35environment steps、346ticks，receipt SUCCEEDED/exit0、targetCPU0.319819s。receipt所有source_manifest文件hash与当前源逐项吻合。控制/等待/报告/反馈仍由原kernel计入；result中的reward_identity=true来自已审Fraction断言，full_result holding/flow独立一致。此关闭仅为三job固定fixture，不认证所有可达API状态、Linux quota服务、完整模型或BENCHMARK-READY。原core未因本审查修改。

## S/L模型覆盖claim与单位

**有限成本探针科学准入：CONDITIONAL-ADMIT，最多S20×10与L3×2各一个episode，共2ordinary/0CF、0训练。** 只测构造/合法actor推进/成本和censoring，不作算法收益或大尺度泛化。建议明确冻结默认rho=.6、variable radio、FIXED_5MS、record_trace=False及两个独立run seed；若Root选择别的已声明rho/radio，须先在精确config记录，不能看结果后换到更有利条件。

work-ms=10^6 modeled cycles：S输入100k/550k/1M decimal bytes，30cycles/bit，对应24/132/240Mcycles，即24/132/240work-ms。speed2是2Gcycles/s有效模型速率，均值132/2=66ms。L 7/7.5/8Gcycles对应7000/7500/8000work-ms，均值7500/2=3750ms。edge S32/40/48、L5/8/12是有效Gcycles/s，Q50/P100ms给名义.5CPU份额，不能改成“保证最低服务”或物理单核GHz。此单位换算未发现因1000或8造成的错误。

## 对照参数evidence：必要限定

现实现是**新的已声明合成子集**，不是原evidence表分布复现：S采用固定30cycles/bit且大小/工作耦合，原ledger提议independent10/30/50；L大小和工作配对，原ledger提议独立；jobs/user从20减S10/L2；生成器用stagger+bounded periodic jitter而非ledger举例的独立renewal；radio改40/60Mbps per-user full-airtime并共享串行radio，不是原表100/300/600或20/80Mbps稳定总吞吐。handoff对这些差异坦诚，因此不以“未复现文献分布”拒绝成本探针，但报告/配置必须保留差异，不能沿用表中聚合offeredload结论而忽略新规模/网络。

result ceil(input/3)仍是通用合成return stress，不是RGB实测应用；不要从文献范围推导真实部署频率、移动/边缘硬件比。无需为了成本probe先完成完整TMC创新或应用测量，但本probe不能关闭真实应用校准问题。

## Arrivals、公开信息与hash

IA=E[W]/2/rho，正确定义per-device名义应用负载，不含report CPU；finite stream、jitter和截断首release不保证实测rho恰等声明值。stagger<IA、最后ordinal n-1、jitter<=.05IA，因此所有release<(n+.05)IA；deterministic arrival_window=ceil((n+.05)IA)+1保守覆盖，不取future sampled max，未泄漏future realization。tagged RNG中release/mark/phase/radio各key分离，未发现动作反过来改变外生path的通路。

law只含分布/参数/确定支持上界，不含future releases、sampled work列表、radio series、seed或phase realization。实际job estimated=actual是该coupled deterministic-mark模型的明示设计，descriptor到达后实际work因此可知，不应以后称隐藏随机工作。public law的v6 hash在加入v7_model_sha后计算，满足旧validate_public_law对除自身v6 hash外内容的检验；v7_model_sha定义为加自身及v6之前的law内容hash，需在正式文档保留该hash约定，不能直接hash带两hash字段的最终law再期待相等。

## Buffer、path、cap与可执行成本

buffers按finite job总数×最大输入/输出给上限，per-device按jobs/user；足以容纳任一合法路由的全工作负载，不等于主存预分配。jobs_max恰len(jobs)，修复旧40限额。cap是planning horizon而非任意idle下的完成证明；应保留CENSORED/INCOMPLETE_WORKLOAD及unfinished任务，不能当成功mean。浮点drain估计不是数学界，源码也没有以其声称保证。

radio series count=cap//20+1且step20ms，覆盖到cap；variable .2/.6/1的概率.2/.4/.4给stationary mean .68，与constant一致，有限path均值不保证等。最小uplink为5000B/ms×.2=1000B/ms，shared airtime而非每人同时full rate。CPU相位0..99私有，quota/propagation等由旧core提供。

默认rho=.6手算：S IA110ms、arrival_window1107ms，min_route_rate2，drain=200×(240/2+1000000/1000+100)=244000ms，cap499110ms；L IA6250ms、arrival_window12814ms，drain=6×(8000/2+1500000/1000+100)=33600ms，cap90020ms。即使typical actor提前完成，S最坏约499k物理ticks×23workers，Fraction与不断轮询可能昂贵；不把“cap<2million模型ms”当CPU秒上界。数组规模S20×24956、L3×4502个radio数，buffer字节不是内存数组。record_trace=False对成本probe必要，事件上限在这两个固定规模看得出足以覆盖每tick worker/network审计，不靠eventcap充当计时器。

## 最便宜验证与当前阶段决定

允许Root把generator移入正式路径后，分别封一个S20×10和L3×2的固定source/input/config/seed与合法公共actor、单核1GiB，建议每case不超过90CPU/120wall，先扣各1ordinary，wait4计费/失败保留，不复用已有run ID；先S结果可看成本/错误但不可据收益调参，两case成功失败均计入2units。当前仅work proposal和handoff，不存在已审workload运行入口/固定actor/operation封装；因此这是**生成器与2unit成本scope准入，实际启动仍须精确entry/config/wrapper静态审查**，不能拿现有public/anchor/physical operation传任意argv启动。

必须输出full physical config/hash、完整flow/reward/censoring/required-count、实际eval steps/ticks/location/upload/no-controller推进、CPU/wall/RSS和原始失败；构造时成本也在target内计量，禁止先在未收费父进程生成再假称便宜。不授权users50/jobs30、更多rho/seed/baseline、训练、M2或收益排名。当前没有发现阻断上述两个有限成本probe的生成器错误；无限等待/长cap成本风险由显式超时与失败收费解决，而不是假定已测成本。

## 最终入口/spec/wrapper静态复核：具体两probe放行

后续读取正式simulator/v7_workload.py、scripts/v7_workload_cost.py、两个workload_cost_{S,L}.json及当前完整v7_run_single.py，并查SimpleController.ALL_LOCAL的_ingest、__call__和返回路径。cmp证实正式generator与前轮proposal逐byte相同。没有运行任何生成器/episode。

**GO-COST-PROBE：允许V7_WORKLOAD_COST_S_1、V7_WORKLOAD_COST_L_1各一次。** S20×10、L3×2，rho=.6，seed分别710010/710011；variable radio、FIXED_5MS、record_trace=False；唯一actor ALL_LOCAL，0CF、0training，每run1ordinary，合计2ordinary。Root报告当前186ordinary，完成后若无其他费用应188/600，150confirmation reserve继续保留。不授权额外seed/策略/规模/训练。

入口在受限target内build并写physical_config，故radio数组生成与序列化计入targetCPU/RSS；同一seed新V6Stepper一次start，全部required任务推进到COMPLETE或truncated，不按完成子集删任务。full_result在科学断言前保存；COMPLETE、per_job==users×jobs、精确-reward×N==holding均检查。若censored，保存full_result后assert失败和非零退出，而不是产生PASS/伪mean。结果schema与wrapper读取计数字段一致。ALL_LOCAL返回所有新描述符绑定0、uplink None，故upload_proposals=0硬编码对该固定actor成立；不是对任意后续策略可复用的计数实现。actor只摄取公开obs，其旧main-law-v1版本门与本兼容law一致；本轮无旧算法救援/调参。

wrapper workload_cost固定family S/L并生成固定required输入路径，固定-m scripts.v7_workload_cost requiredspec outtarget，精确输入SHA与source manifest审查，90CPU/120wall/1GiB/单核，锁/重复防护/预扣/失败收费/wait4/尾预留沿用已审流程；成功实际evaluation计数聚合，不占training starts/configs。ordinary costprobe的失败计数未知仍须标未知、不补0、不静默复跑。本次未发现阻断缺陷。Director需生成两个run_id外层config与approval并封存本次hash后执行，本报告不是解除任意hold。

静态hash：

- simulator/v7_workload.py：c47ac0a54cf81e782f96a7efc0aaaf38e0e113f62a26687a103ac54da566e053
- scripts/v7_workload_cost.py：55f395945c4ba6431461bd0f3863045a13a12094a3782e2ba4d5d83cea7aaa73
- scripts/v7_run_single.py：111948b77caa6ad88cde93b19d1393e9a469dabcaa6447cf84ad4b87c7a05e2e
- configs/v7/workload_cost_S.json：f2aff13c25c553d43526e2089ecd20ad7a515aaa35ba071b85a9a4f2f3fbc0e4
- configs/v7/workload_cost_L.json：e527a472577bf53c57d3e949882baacefe16677508b932136e99702373dc8296

下一步raw gate检查全部任务/flow/holding、构造及运行成本、RSS、ticks/steps、exact provenance和失败/censoring。ALL_LOCAL成本不代表remote actor、学习或全E2 benchmark成本；即使两probe成功，也不自动进入大实验或LEARNING/BENCHMARK-READY。
