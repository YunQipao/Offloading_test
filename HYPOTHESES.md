# V6最终运行状态：非活动诊断归档

V6预登记与实际裁决：

- 两因素在匹配平均能力下影响策略结果：固定时钟四格提供有条件模型支持；未证明联合相对因果最优的净收益或部署发生率。
- 低成本预测/标准PPO具有超过简单强对照的质量或成本价值：当前冻结MLP/PPO没有支持，NO-GO晋级。较低选中路线误差不能替代调度指标。
- 训练是否实际发生/CPU可行：实际MLP20epoch100更新、3PPO×80episode及权重变化与资源回执支持；不能外推任意训练规模或收敛。

原成功/失败判据和未见确认条件保留，未在结果后修改阈值或挑最有利指标。没有统一5/10/20%提升线；NO-GO来自强对照和策略冗余，而非未达到投稿标准。

详细完整矩阵、原始证据路径与局限见[V6_REPORT.md](V6_REPORT.md)和research/v6/{learned_results_analysis,final_value_review_a,final_reliability_review_b}.md。

---

以下保留历史阶段记录，其状态不代表当前运行状态。

# 恢复后假设与证据层级（首次执行前）

旧判据/结果原文保留research/history/recovery_20261203/HYPOTHESES.md，旧C01仅作设施正确性记录，不重跑。本版依据用户新Gate1/E1/E2指令制定，未查看任何恢复后科研结果。

## H-A-E1：当前已提交batch的上传/CPU日历耦合
I0-A rev1（1/2实质修订），先检有限确定性子问题：相同已提交任务、上传/CPU资源与可见信息下，标量承诺、同信息arrival-aware rolling greedy、日历路由及当前batch联合精确参考的决策是否等价。主目标为(截止违约数,ΣC)词典序，报告完整route/order、每任务交付、CPU/链路资源和planner成本。不以15%等固定提升作准入。

一项经独立手算的严格差且来自日历/排程耦合而非额外信息、不同资源或错误计费，只允许继续结构探索；不是Gate2已证。全部固定族中简单日历规则等价最优时，停止当前有限新控制需求，记录负面等价边界；不能据此否定完整ACK区间/异步rev1。正确性错误属工程REVISE，不判科学假设失败。

## H-B-E1：可靠对象收齐与发送端观察之间的解锁选择
B2-B2 rev1（1/2实质修订），同发送机会/可靠性/先验与可见历史，比较正常动态criticality+重传、缺最后块优先、因果解锁规则及明确标注的有限参考。ΣC为主；少量确定性fixture不能报P95或显著性。sender不可见未来loss、receiver真实ready/CPU状态或尚未收到的ACK。所有输入最终可靠交付；动作必须同栈能力。

若只胜RR/SRPT而不胜正常动态恢复对手，不证明剩余机制；若差来自未来/多连接/丢数据/早读receiver真值，结果无效。三固定配置的未定/阴性结果保留，不能调loss时间点找正值。任何clairvoyant参考仅理论界，不作部署算法或因果optimality证据。具体可执行策略/参考需独立B逐源审查后才放行。

## 候补与升级
B2-B3当前Gate1候补，只允许先periodic-supply条件模型；Linux quota上限不等于保底服务，不能从合成独占供给保证推真实租户deadline。I0-C REVISE保留，未消耗新实验或rev号。

E1数学/手算/精确合成仅支持模型内结论；E2应有参数来源/含义/范围/敏感性与合理任务网络模型；E3才是公开真实trace驱动，E4是实际原型/测量。科学家报告中“CPU代理E2”仅在仿真时适用，若实际测量应标E4，不沿用含混证据标签。


## E1之后的预注册分流
H-A-E1有限batch差成立，完整异步区间H尚未检验；继续提案research/recovery_A_e2_proposal.md保留原任务/两边缘/有限上传/FCFS动作，不新增批次。六episode×四方法、每episode30未知未来任务，8专属micro先过；所有科学评分之前冻结源码/参数/seed。H-B-E1当前one_step收益主张负，停止原策略扩张；只可依据独立失败机制提出最后rev2并重新审查。


## 冻结H-A-online实际判定（保留原标准）
H1改善、H2超过非伤害线，D/N年龄归因不成立；原正信号整体未满足。不是实现错误，不能通过改变阈值宣布通过。未来若做新控制必须另行预注册，解释不同问题/补缺目的，旧失败不改。


