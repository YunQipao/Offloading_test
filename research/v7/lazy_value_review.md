# Reviewer A：lazy四案例执行前价值与范围审查

2026-12-06。只读simulator/v7_lazy_radio.py、v7_lazy_workload.py、scripts/v7_lazy_equivalence.py、四个configs/v7/lazy_equiv_*.json、scripts/v7_run_single.py相关分支和benchmark_prospective_contract.md。不执行/导入/编译模型，不改源码/配置/账本，不读封存条件。代码作者正在修正pure公共拒绝对照并重封hash；本意见是当前设计审查，不抢先认证最终artifact。

## 裁决

**CONDITIONAL GO-EXPLORE，设计上支持4 ordinary、0CF、0训练的等价性验证；最终源码/spec重封并经独立技术核验后才可释放。** 当前四spec launch_authorized=false，不能据本报告直接调用。修复未完成/最终hash未收到前，不给exact-hash执行批准。该验证有必要：避免为长horizon预建所有radio序列导致CPU/内存浪费，同时保留同一个外生路径，不是算法方法搜索或新负载性能筛选。

此次不改Director已前瞻冻结的应用合同：MobileNet主线/Gray对照，local .25与edge .625/1/1.5为跨SITOff local2和Hybrid edge5/8/12合成倍率，不是实测手机或同论文复现。lazy案例本身仍是S/L旧模型及pure path，不能把通过结果当应用generator或全部benchmark已认证。

## 四调用的实质与收费

- VARIABLE、CONSTANT：各建一个S3×2的小配置，比较eager/lazy全部非radio字段、全部radio path、随机索引/负索引/slice、部分prefix deepcopy独立性、JSON recipe restore、篡改与source mismatch拒绝、public边界拒绝。无物理trajectory；仍按用户/预算保守计各1ordinary，不是免费测试。
- S20、L3：各只跑一次lazy ALL_LOCAL物理trajectory；参考是已收费、锁定hash的旧physical_config/full_result/receipt，绝不重跑eager参考。完整非radio配置及整个radio path比较后，比较full result去掉四项实测timer字段的规范投影。各1ordinary。

合计4ordinary；两pure无物理trajectory、两physical各一条。索引、JSON roundtrip和cache deepcopy为同一既定path的内部确定性检查，不是新action continuation；不计CF合理，前提是绝不偷偷执行额外clone物理分支、seed或策略。训练starts/config/steps=0，environment计数如实入账，不将物理ticks混作训练steps。失败/timeout也消耗对应ordinary，不删旧记录或免费复跑。

运行器已列lazy_equivalence 90CPU秒/120wall秒/1GiB、affinity单CPU、线程1、GPU禁用及outer wait4。四次target CPU硬上界合计360s、串行wall480s只是约束，不是实测时间或预期speedup，runner管理开销和tail保留另计。launch前核验最新预算、150确认ordinary与12CPUh reserve、既有active/未决账、deadline；不得因四次小而省略运行锁/hash/preflight。

## 科学上能支持与不能支持

实现用旧choose/tagged_uniform的同tag/ident/index推进Markov前缀，按物理index访问；rate cache是evaluator私有，动作或另一个副本不能改变keyed draw。constant保留Fraction17/25而非近似小数。此设计方向符合外生流等价要求。private recipe明确不是eager物化数组，含seed/参数/cache来源的recipe不得进入公共观测或被描述成已存全部路径；restore校验source与checksum有重现价值。

但完整path比较有意全部物化lazy cache，且deepcopy/restore含管理开销，所以**通过不能宣称生产lazy加速/峰值内存降低，更不能用本次wall与旧run做公平speedup比较**。S20/L3 ALL_LOCAL验证本次规范结果，未执行远端策略、应用生成器、ACTUAL_CLOCK或所有seed/rho/尺度。记录公共action stream hash不等于已和旧stream直接比较；代码已标UNAVAILABLE，应保留这一诚实局限。

## 最终封印前须明确的条件

