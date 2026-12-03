"""Single-process deterministic discrete-event fixture engine (standard library).

CLI: python3 simulator/run.py --config /absolute/input.json --output /absolute/new.json
No subprocesses, generated workloads, random scans, or input mutations. All times and
sizes use caller-consistent units. The controller is colocated with the CPU workers.
"""
import argparse
import copy
import heapq
from fractions import Fraction
import json
import math
import os
from pathlib import Path
import sys
sys.dont_write_bytecode = True

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from baselines.simple import order

EPS = Fraction(0)


def rational(value):
    return Fraction(str(value))


def json_rational(value):
    if isinstance(value, Fraction):
        return value.numerator if value.denominator == 1 else {"numerator": value.numerator, "denominator": value.denominator}
    raise TypeError(type(value).__name__)


def validate(config):
    allowed = {"schema_version", "seed", "nodes", "uplink_rate", "downlink_rate",
               "up_propagation", "control_propagation", "down_propagation", "packet_bytes", "cancel_bytes",
               "result_bytes", "checkpoint_period", "cleanup_time", "semantics",
               "discipline", "drain_deadline", "tasks"}
    if set(config) - allowed:
        raise ValueError("unknown configuration fields: " + str(sorted(set(config) - allowed)))
    if config.get("schema_version") != 1:
        raise ValueError("schema_version must be 1")
    if type(config["nodes"]) is not int or config["nodes"] not in (1, 2):
        raise ValueError("nodes must be 1 or 2")
    for key in ("uplink_rate", "downlink_rate", "packet_bytes", "checkpoint_period", "drain_deadline"):
        if type(config[key]) not in (int, float) or not math.isfinite(config[key]) or config[key] <= 0:
            raise ValueError(key + " must be positive and finite")
    for key in ("up_propagation", "down_propagation", "cancel_bytes", "result_bytes", "cleanup_time"):
        if type(config[key]) not in (int, float) or not math.isfinite(config[key]) or config[key] < 0:
            raise ValueError(key + " must be nonnegative and finite")
    if "control_propagation" in config and (type(config["control_propagation"]) not in (int, float) or not math.isfinite(config["control_propagation"]) or config["control_propagation"] < 0):
        raise ValueError("control_propagation must be nonnegative and finite")
    if config["semantics"] not in ("physical", "instant_release"):
        raise ValueError("unknown semantics")
    if config["discipline"] not in ("fcfs", "edf"):
        raise ValueError("unknown discipline")
    seen = set()
    if not isinstance(config["tasks"], list) or len(config["tasks"]) > 3:
        raise ValueError("tasks must be an explicit list with at most 3 tasks")
    for task in config["tasks"]:
        if set(task) != {"id", "stream", "arrival", "work", "upload_bytes", "deadline", "node"}:
            raise ValueError("task fields must match the documented schema")
        if not isinstance(task["id"], str) or task["id"] in seen or not isinstance(task["stream"], str):
            raise ValueError("task ids must be unique strings and streams strings")
        seen.add(task["id"])
        if type(task["node"]) is not int or not 0 <= task["node"] < config["nodes"]:
            raise ValueError("invalid fixed node")
        for key in ("arrival", "work", "upload_bytes", "deadline"):
            if type(task[key]) not in (int, float) or not math.isfinite(task[key]) or task[key] < 0:
                raise ValueError("invalid task " + key)
        if task["work"] <= 0 or task["deadline"] < task["arrival"]:
            raise ValueError("work must be positive; deadline must not precede arrival")
        if task["deadline"] > config["drain_deadline"]:
            raise ValueError("drain_deadline must cover all deadlines")


