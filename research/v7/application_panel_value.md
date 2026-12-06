# Reviewer A：应用成本原始证据、28矩阵及首两条准入

2026-12-06。先读两app cost原始target/result.json、full_result.json及receipt，逐任务核算；再核正式driver/runner新增panel gate与configs/v7/application_panel_manifest.json、28个inner及28个outer。仅标准库JSON/hash分析，不运行/导入模型、不修改方法/raw/预算/根状态、不访问封存条件。本人未编写应用或baseline。

## 原始成本核验

MobileNet seed710101：200任务COMPLETE，全部destination0，逐任务flow和19078=holding，J95.39；reward=-9539/100满足-reward×200=19078。146environment steps、200location actions、0upload proposals、1453physical ticks；receipt SUCCEEDED/exit0，targetCPU7.061530s、wall7.220818s、RSS59219968B。

Gray seed710102：200任务COMPLETE，全部destination0，逐任务flow和3891=holding，J19.455；reward=-3891/200满足恒等式。11environment steps、200location actions、0upload proposals、102physical ticks；receipt SUCCEEDED/exit0，CPU.715921s、wall.860295s、RSS29294592B。

两例支持目标20×10实际可执行、完整全local流时间和成本；两个不同应用/seed不能互比为算法收益，也不能据ALL_LOCAL零upload推断远端链路已验证或joint空间存在。此前引用模型合同中single-host实测+synthetic倍率、idealcap/Markov及Gray量化边界仍成立。

## 完整矩阵静态核验

manifest恰28个唯一run ID：2apps×2streams710201/710202×7策略。ALL_LOCAL只留M0一次；AVG_EFT/CPU_ONLY/SEPARATE各M0/M1，共七策略；rho.6、20×10、cost_only=false。逐个inner目标与manifest app/seed/family/upload rule一致，全部source_inputs实文件SHA吻合；outer对inner字节SHA封印均匹配。28个outer launch、inner launch和panel_authorized目前全部false，符合未释放状态。

seed710201/2是配对开发流，不是确认；每个app/seed七规则共享生成器、任务/相位/radio，单独新实例。inner保留generator/raw测量封印，outer runner根据run ID固定app_panel路径；driver新增明确panel_authorized gate。只改变执行准入，不应改物理/actor或在观察收益后换输入、marks、倍率/报告/时钟。正式元数据翻转后必须重新封inner与outer、完整manifest，不能继续使用本次false文件的旧hash。

M0 common已queue-aware且允许idle，不是FIFO；M1普通remaining-airtime不同算法。全批binding是这些控制器共同behavior，ordered subset在API仍合法。M0/M1共享因果观测/合法动作/协议资源，差值是特定成熟选择规则的效果，不是原创贡献；如把固定upload解释为权限子类，则单独报告action-permission价值。SEPARATE只是phase prior算术proxy，不是识别真实phase或重启旧增强搜索。

## 当前阶段决定

**GO-EXPLORE，仅先释放manifest列出的两条：V7_APP_PANEL_MOBILENET_S1_AVG_EFT_M0_1、V7_APP_PANEL_MOBILENET_S1_AVG_EFT_M1_1。** 各1ordinary、0CF、0训练；这两条属于已冻结28内部，不再额外加两条。Director结合另一独立技术审查、修改且重封这两条权限元数据、fresh resources/ledger/锁后执行。其余26保持hold。不是先看哪种方法有利再决定删策略，而是远端正确性与成本分阶段释放；两条正负或tie都应保留。

smoke若实际全local，仍只能称策略行为/成本smoke，不能称remote已exercise；须核对route比例和真正positive payload。若未触远端而技术门仍有远端证据缺口，先分析为何，另提明确计费的最小fixture，不偷改这两seed/模型或合并未计费episode。

## smoke回收后的必要证据

逐条核full_result/recipe/receipt：200required完成或显式censored、holding/reward/各job flow、input/output字节与work守恒、公开mask与invocation guard、commands/ACK先于上传、不可迁移/非法prebind、上传前缀及complete return。至少报告nonNone候选>=2的真正竞争、M0过滤次数/原因、proposal/validated/committed选择与实际positive payload区间，不能只看upload proposal数或“switch”字符串。检查重建配置相同且两策略外生流配对；二者location动作可因后续观测不同产生分歧，所以总J差不自动识别纯上传顺序的因果贡献。必须用共同状态/位置的额外分析或另审对照才能声称纯排序效应。

资源与正常完成通过后才由独立raw审查释放剩余26；遇协议矛盾/信息泄漏/未知计数/超限先关闭对应门并保留失败。余26不能因两个效果差/好自动重配选择。没有基于tiny锚或两个ALL_LOCAL成本的普遍完整最优声明。

## 可支付性与推断边界

最新静态ordinary205，保留150后非reserve245；首两条后207/余243，全部28完成后233/非reserve217。失败/重复额外计，不重置，CPU/tail保留和deadline以launch最新账本为准。

