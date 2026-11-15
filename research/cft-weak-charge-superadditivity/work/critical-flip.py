# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Parity-double the saved resonant saddle and add an aligned charged flip.

The saved single-copy determinant is reused. Only the new flip, constrained
mass space, Hessian, and auxiliary equations are calculated. The input
matrix is rounded to 55 significant digits, so residuals are limited by
that artifact precision. No RG fixed point or global phase claim is made.
"""

import argparse
import json
from pathlib import Path

from mpmath import mp

from critical_sign_resonance import basis_data, inner


def magnitude(matrix):
    return max(abs(value) for value in matrix)


def encoded(matrix, digits=45):
    if matrix.cols == 1:
        return [mp.nstr(value, digits) for value in matrix]
    return [[mp.nstr(matrix[i, j], digits) for j in range(matrix.cols)]
            for i in range(matrix.rows)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--flip-mode", choices=("aligned", "self1"), default="aligned")
    parser.add_argument("--channel", choices=("q2", "q4"), default="q2")
    args = parser.parse_args()
    if args.channel == "q4" and args.flip_mode != "aligned":
        parser.error("The self1 projection belongs to channel q2.")
    mp.dps = 65
    folder = Path(__file__).resolve().parent
    source = json.loads((folder / "critical-sign-resonance.json").read_text())
    old = source["construction"]
    labels = old["basis_label"]
    lookup = {label: index for index, label in enumerate(labels)}
    basis = [basis_data()[label][1] for label in labels]
    tree = mp.matrix(old["tree_K_hat"])
    coordinate = mp.matrix(old["coordinate"])
    auxiliary = mp.matrix(old["auxiliary"])
    hessian = sum((coordinate[i] * basis[i] for i in range(21)), mp.zeros(6))
    signed, rotation = mp.eigsy(hessian)
    masses = [abs(value) for value in signed]
    rotated = [rotation.T * matrix * rotation for matrix in basis]
    generator = mp.zeros(6)
    for flavor, weight in enumerate((1, 2, 3)):
        generator[2 * flavor, 2 * flavor + 1] = -weight
        generator[2 * flavor + 1, 2 * flavor] = weight
    orbit_matrix = generator * hessian - hessian * generator
    orbit = mp.matrix([inner(matrix, orbit_matrix) for matrix in basis])
    eta = mp.matrix(6)
    for i in range(6):
        for j in range(6):
            eta[i, j] = mp.sign(signed[i]) if i == j else (
                (masses[i] - masses[j]) / (signed[i] - signed[j]))
    loop_hessian = mp.matrix(21)
    quadratic = mp.matrix(21)
    for i in range(21):
        for j in range(21):
            loop_hessian[i, j] = sum(
                rotated[i][r, s] * rotated[j][r, s] * eta[r, s] / 2
                for r in range(6) for s in range(6))
            quadratic[i, j] = sum(
                rotated[i][r, s] * rotated[j][r, s] /
                (4 * (masses[r] + masses[s]))
                for r in range(6) for s in range(6))
    flat = tree - loop_hessian
    mu_squared = mp.mpf(1) / 12
    potential_gradient = mp.zeros(21, 1)
    for flavor, weight in enumerate((1, 2, 3), start=1):
        potential_gradient[lookup[f"self{flavor}R"]] = (
            mp.mpf(1) / 4 - mu_squared * weight**2) / mp.sqrt(2)

    # One real row in a resonant multiplicity space and its phase partner.
    channel_names = ("self1", "diff13") if args.channel == "q2" else ("self2", "sum13")
    first = lookup[channel_names[0] + "R"]
    second = lookup[channel_names[1] + "R"]
    if args.flip_mode == "aligned":
        line = mp.matrix([-auxiliary[second], auxiliary[first]])
        line /= mp.norm(line)
    else:
        line = mp.matrix([1, 0])
    flip = mp.zeros(2, 21)
    for phase, suffix in enumerate(("R", "I")):
        flip[phase, lookup[channel_names[0] + suffix]] = line[0]
        flip[phase, lookup[channel_names[1] + suffix]] = line[1]
    tangent = mp.matrix(21, 2)
    for i in range(21):
        tangent[i, 0] = coordinate[i]
        tangent[i, 1] = orbit[i]
    tangent_flip = flip * tangent
    seed_auxiliary = auxiliary.copy()
    tangent_shift = tangent * tangent_flip**-1 * flip * seed_auxiliary
    auxiliary -= tangent_shift
    penalty_single = (tangent_shift.T * quadratic * tangent_shift)[0]

    # V is an explicit orthonormal basis for ker C, dim 19.
    removed = {lookup[name + suffix] for name in channel_names for suffix in ("R", "I")}
    columns = []
    for index in range(21):
        if index not in removed:
            column = mp.zeros(21, 1)
            column[index] = 1
            columns.append(column)
    for suffix in ("R", "I"):
        column = mp.zeros(21, 1)
        column[lookup[channel_names[0] + suffix]] = -line[1]
        column[lookup[channel_names[1] + suffix]] = line[0]
        columns.append(column)
    null_basis = mp.matrix(21, 19)
    for j, column in enumerate(columns):
        for i in range(21):
            null_basis[i, j] = column[i]

    # In even/odd variables (a=(sigma+-sigma-)/sqrt2,
    # b=(sigma++sigma-)/sqrt2), the full44 Hessian is off-diagonal
    # with map [M; sqrt2 C]: R21 -> R23.
    full_gram = flat.T * flat + 2 * flip.T * flip
    full_squares = mp.eigsy(full_gram, eigvals_only=True)
    # Eliminate X: C b=0, leaving a21 plus b19 =40 active mass directions.
    reduced_map = flat * null_basis
    reduced_squares = mp.eigsy(reduced_map.T * reduced_map, eigvals_only=True)
    tree_map = tree * null_basis
    tree_squares = mp.eigsy(tree_map.T * tree_map, eigvals_only=True)
    reduced_metric = mp.zeros(40)
    for i in range(21):
        for j in range(21):
            reduced_metric[i, j] = quadratic[i, j]
    b_metric = null_basis.T * quadratic * null_basis
    for i in range(19):
        for j in range(19):
            reduced_metric[21 + i, 21 + j] = b_metric[i, j]
    metric_spectrum = mp.eigsy(reduced_metric, eigvals_only=True)

    # All new full auxiliary equations, including the tangent shift forced
    # by a non-aligned flip. F+=F-=Fbar, FX=0.
    shape_residual = max(magnitude(flat * auxiliary + potential_gradient),
                         magnitude(2 * flip * auxiliary))
    reduced_gradient = mp.matrix(40, 1)
    projected_auxiliary = mp.sqrt(2) * null_basis.T * auxiliary
    # Gradient parity: V0(H)+V0(-H) varies only along the even a coordinate.
    for i in range(21):
        reduced_gradient[i] = mp.sqrt(2) * potential_gradient[i]
    reduced_shape = mp.matrix(40, 1)
    projected_shape = reduced_map * projected_auxiliary
    for i in range(21):
        reduced_shape[i] = projected_shape[i] + reduced_gradient[i]

    # Full zero-shift and source terms double because H -> -H leaves B(D)
    # unchanged. A non-aligned flip subtracts the exact tangent penalty.
    b_single = mp.mpf(source["B_constructed_saddle"])
    b_total = 2 * (b_single - penalty_single)
    angular_total = 2 * mp.mpf(source["G"])
    charge_coefficient = 2 * angular_total * mp.sqrt(mu_squared) * b_total
    critical_direction = tree**-1 * flip.T
    tangent_pairing = coordinate.T * quadratic * coordinate
    output = {
        "scope": (
            "Symmetry-protected local planar flat branch with positive matched "
            "coefficient. Full44 Lagrange-multiplier Hessian and physical40 active "
            "mass restriction are distinguished. No finite-N fixed point, global "
            "phase dominance, anomaly-free time reversal, or CFT counterexample "
            "is asserted."),
        "input": "critical-sign-resonance.json (55-digit Khat and coordinates)",
        "normalization": "N heavy vectors per copy; twelve real heavy fields per vector.",
        "flip": {
            "mode": args.flip_mode,
            "charge": 2 if args.channel == "q2" else 4,
            "multiplicity_label": list(channel_names),
            "unit_multiplicity_row": encoded(line),
            "C_hat_rows": encoded(flip),
            "tree_term": "Wflip/N = X^T C_hat (sigma+ + sigma-) / (4*pi)",
            "seed_auxiliary_projection": encoded(flip * seed_auxiliary),
            "annihilates_matched_auxiliary_residual": mp.nstr(magnitude(flip * auxiliary), 8),
            "radial_circle_pairing": encoded(tangent_flip),
            "pairing_determinant": mp.nstr(mp.det(tangent_flip), 45),
            "critical_mass_direction_Khat_inverse_Ctranspose": encoded(critical_direction),
        },
        "symmetry": {
            "odd_R": "sigma+ -> -sigma-; sigma- -> -sigma+; v+ <-> v-; X -> X",
            "circle_relation": "Commutes with real circle rotations; antiunitary symmetry reverses physical Q.",
            "full_singlet_parity_count": {"even": 23, "odd": 21},
            "physical_mass_parity_count": {"even": 21, "odd": 19},
        },
        "full44_hessian": {
            "kernel_dimension": 2,
            "kernel_form": "(z,-z,0), z in span(y,[J,H])",
            "minimum_nonzero_absolute_eigenvalue": mp.nstr(mp.sqrt(min(full_squares)), 35),
            "positive_eigenvalue_square": encoded(full_squares),
        },
        "physical40_hessian": {
            "kernel_dimension": 2,
            "constraint": "C_hat(sigma+ + sigma-)=0",
            "minimum_nonzero_absolute_eigenvalue": mp.nstr(mp.sqrt(min(reduced_squares)), 35),
            "positive_eigenvalue_square": encoded(reduced_squares),
            "minimum_induced_Q_eigenvalue": mp.nstr(min(metric_spectrum), 35),
            "tree_kernel_dimension": 2,
            "tree_minimum_nonzero_absolute_eigenvalue": mp.nstr(mp.sqrt(min(tree_squares)), 35),
            "orthonormal_constraint_basis_residual": mp.nstr(max(
                magnitude(null_basis.T * null_basis - mp.eye(19)),
                magnitude(flip * null_basis)), 8),
        },
        "auxiliary": {
            "F_plus_equals_F_minus": encoded(auxiliary),
            "tangent_shift_from_seed": encoded(tangent_shift),
            "tangent_penalty_single": mp.nstr(penalty_single, 45),
            "F_X": ["0", "0"],
            "full_shape_residual": mp.nstr(shape_residual, 8),
            "physical_shape_residual": mp.nstr(magnitude(reduced_shape), 8),
            "tangent_stationarity_reason": (
                "The two tangent variations are deltaF+=-deltaF-, so equal "
                "copy gradients cancel exactly. The sum is fixed by C F=0."),
        },
        "coefficient": {
            "B0_total": mp.nstr(2 * mp.mpf(source["B0"]), 45),
            "auxiliary_linear_total": mp.nstr(
                2 * mp.mpf(source["auxiliary_linear"]) -
                4 * (seed_auxiliary.T * quadratic * tangent_shift)[0], 45),
            "auxiliary_quadratic_total": mp.nstr(
                -2 * (auxiliary.T * quadratic * auxiliary)[0], 45),
            "B_total": mp.nstr(b_total, 45),
            "G_total": mp.nstr(angular_total, 45),
            "T_total": mp.nstr(2 * mp.mpf(source["T"]), 45),
            "mu_squared": "1/12",
            "inverse_charge_coefficient_per_N_squared": mp.nstr(charge_coefficient, 45),
            "condensate_charge_gcd": 2,
            "signed_mass_trace": "0 exactly by +/- pairing",
        },
        "diagnostic": {
            "single_radial_Q": mp.nstr(tangent_pairing[0], 35),
            "radial_flat_kernel_residual": mp.nstr(magnitude(flat * coordinate), 8),
            "circle_flat_kernel_residual": mp.nstr(magnitude(flat * orbit), 8),
        },
    }
    if args.channel == "q4":
        name = "critical-flip-q4.json"
    else:
        name = "critical-flip.json" if args.flip_mode == "aligned" else "critical-flip-self1.json"
    destination = folder / name
    destination.write_text(json.dumps(output, indent=2) + "\n")
    compact = {
        "artifact": str(destination),
        "flip_row": output["flip"]["unit_multiplicity_row"],
        "flip_tangent_determinant": output["flip"]["pairing_determinant"],
        "full_minimum_gap": output["full44_hessian"]["minimum_nonzero_absolute_eigenvalue"],
        "physical_minimum_gap": output["physical40_hessian"]["minimum_nonzero_absolute_eigenvalue"],
        "minimum_Q": output["physical40_hessian"]["minimum_induced_Q_eigenvalue"],
        "shape_residual": output["auxiliary"]["full_shape_residual"],
        "coefficient": output["coefficient"],
    }
    print(json.dumps(compact, indent=2))


if __name__ == "__main__":
    main()
