# V7 负载扩展：56条新增记录与84条完整诊断

56条新增记录全部唯一、成功、完整排空200任务，reward与全任务holding积分一致，全部执行计数通过核验。结合原28共84条，覆盖2应用×3个预先冻结rho×2开发世界×7成熟组合。原28报告和JSON保持原样；本报告新增解释与对照，不作阶段批准。

MobileNet 的 AVG_EFT 在低/中负载两个世界优于 ALL_LOCAL，在重负载两个世界均略差于 ALL_LOCAL。Gray 在三个负载下始终有五个组合全本地同值，CPU_ONLY明显更差。负载反转说明成熟参照的优劣依赖当前环境，不能把事后各格最优策略拼成已经可部署的因果selector，也不能据此证明所有可改进空间消失。

## 完整性、源码与配对

新增56全部检查通过，目标失败/超时/删失为0。37条轨迹有末次未提交调用：任务在控制阶段内已完成；invocation与physical commit分别核对，未伪补最后提交。每app/rho/seed七条private config recipe及canonical配置一致；四种app/rho与两seed共8个新增世界。每个世界独立使用自己的release、work与input/output做Fraction下界，没有复用cost seed界。

实际release archive `/tmp/v7_load56_release.tar.gz` 中每个receipt-listed source逐文件SHA全部吻合，当前本地这些历史文件亦吻合；新增platform文件不在历史manifest，不能据此否定已执行56源身份。全部receipt input哈希核对通过；registry为56 STARTED与56 SUCCEEDED。archive、registry、manifest、raw四文件、source与input哈希保存在JSON。原28driver为98995…，新增56为cfb212…；已知差别仅前瞻rho守卫，原28历史snapshot与报告继续保留。

## 全84条J技术表

每格为 S1/S2，S1=710201、S2=710202；单位为200 required jobs的mean usable-result flow ms。每世界为复本，200共享资源任务不能当独立统计样本；跨rho还复用了keyed marks与seed，也不能伪装独立世界。无CI、无任务池化。

| 应用 | rho | 组合 | J S1 / S2 ms |
|---|---:|---|---|
| MOBILENET | 0.2 | ALL_LOCAL/M0 | 94.055 / 95.145 |
| MOBILENET | 0.2 | AVG_EFT/M0 | 77.275 / 81.870 |
| MOBILENET | 0.2 | AVG_EFT/M1 | 77.095 / 82.345 |
| MOBILENET | 0.2 | CPU_ONLY/M0 | 162.800 / 181.215 |
| MOBILENET | 0.2 | CPU_ONLY/M1 | 166.185 / 180.535 |
| MOBILENET | 0.2 | SEPARATE/M0 | 80.480 / 85.510 |
| MOBILENET | 0.2 | SEPARATE/M1 | 80.830 / 85.735 |
| MOBILENET | 0.6 | ALL_LOCAL/M0 | 93.990 / 94.795 |
| MOBILENET | 0.6 | AVG_EFT/M0 | 84.480 / 88.465 |
| MOBILENET | 0.6 | AVG_EFT/M1 | 85.335 / 88.980 |
| MOBILENET | 0.6 | CPU_ONLY/M0 | 125.240 / 125.945 |
| MOBILENET | 0.6 | CPU_ONLY/M1 | 124.195 / 126.650 |
| MOBILENET | 0.6 | SEPARATE/M0 | 89.890 / 92.270 |
| MOBILENET | 0.6 | SEPARATE/M1 | 88.735 / 92.060 |
| MOBILENET | 0.9 | ALL_LOCAL/M0 | 95.365 / 95.285 |
| MOBILENET | 0.9 | AVG_EFT/M0 | 96.495 / 96.840 |
| MOBILENET | 0.9 | AVG_EFT/M1 | 97.325 / 97.260 |
| MOBILENET | 0.9 | CPU_ONLY/M0 | 147.135 / 154.860 |
| MOBILENET | 0.9 | CPU_ONLY/M1 | 148.580 / 164.645 |
| MOBILENET | 0.9 | SEPARATE/M0 | 97.720 / 99.020 |
| MOBILENET | 0.9 | SEPARATE/M1 | 98.400 / 97.620 |
| GRAY | 0.2 | ALL_LOCAL/M0 | 18.575 / 18.530 |
| GRAY | 0.2 | AVG_EFT/M0 | 18.575 / 18.530 |
| GRAY | 0.2 | AVG_EFT/M1 | 18.575 / 18.530 |
| GRAY | 0.2 | CPU_ONLY/M0 | 124.765 / 134.250 |
| GRAY | 0.2 | CPU_ONLY/M1 | 125.015 / 131.010 |
| GRAY | 0.2 | SEPARATE/M0 | 18.575 / 18.530 |
| GRAY | 0.2 | SEPARATE/M1 | 18.575 / 18.530 |
| GRAY | 0.6 | ALL_LOCAL/M0 | 19.415 / 19.630 |
| GRAY | 0.6 | AVG_EFT/M0 | 19.415 / 19.630 |
| GRAY | 0.6 | AVG_EFT/M1 | 19.415 / 19.630 |
| GRAY | 0.6 | CPU_ONLY/M0 | 182.665 / 206.160 |
| GRAY | 0.6 | CPU_ONLY/M1 | 173.450 / 216.720 |
| GRAY | 0.6 | SEPARATE/M0 | 19.415 / 19.630 |
| GRAY | 0.6 | SEPARATE/M1 | 19.415 / 19.630 |
| GRAY | 0.9 | ALL_LOCAL/M0 | 20.860 / 20.935 |
| GRAY | 0.9 | AVG_EFT/M0 | 20.860 / 20.935 |
| GRAY | 0.9 | AVG_EFT/M1 | 20.860 / 20.935 |
| GRAY | 0.9 | CPU_ONLY/M0 | 297.770 / 360.440 |
| GRAY | 0.9 | CPU_ONLY/M1 | 303.910 / 377.550 |
| GRAY | 0.9 | SEPARATE/M0 | 20.860 / 20.935 |
| GRAY | 0.9 | SEPARATE/M1 | 20.860 / 20.935 |

