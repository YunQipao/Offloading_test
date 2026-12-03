# Frozen objective aligned simple baselines — execution HOLD

Authored only in work/recovery/B_rev2_baselines. No target import, compilation, tests, simulation, environment execution, server action or project/raw/state mutation. This author supplies implementation and paper witnesses, never correctness/scientific approval. This is a baseline addition before Gate2, not a candidate algorithm change or revision3.

## Shared model and unchanged science

Read project AGENTS and work/recovery/B_rev2_engineering/spec.md, proposal, source and original three case wrappers. All R2-D1/R2-D2/R2-N0 payload fields retain their exact frozen values except policy name. Packet groups, CPU discipline, opportunities, loss/feedback law, actual branch, equal prior, deadlines, horizon48 and reference cap150000 are unchanged. CPU/network can overlap. Cases remain dimensionless diagnostics with no deployment-frequency claim.

Stage adapter as prototypes/recovery_b_rev2_baselines.py beside unchanged prototypes/recovery_b_rev2.py with SHA256 d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee. Import the base as b. Do not modify or monkeypatch the base. Only Planner.choose is overridden; inherited expected, q, branches, obs, root and physical b.execute/b.transition retain their original semantics. The adapter main is guarded. Module import does not invoke either main. Base hash is checked before planning/execution. The adapter validates new policy names then uses a copied payload with base-known policy solely for b.validate's exact frozen scientific checks; original payload/model is not mutated.

The planner receives the same conditional public-history belief as the full reference. It NEVER receives realized_scenario or physical receipt/CPU/pending state. Predicted receipt/CPU fields are permitted model reconstruction from identical public history, actions and the common prior. All scenarios consistent with that history contribute equally, including when the actual private branch would imply a different score. Belief filtering and future history partitioning are inherited. No scenario-specific private optimizer, actual-branch selection or frozen realized replay is used.

## Two fixed selectors

At each decision let w be the packet's workflow (object index divided by2). For each predicted state s in the conditional belief, workflow remaining CPU is the sum over its two stages: zero for predicted completed stages; max(0,predicted finish-current tick) for its running stage; full frozen CPU duration for not-started stages. Mean this sum over the conditional belief.

`expected_remaining_cpu_srpt`: rank EVERY legal packet by (expected remaining workflow CPU, workflow ID, retry preference, packet ID). Retry preference is0 for publicly declared loss and1 otherwise. Thus retry preference only breaks ties within the selected workflow; it never globally excludes legal new packets. This is an SRPT-inspired communication priority proxy; it does not grant CPU preemption or CPU scheduling control.

`expected_remaining_total_work`: for each state add one service tick for EACH workflow packet whose predicted receipt flag is false, then mean over belief. Rank all legal packets with the same remaining tie fields. In-flight packets still missing at the receiver count; a packet predicted received counts zero even if ACK is delayed. Missing count includes a lost/new packet only once, rather than multiplying by loss risk or adding a retry penalty. Units are CPU service ticks plus packet service ticks with coefficient exactly1, no tunable weight. This is a conventional shortest-total-work proxy. Because CPU/network overlap, summing work approximates calendar completion; it is not a new optimality result.

Implementation ranks integer sums rather than floats, since both workflows share the same positive denominator len(belief). This preserves exact expectation order and ties. Complete/no-op cases use the same base legal-action and terminal rules. No new idle action is admitted. Empty candidate-cost arrays are retained, as for the existing greedy baselines; these scores are work proxies rather than completion-cost predictions and are not inserted into that field.

## Execution accounting, resource and output contract

Exactly six requested wrappers: three unchanged cases times two new policies, seed0 and one reserved unit each. Proposed resources are1 CPU,60 CPU seconds,75 wall seconds,512MiB,GPU0 per wrapper; independent reviewers/Director own resource/launch approval. `single_process_reviewed` remains false. The author never launches or attests these wrappers. Existing candidate/reference source, cases, bounds and results are untouched.

Prior expected sum completion uses inherited recursive expected() of this SAME closed-loop selector, splitting future public histories each tick. This is model forecast work, never a second physical executor. Main calls b.execute exactly once after successful forecast; inherited execute forbids a second call. A pre-execution failure can have actual_evaluation_calls0 while the reserved unit remains chargeable. Same PARTIAL/COMPLETE schema, public trace, objective/bytes/service fields, CPU accounting and planner state/transition fields as base are retained. Additional adapter_sha256 and base_code_sha256 are logged; code_sha256 denotes adapter source, and evaluation_identity includes payload plus both source hashes. Runner must whitelist/hash BOTH source files; entry hash alone is insufficient to freeze an import dependency.

Output is a new exclusive-create absolute path with fsync, mirroring base main. Forecast cache warming and predicted/actual decision CPU limitations remain exactly as original. Reference/rollout counters remain zero because these selectors do not invoke those routines. No extra cap or forecast horizon tuning is added. Fresh resource/lock/accounting/hash gates remain Director responsibilities. No launch approval is implied by AST acceptance.

## Unexecuted paper witnesses

R2-N0 at tick0: both workflows have CPU2; SRPT tie selects workflow0 packet0. Subsequent tie/work states lead to packet sequence0,1,2,3,4,5 at ticks0..5. Once object0 arrives at3, CPU0 runs[3,4), CPU1[4,5); CPU2[5,6), CPU3[6,7). These statements are paper expectations for independent review, not measured outputs.

R2-N0 total-work starts with workflow0 score2+4=6 and workflow1 score2+2=4, selecting packet4. At1 its remaining CPU is2 and missing input count1, score3, so packet5 follows. Workflow1 CPU2 runs[1,2), CPU3[2,3). With no more legal workflow1 packet, sends0,1,2,3 at2..5; CPU0[5,6), CPU1[6,7). This is the same existing feasible N0 witness, without scenario changes.

R2-D2 at0 both CPU and total-work prefer workflow1: CPU4 versus5, total6 versus9. Send4 at0 and5 at1; remaining legal packets force workflow0 packet0 at2, then1 at3. Before tick4 no loss/ACK feedback has distinguished the two scenarios; selectors average both possible predicted CPU/receipt histories and cannot select the private actual branch. Under the frozen actual burst,4/5/1 lose and0 arrives3. By tick8 all four reports are public, so belief contains that loss branch. Workflow1 CPU4 versus workflow0 CPU5; total-work6 versus8. Both select retry4 at8. This reachable prefix differs from the old global-criticality prefix. No full trajectory/performance table was executed or used to adjust either selector.

## Scientific interpretation and independent gates

Conventional objective aligned simple contenders may fully account for the candidate's original gains. Report that result directly; do not weaken these baselines, tune their weights, change priors/cases or revive the candidate through revision3. Candidate should face the better baseline under comparable prior expectation, plus actual/overhead reporting. A surviving gap still does not establish novelty, deployment benefit or Gate2 by itself. Independent A/B and Director own assessment and may require additional stronger baselines. Exact source review precedes any six-run authorization; this author does not judge whether these contenders are scientifically sufficient.
