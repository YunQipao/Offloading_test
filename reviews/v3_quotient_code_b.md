# Independent exact-code reliability review B

PRIVATE, 2026-12-04. **GO for the restricted static source/configuration gate for THREE separately charged C2 development units**, subject to Director attestation, final exact configuration and full runner-manifest binding, current resource/accounting/queue gates and deadline. No source repair is requested. This is neither execution authorization nor a scientific-value, confirmation, scale or submission pass. Authored configs intentionally remain nonlaunchable (`single_process_reviewed=false`).

## Check 1 — Independence, inspection order and exact identities

I read repository AGENTS, the complete adapter, all three exact configs, source/code manifests and the complete immutable sibling D0 BEFORE spec, handoff, paper fixtures, Scientist A and the prior method theory review B. Subsequently I inspected the runner's actual attestation, snapshot, environment, affinity, rlimit and wall-kill logic, author static audit and config manifest. I did not read the concurrent code reviewer, Scientists B/C, holdouts, sealed conditions or new result files. This native reviewer context shares filesystem permissions; independence is not OS isolation.

Review operations were textual reads and standard-library JSON/byte/hash inspection only. No target import, compile, test, transition, solver, selector, physical execution, model call or server action occurred. Only this report is written. Analysis/tool overhead is unmetered, not zero experimental CPU. No experiment unit is consumed by this review.

Reviewed adapter SHA256: `490133a2d524a88cd333536544fba9b267457e4f38ecf330e5d0f3d9e0cbea1f`.

Reviewed source-manifest SHA256: `10b826517d635e241683f8824cdc92129c46ba1c66f3c85bea3572e2b1c56720`.

D0 SHA256: `d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee`; sibling bytes equal the frozen repository source. Every file entry in the source manifest independently hash-matched. Code/config manifests also match their source-manifest entries.

|Mode|Reviewed author config SHA256|
|---|---|
|exact_full|`7c4b0772db9e7669e9966c51de88838695feac6cd13f17472bd6d42938d38c1f`|
|exact_action_only|`ffac1ba8e599888f86e7ac742c1e089f60b3caece40505cd0a1416c4130cd68f`|
|exact_joint_quotient|`fce25558833abd55342646b1b839a62aab1c57c725d52671382be25e547b180f`|

Attestation changes config bytes and requires new exact hashes/Director binding; the table approves the inspected author science/resources, not an unspecified runnable file. The two-file author code manifest is a staging subset, not the runner's complete snapshot manifest.

## Check 2 — Joint weighted future atoms and common permutation

`key` constructs an exact normalized measure over `(entire D0 state, loss ticks >= absolute current tick)`, adding `Fraction(1,len(belief))` for each original scenario atom. Identical atoms accumulate mass before serialization with numerator/denominator. It does not replace unequal merged masses with uniform weights. Current whitelisted two equally likely deterministic scenarios remain uniform over surviving ORIGINAL indices after filtering; retaining those expanded indices in transition work therefore implements the weighted measure exactly.

Erasing past loss ticks is sound here: D0 consults only the present tick for a fresh send; all prior consequences remain in receipt, transport, CPU/running/end fields and pending transport/application records. Whole state, absolute tick and pending times remain present. Equal suffix with unequal state cannot merge; equal state with unequal suffix cannot merge. No time shift, object/CPU exchange or marginal factorization occurs.

The six `GROUP` permutations exchange only packets 0/1/2. Each candidate uses ONE permutation across ALL atoms. `permute_state` transforms transport, receipt and every pending transport packet label, retaining all other fields and packets 3/4/5. Thus it preserves joint correlations. There is no independent per-atom renaming. D0 packet-member interchange commutes with legal actions, AND readiness, transition, relabelled observation and cost; CPU priority is on fixed stage IDs and is unchanged.

`branches` groups successor ORIGINAL public observations before any value key. Observation probabilities remain exact support-count ratios, equivalent to summed posterior masses, and each posterior is the restricted expanded joint measure. Common relabelling preserves the observation law up to the corresponding single public-label bijection; it does not erase observed identities within a branch. Finite-horizon Bellman induction then preserves scalar continuation values. The memo stores the exact orbit tuple itself, not a collision-prone digest-only signature.

## Check 3 — Fresh/loss representatives, causal original-ID lifting and ties

For reachable M0 beliefs, any status-0 packet has receipt 0 and no pending transport event; any status-3 packet has a failed first send whose report has arrived, receipt 0 and no remaining report. Retries always succeed in D0, so a declared loss cannot arise from a failed retry. Within one object and one of these statuses, swapping two legal packets fixes every atom of the current belief and exchanges their Q values. This is the stabilizer argument justifying `(object,public transport status)` representatives. It is a reachable-belief argument, not a theorem for arbitrary hand-constructed hidden states.

Fresh and retry remain different classes because first-send loss depends on tick/scenario whereas retry success is unconditional. There is no cross-object dominance rule. Root candidates are six in full mode versus original IDs 0/3/4/5 in representative modes. Forced idle is preserved; idle is never added as an alternative when D0 requires a send.

`choose` receives only the common predicted belief, enumerates current ORIGINAL legal representatives, computes exact Q values and minimizes `(Fraction value, original packet ID)`. Each class representative is already its smallest original ID, so this also realizes the full-action original tie rule. The memo and witnesses contain no reusable action policy. A differently labelled cache hit supplies only its scalar value; fresh original-frame scoring performs the causal lift. Actual `realized_scenario` is removed from the planner model and appears only in the one executor loss handoff. D0 filtering uses actual public observation alone; private receiver state does not reach the selector. Float scores appear only in legacy JSON events, after exact action selection; exact rational scores are retained in the decision audit.

