# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "sympy>=1.13"]
# ///
"""Bounded paired, charge-conjugation-preserving rank-one condensate search.

Uses the pre-existing RG root at trial 5. No RG or uncondensed-gap rescan.
Each run fixes the reduced condensate covariance to n n^T with |n|=1;
homogeneity then leaves the critical Hubbard amplitude free.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

import critical_moduli as cm
import noncommuting_running as nr


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--starts", type=int, default=24)
    parser.add_argument("--max-nfev", type=int, default=400)
    args = parser.parse_args()
    folder = Path(__file__).parent
    roots = json.loads((folder / "critical-fixed-point.json").read_text())["roots"]
    root = next(item for item in roots if item["trial"] == 5)
    point = np.asarray(root["point"])
    source, coupling_full, _, _, mass_data = cm.reduced_problem(point)
    coupling = cm.B_ODD.T @ coupling_full @ cm.B_EVEN
    projector, real = nr.critical_frame(point[8])[:2]
    rng = np.random.default_rng(935)
    records = []
    solutions = []
    for block in ((0, 2), (1, 3)):
        index = np.asarray(block)

        def data(parameters):
            h = parameters[:6]
            amplitude, angle = parameters[6:]
            n = np.zeros(4)
            n[index] = [np.cos(angle), np.sin(angle)]
            mass, tadpole, values, vectors = mass_data(h)
            condensate = np.einsum("i,aij,j->a", n, cm.T_LOCAL, n)
            gap = h - amplitude * source - coupling @ (condensate - tadpole / (4 * np.pi))
            kernel = (mass @ n)[index]
            return np.r_[gap, kernel], n, mass, values, vectors

        best = float("inf")
        found = 0
        for trial in range(args.starts):
            start = np.zeros(8)
            start[:6] = rng.normal(size=6) * np.exp(rng.uniform(-2, 1.5))
            start[6] = rng.uniform(-2, 2)
            start[7] = rng.uniform(-np.pi, np.pi)
            fit = least_squares(
                lambda parameters: data(parameters)[0], start,
                bounds=(np.r_[np.full(7, -100.), -np.pi], np.r_[np.full(7, 100.), np.pi]),
                max_nfev=args.max_nfev, xtol=2e-11, ftol=2e-11, gtol=2e-11,
            )
            residual, n, mass, values, vectors = data(fit.x)
            error = float(np.linalg.norm(residual))
            best = min(best, error)
            if error > 2e-8:
                continue
            found += 1
            covariance = np.outer(n, n)
            if any(np.linalg.norm(fit.x[:7] - np.array(old["mass_and_critical_amplitude"])) < 1e-5
                   and np.linalg.norm(covariance - np.array(old["reduced_condensate_covariance"])) < 1e-5
                   for old in solutions):
                continue
            sigma = cm.B_ODD @ fit.x[:6]
            mass8 = np.einsum("a,aij->ij", sigma, nr.T)
            covariance8 = np.zeros((8, 8))
            covariance8[:4, :4] = covariance8[4:, 4:] = covariance / np.sqrt(2)
            absolute8, _, _ = cm.spectral_absolute(mass8)
            condensate20 = np.einsum("aij,ji->a", nr.T, covariance8)
            tadpole20 = np.einsum("aij,ji->a", nr.T, absolute8)
            shifted = condensate20 - tadpole20 / (4 * np.pi)
            full_gap = sigma - fit.x[6] * real - coupling_full @ shifted
            critical_gap = projector @ shifted

            trace = float(np.sum(np.abs(values)))
            generator = vectors.T @ cm.ANGULAR @ vectors
            angular = 0.
            for i in range(4):
                for j in range(i + 1, 4):
                    denominator = abs(values[i]) + abs(values[j])
                    if denominator > 1e-9:
                        angular += (values[i] - values[j]) ** 2 * generator[i, j] ** 2 / denominator
            radial_norm = 1 + trace / (4 * np.pi)
            angular_norm = float(n @ np.diag([9., 9., 1., 1.]) @ n + angular / np.pi)
            # This is the radial/global-circle two-direction metric estimate;
            # extra massless vector orientations have not been minimized over.
            cone = angular_norm / radial_norm
            solution = {
                "real_component_block": list(block), "trial": trial,
                "mass_and_critical_amplitude": fit.x[:7].tolist(),
                "reduced_condensate_covariance": covariance.tolist(),
                "eigenmass_reduced_block": values.tolist(),
                "reduced_residual": error,
                "full_gap_residual": float(np.linalg.norm(full_gap)),
                "critical_constraint_residual": float(np.linalg.norm(critical_gap)),
                "full_kernel_residual": float(np.linalg.norm(mass8 @ covariance8)),
                "radial_metric_norm": radial_norm,
                "global_circle_metric_norm": angular_norm,
                "two_direction_cone_squared": cone,
                "two_direction_slope_estimate": float(1 / (2 * np.sqrt(cone))),
            }
            solutions.append(solution)
            print("New condensate", solution, flush=True)
        records.append({"block": list(block), "starts": args.starts, "converged_hits": found, "best_residual": best})
        print("Block summary", records[-1], flush=True)

    density = coupling_full[np.ix_([0, 1, 10, 11], [0, 1, 10, 11])]
    payload = {
        "scope": "Bounded leading-N paired rank-one, C-preserving condensate search only; not an exclusion of general vector condensates or a CFT spectrum calculation.",
        "input_rg_trial": 5, "seed": 935,
        "coordinate_bound": 100, "max_nfev": args.max_nfev,
        "density_block_eigenvalues": np.linalg.eigvalsh(density).tolist(),
        "density_block_determinant": float(np.linalg.det(density)),
        "search": records, "solutions": solutions,
    }
    (folder / "critical-condensate.json").write_text(json.dumps(payload, indent=2) + "\n")
    print("Saved critical-condensate.json", flush=True)


if __name__ == "__main__":
    main()