1. pure hiddenrecipe拒绝必须建立在同一个base观测先成功build_view的正对照之上；只改变private recipe字段，拒绝确因公共边界而非原fixture无效。当前脚本已可见positive=build_view(base)与schema断言，但作者仍在修该对照，须用最终文件再核对，不能把静态看见当PASS。
2. 锁定generator依赖、source_inputs、tests公共fixture及S/L旧三个参考文件。重封后的spec和runner manifest必须一致，禁止用旧hash通过后运行新文件；旧raw只读，不改哈希适配结果。
3. lazy_workload当前cap拒绝阈值3,000,000ms而原workload为2,000,000ms。既定四case若最终生成非radio配置完全相等可验证这四例，但不能据此批准扩大原参数域；此差异要显式记录为未授权扩域，正式应用horizon另审，不把它当实现等价默认推广。
4. 规范投影仅删wall_ns/cpu_ns/late_validation_wall_ns/late_validation_cpu_ns；不能为了通过再删协议/时序/任务/动作字段。任何差异先保留失败、独立定位，不自动把容差放宽。
5. recipe内generator source hash是来源封印，不是“知道未来”的actor权限；pure public拒绝测试与physical producer观测build_view同时通过才有这次边界证据。仍不能推定所有嵌套数据结构和未来应用adapter已覆盖。

## 后续范围与失败归属

通过四case只支持在相同已审抽象物理语义下采用lazy表示，随后再独立审应用generator/合法baseline与两个应用20×10成本probe；不是直接28或84面板、LEARNING-READY、GO-SCALE。若full path/规范结果不等则关闭此表示等价门，不影响旧eager raw真实性；public recipe拒绝失败则关闭相应公共信息门；资源超限则归当前audit成本，不证明策略或研究失败。不得把负面等价结果改称算法负结果，也不增加总预算/GPU或开启封存确认。

## 最终封印复核与scope纠正

已静态计算确认最终driver SHA256为be3a4e958b4318611303cab6fd6fa23d4a2f1cd78123514841b5a0ede066e1ac。当前pure_case先对完整base_observation成功build_view并断言schema，再deepcopy只加入public_model.private_recipe，要求PublicContractError，正/负对照设计成立。四spec均锁tests/v7_public_cases.json；逐项计算source_inputs与generator_dependencies实际SHA，四spec全部无不匹配。未执行这些验证目标，故这是最终静态封印核验，不是声称case已PASS。

**scope纠正：前文将lazy 3M与历史原builder 2M比较并称本次扩域，依据版本过旧，应撤回这一归因。** 当前eager v7_workload.py实际SHA2950f69a3fa670cb95e3075760cdaf39706b05481db4a31cc7d3eaa463156248，guard已为3M，与lazy一致。已读research/v7/L20_cost_admission.md：独立Reviewer B明确批准2M→3M这一实现guard变更，并最终封印相同builder hash，唯一L20×10成本门已独立审查。raw V7_WORKLOAD_COST_L20_1/target/result.json也已存在，200任务COMPLETE/PASS。因此3M不是此次lazy新扩域，不再作为本次阻断或额外修复要求。旧初始意见保留作审查历史，不得把它引用为当前缺陷。

**最终价值裁决：GO，支持封存的VARIABLE/CONSTANT/S20/L3四次调用，共4ordinary、0CF、0训练；Director结合另一独立技术审查和新鲜资源/账本/manifest门后可释放。** 不再要求为pure对照或3M重新修代码。四次仍逐个登记/计费，失败保留且不自动重试；S/L参考eager raw只读复用、不重跑。当前GO只覆盖上述封印设计，不授权应用生成器、性能面板、生产speedup结论或训练，确认reserve150保持。

## 四例实际原始证据后的采用裁决

先读四target/result.json及各receipt，再独立读取S20/L3实际full_result和原eager cost full_result，递归仅移除预先声明四timer字段后比较，两组均完全相等，不只接受摘要自报hash。S20共200job、holding15995；L3共6job、holding23087。VARIABLE/CONSTANT原始PASS、physical_evaluations=0；S20/L3 PASS、各physical_evaluations=1。四个receipt均SUCCEEDED/exit0、无timeout。

