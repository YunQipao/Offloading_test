# 四项lazy等价调用精确实现独立终审

2026-12-06，Reviewer B。静态读正式simulator/v7_lazy_radio.py、v7_lazy_workload.py、scripts/v7_lazy_equivalence.py、4个lazy_equiv spec及当前wrapper；diff原proposal确认正式版本除文档/模块import路径外未改生成逻辑。用只读hash管理分析核所有spec generator_dependencies/source_inputs及两个已存eager参照的physicalcfg/fullresult/receipt SHA，均匹配。未导入生成器、materialize路径、运行任何目标/实验或修改源/raw，未读sealed资料。

## 最终决定

**GO-EQUIVALENCE：允许VARIABLE、CONSTANT、S20、L3各一次，共4ordinary/0CF、0training；每次1核1GiB/90CPU120wall。** 仅四个受影响正确性调用，150ordinary确认reserve不动，原eager physical轨迹不重跑。Root先封存最终精确runconfig/spec/inputhash/source manifest及approval、新鲜资源/lock/deadline/预算门，再执行。现读四个内部spec launch_authorized=false，应保留其历史hold事实；若Root最终改true，须重算该spec和外层inputs SHA。运行授权由外层审批负责，不能仅凭target源码可独立接受spec而裸启动。

当前未发现阻断四case的确定源码错误。此决定不认证lazy生产性能/同信息clone/ACTUAL_CLOCK/训练，不直接授予BENCHMARK/LEARNING-READY，也不扩大L20或新seed/规模。

## 纯配置/路径验证

VARIABLE/CONSTANT各只构造S3×2/rho.6 seed710010的eager+lazy配置，没有V6Stepper/start/advance；ordinary各1是保守正确性计费，不谎称physical_evaluations1。primitive()仅剔除radio表示，其余完整物理/public字段canonical精确比较。每user全indices确定乱序比较、首/重/负/末/正反slice/越界，另检查partial deepcopy cache无alias、分支独立扩展和同值；真实JSON recipe roundtrip、完整路径对照、tamper/source mismatch拒绝都在本target计量范围内。

已修正的privacy test先读取tests/v7_public_cases.json完整base_observation，build_view必须成功并schema正对照，再仅添加private_recipe拷贝要求PublicContractError。其recipe含seed，递归hidden-key检查会拒；不再用不完整假obs导致与private泄漏无关的失败冒充通过。直接serialize lazy-in-public同样拒。该测试不表示任意恶意actor/Python对象被沙盒隔离，只验证当前公共数据合同和给定recipe。

## 物理等价验证

S20固定S20×10 seed710010，L3固定L3×2 seed710011；rho.6 variable FIXED5、ALL_LOCAL。spec锁旧raw的physicalcfg/fullresult/receipt byte SHA及old source SHA，代码locked()复核路径项目内及内容，旧receipt必须SUCCEEDED并匹配来源。只读旧raw，不执行旧source。

lazy配置先以明确private_recipe保存、JSON restore，再精确比较全部非radio字段；随后刻意materialize全部未来radio与旧完整数组逐项相等，保证本两case输入完全一致。然后仅一次V7BufferAggregatedStepper物理episode，完整result/normalized projection在科学assert前保存，Fraction累计reward与holding核对；完整full_result仅删四个真实timing key精确等旧raw，不能按失败再加删除字段或用浮点容差。

policy包装调用build_view作生产obs集成检查并hash public/action stream，未validate_action输出且未使用V7JointStepper：**这两case验证fast物理路径与lazy生成等价，不是PublicPolicyGuard/统一M1合法性runtime证据**。ALL_LOCAL旧actor本身合法，但不能由此宣称所有actor均受guard或旧public stream已直接对照；结果明确旧stream unavailable。此范围诚实，不阻断限定等价任务。

## 资源、序列化及计费

wrapper lazy_equivalence case_key白名单四值、固定spec路径和-m scripts.v7_lazy_equivalence argv，90/120/1GiB；exact inputs集合=spec+公共fixture，物理case再加明确3个旧raw引用，全部resolve项目内且SHA匹配。全实际代码manifest另锁源，target generator bundle包含v5_workload/v5_kernel/v6_workload/lazy两模块实际SHA；source_inputs补eager builder/fast/API/env/actor/driver/fixture，避免任意64hex被当源认证。source内容核验均未发现不符。

所有eager纯路径生成、lazy完整materialization、deepcopy/JSON/hash与物理推进都在受限target内，真实wait4收费，不能免费预生成。4case各ordinary1，pure eval steps0、物理actual步数输出并由wrapper tuple汇总evaluation_*，0CF/0training。parent每case预留130=90+40，终态释放同值、实际CPU计入并单列10未测tail。失败/timeout也收费、保留配置recipe/projection/exit，不自动重试/追加删除字段；partial counters未知不得记0。

