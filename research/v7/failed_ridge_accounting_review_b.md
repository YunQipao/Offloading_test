# Failed ridge accounting review B

Decision: APPROVE the bounded administrative design, conditional on Director and independent A approval of the exact proposal bytes and fresh adoption-time gates. Current state remains HOLD; this review does not execute recovery or authorize dispatch.

## Raw evidence checked

Read the live and after-first9 budget/registry, failed receipt/registration/PID/permit, complete registration progress journal, dispatcher STOPPED record and actual `scripts/v7_learning_runner.py` implementation. Live budget equals first9 snapshot; live registry equals first9 snapshot (774 rows, exactly STARTED then FAILED for this ID). No model imports, physical targets, sealed inputs or reruns.

Receipt: FAILED, child PID289075, runner289074, exit -9, timed_out false, parent_error null, wait4 target CPU299.61409499999996 seconds, runner CPU0.23982458699999998 seconds, source550b9bf2473b151a56dadb3b0d33f5bc1bc3682a2e2248e0c384a01bf6e17256. The parent obtains wait4 before writing these fields: this is proof the original child was reaped, not merely an empty active-ID list. No live SSH was required to establish original-child termination. Adoption additionally refuses if named child, runner or dispatcher PID exists, including PID reuse; it never kills processes or inspects unrelated projects. CPU cap kill is consistent with the 300s cap; -9 alone does not prove the signal sender.

Journal: exactly4281 ADVANCE_REGISTER,4280 ADVANCE_COMPLETE, no FINAL. Completed counts environment4280/location200/upload_heads4280/upload_proposals20/no_action0. Attempt4281 has unknown completed action/physical increments. Missing result.json means no complete episode objective J; no retrospective J, full-matrix or successful evaluation claim.

## Conservative closure check

The runner already charges4281 attempted advances to aggregate359152 and learning_evaluation7180; completed aggregate359151 and all action counters remain observed-only. It retains719=5000−4281 as unresolved step capacity and two blockers, clears active IDs only after known wait4 CPU, charges the CPU once, preserves10s tail capacity, and holds execution after failure. Dispatcher is STOPPED after8 successes and1 failure, not9 successes.

Safe bounded treatment: add719 only to the conservative aggregate used by the existing reserve gate (359152→359871); explicitly label719 `conservative_unobserved_capacity_charged`. Charge4281+719=5000 total original maximum. Do not call719 actual steps, attempts or completions. Preserve subtype actual counters, completed counts, CPU, ordinary378, training starts11/configurations5, all reservations unrelated to this lease, source/config/physics/deadline/legacy gates. The unresolved4281st attempt remains a known scientific limitation. Archive both original blockers verbatim in a unique closed-controlled-limitation history with raw hashes and termination proof, retain the same history in budget, durably prepare retained charge, then set only this719 lease to0 and remove only these two active blockers. No uncertainty is discarded.

This permits clearing the administrative lease; it does not independently permit runs. Other frozen never-attempted IDs may be considered only through new exact source/config/independent review/resource/deadline gates, with hold explicitly released separately by Director. Failed RIDGE ID and equivalent silent replay remain forbidden. Scientific missingness remains; comparisons requiring RIDGE success remain incomplete. This is normal cap-failure accounting recovery, not a cap raise, method revision or permission to tune a failed row.

## Source-only proposal check

Proposal: `work/v7_learning_proposals/failure_accounting/reconcile_terminal_bound.py.txt`; sha256 `427e77b5b396974fa3c809511a64558d18084102ec4a2f8dc91ba11941198a85`. Parsed with ast only; never executed. No source/config/raw/live budget mutation performed. It requires Linux exact server root, exact proposal-hash Director+A approvals, nonblocking existing COST_RUNNER lock, exact budget/registry/raw/config/dispatch/legacy hashes, full source manifest550b, predeadline, reserve150, held/no approvals/idle state and only the two known blockers. Unique exclusive/fsynced history includes original budget, proposed budget, original blockers, raw hashes and wait4 proof. Budget replacement is atomic/fsynced after PREPARED evidence. COMMITTED marker follows; interrupted transactions remain held and cannot auto-reapply because expected budget hash changes. No claim of OS-enforced immutability: read-only files plus unique exclusive writes and retained hashes provide procedural append-only evidence; owner can still chmod, as AGENTS records.

