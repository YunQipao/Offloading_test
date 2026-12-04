# V5 independent correctness runtime review B

PRIVATE. **PASS limited to the two executed frozen scripted C1/C2 paths.** Their raw records support the expected39/31job-ms holding totals and all28 nested assertions. No method/hypothesis effectiveness result, E1/E2 gate, Linux-fidelity certificate, broad simulator approval or further execution authorization follows.

## Independence and evidence order

Read immutable raw config/result/final_record/source-manifest evidence for `20261204T085924-ea2c7c86` and `20261204T085950-f5083ae8` first, before any Director runtime analysis or other reviewer analysis. Used the previously independently reviewed frozen source contract and identities. Verified each raw_hashes entry against actual local bytes, recomputed source/config canonical identities, inspected slot/event records, and compared final records to the latest matching registry rows. No target was executed/imported/compiled/rerun; no model/solver/probe, server/package action, source edit, sealed payload access or subagent occurred. Only raw reads, JSON arithmetic, hashing and this assigned report write occurred. Read/tool/editor/provider CPU is unmetered, not zero. No baseline contract or peer runtime report was read.

## Runtime results and assertion audit

|Field|C1|C2|
|---|---|---|
|Run ID|20261204T085924-ea2c7c86|20261204T085950-f5083ae8|
|Recorded status / exit|SUCCEEDED /0|SUCCEEDED /0|
|Required / completed jobs|2/2|3/3|
|Evidence objects / true assertions|1/14|1/14|
|Usable times by job ID,ms|14,25|13,14,4|
|CPU completion times,ms|11,22|10,10,4|
|Edge readiness,ms|6,7|6,8; local null|
|Sum of all per-job flows,job-ms|39|31|
|Mean flow,ms|19.5|31/3, serialized10.333333333333334|
|Simulation termination,ms|25|14|

Both records have failure=null and passed_execution=true. Independent aggregation of every required per-job flow agrees with the reported holding totals; no job was omitted, censored or assigned a fabricated completion. All per-job final owners are device_result. The rational31/3 mean's decimal JSON representation is expected output conversion, not an altered denominator.

C1 trace confirms descriptors received1, commands2, command ACKs3, uploads complete4/5, edge inputs6/7. CPU-slot sums give edge9ms=application7+report2. Completed periods0/1 consume3ms each; the partial period2 also consumes3ms by termination. Local telemetry adds6ms CPU, so whole-system CPU service is15ms, distinct from the edge9ms assertion. Generation10 edge report snapshots23, with usage9 and four ID occurrences (two starts+two completions), hence160B=128+8*4. Other reports encode128B. The snapshot's own-throttle count/duration2/9 correctly differs from final3/11: generation20 telemetry becomes runnable but cap-blocked during23–25 after that snapshot. This is delayed reporting, not a counter reset or inconsistency.

C2 trace confirms local command readiness2 and local CPU2–4, with usable4 and no edge-ready timestamp. Both edge app CPU slots are9–10, giving completion10. Each edge consumes1ms initial report+1ms application=2ms total, within Q5. Every recorded host0 slot consumes0 and retains bucket4: edge1 at6,7,8 and edge2 at7,8; edge2 has no app record yet at7. Both final own-throttle counters/durations are0. Whole-system CPU service is9ms=application4+five reports5. Reverse slots10–11 and11–12 each consume the full1ms capacity for distinct1000B results; downlink slots12–13 and13–14 likewise yield13/14. The local job remains usable4.

The reported grant-ACK ordering, cap/host accounting, report encoding, holding identity and sole-entry assertions are consistent with the independently inspected events/aggregates. Every recorded network resource slot has airtime in[0,1]ms. These checks supplement the source's per-boundary assertions; flags such as observation_allowlist are source-supported declarations, not runtime tests of every possible latent state.

## Mandatory C2 hand-table erratum

