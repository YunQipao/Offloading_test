# Approved-scope system model

Detailed frozen design: research/model_and_prereg.md. One logical edge, two colocated one-slotCPU workers, immutable input, shared packetized uplink plus separate downlink; no free cross-server state movement. Source validity and server-observed cancellation are distinct. Dispatch after full upload; edge sees local events, not future/cancel-in-flight information. Control packets share uplink, cancellation reaches a safety point then cleanup before physical release; natural completion tie wins. Deadline delivery equality allowed, same-time supersession invalidates.

Actual C01 scope is narrower: fixed FCFS/EDF routing fixtures with hand-derived network cases and independent integer CPU reference. No realistic output-memory bottleneck, mobile trace, GPU, source-side in-flight credit scheme or measured cancellation distribution. The finite128 design and full storage/byte-label certificates are unimplemented/unrun. Exact known task sizes and zero decisionCPU are mathematical idealizations for correctness, not deployable-policy benefit assumptions.


## 恢复后的模型版本（不混淆C01）
已执行A12是local+两edge、单shared整对象uplink、FCFS、准确已知有限batch，无异步ACK、零控制费用；B12是两任务各两CPUstage、四singleton输入、1tick发送、ACK/loss+2、app真实事件+2、固定单CPU最小ready-ID、共同有限隐藏lossprior。B sender没有私有receiver/CPU或realized scenario；旧instant receipt版本只执行过A函数，未执行B。
A下一online模型见research/recovery_A_e2_proposal.md，当前未执行。信息必须sender/receiver分离，unknownfuture任务/带宽/CPU误差不得进入policy，正header/反馈有限通道与decision delay；参数来自论文量级的显式合成映射。新source未审前不声称仿真器已通过。


## 恢复最终检查点（2026-12-04）
最终B确认只扩严格输入whitelist，base/六选择器/transition/hash冻结，no revision3；四case参数由未读结果Designer封存。Known installed发送calendar仅提供机会，未来loss/receiver状态仍隐藏；未知未来无线机会场景中给该calendar会变oracle，当前结论不适用。


## V3 M0 freeze and fairness boundary
All eight mature diagnostics retained D0 source d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee and C1-C4 physical payloads, altering only policy. No CPU control, active idle, new placement, oracle loss or new feedback signal. Legal packet actions and all input availability remain unchanged. CAL/QECT forecast the same known installed calendar and common public posterior; future actual losses remain private.

Any future CPU-calendar control extension must be M1 with equally capable matched baselines; none is approved here. Exact finite prior, guaranteed-success retries, immediate application event generation plus fixed delay, free control messages and tiny workflow/packet counts limit generality. Static packet permutation affects only identical packets within one input object, never CPU stage IDs or priority discipline.
# V5 prospective model: fixed-cap service and causal upload

Current author-final paper contract: research/v5/model_contract.md, SHA256 3e5857aebb934ae67fe9aab3eebabc2a5fabb431ad840b81a2b67f5b13ecdc9e. This does not validate an implementation. Independent model/benchmark reviews precede authoring freeze and exact source/config reviews precede execution. Earlier models below are preserved, not silently replaced in old experiments.

Primary objective is unweighted mean all-job end-to-end flow, including command, upload, queue, service and usable result delivery. Main simulated scale20 devices/3 replicas; all run on one actual CPU. Each replica has one fixed FCFS worker under an ideal maximum allowance, hidden period phase and hidden exogenous host availability. Caps are not minimum service guarantees; this is not a faithful Linux CFS implementation. Cold queues/full initial buckets are declared. Policies cannot reorder CPU jobs, alter limits or receive actual future radio/host paths.

All methods receive the same descriptor/report/ACK history and action rights: irrevocable destination binding, eligible upload selection/pause/resume or idle. Four separately constrained serialization resources and paid FCFS telemetry prevent free information or duplicated capacity. Censored runs report all-job restricted lower bounds and unfinished IDs; they cannot be ranked as complete means. Actual controller wall delay advances the physical model; E1 equal-cost structural references are separately labeled. Retrospective evaluator holding-cost labels are not an online hidden-state channel.
## V5 final checkpoint — 2026-12-04

Main-law-v1, model3e5857ae and29source5f53fbef...c0a3 remained frozen after E2 seed access.20users/3warmreplicas/N40/5s arrivals;1ms service quanta plus event queues. CPU caps are maximum allowances, not lower guarantees; no faithful Linux model. Same causal observations/legal actions across5 controls. Actual two-stage measured wall versus hypothetical4+1ms timing were frozen before seeds; real planner costs remain separately recorded. No hardware/granularity validation or full environmental factorial.

Earlier entries above are preserved history; old launch plans do not authorize new calls.
