# Route C temporal revision triage — 科学准入建议

2026-12-07；独立 Temporal Scientist；**SOURCE-ONLY，供后续独立 A/B 判断，不批准实现、实验或 rev1 消耗。**

**建议：只保留一个极窄的源级复审候选：将现 C0 的存活相位集合接入已有 SEPARATE/Calendar 的标量 EFT，共用其上传规则。该候选目前应归类为成熟 Calendar 的历史信息适配/消融，算法创新未成立。建议 REVISE（仅设计契约），不建议直接 GO-RESEARCH 或运行。** 这不是精确相位识别，更不是 Linux 剩余预算重建。若独立 A/B 要求修正本身必须提供区别于成熟 Calendar 的新机制，则当前证据不足，应保留 C 的 INCONCLUSIVE 而不花 rev1。

现有公开诊断已经说明“信息可能有用”，却没有说明“信息影响决策”：既有分析报告的四份历史流共499行、475行至少一个 edge 有集合收缩；最终一些 edge 仍100相位，另一些55–95相位，credit union 仍可0..50ms。这些数字沿用指定分析报告，未重新读取 raw 或计算。不能把475当独立发现或收益样本。本文提出的唯一候选只回答：**已有相位排除是否值得接入既有成熟调度器？** 不填补原案全部 PBQ/完整队列推演，不增加第五路线。

## 读取范围与边界

已定向读取 AGENTS.md（含V7尾部）、MODEL_V7.md、SYSTEM_EVIDENCE.md、methods/v7_route_c.py、research/v7/route_A_actual_and_C_analysis.md。任务指定的 research/v7/method_designs/ 不存在；改读对应原提案 research/v7/methods_first_round/route_C.md，未读其他路线提案。另静态读取 simulator/v7_public_api.py、simulator/v7_platform/public_bridge.py、actor_only_baseline.py，simulator/v5_kernel.py 的 worker/release/report/serve_cpu 相关片段，以及 baselines/v6_policies.py、methods/v6_features.py 和 baselines/v5_simple_controls.py 的公共标量接口片段。

没有读任何 sealed_confirmation/reserved_confirmation payload，没有读 B/D 方法设计，没有访问服务器或影响当前队列；没有导入、运行 physics/model/filter、fit、bench 或 policy。只写本报告，不改 live code、账本、raw、STATE/LOG/DASHBOARD。整个538核心源冻结及当前同源 D 训练段不受影响。本文没有重计运行成本，工具/阅读/写作成本未完整计时，不能声称CPU为零。

## 单独核查：冻结模型与真实 cpu.stat 不是同一计数器契约

|字段/事实|冻结源中的含义|对识别的限制|
|---|---|---|
|usage_cpu_ms|单 worker 的 app + report 已消费CPU，向下截断至 .001ms|不是剩余预算，也不含未消费的空闲/浪费slot|
|own_throttle_count|_serve_cpu 中 current 非空、edge ideal_bucket 且 bucket==0 的 blocked false→true 次数|不是 nr_periods；不是每个墙钟周期，也不能作为重置计数|
|own_throttle_ms|上述 blocked slot 的累计 delta_ms|不是通用多CPU CFS throttled_usec；模型有单worker约束|
|snapshot_ms / generation_ms / received_ms|report 完成时采样 / 入CPU队列时间 / 送达控制器时间|snapshot前刚执行report；不是生成时预算，不可用收到时间代替采样时间|
|waiting_job_ids / started_job_ids|采样时排队ID / FCFS dequeue 事件|dequeue可能在零credit发生；不能据此推定已正服务或当前持续饱和|
|nr_periods|**不在 v7_public_api.FIELDS['reports'] 或 _report 的输出中**|不能通过适配器补造、从私有completed_periods导出，或把sequence改名获得|

_kernel._release 在隐藏 phi+kP 边界直接将bucket替换为Q；初始满Q，host1，单执行器。_serve_cpu每slot只服务一个record；记录完成的剩余slot不再给下一record使用。因而即便已知始终有队列，usage+throttle 也可能小于 elapsed；差额不能一律认作隐藏空闲或新噪声。snapshot在边界reset之前，C0的 reset_span 使用[a,b)；这一生产者顺序必须保留。

