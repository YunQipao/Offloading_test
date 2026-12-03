# 数据与可追溯边界

文献输入：7份用户本地授权PDF，research/paper_inventory.json保存内容hash/page count；不向GitHub上传或重新分发完整PDF。它们是文献，不是MEC负载数据。

已执行：9项确定性基础设施探针；C01固定合成配置集（11检查入口，17event/7CPU参考）。data_version=none，无随机采样，无真实移动/无线trace。每次event的具体手定配置和全部trace保存在唯一raw result中；schema内seed=0未被任何随机发生器使用，父登记seed=null。准备失败没有加载实验数据。

C01模型参数用于因果/守恒手算，未经验校准，不代表实际发生率、真实移动trace或部署收益。没有使用云cluster trace映射移动负载，没有商业API、模型训练、专用硬件或真实5G原型。128网格与封存随机seed未执行。外部数据进入前必须审许可证、字段/采样、映射假设和内容hash/不可变副本，当前runner拒绝外部data_version。
