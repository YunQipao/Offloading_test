# V7平台测量文献补充：公开正文而非摘要校准

2026-12-06，Literature Agent。本任务只读论文/官方文档；未下载数据集、安装artifact、运行模型、操作cgroup或改变冻结S/L参数。本文不授予MODEL-READY。

## 1. SoCC2025：取得作者公开正文

[作者公开PDF](https://sarthak-chakraborty.github.io/publications/YAAS_SoCC25.pdf)，9页，标题CPU-Limits kill Performance: Time to rethink Resource Control，作者Shetty等；[ACM proceedings](https://doi.org/10.1145/3772052)核验pp125–133及[DOI10.1145/3772052.3772219](https://doi.org/10.1145/3772052.3772219)。[arXiv2510.10747](https://arxiv.org/abs/2510.10747)初稿2025-10-12，vision paper。**PARTIAL_FULL_TEXT**：实际阅读PDFpp2–4（§2背景、Fig2、§3.1–3.3），p6/§4.1 YAAS。不是本地实测。

可提取的具体事实：§2以100ms配额周期说明上限；Fig2的600m例子对应60ms CPU/100ms，多线程可能跨核更快耗尽同一配额。两pod排队例使用各30req/s、每req10ms CPU、各300m限制；图说明典型微突发可跨周期排队，不能当成原始实验轨迹。§3实验使用EC2上的DeathStarBench HotelReservation/SocialNetwork，对limits/requests/负载作比较。正文没有提供足以重建V7随机供给路径的完整period-sweep/逐时隙CPU轨迹或本机校准数据。

**Artifact核验边界：** 实际检索题名+artifact/github及YAAS+作者；作者论文、作者主页、ACM与Illinois页面可达，未找到可明确对应这篇vision paper的公开YAAS复现仓库或原始配额轨迹。文中引用的Cilantro/Autothrottle artifact是其他系统，不是本论文artifact。搜索到的同名npm YAAS和无关个人项目不能归属本论文；未下载/执行。没有检索到不是不存在证明。

## 2. SMEC NSDI2026：实际正文提供的是资源竞争证据

[USENIX正式PDF](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf)，[官方发表页](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao)，正文pp1759–1776；PDF含封面，物理页与印刷页差1。**PARTIAL_FULL_TEXT**：PDFp4/§2.3、p9–10/§5.2–§7.1、p19/AppendixB。全文文本搜索quota、cgroup无匹配，结合所读机制，只能说这些段落没有quota轨迹校准，不能宣称排除全部相关内容。

所读实现使用CPU affinity动态分配核心，调度cool-down100ms；这个100ms是资源分配冷却时间，**不是CFS配额周期**。处理时延用最近10请求的中位数。测试边缘为Xeon Gold6430，关闭超线程并使用24cores；CPU应用是FFmpeg H.264视频转码，4K60fps/20Mbit/s，竞争诊断用stress-ng。它支持真实MEC计算与无线竞争存在，但没有验证V7理想bucket。其SLO/允许early-drop与V7所有必需任务平均流时间不同。

[官方GitHub组织](https://github.com/smec-project)实际查看Repository Map：edge-manager、client-prober、edge-applications、auto-evaluation、smec-measurement及srsRAN fork。仅核验组件/可用性，未克隆/执行/复现、未认定全部公开数据具备某项许可。该系统涉及RAN层调度和多核管理，不能把其权限视为普通租户应用的既有权限。

## 3. 官方内核文档对理想模型的限制

[Linux CFS Bandwidth Control](https://docs.kernel.org/scheduler/sched-bwc.html)，实际阅读Management/System-wide settings/Statistics/Hierarchy/Quota caveats及Examples，**PARTIAL_FULL_TEXT**。它给出：默认slice5ms；父配额耗尽可阻塞仍有本级余额的子组；已分到CPU的slice可保留少量未用runtime，典型每CPU至多约1ms；cpu.stat是累计统计。示例Q10/P50ms是20%上限，Q20/P50并burst10ms是另一种显式burst合同。这些是文档行为例子，不是当前服务器的配置或观测。

## 4. 给V7的结论（以下为本项目推断）

**可以校准什么：** 上限、耗尽后等待、微突发跨周期积压、共享竞争与周期尺度具有文献机制依据。SoCC的100ms/30ms/60ms例子可作独立解析检查的前置素材，前提明确简化条件、逐例计费，不能把论文图示改名为本机实验。SMEC可为通信与CPU共同影响端到端时延、简单历史预测及实际控制权限提供依据。

**不能校准什么：** 两篇都不给出V7隐藏phase/host-state Markov转移矩阵、服务保证、报告成本或“前Q毫秒连续服务”的实测分布。不能用一个跨核累积上限将单线程固定服务速度推出来，也不能把SMEC100ms冷却周期复制成quota校准。任何直接导入这些数字的模型只能是已说明的E2假设。

**是否否定ideal_bucket：** 未发现作者对项目具体实现进行验证或逐点反驳。Linux官方机制明确表明“任意Linux容器都等价于每周期重置、无残留、无父级影响、已知固定前Q服务窗口”这一普适等价主张不成立。它不否定一个明确定义、无保证的理想周期cap作为E2受控抽象。不能从不完整物理校准直接推出课题NO-GO；同样不能从文献存在quota现象直接给MODEL-READY。

可接受的限定路径是：将S/L明确标为文献驱动合成任务，periodic cap标为理想上限合同，并给无cap/平均供给/有host contention的公平边界；如果核心主张依赖Linux残留、父级、每周期burst或实时quota估计，则必须另取实际安全隔离测量或可公开复用轨迹，当前文献不能代替。是否足以进入模型审查，由独立Reviewer判断，本文不变更冻结参数。

## 5. 访问与证据限制

作者PDF正文文本可读；尝试SoCC PDF页面截图返回工具content-type错误，因此未声称对图中所有曲线进行视觉读取，也没有从图像估计性能数字。EC2机型、内核/完整quota矩阵及YAAS逐运行日志未在本次所读段落确认。SMEC公开论文和组织不是本项目部署。未用摘要缺少关键词证明原创性或排除近邻。本文更新的是证据访问层级，早期只有IBM摘要的事实作为历史保留，不覆盖。
