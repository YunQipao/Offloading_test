# Mature CELL baseline and B evaluation interface — source proposal only

Author read `research/v7/residual_fit_math_review.md`, current live B fitter/scorer and evaluator. Only `work/v7_learning_proposals/v7_b_fit_with_cell.py`, `v7_candidate_entry_with_b.py` and this contract were written. Live source, current CF2 queue, budgets, configs, physical model, frozen B.Actor and raw results were not changed. **No import, AST/compile/test, fitting, target execution or source promotion.** Existing runtime approval does not cover these proposals.

## One mature baseline, no new route/revision

CELL is a standard identifiable fixed-effects least-squares challenger for the proposed85-feature Ridge/MLP. It is neither an original method nor a new B scientific revision. It addresses the missing cheap learned alternative identified by the independent mathematics review. Root superseded the initial source-draft λ1 suggestion BEFORE labels/fits/outcomes with a **single unregularized weighted minimum-norm least-squares (λ0)** baseline, avoiding artificial shrinkage of sparse one-hot categories. Only λ0 is implemented for CELL in the final proposal. No λ0/λ1 comparison, cross-validation, rerun or hyperparameter selection is allowed. Ridge retains its original L2=1 and MLP retains all original parameters/objective/100epochs.

CELL consumes exactly the same complete paired-realization labels,12fitting/8signal original-parent groups, source/provenance/coverage checks and canonical support counts as B fitting. It introduces one separately counted logical training config and one start, even though a linear solve has no gradient optimizer. Failed source/data/solve calls remain counted by the future exact runner. No free cell fitting or hidden episode/CF generation.

## Pairwise identifiable cell model

Let k be the frozen six-field `public support_key`: public unbound presence, upload competition, report-age bin, waiting-occupancy bin, focal destination and canonical upload nomination. For each labeled state and unordered pair i,j:

`y_ij = [(holding_i - holding_j)/N - (q_i-q_j)] / delta_ms`.

The cell potential θ(k) minimizes the SAME parent/state/pair weighted residual objective:

`sum_parent (1/12) sum_state (1/n_parent) sum_pair (1/m_state) [θ(k_i)-θ(k_j)-y_ij]^2`.

Source builds weighted incidence rows `sqrt(w)*(e_ki-e_kj)` and calls `numpy.linalg.lstsq(..., rcond=None)` once. It never defines each state's anchor residual as zero and then averages cross-state pseudo-targets. Pair differences do not identify those separate additive constants. Equal keys produce a zero incidence row and a constant irreducible error; counts/weighted constant loss are reported rather than manufactured as fitted signal.

The TRAIN-only pair graph joins keys that co-occur in a labeled pair. Each connected component has an unidentified additive constant. Minimum-norm convention selects zero-mean coefficients in each component; a numerical roundoff correction enforces that zero mean without changing identifiable within-component differences. Source requires observed solver rank equal `number_of_keys-number_of_components`; unresolved numerical rank stops rather than silently using regularization or an arbitrary cross-component prediction. Signal target magnitudes never affect graph, coefficients, normalization, support or a parameter choice.

**No decision compares arbitrary constants from different components.** CELL retains a0 always; an alternative is eligible only if both anchor and alternative have support from>=3distinct canonical fitting parents and both keys are in the same identified TRAIN component. Missing/unidentified anchor or absent component returns a0. The same component restriction is applied by offline grouped metrics and deployed CellActor. Report component-excluded actions and unidentified-anchor states. This is a real coverage/identifiability limitation: superiority to CELL cannot be attributed to richer models without showing how much comparator support was excluded.

## Efficient deployment and matched zero

The independent `cell_actor` factory defines a `CellActor(B.Actor)` subclass with its own baseline `__call__`; original frozen `methods/v7_route_b.py` remains byte-unchanged. It uses the same common public ingestion, finite candidates/AVG suffix rebuilds, nominal graph, legal action set, q−q0 units, canonical action-key ties and a0 preference. Only the learned residual potential is a public-key lookup plus the explicit identification restriction above. It does not construct85features or unused B throttle-feature history. Common history legitimately needed by baseline preprocessing remains paid.

RIDGE/MLP deployment remains original B.Actor and original85features/prediction. Support-matched ZERO for their artifacts remains original B.Actor(residual=None,support=...), which already avoids85feature construction. For a CELL artifact, matched ZERO uses the same CellActor and component/support mask with θ identically zero. These masks differ, so the evaluator requires explicit scope:

- `b_zero_scope='SUPPORT_ONLY'` for a RIDGE/MLP artifact.
- `b_zero_scope='CELL_COMPONENT_AND_SUPPORT'` for a CELL artifact.

Do not label these two zero controls interchangeable or use different masks to claim a learned effect. Offline CELL zero is built from the TRAIN graph before coefficient fitting; Ridge/MLP's offline zero and formulas are unchanged. Nominal graph work still occurs online and may dominate all model costs. No speed or net-gain claim follows from source size.

## Artifact and evaluation APIs

Proposed fitter promotion remains `scripts.v7_b_fit`; existing `fit_one`, `logical_config`, `Reader`, `load_dataset`, `coverage_gate` and `load_policy` APIs remain. `logical_config('CELL')` returns exactly the one λ0/no-selection configuration with seedNone. CELL parameter JSON stores aligned keys/values/componentIDs; placeholder mean0/std1 arrays are marked unused by CELL's config. Deployment requires expected artifact fileSHA, actual training source manifest and logical configSHA as before. CELL import/prediction needs no torch or optimizer. JSON lookup roundtrip is source-proposed, not observed evidence.

Proposed evaluator promotion remains `scripts.v7_candidate_entry`. Only `actor_from_spec` receives a new branch:

`policy='ROUTE_B'`, `b_variant in {'RIDGE','MLP','CELL','SUPPORT_ZERO'}`,
`artifact_path`, `artifact_sha256`, `training_config_hash`, `training_source_hash`.

Nonzero variant must match artifact.method. SUPPORT_ZERO additionally requires the explicit mask scope above. Artifact path must be project-relative and expected bytes must match before loading. Root's existing outer/inner input seal still must include the weight file and exact source; the actor factory does not authorize itself. A/D/ALL_LOCAL/prior-selector/AVG/CPU_ONLY/SEPARATE code and physics/clock/reward/registration/result logic are unchanged. Cold artifact loading remains outside callback, as in existing D loading; online feature/lookup/nominal/guard costs remain in the common paid callback. No extra training or CF occurs during evaluation.

## Scientific and operational boundaries

The same eight signal parents are development evidence, including MLP epoch selection; they are not independent confirmation. CELL itself has no signal-based parameter or epoch selection, but cross-method comparisons on these already inspected data remain developmental. Pair regrets are over each labeled<=4-action macro under one original future, not a guaranteed posterior expectation, all16-action oracle or deployed flow improvement.

Before executable promotion: independently review incidence weighting, component gauge/rank, identical masks between CELL and its zero, source interfaces/artifact config hashes, and Ridge/MLP math preservation; then freeze one new complete source manifest after the old CF2 source has stopped. Do not modify a running experiment's sealed tree. Exact global six-config/eighteen-start/CPU/CF/ordinary and confirmation reserves remain mandatory. No fit, actual equivalence, LEARNING-READY, mechanism success, GO-CONFIRM or GO-SCALE is declared by this source task.
