<!-- V7-FINITE-EVIDENCE-SUMMARY -->
# V7 已执行证据更新（最终独立审查已签结）

完整有限比较已含ALL_LOCAL、AVG_M0/M1、CPU_ONLY、SEPARATE_M0/M1、开发先验、D自身BC、B两种匹配零残差及候选。全本地在全部已完成ACTUAL候选比较中具有竞争性，未删除。原始方法多为成熟机制适配，非官方代码；不能称完整复现所有最近论文。小规模参考有证书，200任务完整同信息最优缺失。

以下为保留的历史提案、协议及证据。

---

# V6最终运行状态：非活动诊断归档

V6实际比较ALL_LOCAL、AVG_EFT、CPU_ONLY、SEPARATE四种自主实现/成熟机制适配：32个ACTUAL_WALL条件；AVG/SEPARATE另16个固定5ms结构条件。并非任何论文官方代码或完整忠实复现。所有位置策略同一批绑定、可见信息权限、虚拟预约、共同上传规则、FCFS、付费反馈和完成目标。CPU_ONLY忽略传输评分，不是完整对称因素消融。

MEAN/EWMA/RIDGE/MLP使用同一320TRAIN选中路线标签与同一argmin+上传模块。5预测器（含零拟合）×4独立accuracy轨迹共20评分；MLP×8开发条件，统计3种仅D/DEV1；MaskedPPO3独立训练副本×4DEV1条件。所有预登记案例均保留，未删除强全本地/队列/分解/线性预测对照。

当前MLP/PPO没有超过ALL_LOCAL，更未超过各条件最强成熟对照。没有同信息完整精确最优实现，不将基线说成最优。最近TWC混合在线离线预测卸载等完整论文基线尚未忠实复现，若未来主线重开需补齐。

详细完整矩阵、原始证据路径与局限见[V6_REPORT.md](V6_REPORT.md)和research/v6/{learned_results_analysis,final_value_review_a,final_reliability_review_b}.md。

---

以下保留历史阶段记录，其状态不代表当前运行状态。

# Baselines and reproduction status

No official paper algorithm has yet been numerically reproduced. The author repository mwkim00/mec_uara is verified as corresponding to Kim TMC2024, Apache-2.0; no code execution or figure reproduction claimed.

L4 currently has approval only for deterministic contract/reference correctness checks, not new-method evaluation. Fixed routing with valid FCFS/EDF queues and an independent integer-time reference will be implementations for checking event semantics. They must receive only arrived/observed events. A deliberately instantaneous-release ledger is a negative control against a physical resource model, never a deployable strong baseline or evidence of algorithm superiority.

Any later offloading mechanism would need3–5 relevant strong comparators, including assignment-history accounting/RJSQ, applicable reservation/late binding, nonzero cancellation cost, and exact small-instance bound where appropriate. Versions, matching objectives, information and tuning budgets must be frozen first. That later baseline gate remains closed. No difficult strong baseline was silently dropped to obtain a positive result.

## 恢复后的分层基线
Gate1不要求全论文复现，但必须有辨别力：I0-A保留同信息arrival-aware rolling greedy与标量预约；当前batch精确联合参考仅对已提交任务，不能知道未知未来。B2-B2保留动态criticality/正常重传与缺最后块简单规则；2610.29337已有动态workflow/criticality，不许只比RR或未发送字节弱基线；适配版需标为自行实现而非原作者数值复现。B2-B3需standard periodic-supply/经验分位数/简单阈值。Gate2再纳入3–5竞争方法，Gate3补最接近论文/新强基线/消融；成熟方法名称相同不自动否定具体差别。


## 恢复E1实际分层对照
A的arrival_greedy为同信息简单个体贪心，calendar_route仅固定EDF上传下选route，batch_exact只对已知当前batch联合最优、并非未知未来oracle。D2简单calendar已最优；接下来必须加入同信息两步到达日历/晚绑定与成熟场景MPC，不能只保留标量史账。
B的criticality_recovery与last_block在singleton确实同规则，只算一个正常对手；causal_reference优化共同prior，使用已公开历史的belief，不按真实隐藏场景挑动作。one_step失败，不删普通强对手或改其优先级。尚无原论文官方代码数值复现。


## 在线层对手的实际含义
P/G用公开Markov当前速率的孤立传输条件平均 hitting time，插入点日历，非真实联合队列后验；P/S/I同两步动作/EDF尾，S/I四端点是成熟有限场景近似，不是Bayes最优或严格robust界。S比I强，不能忽略S。原论文官方基线未数值复现；目前第一层有辨别力对手，不冒称完整论文基线。


## B复核后的必要补充（首次6运行前）
原criticality/lastblock两条是正常恢复对手，但ΣC目标还必须挑战短工作流优先。新增两条作者冻结基线：按共同belief预测剩余workflow CPU最短、按CPU+未接收packet总服务工作最短；所有合法恢复/新包平等竞争，非全局retxfirst弱化，只有同workflow tie偏恢复。平均全共同belief而非真实私有分支。两条只作成熟代理，不起新机制名；与候选同资源/先验/动作/物理。3旧case×2=6单位，sourceadapter导入未变d0ab基座，no revision3。若简单对手取得全部收益，应关闭复杂机制必要性。


