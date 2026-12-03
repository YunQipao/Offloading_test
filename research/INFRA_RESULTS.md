# Infrastructure results v1 — not research evidence

Five unique launches, 15 append-only events, no unreconciled STARTED. Sum child user+system CPU=1.217507 s (0.0003381964 core-hours). Smoke: one affinity CPU, one thread, AS128MiB, CPU3s, OMP1, empty CUDA. Deliberate failure FAILED; wall probe TIMEOUT; 256MiB allocation rejected under128MiB AS and probe SUCCEEDED; CPU-loop terminated by1s cap (FAILED, as expected). Exact duplicate smoke refused without launch. Fresh interpreter --inspect reconstructed5 runs and same CPU.

Original raw archive retained in workspace. AppleDouble sidecars survived on server but Mac tar consumed them on initial local extraction; restored missing bytes using Python tarfile with content-equality checks, without changing any existing raw file. V1 review snapshot remains immutable and incomplete for those sidecars; V2 will include all files.

Independent Reviewer B found a real manifest coverage defect: allowed entry could be outside tracked globs. Fix restricts entry to manifest, snapshots then verifies bytes, runs copied code with snapshot PYTHONPATH/cwd, filters hidden sidecars. External data now explicitly refused until content-hash handling is reviewed. Need V2 review and recheck before scientific runs.

Measured resources are experiment child CPU, not LLM inference or human/tool wall time. No scientific phenomenon, algorithm efficacy, dataset trace or theoretical novelty is established by these probes. Current runner supports reviewed nonforking stdlib processes only, serialized by flock, stricter than concurrency ceiling. Strong OS reviewer identity isolation is unavailable.
