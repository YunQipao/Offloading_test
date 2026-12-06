# Reviewer A：正式应用E2模型与两cost限定准入

2026-12-06。本人非应用/方法作者。静态读正式simulator/v7_application_workload.py、baselines/v7_policies.py、scripts/v7_application_benchmark.py、configs/v7/app_cost_MOBILENET.json及app_cost_GRAY.json，核对runner相关操作分支、已冻结benchmark_prospective_contract.md及此前raw-first应用证据。不运行/导入/编译目标，不改方法/raw/预算/根状态，不读封存内容。仅用标准库计算文件SHA及JSON规范摘要。

## 裁决与覆盖claim

**价值侧支持 scoped MODEL-READY：仅application-grounded synthetic E2/FIXED_CLOCK，及两次ALL_LOCAL成本/正确性调用的限定GO。** 两调用各20用户×10任务、rho .6，MobileNet seed710101、Gray seed710102；每次1ordinary、0CF、0训练，1CPU/1GiB、180CPU秒/240wall秒。Director须结合另一独立技术审查，在只将launch_authorized与review_status按决定更新后，对最终config bytes重新精确封印并通过新鲜资源/账本/manifest门，才可执行。

此裁决不授BENCHMARK-READY、LEARNING-READY、正式训练、28/84面板、ACTUAL deployment-cost或真实Linux/手机认证。当前launch=false是正确hold，不应直接调用目标以检查是否能运行。scope是两个已指定cost目标，不能把source内存在prospective panel函数当panel授权。

## 实际封印核验

两spec的generator_dependencies逐项实际文件SHA均匹配，规范path→SHA mapping摘要均为dcd9f9f312627738b878b6ceaaec173741d38ce96358e37b9cc03848cf9906a8。全部source_inputs（含正式actor、物理/guard/helper及应用原始result/batch证据）也无hash不匹配。此generator摘要不是单个workload文件hash；workload文件自身db597b2ed35d1774672dbf5c8991ce00aaca9fbb388dbdf5a6589f32b9bb451b。

driver f078ab3c74f93b59339d49211096e7d276f1419263dea233eeffc59191a382a5，baselines/v7_policies.py 255331acae977a890fba52ba2bb26a3d182337fb17575e113e5cd6559901d08f。正式依赖已摆脱提案的work.*导入路径。当前spec panel_authorized=false、training_authorized=false、review pending，必须保留这些非cost门关闭。

## 模型具体性、实测与合成边界

模型使用真实执行的reference-host warm完整任务batch均值，不整数截断：MobileNet smooth/mixed/noise CPU18.88578724/20.29681274/21.44867028ms及各实测JPEG13439/123121/232962B配对，返回完整1000float32LE softmax4000B；Gray CPU1.181673758ms、raw RGB921600B→GRAY307200B。分类既有encoded JPEG在release前存在且模型resident，对local/edge相同。不是top5、不是冷启动/编码成本，也不是自然图像分布；三个marks uniform1/3为明确合成概率，estimated=actual是确定per-mark假设，不是预测实现了零误差。

reference multiplier1、local .25、edge .625/1/1.5为冻结跨文献合成倍率；peak edge/local2.5/4/6，经idealcap50/100后的名义长期供给比1.25/2/3，尚未扣报告CPU。它们不是同文复现、实测手机、GHz换算或可保证的最低服务。host1、隐藏uniform phase、固定FCFS、共享airtime Markov和finite capacity仍为合成抽象。输出容量按实际4000/307200而非input/3，horizon是support规划包络不是任意策略drain保证。S/L原source/law/raw/cost保持独立，不能称被这次应用测量追溯校准。

Gray短工作受到1ms physics/10ms opportunities/固定4+1ms控制量化影响明显，这正是预注册负对照边界，不应在看到性能后减控制成本救收益。MobileNet任务约20ms也不能从reference host时间直接推真实网络卸载获益。

## 两cost能解决什么

两个调用分别跑一条带完整公共guard、features/action、报告/任务/结果生命周期和trace的ALL_LOCAL应用episode。原始配置以私有recipe保存，公开law不含seed/未来path；公共actor只拿观测，private payload delta仅事后evaluator记录。检查reward×N与holding恒等、required_jobs200及全任务flow/drain/截断，保留规范结果与失败证据。此实测能判定目标规模下可执行性、资源成本与全local正确性，不能直接判定远端pause/resume、M1收益或充分benchmark区分力。

cost_only严格要求ALL_LOCAL/M0，rho固定.6，单目标spec，无内部遍历policy/seed；外层runner将application_benchmark映到固定app_cost路径，180/240/1024限额与CPU预留相容。每次目标180CPU秒是保护上限，不是已测花费；两次管理/trace/JSON/恢复开销均需wait4真实累计，失败照计。确认150ordinary、12CPUh等reserve以launch最新账本检查，不用旧累计值替代。

## logging与公平成本边界

当前public policy audit/logging在timed invocation中，完整trace及持久化另计总进程成本。FIXED_CLOCK统一4+1对结构诊断公平，实测wall/CPU应保留为审计开销；不能把当前日志丰富的实现称最小actor inference latency，不能按它直接宣称部署控制净收益。未来ACTUAL_CLOCK必须另审actor-only部署成本接口，明确features/guard/schema/control属于实际路径，train-only/审计日志如何处理；需要新的物理评估，不能从已结束FIXED轨迹扣实测CPU替代。

成熟7基线后续仍共同逐到达处理、ordered subset合法而全批是共同behavior；M0 common已有queue-aware/idle，不是FIFO弱基线。M1 remaining-airtime是普通成熟规则，动作权限/行为差不能当算法原创。当前成本调用不exercise远端，未来panel前独立技术审查应确认远端/app面向合同及已有物理证据是否足够，需要额外目标时单独收费；不把额外验证隐藏到本次2ordinary。

## 剩余空间、最低后续与失败范围

两cost原始回收后独立raw-first检查200required全部完成、integral、bytes/work/容量及峰值资源，才决定应用模型实证冻结与28ordinary panel释放。成本失败或OOM归目标规模可行性，协议/积分错误归模型正确性，不作方法性能结论；某app全local最优或Gray通信主导是有效边界，不改参数、不推广否定整个M1。正结果也不授真实部署、novelty或训练资格。当前限定GO不触GPU、不增预算、不公共发布、不开放确认。

## 最终计数alias修复复核

初稿写出后收到Reviewer B指出wrapper所读计数字段缺失的阻断。Director只补三个准确alias；已重读最终summary，environment_steps=execution.environment_steps、location_actions=execution.location_heads、no_action_advances=advances_without_controller_invocation，与原定义一致，无额外physical调用或改变模型/策略。最终driver SHA256为d5dc18ddc4a25be881fc133e12271488cbb753cb640c07832a4a55196f1aaec9，替代上文旧driver hash；两spec全部source_inputs重新计算均匹配，generator封印dcd9f9f312627738b878b6ceaaec173741d38ce96358e37b9cc03848cf9906a8未变。

该计数schema blocker在当前静态源码已解决。支持上述scoped MODEL-READY与**仅两cost的GO**；只切launch/review元数据后重新精确封config即可，不要求额外实验修复计数。仍需独立B与新鲜资源/预算门，日志计时仍只作FIXED审计开销，不自动28或ACTUAL/LEARNING资格。
