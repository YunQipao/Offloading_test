# Lazy radio/template提案独立静态预审

2026-12-06，Reviewer B。仅读work/v7_lazy_radio_proposal.py、work/v7_lazy_workload_proposal.py，对照v5_workload.choose/markov_path及现有v7_workload模板字段；未导入、构造、materialize、运行或修改源/raw。

## 静态结论

**CONDITIONAL-ADMIT工程方向，尚无runtime等价或production许可。** 对已声明S/L、seed整数、固定V7支持和step20ms合同，未发现确定的Markov值/概率或模板字段错误。初态tag+'-initial'/index0、转移tag+'-transition'/physical k、F(str(persistence/pi))和choose边界均与旧markov_path同式；variable最终float(F(str(value))*scale)同旧转换。constant使用Fraction17/25再转float同旧路径。cache前缀只影响计算量，先访问后index再回头不会消费新随机数；negative/slice语义遵循有限列表，越界拒绝。

__deepcopy__复制参数与独立_states/_rates列表，无跨分支cache别名；但这只证明此对象缓存设计，不证明整个env clone合同。restore省略cache后按同seed/key重新生成前缀，语义是重建配置而非已运行episode snapshot。recipe含seed，明确private；serialize/restore拒lazy对象/recipe进入public_model并核recipe/publiclaw hashes，未新增actor私有字段。全依赖generator hash应由Root真实manifest核验，不是任意64hex字符串就认证源代码；必须包括choose/tagged_uniform/lazy/template实际版本。

lazy workload手工构建旧build_main最终幸存字段，避免生成被丢弃V6 jobs/path；jobs/releases/marks/phases/caps/buffers/law更新公式与当前guard3M版本静态相同，constant/variable元数据相应继承。它import work.v7_lazy_radio_proposal只是提案依赖，正式生产需固定正式模块路径并重新封hash。attach_radio_to_template的doc称模板构造未实现是旧辅助说明，新的lazy_workload已补候选模板，仍需实际逐字段对照才可关闭。

## 必须限制的claims

构造O(1)只针对单radio对象，不是整个workload；索引k仍需O(k)缺失前缀，首次跳到末尾可生成全部path。顺序长时间仿真终会拥有完整cache，不能声称恒定总内存或任意加速；_states额外保存每个latent状态，还可能比eager最终数组多。recipe是lossless可再生语义，不是已全materialized path；json.dumps(config)不能直接处理Lazy对象，所有persist/restore/hash调用必须显式适配private_recipe，禁止default=str吞对象。公开law/hash必须与原法逐byte/canonical一致。

recipe任意畸形输入/自定义seed/NaN支持不属于当前合法配置范围；不能把有限schema检查声称通用安全沙盒。future sampled paths和seed只可evaluator使用，actor不许通过recipe/cache/direct_cfg access读取。物理CPU延后消耗在_serve_network/evaluator中，仍必须受outer targetCPU计量，不能把离开builder的成本写成消失；ACTUAL_CLOCK无需轨迹相同，本轮不验证。

## 最小付费验证建议

不启动旧eager episode，复用已存physical_config/full_result。先定义两个明确收费纯配置/路径正确性case：variable、constant各一次（各1ordinary保守计），覆盖初始0、重复/乱序、20ms边界对应indices、末尾、negative/slices及越界；逐rate精确等旧choose/markov法或已有冻结eager数组，private recipe JSON roundtrip与deepcopy后分支缓存独立、不同访问顺序值相同，publiclaw/hash不变。这里不可把运行生成器/路径验证藏成免费“文档工具”；最终case/计费由Root封存。

再最小两个matched physical case：lazy S20 seed710010及lazy L3 seed710011各1ordinary，固定5、ALL_LOCAL，对已有eager raw比较完整normative full_result，仅去四个实际timing键；materialized配置（除radio表示之外）与旧physicalcfg完全一致、所有实际访问rate一致。不要重跑original/额外L20，也不能按比较失败多删字段。总建议最多4ordinary/0CF/0training，每case独立受限wrapper；是否将纯配置验证合并/改计费须预先明确，不能事后隐藏calls。

具体entry/spec/manifest/privatewire和resource wrapper尚未提供，本报告只工程设计及最小test scope建议，不是四call final launch approval。resource上限可沿S/L小cost90CPU120wall/1GiB保护，完整path对照若更贵应先报告而非自动扩。通过后仅关闭所测配置/固定时钟轨迹，不能授予clone/训练/ACTUAL_CLOCK/benchmark或性能收益。任何mismatch保留反例，作者修复后由独立reviewer再审，不由reviewer修改后自批。
