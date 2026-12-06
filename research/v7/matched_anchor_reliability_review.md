# 确定tiny锚点的匹配因果下界独立审查

2026-12-06，Reviewer B。静态重读当前v7_public_api.validate_action、v5_kernel的release/descriptor/command/ACK/input/result交付、CPU FCFS/服务和late prepare/commit逻辑，及v6 fixed path fixture。没有运行模型、编写/修改源或原raw。这里是独立手推，不是新实验结果。

## 合法assignment与旧162类

当前validate_action明确允许location_job_order的**有序subset**；seen只需等于原order中属于seen的子序列，并不强制每次把所有已知job绑定。它要求job在调用当时public location_job_order内、无重复且destination合法，并检查公共buffer与upload eligibility。旧162策略等待全部三个descriptor后统一绑定、此前提交空subset，是合法的；其J37可以是受startup类限制的结果，不能因Root旧误读反过来判原raw非法。不得修改旧162记录或把新类最优写成旧类错误。

## PublicAPI合法M1类的独立下界

固定path，三job release0/10/20，input/result各1000bytes，network每链路1000B/ms且propagation1ms，work4/5/6、local speed.5、edge speed1，控制interval10、固定4+1ms。所有未来路径确定也不能免除PublicAPI调用时descriptor合法性，offline知道未来不授权未公开ID提前赋值。

job release r最早一个slot序列化descriptor、一个传播，gateway最早r+2；调用时只能选择已公开job，所以首可绑定control时刻不早于r+10。固定5ms后commit不早于r+15，command一个序列化slot+一个传播，local CPU ready不早于r+17。host1/singleworker、work/s为8/10/12slots，故每job local C>=25/37/49，flow>=25/27/29。省略前序report/排队只是乐观，不会降低真实必要执行服务。

remote命令ACK最早再2ms，r+19才可公开合法选upload；首uploadcontrol不早于r+20，commit r+25，payload一个slot+radio propagation到gateway r+27，forward一个slot+fabric propagation到edge r+29。CPU至少4/5/6slots（忽略quota/report），reverse与downlink各slot+propagation共4ms。故remote C>=37/48/59，flow>=37/38/39。任何其他route、延迟绑定、主动pause/上传次序或CPU排队均不能违反这些必要下界；不允许改变CPU优先级/流式执行/分片/迁移，不能借这些M2权力反例推翻M1下界。

逐joblocal界严格低于remote界，所以所有**PublicAPI-at-invocation合法M1策略**（含offline、因果、deferral/pause）J>=27。AlwaysLocalImmediate若实际达到local C25/37/49即达到该完整合法类下界，证明该确定锚点J*=27，offline=causal。这里不是“看见有限枚举最优于是推全类”，而是每job不可突破服务/协议下界加可达策略证书，因此不需要另79次枚举。

可达性手推亦无已见冲突：分别在10/20/30调用bind0/1/2，15/25/35commit，17/27/37localready；各任务独占自己的localworker，10/20/30的report在相应taskready前完成；task运行期间后续report FCFS排后不抢占。控制/descriptor/报告量在这些slot足以服务，不需伪省略实际协议。仍须真实1call raw验证这些确切时间，而不能将此手推标已测。

## 必须保留的kernel late-prepare漏洞边界

**J27不是未加PublicAPI约束的原Kernel所有schema-valid wire动作最优值。** _validate只做结构类型/目的地检查，_prepare在调用后4ms才用j.known判断可绑定，未核“调用snapshot已知ID”。因此若一个不经PublicAPI的actor在t0/10/20猜测job0/1/2赋值，descriptor可在2/12/22到达后被late prepare接受，commit5/15/25、localready7/17/27；各自work8/10/12可得到C15/27/39、flows15/17/19、J17。这是明确源码可达的反例手推，未执行，不用它另消耗预算。

此actor虽猜对确定未来，并未读取隐藏state，却违反本次公共API动作权限。故证书必须写“通过调用时build_view+validate_action的M1合法类”，不能只含糊写fullkernel/fullM1而漏掉信息/动作合同。新测试必须每次动作在**调用时**过public validate，不能只在late prepare后声称合法；不能以known deterministic模型公开任务参数为由绕过descriptor权限。即使offline预知ID也受同动作限制。

