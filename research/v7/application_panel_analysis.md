# V7 应用面板：28 次开发诊断（离线分析）

结论：28/28 唯一记录全部完成 200 个任务，任务流积分、精确 reward 和执行计数一致；未发现目标失败或删失。MobileNet 上成熟 AVG_EFT 的 M0/M1 均在两个世界优于 ALL_LOCAL，但 M1 并非稳定改进；Gray 保留清晰负对照：ALL_LOCAL、AVG_EFT×2、SEPARATE×2 五个组合完全同值且全本地，忽略完整通信成本的 CPU_ONLY 显著更差。此处没有新方法、训练、确认或阶段批准。

## 核验与配对

输入为 manifest 指定 28 个 run ID 的 receipt、result、full_result 和 private physical_config_recipe。每 app/seed 的七组合 private recipe hash 与 canonical physical config 完全一致，四世界独立列出；没有重采样、物理运行、导入模拟器或访问 sealed/reserved。每条检查逐项保存于 summary JSON。source hash 全部相同：`9bef0ae7e26b00b71c8eccda2a384de2c3f04e46660345fc5d38f982bd88ef89`。本地源文件/输入文件逐一与 receipt 哈希核对，88 个唯一文件核对：除 scripts/v7_application_benchmark.py 当前本地文件外均匹配（该文件 receipt=98995b068e1a75c4f8fe71542e832c076b5127e5121ca3fc1014a52f0fbe596c；当前=cfb212e4144693bf00fb8374314714e37334e261900159756959d867e576ac4b）。已另核实际归档恢复的历史源 snapshot `research/v7/source_snapshots/application_benchmark_98995b068e1a75c4f8fe71542e832c076b5127e5121ca3fc1014a52f0fbe596c.py.txt` 的SHA与全部28 receipt一致。独立逐行差分仅为rho合法保护由.6扩至前瞻固定(.2,.6,.9)，未改actor/physics/目标。当前live不等于历史raw；历史版本由该实际归档snapshot复核，未重构源码或修改raw；全部 28 ID 的 registry 含 SUCCEEDED，registry、manifest、原始四文件和参考报告 SHA256 见 JSON。

完整性并不要求 invocation=commit：12 条轨迹在最后一次调用的付费控制阶段已经完成全任务，末调用 committed=false，没有 validated_action；已保留并按实际调用/实际提交分别核对，属于终止语义而非失败。所有已提交决策遵守 fixed4+1ms。未发生模拟目标失败；离线分析首次脚本误假定末调用总有 validated_action，抛 KeyError 后修复，未影响 raw、未运行目标。

## 全策略结果与真实上传

S1=710201，S2=710202；J 为 200 个 required job 的 mean usable-result flow ms。路线列为 Local/E1/E2/E3 **任务数**（除以200即比例）；正 payload 为有真实正字节的任务数。竞争列 P/H/W：公开候选>=2 的决策数 / command ACK 已收且 payload 未完的物理集合>=2 的 invocation 数 / 保守证据窗口数。W 要求完整10ms窗口内至少两任务都已经收到 command ACK 且到窗口结束仍未上传完，并有其中一任务实际上传正字节；不是两个上传同时占用无线电。

| 应用 | 世界 | 策略 | J ms | 路线 L/E1/E2/E3 | 正payload任务 | P/H/W |
|---|---|---|---:|---|---:|---|
| MOBILENET | S1 | ALL_LOCAL/M0 | 93.990 | 200/0/0/0 | 0 | 0/0/0 |
| MOBILENET | S1 | AVG_EFT/M0 | 84.480 | 128/5/23/44 | 72 | 60/58/19 |
| MOBILENET | S1 | AVG_EFT/M1 | 85.335 | 130/5/21/44 | 70 | 66/62/18 |
| MOBILENET | S1 | CPU_ONLY/M0 | 125.240 | 170/4/5/21 | 30 | 164/164/136 |
| MOBILENET | S1 | CPU_ONLY/M1 | 124.195 | 170/7/14/9 | 30 | 158/158/129 |
| MOBILENET | S1 | SEPARATE/M0 | 89.890 | 125/5/22/48 | 75 | 96/90/40 |
| MOBILENET | S1 | SEPARATE/M1 | 88.735 | 128/6/19/47 | 72 | 89/79/31 |
| MOBILENET | S2 | ALL_LOCAL/M0 | 94.795 | 200/0/0/0 | 0 | 0/0/0 |
| MOBILENET | S2 | AVG_EFT/M0 | 88.465 | 134/5/24/37 | 66 | 69/65/23 |
| MOBILENET | S2 | AVG_EFT/M1 | 88.980 | 140/5/19/36 | 60 | 59/58/20 |
| MOBILENET | S2 | CPU_ONLY/M0 | 125.945 | 170/8/7/15 | 30 | 165/164/136 |
| MOBILENET | S2 | CPU_ONLY/M1 | 126.650 | 169/7/9/15 | 31 | 168/167/140 |
| MOBILENET | S2 | SEPARATE/M0 | 92.270 | 133/4/20/43 | 67 | 82/81/29 |
| MOBILENET | S2 | SEPARATE/M1 | 92.060 | 132/4/21/43 | 68 | 88/87/34 |
| GRAY | S1 | ALL_LOCAL/M0 | 19.415 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY | S1 | AVG_EFT/M0 | 19.415 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY | S1 | AVG_EFT/M1 | 19.415 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY | S1 | CPU_ONLY/M0 | 182.665 | 184/3/5/8 | 16 | 370/370/355 |
| GRAY | S1 | CPU_ONLY/M1 | 173.450 | 184/3/5/8 | 16 | 345/345/330 |
| GRAY | S1 | SEPARATE/M0 | 19.415 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY | S1 | SEPARATE/M1 | 19.415 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY | S2 | ALL_LOCAL/M0 | 19.630 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY | S2 | AVG_EFT/M0 | 19.630 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY | S2 | AVG_EFT/M1 | 19.630 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY | S2 | CPU_ONLY/M0 | 206.160 | 184/3/5/8 | 16 | 411/410/396 |
| GRAY | S2 | CPU_ONLY/M1 | 216.720 | 184/3/5/8 | 16 | 454/454/439 |
| GRAY | S2 | SEPARATE/M0 | 19.630 | 200/0/0/0 | 0 | 0/0/0 |
| GRAY | S2 | SEPARATE/M1 | 19.630 | 200/0/0/0 | 0 | 0/0/0 |

