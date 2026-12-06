# 新灰度batch与MobileNet CPU应用测量独立预审

2026-12-06，Reviewer B。先读旧V7_RGB_GRAY_CPU_1 target/result、100条operations和outer receipt，再静态读work/v7_gray_batch_proposal.py/spec、work/v7_mobilenet_measure_proposal.py/config_templates及logs/v7/app_env_setup_1/cpu_environment_verified.json。只读管理分析，没有调用kernel、torch、模型forward、安装或训练；旧raw未改，sealed未读。

## 旧CPU时钟证据与新batch协议

旧100条记录中66条cpu_ns=0，median0、sum27528061ns，wall sum135689759ns；outer目标CPU0.497235s、wall1.4098876975s。clock metadata为CLOCK_PROCESS_CPUTIME_ID、声明resolution1ns。因此可确认存在短CPU计时的异常/有效量化或计时环境限制，不能把0读数解释为0工作；但**仅现有raw尚不能确定具体根因就是clock分辨率**。源码Gray limitations中“short CPU zero values are resolution artifacts”建议改成“short CPU zero readings do not establish zero work; effective timing behavior requires batch/rusage crosscheck”，避免把待验证原因写成定论。原100call结果应原样保留，不能用新batch覆盖或择优替换。

**科学scope GO：唯一V7_RGB_GRAY_BATCH_1，1ordinary/0CF/0training，单核1GiB/30CPU60wall。** 同seed/kernel/尺寸/anchor，1warmup+1000连续calls，共1001kernel操作但一个microbenchmark/environment replicate。CPU/process_time、self rusage、wall外括交叉核验合适，loop无逐call计时/hash/fsync；最终dtype/shape/hash检查保留。batch均值不构成逐任务CPU分布/P95，差值含loop/timer边界差别，不从三counter中挑最低者报CPU。outer wait4计整个process，不能再把self rusage加一次。batch改善测量协议而非改变任务/模型效应准则。

## MobileNet三个case科学scope

**科学scope GO：smooth/mixed/noise三个固定case各1ordinary，共3ordinary/0CF/0training。** 每case一个新进程/seed，1warmup+20segmented+50连续完整task，共71task calls；synthetic同一JPEG在该case内重复，不是71独立环境/图片/训练样本。三个case分开登记，不能一call内部循环三个case隐藏计费。CPU-only、单核2GiB、60CPU120wall，不保证一定完成，失败收费无自动重试。

版本环境receipt支持独立.venv_v7 torch2.7.1+cpu、torchvision.22.1+cpu、Pillow13、numpy2.2.6，无CUDA/线程1；这只是setup证据，不是已测forward。proposal weights=None构建、local固定SHA权重、torch.load(weights_only=True,map_location=cpu)、strict state加载、eval/inference_mode，未调用HTTP下载路径、SGD、backward、冻结旧task optimizer或GPU。enum只提供V2transform元数据，没有隐式权重下载。所有应用输入是明确合成smooth/mixed/noise，不是自然图像/真实mobile数据。

每warm task实际JPEGdecode/load/convertRGB→官方V2transform→CPU forward→softmax→1000float32little-endian输出4000bytes，shape/finite/非负/概率和及输出重复hash一致检查合理；不存在把单预处理tensor缓存当完整端到端任务。uninstrumented batch仍同一完整pipeline，最后wire/hash和概率和检查；均值不等于独立P95。20segmented loops保留逐task分段计时/CPU零值限制，并另完整计时；cold init与pre-release JPEGencoding分列，imports/读hash等由outer receipt计，不冒充warm task成本。weights本身私有，不分发。

可报告JPEGbytes因smooth/mixed/noise不同而变化及host kernel测量，不能据此证明分类准确率、JPEG画质、deployment频率、移动/边缘比、CFS服务或S/L周期率。合成图片JPEG编码发生在release前是本次应用合同，不是普遍offloading任务可免费编码的结论。

## 正式启动前的实现门

总scope最多4ordinary，不授权额外seed/调参/应用/模型或正式offloading学习。当前仍work proposal，实际launch待Root移正式source、固定operation+argv+spec/weights/inputhash及完整manifest、.venv_v7固定解释器、无-O/PYTHONOPTIMIZE、thread/GPU/AS/CPU/wall及账本wrapper静态终核。MobileNet自身主要用assert，没有独立优化模式拒绝；外层必须像已审runner一样显式if not __debug__拒绝并清理child环境，或作者在入口补此行，不能靠assert __debug__检查。

