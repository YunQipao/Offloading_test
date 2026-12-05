# V6最终裁决

实际MLP与3个PPO80训练及110普通评价已完成；当前方法NO-GO晋级，广义A-QN1 INCONCLUSIVE/非活动归档。无GO-CONFIRM/GO-SCALE，封存确认未打开。详细完整矩阵、原始证据路径与局限见[V6_REPORT.md](V6_REPORT.md)和research/v6/{learned_results_analysis,final_value_review_a,final_reliability_review_b}.md。

以下保留早期预登记/源码/运行中记录，未执行等字样为当时状态。

---

# V6 运行阶段冻结评价

预登记110普通单位：6正确性+1成本诊断+12数据生成+32实际时钟成熟基线+16固定时钟结构对照+20离线准确性+8MLP下游+3统计D/DEV1下游+12PPO下游。三个80episodePPO与固定20epochMLP均已完成；当前67普通单位、9训练启动、6逻辑配置、242训练episode、123550训练交互。43项评价尚未执行，48项确认预留继续封存。

评价顺序在任何学习性能结果产生之前一次性冻结于logs/v6/V6_LEARNED_EVALS_1.json：先20离线评分，后23物理评价按固定字符串哈希产生的种子置换。所有场景/种子/方法仍是原预登记单元，无自适应剔除、补选或最好检查点挑选；不同方法每次新建隔离进程，额外模型冷加载单独计时，物理评价用ACTUAL_WALL。

MLP:首个训练seed在A-D×2开发流；PPO:三个训练副本在A-D×DEV1；MEAN/EWMA/RIDGE下游仅D×DEV1。三PPO副本同时改变初始化与训练轨迹，不是纯初始化方差。离线5预测器在4独立准确性轨迹全部评价。已见开发条件不充当确认条件。模型、归一化、输入哈希、12项PPO评价配置和9字段完整来源由独立A/B精确审查；实际源码加载时继续检查final/evidence_only，不能用探针模型。

预登记评价依据是全任务流时间、配对性能/开销、强对照及明确适用条件；无统一百分比获胜线。短时CPU计时可能为零或量化，不能据此宣称零推理CPU；整体CPU以wait4为准，物理控制代价使用实测wall。没有完整因果最优参考，也没有部署或跨分布证明。以下保留早期计划及冻结历史。

---

# 恢复科学实验预注册（计划，源码/配置审批待完成）

历史C01计划保留research/history/recovery_20261203/EXPERIMENT_PLAN.md；不重复运行既有设施检查，不将其计为本轮科学证据。独立A给I0-A/B2-B2 GO-EXPLORE，资源B给固定保守核账GO，精确源码/config科学启动仍待独立B。

首轮最多24实验计费单位：每题3个在结果出现前固定的外生环境×4方法，每次一个方法在一个环境的最终评价，使用独立ID/immutable原始目录。算法内部解析搜索/DP transition计计算状态和真实CPU，不当独立统计重复；禁止额外隐藏环境/seed调用。可先执行A的12单位，B若未能正确实现则继续REVISE，不堵住A或伪称全部24已运行。

I0-A采用engineering spec所列全已提交batch、整对象共享上行、FCFS、local+两edge的E1子模型；完整异步/ACK区间未测试。基线必须有同信息arrival-aware rolling greedy，不让旧标量弱实现充唯一对手。B2-B2需先冻结因果观测/丢包先验/ACK与ready时序/恢复动作；源码未完成不得批准。若参考为未来全知，只作理论界，不能冒充因果DP。

主指标及停止分流见HYPOTHESES.md；少量合成fixture不报置信区间、p值或现实发生率。完整参数/政策选择、schema/代码hash将在launch前冻结于configs，任何变化在结果前备案；旧15/20%门槛不倒灌Gate1，新标准也不回写旧结果。

资源：继承34/200单位，CPU暂扣69249.495351秒（含容量包络，非实测），剩约76.764核时；仍原期限12-06 13:07:16Z。每次1逻辑核、128–1024MiB AS、独立venv，精确state/config/code白名单、flock、fresh资源检查、CPU/wall限制、single-process和线程上限保留；无GPU/付费API/系统修改。所有失败、超时、未知状态照记，不扩预算。

B首次执行前修正：原instant receipt版本从未执行B；正时长source22ea4209已独立B重审GO，发送[t,t+1)后收齐，ACK+2，实际app start/finish+2。3场景保持首次冻结不变，4方法中last-block因singleton与criticality相同，明确仅3不同规则、不当独立复现。固定2等权隐藏情景、不同history的belief可不同，reference优化先验期望不保证逐realization最优。


## 已执行与下一轮待审（不回改旧判据）
首24已完成并独立分析，累计58units。A下一作者稿research/recovery_A_e2_proposal.md申请32units（8新契约E1检查+6onlineepisode×4policy）。先源码/配置/hand预期审查，未开Gate不执行；没有重复C01。B rev2、quota提案均未批准运行。运行上限/截止/资源锁/测量/append-only不变。