MobileNet AVG_EFT/M0 相对 AL 在 S1/S2 分别减少 9.510/6.330ms；M1 分别减少8.655/5.815ms。SEPARATE 也优于AL但弱于AVG_EFT；CPU_ONLY 在两个世界更差。不能仅挑 CPU_ONLY 作为成功参照。Gray 的成熟通信感知规则没有产生上传竞争，CPU_ONLY 虽有真实竞争但其超大结果通信代价不能转化成有价值的新方法机会。

## M1−M0：闭环差异

位置算法相同并不意味着最终位置相同：上传改变后续报告与位置选择。下表保留逐任务 placement 差异；除 Gray CPU_ONLY 恰好位置相同外，其余正负效应不能解释成固定位置下纯上传顺序因果效应。

| 应用 | 世界 | family | ΔJ ms (负值有利) | 位置不同任务 |
|---|---|---|---:|---:|
| MOBILENET | S1 | AVG_EFT | +0.855 | 12 |
| MOBILENET | S1 | CPU_ONLY | -1.045 | 35 |
| MOBILENET | S1 | SEPARATE | -1.155 | 53 |
| MOBILENET | S2 | AVG_EFT | +0.515 | 35 |
| MOBILENET | S2 | CPU_ONLY | +0.705 | 27 |
| MOBILENET | S2 | SEPARATE | -0.210 | 17 |
| GRAY | S1 | AVG_EFT | +0.000 | 0 |
| GRAY | S1 | CPU_ONLY | -9.215 | 0 |
| GRAY | S1 | SEPARATE | +0.000 | 0 |
| GRAY | S2 | AVG_EFT | +0.000 | 0 |
| GRAY | S2 | CPU_ONLY | +10.560 | 0 |
| GRAY | S2 | SEPARATE | +0.000 | 0 |

AVG_EFT 的 M1 在两个 MobileNet 世界均略差；SEPARATE 的 M1 均略好；CPU_ONLY 跨世界变号。Gray CPU_ONLY 的 M1 也一好一坏。世界是诊断复本，任务共享队列和资源，不能把200任务当独立样本构造置信区间；此报告不池化依赖任务、不提供虚假CI或稳健统计结论。

## 各世界匹配下界

使用本世界记录的 configured actual_work_ms 的十进制精确 Fraction，未复用 cost-probe seed 下界。物理松弛为 min[w/.25, b/R+b/F+w/s+o/F+o/D]；R=5000/7500，F=125000，D=12500，s=.625/1/1.5。协议松弛按参考报告已核验公式：B=10ceil((r+2)/10)，本地 B+7+ceil(w/.25)−r；远端 B+15+ceil(b/R)+1+ceil(b/F)+1+ceil(w/s)+ceil(o/F)+1+ceil(o/D)+1−r。每段分别取整，包含描述符、binding4+1、grant、ACK、下一上传决策格点及完整输入/结果路径；忽略竞争/排队/额度/报告等非负延迟。

| 应用 | 世界 | 物理LB ms | 协议/格点LB ms | 本地协议LB ms |
|---|---|---:|---:|---:|
| MOBILENET | S1 | 33.096537938 | 61.385 | 93.990 |
| MOBILENET | S2 | 35.910820458 | 64.240 | 94.795 |
| GRAY | S1 | 4.726695032 | 18.405 | 18.405 |
| GRAY | S2 | 4.726695032 | 18.605 | 18.605 |