真实 Linux 的 cpu.stat 可以提供 nr_periods，但公开字段可用性并不等于当前冻结模型授予它。Linux 文档将其描述为 enforcement intervals；当前 fair.c 的 do_sched_cfs_period_timer 会加 overrun，并在idle且无throttled runqueue时停止timer。没有持续活动/版本/读取同步等条件，不能令 N(t)=floor((t-phi)/P)+constant。nr_throttled 的当前实现也按发生throttle的周期计数，不等于本模型 blocked 上升沿。真实CFS还有per-CPU runtime slices、层级限制及残留runtime。这个差别削弱移植主张，不制造创新。[Linux bandwidth Statistics/Quota caveats](https://docs.kernel.org/scheduler/sched-bwc.html)；[Linux fair.c](https://raw.githubusercontent.com/torvalds/linux/master/kernel/sched/fair.c)。

证据访问等级：上述Linux文档 **PARTIAL_FULL_TEXT**（Statistics、Hierarchy、Quota caveats）；fair.c **PARTIAL_FULL_TEXT**（do_sched_cfs_period_timer及邻近idle/runtime片段，网页行6970–7025等），是当前master样本，未验证授权服务器内核版本。cgroup-v2文档 **PARTIAL_FULL_TEXT**（CPU interface行516–600）：usage统计与bandwidth统计范围有区别，当前文档还区分自身限制与祖先相关local统计；这些内容不保证既有服务器所有字段存在。[cgroup v2 CPU interface](https://docs.kernel.org/admin-guide/cgroup-v2.html)。

**识别结论：** 冻结信息下不存在已证明的通用唯一相位识别。低负载、长空闲及相同累计消费可让多个相位产生相同报告；即使假设新增理想nr_periods，采样间隔整周期也可保留相位歧义。C0提供的是可行相位/credit外约束。其非空/收缩不自动成为posterior、coverage或似然；survivor等权仅是确定性评分规则。

## 唯一候选：C0 相位支持 → 既有 Calendar/EFT

暂称 C-support-EFT，**不新增相位滤波器、不利用nr_periods、不重建精确余额**。保留 C0 更新和矛盾审计；仅输出 S_e(t)=keys(CreditHistory.projection(t))，弃用其credit区间端点作为调度输入。内部credit区间仍是排除相位所需的辅助可行变量，所以不是计算上真正的“仅相位状态”。这是部分识别的相位集合，不能称识别出真实相位。C0字典key是固定重置offset phi（0..99），不是随now变化的当前周期内相位；当前周期位置才是(now-phi) mod P。将key直接当“当前剩余到reset时间”会造成时间轴错误，接线必须继续以绝对offset调用既有_finish_periodic。

共同G直接采用已有 ActorOnlyBaseline.begin_view → oldest-first virtual_commit → finish/M0_COMMON 的公共标量链路，保留buffer、mask、路径队列、grant/ACK、radio、返回、ties及paid late validation。CPU预测采用 baselines/v6_policies.temporal_eft 的已有 demand、standing衰减、report occupancy allowance、_bucket_proxy、_finish_periodic；**只把公开全相位平均改为存活相位等权平均**。local及非周期分支照旧。_bucket_proxy仍只用公开usage history，输出声明为中点代理；不将C0区间中点暗中接回。所有arms使用同一标量债务，不额外给候选加入app conservation/refund或ready推演。

**覆盖尚未实证：** 既有499行coverage=null；没有实际hidden phase/credit containment证据。C0不使用G/PBQ预测到达做phase淘汰，而允许任意idling，因此G/PBQ缺失本身不应使淘汰不保守；但这只是条件性结构判断。初始满Q、host1、量化差分、reset边界、report CPU与投影代数任一失配均可误删真phi。必须先由独立审查证明所实现投影的外覆盖，不可用“无矛盾”代替。如果以后两次闭环被批准，evaluator可独立审计每个snapshot/current投影对真实静态phi和credit的覆盖，只将真假诊断交给审计者，绝不进入actor；任何假阴性即停止解释收益。此审计必须另过源/计费边界，不能为获得label修改信息模型。

这明确放弃原案尚未建立的完整 PBQ/精确FCFS arrival重建；G是已存在的近似评分契约，不是宣称真实到达/队列已知。private PBQ、隐藏job余量、真实credit均不需要。原方案“CCCF endpoint quadrature优于完整PBQ”的主张由此缩窄为“相位排除能否改善既有calendar评分”。若为了实现该接口还须重写网络/CPU队列预测或创建新的虚拟调度器，停止；那超出这次窄修正。

合法输入仅为既有public law、已交付报告usage/timestamps、自己的已发动作、已交付descriptor/progress/queue及历史。所有arms享有相同历史权利。C0的own throttle字段仍只作已有一致性检查，不新增“由throttle推定精确phase”规则。重复报告不重复过滤；迟到旧报告沿用C0的保守不回卷；空集合记录矛盾并固定AVG fallback，之后停止机制审计，不扩噪声救回。

```text
invoke(delivered_public):
    v = common_begin_view(delivered_public)             # 一次；不先算baseline动作
    C0.ingest(new chronological, deduplicated reports) # 原有public-law约束
    S[e] = C0.projection(now).keys()                   # 集合；无后验权重
    if any S empty: audit contradiction; fixed AVG fallback
    for job in common oldest-first full batch:
        score(local) = common average_eft(local)
        for legal edge e:
            score(e) = existing temporal_eft(job,e),
                       with phase list S[e], weights 1/len(S[e]) only
        d = existing _best(score, mask)                # 原tie，不加threshold
        common virtual_commit(job,d)
    return common finish()                            # 原M0上传及idle逻辑
```

令K=100相位、E=3、R新增报告、B当前待绑定任务，历史窗口H<=16。C0更新O(KR)，memory O(EK+EH+N)，当前投影O(EK)。既有_calendar_的_bucket_proxy扫描H个anchor，故朴素评分O(BEKH)，而非宣称O(BEK)或“100很小所以免费”。不提新cache/批处理/闭式优化；ACTUAL计时包括filter与全路径公共开销。候选仅可能减少calendar相位查询数，却增加过滤成本，净开销方向未知。

## 为什么可能改善决策，以及为何很可能只是成熟baseline

如果存活集合排除了某edge在当前预计输入到达时具有长等待的相位，那么同一job的该edge EFT可能下降；排除短等待相位则可能上升。这可改变edge/local排序，在不可逆绑定之前影响拥塞和全flow。必要的可证伪链是：**旧anchor改变支持 → 同一public state/虚拟batch下分数差异 → 非tie的选择变化 → 闭环全任务flow收益足以支付实际控制成本**。仅信用宽度缩小而相位支持不变时，本候选的选择应与全相位calendar完全一致；这是有力的负对照。

不存在“更窄一定更好”的定理。可行性外集忽略了潜在消费分配的概率，删相位后的等权均值可能远离真实期望；已排除相位也可能从未改变最优route。报告过旧、credit在下一reset被洗掉、通信占主导、共享债务近似粗糙或控制成本过大时都可无收益。不能声称 C0 比EWMA准确：前者集合、后者下一公开累计counter MAE不是同一目标。

|比较对象|重合与实质差别|撞车/解释风险|
|---|---|---|
|已有C0|完全复用其约束；把输出缩到phase support并接入现成policy|不是新估计机制；原C0只是replay，无闭环flow基线，不能伪造一个“原C0 policy”|
|已有 SEPARATE/history Calendar|同样公共历史、周期CPU代理、相同G及M0；唯一差别为phase support权重|**高撞车风险**：本质上是standard calendar增加feasibility conditioning；若行为相同则无保留贡献|
|固定EWMA .2/.6|同样历史，只预测公开counter/service proxy，无phase可行推理|低开销可能足够；counter MAE较低不保证flow更好，必须同G比较|
|完整PBQ/相位拟合|原案本已要求最强同历史挑战者，但契约未实现|四次小筛查不证明胜过PBQ；即使通过仍不能恢复原案广泛优越性主张|

外部初查 **PARTIAL_FULL_TEXT**：Sohaib等 *Hybrid Online–Offline Learning for Task Offloading in Mobile Edge Computing Systems*，已查看HTML computation-model及delay-prediction相关段/目录，历史预测辅助offloading已有明确占位；不能从此排除其所有细节。[primary arXiv HTML](https://arxiv.org/html/2402.11743v2)。Hamid等 *Exploiting and Mitigating Staleness in Distributed Edge Offloading via Predictive Load Awareness*，已查看Introduction、EWM predictor及比较表相关段，EWM/AR/scalar Kalman应归成熟挑战者。[primary article](https://www.mdpi.com/2673-8732/6/3/69)。二者各只支持狭窄的机制类别判断；未全文通读，不证明本候选“文献没有”。项目内已有SEPARATE源码比抽象外部词名更直接，足以要求先按baseline适配归类。本文没有FULL_TEXT或创新性排他结论。

## 最低成本辨别矩阵：优先2 ordinary，上限4，尚未授权

**先做source-only gate，0 target：** A/B独立核对公共字段、生产者reset边界、C0 interval containment、仅替换phase list/weights、全相位时与原Calendar动作相等、空集fallback、相位等权非posterior、无额外upload动作和ACTUAL时钟接入。对既有公开开发流的进一步replay/评分也属于新计算工作，本文没有执行；若需做，必须单独登记，不隐藏在“静态检查”中。若无法证明唯一CPU评分注入点，或必须新增G/PBQ才可运行，停在INCONCLUSIVE，不花ordinary。

若A/B之后确认为值得使用C唯一rev1，且Director核对实际预算/确认保留额/同源D段结束及完整source/config/resource gates，才考虑下表。仅一个由Director事先冻结的**公开ordinary开发世界**、MobileNet/rho=.6、冻结200jobs；不可根据C支持收缩挑seed，不得读取sealed条件。**首选只做前两arm各一次**，使用相同exogenous配置，全部ACTUAL_WALL；不用FIXED优点减计时替代ACTUAL。无CF、训练或自动补跑；失败计数保留。前两次只判别相位支持的增量，不证明胜过EWMA。第3/4行是完整四臂上限的两个备选成熟控制，只有A/B在看新flow前决定采用四臂设计时才一起预注册；不得先看前两次有利结果再补第三/四次，亦不把需要四臂当默认收费要求。

|ordinary|arm|唯一CPU估计区别|
|---|---|---|
|1|C-support-EFT|C0 support + 既有Calendar proxy|
|2|Calendar|相同proxy、全公开phase support；直接隔离相位排除|
|3|EWMA-EFT alpha=.2|固定成熟rate外推，下面定义；不根据这次结果换alpha|
|4|AVG-EFT|现有平均服务CPU评分；相同common路径/上传|

EWMA baseline 源级定义必须先封口：新报告间usage差/采样间隔给observed totalCPU rate（重复/迟到不回卷），沿用C0 FixedEWMA的[0,1]裁剪与alpha=.2。第一条有效rate初始化；无rate时Q/P。使用既有temporal_eft完全相同的arrival、standing、telemetry-inflated CPU demand及return block，仅将周期finish query替为 at+demand/max(.001,rate)，.001为预先固定数值下界而非调参；它是含idle混淆的普通预测代理，不是瞬时供给或服务保证。alpha=.6已在C0有诊断记录，但本四arm筛查没有验证“最强EWMA”；若未来必须比较.6，需替换而非追加既定arm，并在看新flow前由A/B说明选择。若采用优先两臂设计，EWMA仅有既有公开counter预测比较与本文机制分析，闭环优劣仍INCONCLUSIVE；不能称已击败成熟预测器。四臂也不支持全面算法优越性宣称。

只记录既有公开/物理审计允许的route差异、完整required-job J/未完成、callback及实际delay尾部、filter/CPU-score/共同开销，不把每job当独立replicate。归因日志至少给出：同一callback的S、被排除相位、calendar与候选scores/rank margin、virtual commitment位置；不得额外计算免费反事实续跑。所有有优势的说法都以闭环J为准，不能以离线重打分或counter误差替代。

**停止/解释规则：** 无相位排除或无非tie选择差异，停止该候选；不同选择却不改善J，或ACTUAL成本抵消，保留负结果并停止自动扩展；C与Calendar持平而都优于AVG，说明成熟Calendar价值，不能归功C；C只胜AVG而输Calendar/EWMA，不能晋级；C胜三者也只是一个公开世界的机制线索，仍需廉价local挑战、其他历史估计/PBQ边界与独立证据，不能GO-CONFIRM/SCALE。本文不追加这些实验名额。两臂/四臂单世界不足以证明一般收益，不能以“初筛通过”掩盖。

## 六项交付结论

1. **覆盖主张：** 仅C0历史相位排除是否值得接入既有共同EFT/M0；不含精确余额、CFS部署或通用最优调度。
2. **剩余空间：** 部分相位支持可能改变不可逆绑定；宽集合仍可能足够改变边际排序，但已有499行未展示该事实。
3. **技术/模型缺陷：** nr_periods不在冻结API；throttle语义不同；无唯一phase识别；equal-survivor不是posterior；原案完整PBQ缺失；控制成本可能吞掉收益。
4. **解决证据：** 先独立source审查证明仅支持权重注入且全支持时等价；随后若另行批准，优先两次ACTUAL（C-support/Calendar）同世界消融给出非tie决策及全flow证据；最多四次须预先单独封口。
5. **最便宜验证：** source-only接线审查优先；无明确注入点或创新差异时直接归成熟baseline，不开物理队列。
6. **当前阶段建议：** REVISE（仅供独立A/B设计准入）；C现状仍INCONCLUSIVE，revision仍0/1，直到Director依据独立审批明确登记。**不批准实现/执行；不干扰当前同源训练；不触碰538冻结核心源。**
