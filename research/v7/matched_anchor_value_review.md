# Reviewer A：matched tiny anchor 契约与即时local补证

2026-12-06。静态复核simulator/v7_public_api.py validate_action、v5_kernel的_prepare/_commit/_invoke/_eligible/_deliver/_serve_cpu/_serve_network及v6_env步进；用标准库核对branch0注册manifest。未运行/导入模型、未改原始记录或访问封存条件。

## 先纠正 Root 的契约前提

**“Public API强制全部已知unbound立即绑定”不符合当前源码，也不符合162分支注册时的同一API哈希。** 当前validate_action docstring明确Assignment subset is legal；最后检查是`seen == [j for j in location_job_order if j in seen]`，只要求已选择的子集遵循公开release/id顺序，不要求seen覆盖location_job_order。空子集也合法。当前API SHA256=575c98703135b5da8633fc24b89e34a8bce9d9a5cd011feab3ec4a61a694bf79，与B000 registration source_manifest一致。

因此不能以“等全部描述符即非法”撤销162的可行子类意义；其waiting动作本身允许。参考作者没有在policy外包build_view/validate_action，故完整API路径尚未实测认证，但这与等待违反契约是两回事。应准确写成“162是Kernel下等待all-batch静态policy类，等待自由在当前公共API也合法；经独立逐动作schema/公开mask核验后，才可作同模型可行子类参考”。37不是完整M1最优，不能当正joint增益；若已核验可行子类，它可以是完整最小化问题的可行上界。必须保留原始scope，不把旧数据重新冒充API wrapper已执行过。

## 支持补一次即时local，但结论应分开

**CONDITIONAL GO-EXPLORE，支持1 ordinary、0CF的AlwaysLocalImmediate调用，逐次走build_view与validate_action，绑定全部当前可见unbound，固定path/5ms/200ms及原协议。** 这不是重新枚举162，也无需79额外分支来证明下界。须独立运行器收费、资源/hash/失败保护，保存每job时序、完整reward integral和动作验证证据。该policy是成熟合法基准，没有创新要求。

它的价值是补一个当前API实际可行、不同binding时机的更强基准，检验理论逐任务下界是否可同时达到。可以解析比较37与27的binding延迟差；不能将10ms称为M1上传优化收益，因为两策略均全local，差异只有绑定时机。

## 下界推导与遗漏动作检查

仅对这个确定fixture、public decisions每10ms、固定4+1ms控制、local speed .5、edge speed1、1ms物理粒度、各1000B输入结果与1000B/ms网络、1ms传播成立。

描述符最早release+2。对r=0/10/20，首次合法绑定调用不早于10/20/30，commit不早于15/25/35；command序列化至少1槽+1传播，device接收不早于17/27/37。即使理想化忽略报告/排队/local控制ACK，local仍须8/10/12个CPU槽，故C_local>=25/37/49，flow>=25/27/29。真实report排队只可能推迟；即时local能否同时达到这些数必须由原始轨迹确认，不能以手算当实测。

对remote：ACK从device接收后至少1槽+1传播，因此不早于19/29/39；不能在绑定同次调用选尚未ACK的输入，公共mask及_prepare/_eligible均排除。首次上传选择调用不早于20/30/40、commit不早于25/35/45。即使立即有完整slot供payload且忽略所有竞争，1000B上传1槽+1传播到gateway，forward再1槽+1传播到edge，edge work至少4/5/6个slot，再reverse1槽+1传播、downlink1槽+1传播到usable；因此C_remote>=37/48/59，flow>=37/38/39。cap/report/控制消息竞争会增延迟，不会打破该乐观下界。

核查到的合法空间允许延迟/子集binding、上传pause/resume和不同upload顺序，但不允许已绑定迁移、拆分复制、提前发送未ACK输入、本地与remote同时执行同一任务、流式CPU或自选CPU优先级。等待不可能早于上述最早协议链；未来自知也不能绕过未发布任务/未送达描述符及控制时钟。先验离线策略只能改合法选择，不能改协议/物理。因此每任务任意合法route下的下界为min(local,remote)=25/27/29，sum/3=27。

## 何时可以宣布tiny完整最优

若这一个API即时local实际COMPLETE，逐任务flow精确为25/27/29、holding81、J27，且不可拆分/无迁移/ACK/时钟等合同保持，则它同时达到三项独立放松下界；可认证**此单一确定fixture在该合法M1动作与固定协议下的完整最优27**。可同时称离线与因果最优，因为一个因果可行策略达到对任意合法离线策略成立的下界。不能称一般部分可观测最优，也不能扩展到S/L、ACTUAL_CLOCK或别的服务/无线参数。该证明不依赖162枚举完整性。

若实测大于27，现有推导仍只给乐观LB=27与可行值，不能自动认证最优；需查报告/时钟/协议竞争或推导遗漏，不自动添加搜索/枚举。若比27小，首先视为时序理论或模型实现矛盾，停止最优声明并独立定位。理论完整最优即使成立也只是正确性负例，不开放训练/规模或证明M1无价值。

当前裁决：支持最低1次补证及tiny下界路线；驳回“当前API强制full coverage所以waiting非法”的前提。保留162原始证据并准确标注wrapper未实测与受限类，不需重跑旧枚举。
