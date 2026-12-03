# B2-B2 rev2 独立源代码与原始结果分析

2026-12-03；FreshIndependentResearchAnalyst。结论：**本次固定 E1 通过原先登记的候选 kill 条件，可给 GO-EXPLORE；不能据此给 GO-RESEARCH 或 TMC 性能/新颖性认证。** 没有发现使这 12 份结果失效的模型、条件化或计费缺陷。判定只覆盖冻结的无量纲结构模型、共同离散先验、确定 CPU 纪律和两个简单正常恢复对手。

## 独立性、读取顺序与工作边界

先读项目 AGENTS、最终配置 manifest、目标源码与三个配置；新 raw 尚未同步时完成静态检查及 N0 下界、D2 两 normal 的纸面手算。收到同步通知后，直接读 12 个 raw 的 config/result/final_record/code_manifest 和事件，完成初步核对后才读 `work/recovery/B_rev2_proposal.md` 的预登记判据。未读 rev2 作者的模型/新颖性分析、expected_refs 或其他分析报告来生成本结论。最后只读旧 singleton 的 12 个 raw config/result 以保留反例。

仅做文件读取、JSON/哈希/事件约束审计和纸面推理；未导入目标、运行测试、编译目标、调用目标 transition/execute、启动环境、访问服务器或委派代理。自己的唯一写入为本报告。JSON 审计脚本检查已存在记录，不生成任何新的物理轨迹或环境评价。新增环境单位为 0。

## 身份、配置与原始证据检查

源码 SHA256 为 `d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee`；本地源码与最终冻结 manifest 一致，12 份原始源码快照一致。12 个当前配置文件的字节哈希均与 final_config_manifest 一致；原始 config 字节哈希也一致。完整代码 manifest 的规范 JSON 哈希均为 `6ce7e7ad68224e0ef92236613fe1930a5f2b810bb4c6e1e90369fffb1d02e130`。

独立重新计算全部 12 个 target input_sha256、evaluation_identity，以及 runner 去掉 label 后的 config_hash、runner identity；全部匹配。两种 identity 的定义不同，不能把 runner 的完整代码 manifest 哈希误当目标单文件 code_sha256。逐项重算 final_record 列出的 **204 项原始文件哈希**，全部匹配。哈希保证本次读取的一致性，不是防恶意权限隔离认证。

12 个 run 均 SUCCEEDED，result 均 COMPLETE，returncode=0，seed=0，budget_run_units=1，actual_evaluation_calls=1；共 12 单位。runner 原始记录均含新鲜 preflight、1 logical CPU、512 MiB、60 CPU 秒、75 wall 秒、无 GPU 的约束和 wait4 资源。runner 代码采用 registry 锁、只执行审查过的单进程目标，资源总量没有靠目标自报替代。未在本次重新运行 enforcement 测试。

|配置/方法|raw run ID|prior expected ΣC|实际最终阶段完成 C|实际 ΣC|
|---|---|---:|---|---:|
|D1 reference|20261203T153209-2c5d8e03|15.5|11,5|16|
|D1 two_step|20261203T153209-c1eda210|15.5|11,5|16|
|D1 criticality|20261203T153209-9fd932e5|20|9,12|21|
|D1 last_block|20261203T153210-26ac207c|20|9,12|21|
|D2 reference|20261203T153210-b12673f6|24|17,10|27|
|D2 two_step|20261203T153211-2eca7289|24|17,10|27|
|D2 criticality|20261203T153211-a305a74f|27.5|15,19|34|
|D2 last_block|20261203T153211-de413eed|28.5|16,20|36|
|N0 reference|20261203T153212-8f094e63|10|7,3|10|
|N0 two_step|20261203T153212-957e50f9|10|7,3|10|
|N0 criticality|20261203T153213-a8dabdac|12|5,7|12|
|N0 last_block|20261203T153213-411b9fc7|12|5,7|12|

D1/D2 表示 R2-D1/R2-D2。prior 数值为冻结闭环策略在共同模型上的计算期望；实际列为每单位唯一选中分支的模拟结果。不是额外重复环境采样，不是统计均值/置信区间，不提供部署出现频率。