低负载 MobileNet AVG/M0 比AL低16.780/13.275ms；重负载则高1.130/1.555ms，AVG/M1高1.960/1.975ms。CPU_ONLY在所有负载都不能替代强参照；不要只挑它制造成功。Gray五个全本地组合包括AL、AVG M0/M1、SEPARATE M0/M1；其上传候选、正payload和竞争均为0。

## 新增56：放置与真实payload竞争

路线为Local/E1/E2/E3任务数，除200即比例（JSON另存比例）；“payload”是实际正字节任务数。P/H/W分别是公开候选>=2的调用数、ACK已交付且payload未完的物理候选>=2调用数、保守真实服务窗口数。W要求至少两ACK-ready任务在完整10ms窗口内均未上传完，且其中至少一任务真实获得正payload；不是两路同时无线传输，也不是从mask或dequeue推断服务。

| 应用/rho/世界 | 组合 | 路线L/E1/E2/E3 | payload任务 | P/H/W |
|---|---|---|---:|---|
| MOBILENET/0.2/S1 | ALL_LOCAL/M0 | 200/0/0/0 | 0 | 0/0/0 |
| MOBILENET/0.2/S1 | AVG_EFT/M0 | 104/2/23/71 | 96 | 36/33/7 |
| MOBILENET/0.2/S1 | AVG_EFT/M1 | 103/2/24/71 | 97 | 35/32/4 |
| MOBILENET/0.2/S1 | CPU_ONLY/M0 | 106/4/15/75 | 94 | 424/424/346 |
| MOBILENET/0.2/S1 | CPU_ONLY/M1 | 108/14/21/57 | 92 | 426/426/343 |
| MOBILENET/0.2/S1 | SEPARATE/M0 | 87/2/30/81 | 113 | 74/67/21 |
| MOBILENET/0.2/S1 | SEPARATE/M1 | 88/2/28/82 | 112 | 71/65/17 |
| MOBILENET/0.2/S2 | ALL_LOCAL/M0 | 200/0/0/0 | 0 | 0/0/0 |
| MOBILENET/0.2/S2 | AVG_EFT/M0 | 112/0/22/66 | 88 | 39/27/13 |
| MOBILENET/0.2/S2 | AVG_EFT/M1 | 113/0/21/66 | 87 | 40/29/11 |
| MOBILENET/0.2/S2 | CPU_ONLY/M0 | 132/3/13/52 | 68 | 439/438/372 |
| MOBILENET/0.2/S2 | CPU_ONLY/M1 | 129/13/20/38 | 71 | 436/435/369 |
| MOBILENET/0.2/S2 | SEPARATE/M0 | 107/0/18/75 | 93 | 66/56/29 |
| MOBILENET/0.2/S2 | SEPARATE/M1 | 107/0/18/75 | 93 | 67/57/28 |
| GRAY/0.2/S1 | ALL_LOCAL/M0 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.2/S1 | AVG_EFT/M0 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.2/S1 | AVG_EFT/M1 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.2/S1 | CPU_ONLY/M0 | 187/2/4/7 | 13 | 278/278/266 |
| GRAY/0.2/S1 | CPU_ONLY/M1 | 187/2/4/7 | 13 | 293/293/281 |
| GRAY/0.2/S1 | SEPARATE/M0 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.2/S1 | SEPARATE/M1 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.2/S2 | ALL_LOCAL/M0 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.2/S2 | AVG_EFT/M0 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.2/S2 | AVG_EFT/M1 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.2/S2 | CPU_ONLY/M0 | 188/2/4/6 | 12 | 343/343/332 |
| GRAY/0.2/S2 | CPU_ONLY/M1 | 188/2/4/6 | 12 | 313/313/302 |
| GRAY/0.2/S2 | SEPARATE/M0 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.2/S2 | SEPARATE/M1 | 200/0/0/0 | 0 | 0/0/0 |
| MOBILENET/0.9/S1 | ALL_LOCAL/M0 | 200/0/0/0 | 0 | 0/0/0 |
| MOBILENET/0.9/S1 | AVG_EFT/M0 | 146/1/14/39 | 54 | 90/88/53 |
| MOBILENET/0.9/S1 | AVG_EFT/M1 | 151/1/10/38 | 49 | 88/85/49 |
| MOBILENET/0.9/S1 | CPU_ONLY/M0 | 163/10/18/9 | 37 | 158/158/126 |
| MOBILENET/0.9/S1 | CPU_ONLY/M1 | 170/9/9/12 | 30 | 149/149/122 |
| MOBILENET/0.9/S1 | SEPARATE/M0 | 148/0/15/37 | 52 | 83/82/41 |
| MOBILENET/0.9/S1 | SEPARATE/M1 | 150/0/12/38 | 50 | 85/84/45 |
| MOBILENET/0.9/S2 | ALL_LOCAL/M0 | 200/0/0/0 | 0 | 0/0/0 |
| MOBILENET/0.9/S2 | AVG_EFT/M0 | 155/1/8/36 | 45 | 85/83/51 |
| MOBILENET/0.9/S2 | AVG_EFT/M1 | 155/1/8/36 | 45 | 86/84/53 |
| MOBILENET/0.9/S2 | CPU_ONLY/M0 | 167/7/10/16 | 33 | 173/173/143 |
| MOBILENET/0.9/S2 | CPU_ONLY/M1 | 172/4/12/12 | 28 | 195/195/170 |
| MOBILENET/0.9/S2 | SEPARATE/M0 | 156/0/10/34 | 44 | 82/80/42 |
| MOBILENET/0.9/S2 | SEPARATE/M1 | 157/0/7/36 | 43 | 73/72/34 |
| GRAY/0.9/S1 | ALL_LOCAL/M0 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.9/S1 | AVG_EFT/M0 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.9/S1 | AVG_EFT/M1 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.9/S1 | CPU_ONLY/M0 | 178/4/7/11 | 22 | 484/484/463 |
| GRAY/0.9/S1 | CPU_ONLY/M1 | 178/4/7/11 | 22 | 531/531/510 |
| GRAY/0.9/S1 | SEPARATE/M0 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.9/S1 | SEPARATE/M1 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.9/S2 | ALL_LOCAL/M0 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.9/S2 | AVG_EFT/M0 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.9/S2 | AVG_EFT/M1 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.9/S2 | CPU_ONLY/M0 | 178/4/7/11 | 22 | 579/579/558 |
| GRAY/0.9/S2 | CPU_ONLY/M1 | 178/4/7/11 | 22 | 640/640/619 |
| GRAY/0.9/S2 | SEPARATE/M0 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY/0.9/S2 | SEPARATE/M1 | 200/0/0/0 | 0 | 0/0/0 |

