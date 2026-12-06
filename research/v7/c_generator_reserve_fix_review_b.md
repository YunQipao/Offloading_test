# Independent B static C generator reservation correction review

**PASS for this narrow administrative source delta only.** The generator remains UNRUN by this reviewer. This is not target/physics permission, a new source epoch, C adoption, an actual audit disposition or a reserve release.

## Exact delta

Independently hashed preserved `work/v7_learning_proposals/c_finite_packets/history_before_cpu_reserved_idle_fix/generate_c_finite_packets.py.txt`: `0b67cdb3b0a73a57d70f1df8a935725fa268a1ef5fd517e2ce66080a2467baa1`. Current research generator hashes `b1297ff8e58afcad6c5919701f90d3f26cab104eb212781665b04426746e34f0` and is byte-identical to the current work generator. Read the complete byte-level text diff: only the CPU-reservation idle/affordability block changes. Removed the false requirement that existing cpu_reserved_seconds be zero. Added a required actual field of exact int/float type, finite and nonnegative (bool/NaN/infinity/negative reject), and includes that full value in measured+reserved_cpu+count*360 affordability against CPU limit minus protected reserve.

No other input/schema/credit-wire/missing-fixture/source/model/seed/operation/count/packet-output field changed. Existing no-active/no-blocker/no-unsettled-interaction/deadline/protected-reserve guards remain. No ledger clear, reservation subtraction, automatic release or fabricated CPU measurement is added. Historical generator/failure evidence remains preserved.

## Ledger and archive semantics

Inspected current runner settlement source: successful measured settlement explicitly retains10seconds per-run unmeasured tail reservation; unknown target CPU retains capacity and creates a blocker. Therefore nonzero reserved CPU alone does not mean active work. The retained no-blocking guard still excludes unresolved blocking records, while charging all surviving reserved capacity is the conservative correct affordability rule.

Read-only local budget snapshot has active_run_ids empty, no blocking_records, zero learning/CF interaction reservations and4587.0reserved CPU seconds, including the recorded831capacity item. The correction preserves these reservations and the180ordinary/43200CPU/750000step confirmation reserve. Snapshot amounts are not a future launch seal or a reconciliation of each historical reservation's provenance; Root remains authoritative. No source archive member or core/source manifest logic changes, so prior exact MF550b/archive verification contracts remain applicable. Archive evidence is neither rewritten nor reclassified by this delta.

Read `logs/v7/c_generator_cpu_reserve_guard_failure.json`: it preserves the prior administrative failure and explicitly records admin CPU UNMETERED_NOT_ZERO. This review did not invoke the generator or independently reconstruct that earlier process's filesystem event history. The source diff shows the failure guard precedes packet-directory creation. No actual C target or empirical coverage outcome is inferred from metadata-generation readiness.

## Limits and administration

The corrected source AST-parses; no generator function, project module, fixture/test, NN/model, target, fit, replay or physics was executed, and no sealed/reserved payload was read. This report is my sole write. Root may proceed with the separately authorized source-only packet metadata generation after binding this exact generator hash and actual mutable input/source/budget snapshot. Subsequent target activation retains all existing exact review/permit/resource/accounting gates; helper scientific_INCONCLUSIVE and wire ambiguity/missing-fixture scope are unchanged.

Hash/diff/AST plus local-budget-reading segment measured0.002262partial own-processCPU seconds, peakRSS13680640macOS bytes. Other reading/writing/startup/tool/provider costs remain unmetered, not zero. This is administrative evidence, not target consumption or a runtime-test PASS.