## 强简单挑战后的收缩与待确认
6项新对手已执行且独立核验：D1期望15.5与候选追平，N0totalwork10追平；D2最强简单27、候选24，来自无损21>19而loss27<35的tradeoff。不能继续宣称一般密集场景都胜简单方法。D2 APP-arrival/absence在tick3可提前识别hidden scenario，纠正旧baseline文字的隐含0.5假定，代码本身按合法public history正确过滤。
目前GO-EXPLORE限D2窄差，Gate2仍未获得。独立Designer未看任何结果，四个新E1条件与24评价封存待审；冻结base/六方法不改，不是第3次修订，不用原D2的结果知情设计充独立确认。


## 恢复最终检查点（2026-12-04）
最终四simple＋同信息因果参考完整保留；每行最佳simple是描述包络，非可部署第5策略。候选C1仅追平normal，C2逊totalwork0.5，C3胜全部simple3.5，C4追平SRPT/totalwork。官方近邻算法数值复现/真正calendar-aware最强规则尚缺，不能把本first-tier对手称完整论文SOTA。


## V3 mature matched-information controls (private)
CAL and QECT are custom adaptations of mature list/calendar/policy-switching scheduling, not official reproductions or original methods. Exact source a0798144648b86b22d300578076a651f3c0cd7fef9d927c28f8fa54af35969fc; frozen D0 unchanged. CAL forecasts each target workflow under a fixed global block list; QECT forecasts four fixed block/interleaved global lists against expected sum completion and replans after real feedback. Both obey the same finite prior, observations, transmission eligibility, CPU law and calendar. Protocol and exact config seals: research/v3/baseline_prereg.md and baseline_approved_configs.json; fresh code reviews in reviews/v3_baseline_code_*.md. Eight units actually executed, no old control reruns.
# V5 operational mature-controller study (private, unexecuted)

BC1 contract: research/v5/baseline_contract.md, SHA9e0d248a; prospective independent Designer amendment: research/v5/designer_public/model_study_amendment.md SHAd6499ba8. These are mature adaptations, not official paper reproductions or automatically novel methods. Same causal history, action rights, fixed FCFS discipline and paid transport/report/decision costs apply.

- STRONG_SEPARATE: quota/queue-aware individual association followed by objective-aligned radio scheduling, with lawful idle/resume.
- MATURE_CALENDAR: full known-frontier waiting cost with a bounded single insertion sweep over destination/upload plans.
- ACTION_CONDITIONED_PREDICTOR_ZF: full known-frontier completion/marginal-flow predictor under a fixed continuation; zero-fit deterministic public-law approximation, not a learned checkpoint or calibrated exact posterior.

BC1 explicitly bounds its four-scenario forecast, finite explicit calendar plus fluid terminal surrogate, queue/counter/radio-history approximations and search/ties. All three remain mandatory on both representative E2 streams. A zero-fit amendment leaves FIT-PREDICTIVE_EFT RESERVED/UNSPENT; it fabricates no training and removes no paid evaluation. New source/config identities and remaining operational repairs require independent review before P1 or E2. Old E1 exact terminal sufficiency is withdrawn; no exact solver/filter implementation or exactness claim is approved. Old baseline/failed-results sections remain history.


## V5 P1 prefix retry and prospective E2 amendment (2026-12-04)
Raw `20261204T101108-2313cd18` completed all40 required jobs: mean13710.2 synthetic ms, end29007ms; CPU66.153053s/wall66.595771s/RSS104820736B. 38 jobs stayed local and2 used edge3. This is one already-seen development cost diagnostic, not comparative gain or independent confirmation. The previous failed run remains preserved and its partial lower bound cannot be ranked against this completed mean. Controller cost dominated admissions: summed local creation-to-ready512846job-ms.

Independent A/B adequacy review requires essential cheap ALL_LOCAL and AVG_QUEUE_EFT in addition to SEPARATE/MATURE_CALENDAR/ACTION_CONDITIONED_PREDICTOR_ZF. EPA1 prospectively reserves10 practical cells (5families×2 unopened exploration streams); at most10 matched hypothetical fixed5ms cells only after complete practical raw review and a separate conditional release. Fixed costs use fresh-state causal4+1ms stages and cannot rescue a failed practical net-benefit claim. Seeds stay closed until five-family source/design freeze and independent reviews. Each cell is1 physical call/1unit, failures included. No fitted model, training, new original algorithm or scale/confirmation gate has been approved.

Budget now157/200,43remaining including16reserved confirmation; measured controlled CPU286.250966s. Historical69248s capacity envelope remains explicitly unmeasured. Latest separately timed raw-analysis CPU0.028388s is charged once; accounted total69536.133092s. Exact E2 execution gates remain CLOSED.
## V5 final checkpoint — 2026-12-04

Five mature adapted controls completed both streams under both clocks; no official reproduction/exact-optimum claim. ALL_LOCAL pays lawful commands/reports. AVG_QUEUE_EFT is a competent scalar shared-debt/full-result reference. SEPARATE uses individual association plus full-known-flow radio; predictor full-flow association/fixed rank; calendar adds rank insertion. Fixed strong controls have identical realized schedules on both streams. See RESULTS/V5_REPORT and actual sources; shared forecast is approximate, not calibrated/exact.

Earlier entries above are preserved history; old launch plans do not authorize new calls.


## V6 进行中补充

V6新增（未执行）：ALL_LOCAL、AVG_EFT、CPU_ONLY均值CPU/队列且忽略无线、SEPARATE公开配额历史与共同上传；CPU_ONLY不是时间日历基线。实际拟合均值/EWMA/ridge/MLP以及标准Masked PPO计划纳入。同信息小规模精确参考仅为待审方案，未实现/求解，不称最优对照已经完成。