物理CPU角色数据另逐条存于JSON：local/edge分别保留job/report CPU、occupied slots、positive slots、二者差、量化浪费和throttle；CPU start/complete事件每条均为200。occupied、dequeue/start与正服务不是同一件事：不得把空转/耗尽额度时占位或队列移动直接记为有效计算。bytes_created/serialized、resource_airtime、正payload窗口与实际字节均保留；消息未完全drain不等于required result未完成。

## 新增56闭环M1−M0

相同family的upload规则变化可影响后续reports和placements；以下为闭环比较，不是固定placement纯上传因果效应。

| 应用/rho/世界 | family | ΔJ ms (负值有利) | placement不同任务 |
|---|---|---:|---:|
| MOBILENET/0.2/S1 | AVG_EFT | -0.180 | 3 |
| MOBILENET/0.2/S1 | CPU_ONLY | +3.385 | 73 |
| MOBILENET/0.2/S1 | SEPARATE | +0.350 | 7 |
| MOBILENET/0.2/S2 | AVG_EFT | +0.475 | 6 |
| MOBILENET/0.2/S2 | CPU_ONLY | -0.680 | 61 |
| MOBILENET/0.2/S2 | SEPARATE | +0.225 | 6 |
| GRAY/0.2/S1 | AVG_EFT | +0.000 | 0 |
| GRAY/0.2/S1 | CPU_ONLY | +0.250 | 0 |
| GRAY/0.2/S1 | SEPARATE | +0.000 | 0 |
| GRAY/0.2/S2 | AVG_EFT | +0.000 | 0 |
| GRAY/0.2/S2 | CPU_ONLY | -3.240 | 0 |
| GRAY/0.2/S2 | SEPARATE | +0.000 | 0 |
| MOBILENET/0.9/S1 | AVG_EFT | +0.830 | 18 |
| MOBILENET/0.9/S1 | CPU_ONLY | +1.445 | 21 |
| MOBILENET/0.9/S1 | SEPARATE | +0.680 | 3 |
| MOBILENET/0.9/S2 | AVG_EFT | +0.420 | 2 |
| MOBILENET/0.9/S2 | CPU_ONLY | +9.785 | 28 |
| MOBILENET/0.9/S2 | SEPARATE | -1.400 | 13 |
| GRAY/0.9/S1 | AVG_EFT | +0.000 | 0 |
| GRAY/0.9/S1 | CPU_ONLY | +6.140 | 0 |
| GRAY/0.9/S1 | SEPARATE | +0.000 | 0 |
| GRAY/0.9/S2 | AVG_EFT | +0.000 | 0 |
| GRAY/0.9/S2 | CPU_ONLY | +17.110 | 0 |
| GRAY/0.9/S2 | SEPARATE | +0.000 | 0 |

