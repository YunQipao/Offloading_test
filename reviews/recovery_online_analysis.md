# Independent online analysis — complete frozen E2 evidence

Read-only analyst. Source/raw/config first: inspected frozen `source/prototypes/a_e2.py`, configs and complete raw C1–C8 before reading the preregistered proposal; no other analysis or summaries consulted. No target imports, physical execution, tests, server access, subagents, or new environment units. Only this report is written. Source `49306ff48939194ba6680f20521a5d9e039f5da0f27f0e5d330f7fee12b1abbb`; manifest `83cc181151afe685a0127b0b60a5a766f9db89fff0fb359ff67e315c15f9ad42`.

## C1–C8 raw integrity and independent hand traces

All eight COMPLETE, one actual evaluation each. Every final-record raw_hashes entry recomputed without mismatch; canonical code manifest, config excluding label, and identity independently recomputed and agree. Initial hash/fixture read CPU 0.006746s; canonical-check CPU 0.001632s (local analysis, no environment evaluation).

60128 bytes at 4Mbit/s serialize in .120256s. Commit .0001 gives upload end .120356. C1 remote ready=.130356, finish=.230356; C2 ready=.160356, finish=.260356. At .14, public observations hash identically f898dbc3... with no received messages, and both select local ID1 (action hash b478c829...), finish=.1401+.125=.2651. This establishes one valid indistinguishable prefix, not a general proof.

C3 remote ID0 ready=.130356, service=.2, finishes=.330356. ID1 upload .1206–.240856, ready=.250856, waits FCFS then finishes=.530356. Local ID2 ready=.0003 and service=.1 gives=.1003. Header256B, feedback1536B, controller .0003s. Thus high-ID local is physically allowed while remote CPU and uplink progress independently.

C4 ready=.130356 and ready/start feedback consume .000512s each, received .170868/.17138; CPU finish=.230356, finish feedback received=.270868. Headers128B, feedback768B, controller .0001s. Sender upload end is distinct from receiver ready/CPU completion.

C5 first local ID1, next heartbeat .01 sends ID0: local completes=.3751, remote=.0101+.120256+.025+.4=.555356, sum=.930456. Reversing local IDs gives .955456. Sending ID0 remote first completes it at .0001+.120256+.025+.4=.545356; local ID1 at the next heartbeat completes at .0101+.375=.3851, also sum=.930456. These two orders tie; the common action tuple tie-break selects local ID1 first because action_type0 precedes1. C6 same shared pair produces scene sums 1.035712,1.065712,.875370666667,.905370666667; worst=1.065712. These are planner endpoint predictions, not four actual evaluations. C7/C8 degeneration gives all four identical [0,.1251], same local action and completion. This small degeneration does not prove robust optimality over continuous uncertainty.

## Source information and action constraints

Planner accepts detached serialized JSON: only released jobs, estimates, bindings/sender progress, received timestamped messages, current/past public link history and fixed parameters. No engine, seed, RNG, future arrivals, actual CPU or propagation enters planner input. Positive feedback fixes known ready/start/finish; missing feedback is deliberately unused. Physical CPU/receiver events do not independently trigger sender decisions; public release, upload end, received message and heartbeat do. Postrun exogenous traces and future upload-finish logging are not themselves policy leakage.

CPU FCFS uses (ready,ID), nonpreemptive, independent workers. Sender one nonpreemptive object; controller reservation blocks overlapping remote accepts. Header128B and three256B remote messages share their respective finite directional links. Whole-object ready ordering is protected here by minimum upload duration > maximum propagation spread; this is a bounded model condition, not arbitrary networks.

P enumerates genuine two-step (a,b) actions over common candidate set, applies identical pair across its forecast, then common EDF tail. S/I enumerate one shared pair across four endpoint forecasts; the tail also chooses one shared route per task, with no scenario-adaptive future action. P/G use conditional expected isolated Markov upload duration at a point; it is not an exact expected joint stochastic queue calendar. S average/I worst endpoint scores are finite proxies; neither is a certified bound over all physical futures.

