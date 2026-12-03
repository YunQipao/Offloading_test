# Deterministic correctness fixture engine — unexecuted by its author

This is the restricted L4 correctness artifact, not an approved research simulator.
It accepts at most three explicit tasks, one or two colocated single-slot CPU workers,
fixed task-to-worker routing selected only after complete upload, and FCFS or EDF.
There is no random generation, learning, replication, source-side load observation,
parameter scan, subprocess, remote access, or performance claim.

Only the Director may execute this artifact through the accounted runner after
independent static review. Suggested target commands from an immutable snapshot cwd:

```
python3 simulator/run.py --config /ABS/simulator/fixture_cancel.json --output /ABS/NEW-result.json
python3 tests/check_correctness.py --config /ABS/tests/correctness_suite.json --output /ABS/NEW-checks.json
```

Both entry points read the given JSON and exclusively create only the requested new
output; they fsync it. Existing outputs are refused. The test suite contains several
subfixtures in one process, including independent tick-reference calls; all execution,
including failures and these subcalls, belongs in the Director's resource ledger.

All sizes, rates and times use consistent caller units. Internally times, service,
and byte totals are exact rational numbers. Noninteger JSON numbers in results use
`{"numerator":n,"denominator":d}` objects; integer results remain JSON integers.
There is no epsilon-based event coalescing. Task-id ties are lexical. `seed` is an
inert provenance label; this deterministic artifact never draws random values.

Upstream data and cancellation share a nonpreemptible packet server. At each packet
boundary control wins; data otherwise remains FCFS. Downstream result packets use
EDF. Data/control/downstream propagation are separate: `up_propagation`, optional
`control_propagation` (defaults to `up_propagation`), `down_propagation`. A message is
received after its final packet and its propagation delay. A zero-byte data/result
is an immediate mathematical degeneration, creates no packet, and has no propagation;
a zero-byte cancellation still has its explicit control propagation delay. Source
supersession always sends cancellation; pending/partial old uploads continue physically
and are counted, and cancelled-upload tombstones prevent resurrection. This retains
old source data conservatively rather than optimizing unsent-data deletion.

Batch order is source/supersession; natural execution and packet completion; upload
receipt; cancellation receipt; safe stop/cleanup release; delivery; deadline cleanup;
scheduling. CPU completion releases its slot at once. A result already known invalid
is discarded. Thus CPU completion and cancel receipt at the same time still release
at natural completion without cleanup, but the later delivery phase discards the
result. Same-time supersession similarly prevents a useful delivery. A delivery at
its deadline succeeds when no same-time supersession/cancellation invalidates it.
Known local deadlines remove queued work and request safe stopping of running work.
Physical mode stops at the first start+k*q boundary at/after receipt, unless natural
completion occurs first; cleanup occupies the same CPU without task progress.
`instant_release` changes only stop/release after edge receipt, preserving all history.

Output gives task lifecycle times/counters, every event, maximal event-to-event CPU
and link intervals, fully received input/output resident-byte intervals, physical
terminal state, and exact CPU/link conservation. Packet/network storage is represented
by message totals/sent/remaining and phase, not a finite receive-buffer model. No
storage bottleneck or mobile measurement is claimed. CPU categories partition useful
running, stale-before-notice, known-stale drain, cleanup and idle; `useful_running`
means valid during that interval, not that eventual delivery succeeded. Control cost
is explicitly the model's idealized h=0. All tasks and messages must drain; the
`drain_deadline` is a failure guard, not an automatic resource release.

`tests/cpu_tick_reference.py` uses integer slots and imports nothing from the main
implementation. It checks CPU queues/checkpoints/cleanup independently. End-to-end
packet/propagation checks use independently written hand values. This reference does
not independently implement the network, and the preregistered 128-case collection is
not implemented here. These limitations must remain visible in review; the eleven named
checks do not imply that the full finite specification or scientific hypothesis passed.
No tests or simulations were run by the implementation author.

The correctness output retains each concrete event configuration/result (full events,
intervals, task/message counters), each independent CPU input/result with per-task tick
intervals, and completed/partial failure evidence. A finally block writes the sole JSON
output on ordinary Python failures; process termination cannot guarantee a final write.
All fixture comparisons use exact equality, with no numeric tolerance.
