# V4 dynamic input question — author clarification and resource contract

PRIVATE V4, 2026-12-04. This is a clarification after the sealed first Scientist C report, not a method revision, a Rollout/A1 repair, a simulator specification approved for execution, or an author admission decision. The sealed first report is preserved unchanged. I have not read another V4 scientist's design or any reserved confirmation payload.

**One scientific question is retained:** In an event-triggered SLAM map-synchronization pipeline, when does sharing the local CPU that produces a particular map version move its uploadable release across a connection cutoff, thereby removing the ability to preposition that version for edge computation during the gap?

My first report's requirement that a distinct mechanism already defeat mature methods before E1 was too strong. An application-backed, falsifiable question can receive scientific admission before an algorithm or novelty proof exists. Here, however, the limited phenomenon can be resolved by a standard causal resource-calendar calculation. **I recommend zero experiments for this precise contract, for that analytic reason.** The Director and independent reviewers decide admission; this author cannot self-approve either the question or the analytic conclusion.

## Application grounding and its limits

The primary application is [Li et al., Reshaping Edge-Assisted Visual SLAM by Embracing On-Chip Intelligence, TMC 2024](https://tns.thss.tsinghua.edu.cn/~danyang/assets/pdf/edgeSLAM2-TMC.pdf), DOI 10.1109/TMC.2024.3424452. Access: PARTIAL_FULL_TEXT, §IV-A/B, pp.12987–12988, and §IV-D, pp.12990–12991; re-opened for this clarification. Keyframe selection starts local mapping and lightweight loop detection; these share A2–A4 under the OS. Tracking has dedicated A1 plus programmable logic. Map streamlining/compression uses a controller and programmable logic; synchronization sends map data to edge verification/optimization. Loop detection and map stabilization are synchronization triggers.

**Crucial qualification:** a trigger can authorize uploading map bytes that already exist. Detecting a loop is not proof that every transmitted byte is newly generated. The scientific question therefore concerns a **specific new map version/delta produced by local mapping**, not a fictional claim that all maps appear only after a loop event. An experiment would need versioned provenance and creation timestamps. The paper supplies a real conditional workflow and shared CPU resource; it does not supply measured durations or a probability that our chosen version misses a cutoff. This contract is an explicitly simplified model, not a reconstruction of their deployed multicore/accelerator system.

## Physical prerequisites, observation and legal actions

Let T be completion of local tracking/keyframe selection for one frame; condition on that frame becoming a keyframe. Fix the pipeline template, without adding arbitrary application branches:

|Operation or event|Physical prerequisite|Resource and resulting state|
|---|---|---|
|M: local mapping/update for version v|T has finished and required sensor/map inputs exist.|Consumes a specified local CPU service requirement. Only completion materializes the newly produced unencoded delta for v.|
|D: lightweight loop detection|T has finished and its actual required features/map inputs exist.|Consumes the same declared CPU resource as M. Its result b determines whether the selected event-triggered synchronization is requested.|
|K: preparation/encoding of the versioned synchronization object|For this contract: M and D completed, b=true, and the chosen version is fixed.|Consumes a separate preparation/encoder resource. Completion materializes the encoded upload bytes. Its duration is not counted as measured CPU work.|
|U: upload of v|Encoded bytes exist, the synchronization request is known locally, and an installed network opportunity is present.|Consumes the upload resource. No transfer of v before materialization; no speculative prediction substitutes for bytes.|
|E: edge verification/optimization of v|All required upload bytes and event metadata arrived.|Consumes the edge CPU under its declared resource calendar. End-to-end endpoint here is E's finish.|

M and D have a common release after T; **no M→D edge is asserted from the paper**. They can execute in parallel on sufficient resources. Their sequential execution in the witness below comes only from the reduced one-server local capacity and its fixed service order. Any actual data dependency of D on a later map update would have to be established separately; it is not inserted to manufacture a result.

The reduced local resource has capacity one nonpreemptive effective service slot. This intentionally models contention in an effective CPU queue; it is not a claim that edgeSLAM2's A2–A4 are one core, or that tracking shares that queue. Tracking has already completed at the witness origin. A preexisting local mapping job B can occupy the reduced resource initially. M and D then run in a fixed published FIFO order M followed by D. There is no candidate CPU scheduler and no new local preemption/placement action.

Distinguish four times: M's output completion; K's encoded-byte materialization r; the time the local sender observes completion; and the time an external scheduler learns it. Set sender observation equal to r in this minimal question. External revelation is not needed because the sender executes a fixed causal upload rule. Introducing a report delay would be a different information contrast and is not part of this contract. A delayed observation can postpone a legal send; an early prediction cannot advance physical materialization.

If b=false there is no requested upload for this event, not an infinitely late failed upload. The hand witness conditions on b=true and makes no policy decision that uses b before D finishes. It therefore establishes a conditional physical boundary, not an average benefit over unknown scene outcomes. Unknown branch existence/result and unknown output size are separate issues from CPU contention. Here the result is revealed causally but no inference/prior mechanism is tested; service amounts and the installed calendar are fixed common model inputs.

## Hand-auditable witness and parameter meanings

All values below are **dimensionless synthetic interval lengths for paper arithmetic**. None is CPU timing obtained from a GPU, FPGA, another SoC, or a deployment trace. No E1 has been run or requested. The full numerical witness is fixed, not a parameter search:

|Parameter|Meaning|Allowed values in this witness|
|---|---|---|
|p_M|Local CPU service needed to create the selected map delta.|1 tick only.|
|p_D|Local CPU service for the event decision.|1 tick only.|
|k|Preparation/encoding elapsed service on its separate resource.|1 tick only; explicitly not a CPU-cycle measurement.|
|b_B|Residual occupancy from a previously admitted local mapping job.|0 or 1 tick, the sole paired intervention.|
|u|One complete encoded-object upload duration.|1 tick only; no chunking, retransmission or loss added.|
|p_E|Edge CPU service for the received object.|2 ticks only.|
|Network calendar|Legal upload start boundaries.|0,1,2,3, then 7,8,…; inherited known-opportunity abstraction.|
|Edge calendar|Available service for this isolated question.|Idle at origin, one nonpreemptive server; no unobserved edge competitor.|

The values represent the two sides of the exact last-send boundary, not a claim about realistic milliseconds, MB/s, or likely map sizes. If an empirical study were later needed, ratios would have to come from CPU-specific profiling and actual encoded sizes/network reservations; these constants must not be relabeled measured parameters. There is no admissible synthetic sweep or new CPU/network range proposed here.

At time 0, T is complete, M and D are ready, K's resource is idle, and no bytes of the new encoded object exist. Intervals are half-open. At an integer boundary, completed service materializes output first; the sender observes it next; a legal upload may start at that same boundary. Upload completion similarly precedes edge dispatch at its boundary. Fixed ties use the resource order already declared.

|Local residual job|M interval|D interval|K interval|Encoded release r|Upload interval|Edge interval|E finish|
|---|---|---|---|---:|---|---|---:|
|b_B=0|[0,1)|[1,2)|[2,3)|3|[3,4)|[4,6)|6|
|b_B=1: B runs [0,1)|[1,2)|[2,3)|[3,4)|4|[7,8)|[8,10)|10|

This is a paper trace, not a simulator result or independent confirmation fixture. It is already seen design material and cannot become an unseen test. The sender cannot upload at 3 in the second row: the encoded version physically appears at 4. A perfect event/CPU predictor would not make that send legal. The one-tick producer delay produces a four-tick edge-finish delay because it crosses the installed opportunity cutoff.

For comparison with the old all-inputs-at-zero premise, an explicit **counterfactual availability relaxation** preprovides precisely the final encoded bytes of v at 0 and permits their send then. Keep the local B/M/D work and edge/network services fixed so that no work deletion explains the contrast. Upload [0,1), edge [1,3), finish 3 is possible in both rows under that relaxation. This is an idealized advance copy with advance authorization; it is not a physically implementable policy for the original versioned pipeline. It demonstrates what that model assumption grants, not a candidate's speedup or fair within-model performance advantage.

## Falsifiable mechanism prediction and ordinary calendar explanation

For the fixed CPU order, release is r=b_B+p_M+p_D+k. Let n(r) be the first installed send start at or after r. With idle edge, finish is

`C(r) = n(r) + u + p_E`.

For two releases r_a≤r_b, if n(r_a)=n(r_b), the extra producer delay has no edge-finish effect. If r crosses the last pre-gap send start, the effect includes the waiting time to the next installed start. With a fixed occupied edge interval ending at q before this one job, the equally elementary expression becomes `max(n(r)+u,q)+p_E`; an edge bottleneck can absorb some or all of the arrival difference. For a general published edge calendar, use the first idle interval large enough for p_E instead of this single-interval formula.

The falsifiable prediction is therefore about **release crossing, resource readiness and edge slack**: a delay that crosses a network cutoff increases completion only to the extent that later edge service cannot absorb it. It is not 'exact optimization beats a heuristic.' The concrete contract predicts C(4)−C(3)=4. A hand trace giving a different value would falsify this claimed instance or expose an inconsistent event order, physical release, capacity or endpoint. It would not justify tuning a policy.

This phenomenon is completely expressed by ordinary precedence readiness and resource calendars: M/D finishes release K; K finishes release U; the upload calendar determines U's first feasible service; its arrival releases E. **No empirical discriminator is necessary to establish this limited mechanism.** The exact causal calendar is the indispensable reference and yields the result directly. The calculation does not prove a frequency in SLAM workloads, an optimal policy for multiple maps, or that a new algorithm is unnecessary for every richer problem.

## Equal actions, mature challengers and remaining scientific scope

Every policy/reference receives the same observed T/M/D/K completions, fixed CPU order, actual materialized objects, installed upload starts, CPU/encoder capacities, edge calendar and costs. CPU scheduling actions are empty for everyone here. No baseline may send uncreated bytes; no candidate gets future b, a private actual queue, unannounced future connectivity, free producer service, different encoding work or additional local/edge placement. The availability-relaxed model above is a separately labeled counterfactual, never a causal baseline competitor. If local CPU control is later introduced, every comparator must receive that action space and its overhead; that is a separately reviewed extension.

Standard causal DAG/resource scheduling already encodes these releases. [HEFT](https://doi.org/10.1109/71.993206) and [PEFT](https://doi.org/10.1109/TPDS.2013.57) provide insertion/earliest-finish and downstream-cost ancestry; they must operate on the revealed permissible template, not a privileged realized future. [SDTS](https://doi.org/10.1109/TMC.2023.3238868) explicitly combines input-data readiness with startup and CPU calendars. [He et al.](https://arxiv.org/html/2610.29337v1) already addresses dynamic workflow revelation and potentially unknown communication payload sizes. Access levels remain those documented in the sealed first report: partial body for SDTS/He; abstract/indexed original sections for HEFT/PEFT. These are primary-source comparisons, not certified reproductions or claims of identical packet/CPU models.

Thus the scientific question is legitimate and application-backed, while its particular cutoff mechanism has an analytic mature explanation. No universal originality proof is required before E1; equally, an experiment is unnecessary just to rediscover this exact release formula. The next application-facing uncertainty would be whether version creation and actual local contention place a consequential share of uploads near useful cutoffs, or whether a specific causal decision remains difficult after all mature calendars receive equal information/actions. Neither is answered here, and neither is submitted as an additional hypothesis or used to force a positive method result.

## Charged matrix and disposition

**Complete requested experimental matrix: empty, 0 units.** Correctness is presently the independently reviewable interval arithmetic above; no code or experimental correctness probe is claimed to have passed. There is no indispensable comparator silently omitted from an executed matrix because nothing is executed or requested. The earlier optional 12-unit envelope is not activated by this clarification. If reviewers require empirical discrimination for a further, specific claim, they must first freeze that claim and arrange a fresh Designer plus a complete reviewed matrix, including correctness and a causal calendar reference, inside the shared ≤12-unit cap.

Retain **one scoped scientific question**, analytically explained in the stated contract; recommend **0 experiments** for it now. This corrects the initial stage-calibration rationale without claiming a novel mechanism or self-admitting a method. No implementation/import/compilation/model/test/run/server/GPU/holdout access occurred. Only this new assigned file was written; the sealed first report and all frozen methods/data are unchanged. V4 remains private; inherited charges 151/200, remaining 49, confirmation reserve ≥16 and original 2026-12-06 13:07:16 UTC deadline remain authoritative. Tool/provider analysis CPU is unmetered, not asserted zero.
