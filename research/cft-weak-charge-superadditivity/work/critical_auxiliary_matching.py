# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "sympy>=1.13", "scipy>=1.14", "mpmath>=1.3"]
# ///
"""Full auxiliary matching at a previously saved critical moduli branch.

No RG zero, flat-gap search, or momentum quadrature is performed.
The normal auxiliaries use the leading Hubbard Hessian; its kernel is
fixed by the inverse-mass auxiliary polynomial. The zero-source constant
is evaluated by the existing divided-difference algebraic routine.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from mpmath import mp

import critical_moduli as cm
import noncommuting_running as nr
import sourced_matrix_algebraic as algebraic


def linear_matrix(mass, connection):
    count = len(mass)
    result = np.diag(1 / (48 * mass))
    for i in range(count):
        for j in range(count):
            for k in range(count):
                numerator = mass[i] * mass[j] + mass[k] * (mass[i] + mass[j]) - 3 * mass[k]**2
                denominator = 6 * (mass[i] + mass[j]) * (mass[i] + mass[k]) * (mass[j] + mass[k])
                result[i, j] += connection[i, k] * connection[k, j] * numerator / denominator
    return (result + result.T) / 2


def zero_source_constant(mass_block, generator, mu, digits):
    mp.dps = digits
    block = mp.matrix([[mp.mpf(repr(float(value))) for value in row] for row in mass_block])
    values, vectors = mp.eigsy(block)
    projectors = [vectors[:, i] * vectors[:, i].T for i in range(4)]
    angular = mp.mpf(repr(float(mu))) * mp.matrix(generator.tolist())
    result = algebraic.algebraic_coefficient(
        [values[i] for i in range(4)], projectors, angular, mp.mpf(0)
    )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trial", type=int, default=5)
    parser.add_argument("--solution", type=int, default=0)
    parser.add_argument("--digits", type=int, default=80)
    args = parser.parse_args()
    folder = Path(__file__).parent
    saved = json.loads((folder / "critical-moduli.json").read_text())
    record = next(item for item in saved["records"] if item["rg_trial"] == args.trial)
    branch = record["solutions"][args.solution]
    point = np.asarray(record["rg_point"])
    h = np.asarray(branch["mass_coordinates"])

    coupling = nr.critical_chart_matrix(point[:8], point[8])
    projector, real, imaginary = nr.critical_frame(point[8])[:3]
    coupling_values, coupling_vectors = np.linalg.eigh(coupling)
    retained = np.abs(coupling_values) > max(1e-9, 1e-10 * np.max(np.abs(coupling_values)))
    active = np.column_stack((real, imaginary, coupling_vectors[:, retained]))
    inverse = (coupling_vectors[:, retained] / coupling_values[retained]) @ coupling_vectors[:, retained].T
    basis = np.einsum("Ia,Iij->aij", active, nr.T)
    sigma = cm.B_ODD @ h
    hessian = np.einsum("I,Iij->ij", sigma, nr.T)
    zero = np.zeros((4, 4))
    generator = np.block([[cm.ANGULAR, zero], [zero, cm.ANGULAR]])
    signed, rotation = np.linalg.eigh(hessian)
    mass = np.abs(signed)
    angular = rotation.T @ generator @ rotation
    rotated_basis = np.einsum("ji,ajk,kl->ail", rotation, basis, rotation)
    divided = cm.absolute_divided_difference(signed)
    denominator = mass[:, None] + mass[None, :]

    commutator = angular * (signed[None, :] - signed[:, None])
    solution = commutator / denominator
    angular_coefficient = np.sum(commutator * solution) / 4
    mass_trace = np.sum(mass)
    mu_squared = mass_trace / (8 * angular_coefficient)
    mu = np.sqrt(mu_squared)
    gradient_angular = (
        solution @ angular - angular @ solution
        - divided * (solution @ solution)
    ) / 2
    gradient_cylinder = np.diag(np.sign(signed)) / 8 - mu_squared * gradient_angular
    shape_gradient = np.einsum("aij,ji->a", rotated_basis, gradient_cylinder)
    absolute_hessian = np.einsum(
        "aij,bij,ij->ab", rotated_basis, rotated_basis, divided
    )
    leading_hessian = -2 * np.pi * active.T @ inverse @ active - absolute_hessian / 2
    leading_hessian = (leading_hessian + leading_hessian.T) / 2
    values, vectors = np.linalg.eigh(leading_hessian)
    normal = np.abs(values) > 1e-7
    tangent = vectors[:, ~normal]
    normal_auxiliary = -vectors[:, normal] @ (
        (vectors[:, normal].T @ shape_gradient) / values[normal]
    )

    connection = mu * angular
    linear = linear_matrix(mass, connection)
    ell = np.einsum("ij,aij->a", linear, rotated_basis)
    quadratic = np.einsum(
        "aij,bij,ij->ab", rotated_basis, rotated_basis, 1 / denominator
    ) / 4
    tangent_rhs = tangent.T @ (ell - 2 * quadratic @ normal_auxiliary)
    tangent_auxiliary = np.linalg.solve(
        2 * tangent.T @ quadratic @ tangent, tangent_rhs
    )
    auxiliary = normal_auxiliary + tangent @ tangent_auxiliary
    shift_mass_basis = np.einsum("a,aij->ij", auxiliary, rotated_basis)
    shift_original = rotation @ shift_mass_basis @ rotation.T
    source_linear = float(ell @ auxiliary)
    source_quadratic = float(-auxiliary @ quadratic @ auxiliary)

    reference = zero_source_constant(hessian[:4, :4], cm.ANGULAR, mu, args.digits)
    zero_source_full = 2 * reference["B_single"]
    full_coefficient = zero_source_full + mp.mpf(repr(source_linear)) + mp.mpf(repr(source_quadratic))
    charge_coefficient = 4 * mp.mpf(repr(float(angular_coefficient * mu))) * full_coefficient
    output = {
        "scope": "Leading-N auxiliary and inverse-mass matching at an existing numerical RG and flat-gap root; no CFT or global minimum claim.",
        "rg_trial": args.trial,
        "solution_index": args.solution,
        "input_rg_point": point.tolist(),
        "active_auxiliary_dimension": int(active.shape[1]),
        "leading_hessian_nullity": int(tangent.shape[1]),
        "T_full": float(mass_trace),
        "G_full": float(angular_coefficient),
        "mu_theta": float(mu),
        "leading_slope_physical_charge": float(mu / 2),
        "normal_auxiliary_active": normal_auxiliary.tolist(),
        "tangent_auxiliary_coordinates": tangent_auxiliary.tolist(),
        "full_auxiliary_20": (active @ auxiliary).tolist(),
        "scalar_shift_original_basis": shift_original.tolist(),
        "scalar_shift_eigenvalues": np.linalg.eigvalsh(shift_original).tolist(),
        "source_linear_contribution": source_linear,
        "source_quadratic_contribution": source_quadratic,
        "zero_source_B_full": mp.nstr(zero_source_full, 60),
        "B_full": mp.nstr(full_coefficient, 60),
        "inverse_charge_coefficient_per_N_squared": mp.nstr(charge_coefficient, 60),
        "residual": {
            "leading_scale": float(mass_trace / 8 - mu_squared * angular_coefficient),
            "leading_auxiliary_shape": float(np.linalg.norm(leading_hessian @ auxiliary + shape_gradient)),
            "shape_gradient_tangent": float(np.linalg.norm(tangent.T @ shape_gradient)),
            "subleading_tangent_auxiliary": float(np.linalg.norm(tangent.T @ (ell - 2 * quadratic @ auxiliary))),
            "parity_mass_pairing": float(np.linalg.norm(hessian[:4, :4] + hessian[4:, 4:])),
            "active_orthonormality": float(np.linalg.norm(active.T @ active - np.eye(active.shape[1]))),
        },
        "precision_scope": "Mass/root data and auxiliary solves use the saved double-precision roots; only divided-difference evaluation uses the stated high precision.",
        "algebraic_arithmetic_digits": args.digits,
    }
    path = folder / f"critical-auxiliary-trial-{args.trial}.json"
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
