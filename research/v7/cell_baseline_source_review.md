# Independent CELL baseline source review

2026-12-06. **GO for source-level mathematical admission of the proposed mature CELL baseline and B evaluation interface. REVISE integration before CELL execution. INCONCLUSIVE for actual fits, equivalence, performance, or LEARNING-READY.** No author code was changed or approved for execution by this review.

## Evidence and boundaries

Read the three assigned proposals: `work/v7_learning_proposals/v7_b_fit_with_cell.py`, `v7_candidate_entry_with_b.py`, and `cell_baseline_contract.md`. Compared the proposed fitter/evaluator text to their live sources; checked the already reviewed `scripts/v7_b_fit_entry.py` whitelist/accounting interface. AGENTS.md and earlier B mathematics/source-manifest review apply. No imports, compilation, tests, fits, physical targets, labels, or sealed/reserved data were accessed. Only this report was written. Inspection/provider CPU is unmetered administration, not claimed zero measured CPU.

Reviewed proposal SHA256 values:

- Fitter: `1825359eabadb8d1f5134aaf900bb400a1fdb5564d95f153746bde9065612ec3`.
- Evaluator: `c653df7f0d75ba84c7d3778938cc18f18c4ababd8ed907df26e4301d50e7b220`.
- Contract: `9c2a4b231390fda9d5288f6d11526933e0e7cc82c93ec055495fbb2800be09ea`.

## λ0 weighted pair-incidence fit

**GO.** The one CELL configuration explicitly has L2=0, no signal selection and no seed. Each pair contributes design row `sqrt(w)*(e_ki-e_kj)` and response `sqrt(w)*y_ij`, with `w=1/(12*states_in_parent*pairs_in_state)` (`v7_b_fit_with_cell.py:285–303`). One `numpy.linalg.lstsq(...,rcond=None)` solves precisely the declared weighted pair-residual least-squares objective. Same-key pairs produce a zero row; their irreducible weighted y² and counts are reported, rather than treated as fitted distinctions. The existing target units are unchanged: model potential is dimensionless and scoring multiplies differences by delta_ms.

The union-find graph uses fitting action keys and pair incidence only, never target magnitudes or signal worlds (`:146–166`). Positive row weights preserve graph rank. Its theoretical rank is number_of_keys minus number_of_components, including isolated keys; source checks returned numerical rank against that value. Minimum-norm LS selects the zero-mean gauge per component, and subtracting any computed component mean leaves every observed identifiable difference unchanged. Numerical rank failure stops, with no regularization/parameter rescue. This is a sound mature challenger, not a novel method or an expectation/oracle claim.

## Identifiability and independent FIT-parent support

**GO.** Existing canonical enrolled source-parent grouping and support counting are unchanged. Sets of fitting parent IDs count each key once per source world, not once per state/pair/branch; signal worlds never increase support. For CELL, both the anchor key and alternative key need support from at least three distinct fitting parents, and their fitted TRAIN graph component must agree. Missing/unidentified/unsupported anchor returns a0. Offline metrics implement the same restrictions (`:220–227`) as CellActor (`:197–202`). Arbitrary additive constants from disconnected components are never compared.

Connectivity may be supplied through low-support intermediate keys, and key count is coarse rather than a guarantee of continuous-state similarity. Those are explicit finite-data limits; the implementation does not promise that every identifying edge independently has three-parent replication. This does not contradict the declared endpoint-key support rule. Component/anchor exclusions are reported offline and must accompany comparisons. A restricted comparator cannot support an unqualified claim that richer models improve only because of representation rather than different coverage.

## CELL versus ZERO comparison scope

**GO.** CELL's offline zero is created from the same fitting graph before coefficient fitting. Deployment `lookup.zero()` preserves keys/components, zeroing only values; both CELL and its zero use the same CellActor and support map (`:178–180`, `:403–407`). Thus learned correction is isolated within identical component/support rights.

RIDGE/MLP's zero retains their original support-only mask. Proposed evaluator requires `b_zero_scope='CELL_COMPONENT_AND_SUPPORT'` for a CELL artifact, and `'SUPPORT_ONLY'` for other B artifacts (`v7_candidate_entry_with_b.py:71–73`). These zero controls must retain their explicit names in reports. Comparing their raw regrets without accounting for different eligible sets would be misleading; pair regret is against the best eligible labeled action, not a common unrestricted oracle.

## Preservation of Ridge and MLP mathematics