The pre-launch independent acceptance of edge readiness6/8 is borne out by the raw trace. Local usability4 creates the mandatory32B delivery ACK, delivered5. Uplink slot[4,5) uses1ms total:32B control plus968B payload; slot[5,6) uses0.032ms for the remaining32B. Job1 upload completes6 and its complete edge input arrives8. Three positive payload slots create96B progress feedback, compared with64B in C1. Both edge hosts still stall until9, so CPU10/results13,14/local4 and holding31 remain unchanged. Preserve the original prose6/7 as an explicitly corrected hand deduction; no model amendment, favorable retiming or dropped ACK occurred.

## Byte and serialization conservation

At1000B/ms, observed aggregate airtimes independently reconcile with the serialized byte paths:

|Resource|C1 serialized bytes / airtime ms|C2 serialized bytes / airtime ms|
|---|---|---|
|Uplink|3120 /3.12|2928 /2.928|
|Forward fabric|2000 /2|2000 /2|
|Reverse fabric|2288 /2.288|2256 /2.256|
|Downlink|2192 /2.192|2288 /2.288|

For C1 uplink3120=descriptor256+local reports768+command ACK64+serialized delivery ACK32+payload2000. For C2 uplink2928=descriptor384+local reports384+command ACK96+serialized delivery ACK64+payload2000. Reverse fabric is2000 result bytes plus edge report288/256. Downlink is2000 result bytes plus commands128/192 plus progress64/96. The per-kind result total4000 counts2000 bytes on each of two paid links, not duplicated jobs. Total report bytes1056/640 agree with actual snapshots and their local/edge paths.

Each run creates one final32B delivery ACK at its termination boundary that has not serialized: created/serialized delivery ACK totals64/32 for C1 and96/64 for C2. This is consistent with the prospective stop rule after all usable results; post-termination ACK service is not required to drain and is not erased from created bytes. No input/result transfer is omitted from the usable-result paths.

## Source/config identity and raw byte integrity

All23 declared raw_hashes entries per run passed independent SHA256 verification, including all18 source files, config, result, manifest and empty stdout/stderr. Every source manifest value also matches its source/ key in the verified raw hash map. Both canonical full source manifests equal the approved `3d3efbcad9a7e415f29148e7400b13b6da56b96ffdfbbedb4206ebd0d9d51a7c`. Frozen kernel/entry/runner hashes remain respectively `1ab897f66edf90bb65860f2de17f3c6f434583a9fd845a527d13c9adcb39ff79`, `0f73c03f180a7d8cfecfd3cde9ced445b5678dfe859108d2522b4144444d3664`, and `322d68d74c4667ba160d70d0776fd99860e74c5ba8a45269b9b781e24dd794d0`. This review relies on immutable snapshots, not the now-extending live source tree.

|Identity|C1 SHA256|C2 SHA256|
|---|---|---|
|Canonical config excluding label|1b58120cec96706ec923cd9305c1f72e7924e142e4e2c153f21a5dff9e87a1da|5188b7f0f6d0aa8fc2af1569f98d8a30479c82cd018805fd3d63fa4f1f78343e|
|Launched config bytes|1e7403ab77c8c8b6ca4138cf492c901b7356b37dc521a5c13647f2c058ebc287|deaa205209c6c86acfc6cfa401d7afbeae88062e3c22e33d51ad8bb05ab7fc09|
|Result bytes|24ec1cc0c6cb38a5361fe2f6353c1fb635f00389b0467c2bbf2e0d1d36f158ed|88a9f874996881b03291e88674859c8957243ccec518971aea52fc8145be67af|
|Final record bytes|af435ad48fb6a4e48a5d30971de31f62aa03357af4553494b1b89c364bce039d|48744d8fb608a7553c1a4e89e177a62d613612e1a812e008e5292e7fda9b555a|

