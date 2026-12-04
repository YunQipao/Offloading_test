# V3 baseline code review B — PRIVATE

Decision: **GO, scoped static reliability/math/code gate** for the exact staged CAL/QECT implementation and eight author configurations identified below. No blocking defect found. This is neither execution authorization nor GO-CONFIRM/GO-SCALE/GO-FULL-EVAL/GO-SUBMISSION, and provides no empirical performance evidence.

## Scope and independence

I read repository AGENTS.md, the actual staged adapter, immutable D0, configurations/manifests and existing runner before reading baseline_prereg.md and the author handoff/specification/fixtures/fix log. I did not read peer reviews or sealed_confirmation. Only this report was written. No target import, compilation, model call, test, executor, server access or scientific execution occurred. A separate standard-library bytes/JSON/hash check verified seals and configuration parity; that is static analysis, not experimental computation. Native reviewer context/file ownership supplies procedural independence, not OS identity isolation.

Reviewed adapter SHA256: `a0798144648b86b22d300578076a651f3c0cd7fef9d927c28f8fa54af35969fc`.

Reviewed sibling and repository D0 SHA256: `d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee` (both independently hashed, identical).

Reviewed author configuration manifest SHA256: `0ce17fdcb95c820350677f392fb8c38b81fc7d751453e1743c6f75eb5e0ef503`; this binds all eight exact author configuration bytes and payload seals. Source manifest SHA256: `d4f7fe77863e402860fa44e441e0e89099fcc59668a38519134297a85c232c80`; every listed author-file and read-only-provenance hash matched. Preregistration SHA256: `7d802a460d6e82bdd7ecc78835a6169eaa12cf79b09a449263482d108ed29ac0`. Existing runner SHA256: `b85e4fc66718b7906f7b92db6a9da07ec576afbd91cf1e44e576584726852a85`.

## Strict validation and eight units

Adapter lines 33–113 whitelist exact wrapper/payload keys, identifier strings, finite registered priors, calendar, CPU durations, delays, deadlines, packets, horizon and resource settings. Integer checks exclude bool aliases; duplicate JSON object keys are rejected at decoding. Unknown fields, policy/case variants, reordered/duplicate calendar or prior entries, external data, changed seed/unit/resources and false review attestations fail before physical execution. Arbitrary JSON nonfinite numbers cannot pass the sealed typed fields.

Independently parsed all eight files: exactly eight unique `(case,policy)` pairs, the Cartesian product C1-DENSE-1/C2-DENSE-2/C3-GAP-1/C4-NOLOSS with calendar_individual_completion/queue_expected_sum_lists. Each payload equals its frozen fc12 counterpart after removing only policy. All author configurations have `single_process_reviewed=false`. There are four seen cases, not eight independent scenarios or a holdout set.

## Information, actions and exact expectation

D0 remains literal, with no monkeypatch or new physical dynamics. Lines 365–367 remove realized_scenario before either planner receives the model; only the physical executor receives the selected loss vector. Beliefs contain hypothetical prior states, not actual hidden receiver state. D0 filters one parent history at every tick; adapter branches partition that parent by next public observation. Distinct histories are not merged merely for matching observations. Memo keys include model identity and the complete sufficient belief, scenario IDs/full hypothetical states included.

All four lists are literal preregistered permutations of every packet. list_action scans the full D0 legal set: in-flight/ACK packets stay ineligible; downstream upload remains allowed; a fresh higher-ranked packet can precede a lower-ranked retry; -1 is returned only when globally forced. Each fixed-list forecast retains the same list through every child public group. Selection has no per-hidden-scenario optimization, action-prefix search or new rollout revision.

CAL's per-interval unfinished-target indicator telescopes exactly to remaining physical target delay, with zero for a target already finished in that hypothetical state. It still drains the full global legal model to public termination. QECT uses only future final-stage completion charges. Historical charges are omitted consistently because they are fixed for all available actions at that history; terminal feedback drain adds no charge. Exact Fraction comparisons and list-ID tie breaks match the preregistration.

The exact prior evaluator calls the same choose function recursively at each future public belief, with Fraction immediate means and group probabilities. Thus it computes the closed-loop switching policy, not the root best-list forecast. Scenario IDs travel along one deterministic policy trajectory, so per-scenario completion tracking is consistent. Completion accounting checks that every final completion exists and that their exact uniform mean equals the recursively accumulated charge. No float affects choice or that equality check. The float endpoint is accompanied by exact numerator/denominator records.

