"""V6 selected-route regression. Source review is not permission to execute.

No simulator import, reset, rollout, oracle, package installation, or evaluation
occurs here. Each fit invocation is one separately accounted fitting start.
All collection/evaluation and process-level limits belong to the gated runner.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
from pathlib import Path
import resource
import sys
import time
from typing import Callable, Mapping

import numpy as np


ARTIFACT_SCHEMA = "v6-selected-route-regressor-v1"
ALGORITHM = {
    "version": "v6-supervised-fixed-v1", "hidden": [32, 16],
    "epochs": 20, "batch_size": 64, "learning_rate": 0.001,
    "weight_decay": 0.0001, "adam_betas": [0.9, 0.999], "adam_eps": 1e-8,
    "gradient_clip_norm": 5.0, "export_parity_abs_tolerance": 0.0001,
    "ridge_alpha": 1.0, "ewma_alpha": 0.2,
    "target": "standardized_log1p_remaining_ms",
    "checkpoint_selection": "last_fixed_epoch",
}
MODELS = {"mlp", "ridge", "mean", "ewma"}
MAX_ROWS = 100000
MAX_DATA_BYTES = 128 * 1024 * 1024


def _canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def _sha(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _atomic_bytes(path, content):
    temporary = path.with_suffix(path.suffix + ".partial")
    with temporary.open("xb") as handle:
        handle.write(content)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, path)


def _config(config):
    if isinstance(config, (str, Path)):
        config = json.loads(Path(config).read_text(encoding="utf-8"))
    value = dict(config)
    allowed = {"model", "seed", "feature_schema_sha256", "run_id",
               "data_generation_manifest_sha256", "run_limits"}
    if set(value) - allowed:
        raise ValueError("Unknown config fields; algorithm settings are fixed")
    if value.get("model") not in MODELS:
        raise ValueError("model must be mlp, ridge, mean, or ewma")
    if type(value.get("seed")) is not int or not 0 <= value["seed"] < 2**63:
        raise ValueError("seed must be an integer in [0, 2**63)")
    for field in ("feature_schema_sha256", "data_generation_manifest_sha256"):
        digest = value.get(field, "")
        if (not isinstance(digest, str) or len(digest) != 64
                or any(c not in "0123456789abcdef" for c in digest)):
            raise ValueError(field + " must be a lowercase SHA256")
    if not isinstance(value.get("run_id"), str) or not value["run_id"]:
        raise ValueError("run_id is required")
    limits = value.setdefault("run_limits", {})
    if limits:
        if value["model"] != "mlp" or set(limits) != {"probe", "max_gradient_steps", "max_train_rows"}:
            raise ValueError("Only the declared MLP cost probe may stop early")
        if (limits["probe"] is not True or type(limits["max_gradient_steps"]) is not int
                or not 1 <= limits["max_gradient_steps"] <= 4
                or type(limits["max_train_rows"]) is not int
                or not 1 <= limits["max_train_rows"] <= 256):
            raise ValueError("Probe limits exceed four updates / 256 rows")
    value["algorithm"] = dict(ALGORITHM)
    return value


def _read_training(path, schema_hash):
    """Validate metadata/split separation, then retain observed TRAIN labels only."""
    path = Path(path)
    if path.stat().st_size > MAX_DATA_BYTES:
        raise ValueError("Dataset exceeds declared memory/read bound")
    rows, targets, destinations = [], [], []
    episode_split, seed_split, seen_jobs = {}, {}, set()
    counts = {"rows": 0, "train_completed": 0, "train_censored": 0,
              "nontrain_rows_excluded": 0, "coverage": {}, "train_episode_seeds": []}
    dimension = None
    with path.open("r", encoding="utf-8") as handle:
        for number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            row = json.loads(line)
            counts["rows"] += 1
            if counts["rows"] > MAX_ROWS:
                raise ValueError("Dataset exceeds declared row bound")
            split = row["split"]
            if split not in {"train", "accuracyval", "offline_validation", "devtest", "confirmation"}:
                raise ValueError("Unrecognized split")
            if split in {"devtest", "confirmation"}:
                raise ValueError("Development-test/confirmation records must never be fit inputs")
            episode = str(row["episode_id"])
            seed = str(row["environment_seed"])
            for mapping, key in ((episode_split, episode), (seed_split, seed)):
                if key in mapping and mapping[key] != split:
                    raise ValueError("Episode/seed overlap across data splits")
                mapping[key] = split
            key = (episode, str(row["job_id"]))
            if key in seen_jobs:
                raise ValueError("Duplicate selected-route label for one job")
            seen_jobs.add(key)
            if row.get("selected", True) is not True:
                raise ValueError("Unselected counterfactual labels are forbidden")
            if row["feature_schema_sha256"] != schema_hash:
                raise ValueError("Feature schema mismatch")
            features = np.asarray(row["features"], dtype=np.float64)
            if features.ndim != 1 or not features.size or not np.isfinite(features).all():
                raise ValueError("Features must be a nonempty finite vector")
            if dimension is None:
                dimension = features.size
            if features.size != dimension:
                raise ValueError("Inconsistent feature dimension")
            destination = row["destination"]
            if type(destination) is not int or not 0 <= destination <= 3:
                raise ValueError("Destination must be 0..3")
            decision = float(row["decision_time_ms"])
            if not math.isfinite(decision) or decision < 0:
                raise ValueError("Invalid decision time")
            if type(row["completed"]) is not bool:
                raise ValueError("completed must be explicit boolean")
            if not row["completed"] and row["label_remaining_ms"] is not None:
                raise ValueError("Censored labels must be null, never zero")
            if split != "train":
                counts["nontrain_rows_excluded"] += 1
                continue
            coverage = counts["coverage"].setdefault(str(destination), {"selected": 0, "completed": 0, "censored": 0})
            coverage["selected"] += 1
            if not row["completed"]:
                counts["train_censored"] += 1
                coverage["censored"] += 1
                continue
            target = float(row["label_remaining_ms"])
            if not math.isfinite(target) or target < 0:
                raise ValueError("Completed label must be finite and nonnegative")
            if "usable_completion_ms" in row and not math.isclose(
                    float(row["usable_completion_ms"]) - decision, target, abs_tol=1e-7):
                raise ValueError("Label disagrees with observed completion minus decision time")
            counts["train_completed"] += 1
            coverage["completed"] += 1
            rows.append(features)
            targets.append(target)
            destinations.append(destination)
    counts["train_episode_seeds"] = sorted(k for k, v in seed_split.items() if v == "train")
    if not rows:
        raise ValueError("No completed TRAIN selected-route records")
    return (np.stack(rows), np.asarray(targets), np.asarray(destinations), counts)


class FrozenPredictor:
    """Frozen NumPy inference; no online adaptation or simulator access.

    predict accepts one row per legal candidate route; caller applies the SAME
    EFT argmin/radio rule for every predictor. Destination IDs are metadata for
    mean/EWMA grouping, not hidden state. MLP/ridge consume only feature rows.
    """
    def __init__(self, manifest, arrays):
        self.manifest = manifest
        self.arrays = arrays
        self.inference_calls = 0
        self.inference_rows = 0
        self.inference_wall_seconds = 0.0
        self.inference_cpu_seconds = 0.0

    def predict(self, features_2d, schema_hash=None, destinations=None):
        wall, cpu = time.perf_counter(), time.process_time()
        if schema_hash != self.manifest["feature_schema_sha256"]:
            raise ValueError("predict requires the exact feature schema hash")
        x = np.asarray(features_2d, dtype=np.float64)
        if x.ndim != 2 or x.shape[1] != self.manifest["feature_dimension"] or not np.isfinite(x).all():
            raise ValueError("Expected finite [route, feature] matrix")
        a = self.arrays
        z = (x - a["x_mean"]) / a["x_scale"]
        kind = self.manifest["config"]["model"]
        if kind == "mlp":
            z = np.maximum(z @ a["w0"].T + a["b0"], 0)
            z = np.maximum(z @ a["w1"].T + a["b1"], 0)
            normalized = (z @ a["w2"].T + a["b2"]).reshape(-1)
            log_time = normalized * a["y_scale"][0] + a["y_mean"][0]
            prediction = np.expm1(np.clip(log_time, 0, math.log1p(60000.0)))
        elif kind == "ridge":
            normalized = z @ a["coefficient"] + a["intercept"][0]
            log_time = normalized * a["y_scale"][0] + a["y_mean"][0]
            prediction = np.expm1(np.clip(log_time, 0, math.log1p(60000.0)))
        else:
            if destinations is None:
                raise ValueError("Mean/EWMA requires public destination IDs")
            d = np.asarray(destinations)
            if d.shape != (len(x),) or not np.issubdtype(d.dtype, np.integer) or np.any((d < 0) | (d > 3)):
                raise ValueError("Expected destination IDs 0..3")
            prediction = a["route_mean_ms"][d]
        if not np.isfinite(prediction).all():
            raise ValueError("Nonfinite inference")
        self.inference_calls += 1
        self.inference_rows += len(x)
        self.inference_wall_seconds += time.perf_counter() - wall
        self.inference_cpu_seconds += time.process_time() - cpu
        return prediction


def fit(dataset_path, config, output_dir, progress_callback: Callable | None = None):
    """Fit exactly one fixed predictor; return manifest, never evaluate a policy.

    Callback receives cumulative actual counters after each gradient update.
    The runner must persist them and count failures/start before invoking fit.
    A cost-probe checkpoint is explicitly unusable for normal evaluation.
    """
    wall, cpu = time.perf_counter(), time.process_time()
    counters = {"fits": 1, "gradient_steps": 0, "sample_passes": 0,
                "completed_epochs": 0, "checkpoint_writes": 0,
                "environment_resets": 0, "environment_steps": 0,
                "physical_evaluations": 0, "offline_validation_calls": 0}

    def notify(event, **extra):
        value = dict(counters, event=event, **extra)
        value.update(wall_seconds=time.perf_counter() - wall,
                     process_cpu_seconds=time.process_time() - cpu)
        if progress_callback is not None:
            progress_callback(value)

    notify("fit_started")
    try:
        cfg = _config(config)
        output = Path(output_dir)
        output.mkdir(parents=True, exist_ok=True)
        if any(output.iterdir()):
            raise ValueError("Refuse to overwrite a nonempty fitting directory")
        dataset_hash = _sha(dataset_path)
        x, y_ms, destinations, coverage = _read_training(dataset_path, cfg["feature_schema_sha256"])
        limits = cfg["run_limits"]
        if limits:
            x, y_ms, destinations = (v[:limits["max_train_rows"]] for v in (x, y_ms, destinations))
        log_y = np.log1p(y_ms)
        x_mean = x.mean(axis=0)
        x_scale = x.std(axis=0)
        x_scale[x_scale < 1e-6] = 1.0
        y_mean, y_scale = float(log_y.mean()), max(float(log_y.std()), 1e-6)
        z, target = (x - x_mean) / x_scale, (log_y - y_mean) / y_scale
        arrays = {"x_mean": x_mean, "x_scale": x_scale,
                  "y_mean": np.asarray([y_mean]), "y_scale": np.asarray([y_scale])}
        losses = []
        delta_norm = None
        export_parity_max_abs = None
        torch_version = None
        if cfg["model"] == "mlp":
            import torch
            torch.set_num_threads(1)
            # This fresh gated process owns its torch context; fail if shared
            # interop initialization prevents the required single-thread setup.
            torch.set_num_interop_threads(1)
            torch.use_deterministic_algorithms(True)
            torch.manual_seed(cfg["seed"])
            torch_version = torch.__version__
            model = torch.nn.Sequential(
                torch.nn.Linear(x.shape[1], 32, device="cpu", dtype=torch.float32), torch.nn.ReLU(),
                torch.nn.Linear(32, 16, device="cpu", dtype=torch.float32), torch.nn.ReLU(),
                torch.nn.Linear(16, 1, device="cpu", dtype=torch.float32))
            initial = [p.detach().clone() for p in model.parameters()]
            optimizer = torch.optim.Adam(model.parameters(), lr=ALGORITHM["learning_rate"],
                                         weight_decay=ALGORITHM["weight_decay"],
                                         betas=tuple(ALGORITHM["adam_betas"]), eps=ALGORITHM["adam_eps"],
                                         foreach=False)
            features = torch.tensor(z, dtype=torch.float32, device="cpu")
            labels = torch.tensor(target, dtype=torch.float32, device="cpu").reshape(-1, 1)
            generator = torch.Generator(device="cpu").manual_seed(cfg["seed"])
            stop = False
            for epoch in range(ALGORITHM["epochs"]):
                order = torch.randperm(len(features), generator=generator)
                total_loss, examples = 0.0, 0
                for start in range(0, len(features), ALGORITHM["batch_size"]):
                    indices = order[start:start + ALGORITHM["batch_size"]]
                    optimizer.zero_grad(set_to_none=True)
                    loss = torch.nn.functional.mse_loss(model(features[indices]), labels[indices])
                    if not bool(torch.isfinite(loss)):
                        raise FloatingPointError("Nonfinite training loss")
                    loss.backward()
                    torch.nn.utils.clip_grad_norm_(model.parameters(), ALGORITHM["gradient_clip_norm"],
                                                   error_if_nonfinite=True)
                    optimizer.step()
                    batch = len(indices)
                    counters["gradient_steps"] += 1
                    counters["sample_passes"] += batch
                    total_loss += float(loss.detach()) * batch
                    examples += batch
                    notify("gradient_step", epoch=epoch + 1, loss=float(loss.detach()))
                    if limits and counters["gradient_steps"] >= limits["max_gradient_steps"]:
                        stop = True
                        break
                if examples == len(features):
                    counters["completed_epochs"] += 1
                losses.append({"epoch": epoch + 1, "mse_standardized_log": total_loss / examples,
                               "samples": examples, "complete_epoch": examples == len(features)})
                if stop:
                    break
            delta_norm = math.sqrt(sum(float(((p.detach() - q) ** 2).sum())
                                       for p, q in zip(model.parameters(), initial)))
            if not math.isfinite(delta_norm) or delta_norm <= 0:
                raise FloatingPointError("No finite nonzero parameter update")
            for index, layer in enumerate((model[0], model[2], model[4])):
                arrays["w" + str(index)] = layer.weight.detach().cpu().numpy().copy()
                arrays["b" + str(index)] = layer.bias.detach().cpu().numpy().copy()
            # Offline export arithmetic on <=64 already-used TRAIN rows. This
            # is neither an extra fit nor an environment/checkpoint evaluation.
            export_values = z[:64]
            for index in range(3):
                export_values = export_values @ arrays["w" + str(index)].T + arrays["b" + str(index)]
                if index < 2:
                    export_values = np.maximum(export_values, 0)
            with torch.no_grad():
                torch_values = model(features[:64]).numpy()
            export_parity_max_abs = float(np.max(np.abs(export_values - torch_values)))
            if (not math.isfinite(export_parity_max_abs)
                    or export_parity_max_abs > ALGORITHM["export_parity_abs_tolerance"]):
                raise FloatingPointError("NumPy/Torch export mismatch")
        elif cfg["model"] == "ridge":
            centered = target - target.mean()
            arrays["coefficient"] = np.linalg.solve(
                z.T @ z + ALGORITHM["ridge_alpha"] * np.eye(z.shape[1]), z.T @ centered)
            arrays["intercept"] = np.asarray([target.mean()])
            counters["sample_passes"] = len(x)
        else:
            # Arithmetic ms mean is an honest mean-duration baseline. EWMA is
            # chronological JSONL selected-route history, frozen after TRAIN.
            fallback = float(y_ms.mean())
            means = np.full(4, fallback, dtype=np.float64)
            for destination in range(4):
                observed = y_ms[destinations == destination]
                if not len(observed):
                    continue
                estimate = float(observed[0])
                if cfg["model"] == "mean":
                    estimate = float(observed.mean())
                else:
                    for observation in observed[1:]:
                        estimate = ((1 - ALGORITHM["ewma_alpha"]) * estimate
                                    + ALGORITHM["ewma_alpha"] * float(observation))
                means[destination] = estimate
            arrays["route_mean_ms"] = means
            counters["sample_passes"] = len(x)
        if _sha(dataset_path) != dataset_hash:
            raise ValueError("Dataset changed during fitting")
        for value in arrays.values():
            if not np.isfinite(value).all():
                raise FloatingPointError("Nonfinite checkpoint array")
        checkpoint = output / "weights.npz"
        with (output / "weights.npz.partial").open("xb") as handle:
            np.savez(handle, **arrays)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(output / "weights.npz.partial", checkpoint)
        counters["checkpoint_writes"] = 1
        manifest = {
            "schema": ARTIFACT_SCHEMA, "status": "cost_probe_only" if limits else "trained",
            "config": cfg, "config_sha256": hashlib.sha256(_canonical(cfg)).hexdigest(),
            "algorithm_sha256": hashlib.sha256(_canonical({"model": cfg["model"], **ALGORITHM})).hexdigest(),
            "feature_schema_sha256": cfg["feature_schema_sha256"], "feature_dimension": int(x.shape[1]),
            "dataset_sha256": dataset_hash, "source_sha256": _sha(__file__),
            "checkpoint_sha256": _sha(checkpoint), "checkpoint_bytes": checkpoint.stat().st_size,
            "seed": cfg["seed"], "rows_used": len(x), "dataset_counts": coverage,
            "censoring": "completed_only; missing not zero; conditional-survivor bias remains",
            "losses": losses, "parameter_delta_l2": delta_norm, "counters": dict(counters),
            "export_parity_max_abs_standardized_log": export_parity_max_abs,
            "python": sys.version.split()[0], "numpy": np.__version__, "torch": torch_version,
            "wall_seconds": time.perf_counter() - wall, "process_cpu_seconds": time.process_time() - cpu,
            "self_ru_maxrss_raw": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            "self_ru_maxrss_unit": "bytes" if sys.platform == "darwin" else "KiB",
            "resource_scope": "self only; runner wait4 authoritative, do not double count",
            "prediction_cap_ms": 60000.0, "validation_checkpoint_selection": False,
        }
        _atomic_bytes(output / "manifest.json", _canonical(manifest) + b"\n")
        notify("fit_completed", checkpoint_sha256=manifest["checkpoint_sha256"])
        return manifest
    except BaseException as error:
        notify("fit_failed", error_type=type(error).__name__)
        raise


def load(artifact_dir, expected_schema_hash=None, expected_manifest_sha256=None,
         expected_checkpoint_sha256=None, allow_probe=False):
    """Load numeric arrays without pickle; runner supplies immutable lineage hashes."""
    root = Path(artifact_dir)
    manifest_path, checkpoint = root / "manifest.json", root / "weights.npz"
    if expected_manifest_sha256 is not None and _sha(manifest_path) != expected_manifest_sha256:
        raise ValueError("Manifest hash mismatch")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest["schema"] != ARTIFACT_SCHEMA:
        raise ValueError("Unsupported artifact schema")
    if manifest["status"] != "trained" and not allow_probe:
        raise ValueError("A cost probe is not an evaluable trained checkpoint")
    if expected_schema_hash is not None and manifest["feature_schema_sha256"] != expected_schema_hash:
        raise ValueError("Feature schema hash mismatch")
    if hashlib.sha256(_canonical(manifest["config"])).hexdigest() != manifest["config_sha256"]:
        raise ValueError("Config integrity failure")
    digest = _sha(checkpoint)
    if digest != manifest["checkpoint_sha256"] or (expected_checkpoint_sha256 is not None
                                                  and digest != expected_checkpoint_sha256):
        raise ValueError("Checkpoint hash mismatch")
    with np.load(checkpoint, allow_pickle=False) as stored:
        arrays = {name: stored[name].copy() for name in stored.files}
    if any(not np.isfinite(v).all() for v in arrays.values()):
        raise ValueError("Nonfinite artifact arrays")
    if arrays["x_mean"].shape != (manifest["feature_dimension"],) or np.any(arrays["x_scale"] <= 0):
        raise ValueError("Invalid feature normalization")
    for value in arrays.values():
        value.flags.writeable = False
    return FrozenPredictor(manifest, arrays)
