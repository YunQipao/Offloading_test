# B2-B2 归档后的旧候选复核次序

Director 建议先复核 **B2-B3 的真实部署与信号可见性**。这是下一次事实核查的优先级，不是已经选定新主线、证明原创性或批准实验。独立证据表见 `research/v4/next_topic_evidence.md`。

研究证据成熟度仍是 B2-B2、I0-A 较高；优先核查其他方向，是因为继续修补其当前方法的价值有限，不能把未实验的题目当成已经更好。

|复核次序|候选|必须保留的否定／覆盖证据|剩余具体问题及第一步|
|---|---|---|---|
|1|B2-B3：quota 时间结构感知卸载|周期配额、节流及其尾延迟影响已知；已有周期供给理论与 SoCC／NSDI 系统工作。增加“相位感知”名称不构成新发现。|在真实受限 MEC 租户中，是否有端到端历史／队列预测之外的可见信号？先查现有部署、内核版本、父级限制和接口，不人为限额制造需求。|
|2|I0-C：版本有效性驱动撤销与部分复用|TTL、新版本替代、依赖失效、增量重算和缓存复用均成熟；当前没有完成具体语义契约和实验。|找一个可核查的 CPU 应用，说明哪些运行中工作随版本变化失效、哪些部分仍然有效。先与版本键缓存、依赖指纹、引用计数及合作式取消逐项对照。|
|3|B1-M1：有限结果缓存／回传|有限缓冲、阻塞、背压、结果队列及普通转发已有研究。此前缺乏问题真实性证据，不能写成实验证伪。|真实输出是否足够大、存活足够久，以至普通内存、磁盘暂存、过期回收和转发仍不足？先核实输出生命周期与平台存储契约。|
|4|I0-A：在途承诺感知异步卸载|在途状态、历史记账、预约和晚绑定已知；原在线非伤害假设失败，窄反馈年龄改善仍不及必要对照 P。|有限无线与有限 CPU 承诺是否存在不能由普通历史记账／预计到达日历解释的控制边界？先查具体接口和近邻，保留 H 失败及 Z 不及 P 的结果，不再调参救旧机制。|

## 为什么先看 B2-B3

底层机制有可直接核查的官方语义：[Linux CFS bandwidth](https://docs.kernel.org/scheduler/sched-bwc.html) 给出配额、补充周期、父级限制和统计；这些描述已阅读相应部分。它提供 CPU 使用上限，不能直接变成最低服务保证。`cpu.stat` 累计量也不是精确实时配额余额。

最近强近邻已有明确覆盖：[SoCC 2025 CPU-Limits kill Performance](https://sarthak-chakraborty.github.io/publications/YAAS_SoCC25.pdf) 的摘要及前部正文讨论限额的性能危害；[NSDI 2026 HarvestContainers](https://www.usenix.org/system/files/nsdi26-hall.pdf) 的摘要、引言／设计相关部分讨论容器隔离与空闲 CPU。前者不等于移动边缘测量，后者依赖平台级控制。受限租户的卸载选择可能不同，但权限差异本身不是原创性。

与 B2-B2 相比，B3 的优势是底层状态、统计与失败机制较容易做事实核对，普通 CPU 足以开展后续验证；主要风险是场景可能不成立、信号不够可辨识，或端到端完成时间预测／限制线程数等简单机制已经足够。它目前没有比 B2-B2 更强的正面研究证据。

复核的停止条件也应明确：目标业务无相关配额；租户不能得到有用信息；父限额／竞争使信号失真；普通配置或相同信息预测器已解决问题；贡献实际退回云容器调优。此时停止该候选，不转向人为配额和有利参数。

I0-C 的语义来源、B1-M1 的输出依据和 I0-A 的新接口若出现更强证据，优先级可以改变。当前不批准任何新课题代码、仿真、容器配置或资源消耗，原累计预算与截止时间不变。
## V5 final checkpoint — 2026-12-04

V5 supersedes B2-B3-first fact-check priority: A-QN1 actually explored and enhanced search archived, not all quota questions disproved. C-WSC is next DORMANT application/body-verification candidate; exclude SDTS/He/service-cache overlap before implementation. Its12-unit initial fair plan exceeds7nonreserve now. B-V5-1 needs precise version/application/memory semantics. I0-A H/nonharm failure and P challenger remain binding. No automatic new topic/method round or reserve use.

Earlier entries above are preserved history; old launch plans do not authorize new calls.
