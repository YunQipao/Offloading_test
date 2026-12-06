# V7 platform audit fraction repair — source handoff

Scope: source edit only, `scripts/v7_platform_check.py`. No module import, target execution, fixture execution, training, physics change, config change, ledger change or retry performed by this agent. Independent review and exact resealing remain Root responsibilities.

Before SHA256: `b6ad103242a6ffdbdda647d60e1f2e22483ce445d2937f4fa6d35d796ce0f4e4`.
After SHA256: `8907ee38b3996d87936ab0c175205ca60411f6c9a6f4433b7686eb07a6ac41a7`.

## Root cause and exact repair

`env.holding` and its registered starting value are integral job-ms. Python `/ len(env.jobs)` produces float, including at zero holding. Accessing `.numerator` or `.denominator` on that float failed in `Journal.sample`, both during progress and final accounting. The repair imports standard-library `Fraction`, constructs `-Fraction(env.holding - start_holding, len(env.jobs))` once per registered attached world and serializes its exact numerator and denominator. This matches `JointEpisode.step`'s existing exact reward convention and does not advance the environment or change the objective.

Other float divisions in the same row intentionally report floating human-facing mean-flow summaries; they do not access rational attributes and remain unchanged.

## Original exception preservation

Previously any exception raised inside `journal.summary()` in `finally` displaced an earlier case exception and prevented result metadata entirely. The repair catches a summary failure, writes both original `detail` and an explicit `accounting_error`, marks `execution_status=UNKNOWN_ACCOUNTING_FAILURE`, and omits unobserved counters. If the case had passed, the accounting exception still propagates and makes the run fail. If the case was already failing, its pending original exception remains primary after this finally block. Existing fsynced registration records remain the CF attempt authority; no fabricated zero counters or completion claims are inserted.

This fallback assumes the run-owned journal and result file remain writable. A file-system error while persisting failure context can still replace a pending error; no general I/O fault-tolerance claim is made.

## Recovery boundaries

The old failed run must remain charged and its raw output untouched. A new retry ID for case01 and original unused case02–14 require exact current-source approval and resealed source/config hashes before execution. This source handoff does not authorize retry or readiness. No scientific revision was consumed: the change repairs measurement serialization without changing any candidate mechanism or physical model.
