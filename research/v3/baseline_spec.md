# Private CAL/QECT implementation contract

This is an ExperimentEngineer author artifact, not source approval, scientific approval, experiment authorization, a new method, or rollout revision3. Implement the exact `work/v3/baseline_prereg.md`; frozen D0 physics and revision2/2 remain unchanged. Only this assigned author tree was written. Project source/raw/state/server and the independent-confirmation reserve remain untouched.

## Source and staging

Stage `prototypes/v3_mature_baselines.py` beside immutable `prototypes/recovery_b_rev2.py`. The latter is a byte copy with SHA256 d0ab6493a0de58fae1357fa9f81e51978c3c1c09934e3ae20a68301e11ff68ee; no rewritten physics exists. No old baseline, rollout or reference rerun is included. The new module imports D0 without running its guarded main, verifies its sibling location and bytes before planning, and never monkeypatches globals or functions. The runner's reviewed complete code manifest provides source snapshot and config integrity; the adapter's result additionally records exact source/config/payload identities. Approval must bind the final snapshot manifest, not merely the adapter filename.

`Planner` inherits root/observation checks. It supplies its own selector, metered grouped branches, and exact closed-loop expectation to remain compatible with the unmodified `b.execute` interface. `b.transition` is used literally for internal predictions, and literal `b.execute` is the only physical environment call site. The former produces no extra actual environments. The copied D0 and all frozen repository files are byte-identical.

## Frozen lists and metrics

L0=(0,1,2,3,4,5), L1=(4,5,0,1,2,3), L2=(0,4,1,5,2,3), L3=(4,0,5,1,2,3). The selector scans from the top of a selected list for the first globally legal D0 packet; -1 occurs only if D0 gives only -1. Full downstream upload and fallback remain legal. Public completion never prunes a global action.

CAL forecasts exactly (L0,targetA),(L1,targetB). Each interval adds one for a still-physically-unfinished target in each hypothetical scenario. This telescopes to C_target−current_tick for unfinished targets and0 for already-finished ones. Every forecast drains to public termination. This computes the preregistered remaining individual delay without using a missing historical completion timestamp for finished targets. It includes other workflow traffic and shared CPU physics, never deletes competing work, and chooses (exact Fraction score, target ID).

QECT forecasts exactly L0–L3. Its immediate score is D0's final-stage completion charge and its score is expected future sum of physical final-completion charges. Already incurred charges are common constants. Choose (exact Fraction score,list ID). Neither policy searches action prefixes or optimizes a hidden scenario. List recursion carries the SAME list ID/target to every refined child group, and action selection within that recursion depends solely on that group's public observation and global legal actions.

Forecast caches include immutable model hash, full sufficient belief of scenario IDs AND complete hypothetical states, list ID and target/metric. Choice and expectation caches are separate and model/belief scoped. No actual indicator is passed into either planner; `main` removes realized_scenario in the single model construction used for both. Actual loss enters only the one `b.execute` call. Receiver state exposed to planning is a hypothetical state drawn from the common prior, never the actual private state. A repeated observation cannot merge different full beliefs. Identical public observations imply identical fixed-list actions, while different public histories can correctly yield different selected lists.

## Actual first, separate fresh prior second

Construct online planner with empty caches; call D0 executor once; retain decisions, full public histories, posterior IDs, list forecasts, timings, filtering counts and physical events. Initial online decision is cold; later reuse is genuine online cache reuse. Then construct a DIFFERENT planner with empty caches and evaluate its exact closed-loop `expected(root)`. It calls the SAME selector at each future public branch and uses exact Fraction branch weights. This is internal prediction, not another executor. Record per-prior-scenario physical completions and check their exact average equals expected charges. Store rational numerator/denominator plus ordinary numeric endpoint for compatibility. Do not substitute root fixed-list values for closed-loop outcomes.

The D0 legacy action-score field is deliberately empty. Separate `list_forecasts` identify CAL target delay versus QECT sum completion and the chosen list, so individual CAL scores cannot be mislabeled sum completion. Exact-prior decisions and online decisions have different phase labels and stats objects.

## Metering, caps and incomplete behavior

One shared WorkMeter spans both fresh planners. Count at most150000 newly expanded NONTERMINAL forecast/expectation states in total. Count at most500000 actual internal transition invocations across fixed-list forecasts, expected-policy evaluation and real-belief filtering. Metering is checked before each expansion/invocation. No cap resets between phases, no truncation objective, no replacement policy, no retry. Cache hits incur counters and CPU but no state expansion; selector states are reported separately and do not double-count underlying forecast/expectation states. Physical D0 transitions are counted separately by execute. The record identifies partial caps/failed state and exits nonzero if incomplete.

Separate online decision CPU (D0 aggregate plus first cold/subsequent total/max), belief filtering CPU, exact-prior preparation CPU, process CPU/wall, purpose-specific prediction transition counts, physical transitions, cache entries/hits/misses and peak RSS. Exact-prior phase counts its selector/forecast work within its phase and overall process CPU. Old warm replay timings are not comparable cold selector timings; no speed claim. Tool/LLM/author-analysis CPU is unobservable and is not asserted to be zero. The author script reports only its own measured static JSON/hash/AST process CPU.

CPU idle through last physical completion equals physical last finish minus CPU service. Feedback drain and inherited public-termination idle are separate. Unused installed opportunities before physical completion and full calendar unused capacity are distinct. Packet data/retry and delivered unique packets retain D0 semantics; control bytes are modeled0, not a deployment assertion. Host seconds never become simulated ticks.

## Whitelist and resources

Eight configs only, two new policy names × C1–4 copied from frozen fc12 actual configs. Science fields other than policy are identical. Strict field/types reject booleans as integers, duplicate JSON keys, altered resources/data/metadata/cases, unregistered policy and hidden extra fields. Frozen selected scenario stays in the wrapper but never in planner models. Seed0, budget1, data none, GPUfalse, 1 logical CPU, memory1024MiB, CPU60s, wall75s. Horizon48, same packet model/deadlines/priors. C1–4 remain seen diagnostics.

All author configs have single_process_reviewed=false and fail direct execution. Fresh independent reviewers inspect these exact bytes. Director alone may change false→true after review, regenerate/seal config hashes and approve the exact complete runner snapshot; author does not self-attest. The existing runner already permits at most1GiB and enforces affinity, RLIMIT_AS, RLIMIT_CPU, wall timeout and BLAS/OpenMP thread caps. Adapter verifies runtime Linux affinity/rlimits/thread/GPU settings and records them; outer runner still owns preflight, durable registry, duplicate inspection/skip, wall enforcement, source snapshot and cumulative accounting. No new runner or external process is created.

No launch command is authorized by this document. Director reconciles original140 charges/current CPU/deadline and all intervening charges, lock/queue and availability. Eight failures/timeouts count, no automatic replacements. Preserve16 independent-confirmation units. No reserved optional control or original baseline rerun is authorized. Deadline remains2026-12-06T13:07:16Z. Private only, no push.

## Validation performed and limitations

Author used only bytes/JSON reads/writes, cryptographic hashes and AST parsing. No target import, compile, test, transition, selector invocation, executor, microtest, server or experiment. Eight paper fixtures are separate static reasoning checks. No target outputs or numerical baseline values have been generated. A static AST check finds one executor call site, no eval/exec/compile/import machinery or subprocess/network imports. This is not independent certification; fresh A/B code/config review and Director run gate remain required.