未出现跨应用/负载/世界稳定的M1优势；负、正、零均完整保留。即使个别Gray CPU_ONLY放置相同，当前比较也不能自动推广成任意策略的一般上传定理。

## 12世界各自匹配的物理与协议下界

沿用独立审查公式：physical=min[w/.25,b/R+b/F+w/s+o/F+o/D]，R=5000/7500、F=125000、D=12500、edge s=.625/1/1.5；work为配置十进制精确Fraction。令B=10ceil((r+2)/10)，local protocol=B+7+ceil(w/.25)−r；remote=B+15+ceil(b/R)+1+ceil(b/F)+1+ceil(w/s)+ceil(o/F)+1+ceil(o/D)+1−r。每段单独取整，包含descriptor、4+1binding、grant、ACK、下一10ms格点、payload、fabric及完整result/downlink；忽略竞争/队列/额度等非负延迟。

| 应用 | rho | 世界 | physical LB ms | protocol LB ms | local protocol LB ms |
|---|---:|---|---:|---:|---:|
| GRAY | 0.2 | S1 | 4.726695032 | 18.575 | 18.575 |
| GRAY | 0.2 | S2 | 4.726695032 | 18.530 | 18.530 |
| GRAY | 0.6 | S1 | 4.726695032 | 18.405 | 18.405 |
| GRAY | 0.6 | S2 | 4.726695032 | 18.605 | 18.605 |
| GRAY | 0.9 | S1 | 4.726695032 | 18.435 | 18.435 |
| GRAY | 0.9 | S2 | 4.726695032 | 18.490 | 18.490 |
| MOBILENET | 0.2 | S1 | 33.096537938 | 61.450 | 94.055 |
| MOBILENET | 0.2 | S2 | 35.910820458 | 64.590 | 95.145 |
| MOBILENET | 0.6 | S1 | 33.096537938 | 61.385 | 93.990 |
| MOBILENET | 0.6 | S2 | 35.910820458 | 64.240 | 94.795 |
| MOBILENET | 0.9 | S1 | 33.096537938 | 62.155 | 94.760 |
| MOBILENET | 0.9 | S2 | 35.910820458 | 64.185 | 94.740 |

