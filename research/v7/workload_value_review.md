# Reviewer A：S/L 文献量级负载与双成本探针

2026-12-06。静态原始源码先行：读work/v7_workload_proposal.py，再读work/v7_workload_handoff.md及research/v7/application_parameter_evidence.md。未导入/构造模型、执行实验、改代码或读取封存条件。文献访问限于证据报告所载PARTIAL_FULL_TEXT/指定正文段落，本轮没有独立复核论文全文。

## 覆盖主张与当前决定

**CONDITIONAL GO-EXPLORE：支持2 ordinary，即S20用户×10任务、L3用户×2任务各一次CPU成本/可执行正确性探针。** 需要最终文件就位后精确源码/config、固定seed/clock/policy、资源与记账运行器获独立批准；此报告不修改hold，不授予MODEL/BENCHMARK/LEARNING-READY。建议两个探针使用ALL_LOCAL，运行完整共享网络/报告管道并记录所有任务drain/截断，检查工作/字节/流时间积分等不变量。这验证生成、容量及成本，不宣称验证远端或M1机制。失败和超时也各收费；不在probe内部暗加baseline/seed/CF。

文献量级且披露合成假设的E2不必先有真实部署测量才允许两个便宜探针；同样，tiny参考的ALL_LOCAL最优不构成否决新负载的依据。S/L是互补的边界条件，不能只保留事后有正增益的一族。

## 参数证据及与文献方案的差别

|项目|源码实际合同|证据性质/限制|
|---|---|---|
|单位/local|1work-ms=1M modeled cycles；local2|有效cycles/s抽象；2在SMDRL设备范围且有SITOff nominal类先例，不是测得手机性能或字面单核GHz|
|S input/work/edge|100k/550k/1M十进制byte；24/132/240work-ms；32/40/48有效Gcycle/s|取SMDRL仿真范围内值。源码固定30cycles/bit且size/work完全耦合；不是证据报告中独立10/30/50cycles/bit分布|
|L input/work/edge|1/1.25/1.5MB；7/7.5/8Gcycles；5/8/12有效Gcycle/s|Hybrid仿真量级，离散配对是V7合成；不能称复现其独立边际分布或真实应用|
|quota/host|50/100ms，hidden uniform phase，host恒1|工程合成理想cap；.5是平均名义比例，不保证首50ms服务，不是Linux测量/外部争用证据|
|结果|ceil(input/3)|纯合成返回压力；论文未给该比例。不是实测图像任务，不能把generic cycles冠名RGB转灰度|
|网络|每用户full-airtime40/60Mbps，单共享payload；Markov .2/.6/1、pi .2/.4/.4、persistence .8、20ms；constant=.68|独立合成动态无线，mean factor=.68；不是MHz→Mbps推导，也不是论文trace。downlink100Mbps/fabric1Gbps为设定|
|到达|按rho推平均IA、每用户stagger及±5%jitter，有限任务后drain|合成近周期流，不是论文负载/指数renewal或部署频率；finite统计不保证等于rho|
|缓冲/期限|容量足以承载全部任务；规划horizon上限2M模型ms|合成容量、规划上限，不是实际分配内存；任意idle/控制下不能保证drain|

证据报告S原建议20任务/用户、aggregate stable100/300/600Mbps、downlink600Mbps和独立work-per-bit；源码是10任务/用户、较低per-user full-airtime rate、downlink100Mbps、固定30耦合。L源码缩为3×2，且与S共用40/60Mbps动态无线，不是报告的20/80Mbps稳定panel。这些改变在handoff大体说明，但最终预注册须以**实际代码合同**为准、逐项列差异，不能称完全实现文献证据表。双probe可以在当前明确合成合同下做，不必强迫先实现所有panel。

## 自然耦合与是否人为有利

S平均工作132Mcycles/local2得到66ms，rho .2/.6/.9对应IA330/110/73.333ms。平均input550kbytes，在constant .68×40/60Mbps下独占上传约161.76/107.84ms，尚未计结果、协议和共享等待。S remote CPU虽快，通信确实可能吞噬CPU节省；20用户rho .6全部offload的约800Mbps输入需求远超此单airtime上行，不能预设all-edge有利。这是有意义的反条件，不应将probe失败或通信主导偷偷改成更有利的速率。

L平均工作7.5Gcycles/local2得到3.75s，rho .6 IA6.25s；平均input1.25MB在相同constant rates下独占上传约367.65/245.10ms。CPU量级明显更大，50/100ms周期效应相对更小；edge名义总12.5Gcycle/s有限，代表性20用户的总local40不能整体搬上edge。初始L只有3用户、每用户2任务，可能几乎无队列压力，**只作成本/正确性probe，不能作为代表性E2性能证据**。

route改变无线占用、edge排队及可上传集合；upload排序改变edge到达及FCFS次序，因而有自然耦合。但固定30的S与配对L都削弱任务类型多样性，耦合存在不等于joint收益或学习必要性。未知仍包括真实work/byte分布、设备/edge能力比、外部CPU争用及结果大小来源。后续只能在预注册敏感性和预算内检查，不能以正结果为选参标准。

## 解决证据与最低成本验证

两个probe前冻结一个rho（建议共同.6）、一个radio（constant或variable明确）、FIXED_5MS、seed及ALL_LOCAL。不得把支持1–50用户/1–30任务误作全域授权。记录实际生成jobs、release边界、任务数、总work/byte、公开law/hash一致性、无未来信息、buffer上限、全任务完成/截断与奖励积分。尤其L长horizon预生成radio数组和逐tick模拟的CPU/RSS可能支配成本，需1CPU/1GiB及精确超时保护，不能根据模型ms推断wall秒。成本证据决定下一步规模，不能以S便宜便自动放大L。

探针成功后仍需独立正确性审查与有限公平baseline比较才判断优化空间：ALL_LOCAL，固定FIFO上传+queue/earliest-completion路由，短输入/预计服务时间上传的强分离式策略，简单joint贪心，以及仅上传权限变化的M0/M1配对。共同外生jobs/流、因果信息、不可逆binding/合法ACK与固定CPU/付费协议；E2共同逐到达绑定，不能拿tiny wait-all约束捏造优势。无须在两probe前复现全部学习论文，但不能凭成本成功开放训练或把弱baseline差值当贡献。

## 剩余空间、失败范围与阶段边界

保留150ordinary确认reserve；两个独立probe计2ordinary、0CF、0训练start/config/steps，管理及失败CPU真实累计。预算/期限须用launch时最新账本核验，本报告不沿用旧计数授权。

构造/协议/积分或容量不一致归模型正确性问题；超时/内存归成本和规模可行性；S通信主导或L周期效应小归预期边界，不能据此否定整个M1。probe全部通过也只表明这两个配置可执行及成本可量，不说明代表性、优化空间、Linux真实性、原创或READY。下一阶段正式结论依赖冻结的E2公平比较；训练继续HELD。
