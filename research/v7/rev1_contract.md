# Drev1/1 proposal: fixed SI critic conditioning and complete training-trace identities

Authored only `route_d_model_rev1.py`, `route_d_training_rev1.py`, `v7_route_d_entry_rev1.py`, and this contract in work/. Current live C1 code, raw outputs, weights, budgets, manifests and running/finished processes were not changed. No target import, syntax check, model forward/backward, training, physics, evaluation or resource measurement was performed by this author. This is a held source proposal, not approval or a claim of efficacy. Root must archive the existing C1 source/results/weights and obtain fresh independent A/B review before any activation.

## Existing measured evidence and finite interpretation

Root reports the actual old C1 prefix12 completed: targetCPU1458.762458s,wall1500.493s,peakRSS621MB,18792physical advances and620PPO actor updates. The independent `research/v7/rl_numeric_diagnosis.md` inspected the checkpoint and establishes a fixed-checkpoint critic envelope |V|<=9.58315modelms from final tanh-layer weights, versus recorded Gray first-return magnitudes about10000–14000modelms. It did not prove actor-gradient contamination (critic is detached/separate), convergence, a causal performance loss, or universal PPO failure. These negative/limited data remain unchanged; the revision may still fail.

This proposal conservatively consumes **D's sole scientific revision1/1**. It is not numerically equivalent training, a new PPO algorithm, or a resource-only source migration. No later reward/lr/feature/architecture/scale search, further named revision or hidden hyperparameter sweep is authorized. S=1000milliseconds per second is a fixed SI unit conversion, not a value selected from favorable results.

## Precise mathematical change

Existing scalar critic network architecture remains Linear128→32,Tanh,Linear32→1,detached actor context,float32. It now internally outputs u in seconds and exposes:

V_ms(context) = 1000 * u(context).

Initialization uses the **same ordinary draws** then deterministically divides only the freshly initialized final critic weight and bias by1000. In real arithmetic this preserves the original physical initial V at a matched seed. Float32 division/multiplication can introduce rounding; no bitwise equality claim is made. Actor initialization, dimensions, features and RNG draw counts are unchanged by this rescaling.

Collection `old_value`, all Fraction physical rewards, full Monte Carlo return G, task-flow objective/reporting and actor raw/standardized advantages remain in original model milliseconds. The original actor formula `(G_ms-old_value_ms-mean_ms)/std_ms` is unchanged. Only the critic loss term changes from `(V_ms-G_ms)^2` to `(V_ms-G_ms)^2/1000^2`, retaining value coefficient.5, separate Adam lr3e-4 and grad norm clip.5. This is exactly the specified critic-coordinate conditioning; it intentionally changes finite-budget critic optimization. No reward scaling/shaping, offloading bonus, added objective, gamma/lambda change or altered bootstrap is present.

BC10epochs, batch256; PPO4epochs,batch128,lr3e-4,clip.2,entropy.005,gradient clip.5,gamma=lambda1 and original max240episode schedule are fixed. The critic/config unit is checked before PPO. Existing parameter dimension/count is unchanged. No new layer, activation, precision or learning rate is introduced.

## Explicit new configurations and fresh restart

Only these logical families are accepted:

- C3_BC_JOINT_PPO_VALUE_SECONDS.
- C4_SCRATCH_JOINT_PPO_VALUE_SECONDS.

Both config identities explicitly include integer value_unit_ms=1000. All other hyperparameters remain fixed by Config.validate. These are new logical configurations and consume the global6configuration budget when first started. Each probe/start/failure/resume consumes a start within18. No budget or count is reset by this source proposal.

C3 starts from a fresh model seed, reconstructs the same12previously paid causal teacher streams and fits BC again. No old actor/critic/optimizer checkpoint is transplanted. The sole actually trained old D0 model seed7308001 is rejected explicitly; future approved C3/C4 seeds must also satisfy existing separation from all environment seeds. C4 is the declared scratch control, not secretly BC initialized.

