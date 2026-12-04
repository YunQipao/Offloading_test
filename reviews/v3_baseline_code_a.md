# V3 baseline code review A — scientific fidelity

Date: 2026-12-04. **Verdict: GO for the exact restricted eight-unit CAL/QECT diagnostic protocol, subject to the separate Reviewer B and Director execution gates.** No scientific implementation defect requiring REVISE was found. This is independent source/configuration approval of a bounded mature-comparator exercise, not permission to launch, a new-method admission, or GO-CONFIRM/GO-SCALE/GO-FULL-EVAL/GO-SUBMISSION.

## Independence and inspection order

I am a fresh reviewer, not the baseline author. I read the repository AGENTS, staged handoff/specification/manifests, all eight actual configs, the complete final adapter and complete frozen D0 source before reading baseline_prereg.md or the V3 admission opinions. I then read the preregistration, admission A/B and theory evidence, author paper fixtures/fix log/static audit, and relevant failure/literature mapping passages. Output-truncated admission passages relevant to this decision were reread in smaller selections. I inspected runner enforcement call sites, but full execution/accounting certification belongs to Reviewer B and Director.

Only bytes, text, JSON and SHA256 were inspected. No target import, compilation, selector, transition, model, test, microtest, executor, experiment, server access, peer-review report, sealed confirmation input or public publication was used. Only this assigned report is written. This native reviewer context is independent of the author, not an OS security boundary. Shell/tool/JSON/hash review CPU is unmetered analysis; no zero-CPU assertion is made.

## Exact reviewed identities

Staging root: `/Users/palma/Documents/Codex/2026-12-03/agent-ieee-tmc-computation-offloading-task/work/v3/baseline_engineering`.

|Artifact|Verified SHA256|
|---|---|
|prototypes/v3_mature_baselines.py|a0798144648b86b22d300578076a651f3c0cd7fef9d927c28f8fa54af35969fc|
|prototypes/recovery_b_rev2.py, both staged copy and frozen repository original|d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee|
|work/v3/baseline_prereg.md|7d802a460d6e82bdd7ecc78835a6169eaa12cf79b09a449263482d108ed29ac0|
|source_manifest.json|d4f7fe77863e402860fa44e441e0e89099fcc59668a38519134297a85c232c80|
|config_manifest.json|0ce17fdcb95c820350677f392fb8c38b81fc7d751453e1743c6f75eb5e0ef503|
|code_manifest.json|003dbf5d458a5a6323312dfe548a62fe135dc644ff45cd2b80b76cadc1419ab9|
|Frozen confirmation source|fc12d68b17635e219dfa20e4141de8e9e8f9ce8247d643f0691c423376463038|
|Existing scripts/run_experiment.py|b85e4fc66718b7906f7b92db6a9da07ec576afbd91cf1e44e576584726852a85|

Every file hash in the staged source manifest and every read-only provenance hash matched current bytes. The source manifest is an author seal, not an independent outcome or complete runner snapshot seal.

|Config filename under configs/|Verified SHA256|
|---|---|
|C1-DENSE-1-calendar_individual_completion.json|f43e42d23941a66f7c4bcefdb0b04022eddf85e091077e316aec2da6c4b46a29|
|C1-DENSE-1-queue_expected_sum_lists.json|caa7b5aaf87d3cc13a7b47bbb2233dcc586264960a6a92431b3e524aa0a6dd32|
|C2-DENSE-2-calendar_individual_completion.json|95f88ef46cc86bee6ed9c793c3b405937a36c6e7b7506e34934b62d26d2b9a20|
|C2-DENSE-2-queue_expected_sum_lists.json|a006b3f1e75dcdfb6f69d73d3410546da27c4fe28a298a27f4048ddc2754ba0e|
|C3-GAP-1-calendar_individual_completion.json|e7c3a017c366a5f2f295b3bb7b18ed40e67ce9395309e41ce036116560591060|
|C3-GAP-1-queue_expected_sum_lists.json|6585fa5be0887c2cf5329e7c28808b86ad12ffb333caec9d559a851a95052cf1|
|C4-NOLOSS-calendar_individual_completion.json|7ae4822590d8f95560bc78482b2f5568c36b06ca0bd6fa78df21ee789406c97e|
|C4-NOLOSS-queue_expected_sum_lists.json|dfe593cf15f087c25b3e4d994fd42decc402da929592317532fb3bdbda81d126|