新env只能读固定本地assets、写本run新out，禁止安装或网络补资源；完整冷/热/构造/输入生成与输出成本都在受限target中由wait4计费。不得把torch import/setup当免费providerCPU或把batch内部selfru二次累计。source spec需锁case/run_id/seed/operations/weightSHA，Root后续需审的资源wrapper要支持app2GiB60CPU与gray1GiB30CPU两个固定合同，不能套已有1GiB30CPU入口后口述放宽。

当前未发现阻断这4个有界测量问题本身的算法/数值错误；短CPU根因表述须保持未确定，优化模式/精确封存由最终入口gate关闭。失败保留setup/input.jpg/operations与exit，不以缺失result当0成本；原Gray100和S/L冻结参数不变。正式source/entry审后才可具体放行，未授予真实模型/benchmark/learning-ready。

## 正式四调用最终包装复核

重读正式scripts/v7_gray_batch.py、v7_mobilenet_measure.py及当前完整v7_run_single.py；diff确认相对已审proposal仅增显式not __debug__拒绝（gray重复同一保护无害），未改变kernel/操作数。读gray_batch.json、三个mobilenet spec及requirements-v7-app-lock.txt，确认三个seed710041/42/43、各1warm+20segmented+50batch，gray710003/1+1000。

**FINAL GO：允许V7_RGB_GRAY_BATCH_1、V7_MOBILENET_CPU_{SMOOTH,MIXED,NOISE}_1各一次，共4ordinary、0CF/0training。** 须完整manifest/精确run config和approval封存，确认无active/pending setup/blocking且新鲜资源/截止/预算门满足。gray单核1GiB30CPU60wall；CNN单核2GiB60CPU120wall，parent逐run容量预留为cap+40，实际wait4/管理CPU结算，非实测10tail另列。任一失败仍收费保留、不自动重试/补装/网络下载。

wrapper灰度固定当前V6解释器-m gray模块；CNN固定本项目.venv_v7/bin/python-m CNN模块，并由execv(argv[0],argv)实际选择新解释器，不再意外exec旧sys.executable。CNN case_key白名单三值、固定requiredspec；输入SHA集合精确要求spec+固定14MB权重+verifiedenvreceipt+V7app lock，所有路径resolve在项目内。灰度只需自身spec；环境依赖仍由已审V6 lock/source和当前receipt界定。新lock是来源版本记录，不是可执行pip命令。wrapper/入口优化模式拒绝、child清理PYTHONOPTIMIZE/PYTHONPATH、PYTHONHASHSEED0、线程与GPU0、项目TORCH/tmp/xdg缓存均已实现。app操作不入environment_steps tuple合理：内部kernel调用数保留task记录，不能冒充simulator推进或训练交互。

当前没有额外实现阻断。之前“CPU零值一定resolution导致”措辞在Gray源limitations仍较确定；此不是执行安全或数值阻断，但报告必须沿用本review首节的未定根因，不把原声明当已证事实。新的batch/ru测量正是用于交叉核验。正式结果不能在出来前声称校准完成，CNN单机参考也不能映射成手机/edge或S/Lcycles。

本轮关键byte hashes：

- wrapper：56fdc41a79f8199ab936022ac3e1fb080b55c532739b4cac73f650903f459a63
- gray source：fe4b30d4ae113fc48e6325d7b09f4a6bb4bda3e54c466b39ba2ff7769959a88e
- CNN source：5e6b062407a43af071f03c7084d36f1c600c551eb7e9cd89b02b07b2510ee7be
- gray spec：49d0c830ba5408570bc2bd996479094ebc7f95b5ce8e5898ba4f0c7a90347118
- smooth spec：58486d35b91ea72e867b638e541dafff3bf1e756c7e828e859d232aaaed4e774
- mixed spec：26543636302fbba7fc3ecca7b3901a0c72f2d284ce2ceef21eba41be90dd0768
- noise spec：3a7b26b4257431c5eacd8c6c4e81ea94133bc3a695747ebe571f983625cebee0

以上不替代全依赖与weights/env lock的manifest封存。未执行任何目标或操作服务器。
