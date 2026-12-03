"""Deterministic local queue orders. No workload lookahead or learned policy."""


def order(task, discipline):
    if discipline == "fcfs":
        return (task["ready_at"], task["index"])
    if discipline == "edf":
        return (task["deadline"], task["ready_at"], task["index"])
    raise ValueError("discipline must be fcfs or edf")