所有28完成轨迹均不低于其世界协议LB。MobileNet 两种独立逐任务松弛均选 E3，Gray 均选本地；这不是共享资源下的可行联合调度。LB 差距不是可利用余量，不证明最优因果方法能回收差距，也不是中等规模最优解。Gray 本地协议LB与AL仍有约1ms差，不能因此声称全局AL最优。

## 实测决策成本（原始 ns）

记录 wall_ns/cpu_ns 对应 snapshot/policy/schema 块；late_validation_* 单列。JSON 给每条轨迹 n/sum/mean/median/nearest-rank P95/min/max；下表为同 app/family 轨迹**各自均值的范围**与块最大值（ms），不做跨世界统计。

| 应用/family | wall均值范围 | CPU均值范围 | wall最大 | late wall均值范围 |
|---|---:|---:|---:|---:|
| MOBILENET/ALL_LOCAL | 11.5585–11.5631 | 11.2559–11.6301 | 30.4785 | 0.0278–0.0284 |
| MOBILENET/AVG_EFT | 13.7413–14.1323 | 13.6159–14.1151 | 35.7209 | 0.0374–0.0389 |
| MOBILENET/CPU_ONLY | 13.9679–14.5336 | 14.0346–14.5090 | 36.5966 | 0.0342–0.0349 |
| MOBILENET/SEPARATE | 14.2618–14.7705 | 14.0691–14.8057 | 38.7604 | 0.0376–0.0397 |
| GRAY/ALL_LOCAL | 14.4467–14.5314 | 14.5998–15.2598 | 22.4847 | 0.0614–0.0617 |
| GRAY/AVG_EFT | 14.8384–15.0027 | 14.3964–15.1823 | 23.1235 | 0.0604–0.0620 |
| GRAY/CPU_ONLY | 19.0394–19.1510 | 19.0360–19.1609 | 60.3595 | 0.0302–0.0306 |
| GRAY/SEPARATE | 20.6849–20.8869 | 20.1276–21.6654 | 31.5978 | 0.0605–0.0630 |

snapshot/policy/schema 块均值约11.56–20.89ms，高于声明的4ms固定第一阶段，且存在更长尾部；不能据 fixed-clock J 宣称 ACTUAL_CLOCK 净收益。late validation wall 均值约0.028–0.063ms，但 CPU 记录有大量0与约4ms量化值：零不等于没有CPU开销，wall与CPU差异不能机械解释为算法精确时间。共232 次 proposed 与 validated action 不同，必须保留付费新鲜状态验证。runner receipt 的 measured_target_cpu 是整个目标过程（含仿真、轨迹和序列化），不能充作 controller latency；本报告也不把它扣进单决策收益。

## 给 Director 的机制问题与门证据

已提供：完整排空、精确积分、四世界同配置配对、成熟强参考、真实正payload与物理竞争、负对照、matched LB、记录成本。其余问题应由独立 gate review 处理，本分析不签发 BENCHMARK-READY 或 route/training批准。

1. MobileNet 的真正机制空间应解释 AVG_EFT 优于 AL 后仍存在什么可证因果机会；不能因松LB差大或 CPU_ONLY 差就认可新方法。
2. 相同 location scoring 下 M1 改变位置；若要主张纯上传机制，需预注册并审查适当固定位置/匹配信息对照，当前28仅为闭环比较。
3. Gray 是通信成本负对照，应保留全本地同值；不能强造上传胜利。
4. 固定4+1与实际决策块成本显著不同，正式路线应包含适当成本模型与开销，而非从该表直接宣布实际净收益。
5. 两世界、单host实测需求及synthetic resource/radio law不足以支持部署频率、泛化、独立确认或投稿准备结论。

## 来源与分析CPU范围

机器可读完整结果：`results/v7/processed/application_panel_summary.json`。四类 raw 文件逐run SHA、receipt source manifest/input hashes、registry SHA与状态、四世界recipe身份、每任务LB与每轨迹成本统计均保存在其中。独立公式来源：`research/v7/application_reference_design.md`；无额外外部事实或引用。

三次成功只读分析区间 process_time_ns 分别 1,569,858,000、1,535,316,000、1,564,766,000（合计4.669940s）；从标准库导入后到读取/校验JSON、Fraction界与报告数据组装为止。第二次修正的是过于保守且恰被5ms偏移切碎的正payload竞争窗口判据，没有改变raw或J。第三次将物理eligibility严格收紧为command ACK已交付（依据_kernel._eligible的grant_ready），表中竞争计数保持不变。先前失败分析与探索检查CPU未计时；此数不含解释器/import、最终序列化/写入、前后检查/写报告、shell/tool/provider CPU，不能冒充whole-session CPU。未运行physical target，target CPU未测而非伪造0。

本次 provenance验证与Markdown数据组装另测 13,107,000ns；范围同样不含最终输出写入，供预算管理员记录部分已测管理开销一次。