## Executor order and extra executions

There is one physical call site, line 367, using a newly constructed online planner with empty caches. Only after its completion does line 374 construct a distinct planner for exact prior prediction. They share the work meter, not caches. First-cold/subsequent aggregate/max online timing is explicit. Inherited D0 execute increments/checks actual_evaluation_calls; adapter requires exactly one before COMPLETE. No forecast or expected method calls execute, and no model/test/import execution is hidden in the author preparation script. No subprocess/network/parallel scientific worker is introduced.

## Caps, runner integration and accounting

The shared meter checks before each new nonterminal forecast/expectation expansion and before every hypothetical transition: combined 150000 states and 500000 prediction/filter transitions across both phases. Physical transitions remain separately counted. Horizon 48 is inherited; no truncation value or fallback is substituted. Cap exhaustion records INCOMPLETE and exits nonzero; other caught errors record FAILED. A hard kill/timeout can lack result.json, so the outer preserved runner record remains authoritative.

Adapter verifies Linux, singleton affinity, positive bounded soft/hard CPU and address-space limits, thread caps1 and hidden GPU. Existing runner supplies CPU60s, AS1GiB, wall75s, source snapshots, locked serial execution, fresh memory/disk/CPU preflight, STARTED fsync before launch, wait4 child CPU/RSS, raw records/hashes, duplicate refusal, unresolved-STARTED refusal and cumulative budget/deadline checks. Its source snapshot includes both sibling prototypes, so D0 import resolution plus explicit sibling/hash verification fit this integration. No need for an extra infrastructure/scientific trial was identified by this static review.

The two-file author code_manifest is correctly identified as insufficient for final runner approval. Director must stage these exact source bytes, change only false→true attestations after both fresh reviews, regenerate the configuration seals, bind the full runner code manifest and reconcile original/cumulative CPU, all failed/timeout units, deadline and at least16 independent-confirmation units. This ordinary finalization changes config hashes and is not permission to change science. Existing hold/approval state is not changed by this report. No automatic replay or replacement is supported.

## Metrics and reproducibility/fairness

No malformed scientific metric found. Actual completion uses D0's physical final-stage boundary events; exact prior/per-workflow/per-branch completion is separate from list scores. The inherited action-score field is empty, avoiding CAL target-delay labels being mistaken for joint action values. Physical CPU idle equals last physical completion minus total service; application-feedback drain and public-termination idle are separately named. Prephysical opportunity capacity/unused slots use tick < last physical completion; full-calendar unused capacity has explicit separate names. Zero control bytes and dimensionless synthetic evidence are labeled model assumptions.

Online versus exact-prior counters/timings are separated, with total process CPU and RSS. Selection/forecast/transition CPU fields are nested, overlapping measurements and must not be added as disjoint costs. Old warm replay decision times cannot support a cold speedup claim. Resource limits guarantee bounded attempts, not that all eight expectations finish. Compare all frozen controls without rerunning or favorable reselection; C2 regressions and C1/C4 ties remain mandatory. C3 alone cannot establish general dominance, novelty or deployment efficiency.

## Six-field stage assessment

1. **Covered claim:** exact source/config implementation fidelity, causal/action parity, finite exact closed-loop expectation, physical metrics, one actual call, metering and existing-runner compatibility for these eight seen diagnostic units.
2. **Remaining space:** measured outcomes/runtime feasibility; independent scientific family/claim review; final staged manifest/config approval; fresh server resources and cumulative ledger reconciliation. No holdout or deployment inference is covered.
3. **Technical/model defect:** no blocking defect identified within this scope. CPU-ID priority, free application feedback, retries-always-succeed and no decision delay remain frozen model limitations, not repaired by this adapter.
4. **Resolving evidence:** exact final staged identities plus existing-runner durable accounting/enforcement records, and complete valid outputs or preserved failed/incomplete records from at most eight charged attempts.
5. **Cheapest validation:** Director performs static staging/hash/attestation checks and reconciles resources; if the independent scientific gate also passes, use the already preregistered sequential eight units with no extra tests, baseline reruns or replacement attempts.
6. **Current-stage decision:** **GO for this exact static code/config gate only.** Director retains launch authority; all broader research/confirmation/scale/submission gates and V3 private-publication restrictions remain unchanged.