Independent JSON comparison against each manifest-named frozen causal_two_step config found **policy as the only payload difference**. Frozen config hashes also matched. Every new wrapper has seed0, one unit, CPU60s, wall75s, memory1024MiB, GPUfalse, data none, and single_process_reviewed=false. Exactly two policies × seen C1–C4 are whitelisted (adapter lines25–113); no hidden extra science fields or alternate cases are accepted. These exact unapproved bytes intentionally refuse execution. Director's later administrative false→true change must be recorded and rehashed with the complete staged runner snapshot; this verdict does not approve arbitrary configuration changes.

## Check — CAL and QECT faithfulness and mature scope

The lists at lines21–22 exactly match preregistered A-first/B-first blocks and the two one-packet round-robin constructions. They contain all six inputs, use no case-indexed prefix, CPU threshold or outcome table, and are shared by every case. The case table is used to enforce frozen fixture identity, not select a list. These are ordinary list-scheduling/policy-switching adaptations with full calendar/queue prediction. They are substantive stronger challenges than the old aggregate-work/retry-tier controls because they propagate receipt, precedence, CPU occupancy, interference, risk and feedback in the common model.

CAL evaluates exactly (L0,target A) and (L1,target B), lines244–249. Its per-tick target charge at lines221–225 is one precisely while that target is physically unfinished in each hypothetical state. Summing over intervals gives C_target−t for an unfinished target and zero for an already-finished target, including mixed posterior completion states. Other workflow traffic and min-ready-ID CPU competition remain present. CAL genuinely follows the preregistered individual remaining-completion objective; it must not be represented as a sum-completion optimum. The possibly persistent preference for a physically finished target is the explicitly frozen zero-score/fallback behavior, not an implementation substitution.

QECT evaluates exactly L0–L3 with target=None. D0 transition lines92–99 charge the boundary clock only at final stages1/3; adapter branches lines177–194 average those charges exactly. Forecast lines220–225 add all future charges, with already-incurred charges omitted as choice-independent constants. This is future sum final physical completion, not sum intermediate finishes, target delay, public feedback completion or a truncated surrogate.

`min(values)` selects exact Fraction score then list ID (lines248–253). For CAL list IDs equal target IDs, so its tie is A then B. No floating tolerance, previous action, hidden tie repair or outcome-based list setting appears. The fix log reports an instrumentation-only pre-review source change and no executions; source inspection finds the frozen policy definitions intact. Static review cannot independently prove all historical author activity, but there is no outcome table or fitted case-specific policy branch in these bytes.

Both families are honestly labeled **custom mature adaptations**, not faithful full SDTS/HEFT/PEFT reproductions. Their ordinary list construction and complete shared-model forecasts satisfy this admission stage's essential calendar/queue challenge. Four lists do not exhaust mature scheduling: failure of both cannot prove rollout necessity against all such methods, new unlock state, novelty or practical value. CAL's weaker individual objective is explicit and complemented by objective-aligned QECT. Published-algorithm equivalence or exhaustive literature clearance is not certified here; source access tiers remain those recorded in the literature/admission reports.

## Check — causal information, actions and fixed forecasts

Adapter lines365–367 remove realized_scenario before the one common planning model is constructed. Both planners receive that model; the selected loss vector reaches only literal D0 execute. Planner constructor lines158–165 rejects an actual-branch indicator. Inherited root/obs retain scenario/state pairs and public-observation homogeneity/horizon checks. Predictions use prior hypothetical states, not actual receiver state.

