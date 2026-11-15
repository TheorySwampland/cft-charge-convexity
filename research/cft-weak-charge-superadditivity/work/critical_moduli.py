# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "sympy>=1.13"]
# ///
"""Bounded leading-N flat-gap solves at pre-existing critical RG roots.

No beta-function root search is performed. The ansatz preserves time reversal
and charge conjugation after choosing the critical charged mass real.
"""

import json
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

import noncommuting_running as nr

REAL_CHANNEL = np.array([0, 1, 2, 4, 6, 8])
T_LOCAL = nr.T[REAL_CHANNEL, :4, :4]
B_ODD = np.zeros((20, 6))
B_EVEN = np.zeros((20, 6))
for column, channel in enumerate(REAL_CHANNEL):
    B_ODD[channel, column] = B_EVEN[channel, column] = 1 / np.sqrt(2)
    B_ODD[channel + 10, column] = -1 / np.sqrt(2)
    B_EVEN[channel + 10, column] = 1 / np.sqrt(2)
ANGULAR = np.array([
    [0, -1.5, 0, 0], [1.5, 0, 0, 0],
    [0, 0, 0, -.5], [0, 0, .5, 0],
])


def spectral_absolute(matrix):
    values, vectors = np.linalg.eigh(matrix)
    return (vectors * np.abs(values)) @ vectors.T, values, vectors


def absolute_divided_difference(values):
    answer = np.empty((len(values), len(values)))
    for i, left in enumerate(values):
        for j, right in enumerate(values):
            if abs(left - right) < 1e-10:
                answer[i, j] = np.sign((left + right) / 2)
            else:
                answer[i, j] = (abs(left) - abs(right)) / (left - right)
    return answer


def reduced_problem(point):
    ratio = point[8]
    matrix = nr.critical_chart_matrix(point[:8], ratio)
    source = np.zeros(6)
    source[3] = ratio / np.sqrt(ratio**2 + 2)
    source[5] = np.sqrt(2) / np.sqrt(ratio**2 + 2)
    coupling = B_ODD.T @ matrix @ B_EVEN

    def data(h):
        mass = np.einsum("a,aij->ij", h, T_LOCAL)
        absolute, eigenvalues, eigenvectors = spectral_absolute(mass)
        tadpole = np.einsum("aij,ji->a", T_LOCAL, absolute)
        return mass, tadpole, eigenvalues, eigenvectors

    def residual(h):
        return h - source + coupling @ data(h)[1] / (4 * np.pi)

    def jacobian(h):
        _, _, eigenvalues, eigenvectors = data(h)
        rotated = np.einsum("ji,ajk,kl->ail", eigenvectors, T_LOCAL, eigenvectors)
        divided = absolute_divided_difference(eigenvalues)
        derivative = np.einsum("aij,bij,ij->ab", rotated, rotated, divided)
        return np.eye(6) + coupling @ derivative / (4 * np.pi)

    return source, matrix, residual, jacobian, data


def full_gap_and_hessian(h, matrix, ratio):
    sigma = B_ODD @ h
    mass = np.einsum("a,aij->ij", sigma, nr.T)
    absolute, eigenvalues, eigenvectors = spectral_absolute(mass)
    tadpole = np.einsum("aij,ji->a", nr.T, absolute)
    frame = nr.critical_frame(ratio)
    projector, real, imaginary = frame[:3]
    gap = sigma - real + matrix @ tadpole / (4 * np.pi)
    critical_gap = projector @ tadpole
    ge, gv = np.linalg.eigh(matrix)
    retained = np.abs(ge) > max(1e-9, 1e-10 * np.max(np.abs(ge)))
    active = np.column_stack((real, imaginary, gv[:, retained]))
    inverse = (gv[:, retained] / ge[retained]) @ gv[:, retained].T
    rotated = np.einsum("ji,ajk,kl->ail", eigenvectors, nr.T, eigenvectors)
    divided = absolute_divided_difference(eigenvalues)
    derivative = np.einsum("aij,bij,ij->ab", rotated, rotated, divided)
    hessian = active.T @ (-inverse / 2 - derivative / (8 * np.pi)) @ active
    hessian_eigenvalues = np.linalg.eigvalsh((hessian + hessian.T) / 2)
    return {
        "full_gap_residual": float(np.linalg.norm(gap)),
        "critical_gap_residual": float(np.linalg.norm(critical_gap)),
        "active_auxiliary_dimension": int(active.shape[1]),
        "superpotential_hessian_eigenvalues": hessian_eigenvalues.tolist(),
        "hessian_null_count_absolute_1e-7": int(np.count_nonzero(np.abs(hessian_eigenvalues) < 1e-7)),
        "finite_coupling_eigenvalues_retained": ge[retained].tolist(),
    }