## Check 4 — Shared Bellman kernel and honest attribution

All three modes call the same `value/q/branches`, exact Fraction arithmetic, D0 root/observation/horizon checks, transition and executor. Full versus action-only changes the eligible action set; action-only versus joint quotient changes the scalar value memo key. No rollout tail or alternative dynamics enter any mode. State expansion counters include terminal states in every mode.

The full/action-only comparison isolates representative pruning under this common implementation. The joint/action-only comparison isolates incremental weighted suffix/orbit memoization and its construction cost. It does not separately identify suffix and orbit causal gains: hit-kind fields classify reuse relative to the first witness and may combine effects. Cumulative merged-atom counts are key work, not unique support size. Witness storage affects real memory/time. Normalization, canonicalization, rational arithmetic and audit overhead are real costs; sub-timers overlap and cannot be summed. Root and process CPU are the appropriate inclusive totals. Fewer states do not imply faster CPU, practical value, a new scheduling policy or novelty.

Director subsequently supplied an independent baseline observation: host `process_time` subintervals were quantized at approximately4ms, with six of eight cold timers reported0 despite nonzero work. I did not inspect those peer outcomes and do not independently certify that measurement. It establishes a relevant attribution caution: this adapter can remain unchanged, but a zero sub-timer must never be called zero cost, and tiny timing differences cannot establish a speedup. Prefer exact state/action/transition/key/canonicalization counters and runner whole-child CPU; report timing resolution and inconclusive small differences. Do not infer cold savings from overlapping or quantized subintervals.

## Check 5 — One mode, one cold root, at most one physical execution

The strict config selects exactly one scalar mode; there is no mode sweep. `main` creates one Planner and calls `value(root)` once with an empty cache. It reuses that Fraction as prior expected optimum and explicitly rejects a value other than 57/2 BEFORE execution. `expected` refuses a separate expected-policy traversal. No extra comparator/evaluation is hidden in the unit.

There is one `b.execute` call site and unchanged D0 execute increments/enforces a single physical invocation. Prephysical failure produces zero trajectories. Warm `choose` Q rescoring and filtering may do additional hypothetical work, which remains inside the SAME cumulative caps/counters and process charge. They are continuation/model work, not free additional solver units.

This ordering is **cold root solve followed by warm physical selection using the same cache**. It is explicitly labelled in ordering, timing note and completed-result `online_first_decision_is_cold=false`. It must never be presented as cold online first-choice measurement. Root counters/time are snapshotted before physical execution; final counters include filtering/selection. Historical 28.5 is only a quality anchor; selected physical completion alone cannot establish expected-value equality or tie correctness. Runtime equivalence remains unobserved until the exact approved runs complete.

## Check 6 — Caps, whitelist, failure records and runner compatibility

Pre-work checks limit newly expanded value states to 150000, combined reference/filter transitions to 500000, Q evaluations to 500000 and key requests to 1000000. Counts persist across root and physical phases. Physical tick transitions are separately counted; immutable horizon48 bounds the physical execution. No truncated finite fallback exists. Horizon/cap exceptions become INCOMPLETE with nonzero exit; malformed configs, quality mismatch and illegal lifting become FAILED. Runner CPU/wall kills may prevent adapter final JSON, so durable append-only runner evidence and consumed unit remain authoritative.

Exact wrapper and payload field sets, canonical JSON equality against fixed values, and duplicate-key rejection exclude unknown keys, bool/int aliases, modified loss/calendar/CPU/deadline/horizon, external data and altered resources. Only C2-DENSE-2, seed0, one unit, CPU60s/wall75s/memory1024MiB/GPUfalse are accepted. The reviewed false attestation configs deliberately fail validation; only the independently reviewed Director-attested equivalent can launch.

`resource_evidence` requires Linux, singleton affinity, finite positive CPU soft/hard limits <=60 and address limits <=1GiB, all four checked thread variables equal1 and empty CUDA visibility. Inspected runner sets the same variables (including NUMEXPR), pins one CPU, sets matching soft/hard RLIMIT_CPU and RLIMIT_AS, disables core files, uses fresh absolute config/output paths and enforces wall75s externally with the exact created process group. Sibling import path/hash checks match runner snapshot layout. No target subprocess, network or GPU call exists. This is static compatibility, not a claim of fresh successful server preflight. Outer runner must still enforce current lock/queue/resources, accounting, deadline and complete approved code/config identities.

## Six-field disposition

|Field|Finding|
|---|---|
|Covered claim|Exact reachable-M0 value preservation, public branch law, original-ID causal optimal tie selection and scoped one-mode accounting for the inspected adapter/config identities.|
|Remaining space|Observed completeness, root equality, actual ties, incremental quotient savings, CPU/RSS tradeoffs and scientific value.|
|Technical/model defect|No blocking source defect found in the inspected version. False author attestation is intentional; launch prerequisites are not satisfied by this report alone.|
|Resolving evidence|Independent complementary gate, Director exact attested config/full snapshot binding and fresh enforced runner checks; then inspect all three complete records and rational choices, retaining failures.|
|Cheapest validation|This static proof/code review uses zero target calls. If separately allocated, exactly three C2 solver units, one per mode, including failures/timeouts; no automatic retries or additional cases.|
|Current-stage decision|GO for restricted exact-source/code gate only; execution remains Director gated. No GO-CONFIRM/GO-SCALE/GO-FULL-EVAL/GO-SUBMISSION.|

Original rollout rev2/2 and source D0 remain frozen. Preserve V3 privacy, original deadline `2026-12-06T13:07:16Z`, cumulative 200-unit ceiling and at least16 confirmation-reserve units after reconciliation of all intervening charges. No holdout access, public publication, expansion or budget reset is approved.
