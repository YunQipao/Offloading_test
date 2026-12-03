"""Director-run correctness checks, not performance experiments.

The author has not executed this file. CLI preserves a fresh output JSON and never
writes inputs. Each fixture is deterministic; no random workload or external tools.
"""
import argparse
import copy
import json
import os
from pathlib import Path
import sys
sys.dont_write_bytecode = True
import traceback

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from simulator.run import Engine, json_rational
from cpu_tick_reference import cpu_ticks as independent_cpu_ticks

_evidence = []
_current_check = None


def simulate(config):
    row = dict(check=_current_check, implementation="event", config=copy.deepcopy(config))
    _evidence.append(row)
    engine = None
    try:
        engine = Engine(config)
        row["result"] = engine.run()
        row["passed_execution"] = True
        return row["result"]
    except Exception:
        row["passed_execution"] = False
        row["error"] = traceback.format_exc()
        if engine is not None:
            row["partial"] = copy.deepcopy(dict(time=engine.t, tasks=list(engine.jobs.values()),
                                                events=engine.trace, intervals=engine.intervals,
                                                messages=engine.messages, cpus=engine.cpus,
                                                queues=engine.queues))
        raise


def cpu_ticks(tasks, **options):
    row = dict(check=_current_check, implementation="independent_integer_cpu",
               tasks=copy.deepcopy(tasks), options=copy.deepcopy(options))
    _evidence.append(row)
    try:
        row["result"] = independent_cpu_ticks(tasks, **options)
        row["passed_execution"] = True
        return row["result"]
    except Exception as error:
        row["passed_execution"] = False
        row["error"] = traceback.format_exc()
        row["partial"] = copy.deepcopy(getattr(error, "evidence", None))
        raise


def task(name, arrival, work, stream=None, node=0, upload=0, deadline=100):
    return dict(id=name, stream=name if stream is None else stream, arrival=arrival,
                work=work, upload_bytes=upload, deadline=deadline, node=node)


def config(tasks, **updates):
    result = dict(schema_version=1, seed=0, nodes=1, uplink_rate=1, downlink_rate=1,
                  up_propagation=0, control_propagation=0, down_propagation=0, packet_bytes=1, cancel_bytes=0,
                  result_bytes=0, checkpoint_period=4, cleanup_time=2,
                  semantics="physical", discipline="fcfs", drain_deadline=1000, tasks=tasks)
    result.update(updates)
    return result


def indexed(result):
    return {j["id"]: j for j in result["tasks"]}


def close(a, b):
    assert a == b, (a, b)


def single_pipeline():
    # 2 upload + 1 propagation + 2 CPU + 1 download + 1 propagation = 7.
    r = simulate(config([task("a", 0, 2, upload=2, deadline=7)],
                        up_propagation=1, down_propagation=1, result_bytes=1))
    a = indexed(r)["a"]
    assert (a["ready_at"], a["start_at"], a["released_at"], a["delivered_at"]) == (3, 3, 5, 7)
    assert a["useful_delivery"]
    assert r["totals"]["uplink_bytes"] == 2 and r["totals"]["downlink_bytes"] == 1
    close(r["totals"]["cpu_busy"], 2)


def cancellation(instant=False):
    # a runs 0..4, cleanup 4..6; b runs 6..7. Instant diagnostic stops a at 1.
    ts = [task("a", 0, 10, stream="s"), task("b", 1, 1, stream="s")]
    r = simulate(config(ts, semantics="instant_release" if instant else "physical"))
    js = indexed(r)
    expected = (1, 1, 2, 0) if instant else (4, 6, 7, 2)
    close(js["a"]["executed"], expected[0])
    close(js["a"]["released_at"], expected[1])
    close(js["b"]["delivered_at"], expected[2])
    close(js["a"]["cleanup"], expected[3])
    ref = cpu_ticks([dict(id="a", ready=0, work=10, deadline=100, node=0, cancel=[1]),
                     dict(id="b", ready=1, work=1, deadline=100, node=0)], instant=instant)
    for name in ("a", "b"):
        close(js[name]["start_at"], ref[name]["start"])
        close(js[name]["released_at"], ref[name]["release"])
        close(js[name]["executed"], ref[name]["executed"])
        close(js[name]["cleanup"], ref[name]["cleaned"])
    assert r["totals"]["useful_deliveries"] == 1