## D/H/N criteria and pending checks

Preregistered H criterion: at least one stress episode S or I versus P strictly fewer misses or same misses and ≥5% lower mean flow; other episode no >1 additional miss or >5% flow harm. Also require action-level explanation and D/N direction supporting feedback-age relevance. Positive numerical criterion only enables independent Gate2 review; no novelty or deployment approval follows.

D1: G/P/I (10miss,.708083858 mean), S (10,.704787737), a .47% same-miss change. D2: G (13,1.279258020), P (13,.943824090), S (10,.853825685), I (11,.883996238). D2 uncertainty signal exists against P, with S stronger than I. Read-only D numeric extraction CPU .057468s. Full24 checks and interpretation follow below.

## Timing and claim limitations

Recorded planner CPU and wall time must remain separate from the fixed .1ms modeled per accepted binding. Some micro planner CPU measures are exactly zero with positive wall time; this is measurement behavior, not evidence of zero computation. Wait decisions consume host planner work without an accepted-binding .1ms charge. Consequently modeled CPU-completion flow improvements cannot be called deployment net benefit until algorithm latency/compute is charged or otherwise justified. Output-transfer delay is omitted: CPU completion is not end-to-end delivery. Six episodes of30 tasks are six episode observations, not180 independent replicates; no task-level CI, p-values, or P95 claims.

## Recommendation

REVISE / INCONCLUSIVE for the delayed-feedback contribution at this stage. Do not recommend GO-RESEARCH on this frozen evidence alone: the predefined positive H/nonharm and D/N relevance conditions are not met. This is a bounded negative/inconclusive finding, not whole-topic NO-GO. Director and fresh novelty reviewer evaluate final stage progression and research potential. No self-method approval.

## Full24 E2 integrity, conservation, and information checks

Directly read all24 frozen result/config/final_record/code_manifest files. Independently recomputed every declared raw_hashes entry, canonical manifest hash, label-excluded configuration hash and run identity. All agree; all24 source49306ff/code83cc1811, COMPLETE/SUCCEEDED, exactly one physical evaluation each. No version change or D-result tuning is evidenced in these files.

Every episode has exactly30 unique tasks, bindings, CPU starts and completion entries. Independently recomputed deadline misses and Σ(C−release), mean flow; agree throughout. For every CPU start, cycles/capacity equals service, start+service equals recorded completion, and ready equals local commit or sender upload end+the task-specific physical propagation. Each worker starts in (ready,ID) order at max(ready,previous finish), with no artificial idle or overlap; per-worker service+idle equals horizon. Every serialized upload integrates the recorded absolute-time2/6Mbit/s rate process exactly to input+128B, with no uplink overlap. Sum remote bytes equals input_bytes+header; busy+idle equals horizon.

Every remote task generates exactly three256B messages. Each downlink start=max(generation,previous downlink finish), duration=.000512s, received=end+configured delay; generation/receipt counts close. Feedback bytes, downlink service+idle, uplink service+idle all conserve. Thirty accepted bindings each charge .0001s (.003s total per episode). No tested conservation discrepancy found. Full24 audit analysis CPU .411842s.

For all logged decisions, recomputed observation/action hashes agree. Observations have exactly the documented public fields; job fields omit actual CPU/propagation and only released jobs appear; message receive timestamps and link-history starts never exceed decision clock. Public history rate values agree with the physical exogenous series at the corresponding past/current tick. Source inspection confirms future physical state is absent from the serialized input and planner closure. This is direct evidence of implementation isolation, not a formal security proof against malicious code changes. Actual finish values in event logs are emitted when physical scheduling occurs and future states may already be allocated by tx_finish; those are external logs, not observed policy fields.

Within each of the six episodes all four methods have byte-for-byte identical task traces by task ID (including sampled actual CPU and propagation). Absolute-time rate histories agree on their entire common prefixes even where policy horizons differ. D1/N1 and D2/N2 pair tasks and rate prefixes likewise agree for every policy. Their corresponding bindings and completions are exactly identical, not merely their rounded objectives. Exogenous alignment/action inspection analysis CPU .172607s. No new simulation units.