这不要求修改旧core或重跑旧162；旧162本身只绑定当前descriptors，未利用该漏洞。若未来将原kernel弱验证当作对外合法性边界，必须另行修复/审查，而不是用本证书掩盖权限错配。

## 唯一调用scope

**科学scope GO：1ordinary/0CF、0training，AlwaysLocalImmediate一次真实PublicAPI验证的path FIXED5。** 使用与旧anchor同physical fixture；每次build_view+validate_action，再绑定当前全部可绑定descriptor到local、uplinkNone；允许空subset。建议1核1GiB30CPU60wall，精确run/source/inputhash及入口wrapper待Root封存/终核。调用尚未实现/审到时不允许裸执行。

必须保存physicalcfg/publicrecord/proposed/latevalidated/commit/full_result、三job C/flow与reward/holding/计数，确认实际J27且没有silent repair、unknownID尝试或不一致的公开权限。若实际未达27，不可简单将下界改成结果；保留失败排查可达性或协议手推。若达到，可scope关闭确定tiny的完整PublicAPI合法M1 optimum证据；不授予S/L headroom、一般随机延迟反馈因果oracle、学习机会、BENCHMARK-READY或策略创新。物理乐观LB7ms与本匹配下界27ms适用松弛不同，原LB并未失效，不能把其30ms gap误判在线可达机会。

## 正式PublicPolicyGuard及唯一调用终核

后续静态读取simulator/v7_joint_env.py、scripts/v7_matched_anchor.py、configs/v7/matched_anchor.json、当前wrapper matched_anchor分支，并重读build_view的JSON roundtrip确保detach。没有运行或导入目标。

**FINAL GO：允许V7_MATCHED_ANCHOR_1唯一1ordinary/0CF/0training调用，固定path/FIXED5、seed0、1核1GiB30CPU60wall。** Root封存当前完整manifest、spec/精确runconfig及approval后新鲜资源门执行。未发现阻断本case的新实现错误。旧162合法ordered-subset scope不变，也不声称raw Kernel全部wire动作最优。

PublicPolicyGuard先build_view形成JSON-detached合法性副本，再调用policy(observation)，随后用原副本validate返回动作。actor即使修改其输入，也无法修改本次合法性view。guard在继承snapshot/policy/schema计时内部执行，不是事后免费合法性过滤；V7JointStepper._invoke每次统一走guard，finally将外部policy指针清None。late_prepare保留原过滤机制，不能把调用时非法unknownID变为新合法binding。此次实现只支持本类的公共调用边界；policy指针清空不是已验证clone/counterfactual接口或恶意Python代码OS隔离，不能据此宣布那些功能READY。

入口的初始unknown0负向PublicAPI检查仅在同一个已start episode的t0观察后调用纯validate_action，无advance/reset/clone/物理服务，仍恰1physical episode；检查通过必须抛PublicContractError，失败则停止。随后AlwaysLocalImmediate所有动作由统一guard验证。bounds(c)对当前完整固定fixture使用协议slot/ctrl公式，断言无uplinkseries且idealcap；此函数并非任意动态/多CPU/streaming模型的通用bound。raw full_result先写再断言COMPLETE、Fraction reward identity、flow[25,27,29]、localbound[25,27,29]、remotebound[37,38,39]和holding==逐job minbound之和，满足后才写明确API-at-invocation域的certificate。

wrapper matched_anchor固定requiredspec及-m入口，limits30/60、1GiB，预留70=30+40管理保护；成功eval_*汇总tuple包含matched_anchor，upload_proposals0适用于此固定AL actor。负纯APIcheck不虚构extraordinary，也不隐藏额外物理episode。若实际失败保留full_result/exit原样，不自动修目标数值或改动作类来PASS；若成功仍待raw-first核查，不能现在写“已达27”。

本轮byte hashes：joint_env52ee845206e14eb9a9a35e085c3bfccde8a4f45293e96fb5c6aa931e29de3c57；入口2107955ebac945838f824135bb0c9bac21ed027c11b395fbedd4045c2f776401；wrapper0b3ea5513452e131e0b0053d32c4cc844d3afb19485e686ef13d250d964a9b0d；spec2a854d9505a426eec0818940857b4b438276870d3c8000e118e240ad254cfe6c。全依赖manifest仍须封存，以上不替代完整输入/运行审批。
