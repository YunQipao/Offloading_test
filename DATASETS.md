# 数据与可追溯边界

文献输入：7份用户本地授权PDF，research/paper_inventory.json保存内容hash/page count；不向GitHub上传或重新分发完整PDF。它们是文献，不是MEC负载数据。

已执行：9项确定性基础设施探针；C01固定合成配置集（11检查入口，17event/7CPU参考）。data_version=none，无随机采样，无真实移动/无线trace。每次event的具体手定配置和全部trace保存在唯一raw result中；schema内seed=0未被任何随机发生器使用，父登记seed=null。准备失败没有加载实验数据。

C01模型参数用于因果/守恒手算，未经验校准，不代表实际发生率、真实移动trace或部署收益。没有使用云cluster trace映射移动负载，没有商业API、模型训练、专用硬件或真实5G原型。128网格与封存随机seed未执行。外部数据进入前必须审许可证、字段/采样、映射假设和内容hash/不可变副本，当前runner拒绝外部data_version。


## 恢复E1与在线提案的来源
已执行24E1全部data_version=none，手定合成配置，无真实业务/移动trace。seed0未采样随机流，B的有限先验分支为明列模型、不是实测loss分布。每个固定实际分支只有一次evaluation，不产生统计置信区间。
拟online E2参数：P5 DOI10.1109/TMC.2025.3603064正文物理p10默认100–1000Mcycles、60–120KB、终端0.6–1GHz、MS50GHz、deadline1s，Director再次核读本地提取1095–1117行。仅采用任务/终端量级，不复现论文。remote1Gcycles/s为50G总池固定1/50切片；2/6Mbit/s、10/40ms传播、Markov p.9、±25%CPU误差、控制包大小、Poisson/sec与负载映射均是显式合成代理，非原文实测。源P5还有非零结果0.1–10KB，本online代理暂只评价CPU完成，忽略结果下载，故不称完整端到端用户完成时延。后续若研究结果交付须补其链路，不把忽略输出造成的结论外推。


## 恢复最终检查点（2026-12-04）
封存CPU vectors来自固定seed202612031..34的stdlib randint静态输入生成，runtime seed0无随机采样，所有数据仍合成E1。不是移动trace。TSCH/NR标准与2019IoT paper只支持条件语境，不是本方法真实测量数据。
## V5 final checkpoint — 2026-12-04

Only explicitly synthetic main-law-v1 marks and Markov host/radio paths; data_version=none. No real mobility/application/cloud trace or Linux/network measurement. Two exploration seeds opened after source/design freeze; immutable paired components. Sources/physical meanings/sensitivity gaps in research/v5/designer_public/parameter_sources.md. No deployed frequency/performance inference.

Earlier entries above are preserved history; old launch plans do not authorize new calls.
