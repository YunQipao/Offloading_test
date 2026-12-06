# V7 Public Action API independent static review

Native reviewer v7_oracle, 2026-12-06. Read first simulator/v7_public_api.py and tests/v7_public_cases.json, then crosschecked unchanged v5_kernel.py _boundary/_deliver/observation/_prepare/_commit. No execution, compilation, model import or raw modification. This review does not grant MODEL/BENCHMARK/LEARNING-READY.

## Verdict

**REVISE integration; data-only fixture execution may be scoped separately, never claimed actual environment equivalence.** No source of future physical state is imported, and existing masks use delivered data. However two real kernel fields are omitted, and current nine fixtures cannot detect the resulting integration failure. Repair and freeze exact version before any declaration of a working M1 interface.

### Definite integration defect

`FIELDS['gateway_job_status']` lacks `command_serialized_ms` and `forward_serialized_ms`. In inherited `v5_kernel._boundary`, downlink command serialization writes `gateway_status[job]['command_serialized_ms']`; forward input serialization writes `forward_serialized_ms`. `observation()` forwards those positive gateway-owned fields. New `_record` rejects both as unknown, so the module will fail on ordinary genuine observations after command serialization, not merely a hypothetical malformed case.

Fix: allow both fields and include them in <=now timestamp checks; add direct kernel-shaped snapshot fixture containing these actual fields, plus future timestamp rejection. This is an API correctness fix, not a scientific mechanism revision. Nine original static fixtures omit both fields; passing them does NOT close this issue.

### Reservation validation incomplete

Incoming `reservations` are only field-allowlisted; no validation of unique job IDs, descriptor/command consistency, positive edge destination range, nonnegative numeric gateway_input/edge_input, or associated job/byte bounds. `validate_action` sums these values directly. Negative reservations can manufacture free capacity; inconsistent destinations may be ignored by edge accumulation. Actual unchanged kernel currently creates valid reservations, so this is malformed-input safety/contract incompleteness, not proof existing simulation oversubscribes. Add validation or explicitly trust a separately verified kernel-only producer and retain this as CONTROLLED_LIMITATION. Need at least one two-job full-batch capacity conflict test (individually fit, combined exceed), plus valid split-across-edge/global gateway cap tests before calling full-batch capacity verified.

### Clock and schema limits

Progress service_end<=received<=now and report snapshot<=received<=now are checked. Other command order (issued<=device_receipt<=ACK) and generation<=snapshot are not checked. Genuine kernel conforms, but malformed inputs can pass. `_record` allows missing fields; missing required keys may throw KeyError rather than PublicContractError. Fixture runner must not count arbitrary exceptions as expected rejection unless specified. Descriptor input/work currently allow zero though actual producers require positive workload; output size validation is missing. These are contract hardening gaps, not hidden-state access.

## Correct design elements

- JSON roundtrip detaches kernel aliasing; positive allowlists forward only declared law fields, not sampled paths/phase/true work. Recursive forbidden-key test rejects top/nested named secrets. Unknown law keys are stripped, not forwarded.
- Command ACK must have arrived before upload becomes publicly eligible. New binding cannot immediately upload in same action, correctly respecting paid command transport.
- Delivered full progress or positive gateway completion closes public upload; stale incomplete progress still permits a possibly physically exhausted choice. This is correctly conservative and does not consult hidden truth. Paid late feasibility remains required.
- Pause returns None and preserves public progress. Actual byte preservation is a physical property, not proven by this pure-data fixture.
- Upload accepts only mask IDs and int types; new binding destination range is checked. Assignment order follows release/id; duplicate binds rejected. Same-snapshot virtual capacity accumulation is implemented, pending validation noted above.
- Subset binding permits deferral. This is a legitimate policy choice only if every M1 baseline/reference gets same capability and any M0 comparison declares the action change. Do not silently require full-batch from one comparator while allowing candidate deferral.

## Limited test scope / accounting

Original9 cases can be run by a separately reviewed pure-data audit entry point at 9 independently registered ordinary units, no training/CF/physics, provided source/config exact hashes and expected errors are enforced. They check pause/resume public representation, delayed ACK, stale/full progress, two secret-key locations, future progress and simple binding. They do not test a kernel episode, real pause/resume bytes, full-batch buffer conflict, snapshot clone or actual resource use. Do not label them scientific benefit experiments. Added independent cases count separately; batching must not hide calls.

No automatic permission to execute from this report: Director releases exact code/config under reviewed resource/accounting runner, or retains fixtures unexecuted. Existing V6 unchanged regression need not rerun for this pure module. Any later integration into physical controller requires affected boundary and equivalence checks.