Config canonical identities match the reviewed proposals despite snapshot pretty-print whitespace changing byte hashes. Entry execution_contract config hashes match actual snapshot config bytes. Both carry model hash `3e5857aebb934ae67fe9aab3eebabc2a5fabb431ad840b81a2b67f5b13ecdc9e`, the exact registered seeds5514928345821699786/1297934912687296509, and data_version:none. root_source_hashes_unchanged=true is recorded at each run end. Both latest registry records equal their complete final_record JSON objects; raw final records are not self-hashed in raw_hashes, so their independent hashes above and registry equality supply the corresponding checks.

## Physical-call counts, resource records and cumulative charges

Each run records one physical call, one evidence subevaluation and one charged unit. Top-level and nested physical counts agree; each call list has one SCRIPTED_HAND_TRACE/correctness row with the exact config seed. Environment resets, branch replays, internal planning transitions, fits and training episodes are0. No extra physical scenario is implied by the14 assertions. Source inspection established the sole actual evaluator call; raw counters corroborate that instrumentation rather than proving hostile-code absence independently.

|Measured/resource field|C1|C2|
|---|---|---|
|wait4 child CPU,s|0.101642|0.093637|
|Recorded wall,s|0.1825707844|0.1611462794|
|Peak RSS,bytes|22974464|23064576|
|Raw disk bytes before final record/shared registry|281257|271872|
|PID/process group|180040/180040|180393/180393|
|Limits|1CPU,1GiB,600CPU/600wall seconds,GPU0|same|

Total measured CPU is0.195279s; summed recorded wall is0.3437170638s. Calls are sequential and finish at08:59:25.235593Z and08:59:51.214948Z on2026-12-04, before the original2026-12-06T13:07:16Z deadline. Fresh Linux preflight timestamps precede each launch, report nonempty available affinity and ample memory/disk headroom; the reviewed runner applies one-CPU affinity/rlimits and wait4 accounting. Raw records contain the enforcement path/limits, not a separate post-launch child-affinity attestation. Both logs are empty and return codes0. Structural applied decision latency remains the preregistered0ms; nonzero wall timing and outer CPU are retained. Per-decision CPU fields contain zeros and coarse nonzero samples; zeros must not be called free computation or substituted for outer measured CPU.

The two new charged units advance inherited151 to153/200, leaving47 with>=16 still reserved. No budget reset, hidden replay charge, fit or performance-policy evaluation is present in these two records. This report does not edit or globally recalculate STATE; Director owns cumulative records.

## Six-field decision and next source gate

1. **Covered claim:** the exact reviewed C1/C2 snapshot paths executed successfully and their two immutable raw traces match prospective endpoints, control costs, CPU/report accounting and one-unit-per-call contract.
2. **Remaining space:** two deterministic tiny structural fixtures do not certify arbitrary initial phases, variable stochastic generators, zero-rate cases, buffer saturation, all causal observations, censored/incomplete branches, practical decision delays, exact reference or representative20-user/3-edge behavior.
3. **Technical/model defect:** no blocking mismatch found in these raw cases. C2 readiness6/8 is the accepted correction. Snapshot-vs-final throttle differences, pending final ACKs and decimal31/3 output are explained by the frozen contract.
4. **Resolving evidence:** all28 assertions plus independently inspected job/event/slot arithmetic, report/byte totals, raw byte hashes, exact canonical identities, one-call contracts and matching registry final rows.
5. **Cheapest further validation:** preserve these raws unchanged. Any new generator/baseline source requires a new frozen full manifest and exact config/call-count/resource gate with independent review before execution. Review public law sampling by physical-time/stable ID, operational baseline/action/tie closure, observation/practical latency, finite history/buffers, and any claimed exact terminal certificate. Do not extend this PASS to live source currently being authored or reuse its old manifest approval.
6. **Current-stage decision:** **PASS ONLY C1/C2 EXECUTED PATHS; further target gates CLOSED.** No science hypothesis has been tested by these fixtures, and no automatic E1/E2, learning, confirmation, scale, submission or publication authorization follows.
