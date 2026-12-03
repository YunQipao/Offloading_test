# Fresh Independent Reviewer B — A online model / startup gate

## Frozen evidence and scope

Read-only source/raw/config review. Only this report was written. No target imports, compilation, environment execution, tests, experiments, server access or subagents. C01 was not rerun. Role permissions are not OS sandbox isolation.

Read project AGENTS.md, then all twelve A configs/results in raw/20261203T144833*–20261203T144837* and actual archived prototype, before reading the new proposal. Archived source SHA256 `3f103e477ca4bab6fa72f84f3083ed3f330dec1a9be4b13421bf2e384adad2dc`. Raw each reports one physical evaluation. D1 exact (0 misses, sum C17), greedy/calendar (1,19), scalar (1,22); D2 exact/calendar (0,18), greedy (0,19), scalar (0,20); N0 all (0,7). Actual archived code is known-batch/zero-control-cost, so those observations establish no delayed-information benefit.

Final reviewed E2 source SHA256 **49306ff48939194ba6680f20521a5d9e039f5da0f27f0e5d330f7fee12b1abbb**. Manifest SHA256 **3dd007fd51d3f7db9b8ce71424156839c38e740c9d398005b2fdb58a4088b5b5**. Proposal SHA256 d2538877edb721182810225aa9a1323e00e7f76d250b2a141215d2e713f61dd8. Independently recomputed all 32 wrapper hashes against manifest: no mismatch. Source/spec/config authoring was ongoing when initially inspected; the provisional absent-code HOLD is superseded by this exact-source review. Spec's both-local arithmetic typo was reported; best local1-first sum is1.2502, not1.3752, and remains inferior to the stated winners. This correction does not affect approved source/config bytes. Final corrected spec SHA256 **b2cbe6d09354494887966b07694f880189ed937ee45ce9baa1fb8153409bcc72**, independently rehashed and read.

**Unit contract: 32 maximum = 8 E1 correctness + 24 E2 actual trajectories.** Scientific runs contain6 episodes×4 policies×30 tasks=720 policy-task completions; D/N pairing leaves4 underlying seeds and120 distinct underlying task draws. E1 fixtures contain14 task completions (2+2+3+1+2+2+1+1). No secondary physical reference execution is included. Failures/caps/timeouts remain charged; no silent retry. Global resource accounting is Director's separate gate.

## 1. Covered claim

Gate1 **GO-EXPLORE for bounded synthetic E2 startup**, not Gate2 efficacy, originality or deployment. The test compares G one-step, P point-calendar two-step, S mature scenario MPC, and I finite-scenario worst-objective MPC with positive overhead and sender partial observation. S/I are neither full causal optima nor rigorous continuous uncertainty bounds. The8 micro fixtures remain E1; ms/physical units alone do not elevate them.

## 2. Remaining space

The finite question is whether compressing delayed public history to a point calendar loses useful action information relative to the same two-step scenario mechanism. I is an adaptation of robust MPC, S the essential mature-method challenge. P now uses conditional expected isolated serialization hitting time at a plug-in start, conditioned on the last public rate and elapsed Markov ticks; it does not claim to be the exact joint expected calendar. This matches the intended stronger point baseline and was clarified before any score. Positive-feedback-only state reconstruction is explicitly permitted by the proposal and openly ignores silence.

Six episodes/four seeds support only a bounded falsification. N changes feedback delta while preserving task/rate/CPU/propagation streams, not independent replication. H changes CPU error and feedback delay jointly; no isolated causal effect claim. Synthetic task/load/network assumptions and fixed CPU slices are not deployment measurements. A standard S success cannot certify an original I algorithm.

## 3. Technical/model review and remaining limitations

**Public boundary:** `decide` is module-level and receives JSON-detached whitelisted public fields. No Engine object, seed, RNG, future task/rate arrays, true CPU or receiver state is passed/captured by policy helpers. Physical logs contain private values only for later auditing. Link history stops at current absolute rate tick; precomputed future transmission rate states remain private. Task generation attaches CPU error/propagation per taskID; six hashed streams separate arrival/input/estimate/error/rate/propagation. Absolute-time rate draw order is stable across policies and D/N pairs.

**Positive observations / no duplicate CPU:** reconstruction pins observed ready/start/finish timestamps; known-start work is advanced from its original start, not restarted now. Predicted completion before clock leaves zero residual despite pending finish feedback. New local ready/remote arrival is compared with historical finish; jobs are bound once and never inserted twice. A concern about endpoint conflicts is resolved for this narrowly frozen model by two source-supported invariants: minimum serialization60128×8/6e6>.080s exceeds30ms propagation spread, preserving send/ready order; FIFO downlink plus identical per-episode propagation means observed successor start implies predecessor finish was already received, while observed own finish implies own ready/start were received. Thus positively anchored starts cannot conflict with an unanchored FCFS predecessor endpoint. Validator preserves60–120KB,2–6Mbps,10–40ms propagation and fixed delta; all fixtures satisfy it. This proof does not extend to arbitrary small packets, variable feedback propagation or reordering. Inconsistency fails closed, never repairs from truth.

