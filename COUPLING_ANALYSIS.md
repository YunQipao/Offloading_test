# V6最终裁决

实际MLP与3个PPO80训练及110普通评价已完成；当前方法NO-GO晋级，广义A-QN1 INCONCLUSIVE/非活动归档。无GO-CONFIRM/GO-SCALE，封存确认未打开。详细完整矩阵、原始证据路径与局限见[V6_REPORT.md](V6_REPORT.md)和research/v6/{learned_results_analysis,final_value_review_a,final_reliability_review_b}.md。

以下保留早期预登记/源码/运行中记录，未执行等字样为当时状态。

---

# V6 四格实际诊断更新

48个预登记成熟基线案例全部COMPLETE，40任务全量holding/40恒等式核验通过。固定时钟AVG的CPU×无线交互为7.225/4.100模型ms/任务；成熟SEPARATE在C/D相对AVG的固定时钟收益分别为：流1 .075/.800，流2 7.775/5.975。计入真实决策时钟后，流1对应退化4.525/.325，流2改善6.775/4.775。因素有条件性作用，成熟机制收益异质，不能推导出复杂联合学习的必要性。

模型中出现并发位置选择：两条流有6/5次多绑定决策、最大批量6；但所有基线路由仍主要在本地与edge3之间，edge1没有被选择、edge2极少。完整eligible-upload列表未序列化，不能把缺失计为零。CPU出队时刻不等于实际开始获得配额服务。完整表、资源统计语义、原始文件哈希及局限见research/v6/factorial_analysis.md。

本轮训练和评价只学习卸载位置，所有方法共享成熟上传规则；不宣称已学习联合上传/CPU动作。两条外生流不是足够的总体统计样本，相关任务不充当独立重复。同信息精确参考仍未实现。本节是实际E2合成仿真诊断，不是真实Linux或移动网络测量。以下历史分析保留。

---

# V5 coupling hypotheses (not yet experimental findings)

## PriorityA-QN1
Anuploadchoicedetermines radiooccupancy andwhenajobjoinsonefixedexecutorreplca. Thatarrivalchangesfuturequeuedelay andsharedcapuse, soitsmarginalcostdepends onotherdevices'pendingandfuturecausallyobservedrequests. Network-onlyaverageCPUchoice andCPU-onlyfrozen-linkchoice mayconflict; aone-passseparatecontroller maymissotherjobs'externalities. Exactquota-calendaroraction-conditionedendtoendEFTmayalreadycapturethem;thatmustbetested,notassumedaway.

Limitsbeforeanyresult: smooth/uncappedservice,noCPUcontention,negligibleuploaduncertainty orjobsspanningmanyperiodscanremoveusefultemporalinteraction. Comparemodel'sactualdeliveredservice,notjustadvertisedQ/P. cpu.maxisMAXnotguarantee; cumulativecpu.statnotexactremaining/phase. Deployablecontrollersmustnotsee actualfuturehostavailability orphase. Reports/decisionworkcosted;dataandfeedbackdirectionsmustbephysical,notarbitrarilymerged.

Neededcontrasts: bothphysicalfactorspresentinallruns;network-onlyandCPU-onlypolicyablationslabeledinformation-useablations,separatecontrolsamelegalcapabilities,jointmaturecalendar,strongsame-historypredictor/EFT,smallcausalexact. Changinginformation/actionspace cannotbecreditedtoalgorithm. Designerfreezesoneprimarymetricandmeaningfulcriterionbeforeoutcomes;no universalpercentagewinrule.

## DormantC-WSC
Servicecode/modelmayexistandbelegallyprefetchedwhilefuturetaskinput/actualbranchdoesnotexist. DownloadandCPUpreparationoccupyexplicitresourcesbeforeasharedreadyenvironmentcanserveconcurrentworkflows. Preparingpotentiallaterworkcanblockcurrentproducerthatwouldrevealwhichserviceneeded. Warm/allavailable/noncompetinglimitscheckthisclaim. OrdinarySDTS+costedcacheeventreplanning mayfullysuffice.

## DeferredB-V5-1
Validprefixretentionchangesremainingworkandwheredataexists;placementchangesfetch/recomputecostandliveworkingcopies. Hardmemorycanforcefrontierchoices,butcorrectfingerprints/referencesarepriorartandspill/scratchmustnotbeomittedtomanufacturebenefit. No-reuse/nonbindingmemory limitsmustcontractproposedcoupling. Exactbackendcompatiblecanonicalidentityandactiveimmutableobligationsmandatory.

Allthreearecandidatecouplingswithprimary/sourcegrounding,notalreadyprovednovelcontributions. OldB2-B2C3/A1negatives remain; nosource/modelreuseimpliesuniversalradio/computejointoptimizationnegative.
## V5 final checkpoint — 2026-12-04

Actual calendar loses to separate and cheap controls on both streams. Fixed5ms calendar/separate/predictor have identical complete actions, jobs, workers and report histories. This rejects added joint-search value on these histories, not physical coupling generally. Clock intervention is not a CPU-by-radio environmental factorial; sparse effective choices and approximate known-frontier forecasts limit interpretation.

Earlier entries above are preserved history; old launch plans do not authorize new calls.


## V6 进行中补充

V6新增：旧固定时钟样本就绪上传竞争为0；不构成一般解耦定理。初始四格统一host=1以移除配额容量混淆；32次ACTUAL_WALL主对照尚未执行，其交互只能解释为包含内生控制成本的运行效应。见PROBLEM_DIAGNOSIS.md及research/v6/model_contract.md。