新增56各自J均不小于本世界protocol LB。相同app/seed在跨rho的physical LB恰相同是实际work/bytes配对相同所致；release residue变化使protocol LB不同，已逐配置重新计算。Gray低load AL恰等于protocol LB（18.575/18.530ms），因此仅在这两个记录世界、该模型和全任务均值目标下，松弛证书与可行轨迹合拢；不泛化到其他负载或未知世界。其余大gap仍可能主要是松弛弱，不等于可被因果方法回收的headroom，更不代表最佳七规则穷尽了所有策略。

## 实际记录决策成本与fixed-clock局限

JSON逐轨迹保留snapshot/policy/schema的wall_ns与cpu_ns统计及late-validation独立统计（n/sum/median/P95/max等）。下表为每app/rho内七策略×两世界各自均值范围，非独立样本推断。

| 应用/rho | wall均值范围ms | CPU均值范围ms | late wall均值范围ms | 最大单次wall ms |
|---|---:|---:|---:|---:|
| MOBILENET/0.2 | 11.3188–15.8991 | 11.2381–15.7896 | 0.0273–0.0443 | 74.9605 |
| MOBILENET/0.9 | 11.8391–18.2190 | 11.7312–18.0310 | 0.0329–0.0403 | 43.1852 |
| GRAY/0.2 | 12.4371–19.2005 | 11.9112–19.3599 | 0.0323–0.0462 | 54.1953 |
| GRAY/0.9 | 15.8899–24.5035 | 15.9702–24.0405 | 0.0310–0.0787 | 80.9580 |

控制块实测均值普遍超过固定第一阶段4ms；cpu_ns存在量化和0样本，零不能视作无CPU成本。全部J仍是共同fixed4+1合同，不能据此声称ACTUAL_CLOCK净收益。receipt measured_target_cpu是整目标进程，包括sim/trace/输出，新增56合计646.670109s；这是已有运行记录，不是单次controller latency，不将预算累计1419.514289s混入此56或复制扣账。

## 给Director的机制问题

当前证据可支持审查“模型完整、成熟参照有可解释负载差异与负对照、真实上传竞争确实发生”的有限benchmark用途；本报告不批准BENCHMARK-READY、新路线、训练或确认。机制应解释：为何低中load成熟网络感知规则有效而heavy略失利；何种可用证据支持新策略且不会事后择优；控制开销如何进入真实clock；Gray哪些条件已由下界封住、哪些仍未知。没有新方法，不能把通用成熟规则或负载条件本身当原创贡献。

## 来源与部分已测分析CPU

旧28输出SHA在开始分析时读取，写后将再核一致；新summary含全部56原始四文件hash、receipt source/input、registry、archive每文件验证、12世界界和84组合描述。未读sealed，不导入环境、不执行物理模拟或训练、不改raw/根state/预算。首次56分析成功process_time_ns=5,040,643,000，范围从标准库import后至JSON读取、hash、trace统计与Fraction界/报告数据组装；不含启动/import、最终序列化写入、前后工具检查、shell/provider CPU。没有本轮失败分析/目标尝试；准备与最终检查未计时，因此是partial management CPU，不是全会话CPU或伪造targetCPU=0。

archive/provenance/role计数与84条报告数据组装另测process_time_ns=4,206,519,000；本轮已测partial合计9.247162000s。无需重扣已有target CPU；供预算管理员记录一次。
