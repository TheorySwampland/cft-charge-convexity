# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "mpmath>=1.3"]
# ///
"""One bounded arclength branch in the exact seventeen-coordinate flavor model."""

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
from critical_flip_continuation import jacobian, weights, diagnostic


FOLDER = Path(__file__).parent
STATE = FOLDER / "critical-flip-homotopy-flavor.json"
LIVE = FOLDER / "critical-flip-homotopy-flavor-live.json"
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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-steps", type=int, default=100)
    parser.add_argument("--max-seconds", type=float, default=300.)
    parser.add_argument("--max-arclength", type=float, default=20.)
    args = parser.parse_args()
    started = time.monotonic()
    source = json.loads((FOLDER / "critical-rg-sign-boundary.json").read_text())["records"][0]
    seed = np.asarray(source["point"], dtype=float)
    if np.linalg.norm(seed[REMOVED]) != 0:
        raise ValueError("The supplied seed does not lie in the enhanced-flavor invariant space.")
    scale = np.maximum(1., np.abs(seed[KEEP]))
    scale[-1] = 1.
    full_weight = weights(2)
    weight = full_weight[KEEP]
    seed_beta = rg.chart_beta(seed, 2)
    forcing = weight * seed_beta[KEEP]
    normalization = np.linalg.norm(forcing)
    payload = {
        "scope": "One pseudo-arclength continuation in the exact enhanced-flavor17-coordinate model; not an RG trajectory or a random scan.",
        "source": "critical-rg-sign-boundary.json records[0]",
        "charge": 2, "seed": seed.tolist(), "seed_beta": seed_beta.tolist(),
        "kept_coordinate": KEEP.tolist(), "removed_coordinate": REMOVED.tolist(),
        "coordinate_scale": scale.tolist(), "residual_weights": weight.tolist(),
        "bounds": {"max_steps": args.max_steps, "max_seconds": args.max_seconds,
                   "max_arclength": args.max_arclength, "local_absolute_bound": 500.,
                   "angle_displacement_bound": float(np.pi), "s_range": [-.1, 1.5]},
        "records": [], "failed_steps": [], "accepted_finite_root": False,
    }

    def point(z):
        x = seed.copy()
        x[KEEP] += scale * z[:-1]
        return x

    def allowed(z):
        x = point(z)
        return bool(np.all(np.isfinite(z)) and np.max(np.abs(x[:-1])) <= 500
                    and abs(x[-1] - seed[-1]) <= np.pi and -.1 <= z[-1] <= 1.5)

    def residual(z):
        return weight * (rg.chart_beta(point(z), 2)[KEEP] - z[-1] * seed_beta[KEEP]) / normalization

    def derivative(z):
        dx = jacobian(point(z), 2)[np.ix_(KEEP, KEEP)]
        return np.column_stack((weight[:, None] * dx * scale, -forcing)) / normalization

    def tangent_at(z, previous=None):
        _, singular, vh = np.linalg.svd(derivative(z), full_matrices=True)
        tangent = vh[-1]
        if (previous is None and tangent[-1] > 0) or (previous is not None and tangent @ previous < 0):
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

    def save(z, tangent, singular, arc, step_size, iterations):
        x = point(z)
        data = rg.serialize(rg.chart_beta(x, 2, diagnostics=True))
        removed_norm = float(np.linalg.norm(np.asarray(data["beta"])[REMOVED]))
        if removed_norm > 1e-8:
            raise RuntimeError("The omitted beta components ceased to vanish.")
        row = {"sequence": len(payload["records"]), "s": float(z[-1]), "arclength": float(arc),
               "step_size": float(step_size), "point": x.tolist(), "scaled_point": z.tolist(),
               "tangent": tangent.tolist(), "tangent_s": float(tangent[-1]),
               "homotopy_full_residual": float(np.linalg.norm(residual(z)) * normalization),
               "removed_beta_norm": removed_norm, "corrector_iterations": iterations,
               "scaled_extended_jacobian_singular_values": singular.tolist(), **data}
        payload["records"].append(row)
        payload["elapsed_seconds"] = time.monotonic() - started
        write_atomic(STATE, payload)
        live("running", sequence=row["sequence"], s=row["s"], arclength=arc)
        print("sequence", row["sequence"], "s", row["s"], "arc", arc,
              "beta", row["full_residual"], "tangent_s", row["tangent_s"],
              "removed", removed_norm, flush=True)

    z = np.r_[np.zeros(17), 1.]
    tangent, singular = tangent_at(z)
    arc, step_size = 0., .05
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
                    payload["failed_steps"].append({"after_sequence": len(payload["records"]) - 1,
                                                   "step_size": step_size, "reason": "predictor_bound"})
                    step_size /= 2
                    continue
                corrected, iterations, reason = correct(predicted, tangent)
                if reason == "converged" and np.linalg.norm(corrected - predicted) <= step_size:
                    accepted = True
                    break
                payload["failed_steps"].append({"after_sequence": len(payload["records"]) - 1,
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
                fixed_s_tangent = np.r_[np.zeros(17), 1.]
                root, _, reason = correct(guess, fixed_s_tangent, tolerance=1e-8)
                full_point = point(root)
                root_data = rg.serialize(rg.chart_beta(full_point, 2, diagnostics=True))
                payload["zero_crossing"] = {"point": full_point.tolist(), "s": float(root[-1]),
                                            "corrector_status": reason, **root_data}
                payload["accepted_finite_root"] = bool(abs(root[-1]) < 1e-10 and root_data["full_residual"] < 1e-7)
                if payload["accepted_finite_root"]:
                    payload["zero_crossing"]["full23_isolation_diagnostic"] = diagnostic(full_point, 2, full_weight)
                    reduced_j = jacobian(full_point, 2)[np.ix_(KEEP, KEEP)]
                    payload["zero_crossing"]["reduced17_jacobian_singular_values"] = np.linalg.svd(reduced_j, compute_uv=False).tolist()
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
        live("completed", stop_reason=stop_reason, sequence=len(payload["records"]) - 1,
             s=float(z[-1]), arclength=float(arc))
        print("Stopped", stop_reason, "accepted root", payload["accepted_finite_root"], flush=True)


if __name__ == "__main__":
    main()
