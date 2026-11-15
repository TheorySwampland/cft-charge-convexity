# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "mpmath>=1.3"]
# ///
"""Two directed bounded continuations from saved charged-flip terminal points."""

import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

from concurrent.futures import ProcessPoolExecutor, as_completed
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import least_squares

import critical_flip_running as rg


FOLDER = Path(__file__).parent


def jacobian(point, charge):
    step = 1e-20
    columns = []
    for index in range(len(point)):
        shifted = np.asarray(point, dtype=complex)
        shifted[index] += 1j * step
        columns.append(np.imag(rg.chart_beta(shifted, charge)) / step)
    return np.array(columns).T


def weights(charge):
    values = []
    for sector, names in rg.GROUP.items():
        size = len(names)
        values.extend([np.sqrt(2) if sector == 0 else 2] * (size if sector == charge else size**2))
    return np.r_[values, 2.]


def diagnostic(point, charge, weight):
    result = rg.serialize(rg.chart_beta(point, charge, diagnostics=True))
    derivative = jacobian(point, charge)
    singular = np.linalg.svd(derivative, compute_uv=False)
    correction, _, rank, _ = np.linalg.lstsq(derivative, -np.asarray(result["beta"]), rcond=1e-12)
    result.update({
        "point": np.asarray(point).tolist(),
        "jacobian_singular_values": singular.tolist(),
        "jacobian_eigenvalues_real": np.linalg.eigvals(derivative).real.tolist(),
        "jacobian_eigenvalue_max_imaginary": float(np.max(abs(np.linalg.eigvals(derivative).imag))),
        "jacobian_numerical_rank": int(rank),
        "least_norm_newton_step": correction.tolist(),
        "least_norm_newton_step_norm": float(np.linalg.norm(correction)),
        "max_absolute_local_coordinate": float(np.max(np.abs(point[:-1]))),
        "weighted_chart_residual": float(np.linalg.norm(np.asarray(result["beta"]) * weight)),
    })
    return result


def run_record(record):
    charge = record["metadata"]["charge"]
    start = np.asarray(record["trials"][-1]["point"])
    original_seed = np.asarray(record["seed"])
    weight = weights(charge)
    before = diagnostic(start, charge, weight)
    print("Charge", charge, "start residual", before["full_residual"],
          "Jacobian min/max", before["jacobian_singular_values"][-1], before["jacobian_singular_values"][0],
          "Newton step", before["least_norm_newton_step_norm"], flush=True)
    bound = max(300., 2 * np.max(np.abs(original_seed[:-1])))
    lower = np.r_[-np.full(22, bound), original_seed[-1] - np.pi / 2]
    upper = np.r_[np.full(22, bound), original_seed[-1] + np.pi / 2]
    started = time.monotonic()
    fit = least_squares(lambda point: weight * rg.chart_beta(point, charge), start,
                        jac="cs", bounds=(lower, upper), x_scale=np.maximum(1., np.abs(start)),
                        max_nfev=300, xtol=1e-11, ftol=1e-11, gtol=1e-11)
    after = diagnostic(fit.x, charge, weight)
    result = {
        "charge": charge, "initial": before, "terminal": after,
        "nfev": fit.nfev, "status": fit.status, "message": fit.message,
        "seconds": time.monotonic() - started,
        "local_coordinate_bound": bound, "angle_bounds": [lower[-1], upper[-1]],
        "minimum_bound_distance": float(np.min(np.r_[fit.x - lower, upper - fit.x])),
        "accepted_finite_root": bool(after["full_residual"] < 1e-7),
    }
    print("Charge", charge, "terminal residual", after["full_residual"], "nfev", fit.nfev,
          "max coordinate", after["max_absolute_local_coordinate"],
          "Jacobian min", after["jacobian_singular_values"][-1], flush=True)
    return result


def main():
    source = json.loads((FOLDER / "critical-flip-running.json").read_text())
    payload = {"scope": "One further bounded directed continuation per saved terminal; no random scan.",
               "input": "critical-flip-running.json", "max_nfev_per_start": 300, "records": []}
    destination = FOLDER / "critical-flip-continuation.json"
    with ProcessPoolExecutor(max_workers=2) as executor:
        futures = [executor.submit(run_record, record) for record in source["records"]]
        for future in as_completed(futures):
            payload["records"].append(future.result())
            payload["records"].sort(key=lambda value: value["charge"])
            destination.write_text(json.dumps(payload, indent=2) + "\n")
    print("Saved", destination, flush=True)


if __name__ == "__main__":
    main()
