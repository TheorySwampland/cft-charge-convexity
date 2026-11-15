# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "mpmath>=1.3"]
# ///
"""Condition the distinct M=30 protected seed; optionally one directed solve."""

import argparse
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import least_squares

import critical_flip_running as rg
from critical_flip_continuation import diagnostic, weights


FOLDER = Path(__file__).parent
SOURCE = FOLDER / "critical-flip-seed-M30.json"
DESTINATION = FOLDER / "critical-flip-moderate.json"


def seed_point(data, choice):
    construction = data["single_copy_seed"]["construction"]
    if construction["basis_label"] != rg.LABEL:
        raise ValueError("The seed bilinear basis differs from the RG basis.")
    inverse = np.linalg.inv(np.asarray(construction["tree_K_hat"], dtype=float))
    indices = [rg.LABEL.index(name + "R") for name in rg.GROUP[2]]
    row = np.asarray(data["metric"][choice]["flip_row"], dtype=float)
    direction = inverse[np.ix_(indices, indices)] @ row
    direction /= np.linalg.norm(direction)
    angle = np.arctan2(direction[1], direction[0])
    projector = rg.critical_frame(angle, 2)[0]
    bare = np.zeros((42, 42))
    bare[:21, :21] = -np.pi * inverse
    bare[21:, 21:] = np.pi * inverse
    complement = rg.IDENTITY - projector
    finite = complement @ bare @ complement
    point = np.r_[rg.extract_chart(finite, angle, 2), angle]
    return point, float(np.linalg.norm(rg.chart_matrix(point, 2)[0] - finite))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solve", choices=("aligned", "simple"))
    parser.add_argument("--max-nfev", type=int, default=300)
    args = parser.parse_args()
    data = json.loads(SOURCE.read_text())
    weight = weights(2)
    payload = {
        "scope": "Distinct moderate-hierarchy seed conditioning; at most one selected directed solve, no random starts or old-seed rerun.",
        "source": SOURCE.name, "records": [],
    }
    for choice in ("aligned", "simple"):
        point, reconstruction = seed_point(data, choice)
        initial = diagnostic(point, 2, weight)
        record = {"choice": choice, "matching": data["metric"][choice], "chart_reconstruction_residual": reconstruction, "initial": initial}
        payload["records"].append(record)
        print(choice, "beta", initial["full_residual"], "Jacobian min/max",
              initial["jacobian_singular_values"][-1], initial["jacobian_singular_values"][0],
              "Newton step", initial["least_norm_newton_step_norm"], flush=True)
        if args.solve == choice:
            bound = max(300., 2 * np.max(np.abs(point[:-1])))
            lower = np.r_[-np.full(22, bound), point[-1] - np.pi / 2]
            upper = np.r_[np.full(22, bound), point[-1] + np.pi / 2]
            started = time.monotonic()
            fit = least_squares(lambda x: weight * rg.chart_beta(x, 2), point,
                                jac="cs", bounds=(lower, upper), x_scale=np.maximum(1., np.abs(point)),
                                max_nfev=args.max_nfev, xtol=1e-11, ftol=1e-11, gtol=1e-11)
            terminal = diagnostic(fit.x, 2, weight)
            record["solve"] = {"terminal": terminal, "nfev": fit.nfev, "status": fit.status,
                               "message": fit.message, "seconds": time.monotonic() - started,
                               "accepted_finite_root": bool(terminal["full_residual"] < 1e-7),
                               "local_coordinate_bound": bound,
                               "minimum_bound_distance": float(np.min(np.r_[fit.x - lower, upper - fit.x]))}
            print(choice, "terminal", terminal["full_residual"], "nfev", fit.nfev, flush=True)
        DESTINATION.write_text(json.dumps(payload, indent=2) + "\n")
    print("Saved", DESTINATION, flush=True)


if __name__ == "__main__":
    main()