## 多包、时间、CPU 和容量检查

源码初始 6 包均为 unsent、没有释放时间。对象映射固定为 obj0={0,1,2}，其余 obj1/2/3={3}/{4}/{5}。合法发送仅限机会表上 unsent 或已声明 loss 的包；有合法包必须发，否则为强制 drain，禁止故意 idle 避开坏 tick。首传损失取共同先验的 tick，已声明重传保证成功是公开模型假设。

每次实际发送占 [t,t+1)，成功 receiver receipt 在 t+1，失败没有 receipt。ACK/loss 分别在 send+2 或 send+4 到达。对象必须所有包均到齐。CPU stage0→1、2→3；只运行一个非抢占 stage，空闲时选最小 ready stage ID；CPU 与网络可以重叠。完成和 receipt/公开消息在边界处理，随后启动 ready CPU，再进入该边界的发送决策。CPU start/finish 的公开 app 消息均为真实事件+2，不把迟到 app 完成当物理前驱依赖。源码只在物理 final stage1/3 完成时加 C，且两项各计一次，终止则等公开 final completion 到达。

对全部 12 份既有事件独立检查：发送正时长及机会合法；每次 ACK/loss 的正确延迟和类型；CPU 正时长、互不重叠；每个 CPU start 的收包/前驱条件及最小 ready ID；4 个 stage 各只 start/finish 一次；app start/complete 延迟；final stage 完成时间和 ΣC 对应，全部通过。

每条轨迹 unique delivered=6。D1 发7/重传1，D2 发9/重传3，N0 发6/重传0；两 normal、候选、reference 同一配置的发送总量相同，候选未凭空增加有效容量。16=发送+unused opportunities；其中 unused 含终止后尚未使用的预定机会，不能称全部为实际观测到的空闲发送槽。CPU service 为 D1=8、D2=9、N0=4，service+idle=公开反馈 drain horizon，每条均通过。最后等 app 反馈的两 tick 算 idle，因此 horizon 不是最后物理完成时间。全部 miss=0 是宽松 deadline 下次要结果。control_bytes=0 是 E1 抽象，未测控制净开销。

## 信息与 Bellman/rollout 语义检查

`model` 明确删除 realized_scenario；selector 不接收真实 receiver/CPU/pending 状态，只接收由历史动作及共同先验演进的 belief。公开 observation 是 tick、sender transport、app public status。真实分支只传 execute 的 transition，execute 按唯一相符的公开 observation 过滤先验。已发生但尚不可见的 loss/receipt/CPU 差异在同 belief 内保留，不能作为单独选择动作的权限。模型已知且确定时，推断隐藏状态是允许的信息处理，不是读取实际私态。

每个父 belief 的 branches 按下一边界公开观测分组，条件概率是 group 大小/父 belief 大小；均等先验在确定过滤下仍均等。后续每组只选一个共同动作；同一父历史的分支不能因为私态不同各自优化。分支不会跨父历史仅凭当前 observation 重并；memo 只合并相同充分 belief。Bellman 的 immediate cost 为各场景 final completion 成本均值，加各条件组未来成本。两步规划枚举当前发送及下一次发送，空档/反馈 tick 仍逐 tick 条件分组，但不消耗第二次发送额度；两步之后固定使用 criticality normal tail，并不是每个未来 tick 都保留自由优化。实际每次发送只执行首动作再重规划。

`expected()` 重新递推的是这个持续重规划的冻结闭环 selector，不把最初两步+normal-tail forecast 当最终策略期望。D2 最清楚：two_step 根首动作 forecast=27.5，实际闭环 prior expectation=24；两者合法且不同，后者才可与 normal prior 比较。D2 reference 根值24，two_step24，没有证据说二者在每一 belief 上动作相同或证明 rollout 一般最优：D2 t1 reference 发1，而 two_step 发5。

源代码层面的同公开历史同动作条件通过。单条实际分支不能单独穷尽所有反事实历史；本审计没有偷偷重放另一个实际分支来声称穷举验证。标准 full reference 达到的状态数为 D1=1563、D2=5927、N0=406，均未碰 150000 cap；实际最大 horizon22，未碰48。代码超 cap/horizon 抛 Incomplete，保持 PARTIAL，没有用截断有限目标伪装完整参考。