## Episode results

Values are (absolute CPU-deadline misses, mean CPU-completion flow seconds); one run per cell.

|Episode|G|P|S|I|
|---|---|---|---|---|
|D1|(10,.708084)|(10,.708084)|(10,.704788)|(10,.708084)|
|D2|(13,1.279258)|(13,.943824)|(10,.853826)|(11,.883996)|
|H1|(6,.729309)|(6,.718231)|(5,.710198)|(7,.725783)|
|H2|(14,1.059073)|(7,.817408)|(7,.864583)|(7,.845027)|
|N1|(10,.708084)|(10,.708084)|(10,.704788)|(10,.708084)|
|N2|(13,1.279258)|(13,.943824)|(10,.853826)|(11,.883996)|

S versus P: H1 −1miss and −1.1185% mean flow; H2 same7miss and +5.7713% mean flow. H1 gives the positive component, but H2 violates the predefined >5% harm restriction. I versus P: H1 +1miss and +1.0514% flow; H2 same7miss and +3.3789% flow. I never satisfies the positive H improvement condition. D and N show identical actions/completions for every corresponding method, despite altered feedback arrival times and differing counts of unsuccessful/wait planning calls. Hence this experiment does not isolate a benefit caused by feedback age. It must not be rescued by counting the G comparison or relabeling S as a new method.

S/I are not uniformly beaten by P: S saves3miss on D2/N2 and1 on H1; I saves2 on D2/N2. Thus the data do support finite-state model-dependent decisions sometimes helping a simple point calendar. They do not meet the complete preregistered research-advance interpretation, and mature S explains the strongest observed uncertainty result. P itself saves7miss against G on H2: much of the benefit is ordinary lookahead/calendar reasoning.

## Concrete action evidence and limits of attribution

D2's earliest P/S divergence is t=0 with identical observation, no bindings and no messages: P sends task0 local, S sends it remote1. P point predicts [1,1.01135]; S remote endpoint objectives are [1,1.283612],[1,1.313612],[0,.973937333333],[1,1.003937333333]. The scenario objective's chance of meeting the deadline changes its lexicographic mean. Actual task0 flow is1.01135(P),1.070537(S): the first action itself worsens this task; later shared-resource trajectory makes the episode better. There is no in-flight delayed state at that first divergence, so this cannot establish delayed-feedback causality.

At H1 t=24.220074825, P/I share the full public prefix and differ on task10: P remote1 versus I local. Past remote tasks have finish confirmations in that public prefix. Actual flow changes .955854→1.0079125, introducing a deadline miss. I's conservatism moves work local; it is a real cost, not free robust improvement. H1 S first diverges later at t=27.334510676 task11, remote versus P local, again with all prior remote finish confirmations already received. It worsens task11 flow1.1001→1.186612 but enables later task12 improvement1.088112→.841975. This supports calendar/CPU uncertainty interactions rather than a clean in-flight-feedback mechanism.

At H2 t=1.050093698, I/P share the public prefix, including task2 ready/start but not its finish receipt: I sends task3 remote1 while P chooses local; task3 flow .789693802→.541808201. This is a genuine different same-information action with uncertain outstanding remote service. Yet its episode-level outcome remains7miss and mean flow3.38% worse than P. One favorable task cannot substitute for the predefined episode test. S's first H2 divergence at1.653990384 sends task4 local versus P remote; task4 flow1.147612→.999547, but final aggregate harm is5.77%. No alternative simulator/counterfactual trajectory was executed in this analysis.

Routing cost also changes: across six episodes G/P/S/I offload70/78/84/72 tasks; S therefore consumes more remote uplink/header/feedback traffic in aggregate. This is an explicit tradeoff, not an unqualified latency gain.

## Measured planner overhead versus modeled overhead