## B2-B2最后实质修订：rev2/2首次执行前冻结
独立A/B批准source d0ab6493与12精确配置。对象包数(3,1,1,1)，多块收齐，单次最终任务C计费，因果belief两次发送lookahead+固定normal尾，对手全恢复优先/最后缺块优先/同信息全因果参考。旧one_step两点失败永久保留。R2-D2为结果启发的明确结构诊断（ACK+4、发送空档、burst），非真实常见频率，不回改原D2，不把多个改变归成单因果。只12新E1单位、无额外realized重放/隐藏执行。
原预注册kill保留：候选须在D1/D2至少一点的prior期望ΣC严格胜两normal中较好者，N0不能退化；仅选中branch胜不算。参考150000唯一belief/horizon48超限PARTIAL，失败计费即停。不再允许第3次实质修订。模型转移是规划计算，唯一execute为actualbranch1次。prior预测预热cache，decisionCPU不是冷启动延迟，报告全process/priorCPU。
运行前同意资源代理60CPU秒/75wall秒/512MiB，所有policy一致、1核串行、GPU0；理由150k嵌套Pythonbelief缓存可能先碰256MiB，不改scientificpayload/statecap/horizon，未发生运行失败后追加资源。资源仍远低原8CPU16GB，最坏720CPU秒在剩余预算内。精确confighash及补充审查见research/B_rev2_final_config_manifest.json、reviews/recovery_B_rev2_model.md。


## H-B-R2之后的强简单证伪
候选原kill已通过，但不能据此声称优于目标一致强启发式。新增SRPT CPU/总工作为必要辨别对手；冻结六case-policy后比较，未见任何新对手结果。新对手若解释全部差，当前复杂控制必要性NO-GO；完整可靠传输/CPU问题不被全称否定。


## 恢复最终检查点（2026-12-04）
封存24的literalbounded数值标准满足，密集胜最佳四simple未成立，C2prior退化；不是改写判据。故只支持条件研究，必要性和模型外收益未证。原A-H失败和B旧one_step失败不变。未来只验证/分析冻结Brev2，不增加tail/horizon救正。


## V3 preregistration additions (before new results)
Mature controls: sealed research/v3/baseline_prereg.md existed before all eight runs and lists threshold C3 expected sum<=20.5 withdraws rollout necessity; equality18.5 closes its exact gap. Negative/tied C1/C2/C4 are mandatory. Lists/ties were not altered after results.
A1 cost triage: original sealed Scientist A and both independent method reviews exist before authoring/execution. Compare three separately charged C2 solver configurations only, same exact value28.5 and causal/legal actions. Report incremental work and cold cost beyond action-only; no meaningful additional reduction or dominant canonicalization rejects efficiency claim. Code-level gate remains closed until exact new source reviewed.


## V4 scientific question and evidence boundary
C1 question: when does sharedlocalproduction of a particular mapversion move its encodedrelease across a sendcutoff? No newmechanism submitted. Scope/fixedhandwitness in research/v4/dynamic_question_contract.md, sealedauthorclarification afterinitialthreeindependentreports; it is notmethodrevision or originalrollout/A1repair. Ordinarycausalcalendar predicts releasecutoff effect directly. Proofreview canresolve preciselythisquestion with0targetunits; no claimgenericfamilyoptimality or TMCnovelty. Any differentfuturequestion needs newcontract/admission, notposthocparametersearch. Oldsealedconfirmationpayloads neverread.
# V5 prospective hypotheses (no results yet)

H-V5-COUPLING: destination and upload ordering interact with finite temporal CPU allowance through other queued jobs' flow times. Test against factor-A/factor-B diagnostic restrictions, strong separate optimization, quota-aware marginal calendar, action-conditioned completion predictor and a justified small causal reference. An optimum-versus-heuristic gap alone is not innovation evidence.

H-V5-USEFULNESS: an independently designed practical joint mechanism may improve all-job flow after its own control/decision cost, or preserve performance with independently demonstrated lower cost. CPU-cap/network factors have explicit absence-of-factor boundaries. Mature controls explaining the observations is a useful negative outcome, not permission to repair old Rollout/A1.

Both hypotheses remain CONDITIONAL-ADMIT for design. Designer freezes laws, actual paired calls, meaningful-effect/censor rules and untouched confirmation before method authors work. Concrete method hypotheses and accounting must be registered before their calls. Original hypotheses and failures below remain unchanged.


## V5 actual E2 verdict (supersedes no preregistration)
The original actual-cost model-support rule in research/v5/model_claim_prereg.md and EPA1 was tested unchanged. MATURE_CALENDAR failed to improve on SEPARATE by>1ms on BOTH complete E2 streams and failed the cheap-control safeguard. Practical support for this frozen instrument is NO-GO. This does not falsify all quota/network coupling; equal-clock structural explanation and nearest-problem space remain pending independent triage. The frozen criteria and negative raw data are retained. No GO-CONFIRM/SCALE.
## V5 final checkpoint — 2026-12-04

Unchanged structural principal FAIL: separate-minus-calendar gain0/0ms, below required>1ms on BOTH streams. Fixed cheap safeguard PASS, insufficient to replace failed principal. Actual principal+cheap safeguards remain FAIL. Exact strong-control action/job/report/worker identity holds on both fixed histories. No post-result success change/winner substitution; no qualifying claim to open confirmation.

Earlier entries above are preserved history; old launch plans do not authorize new calls.
