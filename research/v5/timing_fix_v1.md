# V5 pre-outcome timing implementation fix — TF1

PRIVATE; source only. Director requested this minimal fix after independent Reviewer B confirmed the causal timing defect. P1 has never launched; supplied accounting remains153 charged/47 remaining/>=16 reserved. No model/source import, compile, test, solver, probe, training, package, server or experiment call occurred; no sealed payload was read. Static text/read/edit/hash work is unmetered, not measured zero. No performance, scientific method revision, physical result or approval is claimed.

## Defect and numerical clarification

The prior practical rule first waited `ceil(w1/delta)*delta` from snapshot start before fresh-state output validation. It then scheduled commit at `start + ceil((w1+w2)/delta)*delta`, where w2 was validation performed only after that later boundary was available. This could spend previous-stage rounding slack to commit at the same boundary where positive fresh-state validation began. Summing measured wall did not make that action causal.

The corrected practical rule uses two sequential stages:

1. Snapshot construction, controller/filter/search and initial schema/output serialization consume measured wall w1. Their modeled delay is d1=`ceil(w1/delta)*delta`.
2. At physical time t=`start+d1`, pure stale feasibility and final validated serialization consume fresh measured wall w2. The prepared action becomes ready only at `t+ceil(w2/delta)*delta`. Its applied delay is d1+d2, where d2=`ceil(w2/delta)*delta`.

For w2>0 this cannot commit at its own validation-start boundary. Separate ceiling adds either0 or one delta versus the ceiling of summed wall; this is a prospective conservative numerical timing clarification applied equally to all practical controllers. No retry/search is introduced. Prepared binding feasibility is monotone while no other invocation can reserve capacity; the fixed physical commit has no additional policy decision. The existing serializer handles exhausted selection as idle. Existing strictly-later public-opportunity and stale previous-payload behavior remains.

Actual invocation wall and CPU remain the sums of both measured stages and are not replaced by rounded model time. Records additionally identify initial_rounded_delay_ms, late_rounded_delay_ms, late_validation_ms, late_validation_wall_ns and late_validation_cpu_ns. The raw timing_definition string now states the two-stage rule. Fixed structural0ms/5ms modes remain separate unchanged artificial timing assumptions; their actual measured wall/CPU is still recorded. No forecast algorithm, physical service law, workload, seed, action space, budget criterion or baseline search was modified.

## Exact source/history identity

Only repository `simulator/v5_kernel.py` changed in this delta. The original freeze report and source_manifest_proposal.json remain unchanged history. P1 config remains unchanged SHA256a712510ae6b779edb7bf011cc1419a92aa153a29df1c4a25b9d4efd24d8b49b2.

|Artifact|SHA256|
|---|---|
|Old frozen kernel|5188b070af66e082f40cc14bcedec4943489cd07da7e52494e1ec4542e10e417|
|Preserved BASE/work/v5/timing_v1_source_old.py|5188b070af66e082f40cc14bcedec4943489cd07da7e52494e1ec4542e10e417|
|New repository simulator/v5_kernel.py|6e196e0bbf937d37c9a11afc5b4a48cba47b8331732b972a142d194c24e6c093|
|Unchanged old source_manifest_proposal.json|d0efd18c9e61fd287cddf4ad9258a3a6e08d88f352c8438b1c302dea76cbecc8|

The request to preserve old bytes arrived after the minimal patch had been applied. I copied the new source outside the runner glob, reversed exactly this patch on that copy and verified its SHA256 equals the original frozen5188b... hash. Thus old source bytes are recoverable; the recovered file was never executed. The independent original receipts/raw correctness snapshots were not rewritten.

The new separate `configs/v5_study/source_manifest_proposal_v2.json` replaces only the kernel hash/schema/timing review item; all workload/forecast/control/entry/config/dependency hashes remain the preceding freeze identities. Fresh A/B delta review and full manifest/config/resource/runner gate still precede any Director P1 release. This correction does not approve other source adequacy items or open E1/E2/confirmation.