顺序VARIABLE/CONSTANT/S20/L3 target CPU分别3.209666/.416230/29.258818/9.900029s，wall3.264970/.508556/29.360628/9.974156s，RSS约23.93/23.70/83.97/49.25MB。S20/L3规范投影hash分别e6efe6b95ad89d3ffb85b1bc65627b105cfb2fd35ddd729757c44fca72f5ee94、2cc2aa7d5c02d9ed336cf0c1227e53ea5eb3a76d642f6c5436dfa60c793306a1。旧public/action stream不可直接对照仍为UNAVAILABLE，不能补称已验证。

**采用裁决：GO，允许在已审同一keyed radio law与private recipe合同下采用lazy表示，作为后续应用generator准备的基础。** 该实证是完整非radio/path与两个ALL_LOCAL物理结果的等价锚，不覆盖所有策略/seed/规模、ACTUAL_CLOCK或应用law。deepcopy cache测试不是正式clone/反事实环境认证，不授clone服务或训练READY。四audit有意物化全部path，不能作生产加速或内存收益主张，更不能由本次wall差推speedup。四ordinary已计、总203ordinary来自Director账本状态；之后launch仍用最新账本，不在本报告改计数。

## 应用benchmark提案的后续静态价值审查

继续读work/v7_application_workload_proposal.py、work/v7_application_panel_proposal.py及research/v7/application_benchmark_handoff.md，对照已冻结benchmark_prospective_contract.md。**方向上支持正式source promotion与两个应用ALL_LOCAL成本spec准备，尚不签发未收到的最终source/spec精确执行门。** 不执行或编辑提案。

应用work采用原始batch CPU总数/calls，保留三分类input/work/4000B配对和Gray921600/307200B，均未把S/L重新标为实测。分类marks均匀1/3是明确合成频率，estimated=actual是确定per-mark需求假设。local .25、edge .625/1/1.5的peak比2.5/4/6；cap .5后nominal供给比应为1.25/2/3，现handoff与law注释已正确区分。它们是跨文献倍率合成，不是实测手机/edge或保证服务。1ms格点/10ms控制/5ms付费对Gray的量化影响必须保留，不因负对照无收益改参数。

adapter明确验证应用version、20×10/3edges、速率/cap与新law hash，没有把应用假装S/L。七策略是成熟规则重用，M0本已queue-aware可idle，M1普通remaining-airtime；共同full-batch只是behavior，不是ordered-subset API强制权限。已增加>=2真实候选competition计数并移除误导的nontrivial_heads，committed selection与实际payload interval/trace分开，方向合理。ACTUAL控制代价、legacy学习normalizer、同权限动作价值与原创性等既有限制仍在。

正式promotion要将work.*依赖改为已审正式模块并封完整manifest，包含lazy实现/recipe、公共guard、actor/helper及raw测量来源。当前提案仍引用work.v7_lazy_radio_proposal与work.v7_baselines_proposal，不可仅将顶层文件搬入simulator就宣称依赖已固定。应用private recipe实际JSON可保存/restore且public无泄漏仍需精确审查；S/L lazy PASS不能代替应用新law/hash/float/buffer/horizon验证。

最低后续仍是两次各1ordinary/0CF的应用20×10/rho.6/FIXED_CLOCK/ALL_LOCAL成本正确性目标，锁定各自seed。完整trace、lazy prefix与durable证据可能增加CPU/RSS；必须保护资源上限，不能借前期cost外推无限安全。ALL_LOCAL不exercise远端payload；后续panel释放前应明确现有远端正确性证据是否足够，若需额外应用远端/暂停fixture须独立收费，不能藏入这两个cost run。成功后再独立审28ordinary诊断，不自动84、训练或scale；保留150确认units及所有应用/S/L/旧失败。