## 32单位实际执行完成
先8E1后D8/H8/N8，所有SUCCEEDED且同source/codehash。累计90/200单位；独立分析否定自动Gate2。新Brev2待独立精确审批，未经审批不执行。


## B2-B2最后实质修订：rev2/2首次执行前冻结
独立A/B批准source d0ab6493与12精确配置。对象包数(3,1,1,1)，多块收齐，单次最终任务C计费，因果belief两次发送lookahead+固定normal尾，对手全恢复优先/最后缺块优先/同信息全因果参考。旧one_step两点失败永久保留。R2-D2为结果启发的明确结构诊断（ACK+4、发送空档、burst），非真实常见频率，不回改原D2，不把多个改变归成单因果。只12新E1单位、无额外realized重放/隐藏执行。
原预注册kill保留：候选须在D1/D2至少一点的prior期望ΣC严格胜两normal中较好者，N0不能退化；仅选中branch胜不算。参考150000唯一belief/horizon48超限PARTIAL，失败计费即停。不再允许第3次实质修订。模型转移是规划计算，唯一execute为actualbranch1次。prior预测预热cache，decisionCPU不是冷启动延迟，报告全process/priorCPU。
运行前同意资源代理60CPU秒/75wall秒/512MiB，所有policy一致、1核串行、GPU0；理由150k嵌套Pythonbelief缓存可能先碰256MiB，不改scientificpayload/statecap/horizon，未发生运行失败后追加资源。资源仍远低原8CPU16GB，最坏720CPU秒在剩余预算内。精确confighash及补充审查见research/B_rev2_final_config_manifest.json、reviews/recovery_B_rev2_model.md。


## B强简单挑战6单位（待精确审查）
两SRPT/totalwork基线固定原R2三个case、seed/prior不动，每个1actual执行，合计110→116。只改变baseline policy，不重跑原12、不加cases、不调weights。比較prior以及actual/开销，保留胜负边界；若成熟简单机制全面达到或优于candidate停止其扩张；若仍有结构差，只建议独立确认/分析，不自动Gate2。实现与精确config先由独立B审核；代码adapter不改候选、不是第3修订。


## 封存独立条件提案（未开跑）
独立Designer不读任何结果，从固定seed202612031..34生成CPU vectors[2,2,4,4]/[3,4,4,4]/[1,4,2,1]/[3,2,1,3]，dense单loss、dense双loss、plannedgap、无loss四类型。24=4×6方法，原候选/基线/动作/CPU纪律/对象结构不变。新strict case whitelist harness而非修改方法、仍E1，待A/B与资源门。当前116，若全执行则140/200，不另造seed找优势。


## 恢复最终检查点（2026-12-04）
24封存确认已完成，当前累计140/200，无活动/待运行配置。恢复目标达到限定研究候选，停止自动追加实验；剩60/原截止不重置。任何后续必须新冻结主张、强近邻/成本/失败判据与精确code/config审查，先执行SCALE-PLAN的零实验分析。


## V5 P1 prefix retry and prospective E2 amendment (2026-12-04)
Raw `20261204T101108-2313cd18` completed all40 required jobs: mean13710.2 synthetic ms, end29007ms; CPU66.153053s/wall66.595771s/RSS104820736B. 38 jobs stayed local and2 used edge3. This is one already-seen development cost diagnostic, not comparative gain or independent confirmation. The previous failed run remains preserved and its partial lower bound cannot be ranked against this completed mean. Controller cost dominated admissions: summed local creation-to-ready512846job-ms.

Independent A/B adequacy review requires essential cheap ALL_LOCAL and AVG_QUEUE_EFT in addition to SEPARATE/MATURE_CALENDAR/ACTION_CONDITIONED_PREDICTOR_ZF. EPA1 prospectively reserves10 practical cells (5families×2 unopened exploration streams); at most10 matched hypothetical fixed5ms cells only after complete practical raw review and a separate conditional release. Fixed costs use fresh-state causal4+1ms stages and cannot rescue a failed practical net-benefit claim. Seeds stay closed until five-family source/design freeze and independent reviews. Each cell is1 physical call/1unit, failures included. No fitted model, training, new original algorithm or scale/confirmation gate has been approved.

Budget now157/200,43remaining including16reserved confirmation; measured controlled CPU286.250966s. Historical69248s capacity envelope remains explicitly unmeasured. Latest separately timed raw-analysis CPU0.028388s is charged once; accounted total69536.133092s. Exact E2 execution gates remain CLOSED.
## V5 final checkpoint — 2026-12-04

COMPLETE rows1-10 ACTUAL and separately gated11-20 FIXED, all20attempted/SUCCEEDED. Structural diagnosis was preregistered before seeds and released after fresh raw-firstA/B, not to rescue practical failure.177/200,23remain=16reserved+7nonreserve; all gates CLOSED. No fit/learning/extra method/confirmation. C-WSC12-unit fair initial plan cannot fit7nonreserve; no reserve borrowing or old-plan auto-run.

Earlier entries above are preserved history; old launch plans do not authorize new calls.
