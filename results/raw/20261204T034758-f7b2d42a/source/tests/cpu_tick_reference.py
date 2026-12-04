"""Independent bounded integer-tick CPU reference; deliberately no engine imports.

Inputs are *edge ready* times, not source arrivals. This reference checks finite
CPU, FCFS/EDF, cancellation checkpoints and cleanup. Network causality is checked
separately with hand-derived end-to-end fixtures. It is not an optimizer.
"""


def cpu_ticks(tasks, nodes=1, quantum=4, cleanup=2, discipline="fcfs", instant=False):
    jobs = []
    for index, task in enumerate(sorted(tasks, key=lambda x: x["id"])):
        job = dict(task, index=index, state="pending", executed=0, cleaned=0,
                   start=None, release=None, known_cancel=False, tick_intervals=[])
        for key in ("ready", "work", "deadline", "node"):
            if type(job[key]) is not int or job[key] < 0:
                raise ValueError("integer-grid reference only")
        if any(type(t) is not int or t < 0 for t in job.get("cancel", [])):
            raise ValueError("integer cancellation times required")
        jobs.append(job)
    if type(quantum) is not int or quantum <= 0 or type(cleanup) is not int or cleanup < 0:
        raise ValueError("integer-grid reference only")
    active = [None] * nodes
    # Finite bound, intentionally unrelated to the heap engine's event algorithm.
    bound = max((j["deadline"] for j in jobs), default=0) + sum(j["work"] + cleanup for j in jobs) + 2
    for tick in range(bound):
        # Interval [tick-1,tick) already accumulated below on the preceding iteration.
        for node, idx in enumerate(active):
            if idx is None:
                continue
            j = jobs[idx]
            if j["state"] == "running" and j["executed"] == j["work"]:
                j.update(state="complete", release=tick)
                active[node] = None
            elif j["state"] == "cleanup" and j["cleaned"] == cleanup:
                j.update(state="cancelled", release=tick)
                active[node] = None
        for j in jobs:
            if j["ready"] == tick and j["state"] == "pending":
                j["state"] = "ready"
            if tick in j.get("cancel", []) or tick == j["deadline"]:
                j["known_cancel"] = True
            if j["known_cancel"] and j["state"] == "ready":
                j.update(state="cancelled", release=tick)
        for node, idx in enumerate(active):
            if idx is None:
                continue
            j = jobs[idx]
            if j["state"] == "running" and j["known_cancel"]:
                safe = instant or (tick - j["start"]) % quantum == 0
                if safe:
                    if instant or cleanup == 0:
                        j.update(state="cancelled", release=tick)
                        active[node] = None
                    else:
                        j["state"] = "cleanup"
        for node, idx in enumerate(active):
            if idx is not None:
                continue
            options = [j for j in jobs if j["node"] == node and j["state"] == "ready"]
            if options:
                if discipline == "fcfs":
                    chosen = min(options, key=lambda j: (j["ready"], j["index"]))
                elif discipline == "edf":
                    chosen = min(options, key=lambda j: (j["deadline"], j["ready"], j["index"]))
                else:
                    raise ValueError("unknown discipline")
                if tick >= chosen["deadline"]:
                    chosen.update(state="cancelled", release=tick)
                else:
                    chosen.update(state="running", start=tick)
                    active[node] = chosen["index"]
        if all(j["state"] in ("complete", "cancelled") for j in jobs):
            return {j["id"]: j for j in jobs}
        for idx in active:
            if idx is not None:
                j = jobs[idx]
                j["tick_intervals"].append(dict(start=tick, end=tick+1, phase=j["state"]))
                j["executed" if j["state"] == "running" else "cleaned"] += 1
    error = AssertionError("integer reference failed to drain")
    error.evidence = jobs
    raise error