|Policy|Total planner CPU s|Total planner wall s|Planner calls|Mean wall ms/call|Max recorded wall ms/call|
|---|---:|---:|---:|---:|---:|
|G|.025527|.014093|180|.0783|.1375|
|P|.095115|.082677|501|.1650|1.3510|
|S|.134766|.141424|377|.3751|.9419|
|I|.068545|.113148|325|.3481|1.3340|

All six episodes per policy collectively charge only .018s fixed modeled binding delay. Measured planner wall totals exceed this by factors4.59(P),7.86(S),6.29(I), and mean/max planning durations frequently exceed the .1ms proxy. CPU totals have zeros/CPU-versus-wall irregularity at individual short calls; retain both raw clocks and avoid fine microbenchmark precision claims. Host wall timings reflect this implementation/host, not target device hardware. Summed planner wall is not automatically an additive correction to each task's flow: replanning must be integrated with event timing and controller behavior to estimate that causal cost. Current physical simulation advances by fixed binding delay while running decide synchronously outside simulated time; wait decisions pay no modeled delay. These measurements prevent a deployment net-benefit claim even if the synthetic CPU-flow comparison is valid. Timing aggregation analysis CPU .167796s.

## Six-field assessment and cheapest resolving evidence

1. Covered claim: one valid public-history indistinguishability pair; correct finite online CPU/uplink/control proxy; standard point lookahead versus endpoint average/worst planning differences under synthetic task/network distributions.
2. Remaining space: explaining when finite uncertain calendar state matters beyond point compression may be useful; delayed-feedback necessity and original robust-method value are not supported by this24-run set.
3. Technical/model defect: no detected conservation/leakage defect in the frozen scope. The decision-latency proxy undercharges measured planner work; four endpoints are neither exact posterior nor continuous robust guarantee; CPU completion omits output delivery. The scientific delayed-feedback attribution fails its matched control.
4. Resolving evidence: an explicit bounded model argument or independently preregistered diagnostic showing that a pending unconfirmed state changes a same-history action and its episode tradeoff versus P/S, with realistic charged planner delay. Nearest-work distinction remains for fresh novelty review. More seeds alone do not repair the causal interpretation.
5. Cheapest validation: first inspect existing decision histories/derive structural conditions explaining the D/N invariance and S-versus-P threshold behavior; keep this read-only and use no new physics runs. If a new experiment is later justified, require a new specific frozen proposal and director/independent review under remaining budget; do not automatically sweep delay/load/seed until positive.
6. Current-stage recommendation: REVISE / INCONCLUSIVE, retain the verified evidence and ordinary lookahead result, stop expansion of an unsupported interval-new-method or delayed-feedback claim. No automatic GO-RESEARCH, no whole-program NO-GO. Final director decision and fresh novelty assessment are separate from this analyst recommendation.

## Narrow arithmetic correction and optional causal diagnostic

Correction after director query: the original hand comparison incorrectly wrote .945456 for C5 remote-ID0-first/local-ID1-second. Re-reading frozen apply_model (without importing or executing it) confirms the next modeled decision is .01 and the sum is .930456, tying the selected reverse order. The same interchange of .01s between parallel local/remote completion leaves the C6 four scene sums tied as well; action tuple order selects local first. This correction changes no source, raw result, episode comparison, criterion outcome or stage recommendation. Earlier .818091s timed analysis CPU was already charged once by the director and must not be charged again.

An optional matched H0 diagnostic (same H1/H2 seeds, CPU error25%, tasks and absolute-time rates, only feedback extra delay80ms→0, four frozen methods each) is scientifically justified as a targeted causal clarification rather than parameter fishing, provided it is explicitly frozen before inspection, preserves the original H criterion failure, and makes no method or endpoint tuning. Existing D/N equality identifies no delay effect under zero CPU error; it does not identify the feedback-age effect under H's simultaneous CPU uncertainty. H0 could separate that interaction at the existing two stress conditions. It could also return equality and thereby strengthen the current limitation. Eight runs would give two matched episode diagnostics, not significance, deployment frequency or a rescue of the original positive gate. This analyst neither approves nor executes that experiment; a separate proposal/review/resource gate remains for the director.
