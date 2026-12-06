# B MLP replicas: logical-configuration accounting and seed provenance proposal

Source-only changes are confined to this work directory. No live source, sourceMF538..., running data/learning process, configuration, ledger or prior record was changed. No target/Torch/Numpy import, syntax test, fit, physical run or evaluation was performed. The included diff is descriptive and was not applied. Independent B review and Root exact new source/input/config gates are required; author cannot approve its own change.

## Defect and correction

Current MLP embeds seed31001 in logical_config and hardcodes both Torch initialization and local Python shuffle to31001. Runner/wrapper consequently equate model_seed with logicalcfg.seed. Using three independent seeds would either be impossible or falsely require three logical configurations, although authorized budgets distinguish logical settings from training-start replicas.

Proposed MLP logical config keeps seed=None (same base field as deterministic methods) and adds exactly initialization_seeds=[31001,31002,31003]. This fixed family/allowlist has one canonical configuration hash common to all three replicas. Actual model_seed is a separate per-run field in the inner/outer spec, with literal integer membership validation in parent runner,fit entry and fitter. All MLP random sources use that exact actual seed: torch.manual_seed(model_seed) inside the existing fork_rng, and random.Random(model_seed) for epoch/state shuffling. No extra random source, seed search or multiseed batch loop is introduced.

Ridge/CELL logical_config outputs and numerical algorithms remain unchanged, with actual model_seed=None required. Their artifacts/results gain only explicit seedNone metadata. MLP architecture85→32→16→1,ReLU,float64,normalization,data/support masks,paired losses/weights,Adam1e-3/decay1e-4,batch32states,100epochs and earliest tied best-development-epoch selection remain unchanged. Seed31001 would generate the same initialization/shuffle sequence as before at unchanged data/code dependencies; this proposal has not executed that comparison.

This is accounting/provenance correction for an **unstarted** Bfit, not a new B scientific revision, new method, hyperparameter optimization or widened resource authorization. It makes authorized independent replicas representable; it does not guarantee statistical sufficiency or positive results.

## Charges and provenance

Each seed is its own independently approved run ID, exact spec/artifact/source identity, training_start1,physical0,CF0,interactions0. Failures/repeats still consume starts. Across three seeds, the global logical_config hash is inserted once by the existing deduplicating usage.logical_training_config_hashes mechanism, while training_starts increments three times. No budget cap or legacy count is changed. Per-run result.training_configurations=1 describes the configuration referenced by that run; those fields must not be summed as three newly distinct logical settings. The authoritative global count remains the deduplicated ledger.

Artifact payload,author result,before_fit curve and wrapper summary record actual model_seed. Wrapper verifies result/artifact seed equals exact requested seed. Coverage failure still has no model and its counted start/declared seed remain in registration; no optimizer was fabricated. Training-entry root source seal and dataset/grouping remain required.

Each replica independently selects its earliest best epoch using the same eight development signal worlds. Those worlds are development validation, not untouched confirmation. There is no best-seed selection, no averaging/ensemble, no extra architecture/lr/data tuning and no seed replacement after failure. Later evaluation must retain all predeclared seeds and distinguish model-seed variability from environment-stream replication. The configuration allowlist is fixed, not a requirement to consume all starts if budget is inadequate.

## B artifactv2 and mandatory machine seed authentication

The initial three-file proposal reported an explicit seed-authentication gap. Root now authorizes this same metadata/accounting proposal to close it before any Bfit. Four exact source proposals are included: fitter,fit entry,parent runner andcandidate entry. B ARTIFACT_SCHEMA is now **v7-B-frozen-inference-v2**; the85feature schema,model parameters,network,preprocessing andmath remain unchanged. No existing B artifact is rewritten (Bfit has not begun). Old Bv1 is rejected by the new loader rather than silently assigned a seed.

Canonical provenance field is **model_seed** in artifact,author result andfit-entry summary. The keyword-only `load_policy(...,expected_model_seed=...)` is mandatory. It checks exact artifactSHA/configSHA/training-sourceSHA, v2 artifact andunchanged feature schema, exact fixed logical family, then actual/expected seed. MLP requires both literal integers, equal to each other and in exactly[31001,31002,31003], config.seedNone. Ridge/CELL require actualNone,expectedNone andconfig.seedNone. No missing field/default, bool/float seed coercion, file-name inference or implicit replica selection is accepted.

ROUTE_B candidate specs require **training_model_seed** (including explicitnull for Ridge/CELL). Candidate entry passes this value toload_policy for all variants including SUPPORT_ZERO. A zero comparator is therefore bound to its exact reference artifact's support/component metadata and actual replica seed, not just a common family hash. Missingtraining_model_seed fails; a changed artifact cannot retain the same approved file hash. Asbefore, all candidate inputs/config/source seals and exact one-run gates remain required.

The ROUTE_D branch is byte-for-byte unchanged by this proposal. D's existing four-key actor export and external receipt/manifest seed lineage are not repackaged, retrofitted or claimed to have this new Bv2machine check. Any Dseed binding follow-up remains independently scoped. No Dtraining source orold artifact is modified to add a field.

## Adoption boundary

B fitting has not started, so no historical B fit/config hash needs deletion or rewriting. Pending old held config declarations remain history; Root must generate new held exact MLP specs with the shared family hash and explicit actual seed. Existing V1–V7 records, failures,source538 and all trained C1/C3 artifacts remain intact.

Do **not** promote while any current source538 data task or C3 same-source training/continuation is active, or between planned chunks that still require that frozen source. Finish the current fixed-source training phase and verify no active/unresolved project run first. A later fullMF change also changes exact resume eligibility; this proposal does not relax C3's same-source resume guard or issue a migration certificate. Independent B reviews the exact four-file diff before a single controlled promotion and reseal. Limits remain6logical configs/18starts/48CPUh/zeroGPU and all existing reserves/deadline.