def solution_data(h, matrix, ratio, data, jacobian):
    mass, tadpole, eigenvalues, eigenvectors = data(h)
    generator = eigenvectors.T @ ANGULAR @ eigenvectors
    trace = np.sum(np.abs(eigenvalues))
    angular = 0.
    for i in range(4):
        for j in range(i + 1, 4):
            denominator = abs(eigenvalues[i]) + abs(eigenvalues[j])
            if denominator > 1e-12:
                angular += (eigenvalues[i] - eigenvalues[j])**2 / denominator * generator[i, j]**2
    cone = angular / trace
    result = {
        "mass_coordinates": h.tolist(),
        "eigenmass_one_reduced_block": eigenvalues.tolist(),
        "minimal_absolute_eigenmass": float(np.min(np.abs(eigenvalues))),
        "trace_absolute_mass": float(trace),
        "cone_coefficient": float(cone),
        "leading_dimension_per_physical_charge": float(1 / (4 * np.sqrt(cone))) if cone > 0 else None,
        "fixed_critical_amplitude_jacobian_singular_values": np.linalg.svd(jacobian(h), compute_uv=False).tolist(),
    }
    result.update(full_gap_and_hessian(h, matrix, ratio))
    return result


def main():
    folder = Path(__file__).parent
    source_path = folder / "critical-fixed-point.json"
    roots = json.loads(source_path.read_text())["roots"]
    generator = np.random.default_rng(930)
    bound = 300.
    random_trials = 36
    records = []
    for index, root in enumerate(roots):
        point = np.asarray(root["point"], dtype=float)
        source, matrix, residual, jacobian, data = reduced_problem(point)
        starts = [source]
        for i in range(6):
            for sign in (-1, 1):
                start = source.copy()
                start[i] += sign * 3
                starts.append(start)
        for _ in range(random_trials):
            start = source + generator.normal(size=6) * np.exp(generator.uniform(-2, 3))
            starts.append(np.clip(start, -.9 * bound, .9 * bound))
        solutions = []
        best = float("inf")
        for start in starts:
            fit = least_squares(
                residual, start, jac=jacobian, bounds=(-bound, bound),
                max_nfev=400, xtol=1e-11, ftol=1e-11, gtol=1e-11,
            )
            error = np.linalg.norm(residual(fit.x))
            best = min(best, error)
            if error > 1e-8:
                continue
            if any(np.linalg.norm(fit.x - np.array(old["mass_coordinates"])) < 1e-5 for old in solutions):
                continue
            record = solution_data(fit.x, matrix, point[8], data, jacobian)
            record["reduced_gap_residual"] = float(error)
            solutions.append(record)
        record = {
            "root_index": index, "rg_trial": root["trial"], "rg_point": point.tolist(),
            "pure_phi_gap_residual": float(np.linalg.norm(residual(source))),
            "starts": len(starts), "best_reduced_residual": float(best), "solutions": solutions,
        }
        records.append(record)
        print("RG root", index, "trial", root["trial"], "solutions", len(solutions),
              "best", best, "cone", [round(s["cone_coefficient"], 8) for s in solutions], flush=True)
    payload = {
        "scope": "Bounded leading-N flat TR+C-invariant gap solutions at supplied numerical RG roots; no beta rescan, no global uniqueness or CFT-spectrum certification.",
        "input": source_path.name, "seed": 930, "coordinate_bound": bound,
        "random_starts_per_root": random_trials, "max_nfev": 400,
        "mass_coordinate_order": ["P", "C", "Ur", "Vr", "Wr", "Zr"],
        "normalization": "unit real critical projection, M8=diag(H4,-H4)/sqrt(2)",
        "records": records,
    }
    destination = folder / "critical-moduli.json"
    destination.write_text(json.dumps(payload, indent=2) + "\n")
    print("Saved", destination, flush=True)


if __name__ == "__main__":
    main()
