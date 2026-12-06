# V7最新五项测量独立raw复核

2026-12-06，Reviewer B。先读五run的target/result、receipt，再读matched full_result、CNN setup/20条operations/实际input.jpg和Gray旧raw对应hash，交叉核当前源码manifest及exact inputs；采用纯JSON/hash管理脚本，未导入torch/模型/执行实验、未改源/raw/根状态，未读sealed。旧理论/预审意见只在raw核验后作为范围依据。

## 来源与收费证据

V7_MATCHED_ANCHOR_1、V7_RGB_GRAY_BATCH_1及三个V7_MOBILENET_CPU_*_1均outer SUCCEEDED/exit0且target PASS；每份receipt source_manifest逐文件与当前源hash相符，inputs_sha256全部实际文件相符。五run分别一个目标进程，应用内部1000/71次调用不虚构更多独立评价或训练。本报告未改budget；Root报告199ordinary/162CF/0training，其全局累计账本由Director负责。

## matched确定API合法M1证书

raw full_result三job (release,C,flow)=(0,25,25)/(10,37,27)/(20,49,29)，holding81、mean27，5steps/49ticks，3location/0upload proposals。所有decision proposed==validated，commit为5/15/25/35/45，对应调用0/10/20/30/40，没有晚验证增权或unknownID实际绑定。source统一guard在调用时先detached view再校验policy输出；initial负向纯APIcheck记录unknown0被拒，只有一次physical episode。

local必要界25/27/29，remote必要界37/38/39，raw正好达到每job最小界；与此前独立协议/CPU服务推导一致。因此**可确认该完全确定path、FIXED5、PublicAPI-at-invocation合法M1类的offline=causal optimum J*=27ms**，包括该类允许的delay/subset/pause策略。不能称原Kernel全部wire action optimum：原late prepare可接受调用时未知ID猜测，J17手推反例边界仍存在；也不是一般随机反馈因果oracle或S/L最优。旧等待全部描述符162类J37合法，受类startup约束；不需要篡改旧raw或宣称其错误。

## 灰度batch：旧短CPU异常的交叉证据

input/output SHA与旧Gray100精确相同，921600→307200bytes；新1warmup+1000 contiguous calls，CPU1.181673758s、selfru1.182743s、wall1.185576789s，均值分别1.181674/1.182743/1.185577ms每kernel。outerCPU1.433194s、wall1.662104s，包括启动/输入生成/校验/写出，不重复加selfru。

这证明该实现工作非零且批量process_cpu与rusage接近（约.09%差），解决“以旧median0解释CPU工作为零”的风险。旧66/100零CPU记录保留；metadata声明clock resolution1ns，不能仅由新批量记录确定旧零值的具体根因。raw limitations中“resolution artifacts”不是独立根因证书，应解读为有效短时钟测量异常待说明，不能删旧值或据此声称精确逐task CPU分布/P95。

## MobileNet真实CPU应用任务

三个JPEG实际文件size/hash均精确匹配result和setup，三case各20条segmented operation、输出hash稳定、4000B、概率和误差<1e-5；source使用官方本地weights SHA、weights_only、CPU eval/inference_mode，warm及batch完整decode→V2transform→forward→softmax→float32序列化，无预变换tensor缓存。20+50+warm=71次同输入调用，非71独立工作负载；三合成输入不是照片数据集或accuracy验证。

|case|JPEG bytes|batch CPU均值ms|batch selfru均值ms|batch wall均值ms|outerCPU秒|
|---|---:|---:|---:|---:|---:|
|smooth|13439|18.885787|18.939480|19.024050|6.536847|
|mixed|123121|20.296813|20.361760|20.461740|4.503521|
|noise|232962|21.448670|21.450920|21.530535|4.596403|

50call batch CPU与selfru差约.28%/.32%/.01%，支持本机温态完整任务平均CPU工作量级，不能把均值当独立分布或统计显著比较。分段softmax CPU多为零、decode等也有零，不能据此认为无需计算；使用整体batch交叉均值评估CPU，分段wall/原始CPU均保留。冷构建/权重加载CPU约127.762/85.853/86.103ms，明确排除imports和weight read/hash；JPEG encoding属于本合同pre-release，outer包含这些成本。不能将cold初始化或外层CPU差解释为synthetic内容造成的温态模型性能。

## 可关闭与仍开放的gate

可关闭：五项有界测量实际完成、deterministic matched API合法M1tiny精确证书、一台参考CPU上已指定NumPy灰度与MobileNet完整温任务的输入/输出bytes及batch成本可复现证据。保留20segmented样本、50batch均值和outerprocess三种scope，不混加。

仍开放：手机/edge多硬件速度比、GHz/IPC/模型cycles换算、真实无线、Linux CFS quota最低服务/cgroup、自然图片分布/accuracy、部署频率/内容因果性能、S/L正式应用校准或自动改资源比、一般优化headroom与正式训练。不能以这些应用结果重新拟合冻结S/L CPU率、将batch均值直接塞入模型造成结果后调参，或授予BENCHMARK/LEARNING-READY。未批准任何新目标调用或公开发布。