## 独立纸面 N0 下界与对照

N0 的任一 final completion 最早不小于3：两包两 stage 的任务也至少要在 tick1 收到第一包、服务1，再在 tick2 收到第二包、服务1，到3完成。另一任务至少不小于这一界。更强地，所有六个必需包传完的最早 receipt 是 tick6；最后收到包所属任务还至少要一个正时长 final CPU 服务，所以两个任务中较晚的 completion 至少7。因此 ΣC≥3+7=10。

可行见证是发送4,5,0,1,2,3于 ticks0..5。stage2 1–2、stage3 2–3，C_B=3；stage0 5–6、stage1 6–7，C_A=7，恰达10。raw two_step/reference 完全符合该纸面见证。normal 按同 criticality 的 packet ID 发0..5：stage0 3–4、stage1 4–5，stage2 5–6、stage3 6–7，ΣC=5+7=12。N0 的收益来自非对称多包依赖结构，即使无 loss 也存在；不能把此例称为全任务对称。

## 独立纸面 D2 normal 与候选机制

D2 criticality 的 ticks0,1,2,3 发0,1,2,3，坏 tick0,1,3 留下0,1,3三个恢复债务。tick8时这些 loss 和 ACK2 都已公开，尚无 CPU 可运行。normal 发0@8、1@9、3@10、4@11、5@12。stage0收齐后10–11，stage1 11–15，stage2 15–18，stage3 18–19，因此 C=(15,19)、ΣC34。

last_block tick8 优先 singleton3（其余包均 ACK 的条件对空集合成立）；然后0@9、1@10，后续4@11、5@12。CPU 相应为11–12、12–16、16–19、19–20，ΣC36。这是同一个真实可达公开历史下两正常规则的动作分歧，raw 与纸面一致，不靠换名字充数。

候选实际初始0,5,4,1；只有4@2成功，stage2在3–6先服务。tick8先恢复5，receipt9 后 stage3 9–10，C_B10。随后0@9、1@10、2@11、3@12，使 stage0 12–13、stage1 13–17，C_A17，ΣC27。reference 初始0,1,4,5不同，但同样利用成功 tick2 提前做 stage2，后续得到相同 final C。收益通过改变恢复/新字节次序，避免两个任务都排在长 stage1 后；没有改变 CPU 纪律、发送机会或字节数。

## 无损先验分支的纸面交叉核对

没有再执行无损物理分支。以下为手算确定日历与必要动作比较，不调用原 transition/execute，也不构造新物理参考。

D1 normal 无损发0..5：stage0 3–7、stage1 7–8、stage2 8–9、stage3 9–11，ΣC19；实际损失分支21，均等先验给20。候选/reference 初始4@0、0@1、5@2；若无损，则剩1,2,3依次发3,4,5，stage2 1–2、stage3 3–5，stage0 5–9、stage1 9–10，ΣC15。t3若先发3会推迟多包收齐使 C_A11，因此先1（与2等价按ID）再2；有限两步和normal尾足以比较出该顺序。均等15与实际16给15.5。

D2 两 normal 无损初始0..3：stage0 3–4、stage1 4–8；4@8、5@9后 stage2 9–12、stage3 12–13，ΣC21。candidate/reference 无损初始四包都包含4、5，stage2 3–6、stage3 6–7；tick8剩下 obj0 的2与 obj1 的3，先2@8再3@9得 stage0 9–10、stage1 10–14，ΣC21；反序使 C_A15，较差。故(21+27)/2=24；normal的(21+34)/2=27.5、last-block的(21+36)/2=28.5。与 raw prior 精确一致。本节核对的是这些固定策略的闭环路径/成本；除 N0 外没有给出独立完整 Bellman 最优性证明。

## 算法与实验资源开销

12 条实际轨迹合计171个物理 tick transitions；其余 reference/rollout/fixed_policy_expectation/belief_filter 统计是共同模型计算，不能再叫171个独立样本。target process CPU 合计0.193854297秒，其中 prior prediction 自报0.192557秒；runner wait4 合计 **1.050507 CPU秒**、wall合计 **1.572287658秒**，峰值 RSS最大 **28,033,024 bytes**。资源记账用 runner 总量，不能把 target 的计时区间再与 runner 累加造成双计。