**Actions / objective:** P/S/I enumerate first action then a genuine second shared binding/wait action. A remote second action is legal only if every scene's link is idle at its forecast clock. Remaining IDs are identical across scenes; same common EDF tail chooses one route by average cost, never independently per scene. Only first action executes, followed by real public replanning. Forecast decision clocks approximate next heartbeat/upload completion and omit unknown feedback/release; this is disclosed finite MPC, not an exact causal tree. Common first3 EDF truncation, objective, action tie, CPU FCFS and overhead apply to every method; G is explicitly one-step. Late binding changes no previously committed route, makes no duplicate, query, cancel or CPU-priority action.

**Cost / physical accounting:** uplink header128B shares the finite uplink; each remote ready/start/finish pays256B on FIFO4Mbps downlink plus delta, including same-time ready/start separately. Every binding pays.1ms delay. Local feedback has no remote packet and no extra callback. Physical events drain before CPU dispatch/sender action; hidden ready/finish does not directly trigger sender. All30 tasks finish, deadline equality has1e-10 tolerance, no dropping. Final drain requires all generated feedback received. Host plannerCPU/wall separately logged. Completion means CPU finish, excludes result-return payload latency.

**Runtime / execution:** stdlib single process; no subprocess/network/GPU. Per-decision complete schedule scores≤400, enforced cap2000; separate finite tail primitive route calculations≤36000. Conditional-mean recursion and caches are finite public-only calculations. One Engine.run only; physical counter refuses a repeated run. Catchable errors preserve exclusive-new fsynced result; external runner must account SIGKILL/timeouts. Wrappers remain `single_process_reviewed:false`; exact immutable whitelist/resource enforcement must be separately established, not bypassed by this report.

**Repairs independently checked:** identified fixture initialization KeyError (random generation accessed missing arrival_rate before replacement); engineer changed explicit-fixture branch before stochastic generation. Verified source fix directly. Identified fixed4Mbps baseline mismatch; engineer supplied public-history conditional hitting-time integration. Formula P(same after k ticks)=.5+.5*.8^k and .9/.1 boundary recursion is correct for the stated point-start quantity. Reviewer did not edit the reviewed method.

## 4. Resolving evidence

Static Gate1 model blockers are resolved at the exact source/config hashes above. Dynamic correctness remains unobserved. Director must independently check8 fixtures, including cross-file C1/C2 public observation+action hash equality and C7/C8 equal objective/physical trace (exclude policy name and host time). A single-file first-action assertion is insufficient for these relational claims. C5/C6 selected two-step scenario objective vectors are actually checked; no reference simulator is called.

Independently hand-checked C3 FCFS completions(.330356,.530356,.1003), C4 feedback receipt ready.170868/start.171380/finish.270868, and C5/C6 first localID1 then remoteID0: P sum.930456; I scene sums[1.035712,1.065712,.875370666667,.905370666667]. Opposite local-heavy first gives point.955456/worst1.090712; best bothlocal1.2502 is worse. Remote-heavy-first ties the chosen schedule's objective but loses local-first action tie. C1/C2 at.14 have true ready.130356/.160356 yet identical public sent-history/no-message prefix; C7/C8 deterministic local finish.1251. These are arithmetic checks, not executed results.

## 5. Cheapest validation and science contract

After independent resource/preflight/lock/manifest gate, run E1 C1–C8 only; stop/retain charge on failure. If all8 pass including relational checks, Director may release D8, then H8, then N8 at unchanged hashes. No automatic method fitting after D, no new seeds/sweep/retry, no hidden reference physical evaluations. Any source/config mutation invalidates this exact-byte approval and needs independent delta review.

Preregistered interpretation stays bounded: S explaining gains defeats an original-I claim; I beating only G fails the strong-baseline requirement; P matching S/I narrows the need for uncertain state. Failure, cap, unfinished episode or invariant violation triggers engineering REVISE/INCONCLUSIVE rather than scientific NO-GO. Host30CPU/45wall limits can still interrupt a scientifically valid but costly planner. Director retains cumulative ledger/resource authority.

## 6. Current-stage decision

**GO-EXPLORE — exact-byte Gate1 model/config startup approval for the32-unit staged contract above, subject to separate Director resource/runner gates and successful8-unit E1 correctness before24 E2 scores.** This is no OS authorization or launch performed by the reviewer. **Gate2 PENDING RAW / INCONCLUSIVE**; no performance, deployment or new-method approval.

## Frozen wrapper identities

