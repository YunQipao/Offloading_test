# V7 scoped model readiness、下界及单机microbenchmark独立复核

2026-12-06，Reviewer B。先读两个workload target/result原始记录，再读取full_result、physical_config、receipt及当前实际source hashes；后读MODEL_V7具体附记、THEORY V7段与processed bound表，最后静态读RGB proposal/config。仅执行JSON/hash/代数管理分析，没有导入模型、调用generator、运行实验/训练、改源码/raw或访问sealed数据。

## 1. S/L raw与限定MODEL-READY

**GO：MODEL-READY仅限已冻结的E2 ideal-cap S20×10、L3×2、rho.6、variable radio、FIXED_5MS具体envelope，供后续单独审查的benchmark设计使用。** 这不是完整MODEL_V7设计清单全部关闭，不是Linux/应用校准，不是BENCHMARK/LEARNING-READY，不直接授权更多trajectory或训练。

raw独立复核：

|family|任务数|状态|sum flow=holding job-ms|mean model-ms|targetCPU秒|wall秒|peakRSS bytes|
|---|---:|---|---:|---:|---:|---:|---:|
|S|200|COMPLETE|15995|79.975|28.013550000000002|28.1020685210824|87080960|
|L|6|COMPLETE|23087|3847.8333333333335|11.59875|11.677543071098626|45195264|

两family per_job数量与required_jobs精确一致，所有destination=0，receipt SUCCEEDED。result步数S124/1240ticks、L1595/15947ticks；200/6位置proposal，upload0。已审入口保存结果后用Fraction核验-reward×N==holding；raw full flow/holding独立一致。receipt全source_manifest逐文件当前hash无不符。physical config的S cap499110/arrival1107/max realized release1101、radio count24956；L cap90020/arrival12814/max release12179、count4502，符合静态支持边界，未以未来max设置deadline。量级、CPU-ms单位、周期50/100cap、独立key隐私、buffer容量和law hash定义沿用前轮静态复核。

覆盖claim是可执行、完整任务核算且成本受控的**已声明抽象模型**。结合22纯APIcase、三job真实pause/resume及静态核心服务/因果边界审查，足够给这个狭窄E2模型合同准入；成本结果本身不是模型正确性的唯一证据。S已达28CPU秒，不能把它当低于1秒，也不能按小fixture成本估计正式多seed方案。L仅3users，不能用其CPU推断L20users可行。未运行rho.2/.9或constant panel，不能列为已有验证。

剩余空间：全套nearest/strong baseline同信息/同动作对比、性能headroom、训练接口/保存加载/actor-only计时/clone契约仍需各自证据。MODEL_V7旧“not frozen/全部待做”段落应由Director标明历史/当前限定状态；这份审查不修改原文，不能把局部GO解释成未实现clone或ACTUAL_CLOCK已通过。synthetic correlated marks、return=input/3、名义2Gcycle/s、40/60Mbps都是明示模型假设，不是测量发现。

## 2. 理想cap routine relaxed lower bound：独立证明

**GO：理论式和processed两个数字在指定理想单worker条件下有效；不是原创定理或最小服务承诺。**

取Q>0、P>0、固定周期reset，bucket在区间起点不超过Q，每reset至多补回Q；host≤1、单worker且每1ms物理slot服务≤1CPU-ms，无并行核或额外burst credit。在任意长度t的执行区间，完整跨越周期数及两端partial-period使服务不超过一个保守包络2Q+(Q/P)t；同时瞬时上限给service≤t。初始full bucket和首次hidden phase reset可产生额外有限burst，包络的2Q余量已乐观覆盖。报告消耗同一bucket只能减少应用服务，忽略它仍是有效上界。

完成reference work W、速度s需要d=W/s CPU-ms，则d≤t且d≤2Q+(Q/P)t，故t≥max(d,(d-2Q)P/Q)。写作max(d,max(0,d-2Q)P/Q)等价且显式非负。该推导仅必要条件：可用服务可能远小于上界，host=0甚至无有限完成保证。Q/P=.5不是最低服务。bucket重置丢失残余只使供给下降，不破坏上界；粒度取整/报告/等待同理。若host>1、multiworker并行、Linux多CPU残留/silo/hierarchy/额外burst额度或Q/P/phase随时变，必须重新证明，不能照搬min(t,...)。

