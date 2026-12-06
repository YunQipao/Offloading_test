# V7离线应用环境准备静态预审

2026-12-06，Reviewer B。读取work/v7_prepare_app_env_proposal.py和logs/v7/app_assets_download.json，仅静态；未执行setup、导入torch/模型、修改脚本/旧env/任何raw，未读sealed数据。

## 决定

**REVISE当前setup实现；任务scope本身准入，但以下具体缺陷修复前不放行执行。** 用户已准应用校准，独立项目.venv_v7、旧.venv_v6只读复制、两个固定官方CPU wheels离线安装和import/version校验属于环境行政准备，0ordinary合理；parent+waited descendants实际CPU必须记administration，1200预留/10tail不能冒充实测。无模型构造、load权重、forward、训练或环境episode，因此不要求先完整TMC新颖性或另收费模型evaluation。

## 源码中合理的保护

holdtrue/noactive/noblocking/pending空与同一runner锁保护研究任务互斥；仅指定服务器项目root，新的.venv_v7必须不存在；不复制旧bin/shebang，只复制site-packages依赖、排除旧pip/tooling；拒绝外向symlink和目录symlink，复制时dereference安全文件链接。新env验证sys.prefix/sys.path/module路径均为新env且没有旧env readthrough，确认torch2.7.1、torchvision.22.1+cpu、Pillow13、numpy2.2.6、无CUDA及线程数1。没有模型调用。缓存/TMP/pip目录全部在本项目logs子目录，--no-index/--no-deps/--no-compile禁网络依赖解析及编译；旧sitepackages全量hash before/after意图保留旧环境证据，失败不自动清理/重试。

assets receipt明确下载未执行、三个asset hashes及weights私有条款；本setup实际只pip安装torchvision/Pillow两个固定byte hashes。mobilenet权重只校验hash，不load/执行，不混称已应用推理。当前源验证assets解析后路径落在指定data目录和固定wheel SHA，足以支持之后精确manifest封存；本轮未重新下载或独立确认外部来源/许可。

## 执行前必须修的具体缺陷

1. **优化模式会关闭所有assert门。** 当前`assert sys.platform=='linux' and __debug__`本身也在-O/PYTHONOPTIMIZE时被移除。应像已审runner一样用独立`if not __debug__: raise RuntimeError(...)`，而非用assert检查优化模式。正式命令仍普通Python；这是一行fail-closed实现缺陷，不是要求新增审批流程。

2. **实际计量/失败结清的finally覆盖不全。** cpu0/wall0在main起始，但try/finally只包create/copy_install/verify阶段。资源/磁盘/asset hash/旧sitepackages symlink扫描和全量before_old hash、目录创建、setrlimit、写registration/budget等前序任意异常均绕过最终administration计量；而旧环境全量hash在施加affinity/CPU/AS之前。由于这可能是GB级依赖扫描，不能把“setup失败没安装东西”当CPU零。应让外层失败/计量覆盖main实际工作（包括只读扫描），区分是否已预留/持锁/已登记后再安全结清；在受控父资源边界内执行昂贵扫描。若故障早到无法写budget，至少保留明确partial/unmetered状态并阻断后续，不能宣称所有CPU均finally核清。父RLIMIT_CPU/SIGKILL无法执行finally，应保留pending+预留，重新运行必须先人工核账，不能自动释放。

3. **atomic durability未fsync parent directory。** temp文件fsync后os.replace，缺少对p.parent目录fd的fsync；现有v7_run_cost_probe.atomic已包含该步骤。setup会更新预算/pending状态和receipt，需同样保护rename元数据持久性，防止断电恢复下文件系统目录记录未持久化。只能由作者修，本reviewer不改后自批。

这些问题不要求改变旧预算、扩大资源、放宽来源hash或取消隔离。修后应再次提交具体脚本byte hash及官方asset manifest hash；Root SCP到logs/v7/prepare_app_environment.py时核对相同bytes，不能用work批准覆盖不同文件内容。

## 后续限定许可与证据

修复并复核后可允许唯一V7_APP_ENV_SETUP_1行政job，单核/2GiB，parent600wall和逐child既定timeout/CPU限制、1200CPU预留（不是完成成本预测）。当前limits施于各进程，不是kernel进程树aggregate2GiB；若将“2GiB”解释为全树aggregate应明确相应可验证边界，不能以单个RLIMIT_AS声称证明整个tree合计。这里没有GPU、paidAPI、系统依赖安装、globalconfig或旧env写入授权。

receipt应记录parent实际delta、一次waited descendant delta、wall/RSS、各child command/PID/status和可能unknown阶段；不要把child CPU又从pip日志重复相加。成功后检查新env receipt/hash、旧env对比和budget reservation→actual+tail；失败保留partialenv、logs/pending，不自动重试、删除旧env或补装网络包。hold/研究approvals/ordinary/训练/旧ledger不变。环境成功仅允许以后单独审查应用job，不构成模型/benchmark/learning-ready。

## 修复稿复核（仍有一个局部cleanup窗口）

重读当前work/v7_prepare_app_env_proposal.py，前三项已实质修复：独立if not __debug__拒绝优化；外层try/finally覆盖main只读preflight及安装路径，未allocated时保留独立receipt交Director后续一次归并，避免碰busy账本；昂贵扫描前已施加单核/CPU/AS/parentalarm；atomic补目录fsync。preflight失败receipt标记ledger_reconciled=False而不假称CPU为零，合理。真正强制SIGKILL无法finally的pending保留限制仍如前。

**当前仍REVISE一个具体可局部修复的cleanup窗口。** child()在Popen创建session后先atomic写pid.json，之后才进入try:process.wait。若PID写入失败或parentalarm/KeyboardInterrupt发生于该段，异常直接到main外层finally；新child可能仍运行，未kill/wait，RUSAGE_CHILDREN只反映已等待子进程，账本却释放完整预留。应把Popen成功后的atomic(pid.json)和wait一起纳入已有except BaseException→killpg→wait保护；不需要改变任何模型/资源/预算scope。reviewer没有修改代码。

上述修复后本报告此前scope不再有其他已发现的实现阻断：唯一V7_APP_ENV_SETUP_1，0ordinary/0训练、真实parent+waited-descendant CPU入V7administration，1200预留/10tail、离线固定wheels、新env及旧只读、失败不自动重试。Root应提交此局部修复后精确hash并核查上传同bytes，当前稿尚不final launch GO。

## Cleanup修复冻结终核

已静态核对work/v7_prepare_app_env_proposal.py byte SHA256为9f006d0f9b01c8f81aedb29353660de12f5da64004abd7318fcc3582ed9124ee，与作者冻结值一致。Popen成功后的PID atomic写入与wait已同在try中，任一异常经只针对该新session的killpg(SIGKILL)+wait后再向外层finally传播，关闭上一节明确提出的清理窗口。未执行脚本。

**FINAL GO：允许此精确版本唯一V7_APP_ENV_SETUP_1行政setup一次。** 上传至logs/v7/prepare_app_environment.py后须核对相同byte hash及已审asset receipt/实际asset hashes，依脚本新鲜lock/hold/noactive/pending/resource/deadline门执行；0ordinary/0CF/0training，真实计量CPU按一次parent+waited descendants归V7administration，1200为容量预留，10tail为非实测上界。旧env/旧预算/物理源与研究门不变；失败保留，不自动重试。未allocated的失败receipt须Director后续一次归账，hardkill残留pending必须人工审查。环境verify通过不等于应用forward或训练/benchmark准入。此前历史REVISE保留，上述为当前最终限定决定。