class Engine:
    def __init__(self, config):
        validate(config)
        self.original_config = copy.deepcopy(config)
        self.c = dict(config)
        for key in ("uplink_rate", "downlink_rate", "up_propagation", "down_propagation",
                    "packet_bytes", "cancel_bytes", "result_bytes", "checkpoint_period",
                    "cleanup_time", "drain_deadline"):
            self.c[key] = rational(config[key])
        self.c["control_propagation"] = rational(config.get("control_propagation", config["up_propagation"]))
        self.t = Fraction(0)
        self.seq = 0
        self.events = []
        self.trace = []
        self.intervals = []
        self.latest = {}
        self.jobs = {}
        self.cpus = [None] * config["nodes"]
        self.queues = [[] for _ in self.cpus]
        self.links = {key: {"active": None, "queue": []} for key in ("up", "down")}
        self.messages = []
        for index, raw in enumerate(sorted(config["tasks"], key=lambda x: x["id"])):
            job = dict(raw, index=index, state="not_arrived", valid=True, cancel_seen=False,
                       ready_at=None, start_at=None, released_at=None, delivered_at=None,
                       useful_delivery=False, executed=0.0, cleanup=0.0, uploaded=0.0,
                       downloaded=0.0, stop_at=None)
            for key in ("arrival", "work", "upload_bytes", "deadline", "executed", "cleanup", "uploaded", "downloaded"):
                job[key] = rational(job[key])
            job["input_resident"] = False
            job["output_resident"] = False
            self.jobs[job["id"]] = job
            self.event(job["arrival"], 0, "source", job["id"])
            self.event(job["deadline"], 60, "deadline", job["id"])

    def event(self, time, priority, kind, value):
        self.seq += 1
        tie = value if isinstance(value, str) else self.messages[value if kind == "message_arrive" else value[1]]["task"]
        heapq.heappush(self.events, (rational(time), priority, tie, self.seq, kind, value))

    def log(self, event, job=None, **extra):
        self.trace.append(dict(time=self.t, event=event, task=job, **extra))

    def send(self, kind, job_id, size):
        link = "down" if kind == "result" else "up"
        msg = dict(index=len(self.messages), kind=kind, task=job_id, total=rational(size),
                   sent=Fraction(0), remaining=rational(size), phase="queued")
        self.messages.append(msg)
        if size == 0:
            msg["phase"] = "propagating"
            delay = self.c["control_propagation"] if kind == "cancel" else 0
            self.event(self.t + delay, {"data": 20, "cancel": 30, "result": 50}[kind], "message_arrive", msg["index"])
        else:
            self.links[link]["queue"].append(msg)

    def advance(self, until):
        dt = until - self.t
        assert dt >= -EPS
        if dt > EPS:
            cpu = []
            for node, job_id in enumerate(self.cpus):
                if job_id is not None:
                    job = self.jobs[job_id]
                    phase = job["state"]
                    assert phase in ("running", "cleanup")
                    job["executed" if phase == "running" else "cleanup"] += dt
                    category = "cleanup" if phase == "cleanup" else ("useful_running" if job["valid"] else ("known_stale_drain" if job["cancel_seen"] else "stale_before_notice"))
                    cpu.append(dict(node=node, task=job_id, phase=phase, category=category))
            wire = {}
            for name, link in self.links.items():
                msg = link["active"]
                if msg is not None:
                    wire[name] = dict(message=msg["index"], task=msg["task"], kind=msg["kind"])
            storage = dict(input_bytes=sum(j["upload_bytes"] for j in self.jobs.values() if j["input_resident"]),
                           output_bytes=sum(self.c["result_bytes"] for j in self.jobs.values() if j["output_resident"]))
            self.intervals.append(dict(start=self.t, end=until, cpu=cpu, links=wire, storage=storage))
        self.t = until

    def release(self, job, reason):
        node = job["node"]
        if self.cpus[node] == job["id"]:
            self.cpus[node] = None
        job["state"] = reason
        job["released_at"] = self.t
        job["input_resident"] = False
        self.log("release", job["id"], reason=reason, node=node)

    def stop(self, job):
        if job["state"] != "running":
            return
        self.log("safe_stop", job["id"])
        if self.c["cleanup_time"] == 0 or self.c["semantics"] == "instant_release":
            self.release(job, "cancelled")
        else:
            job["state"] = "cleanup"
            self.event(self.t + self.c["cleanup_time"], 40, "cleanup_done", job["id"])

    def cancel(self, job, reason):
        job["cancel_seen"] = True
        self.log("cancel_known", job["id"], reason=reason)
        if job["state"] == "ready":
            self.queues[job["node"]].remove(job["id"])
            self.release(job, "cancelled")
        elif job["state"] == "running" and job["stop_at"] is None:
            if self.c["semantics"] == "instant_release":
                self.stop(job)
            else:
                elapsed = max(0.0, self.t - job["start_at"])
                k = math.ceil((elapsed - EPS) / self.c["checkpoint_period"])
                at = job["start_at"] + max(0, k) * self.c["checkpoint_period"]
                job["stop_at"] = max(self.t, at)
                self.event(job["stop_at"], 40, "stop", job["id"])

    def handle(self, kind, value):
        job = self.jobs.get(value) if isinstance(value, str) else None
        if kind == "source":
            previous = self.latest.get(job["stream"])
            if previous is not None:
                self.jobs[previous]["valid"] = False
                self.log("superseded", previous, by=job["id"])
                self.send("cancel", previous, self.c["cancel_bytes"])
            self.latest[job["stream"]] = job["id"]
            job["state"] = "upload"
            self.send("data", job["id"], job["upload_bytes"])
            self.log("source", job["id"])
        elif kind == "packet_done":
            name, msg_index, amount = value
            msg = self.messages[msg_index]
            assert self.links[name]["active"] is msg
            self.links[name]["active"] = None
            msg["sent"] += amount
            msg["remaining"] -= amount
            if msg["kind"] in ("data", "result"):
                self.jobs[msg["task"]]["uploaded" if name == "up" else "downloaded"] += amount
            self.log("packet_done", msg["task"], link=name, kind=msg["kind"], bytes=amount)
            if msg["remaining"] <= EPS:
                msg["phase"] = "propagating"
                priority = {"data": 20, "cancel": 30, "result": 50}[msg["kind"]]
                delay = self.c["control_propagation"] if msg["kind"] == "cancel" else self.c["up_propagation" if name == "up" else "down_propagation"]
                self.event(self.t + delay, priority, "message_arrive", msg_index)
            else:
                msg["phase"] = "queued"
                self.links[name]["queue"].append(msg)
        elif kind == "message_arrive":
            msg = self.messages[value]
            msg["phase"] = "arrived"
            job = self.jobs[msg["task"]]
            if msg["kind"] == "data":
                self.log("upload_arrive", job["id"])
                if job["cancel_seen"] or self.t > job["deadline"] + EPS:
                    self.release(job, "cancelled")
                else:
                    job["input_resident"] = True
                    job["state"] = "ready"
                    job["ready_at"] = self.t
                    self.queues[job["node"]].append(job["id"])
            elif msg["kind"] == "cancel":
                self.cancel(job, "message")
            else:
                job["output_resident"] = False
                if job["cancel_seen"]:
                    job["state"] = "discarded"
                    self.log("result_discard", job["id"])
                    return
                job["state"] = "delivered"
                job["delivered_at"] = self.t
                job["useful_delivery"] = job["valid"] and self.t <= job["deadline"] + EPS
                self.log("delivery", job["id"], useful=job["useful_delivery"])
        elif kind == "cpu_done":
            # A cancelled task's scheduled natural completion remains a harmless stale event.
            if job["state"] != "running":
                return
            assert job["executed"] == job["work"]
            if job["cancel_seen"]:
                self.release(job, "discarded")
            else:
                self.release(job, "result")
                job["output_resident"] = True
                self.send("result", job["id"], self.c["result_bytes"])
            self.log("cpu_done", job["id"])
        elif kind == "stop":
            self.stop(job)
        elif kind == "cleanup_done":
            if job["state"] == "cleanup":
                self.release(job, "cancelled")
        elif kind == "deadline":
            # Delivery at equality was already judged before local expiration.
            job["valid"] = False
            # Known local deadlines may stop work, but never erase bytes in flight.
            if job["state"] in ("ready", "running"):
                self.cancel(job, "deadline")
        else:
            raise AssertionError(kind)

    def schedule(self):
        for name, link in self.links.items():
            if link["active"] is None and link["queue"]:
                if name == "up":
                    key = lambda m: (m["kind"] != "cancel", m["index"])
                else:
                    key = lambda m: (self.jobs[m["task"]]["deadline"], m["index"])
                msg = min(link["queue"], key=key)
                link["queue"].remove(msg)
                amount = min(self.c["packet_bytes"], msg["remaining"])
                rate = self.c["uplink_rate" if name == "up" else "downlink_rate"]
                link["active"] = msg
                msg["phase"] = "transmitting"
                self.event(self.t + amount / rate, 10, "packet_done", (name, msg["index"], amount))
                self.log("packet_start", msg["task"], link=name, kind=msg["kind"], bytes=amount)
        # Drain all same-time link events before assigning idle CPU workers.
        if self.events and self.events[0][0] == self.t:
            return
        for node, queue in enumerate(self.queues):
            if self.cpus[node] is None and queue:
                job_id = min(queue, key=lambda x: order(self.jobs[x], self.c["discipline"]))
                queue.remove(job_id)
                job = self.jobs[job_id]
                if job["cancel_seen"] or self.t >= job["deadline"]:
                    self.release(job, "cancelled")
                    continue
                self.cpus[node] = job_id
                job["state"] = "running"
                job["start_at"] = self.t
                self.event(self.t + job["work"], 10, "cpu_done", job_id)
                self.log("cpu_start", job_id, node=node)

    def run(self):
        while self.events:
            while self.events:
                _, _, _, _, kind, value = self.events[0]
                stale = (kind == "cpu_done" and self.jobs[value]["state"] != "running") or (kind == "stop" and self.jobs[value]["state"] != "running") or (kind == "cleanup_done" and self.jobs[value]["state"] != "cleanup")
                if not stale:
                    break
                heapq.heappop(self.events)
            if not self.events:
                break
            at = self.events[0][0]
            if at > self.c["drain_deadline"] + EPS:
                raise ValueError("drain_deadline exhausted before all scheduled events drained")
            self.advance(at)
            while self.events and self.events[0][0] == self.t:
                _, _, _, _, kind, value = heapq.heappop(self.events)
                self.handle(kind, value)
            self.schedule()
            self.check()
        assert all(x is None for x in self.cpus)
        assert all(not x["queue"] and x["active"] is None for x in self.links.values())
        assert all(j["state"] in ("cancelled", "delivered", "discarded") for j in self.jobs.values())
        busy = sum((x["end"] - x["start"]) * len(x["cpu"]) for x in self.intervals)
        work = sum(j["executed"] for j in self.jobs.values())
        cleanup = sum(j["cleanup"] for j in self.jobs.values())
        assert busy == work + cleanup
        categories = {k: sum((x["end"]-x["start"]) * sum(c["category"] == k for c in x["cpu"]) for x in self.intervals) for k in ("useful_running", "stale_before_notice", "known_stale_drain", "cleanup")}
        idle = len(self.cpus) * self.t - busy
        assert idle >= 0 and sum(categories.values()) + idle == len(self.cpus) * self.t
        assert all(not j["input_resident"] and not j["output_resident"] for j in self.jobs.values())
        wire_service = {name: sum((x["end"]-x["start"]) * self.c["uplink_rate" if name == "up" else "downlink_rate"] for x in self.intervals if name in x["links"]) for name in ("up", "down")}
        wire_sent = {name: sum(m["sent"] for m in self.messages if (m["kind"] == "result") == (name == "down")) for name in ("up", "down")}
        assert wire_service == wire_sent
        return dict(schema_version=1, config=self.original_config,
                    arithmetic="exact rational; noninteger JSON values use numerator/denominator objects", tasks=list(self.jobs.values()),
                    events=self.trace, intervals=self.intervals,
                    totals=dict(generated=len(self.jobs), useful_deliveries=sum(j["useful_delivery"] for j in self.jobs.values()),
                                cpu_execution=work, cpu_cleanup=cleanup, cpu_busy=busy,
                                uplink_bytes=sum(m["sent"] for m in self.messages if m["kind"] != "result"),
                                downlink_bytes=sum(m["sent"] for m in self.messages if m["kind"] == "result")),
                    conservation=dict(cpu_residual=busy-work-cleanup, cpu_categories=categories, cpu_idle=idle,
                                      horizon=self.t, capacity=len(self.cpus)*self.t, storage_empty=True,
                                      link_service_bytes=wire_service, link_sent_bytes=wire_sent,
                                      all_messages_arrived=all(m["phase"] == "arrived" for m in self.messages),
                                      all_resources_idle=True, causal_upload_before_cpu=True),
                    messages=self.messages)

    def check(self):
        for node, job_id in enumerate(self.cpus):
            if job_id is not None:
                job = self.jobs[job_id]
                assert job["node"] == node and job["state"] in ("running", "cleanup")
                assert job["ready_at"] is not None and job["start_at"] >= job["ready_at"]
                assert job["executed"] <= job["work"] + EPS
        for msg in self.messages:
            assert -EPS <= msg["sent"] <= msg["total"] + EPS
            assert msg["total"] == msg["sent"] + msg["remaining"]


def simulate(config):
    return Engine(config).run()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    src, dest = Path(args.config), Path(args.output)
    if not src.is_absolute() or not dest.is_absolute() or src.resolve() == dest.resolve():
        parser.error("config and output must be distinct absolute paths")
    with src.open(encoding="utf-8") as handle:
        config = json.load(handle)
    result = simulate(config)
    # Exclusive creation preserves append-only run artifacts. Parent directories must exist.
    with dest.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, sort_keys=True, indent=2, allow_nan=False, default=json_rational)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())


if __name__ == "__main__":
    main()