nonstreaming remote单job必须串行经历input、execution、result，故input/Rmax+executionLB+output/Rdown为flow下界；Rmax取该job用户整个已实现path的最大物理rate是事后乐观信息，任一实际上传不可能快于该最大值。忽略fabric/传播/控制/queues/reports等非负时间只会降低界；local取W/s_local（该local无cap、host1）；各job逐route取min再均值不要求这些relaxed schedules可同时实现，因此仍是所有合法政策的下界。禁止把此max realized未来路径交给actor。

用raw physical_config和Fraction独立重算：S63.03ms；L1346.6666844444444ms，吻合processed表。ALL_LOCAL差额分别16.945ms、2501.166648888889ms，只是该可行策略相对乐观松界的距离：不能推断在线可达收益、M1相对M0机会、最优差距紧致性或某方法必能改进。保留DERIVATION_PENDING历史后可由Director记录本报告已scope review，但不能声称最优因果oracle。

## 3. 可选RGB8→GRAY8单机microbenchmark源码建议

**CONDITIONAL-ADMIT其单microbenchmark scope：1ordinary、0CF、1进程、1warmup+100计时kernel调用，非100独立评价；当前work proposal不是launch许可。** 在单核/1GiB/30CPU/60wall及NumPy已在隔离环境可用、无新增安装前提下，方案没有发现阻断数学/计时错误。需移正式路径、固定operation/argv、spec/input/sourcehash封存并独立审wrapper后方可真正启动。

uint32累加77R+150G+29B最大65280，右移8后uint8不溢出；五anchor输出0/255/76/149/28手算正确。输入921600bytes、输出307200bytes；整数权重近似RGB灰度，明确不是OpenCV bit-exact。每次保留输出hash/shape/dtype并逐条fsync操作记录，失败此前记录得保留；随机输入有seed及最终hash，不是移动影像数据集。100操作与1warmup统计透明，reference_hash由同kernel产生故不能视为全图独立语义oracle，五anchor只证指定算例。

per-call计时含astype/分配/算术，排除imports、输入生成、hash和fsync；全target receipt必须另包住这些成本。逐次fsync可能改变缓存/系统负载，所以这些timings仅描述此测量协议；不能声称冷启动分布、OpenCV优化实现性能、手机/edge比或cycle标定。建议外层receipt保存CPU型号/OS/Python/NumPy版本、可用affinity和实际绑定核、线程环境/频率或负载可读元数据、peakRSS；无需修改全局CPU governor/cgroup。若NumPy不可用则保留失败并停，不自动安装扩环境。

该microbenchmark若通过，只关闭“一台参考主机上这一NumPy实现的准确bytes及实际CPU/wall”证据，不把测得秒数映射成S/L132M或7.5Gcycles，不提供mobile/edge双端校准，更不为真实CFS quota保证背书。最便宜后续验证是这一个有界process，不是进一步扩大应用/负载/训练。

## 单机application job最终实现复核与具体许可

静态读当前scripts/v7_run_single.py与configs/v7/application_measure.json；cmp确认scripts/v7_application_measure.py与前轮已审RGB proposal逐byte相同。wrapper增加application_measure固定requiredspec及-m scripts.v7_application_measure argv，单核/1GiB/30CPU60wall，预扣70CPU秒=30+40管理保护，结束释放70再明确单列10秒未测tail；ordinary先扣1，0CF，未把microbenchmark写入environment_steps。app进程自己在NumPy导入前固定线程变量，包括VECLIB；child清除PYTHONOPTIMIZE，wrapper拒绝优化模式，保留原科学assert。

**FINAL GO：封存本次source/input及精确run config/approval后，允许V7_RGB_GRAY_CPU_1唯一一次，先于L20串行执行。** seed710003，1warmup+100timed calls=101kernel operations，单个microbenchmark计1ordinary/0CF、0training，不冒充100独立评价。失败也收费保留partial operations，不自动重跑或安装包。其PASS只支持一台参考主机上的该NumPy整数实现与准确输入/输出bytes；不扩大为OpenCV bit-exact、移动硬件或S/L workload/calibration证据。

正式app source hash0cb1d206e5e99944e7088dbf7aa84755eb44c26a429e06daa29e7bd402c1222a，app spec hash9c38749dd4903cae7ea120f3d9be0b783b11ecec4a857fcf92ce4e51d9acc411，wrapper hashd941f4c559ec2493220c29391a326b88cd58a7cb074af4b7d29f7d4e14ea2b10。当前spec launchtrue不单独授权执行；Root还须完整manifest/inputs SHA/run config精确封存与新鲜资源检查。未实际执行任何目标。
