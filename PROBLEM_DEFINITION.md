# V3 problem definition and common first-layer model M0

Study interpretable reliable-input/shared-edge-CPU interactions, low-overhead causal scheduling and incomplete sender information. Do not optimize the frozen rollout or claim DAG/priority/joint optimization alone as contribution.

M0 inherits immutable D0: two released-at-zero two-stage workflows, four objects with packets[3,1,1,1], all these inputs available initially; positive1tick send; full object receipt and predecessor completion before CPU. Shared nonpreemptive CPU, lowest-ready-stage-ID. Same CPU rule and legal unsent/declared-loss sends for every method, no extra placement/preemption/duplication/voluntary idle; retries succeed in this conditional model.

Sender knows only public history, own actions, arrived transport/application messages and common calendar/CPU/prior. No actualscenario/receiver/futureloss/undelivered messages. Same public history implies same action; model-based missing-message inference is allowed only under the specified deterministic feedback law. All baselines can use the same common belief and calendar. An installed opportunity is not a successful future radio outcome or unknown mobility oracle.

Primary objective E[sum(C_i-release_i)]; release0 makes this sum physical completions. All tasks finish. Separate exact model expectations, selected branch simulations, ticks, measured host seconds and control costs; uncharged warm planner or free feedback forbids a real net-latency claim. Output delivery/energy not included.

Any CPU-discipline/action/placement/unknown-calendar/feedback extension is a separately reviewed M1 with matched baseline capabilities and targeted correctness checks. No scale expansion before GO-SCALE. Old rollout2/2 is immutable; distinct new methods each at most one substantive revision.