首两条target CPU保护上限360s，wall串行480s；全28 target上限5040s=1.4CPUh，额外runner管理/trace另计。这些是资源上限，不是实测花费。仅为计划粗算，若14MobileNet/14Gray都等于各自ALL_LOCAL成本，则target约108.884s；远端排队、较长drain、SEPARATE评分及日志可显著增加，不能据此作保证或把5040s计入实耗。只用已发生wait4累计真实成本，预留单列。

两开发world诊断不支持稳健显著性/部署泛化，200任务不能当200独立样本。当前不自动BENCHMARK-READY、LEARNING-READY、training、ACTUAL部署成本或rho轻重扩展；日志在timed audit路径，后续actor-only实际成本接口仍需独立审。保留150确认units、原应用/S/L成本及所有负例，不触GPU、不扩预算。

## 首两条remote smoke原始回收后的余26裁决

先读MOBILENET_S1 AVG_EFT M0/M1的target/result、full_result、physical_config_recipe及receipt，再读research/v7/application_reference_design.md（含实际保存recipe的physical/protocol bounds说明）。不执行模型、不改源码/raw。

两条均SUCCEEDED/exit0、200任务COMPLETE，unfinished=[]，两份完整private config recipe完全相同，证实配对外生世界。逐任务flow求和分别16896/17067，等于holding；J84.48/85.335，reward分别-2112/25及-17067/200，均满足-reward×200=holding。M0远端完成72任务、实际上传2064428B；M1远端完成70任务、实际上传2037550B，全部远端job有正uploaded_bytes且usable已返回。各有102个实际positive upload区间，不只是proposal。真实多候选竞争60/66次，single52/49次，eligible112/115次，与分项相加一致。规范记录标逐boundary守恒与holding/allowlist检查；这提供了应用层真实remote traffic/完成证据，不应再称仅ALL_LOCAL probe。

M0/M1 targetCPU6.951729/6.877868s、wall7.120605/7.069884s、RSS约59.90MB，两次均在原180/240/1GiB限内。不能据它们承诺CPU_ONLY/SEPARATE所有长队列成本，也不能据完整返回认证所有pause/resume边界。

**决定：GO-EXPLORE，支持释放既定manifest余26，不改source、物理、参数、模型或策略；只按Director授权变更这26的auth/review元数据并重封。** 不重跑首两条、不加替换seed、不把28改成30。需要独立技术Reviewer B与新鲜资源/ledger/manifest门；失败/超时计费并保存，科学或计量矛盾立即停相关余队列。当前两例没有暴露阻止继续这套有限成熟诊断的价值问题。M1在这一个world比M0差.855模型ms应保留，是这两成熟规则在一个配对流的观察，不是广义M1失败；ALL_LOCAL同seed尚未执行，**不得用cost seed的95.39计算gain**。

如果当前已用207ordinary，余26后233，仍有600-150-233=217非reserve；这是当前快照，launch应重核。前两条实际合计13.829597 targetCPU秒，不是其360s保护上限；剩余26 target保护上限4680s及管理预留不是实耗。预计费用仅作排程，后续逐receipt累计，不能将28上限转记为发生CPU。

## BENCHMARK-READY还缺什么：按当前阶段而非投稿门槛

reference_design的最低路径合理：完成28内既定、独立固定的同信息可行reference（ALL_LOCAL及AVG_EFT等）和成熟挑战者，再对相同保存配置做只读物理/协议下界算术，不必先实现新搜索oracle、完整200任务最优或重跑162。offline按每world挑七者最小只是portfolio envelope，不是单一deployable causal policy；逐个固定policy的结果应全部报告，不能用两world估出随机控制最优。tiny27只适用于其fixture，不是应用最优。

现有cost recipe分析中的MobileNet物理LB37.679235/protocolLB66.22/local-onlyLB95.39、Gray物理LB4.726695/protocolLB18.455，只是**cost seed配置**的算术，不能直接用于本smoke或其他panel seed。每个world应从其规范actual_work_ms十进制、release与用户peak rate重新计算配对LB并注明code/config hash。用peak edge速率作乐观物理bound，不能用Q/P平均供给替代瞬时最大；protocol/grid bound须按descriptor→binding→ACK→上传commit及各serial stage分段ceil、传播和公开mask条件成立。bound放松忽略争用/cap，不保证可达；差值不是learner可回收空间。read-only配置算术不暗跑模型，不产生额外physical评价。

完整28之后要独立raw审查：全任务完成/删失及失败、matched references、所有策略有效upload行为/竞争差异、控制成本与量化、强简单策略追平程度，以及physical/protocol bound是否相容。若需要给具体未闭合的pause/resume/hidden-history缺陷补证，才另行冻结最小收费fixture；reference_design可选12ordinary/12CF包不是BENCHMARK-READY自动支出或强制投稿门。优先复用真实同source/合同的已有证据，避免冗余验证。

BENCHMARK-READY意味着该有限基准合同可用于有解释力的后续机制比较，既不要求先出现新方法正效果，也不要求完整论文理论/真实Linux测量。反之，只因两简单rule已有真实remote并部分有效，也不能说所有可能方法无价值；需完整对照和可利用/不可利用差距的证据。两开发world的统计局限照实保留，不授GO-CONFIRM/SCALE/LEARNING，训练和封存确认仍closed，无ACTUAL部署收益或TMC原创声明。
