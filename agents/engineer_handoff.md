# Experiment Engineer handoff — static only

日期：2026-12-03。执行者没有运行任何测试、仿真、基准、随机轨迹或实验，也没有导入本地实现模块。执行仅由 Director 统一台账。本文不批准科学假设、不批准性能运行、不称实现已通过正确性验证。

## 最终源码

专属工作树：`/Users/palma/.codex/worktrees/offloading-simulator/Offloading_TMC_Research`。

最终 HEAD：`fdbe576b58b2964632a89f1768530dccb62d38ab`。

提交序列（均仅本人9个新增文件之内）：

- `c7a4a04043f05e276b8f76882d4f38a3310ec4d7`：受限事件实现、独立CPU参考、手算fixtures、说明。
- `7885c64041d553e6545bb6a7f8909024158d89fc`：correctness入口支持不可变runner登记JSON的payload。
- `fdbe576b58b2964632a89f1768530dccb62d38ab`：两个入口本地import前关闭bytecode写入。

最终 SHA256：

- `simulator/run.py`: `d6378af1ac35fbb5bc8ddecbd03bf22f14349c104047f652ab8fe070abeda81a`
- `tests/check_correctness.py`: `9f462ac2108a61c37280ef7bec430f10b6210816418a14e56ed5c577b645c5a6`
- `tests/cpu_tick_reference.py`: `d49e55ccf4a106d23f19e051d1054400d6d3a0349dbdffddcae43463ce42e894`

工作树最后status为空。未修改runner、registry、raw、state、LOG、文献或global Git配置。首次commit因缺identity失败；后续仅单次`git -c user.name=Codex Experiment Engineer -c user.email=codex-experiment-engineer@local.invalid`，未写config。关闭Git hooks以免隐式执行。

## 当前实现范围

最多3个显式任务、1或2个同址单槽CPU、固定node路由在完整上传后生效、FCFS/EDF，无学习、随机生成、扫描或子进程。data/cancel共享不可抢占packet上行；control优先；独立结果下行EDF。data、control、down传播分别可设。零字节不生成packet；零字节data/result即时退化，cancel仍有control传播。旧上传即使失效仍物理drain并记账，tombstone防止复活；未优化未发送旧data删除。

完整语义：cancel抵达edge后等待start+k*q安全点，若自然完成更早/同刻则自然完成；否则safe-stop后cleanup占同CPU至释放。简化诊断仅收到cancel后的释放改瞬时，历史服务/字节不清零。源端supersession真值仅供交付判定和资源分类，不用于提前取消edge工作。

时间和资源累计内部全用Fraction精确有理数，事件同刻严格相等，不使用epsilon合并；非整数JSON结果编码为numerator/denominator。CPU总量分解、每link实际服务积分与sent bytes严格相等。输出逐任务时间/终态/服务量、事件、资源区间、完整收到的input/output驻留量、messages phase/total/sent/remaining。未实现有限接收缓冲，packet在途存储由消息状态表示。

控制成本沿模型手算假设h=0；不能据此声称可部署性能。deadline主动清理沿Model Agent最终修订：Case2 B在t3 ready过期删除，CPU0、无完成时间；潜在最早完成4只是解析下界。自然完成与cancel同刻先释放CPU、无cleanup，但cancel receipt在delivery之前使零字节结果discard；不是伪造已交付结果。

## 参考与可核对范围

`tests/cpu_tick_reference.py`采用逐整数tick算法，不导入主实现、scheduler、metrics或event优先级函数。覆盖CPU finite capacity、FCFS/EDF、cancel checkpoint、cleanup、deadline清理，返回每任务tick区间。它不实现网络。网络只由固定手算值核对，不能声称网络已由独立实现交叉验证。

`tests/check_correctness.py`有11个named checks，静态展开为17次event求值+7次CPU参考求值，共24个子评估，均在一个单进程correctness invocation。它们必须全部计入Director账本的子项/CPU；不能以测试名目免计。这里不把24个子评估擅自认定为24个研究run，run划分由Director已冻结登记规则确定。

覆盖：Model Agent六项手算机制（无取消、不能凭空释放、自然完成优先、排队取消、传播、上传/cancel同刻），额外deadline equality、同刻supersession、packet不可抢占、FCFS/EDF本地顺序、倒序[z,a]同刻id tie、两个finite workers容量。**两worker同刻释放未覆盖；预注册128集合未实现/未执行；R03/R04不可据此声称完成。** 只能按Director决定作为R01/R02/R05的局部核对材料。

所有assert比较严格相等。每个event子评估保存自身深拷贝输入、完整result或失败partial（time/tasks/events/intervals/messages/cpus/queues）。每个参考子评估保存深拷贝输入/options、输出/tick intervals或错误证据。fixture断言失败保留既有结果及traceback。普通Python异常最终由finally写唯一JSON、fsync、非零退出；进程被强制终止不能保证finally。

`Engine.original_config`已deepcopy，fixture后续修改ts不会回写早先result.config；参考输入/options也deepcopy。两个入口import本地模块前设`sys.dont_write_bytecode=True`；runner仍建议统一环境`PYTHONDONTWRITEBYTECODE=1`。

## 建议Director验证

先独立静态审查以上最终hash，再由已验证新runner登记、preflight、锁、资源限制、code/config/data hash和台账执行。不要用worktree内旧runner。

correctness入口为`tests/check_correctness.py --config ABS_REGISTERED_JSON --output ABS_NEW_JSON`。登记JSON可以包含`kind/idea_id/hypothesis_id/entry/seed/data_version/limits`等外壳，`payload`必须严格等于`{"schema_version":1,"suite":"deterministic_v1"}`。没有payload时也可直接读取该严格suite JSON。外壳不得改变固定suite参数。

单fixture入口为`simulator/run.py --config ABS_FIXTURE_JSON --output ABS_NEW_JSON`，示例输入`simulator/fixture_cancel.json`。此入口读取裸fixture配置，不自动读取runner外壳payload；若Director拟直接以它作为登记entry，须先明确封装接口，不能直接套correctness入口的支持。

唯一输出使用exclusive create，已存在则拒绝，父目录须预建；config只读，不运行子进程。输出证据逐项审查，任何未解释差异都阻断；不得基于实现完成或固定反例给研究GO。

## 已完成静态检查

六个Python文件ast.parse通过，两份JSON语法解析通过，git staged diff --check通过。检查脚本只读取/解析源文件，没有import被检模块、执行函数或产生pycache。以上不是执行测试通过。
