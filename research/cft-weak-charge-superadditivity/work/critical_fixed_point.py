# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.13", "sympy>=1.13"]
# ///
"""Bounded search of the charged critical RG chart, not a CFT verifier."""

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.optimize._numdiff import approx_derivative

import noncommuting_running as running


def physical(parameters):
    result = np.asarray(parameters, dtype=float).copy()
    result[-1] = np.exp(result[-1])
    return result


def flow(parameters):
    point = physical(parameters)
    result = running.critical_chart_beta(point)
    result[-1] /= point[-1]
    return result


def solve_trial(index, start, max_evaluations):
    result = least_squares(
        flow, start,
        bounds=(np.r_[np.full(8, -80.0), np.log(0.05)],
                np.r_[np.full(8, 80.0), np.log(20.0)]),
        xtol=2e-11, ftol=2e-11, gtol=2e-11,
        max_nfev=max_evaluations,
    )
    point = physical(result.x)
    diagnostic = running.critical_chart_beta(point, diagnostics=True)
    scalar_keys = (
        "full_fixed_point_residual", "inverse_mass_residual",
        "projector_tangent_residual", "finite_invariant_residual",
    )
    record = {
        "trial": index,
        "start": physical(start).tolist(),
        "point": point.tolist(),
        "solver_status": int(result.status),
        "nfev": int(result.nfev),
        "chart_residual": float(np.linalg.norm(flow(result.x))),
        **{key: float(diagnostic[key]) for key in scalar_keys},
    }
    if record["full_fixed_point_residual"] < 1e-7:
        jacobian = approx_derivative(flow, result.x, method="3-point")
        eigenvalues = np.linalg.eigvals(jacobian)
        record["scaled_eigenvalues"] = sorted(
            [[float(item.real), float(item.imag)] for item in eigenvalues]
        )
        record["local_matrix_norm"] = float(np.linalg.norm(diagnostic["matrix"]))
    return record


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=160)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--seed", type=int, default=620)
    parser.add_argument("--max-nfev", type=int, default=250)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("critical-fixed-point.json"))
    args = parser.parse_args()
    generator = np.random.default_rng(args.seed)
    origin = np.r_[np.zeros(8), np.log(2.0)]
    starts = [origin]
    # The previously matched source point is an explicit seed, not a fixed point.
    tau = (np.sqrt(10) + np.sqrt(34)) / (6 * np.pi)
    starts.append(np.array([-1/(3*tau), 1/tau, 2/(3*tau), -4/(3*tau), 0, 0, 0, 0, np.log(2.0)]))
    while len(starts) < args.trials:
        scale = generator.choice([0.5, 2.0, 6.0, 15.0, 35.0])
        point = np.r_[np.clip(generator.normal(size=8) * scale, -70, 70),
                      generator.uniform(np.log(0.15), np.log(8.0))]
        starts.append(point)
    results = []
    roots = []

    def save():
        payload = {
            "scope": "Exploratory leading-1/N critical-chart zeros; not exhaustive or interval-certified, and not a CFT-spectrum calculation.",
            "seed": args.seed,
            "requested_trials": args.trials,
            "completed_trials": len(results),
            "max_nfev": args.max_nfev,
            "bounds": {"quartic": [-80, 80], "ratio": [0.05, 20]},
            "coordinate_order": ["p", "q", "s", "x", "u", "w", "H", "K", "c_over_d"],
            "roots": roots,
            "trials": sorted(results, key=lambda item: item["trial"]),
        }
        args.output.write_text(json.dumps(payload, indent=2) + "\n")

    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        futures = [executor.submit(solve_trial, i, start, args.max_nfev) for i, start in enumerate(starts)]
        for future in as_completed(futures):
            record = future.result()
            results.append(record)
            if record["full_fixed_point_residual"] < 1e-7 and not any(
                np.linalg.norm(np.asarray(record["point"]) - item["point"]) < 2e-4
                for item in roots
            ):
                roots.append(record)
                print("new root", np.array(record["point"]), "full residual", record["full_fixed_point_residual"], flush=True)
            if len(results) % 10 == 0 or len(results) == len(starts):
                save()
                print("completed", len(results), "distinct recorded roots", len(roots), flush=True)
    save()


if __name__ == "__main__":
    main()