Each branch group is formed from one parent's full sufficient belief after one common action (lines177–194). Scope plus full belief, list and target key forecast caching (line209); choice/expectation have separate scope/belief caches. Histories are not merged merely because current public observations match. `list_action` depends only on the group's public observation/global legal set (lines171–175). Forecast recursion passes the **same list and target** to every future refined group (lines224–225), never calls choose/reference/rollout, and never optimizes hidden-scenario schedules before averaging.

All action eligibility comes literally from D0 actions. Flight/ACK packets are skipped; declared-loss packets return to their original list rank. A higher-ranked fresh packet may precede a lower-ranked retry. Downstream packets remain legal from release0; public completion never prunes them. Only global legal set (-1,) permits idle. Same D0 nonpreemptive min-ready-ID CPU, feedback rules, retry guarantee and known installed calendar are used for every prediction and physical transition. Known calendar/prior is causal within this finite model and is not actual future successful delivery.

## Check — closed-loop endpoint, revision freeze and bounded execution

The only physical call site is b.execute at line367. A fresh online planner precedes it; a distinct fresh planner evaluates expected(root) afterward (lines366–379). Expected recursion calls the same choose on every future public group and uses exact Fraction weights (lines270–285). It therefore evaluates closed-loop CAL/QECT, not a root fixed-list minimum. Per-scenario physical completions are gathered only in expectation transitions and cross-checked against the exact total at lines380–390. Fixed-list scores are separately labeled; the old per-action score field is empty. No optional replay/microtiming call is implemented.

Inherited rollout/reference functions remain unused by these call paths. D0 is byte-identical and is neither monkeypatched nor assigned new tails/depths. This is a new comparator adapter, **not frozen rollout revision3**.

One shared meter spans both planners: 150000 nonterminal new forecast/expectation states and 500000 prediction/filter transitions, checked before work (lines135–149). Exhaustion raises Incomplete; there is no fallback objective or replacement policy. Physical transitions are distinct. These static facts do not establish that all eight units finish under caps. Any timeout/cap/failure consumes its registered unit and supplies no comparator performance evidence.

Metric relabeling separates physical CPU idle from application drain and prephysical unused opportunities from full installed calendar capacity (lines310–324). Selection/forecast/filter/prior timing and cache work are exposed; overlapping timing portions must not be added as disjoint costs. Internal main timing begins after imports/argument parsing, so outer runner child rusage remains the authoritative whole-process accounting. Old warmed replay timing cannot establish a cold speedup. No modeled decision delay, real control-byte cost, deployment latency/energy claim or robustness guarantee follows.

## Six-field gate disposition

1. **Covered claim:** these exact bytes faithfully implement the sealed two-family, same-information/action mature-list discrimination question with exact complete closed-loop endpoints.
2. **Remaining space:** whether they cover seen C3 and what C2 tradeoff remains is empirically unknown; residuals only reject these frozen lists.
3. **Technical/model defect:** no blocking scientific code/config defect found. Finite exact prior, guaranteed successful retries, free feedback, fixed CPU-ID dispatch and tiny seen fixtures remain explicit model limits.
4. **Resolving evidence:** separate Reviewer B approval, Director's exact complete snapshot/config seals and fresh resource/ledger/queue/lock/deadline reconciliation, then complete raw records for at most these eight units. Preserve failures and every old simple/reference/candidate comparison.
5. **Cheapest validation:** the existing static paper legality/causality checks plus this source review; do not add uncharged tests, old-policy reruns or optional controls. A failed comparator implementation is not evidence favoring rollout.
6. **Current-stage decision:** **restricted execution GO at Reviewer A's scientific-fidelity gate only**. Director retains launch authority; configs currently remain nonexecutable. Preserve at least16 untouched confirmation units, original cumulative charges/CPU and 2026-12-06T13:07:16Z deadline. C1–C4 remain seen diagnostics. Withdraw C3 rollout necessity if either comparator meets its preregistered threshold; do not repair lists/ties after outcomes or reopen rollout2/2. No automatic control launch or broader research/paper gate, no state edits, and V3 remains private with no public push.
