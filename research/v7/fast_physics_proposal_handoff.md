# V7 buffer-invariant aggregation proposal (unexecuted)

Author v7_oracle, 2026-12-06. Only new work/v7_fast_physics_proposal.py, no live source changed while L20cost task is running. No import, compilation, benchmark, test or rollout executed. Director must freeze/approve candidate code after all active runs finish, independent reviewer must inspect it, then each equivalence call is separately charged. This is implementation infrastructure, not an original scheduling contribution or revival of enhanced-calendar search.

## Static complexity diagnosis, not measured attribution

v5_kernel._buffers scans all N jobs twice for each of U users, again for gateway results, once per edge E for edge results, and scans R reservations for gateway and each edge. Work is O((U+E)N+ER). This method is called inside every inherited _invariants check. v7_workload.build_v7 also calls build_main (building a complete subsequently discarded V6 path) and then pre-generates a full new cap/20×users Markov path. These are real code patterns, but current ROOT L20 CPU measurement is not segmented and does NOT prove their runtime percentage or principal bottleneck. Report aggregate CPU until actual profiling exists.

Proposed _buffers uses one job pass, one reservation pass, plus U+E comparisons: O(N+R+U+E) per call and O(U+E) new temporary storage. It preserves every original inequality in original check order. Per-bucket additions follow original dictionary iteration order with integer0; no float reassociation/rounding. No cached state updated on transitions, hence no counter drift or new snapshot metadata. All other _invariants (CPU accounting/cap/period histories/unique resource queues/work conservation/byte creation) remain inherited. No timestep/report/rate/cap/clock/resource/action change.

Scope is well-formed inherited states with integer users/destinations and integer bytes. Original code ignores out-of-domain IDs within these buffer sums; proposal preserves this domain filter instead of adding extra state assumptions. Other checks/constructors should validate IDs. This is NOT a substitute for a new public action contract.

## Deferred lazy path optimization

Intentionally NOT implemented. Eager paths and serialization remain unchanged. A lazy sequence would need equality to old choose/tagged_uniform/Fraction transition rules for every requested time index and out-of-order access; _rate currently assumes list-like len/index and config uses copy.deepcopy/JSON persistence. Implementing a custom object without a separate private recipe serializer would break configuration reproducibility or public-law hash. No public seed/future inputs may enter actor. Do not silently stringify a lazy object or claim it is a complete pre-generated realization.

A future separately reviewed generator optimization can skip discarded build_main private path by constructing exact shared template fields, but must demonstrate bit-identical final physical configs/public hashes for matched seeds before claiming equivalence. This proposal does not touch it, avoiding concurrent live-source mutation.

## Smallest paid equivalence plan before production use

1. New pure-state audit tests compare pass/fail and sums for every owner/each capacity exactly at bound and over bound. No physical run hidden in a 'unit test': Director defines separate ordinary charges per independent audit case and explicit target manifests.
2. Three existing affected path/stall/censored fixtures, each original and aggregated stepper: six separately registered ordinary calls; use SAME config, policy, seed and FIXED4+1ms. Old results may be reused only if same complete config/source-policy is actually available and trace fields sufficient; do not rerun unrelated old infrastructure.
3. One representative S world with3users×2jobs, each original/aggregated: two calls, common mature policy, fixed clock. Cost and full source/config/results paths recorded. Extension to L20 only after this gate; no claim that small world proves speed at scale.
4. Preserve complete raw result from both calls. Hash a narrowly normalized projection: drop only per-decision `wall_ns`, `cpu_ns`, `late_validation_wall_ns`, `late_validation_cpu_ns`, whose implementation timing is expected to change. Preserve every other decision field, public actions, per-task lifecycle/work, bytes, resource usage, pending action, holding/reward/end time and trace event. Source manifest/code version comparison belongs outside physics projection and is expected to differ.
5. For policy-facing public observation sequence, capture/hash canonical snapshots with a wrapper around the SAME deterministic policy. Pair action hashes and holding/reward increments. Wrapper applies to both implementations with same fixed clock; no policy can inspect evaluator state. Offline hashing is admin, not a hidden extra rollout.
6. ACTUAL_CLOCK does not demand equal completion trace because faster checking may alter measured delay/physics; structural equivalence is proved only fixed-clock. Real-clock net performance, if needed, requires its own paid paired re-evaluation after freeze, not subtraction from old results.

Expected initial *physical* audit total at most8ordinary (six fixtures plus two small representative calls), plus explicitly enumerated pure-state cases if executed. Each failure/timeout/retry counted; no training/CF. No permission to start these from this document. No BENCHMARK/MODEL/LEARNING readiness granted.
