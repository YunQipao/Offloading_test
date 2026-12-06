# Reviewer A：E2 abstract-cap MODEL-READY 价值裁决

2026-12-06。本人没有编写所审工作负载、baseline或运行器。先读work/v7_baselines_proposal.py、simulator/v7_workload.py及继承的baselines/v6_policies.py，再读S/L原始target/result.json、full_result.json及receipt.json，最后对照MODEL_V7.md、WORKLOAD_CALIBRATION.md及application_parameter_evidence.md和既有工作负载handoff。work/v7_baselines_handoff.md目前不存在；以下依据实际草案代码，不虚构已读handoff。不执行模型、不修改数据、不读封存条件；标准库JSON读取仅作原始记录核算。

## 覆盖主张与裁决

**价值侧支持 MODEL-READY，严格限定为已明确的FIXED_5MS、host恒1、隐藏uniform phase、50/100ms ideal bucket、固定FCFS、合成S/L、共享合法上传的E2 abstract-cap模型。** 这是允许冻结共同研究模型并继续成熟公平baseline/headroom准备的阶段裁决，不认证Linux/cgroup实测忠实度、真实移动应用或quota最低服务保证。Director须结合独立技术审查，按精确源码/config登记限定范围；本报告不单独修改执行hold。

**84 ordinary panel暂不直接整体释放。** 科学设计方向可继续；首先允许单独评审并收费一个L20用户成本探针，明确jobs/user和rho、固定ALL_LOCAL与资源限额，再冻结代表性L规模。同时完成baseline公开接口/维度、mask过滤、远端路径正确性和运行器独立审查。完成这些条件后可释放7非重复策略×2families×3rho×2streams=84的有限诊断panel，无需先证明算法原创，也无需以完整论文级baseline为前置。BENCHMARK-READY和LEARNING-READY仍不能由MODEL-READY替代；训练继续HELD。

## 原始证据与其边界

S20×10：receipt成功exit0、无timeout，target CPU28.01355s、wall28.10207s、RSS87080960bytes。200任务全部COMPLETE，full_result flow总15995=holding，mean79.975模型ms；124environment steps、200location actions、0upload proposals、1240physical ticks。

L3×2：receipt成功exit0、无timeout，target CPU11.59875s、wall11.67754s、RSS45195264bytes。6任务全部COMPLETE，flow总23087=holding，mean3847.833333模型ms；1595environment steps、6location actions、0upload proposals、15947physical ticks。两者全部destination=0。

因此这两例已实际证明生成/全local付费路径及小规模完成/成本；未证明S/L远端暂停恢复、同一策略旧新API等价或训练接口。此前162确定锚提供了不同静态远端策略结果和边界，22public案例验证构造接口但不是物理执行。这些证据可支持限定抽象模型推进，不能声称所有MODEL_V7初稿列出的clone/replay、save/load、train/eval一致性均已关闭；未来需要哪种能力，必须在使用前补相应证据，尤其不得因MODEL-READY自动启用CF服务或训练。

## 模型具体性、自然耦合与未覆盖真实性

S工作与输入固定30cycles/bit配对，L7/7.5/8Gcycles与1/1.25/1.5MB配对；均为论文仿真量级启发的合成三点分布。local2、Sedge32/40/48与Ledge5/8/12是有效cycle速率抽象；result=ceil(input/3)、Q/P=.5、host1、到达jitter/stagger、Markov radio及有限大buffer为V7工程假设。不是测得应用、硬件IPC或实际无线trace。证据表独立work-per-bit/不同稳定网络panel与实现分布不同，最终freeze必须按实际代码记录。

route会改变无线占用与edge到达，上传次序又改变FCFS排队，所以耦合在此合同内自然存在。S通信成本可超过快edge节省，L工作长且相对100ms周期更钝化；这两种负面边界都应保留，不能只选有利一族。已知tiny锚类内联合增益0不能外推S/L，反之S/L未来正差值不能回写tiny锚或证明完整M1最优。

## 成熟baseline草案与公平比较要求

草案是四种已有位置规则ALL_LOCAL/AVG_EFT/CPU_ONLY/SEPARATE，搭配M0_COMMON或M1_REMAINING_AIRTIME，后者根据公开剩余bytes及共同估计rate做普通短剩余airtime优先。不是原创候选搜索；SEPARATE是公开phase prior的算术近似，不能称已知真实phase、精确calendar或重启旧增强机制调参。两个ALL_LOCAL上传规则无远端时等价，去重后为7种，去重应以动作合同而非仅名字解释。

所有策略共享public view、mask、逐到达binding、缓冲、ACK、固定CPU、外生任务和付费4+1ms，M0仅固定自身upload策略、M1使用同一权限内的普通规则。不能将实际kernel隐藏拒绝当公开合法成功；草案M0选择不在mask时转None，必须报告public_mask_filtered_common、原选择/有效选择及发生原因，且不能把过滤数遗漏后称完全保持V6行为。location评分的legacy normalizer只作diagnostic，不能默认为训练特征已准备好。

“nontrivial_heads=len(mask)>1”只表示至少有一个可上传任务（mask含None）；真正多个输入竞争应另记非None候选数>=2，避免把只有一个可选任务也称排序机会。采集上传proposal与物理有效switch/pause/resume须分别计数。两streams是开发诊断配对流，不是充分统计确认；不开放封存确认，不宣称显著泛化。

## 最便宜补证、剩余空间与失败范围

L3×2是成本烟测，不能与S20×10并列称中规模代表性负载。先冻结L20探针的jobs/user（例如只增用户而保持2任务，明确仍短流；或拟用10任务时直接测该目标成本），建议共同rho.6。S成本不能推L成本，L3也不能按用户数线性承诺；长horizon与预生成radio arrays应由CPU/RSS实测决定，失败照记账，不因有利结果决定规模。若L20成本不适配，记录约束并前瞻冻结较小可承受规模，而不是继续把L3当代表性。之后3rho只是名义local offered load，报告CPU/report实际负载及完整drain/截断。

84panel是有限问题存在性诊断，预算要在释放时用最新账本核算，完整保留150ordinary confirmation及CPU reserve；成本probe另加1ordinary，失败/重复另计。公平baseline无正剩余空间则限制复杂方法必要性，不自动否定整个M1；MODEL/协议缺陷则关闭相关技术门，资源失败则归规模/成本。CPU或buffer溢出、截断不能成功任务均值掩盖。

当前阶段可冻结限定E2 abstract-cap并推进baseline准备及L20成本门；不得宣称Linux实证、BENCHMARK/LEARNING-READY、自动84运行授权或正式训练许可。