No automatic replay or crash cleanup. If history preparation or post-replace marker write fails, retain all files and hold, inspect before any new adoption. Every expected-hash drift or PID presence returns HOLD. Administration/tool/provider CPU for this review is unmetered, never claimed zero; existing run CPU must not be recharged.

## Evidence seals

```json
{
  "TRAINING_BUDGET_V7.json": "f4c89ed8d9d9ccb2af3180912bd6e1bb31e87cf9a177e86d4f19bf89b99d384a",
  "experiments/v7/REGISTRY.jsonl": "3b29a2207a0e10c63aa196add4ef2547f9040c401ae9ba9bba03789a1360ea92",
  "logs/v7/budget_after_matrix_first9.json": "f4c89ed8d9d9ccb2af3180912bd6e1bb31e87cf9a177e86d4f19bf89b99d384a",
  "logs/v7/registry_after_matrix_first9.jsonl": "3b29a2207a0e10c63aa196add4ef2547f9040c401ae9ba9bba03789a1360ea92",
  "logs/v7/matrix66_dispatch_state.json": "eb1ed7979232a0a3271a7f88fce136a2b98d514dc830dce82f1759ac52f05998",
  "configs/v7/V7_DEV_B_RIDGE_MN06_FIXED.json": "971b9af91ad87148b90f4a9508b53e010cf9bf6cbbdd3ff4eb547bba85ce1159",
  "results/v7/raw/V7_DEV_B_RIDGE_MN06_FIXED/pid.json": "335b9fc8f42231beffde093cb8c17d9b0ece8ddd8d9cba7247f9afe5ab394871",
  "results/v7/raw/V7_DEV_B_RIDGE_MN06_FIXED/receipt.json": "1ae1a4e234332cd1c8f89fc07bde162a5fadf35db8be6eef85dfa33913cbfa2b",
  "results/v7/raw/V7_DEV_B_RIDGE_MN06_FIXED/registration.json": "1f93d0151792fefb1cecb6720508c3282dcb06d0246377e82b08bcf5bbf71ebb",
  "results/v7/raw/V7_DEV_B_RIDGE_MN06_FIXED/runner_permit.json": "66819168976e9e7d805f278f3c77e9fe9fdb4f8a4662083db1d975dca54964fe",
  "results/v7/raw/V7_DEV_B_RIDGE_MN06_FIXED/target/physical_config_recipe.json": "3eab675e5ddbc848b0a60f3a337dea9ad93989935379c244ae59b867139d44dd",
  "results/v7/raw/V7_DEV_B_RIDGE_MN06_FIXED/target/registration_progress.jsonl": "273fa823eb6b89fe407d74889a00eb3228fc4e06b6b91817e519a009aa0777ac",
  "results/v7/raw/V7_DEV_B_RIDGE_MN06_FIXED/target/spec.json": "0b2f71ee5921e1467624821bc2be0115887ee5c04fd80dcc40c1fde4b136bf86",
  "results/v7/raw/V7_DEV_B_RIDGE_MN06_FIXED/target.log": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "EXPERIMENT_REGISTRY.jsonl": "6a2af11faf25290c71647b60115177731614dc71211fe7a71090a21484abd3a5",
  "TRAINING_BUDGET.json": "359c71aeb59cef9fe3e0b21e261584f52b403299688226a045ec8de171686f61",
  "experiments/v6/REGISTRY.jsonl": "33501b57365e937d3dcb5ec5787af4a98c99418186d99f2896c419f2d04386b0"
}
```