fullpath审计有意损失lazy省构造/省缓存的生产优势，实际CPU/RSS只代表该验证协议，不作速度声明。四case通过也不能证明任意负载/随机时钟或完整env快照clone；deepcopy radio只是对象独立缓存保证。未来生产必须使用private recipe存储，不能json.default=str或把seed/recipe/public path公开；不能把indexk生成prefix的耗时当“消失”。

## 本轮冻结身份与后续关闭条件

- driver SHA：be3a4e958b4318611303cab6fd6fa23d4a2f1cd78123514841b5a0ede066e1ac
- public fixture SHA：17d8cf4978767cbcf14f1614c0394de00f825396b8b1077d5721634c737925f1
- wrapper SHA：f30cf903746ff3caf6030cf15e5c33f28176870724fce2dee2c6a854f894721e
- lazy-radio SHA：cf44d2bea66953dcd155b5867b7c2fc3d7c9ee4a5299826f94ea19568295ef41
- lazy-template SHA：f37f97f8a624e7e0f66b8ead8265b61f14d86b2b19f937c45959c3a072cb713d
- generator bundle canonical SHA：7863427603249266c80cea74e8ec60a670310423c85338a74371f5c882320dc2

这些身份仅指本轮文件，不替代最终fullmanifest和外层run approval。执行后需fresh raw-first reviewer核PASS/hash/全部任务/censoring/reward/recipe及收费终态，才能记录限定等价关闭；本报告不提前声称运行成功。

## 四项实际raw独立复核与限定采用

2026-12-06后续：raw-first读取V7_LAZY_EQUIV_{VARIABLE,CONSTANT,S20,L3}_1的target result/private_recipe、物理normative_projection/full_result、纯配置eager_config及outer receipts，再核所有输入/源/runconfig身份。只做JSON/hash管理分析，没有导入生成器或执行目标/materialization，没有修改源/raw/根状态。

四run均SUCCEEDED/exit0、target PASS；全source_manifest逐file当前SHA吻合，manifest canonicalSHA与receipt吻合；精确run config SHA及全部inputs SHA也吻合。recipe private_recipe_sha/public_model_sha独立重算通过；剔除radio表示后，四case完整private物理配置与其eager参照canonical精确相等，recipe各pathcount分别1244/1244/24956/4502，与eager数组长度一致。没有将recipe对象冒充完整eager数组保存。path全值/index/deepcopy/restore/private-positive-negative断言在已封driver内通过，reviewer未免费重执行那些目标测试。

S20、L3独立canonical比较：保存的normative_projection==本次full_result去四个timing字段==旧eager full_result去同四字段，result的actual/reference projection SHA与独立计算一致。S20 required200、sumflow=holding15995、124steps/1240ticks、200location/0upload；L3 required6、sumflow=holding23087、1595steps/15947ticks、6location/0upload。完整均值与旧raw相等。原public/actionstream无归档，driver报告UNAVAILABLE，未伪称直接比较；新stream hash是新轨迹证据，不补造旧证据。

|case|targetCPU秒|wall秒|peakRSS bytes|physical episodes|
|---|---:|---:|---:|---:|
|VARIABLE|3.209666|3.264970|23928832|0|
|CONSTANT|0.416230|0.508556|23695360|0|
|S20|29.258818|29.360628|83972096|1|
|L3|9.900029|9.974156|49250304|1|

这4个新目标CPU合计**42.784743s**，不是541.254801s；Root已澄清后者是全V7累计targetCPU。ordinary每case1，共4，是预审保守计费；pure physical_evaluations0与ordinary1不矛盾。所有管理/runnerCPU及未测tail另按已有账本规则，不把上表targetCPU当全项目费用。本reviewer不改累计账本。

**当前决定GO-ADOPT：允许lazy radio/template作为已审同物理、FIXED5、已测scope的实现使用。** 范围是variable/constant对象语义与当前S/L固定参数模板，以及S20/L3两条ALL_LOCAL物理轨迹；静态同key Markov证明与全路径测试共同支持该范围内生成语义。实际新baseline/配置/actor调用仍需其正常科研/资源门；不自动批准L20、其他rho/seed、PublicPolicyGuard/M1同信息runtime、counterfactual episode clone或训练。

没有生产速度结论：两个physicalcase先完整materialize全部path且有正确性比较开销，CPU不是lazy实际生产方案的净加速测量；S20本次29.258818也不优于旧28.01355，不能删掉该费用或解释为科学失败。配置recipe重建与radio独立cache deepcopy不等于整个env clone已验证；ACTUAL_CLOCK、cold-actortiming、应用模型/学习ready仍未由本四case关闭。未来序列化须继续显式private recipe并封全部generator依赖，种子/recipe/cache不能进入actor；不得用default=str掩盖非JSON对象。此限定采用不改旧原始证据，也不授予BENCHMARK/LEARNING-READY。
