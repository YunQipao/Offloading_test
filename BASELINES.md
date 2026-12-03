# Baselines and reproduction status

No official paper algorithm has yet been numerically reproduced. The author repository mwkim00/mec_uara is verified as corresponding to Kim TMC2024, Apache-2.0; no code execution or figure reproduction claimed.

L4 currently has approval only for deterministic contract/reference correctness checks, not new-method evaluation. Fixed routing with valid FCFS/EDF queues and an independent integer-time reference will be implementations for checking event semantics. They must receive only arrived/observed events. A deliberately instantaneous-release ledger is a negative control against a physical resource model, never a deployable strong baseline or evidence of algorithm superiority.

Any later offloading mechanism would need3–5 relevant strong comparators, including assignment-history accounting/RJSQ, applicable reservation/late binding, nonzero cancellation cost, and exact small-instance bound where appropriate. Versions, matching objectives, information and tuning budgets must be frozen first. That later baseline gate remains closed. No difficult strong baseline was silently dropped to obtain a positive result.

## 恢复后的分层基线
Gate1不要求全论文复现，但必须有辨别力：I0-A保留同信息arrival-aware rolling greedy与标量预约；当前batch精确联合参考仅对已提交任务，不能知道未知未来。B2-B2保留动态criticality/正常重传与缺最后块简单规则；2610.29337已有动态workflow/criticality，不许只比RR或未发送字节弱基线；适配版需标为自行实现而非原作者数值复现。B2-B3需standard periodic-supply/经验分位数/简单阈值。Gate2再纳入3–5竞争方法，Gate3补最接近论文/新强基线/消融；成熟方法名称相同不自动否定具体差别。
