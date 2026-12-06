# V7 joint action contract — prospective draft

Status DESIGN ONLY; no optimization-space result or platform approval.

M0: position output plus common frozen upload selector. M1: exactly the same physical states, information, CPU discipline and cost model; algorithm also chooses one currently legal upload or pause. Existing v5_kernel.py already exposes {assignments:[{job_id,destination}], uplink_job_id:int|None}. This is an inherited physical capability; original V6 learning fixed the second part via commonradioaction. No CPU rescheduling/power/frequency actions (M2 closed).

## Public APIs

PublicObservationV7: inherited allowlisted observations; history bounded by declared retention; delivered report timestamp/age; known job descriptors; issued/granted commands; acknowledged uploaded progress; public resource law and reservations; gateway queues. Never attach actual hidden remaining work, unreported bucket balance, future arrival/Markov sample/seed.

ActionV7: bind each currently known unassigned job to a legal destination (or explicitly defer if admitted equally to ALL baselines); choose upload ID from published mask or PAUSE. Masks derive only from same public facts, including delivered grant acknowledgement and upload completion progress. Late feasibility remains physical safety validation and must record reason, not leak private validity to the actor before commit. Fixed action application latency means old action runs until commit.

Pause preserves delivered input prefix and all incurred control costs. Resume requires current eligibility; control bytes/airtime for switching must follow actual agreed interface, not invented zero-cost TCP packet preemption. If deployment can only preempt at chunks, all models use identical chunk boundaries; full-byte arbitrary preemption is a controlled simulation abstraction until protocol evidence supports it.

## Factorial action-space comparison

At identical physical config/information and frozen FIXED_CLOCK:
- AVG_EFT + common upload (M0)
- AVG_EFT + mature upload (M1)
- SEPARATE + common upload (M0)
- SEPARATE + mature upload (M1)
- mature joint position/upload rule (M1)
- causal reference (M1)
- ALL_LOCAL (same common controller convention; no payload upload)

Do not credit M1−M0 gain to new algorithm originality. Candidate vs strongest M1 baseline is algorithm comparison. If a candidate uses richer history, provide that same history to a mature estimator/control. ACTUAL_CLOCK requires a separate paid replay per method/world; never subtract times from FIXED results.

## Counters

Every public env step: elapsed_ms, reward integral, no-action advance, observations. Every actor invocation: mask hash/content, legal location and upload option counts, proposed/effective actions, rejection reason, action-repeat flag, per-component wall, separately actual location heads and upload selections. Log CPU/critic/actor updates separately. A PAUSE is a genuine upload choice if alternatives exist, not a successful byte transmission. Snapshot bookkeeping outside rollout does not invent a physical evaluation.