- configs/A_E2_D1-G.json | cf15a81526c65620492a61f17b9a56e7d276a0cea3ac033d1619c7554ab27232 | 1 unit
- configs/A_E2_D1-P.json | 30afa101b1df8bb0e8f6b6dcafc26ab321185a4b25f04edf0c89e9c253d38674 | 1 unit
- configs/A_E2_D1-S.json | ecb25ce6a28d35f42bd568dd772cf76fa2d6b5ce05d26502405d99d65743a9d0 | 1 unit
- configs/A_E2_D1-I.json | 3c8a61389ce0d06c37d59555c238965075d7586d8d974dd4c9222135d0828a2b | 1 unit
- configs/A_E2_D2-G.json | cb9f6681aa23959dd89ba07a2df886a7a70a96a11c1e5125b463c6029a2f3820 | 1 unit
- configs/A_E2_D2-P.json | b40a06d977320390a49ceab6ce08163e7dbf6d1c09b9d528eaf365e052c0e569 | 1 unit
- configs/A_E2_D2-S.json | 0e0e667c02ac0ffe11c322adc3079c36f7abc77e3332e3df88a56195b0a0a50e | 1 unit
- configs/A_E2_D2-I.json | 560b7f6a42473fe3ec33d916cf7ca367c9ceb5149e516516642637350e4266d2 | 1 unit
- configs/A_E2_H1-G.json | 5a22e5150274a30cc50f9b0266dac90753f0d850a8df6b6b90d14151318970e6 | 1 unit
- configs/A_E2_H1-P.json | df198f3b5e2d07eb320481d3daf4649bfca464c7b3a1723f591f2528e65303e6 | 1 unit
- configs/A_E2_H1-S.json | 33448cf7f04739f31d727b65f4451b3ce3a4e75f3502a5c4852360c2a91ccb4f | 1 unit
- configs/A_E2_H1-I.json | 5b0f4f9fc29626dc9025ff7244ee9a6a7c2ca06b7dc80b3c7509d9c1509bf429 | 1 unit
- configs/A_E2_H2-G.json | f70041dbcab2d0849040db1b805384afb207a131041cdeb5ebec78f907b68438 | 1 unit
- configs/A_E2_H2-P.json | c9d1b26559ce9755e4319d7764c9bd32fd831ebdaba03ddcde047d5bd30de6ec | 1 unit
- configs/A_E2_H2-S.json | 497d69a969d63537867b5fcccaa68298528bd6197429e858fb686eefefd34c06 | 1 unit
- configs/A_E2_H2-I.json | 0ebb7da5ba2b603f1d3adc9ceebbc2eb4a3a89a7a7fd67a29b14c8b28a331940 | 1 unit
- configs/A_E2_N1-G.json | 2e2a76dbb8517b051bba52a8529a14e5857675e7f52d2c1e16407a0ac0be1a63 | 1 unit
- configs/A_E2_N1-P.json | 89a88d32c91936dd19413db13bc99b294da07ec8e5ee951adfb2209f1a858336 | 1 unit
- configs/A_E2_N1-S.json | 0b37fbcc6c86b293ac061b5bb8ad4bb7b0f59f97d06dee46e2c67d4a7051ef83 | 1 unit
- configs/A_E2_N1-I.json | 1c382a2a3e503daeb741b4424ce0d3c3bcdec1243ccda3736f21cd6339ec1c81 | 1 unit
- configs/A_E2_N2-G.json | 4490696284ea07ea08c3cab56b74b25c7f4ec4ddc903d5e92939c29a15807882 | 1 unit
- configs/A_E2_N2-P.json | dc93603f4917c4bebd5547d3971092978927332756885160e4366cf515b20e38 | 1 unit
- configs/A_E2_N2-S.json | 98266d79f2ea9f6569a607a477fd8d5da3ffb08b2bf56c65f28f473d71b1dad9 | 1 unit
- configs/A_E2_N2-I.json | 3e91d091219ed4ee11fe913be4074f34fd27fdb70bc2d085b138f416a531bced | 1 unit
- configs/A_E2_C1-P.json | 0135c9a738bbd40bd1b492cb60b484777b46543305f62ffc08d96038c8c681a3 | 1 unit
- configs/A_E2_C2-P.json | b232ec36da6a0681eb8dbae033e5caa973b90c53e601086c7f655163ba616f4d | 1 unit
- configs/A_E2_C3-G.json | 78e6cc4ae6f41e2e87dee2a7dde879991c380f8f3b5e73f4a579a79df5b1e1b6 | 1 unit
- configs/A_E2_C4-G.json | c238c875478e52d8298c7efae971020b55ee23f77bd28de21c821ae2378092e3 | 1 unit
- configs/A_E2_C5-P.json | 6a8db4a6a0622611dcf562b97c0b2345cc72e2c29592cd538e1d0626751ac933 | 1 unit
- configs/A_E2_C6-I.json | e9f7036c5f1c536c4efe30f1a3ce82c06649db002bbf4d0abb9ad2ca122b283f | 1 unit
- configs/A_E2_C7-S.json | 2ddea4ad0c4f38292214b08000e36ae8e67dc27cb925b380fc0ec73dffd54d09 | 1 unit
- configs/A_E2_C8-I.json | cfbb07d08a0f1658712510a995469f7d3564433296c9a0da6d8b4836a9195092 | 1 unit
