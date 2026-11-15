# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "mpmath>=1.3"]
# ///
"""One bounded direct correction from the saved flavor-homotopy terminal."""

import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import time

import numpy as np

import critical_flip_running as rg
from critical_flip_continuation import jacobian, weights, diagnostic


FOLDER = Path(__file__).parent
SOURCE = FOLDER / "critical-flip-homotopy-flavor.json"
STATE = FOLDER / "critical-flip-homotopy-flavor-continuation.json"
LIVE = FOLDER / "critical-flip-homotopy-flavor-continuation-live.json"
REMOVED = np.array([9, 10, 11, 12, 15, 20])
KEEP = np.array([i for i in range(23) if i not in REMOVED])


def write_atomic(path, value):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2) + "\n")
    temporary.replace(path)


def live(status, **extra):
    previous = json.loads(LIVE.read_text()) if LIVE.exists() else {}
    previous.update({"pid": os.getpid(), "status": status, "state_file": STATE.name,
                     "updated_utc": datetime.now(timezone.utc).isoformat(), **extra})
    write_atomic(LIVE, previous)


def main():
    started = time.monotonic()
    parent = json.loads(SOURCE.read_text())
    terminal = parent["records"][-1]
    point = np.asarray(terminal["point"], dtype=float)
    initial = point.copy()
    original_seed = np.asarray(parent["seed"])
    full_weight = weights(2)
    weight = full_weight[KEEP]
    payload = {
        "scope": "One bounded Newton correction from the saved enhanced-flavor homotopy terminal; no restart, random search, or additional arclength branch.",
        "method": "square17-dimensional Newton correction with backtracking and hard coordinate bounds",
        "parent": {"file": SOURCE.name, "sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                   "sequence": terminal["sequence"], "s": terminal["s"], "arclength": terminal["arclength"],
                   "full_beta_residual": terminal["full_residual"]},
        "initial_point": initial.tolist(), "kept_coordinate": KEEP.tolist(), "removed_coordinate": REMOVED.tolist(),
        "bounds": {"max_newton_steps": 40, "max_seconds": 180., "local_absolute_bound": 500.,
                   "angle_displacement_from_original_seed": float(np.pi), "minimum_step_fraction": 1e-8},
        "records": [], "rejected_line_steps": [], "accepted_finite_root": False,
    }

    def save(x, step_fraction, correction_norm):
        data = rg.serialize(rg.chart_beta(x, 2, diagnostics=True))
        omitted = float(np.linalg.norm(np.asarray(data["beta"])[REMOVED]))
        if omitted > 1e-8:
            raise RuntimeError("An excluded beta component became nonzero.")
        row = {"sequence": len(payload["records"]), "point": x.tolist(),
               "step_fraction": step_fraction, "previous_newton_step_norm": correction_norm,
               "max_absolute_local_coordinate": float(np.max(np.abs(x[:-1]))),
               "removed_beta_norm": omitted, **data}
        payload["records"].append(row)
        payload["elapsed_seconds"] = time.monotonic() - started
        write_atomic(STATE, payload)
        live("running", sequence=row["sequence"], full_beta_residual=row["full_residual"])
        print("sequence", row["sequence"], "beta", row["full_residual"],
              "maxcoord", row["max_absolute_local_coordinate"], "fraction", step_fraction, flush=True)
        return row

    row = save(point, 0., 0.)
    stop_reason = "newton_step_limit"
    try:
        for _ in range(40):
            if time.monotonic() - started >= 180:
                stop_reason = "time_limit"
                break
            if row["full_residual"] < 1e-7:
                payload["accepted_finite_root"] = True
                payload["full23_isolation_diagnostic"] = diagnostic(point, 2, full_weight)
                stop_reason = "accepted_finite_root"
                break
            full_jacobian = jacobian(point, 2)
            reduced_jacobian = full_jacobian[np.ix_(KEEP, KEEP)]
            singular = np.linalg.svd(reduced_jacobian, compute_uv=False)
            beta = np.asarray(row["beta"])[KEEP]
            correction = np.linalg.solve(reduced_jacobian, -beta)
            full_correction = np.zeros(23)
            full_correction[KEEP] = correction
            row["reduced_jacobian_singular_values"] = singular.tolist()
            row["newton_step"] = full_correction.tolist()
            row["newton_step_norm"] = float(np.linalg.norm(correction))
            fraction = 1.
            for value, change in zip(point[:-1], full_correction[:-1]):
                if change > 0:
                    fraction = min(fraction, .95 * (500. - value) / change)
                elif change < 0:
                    fraction = min(fraction, .95 * (-500. - value) / change)
            angle_change = full_correction[-1]
            if angle_change > 0:
                fraction = min(fraction, .95 * (original_seed[-1] + np.pi - point[-1]) / angle_change)
            elif angle_change < 0:
                fraction = min(fraction, .95 * (original_seed[-1] - np.pi - point[-1]) / angle_change)
            if fraction < 1e-8:
                stop_reason = "coordinate_bound_approach"
                break
            merit = np.linalg.norm(weight * beta)
            accepted = False
            for line in range(14):
                trial = point + fraction * full_correction
                trial_beta = rg.chart_beta(trial, 2)
                if np.linalg.norm(weight * trial_beta[KEEP]) < merit * (1 - 1e-4 * fraction):
                    accepted = True
                    break
                payload["rejected_line_steps"].append({"after_sequence": row["sequence"], "step_fraction": fraction})
                fraction /= 2
            if not accepted:
                stop_reason = "line_search_failed"
                break
            point = trial
            row = save(point, float(fraction), float(np.linalg.norm(correction)))
    except Exception as error:
        stop_reason = "exception"
        payload["exception"] = repr(error)
        raise
    finally:
        payload["stop_reason"] = stop_reason
        payload["elapsed_seconds"] = time.monotonic() - started
        payload["terminal"] = row
        write_atomic(STATE, payload)
        live("completed", stop_reason=stop_reason, sequence=row["sequence"], full_beta_residual=row["full_residual"])
        print("Stopped", stop_reason, "accepted root", payload["accepted_finite_root"], flush=True)


if __name__ == "__main__":
    main()