**GO on textual comparison.** Existing data/target checks, 85-field bit indices, signed-log transform consumption, fitting-only normalization, parent/state/pair weights, Ridge L2=1 normal equations, one MLP seed31001, 85→32→16→1 architecture, optimizer/settings, fixed100epochs, earliest tied epoch selection, and tensor/JSON checks remain unchanged. The metric refactor caches per-action potentials but preserves original non-CELL scores and action tie ordering. Added component counters are zero for these predictors. No extra model seed, fit rerun, physical interaction, or signal-selected CELL setting is introduced.

Eight signal parents remain development evidence. MLP selects an epoch on them; CELL has no coefficient/parameter selection on them, but cross-model conclusions on shared inspected signal data remain developmental. This review does not promote those worlds to independent confirmation.

## Deployment work and artifact binding

**GO, source semantics only.** CellActor performs common public preprocessing, candidate construction, support/component lookup and the same nominal graph. It does not call B.features/transform or B._history; hence it avoids the unused85feature vector and throttle-feature history. Its inherited constructor allocates small empty history containers, not feature computation. RIDGE/MLP continue using original B.Actor. Support-only ZERO also uses original B.Actor's zero path, which does not construct85features; its existing small history maintenance remains paid. No online timing advantage is claimed; nominal graph/candidate costs can dominate.

The proposed evaluator adds only the ROUTE_B factory branch; textual diff leaves all other actor branches, physics, clock, reward, registration and results unchanged. It verifies project-relative lexical artifact path, exact artifact bytes, nonzero variant/method equality, explicit zero scope, then load_policy verifies configuration digest and actual training-code source digest. A trusted sealed runner must include artifact bytes and relevant sources in its input manifests; this factory does not supply authorization. As previously reviewed, full Python/requirements source identity and inner code+data dependency digest intentionally differ and must not be forced equal.

CELL payload validates aligned unique keys/values/components, finite values and nonnegative integer component IDs; saved placeholder normalization arrays are unused for CELL. JSON lookup roundtrip is proposed but unobserved. The source roundtrip probes values; actual post-save component/mask and same-history action equality remain appropriate affected checks before deployment. No torch/numpy optimizer is imported on the deployment path; the shared fitter module imports these only inside its fitting branches.

## Concrete integration blocker

**REVISE before a registered CELL fit, not a core CELL mathematics rejection.** The live `scripts/v7_b_fit_entry.py:40` accepts only RIDGE/MLP. Its line90 reports a linear solve only for RIDGE. Therefore promoting only the two proposed Python files cannot launch CELL through the existing adapter; bypassing it would discard the registered exact runner contract. A narrowly scoped, separately reviewed adapter change must admit CELL and report its one actual linear solve, while preserving the existing paid start/config failure semantics and B-specific readiness requirement. That change is not part of these reviewed proposal bytes and is not approved here in advance.

Candidate factory intentionally imports promoted `scripts.v7_b_fit`, not the proposal path. The fitter and evaluator must consequently be promoted together only after the active old-source job has stopped, then frozen under one new complete source manifest. A separately allocated CELL config/start and exact outer/inner specs/approvals remain required; no fit or execution gate is opened by source admission. Existing gate-plus-data CF accounting, full label provenance and unchanged global six-config/eighteen-start/CPU/confirmation reserves also remain prerequisites.

## Six-field disposition

- **Covered claim:** correctness of the proposed λ0 cell fixed-effects equations, TRAIN graph/support restrictions, matched CELL zero, preserved Ridge/MLP formulas, and artifact/deployment source interface.
- **Remaining space:** finite wrapper integration, source promotion/freeze, exact billing/config approval, actual solve/save-load/action checks and separately authorized closed-loop evidence.
- **Technical/model defect:** no blocking mathematical defect found in the proposed CELL fit or mask. Concrete integration blocker is the current adapter's RIDGE/MLP-only whitelist and RIDGE-only solve counter. Different CELL versus Ridge/MLP coverage is a controlled limitation requiring disclosure.
- **Resolving evidence:** reviewed finite adapter update, final exact source/config/input manifests, one counted CELL start/config, measured resource receipt, actual fitted graph/value serialization and matched-mask action evidence when execution is separately released.
- **Cheapest validation:** source-only adapter/config review first; then one permitted CELL solve on the same complete grouped labels, without extra hyperparameters, parent worlds, CF labels or outcome-dependent rescue.
- **Current-stage decision:** **GO source-level mature-baseline admission; REVISE integration before execution; INCONCLUSIVE for actual fit/equivalence/LEARNING-READY/performance/confirmation.** This independent review neither modifies nor self-approves author code.