The old-prefix12 source-equivalence migration helper has been removed from the revision entry. It rejects any runtime_source_certificate_path. Resume is permitted only from a successful own C3/C4 clean checkpoint under the **exact same complete current source manifest, config, model seed/replica/enrollment and1000unit metadata**. Checkpoints additionally store value_unit_ms and critic_coordinate; old raw-ms or missing-unit checkpoints are rejected. New training cannot reinterpret old C1 critic weights/moments as seconds or use the old12prefix to skip fresh BC/episodes. The old C1 checkpoint remains a separate archived negative/limited baseline artifact.

## Recording metadata without actor input changes

JointActor.decide adds only training-trace metadata behind `record=True`:

- Route head job_id and exact original destination choice_ids[0,1,2,3].
- Upload head job_id=None and exact original public upload choice_ids, includingNone.

These identifiers are never converted into numerical embeddings or added to candidate rows, base features, network inputs, logits, pooling, masks, actions or optimizer objectives. With `record=False`, no choice-ID copies or new metadata objects are constructed; deployed inference retains the existing actor-only path. There is only an additional false logging guard, not a claim of identical CPU instruction count or zero overhead. The feature schema hash stays unchanged because feature values/layout are unchanged; full source seals and new logical config distinguish the revision.

SampleCollector stores a copied complete proposed action, original public time and actual sampled joint entropy in each existing RAM record. This is training-only evidence, not a policy feature or additional information. Evaluation continues actor-only with no Collector/Critic/optimizer/trace construction.

The existing runtime observer retains complete MC-return timing and gzipJSONL/fsync handling, and now verifies recorded action/time/entropy against evaluator decisions/recomputed old policy. It persists every original conditional choice ID/mask/probability/entropy and exact selected mapping, never reconstructing absent upload IDs from final state. It retains raw and normalized advantages in milliseconds, full exact rewards/returns and explicit source/config lineage. RNG and actor/critic parameters must remain unchanged during logging; no backward/update occurs in observer.

Historical C1 missing decision traces cannot be fabricated. The observer is still invoked after a **complete** episode before PPO: if a process dies before MC completion, an incomplete current episode may retain only its existing advance accounting and RAM details may be lost. Immediate provisional crash-safe per-step action persistence is not claimed. Completed future episodes have full recorded candidate IDs; unknown old histories remain explicitly unknown.

## Runtime boundaries and provenance

The already proposed complete-episode stop boundaries12/100/120/200/240 remain resource-only endpoints inside the fixed240episode configuration. Earlier boundaries yield PREFIX_COMPLETE, not scientific full-horizon success. Each chunk is an independently paid start; clean optimizer/RNG/cumulative counters are restored without repeated BC, and failed partial episodes cannot be automatically replayed.

No runner source change is necessary: existing exact per-run source/config approvals and LEARNING-READY gate must be newly reviewed for C3/C4. Old C1 readiness or the mere presence of this proposal is not execution approval. Root must inspect completed-prefix costs and account for added logging CPU/I/O before approving chunks. No full240 launch is automatic.

A/B reviewers should separately assess the critic-unit math/initialization/gradient conditioning, fresh-training and cross-unit guards, metadata-only actor invariance, complete logs, resource budget and scientific interpretation. The old C1 no-gain/uncertainty evidence must remain visible. If the one revised method fails or evidence remains insufficient, stop D rather than retune reward, scale, learning rate, features or architecture. No GO-CONFIRM, GO-SCALE or performance benefit is asserted by this source-only work.

## Interface note for independent model checks

Existing model_check source hardcodes the old C1 family. It must not be silently used to claim C3 validation. Reviewers/Director must explicitly define the smallest affected critic-unit/config/metadata/save-load checks under a counted C3 start/config if runtime validation is required; unrelated environment/physical audits do not need repeating. This proposal does not modify the model-check script, training runner, or its approval gates.
