# L20×10 单次成本扩展独立准入

2026-12-06，Reviewer B。静态读work/v7_L20_cost_extension.md、当前simulator/v7_workload.py相关cap/path实现及TRAINING_BUDGET_V7.json资源状态；沿用此前raw-first核验S20/L3费用和模型结果。未构造模型、未运行实验、未改源码/raw、未读sealed资料。

## 决定与覆盖claim

**APPROVE有限设计：允许作者将纯实现guard由2,000,000改3,000,000，并准备唯一L20×10 ALL_LOCAL成本探针。实际launch仍须修后精确source/config/wrapper资源封存核验。** 不要求先降成L20×5，也不授权失败后的更小case自动替代/重试。单次20用户×10任务、rho=.6、variable radio、FIXED_5MS、record_trace=False、一个新独立seed；1ordinary+0CF、0training；1核1GiB、900CPU秒/1200wall秒，总V7 48CPUh不变，确认reserve不动。

该探针所回答的是：现有纯Python/Fraction模型能否在20用户200个长任务的代表性成本规模上完成ALL_LOCAL物理episode及完整输出。S有相同200任务而时间跨度短，L3有长跨度而扫描/报告规模小，两者都不能可靠外推L20。该问题值得一次上限0.25coreh的保护性尝试；没有必要先将它伪装为已有成功或无依据宣称900秒足够。

## cap与单位核查

L平均local service3750ms，IA6250ms。n=10给公开支持上界ceil(10.05×6250)+1=62814ms；单jobdrain=8000/2+1500000/1000+100=5600ms，200jobs合计1120000ms；ceil10(62814+2240000+10000)=2312820ms。计算正确。

仅`if cap>2000000`阈值变成3M，不改变公式算出的2312820，也不更改work/rate/QP/arrival/reward/CPU纪律。S20×10仍499110，L3×2仍90020，早已小于2M，静态分支路径及参数完全不受影响；不需要重跑旧结果。源hash将变化，不能用旧manifest假装同源；可对旧physical_config做纯静态/归档对照，不能以重跑未收费构造验证。guard是实现成本护栏，不是deadline；不得把实际cap钳到2M或删失冒充完成。

## 资源风险与剩余空间

cap可能要求20×115642个radio浮点项，约2.31M；常见CPython对象计账约74MB只是最终数组，不是峰值保证。报告/决策/full_result/JSON序列化及中间数组另占内存，1GiB硬limit必要，不能因OOM移除。最坏物理cap2.31M ticks×23workers加任务扫描非常昂贵，900CPU秒可能timeout；有限cap不是完成时间或CPU成本证明。超时/OOM是有效收费成本失败，不证明题目或方法无科学价值。

当前budget静态快照ordinary188、实测target76.625969s/runner6.203236162s/admin.005519s、保守预留1880s；剩余普通额度在保留150后仍充足，一次940s总预留也远未触及172800总CPU秒减43200reserve。该判断只是read时快照，启动前必须重新检查deadline、已用/已预留CPU、active/blocking records、mem/disk/affinity/load和锁，禁止据此绕过新鲜资源门。

## 具体运行封装要求

当前已有wrapper为普通workload_cost硬编码90/120且预留130，**不能直接运行本900/1200 case**。作者须新增固定L20成本operation或精确允许此唯一run的分支：固定spec路径和模块argv、familyL/users20/jobs10/rho.6/seed/record_traceFalse等不可任意改，启动前验证完整代码manifest和spec SHA；目标仍单个ALL_LOCAL episode。CPU90→900与wall120→1200只适用这个新case，旧S/L/physical/API/exact cap不变。

启动前940CPU秒预留可接受，明确900target cap+40管理保护，不是实测；终态完整释放这次940，累计wait4 target+采样管理CPU，并把未采样写尾另列保守预留，不能双释放、留不明残值或假实测。target构造/JSON输出必须在affinity/AS/CPU/wall约束内，900CPU秒需包含它们。timeout时已预扣1ordinary，保留STARTED/PID/partial输出/exit理由，未知交互不可填0；不得静默重放或增加限额。

full_result若到达cap应保留CENSORED/unfinished，脚本科学assert失败也保留raw；完整成功需200required jobs、holding/flow/reward恒等式、eval推进/物理ticks和manifest一致。后续raw-first审查决定可行性，不能仅看exit0。长运行期间应允许按短间隔管理轮询提供真实进展，不伪称无人值守持续执行保证。

## 阶段边界

本许可是一次cost scope及guard修复设计准入。当前大L没有MODEL-READY，成功也不会自动BENCHMARK/LEARNING-READY；需要独立raw复核后再决定大型模型是否准入。无公共发布、更多seed、baseline sweep或训练授权。若失败，保留此结果，由Director明确选择停止或另提更小有限规模，不得自动clip或把“实验太慢”写成正负算法结论。

## 最终实现复核与唯一L20 job具体许可

静态重读当前wrapper、正式builder及configs/v7/workload_scale_L20.json；diff与原proposal证实builder仅guard2M→3M一行变化，其余公式/物理/参数不变。wrapper现在固定workload_scale_cost operation，requiredspec=workload_scale_L20.json，固定-m scripts.v7_workload_cost requiredspec outtarget，900CPU/1200wall。cpu_reservation动态cpu_cap+40，因此本case准确预扣940、终态释放同一个940，再单列非实测10秒尾预留。旧case限额未扩大，guard改变不触发旧结果重跑。

**FINAL GO：封存本次manifest/精确外层config/inputhash及新鲜资源门后，允许V7_WORKLOAD_COST_L20_1唯一一次；在单机app job结束并结清/无blocking之后串行运行。** 固定L20×10/rho.6/seed710012/variable/FIXED5/ALL_LOCAL、1ordinary0CF，0训练，1核1GiB。现入口对censored和任务数/reward仍失败关闭并保存full_result。若失败停止，无自动重试/扩限/clip。仍不授予大L MODEL/BENCHMARK/LEARNING-READY，留待raw审查。

本次source/input byte hashes：wrapper d941f4c559ec2493220c29391a326b88cd58a7cb074af4b7d29f7d4e14ea2b10；builder2950f69a3fa670cb95e3075760cdaf39706b05481db4a31cc7d3eaa463156248；L20spec9c17670b23ad1a509838fd1a7df523254a622d9eff58a77481c8f05551a2bf35。全manifest仍必须覆盖真实依赖，不能只封这三个文件。
