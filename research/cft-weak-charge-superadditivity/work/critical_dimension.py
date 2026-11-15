# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "sympy>=1.13"]
# ///
"""Hubbard and vector anomalous dimensions at supplied critical RG zeros.

No RG or gap root search is performed. All anomalous matrices are multiplied
by pi**2*N; their eigenvalues correct the leading scalar dimensions.
"""

import json
from pathlib import Path

import numpy as np

import noncommuting_running as nr


def active_space(matrix, projector):
    values, vectors = np.linalg.eigh(matrix)
    retained = np.abs(values) > max(1e-9, 1e-10 * np.max(np.abs(values)))
    inverse = (vectors[:, retained] / values[retained]) @ vectors[:, retained].T
    pe, pv = np.linalg.eigh(projector)
    frame = np.column_stack((pv[:, pe > .5], vectors[:, retained]))
    return frame, inverse


def physical_spectrum(anomalous, metric):
    """Primary rows normalized by their positive nonlocal two-point metric."""
    values, vectors = np.linalg.eigh(metric)
    retained = values > max(1e-10, 1e-10 * np.max(values))
    square = vectors[:, retained] * np.sqrt(values[retained])
    inverse_square = (vectors[:, retained] / np.sqrt(values[retained])).T
    whitened = inverse_square @ anomalous @ square
    residual = float(np.linalg.norm(whitened - whitened.T))
    dimensions, eigenvectors = np.linalg.eigh((whitened + whitened.T) / 2)
    rows = eigenvectors.T @ inverse_square
    return {
        "anomalous_eigenvalues": dimensions.tolist(),
        "primary_rows": rows.tolist(),
        "metric_eigenvalues": values[retained].tolist(),
        "whitened_self_adjoint_residual": residual,
    }


def anomalous_data(point):
    ratio = point[8]
    matrix = nr.critical_chart_matrix(point[:8], ratio)
    projector = nr.critical_frame(ratio)[0]
    frame, inverse = active_space(matrix, projector)
    active = frame @ frame.T
    even, finite_odd = nr.chain(matrix)
    odd = finite_odd + 8 * projector
    leg = nr.jordan_pair(odd, nr.IDENTITY)
    mixed = nr.jordan_pair(even, odd)
    difference = nr.jordan_pair(even, even) - nr.jordan_pair(odd, odd)
    mass_kernel = leg + difference / 8
    anomalous = -active @ (mass_kernel + mixed @ inverse) @ active
    three_point_real_kernel = mass_kernel @ inverse / 2 - mixed / 32
    three_point_odd_kernel = (mass_kernel + mixed @ inverse) / 8
    three_point_real = active @ (even @ three_point_real_kernel - odd @ three_point_odd_kernel) @ active
    three_point_odd = active @ (even @ three_point_odd_kernel + odd @ three_point_real_kernel) @ active
    vector_anomalous = np.einsum("ab,aij,bjk->ik", odd, nr.T, nr.T, optimize=True) / 4
    self_energy_odd = (
        even @ mixed @ odd + odd @ mixed @ even
    ) / 16 - (even @ mass_kernel @ even - odd @ mass_kernel @ odd) / 4
    ward = active @ (
        anomalous @ odd + odd @ anomalous.T + self_energy_odd
    ) @ active
    charge_real = np.zeros((20, 2))
    for column, channel in enumerate((4, 8)):
        charge_real[channel, column] = 1 / np.sqrt(2)
        charge_real[channel + 10, column] = -1 / np.sqrt(2)
    reduced = charge_real.T @ anomalous @ charge_real
    reduced_metric = charge_real.T @ odd @ charge_real
    pure_critical = np.array([ratio, np.sqrt(2)]) / np.sqrt(ratio**2 + 2)
    charged_spectrum = physical_spectrum(reduced, reduced_metric)
    active_spectrum = physical_spectrum(frame.T @ anomalous @ frame, frame.T @ odd @ frame)
    return {
        "point": np.asarray(point).tolist(),
        "active_dimension": int(frame.shape[1]),
        "vector_anomalous_diagonal": np.diag(vector_anomalous).tolist(),
        "vector_offdiagonal_residual": float(np.linalg.norm(vector_anomalous - np.diag(np.diag(vector_anomalous)))),
        "active_hubbard_spectrum": active_spectrum,
        "charge_two_even_anomalous": reduced.tolist(),
        "charge_two_even_two_point_metric": reduced_metric.tolist(),
        "charge_two_even_spectrum": charged_spectrum,
        "primary_vev_at_pure_critical_source": (np.asarray(charged_spectrum["primary_rows"]) @ pure_critical).tolist(),
        "charge_two_sector_invariance_residual": float(np.linalg.norm(anomalous @ charge_real - charge_real @ reduced)),
        "nonlocal_two_point_ward_residual": float(np.linalg.norm(ward)),
        "three_point_locality_residual": float(np.linalg.norm(three_point_odd)),
        "three_point_formula_residual": float(np.linalg.norm(three_point_real - anomalous)),
        "two_point_self_adjoint_residual": float(np.linalg.norm(anomalous @ odd - odd @ anomalous.T)),
    }


def main():
    folder = Path(__file__).parent
    roots = json.loads((folder / "critical-fixed-point.json").read_text())["roots"]
    records = []
    for root in roots:
        if root["trial"] not in (0, 5, 25):
            continue
        record = anomalous_data(np.asarray(root["point"], dtype=float))
        record["rg_trial"] = root["trial"]
        records.append(record)
        print("Trial", root["trial"], "vector", record["vector_anomalous_diagonal"][:4], flush=True)
        print("Charged even eigenvalues", record["charge_two_even_spectrum"]["anomalous_eigenvalues"], flush=True)
        print("Nonlocal Ward residual", record["nonlocal_two_point_ward_residual"], flush=True)
    payload = {
        "scope": "Leading-1/N scalar anomalous dimensions from dressed Hubbard two/three-point functions at supplied critical RG roots; no finite-N existence proof.",
        "normalization": "hat_gamma=pi^2*N*gamma; vector leading dimension1/2, Hubbard leading dimension1",
        "records": records,
    }
    (folder / "critical-dimension.json").write_text(json.dumps(payload, indent=2) + "\n")


if __name__ == "__main__":
    main()