def packet_nonpreemption():
    # a upload packet 0..4 cannot be interrupted by cancel generated at 1.
    # Cancel 4..5; b data 5..6. a CPU 4..8, cleanup 8..10; b CPU 10..11.
    r = simulate(config([task("a", 0, 10, stream="s", upload=4),
                         task("b", 1, 1, stream="s", upload=1)],
                        packet_bytes=4, cancel_bytes=1))
    js = indexed(r)
    assert (js["a"]["start_at"], js["a"]["released_at"], js["b"]["delivered_at"]) == (4, 10, 11)
    cancel = [e for e in r["events"] if e["event"] == "cancel_known" and e["task"] == "a"]
    assert cancel[0]["time"] == 5
    close(r["totals"]["uplink_bytes"], 6)


def natural_completion_tie():
    # At t=2 natural completion wins over cancel receipt; no cleanup is charged.
    r = simulate(config([task("a", 0, 2, stream="s"), task("b", 1, 1, stream="s")], cancel_bytes=1))
    js = indexed(r)
    assert js["a"]["released_at"] == 2 and js["a"]["cleanup"] == 0
    assert js["a"]["delivered_at"] is None and js["a"]["state"] == "discarded"
    assert js["b"]["delivered_at"] == 3


def local_queue_orders():
    ts = [task("a", 0, 5), task("b", 1, 2, deadline=30), task("c", 2, 1, deadline=20)]
    for discipline in ("fcfs", "edf"):
        r = simulate(config(ts, discipline=discipline))
        js = indexed(r)
        expected = {"a": 0, "b": 5, "c": 7} if discipline == "fcfs" else {"a": 0, "c": 5, "b": 6}
        ref = cpu_ticks([dict(id=t["id"], ready=t["arrival"], work=t["work"],
                              deadline=t["deadline"], node=0) for t in ts], discipline=discipline)
        for name, start in expected.items():
            assert js[name]["start_at"] == start == ref[name]["start"]
            assert js[name]["released_at"] == ref[name]["release"]


def two_finite_workers():
    r = simulate(config([task("a", 0, 3), task("b", 0, 4, node=1), task("c", 1, 2)], nodes=2))
    js = indexed(r)
    assert js["c"]["start_at"] == 3 and js["c"]["released_at"] == 5
    close(r["totals"]["cpu_busy"], 9)
    assert all(len(i["cpu"]) <= 2 for i in r["intervals"])


def same_time_supersession():
    # Deadline equality alone is valid; a same-time source supersession is invalid.
    r = simulate(config([task("a", 0, 2, stream="s", deadline=2), task("b", 2, 1, stream="s")]))
    js = indexed(r)
    assert js["a"]["delivered_at"] is None and js["a"]["state"] == "discarded"
    assert js["b"]["useful_delivery"]



def frozen_model_cases():
    # Model Agent's Case 2: active deadline cleanup removes B at 3 (no start).
    ts = [task("a", 0, 4, stream="s", deadline=10), task("b", 1, 1, stream="s", deadline=3)]
    physical = indexed(simulate(config(ts, checkpoint_period=3, cleanup_time=0)))
    assert physical["a"]["executed"] == 3 and physical["a"]["released_at"] == 3
    assert physical["b"]["start_at"] is None and physical["b"]["executed"] == 0
    instant = indexed(simulate(config(ts, checkpoint_period=3, cleanup_time=0, semantics="instant_release")))
    assert instant["a"]["executed"] == 1 and instant["b"]["delivered_at"] == 2
    assert instant["b"]["useful_delivery"]
    ref = cpu_ticks([dict(id="a", ready=0, work=4, deadline=10, node=0, cancel=[1]),
                     dict(id="b", ready=1, work=1, deadline=3, node=0)], quantum=3, cleanup=0)
    assert physical["b"]["start_at"] == ref["b"]["start"]
    assert physical["a"]["released_at"] == ref["a"]["release"]
    # Case 3: natural finish at 2 precedes safety point 3; no cleanup charge.
    ts[0]["work"] = 2
    js = indexed(simulate(config(ts, checkpoint_period=3, cleanup_time=2)))
    assert js["a"]["released_at"] == 2 and js["a"]["cleanup"] == 0
    assert js["a"]["state"] == "discarded"
    assert js["b"]["start_at"] == 2 and js["b"]["delivered_at"] == 3
    assert js["b"]["useful_delivery"]



