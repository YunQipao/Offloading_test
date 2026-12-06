# Reviewer A：先补真实CPU应用证据的框架裁决

2026-12-06。独立读scripts/v7_application_measure.py、configs/v7/application_measure.json，再读research/v7/application_contract_options.md；结合此前已审S/L实际生成器、cost原始记录和参数证据。未执行/导入应用、下载权重、改代码/参数或访问封存条件。本人不是应用作者。MobileNet网页核查级别沿用SystemModel报告的PARTIAL_FULL_TEXT，本轮不声称重新全文验证。

## 当前阶段决定与覆盖主张

**建议先完成这一轮、一次性限定的实际CPU应用补证，再冻结最终baseline/训练分布，不自动启动84面板。CONDITIONAL GO-EXPLORE，正式训练继续HELD。** 理由是用户明确要求1–2个真实CPU应用，当前S/L只是论文量级generic E2且output=input/3纯合成；实际应用输入/计算/结果合同能填补具体缺口。当前尚无S/L baseline正面结果，前瞻固定应用合同和测量scope有利于避免按收益挑参数。这不是要求新应用先证明创新，也不要求正offloading收益。

保留S/L已审abstract-cap模型、全部成本和负例，不用Gray或MobileNet秒数回填成S/L循环数校准；不重置预算或抹去原范围。应用测量提供某个reference host上实现的可执行性、阶段CPU/wall及精确wire/output字节，不建立手机/edge速率比、实际无线分布、quota或Linux minimum service。结果中必须并列“host measured”与“文献/合成系统比例”，不能把前者乘一个未经说明的GHz比当手机证据。

## 最低合理scope与收费

建议最多先释放**两项分别独立审查的测量配置，各一次进程、各1 ordinary，共2 ordinary、0CF、0训练start/config/step、GPU0**。重复操作是该进程内部benchmark repetitions，完整记录次数和每次结果，不伪装独立应用/设备/随机评估。所有import、权重加载/输入生成、warmup、校验、写盘及失败都纳入外层进程实际CPU/wall/RSS收费；只把kernel部分另列也不能免费隐藏总成本。总预算不增，launch时核验确认reserve与deadline。

1. **Gray：** 现有源码一次warmup+100次timed，固定640×480 RGB uint8、输入921600B、输出307200B，NumPy整数77/150/29加权实现。1CPU/1thread、1GiB、30CPU秒/60wall秒外层硬限额。保留种子/输入输出hash、五个手算anchor、每次CPU/wall与hash。这足够回答这一实现的成本与结果合同，100次不是100个独立实验；无需为形式增加三进程或换OpenCV再跑一轮。它是真实执行的CPU图像操作（完成之后才可如此称），输入为合成图；不是OpenCV bit-exact或已测移动图像服务。
2. **MobileNetV2分类：** 先写可审源码/config，固定官方IMAGENET1K_V2、实际兼容版本、权重hash/来源、CPU eval/inference_mode、单intra/inter-op线程、一个固定有权使用JPEG及字节hash、一个top5结果binary schema。建议一次cold-start加载单独计时、一轮显式warmup、固定10次warm完整操作即可；预定上限不能根据看到收益增加模型/图/quality/seed网格。外层CPU/wall/RSS上限须依据依赖体积和可用资源独立审核，不能假装Gray限额足够。依赖/权重尚未可用时先读元数据及确认允许路径/条件，不静默安装或下载大包，不自动多加测量。

一进程每应用不足以刻画host波动或任务总体，这应作为限制写出，而不是用额外seed扩展搜索。若确有计时故障或冷启动异常，可申请明确另计的一次补测；旧失败保留，不免费重跑。若分类依赖/成本不适配，保留“未测选项”，可用一个已测应用满足1–2范围，不能声称已有两个真实应用实证。

## 具体合同与证据所需

Gray源码测gray()包括uint32转换、内存分配、算术及uint8转换；hash/fsync在kernel之外但外层仍收费。它排除JPEG decode，因为wire是raw RGB，这必须是全local/edge共同协议。一次warmup兼作expected输出，另有五anchor；同实现hash重复一致是确定性检查，不是独立完整正确性证明。通信主导须由测得CPU成本和披露的link模型判断，不能预先写成必然负结果。

分类必须测decode→固定resize/crop/normalize→CPU inference→top5选择及序列化的完整链，另列各阶段，内存读取已经编码JPEG不能当免费预解码。冷模型load另列；部署中是否预加载固定，不可local每次加载而edge免费常驻。JPEG wire bytes不是602112B float32 tensor；预resize/raw传输是另一合同，不能混配。top5可定义count+5×(uint32 class_id,float32 score)及固定endianness/score语义，报告实际encoded长度；协议headers与ACK另由系统模型收费。top5定义logit还是softmax probability必须冻结。所有route使用相同weights、预处理、类别/输出要求。

生成的或已授权自然JPEG可用于成本，不能据单图/随机内容声称分类准确率。检查输出维度/finite、同输入重复top5一致性（容许已说明的浮点规则）、端到端结果可解析。留版本/CPU型号/affinity/线程/库构建信息、输入输出及代码config hash、逐次CPU/wall和RSS。权重可公开获取不等于可任意再分发；不下载ImageNet或把权重打入公开成果作为必要步骤。

## 剩余空间与后续冻结

完成这最多两项后，一次性决定“Gray负对照+分类主线”或仅一应用验证层，保留所有结果，依据用户应用目标、合同可执行性及资源可行性选择，不依据哪项offloading有正增益。S/L仍可作为原先文献量级E2机制边界，与应用结果分别报告；应用host时间不校准S/L，也不能把one-third偶然等于Gray字节比当S/L真实应用依据。

最终baseline panel的规模/rho/网络/信息与动作需在性能结果前冻结。已有L3×2不足代表中规模，若继续L20方案仍需此前要求的单独成本门；应用测量不能抵消这个限制。84不是既定必跑任务，可在冻结时依据剩余预算缩成有判别力的预注册panel，不应为了维持旧数字自动耗费资源。成熟简单baseline和同信息M0/M1对照之后才判断优化或学习空间；不要求在这轮CPU测量之前完成新方法原创证明。

## 失败范围

Gray或分类通信占主导/本地最佳是有效应用边界，不否定整个M1；分类耗时长/依赖不可用是成本可执行性限制，不证明算法或课题失败。输出错误/CPU-GPU路径不符归应用正确性门，停止相关测量推广；正结果也不证明joint收益、手机适用、Linux cap真实性或创新。当前裁决仅支持有限补证与最终分布冻结准备，不自动赋予应用MODEL/BENCHMARK/LEARNING-READY、不自动84运行、不增预算、不触GPU。
