# V7 corrected Public API / fixture independent static review

2026-12-06. Reviewer: v7_literature, reassigned to inspect the System Modeling Agent's corrected API/fixture work. Independence scope: I authored scripts/v7_public_audit.py, so I DO NOT approve that driver or its runner. Root/independent Reviewer B must approve the executable harness separately. I did not author or edit the API/fixtures being reviewed here.

Actual read order: simulator/v7_public_api.py and tests/v7_public_cases.json first; unchanged simulator/v5_kernel.py _boundary, _deliver, observation and invariant sections next; then author's public_api_handoff and earlier Oracle review. No compilation, execution, import, physical simulation, hidden condition read, or experiment result inspection. Statements below are static reasoning, not test passes.

Reviewed SHA256:
- simulator/v7_public_api.py: 575c98703135b5da8633fc24b89e34a8bce9d9a5cd011feab3ec4a61a694bf79
- tests/v7_public_cases.json: 17d8cf4978767cbcf14f1614c0394de00f825396b8b1077d5721634c737925f1
- scripts/v7_public_audit.py: 3702701a0ac5a1101e942d41fe223184961d7ae3feafc5a6f0dbfd0a31e92f83 (recorded only, NOT self-approved).

## Scoped decision

**ALLOW scoped evidence collection: 22 independently registered pure-interface fixture invocations, conditional on Root/Reviewer B approval of the driver and resource/accounting wrapper, exact hashes/configs and fresh resource checks.** Each case is one ordinary unit, including failure; one process per case, <=10 CPU seconds/30 wall seconds/1GiB, no physics/training/CF. Do not bypass existing holds or runner gates. This does NOT grant MODEL-READY, BENCHMARK-READY, LEARNING-READY, scientific method admission, or physical M1 correctness.

## Repaired defects checked against primary producer

1. v5_kernel._boundary at the serialization completion boundary writes forward_serialized_ms for input forwarding, and command_serialized_ms for downlink command. observation forwards deep-copied gateway_status. These are actual gateway-owned producer fields, not invented private quantities. Corrected API explicitly allowlists both and rejects timestamps beyond controller now. gatewayhistory includes command5/upload65/forward70 with now100; futurecommandserialized and futureforwardserialized independently perturb101. This addresses the old definite schema incompatibility without accepting arbitrary keys.
2. Incoming reservations now require all four keys, unique integer job, delivered descriptor and command, destination1..edges matching existing binding, finite nonnegative bytes <=input demand, and aggregate gateway/per-edge capacity. Negative/duplicate/zero/out-of-range/mismatched/overflow/unknown-job fixtures each target a specific check. No undefined reservation is used to manufacture capacity. Kernel itself currently produces valid reservations, so this is boundary-hardening evidence, not proof old simulator oversubscribed.
3. validate_action accumulates two new bindings sequentially. Two600-byte tasks cannot both fit one1000-byte edge although gateway2000 fits; split destinations cannot fit a1000-byte gateway; the same split fits gateway2000 and separate1000-byte edge buffers. These three manually readable expectations test cross-job/global-versus-per-edge constraints, not just helper equality.
4. Required record keys are now enumerated; descriptor positive input/work and nonnegative output are checked; command issued<=device_receipt<=ACK ordering and progress/report temporal order are checked. These reduce the documented malformed-snapshot gaps. The 22 fixtures do not exhaust these checks; no comprehensive schema certificate is claimed.

## Hidden information / masks / fixture compatibility

API imports only json/math; no Kernel, RNG, evaluator, V6 env or resource-truth accessor. Named forbidden keys are recursively rejected; law data is positively projected. Eligibility uses delivered command ACK, observed progress and gateway completion; stale incomplete progress remains publicly eligible. This is appropriate conservative evidence, not knowledge that physical work remains. None pauses the public upload decision without erasing stored observed bytes. Actual transmitted-byte preservation and paid late feasibility still need physical integration evidence.

All22 fixtures now use supported expected-field names: view_error, action_error, accepted, upload_choices, location_job_order, reason/reason_job_id and retained_public_uploaded_bytes. The unprovable physical_truth_not_consulted marker is removed. Shallow top-level patch semantics match the supplied fixture structure. No fixture needs unknown expected fields to be silently ignored. This compatibility observation is not approval of my driver implementation.

Location binding deferral/subsets and idle/upload control are exposed; all future M1 baselines/references must receive identical actions. Upload is not immediately admitted for a freshly bound task before actual delivered ACK. Public destination range is not a full multidimensional joint legality mask; final sequential validator enforces shared capacity. Learning code must preserve that dependency rather than treating heads as independently feasible.

## Remaining controlled limits / blockers

- No integrated physical controller invocation or actual snapshot->view->action->kernel equivalence was run. JSON projection and pure-data static validation do not prove transport or physics.
- The gatewayhistory fixture contains positive upload completion alongside serialization fields: it checks compatibility and upload mask suppression, but does not directly assert every retained gateway field. Source assignment establishes static retention only. A future dedicated literal view-field assertion could test this without claiming existing execution did so.
- Not every malformed top-level/missing-key/type/report/queue/law value is translated into PublicContractError. For example absent required top-level time/public_model can raise KeyError, and permitted law/report values are not all typed. Such unexpected exceptions must fail a fixture, not count as the requested negative rejection. Only trusted reviewed producer contracts are in scope.
- A positive allowlist cannot prove that a producer has not encoded a private value under an allowed field. Public parameter provenance still needs model review.
- Report statistics are snapshots, not exact live service credit. Private quota phase/balance cannot be inferred as truth merely from old usage/throttling values.
- clone_status remains OPEN_BLOCKER_NOT_IMPLEMENTED. No counterfactual data or exact causal oracle approval.

No API/fixture change requested for this limited test release. If execution reveals a specific new failure, preserve it and reopen that issue with evidence. Passing these22 cases must not trigger unrelated reruns or formal training.
