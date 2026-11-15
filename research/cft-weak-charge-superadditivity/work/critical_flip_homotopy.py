# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "mpmath>=1.3"]
# ///
"""One pseudo-arclength branch of beta(x)=s beta(x_seed), without random starts."""

import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import time

import numpy as np

import critical_flip_running as rg
from critical_flip_continuation import jacobian, weights


FOLDER = Path(__file__).parent
STATE = FOLDER / "critical-flip-homotopy.json"
LIVE = FOLDER / "critical-flip-homotopy-live.json"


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
    global STATE, LIVE
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-steps", type=int, default=100)
    parser.add_argument("--max-seconds", type=float, default=300.)
    parser.add_argument("--max-arclength", type=float, default=20.)
    parser.add_argument("--seed-point-file")
    parser.add_argument("--point-key", default="final.point")
    parser.add_argument("--name", default="critical-flip-homotopy")
    args = parser.parse_args()
    STATE = FOLDER / (args.name + ".json")
    LIVE = FOLDER / (args.name + "-live.json")
    if args.seed_point_file and args.name == "critical-flip-homotopy":
        raise ValueError("A distinct seed must use a distinct --name to preserve the original record.")
    started = time.monotonic()
    if args.seed_point_file:
        source_path = FOLDER / args.seed_point_file
        selected = json.loads(source_path.read_text())
        for key in args.point_key.split("."):
            selected = selected[key]
        seed = np.asarray(selected, dtype=float)
        source_description = args.seed_point_file + " " + args.point_key
    else:
        original = json.loads((FOLDER / "critical-flip-running.json").read_text())
        record = next(row for row in original["records"] if row["metadata"]["charge"] == 2)
        seed = np.asarray(record["seed"], dtype=float)
        source_description = "critical-flip-running.json charge2 aligned M1000 seed"
    charge = 2
    coordinate_scale = np.maximum(1., np.abs(seed))
    coordinate_scale[-1] = 1.
    weight = weights(charge)
    seed_beta = rg.chart_beta(seed, charge)
    weighted_seed_beta = weight * seed_beta
    normalization = np.linalg.norm(weighted_seed_beta)
    failures = []
    payload = {
        "scope": "One pseudo-arclength continuation of beta(x)=s beta(seed), not an RG trajectory or a random root scan.",
        "source": source_description,
        "charge": charge, "seed": seed.tolist(), "seed_beta": seed_beta.tolist(),
        "coordinate_scale": coordinate_scale.tolist(), "residual_weights": weight.tolist(),
        "bounds": {"max_steps": args.max_steps, "max_seconds": args.max_seconds,
                   "max_arclength": args.max_arclength, "local_absolute_bound": 500.,
                   "angle_displacement_bound": float(np.pi), "s_range": [-.1, 1.5]},
        "records": [], "failed_steps": failures, "accepted_finite_root": False,
    }

    def point(z):
        return seed + coordinate_scale * z[:-1]

    def allowed(z):
        x = point(z)
        return bool(np.all(np.isfinite(z)) and np.max(np.abs(x[:-1])) <= 500
                    and abs(x[-1] - seed[-1]) <= np.pi and -.1 <= z[-1] <= 1.5)

    def residual(z):
        return weight * (rg.chart_beta(point(z), charge) - z[-1] * seed_beta) / normalization

    def derivative(z):
        dx = weight[:, None] * jacobian(point(z), charge) * coordinate_scale[None, :]
        return np.column_stack((dx, -weighted_seed_beta)) / normalization

    def tangent_at(z, previous=None):
        _, singular, vh = np.linalg.svd(derivative(z), full_matrices=True)
        tangent = vh[-1]
        if previous is None:
            if tangent[-1] > 0:
                tangent = -tangent
        elif tangent @ previous < 0:
            tangent = -tangent
        return tangent, singular

    def correct(predicted, tangent, tolerance=1e-7):
        z = predicted.copy()
        for iteration in range(11):
            h = residual(z)
            plane = tangent @ (z - predicted)
            if np.linalg.norm(h) * normalization < tolerance and abs(plane) < 1e-10:
                return z, iteration, "converged"
            if iteration == 10:
                break
            augmented = np.vstack((derivative(z), tangent))
            rhs = -np.r_[h, plane]
            correction = np.linalg.solve(augmented, rhs)
            merit = np.linalg.norm(rhs)
            accepted = False
            for power in range(9):
                trial = z + correction / 2**power
                if not allowed(trial):
                    continue
                trial_rhs = np.r_[residual(trial), tangent @ (trial - predicted)]
                if np.linalg.norm(trial_rhs) < merit * (1 - 1e-4 / 2**power):
                    z = trial
                    accepted = True
                    break
            if not accepted:
                return z, iteration + 1, "line_search_failed"
        return z, 10, "newton_limit"

    def save(z, tangent, singular, arclength, step_size, iterations):
        x = point(z)
        diagnostics = rg.serialize(rg.chart_beta(x, charge, diagnostics=True))
        row = {"sequence": len(payload["records"]), "s": float(z[-1]),
               "arclength": float(arclength), "step_size": float(step_size),
               "point": x.tolist(), "scaled_point": z.tolist(),
               "tangent": tangent.tolist(), "tangent_s": float(tangent[-1]),
               "homotopy_full_residual": float(np.linalg.norm(residual(z)) * normalization),
               "corrector_iterations": iterations,
               "scaled_extended_jacobian_singular_values": singular.tolist(),
               **diagnostics}
        payload["records"].append(row)
        payload["elapsed_seconds"] = time.monotonic() - started
        write_atomic(STATE, payload)
        live("running", sequence=row["sequence"], s=row["s"], arclength=arclength)
        print("sequence", row["sequence"], "s", row["s"], "arc", arclength,
              "beta", row["full_residual"], "tangent_s", row["tangent_s"],
              "corrector", iterations, flush=True)

    z = np.r_[np.zeros(23), 1.]
    tangent, singular = tangent_at(z)
    arc = 0.
    step_size = .05
    save(z, tangent, singular, arc, 0., 0)
    stop_reason = "step_limit"
    try:
        for _ in range(args.max_steps):
            if time.monotonic() - started >= args.max_seconds:
                stop_reason = "time_limit"
                break
            if arc >= args.max_arclength:
                stop_reason = "arclength_limit"
                break
            accepted = False
            for retry in range(7):
                predicted = z + step_size * tangent
                if not allowed(predicted):
                    failures.append({"after_sequence": len(payload["records"]) - 1,
                                     "step_size": step_size, "reason": "predictor_bound"})
                    step_size /= 2
                    continue
                corrected, iterations, reason = correct(predicted, tangent)
                if reason == "converged" and np.linalg.norm(corrected - predicted) <= step_size:
                    accepted = True
                    break
                failures.append({"after_sequence": len(payload["records"]) - 1,
                                 "step_size": step_size, "reason": reason,
                                 "corrector_distance": float(np.linalg.norm(corrected - predicted))})
                step_size /= 2
            if not accepted:
                stop_reason = "correction_retry_limit"
                break
            previous_z, previous_tangent = z, tangent
            z = corrected
            arc += np.linalg.norm(z - previous_z)
            tangent, singular = tangent_at(z, previous_tangent)
            save(z, tangent, singular, arc, step_size, iterations)
            if previous_z[-1] * z[-1] <= 0:
                guess = previous_z + previous_z[-1] / (previous_z[-1] - z[-1]) * (z - previous_z)
                guess[-1] = 0
                fixed_s_tangent = np.r_[np.zeros(23), 1.]
                root, _, reason = correct(guess, fixed_s_tangent, tolerance=1e-8)
                root_diagnostics = rg.serialize(rg.chart_beta(point(root), charge, diagnostics=True))
                payload["zero_crossing"] = {"point": point(root).tolist(), "s": float(root[-1]),
                                            "corrector_status": reason, **root_diagnostics}
                payload["accepted_finite_root"] = bool(abs(root[-1]) < 1e-10 and root_diagnostics["full_residual"] < 1e-7)
                stop_reason = "zero_crossing_corrected" if payload["accepted_finite_root"] else "zero_crossing_failed"
                break
            alignment = tangent @ previous_tangent
            if iterations <= 3 and alignment > .96:
                step_size = min(.3, step_size * 1.3)
            elif iterations >= 7 or alignment < .8:
                step_size *= .6
    except Exception as error:
        stop_reason = "exception"
        payload["exception"] = repr(error)
        raise
    finally:
        payload["stop_reason"] = stop_reason
        payload["elapsed_seconds"] = time.monotonic() - started
        write_atomic(STATE, payload)
        live("completed", stop_reason=stop_reason,
             sequence=len(payload["records"]) - 1, s=float(z[-1]), arclength=float(arc))
        print("Stopped", stop_reason, "accepted root", payload["accepted_finite_root"], flush=True)


if __name__ == "__main__":
    main()