prior expectation 在 execute 前运行，填满相关 selector/rollout/reference 缓存；实际 decision CPU 全部记录为0，反映热缓存与计时分辨率，**绝不支持冷启动决策开销为0或实时部署可行**。每个 two_step 的 prior prediction CPU 为 D1≈0.00624、D2≈0.01624、N0≈0.00337秒；这已经包含大量反事实规划，不是单次在线决策 benchmark。D2 full reference target process≈0.12353秒，runner≈0.20038秒；小型参考能完整完成，不代表可扩展。没有另跑冷缓存计时，以免越过本轮单位/审批边界。

## 预登记 kill 与当前阶段六项判断

先前提案要求：在 D1/D2 至少一点的 prior expected ΣC 严格优于两 normal 中较好者，N0 不劣；只在 selected branch 赢不得过关。结果在 D1 为15.5<20，在 D2 为24<27.5，N0为10<12；不仅 selected-loss 列过关。均完整参考支持同值，未触发超限或信息违规。**候选 kill 不触发；GO-EXPLORE。** 没有擅设通用百分比阈值，也没有把算法小例正结果提升到后续 gate。

1. **覆盖主张：** 修订后的多包状态与完成成本能够形成两 normal 的有限反例；冻结两步 belief rollout 在两诊断点 prior 严格改进，N0达到纸面最优，模型内同信息参考支持。
2. **剩余空间：** E1尚未排除成熟 CPU-calendar/list scheduling、恢复与新数据联合预测、标准 rollout/动态规划的直接适配已覆盖贡献；未测更强成熟对手、先验错误、反馈成本、不同对象结构、吞吐/规模。新颖性与 Gate2须另由独立 reviewer 审，不在此自批。
3. **技术/模型缺陷：** 本轮未定位致命实现错误。现有假设包含先验精确、重传必成功、反馈无容量/费用、固定CPU、两个任务及离散损失；适用范围很窄。暖缓存 decision CPU 不能认证可部署开销。D2的较慢反馈+gap+burst是结果知情后的诊断设计，不能充当独立预注册发现、现实流行率或新增新颖性。
4. **解决证据：** 新 raw、规范身份/哈希、边界/容量记录约束、N0独立下界、D2两normal与候选日历、先验另一支纸面成本，共同支持本 E1；没有部署/统计/外部文献证据。
5. **最低成本下一验证：** 先独立对照最近文献与成熟预测日历正常适配，明确可区别的结构命题及合理反馈栈语义；不应先扩网格刷优势。若仍有值得研究的差异，另审批误差/正控制成本/强基线的有限验证及冷启动规划计时。当前没有自动启动权限。
6. **本阶段决定：** GO-EXPLORE，仅对冻结 rev2 E1 的可继续研究资格；GO-RESEARCH 保持未获得。不得将“赢两个简单normal”写成已赢现有研究或已具TMC价值。

旧 singleton 12条失败永久保留且直接复核：D1四法实际15；D2旧 one_step21而两normal/reference20（reference prior18）；N0旧 one_step9而两normal/reference8。rev2改变多包结构和方法，不能重写这些负结果，也不能将新旧不同模型数字横比为改进百分比。没有提出 rev3 调 horizon/换 tail 来救结果。

## 分析脚本 CPU 计费补注

本分析的只读 JSON/哈希/事件约束审计脚本没有记录 `resource`/`process_time`，因此其 **analysis CPU 为 unmetered（未计量）**，不能填写0，也没有事后重跑来制造测量值。工具返回的单次 wall_time_seconds 不是这些分析脚本的 CPU 测量，不能据此倒推或合计分析 CPU。本报告中的1.050507 CPU秒仅为12个既有实验 runner 的 wait4 总量；target process 计时包含在该实验范围中，不再重复计入。未计量的本地分析开销须在全项目资源说明中另行披露，不能声称项目所有计算均已精确测量。本次补注及原分析均新增环境单位0。