def propagation_and_queued_cancel():
    # Case 5: source cancel at 1, receipt at 2, A stops at 2, B completes at 3.
    r = simulate(config([task("a", 0, 4, stream="s"), task("b", 1, 1, stream="s", deadline=3)],
                        checkpoint_period=1, cleanup_time=0, control_propagation=1))
    js = indexed(r)
    assert js["a"]["released_at"] == 2 and js["a"]["executed"] == 2
    assert js["b"]["delivered_at"] == 3 and js["b"]["useful_delivery"]
    # Case 4: B has uploaded one byte at 1, waits, then is cancelled at 2.
    r = simulate(config([task("a", 0, 3), task("b", 0, 1, stream="s", upload=1),
                         task("c", 2, 1, stream="s", node=1)], nodes=2))
    js = indexed(r)
    assert js["b"]["ready_at"] == 1 and js["b"]["released_at"] == 2
    assert js["b"]["executed"] == 0 and js["b"]["uploaded"] == 1
    # Case 6: upload completion and cancellation receipt coincide at 2.
    r = simulate(config([task("a", 0, 3), task("b", 1, 1, stream="s", upload=1),
                         task("c", 2, 1, stream="s", node=1)], nodes=2))
    js = indexed(r)
    assert js["b"]["ready_at"] == 2 and js["b"]["released_at"] == 2
    assert js["b"]["start_at"] is None and js["b"]["executed"] == 0



def reverse_id_tie():
    # Deliberately reverse the input list: lexical task-id, not input order, wins.
    ts = [task("z", 0, 1), task("a", 0, 1)]
    for discipline in ("fcfs", "edf"):
        js = indexed(simulate(config(ts, discipline=discipline)))
        ref = cpu_ticks([dict(id=t["id"], ready=0, work=1, deadline=100, node=0)
                         for t in ts], discipline=discipline)
        assert js["a"]["start_at"] == 0 == ref["a"]["start"]
        assert js["z"]["start_at"] == 1 == ref["z"]["start"]


def run_checks():
    global _current_check
    checks = [single_pipeline, lambda: cancellation(False), lambda: cancellation(True),
              packet_nonpreemption, natural_completion_tie, local_queue_orders,
              two_finite_workers, same_time_supersession, frozen_model_cases, propagation_and_queued_cancel, reverse_id_tie]
    rows = []
    for index, check in enumerate(checks):
        _current_check = index
        try:
            check()
            rows.append(dict(index=index, name=check.__name__, passed=True))
        except Exception:
            rows.append(dict(index=index, name=check.__name__, passed=False, error=traceback.format_exc()))
    return dict(schema_version=1, suite="deterministic_v1", checks=rows,
                passed=all(row["passed"] for row in rows),
                limitation="CPU integer-grid reference plus hand-derived network cases; not scientific validation")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    src, dest = Path(args.config), Path(args.output)
    if not src.is_absolute() or not dest.is_absolute() or src.resolve() == dest.resolve():
        parser.error("distinct absolute paths required")
    with src.open(encoding="utf-8") as handle:
        selected = json.load(handle)
    selected = selected.get("payload", selected)
    if selected != {"schema_version": 1, "suite": "deterministic_v1"}:
        parser.error("unsupported fixed correctness suite")
    result = dict(schema_version=1, passed=False)
    try:
        result.update(run_checks())
    except Exception:
        result["suite_error"] = traceback.format_exc()
    finally:
        # Preserve successful and failing subcase traces in the sole output artifact.
        result["evidence"] = _evidence
        with dest.open("x", encoding="utf-8") as handle:
            json.dump(result, handle, sort_keys=True, indent=2, allow_nan=False, default=json_rational)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
