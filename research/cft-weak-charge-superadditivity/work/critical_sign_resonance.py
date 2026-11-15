# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Directed six-heavy-field inverse design using circle compatibility.

The heavy weights are (1,2,3). Only the real cross13 difference and sum
channels condense, alongside three neutral and three self-pairing channels.
At fixed H, compatibility of a symmetric invariant Hubbard coupling gives
linear constraints on the allowed auxiliary matrix. This script computes
the corresponding concave-quadratic upper bound on the inverse-mass
coefficient. It does not infer a CFT or an actual Hubbard saddle merely
from a positive upper bound.

With --construct, an invariant coupling attaining the optimized auxiliary
is built and its full 21-dimensional gap, shape, kernel, and tangent
equations are evaluated. This is an unprotected tuned planar flat branch:
algebraic conjugation invariance is not an established physical odd-R or
time-reversal symmetry. All six heavy real fields are counted once.
"""

import argparse
import json
from pathlib import Path

from mpmath import mp

from sourced_matrix_algebraic import make_kernel


def trace(matrix):
    return sum(matrix[i, i] for i in range(matrix.rows))


def inner(left, right):
    return sum(left[i, j] * right[i, j] for i in range(left.rows) for j in range(left.cols))


def basis_data():
    basis = {}
    for flavor in range(3):
        start = 2 * flavor
        neutral = mp.zeros(6)
        real = mp.zeros(6)
        imaginary = mp.zeros(6)
        neutral[start, start] = neutral[start + 1, start + 1] = 1 / mp.sqrt(2)
        real[start, start], real[start + 1, start + 1] = 1 / mp.sqrt(2), -1 / mp.sqrt(2)
        imaginary[start, start + 1] = imaginary[start + 1, start] = 1 / mp.sqrt(2)
        basis[f"n{flavor + 1}"] = (0, neutral)
        basis[f"self{flavor + 1}R"] = (2 * (flavor + 1), real)
        basis[f"self{flavor + 1}I"] = (2 * (flavor + 1), imaginary)
    for first, second in ((0, 1), (0, 2), (1, 2)):
        for kind, real2, imaginary2, charge in (
            ("diff", mp.eye(2), mp.matrix([[0, 1], [-1, 0]]), second - first),
            ("sum", mp.diag([1, -1]), mp.matrix([[0, 1], [1, 0]]), first + second + 2),
        ):
            for suffix, block in (("R", real2), ("I", imaginary2)):
                matrix = mp.zeros(6)
                for i in range(2):
                    for j in range(2):
                        matrix[2 * first + i, 2 * second + j] = block[i, j] / 2
                        matrix[2 * second + j, 2 * first + i] = block[i, j] / 2
                basis[f"{kind}{first + 1}{second + 1}{suffix}"] = (charge, matrix)
    return basis


def determinant_data(h, connection):
    n = len(h)
    masses = [abs(value) for value in h]
    kernel, _ = make_kernel(masses)
    connection_squared = connection**2
    continuum = mp.mpf(0)
    for i in range(n):
        for j in range(n):
            continuum -= connection_squared[i, j] * connection_squared[j, i] * kernel(0, i, j) / 2
            for k in range(n):
                continuum += mp.mpf(4) / 3 * connection[i, j] * connection[j, k] * connection_squared[k, i] * kernel(1, i, j, k)
                for ell in range(n):
                    loop = connection[i, j] * connection[j, k] * connection[k, ell] * connection[ell, i]
                    if not loop:
                        continue
                    continuum += loop * (
                        -mp.mpf(5) / 6 * kernel(2, i, j, k, ell)
                        + (mp.mpf(2) / 3 * h[i] * h[j] - h[i] * h[k]) * kernel(1, i, j, k, ell)
                        + h[i] * h[j] * h[k] * h[ell] * kernel(0, i, j, k, ell) / 2
                    )
    endpoint = -sum(1 / mass for mass in masses) / 128
    for i in range(n):
        for j in range(i + 1, n):
            mi, mj = masses[i], masses[j]
            endpoint += connection[i, j] ** 2 * (
                -(mi - mj) ** 2 / (48 * mi * mj * (mi + mj))
                + (1 - mp.sign(h[i] * h[j])) / (12 * (mi + mj))
            )
    linear = mp.matrix(n)
    for i, mi in enumerate(masses):
        for j, mj in enumerate(masses):
            linear[i, j] = 1 / (48 * mi) if i == j else 0
            for k, mk in enumerate(masses):
                linear[i, j] += connection[i, k] * connection[k, j] * (
                    mi * mj + mk * (mi + mj) - 3 * mk**2
                ) / (6 * (mi + mj) * (mi + mk) * (mj + mk))
    return continuum + endpoint, linear, masses


def construct_coupling(data, labels, coordinate, auxiliary, gap_rhs, absolute_derivative,
                       gradient, hessian, eigenbasis, signed_mass, generator,
                       mu_squared, linear, neutral_normal):
    """Extend the two-vector interpolation to invariant symmetric K blocks."""
    groups = {0: [0, 1, 2], 2: [3, 4], 4: [5, 6], 6: [7]}
    shape_target = absolute_derivative * auxiliary - gradient
    blocks = {}
    interpolation_residual = mp.mpf(0)
    for charge, indices in groups.items():
        dimension = len(indices)
        y = mp.matrix([coordinate[index] for index in indices])
        f = mp.matrix([auxiliary[index] for index in indices])
        z = mp.matrix([gap_rhs[index] for index in indices])
        w = mp.matrix([shape_target[index] for index in indices])
        if dimension == 1:
            block = mp.matrix([[z[0] / y[0]]])
        else:
            inputs = mp.matrix(dimension, 2)
            targets = mp.matrix(dimension, 2)
            for row in range(dimension):
                inputs[row, 0], inputs[row, 1] = y[row], f[row]
                targets[row, 0], targets[row, 1] = z[row], w[row]
            inverse = (inputs.T * inputs)**-1 * inputs.T
            block = targets * inverse + inverse.T * targets.T - inverse.T * (inputs.T * targets) * inverse
            if charge == 0:
                block += neutral_normal * (mp.eye(dimension) - inputs * inverse)
            block = (block + block.T) / 2
        blocks[charge] = block
        interpolation_residual = max(interpolation_residual, *(abs(value) for value in block * y - z), *(abs(value) for value in block * f - w))

    charged_labels = {
        1: ["diff12", "diff23"], 2: ["self1", "diff13"],
        3: ["sum12"], 4: ["self2", "sum13"],
        5: ["sum23"], 6: ["self3"],
    }
    full_labels = ["n1", "n2", "n3"]
    for charge in range(1, 7):
        for name in charged_labels[charge]:
            full_labels.extend([name + "R", name + "I"])
    lookup = {label: index for index, label in enumerate(full_labels)}
    tree = mp.zeros(21)
    for i in range(3):
        for j in range(3):
            tree[i, j] = blocks[0][i, j]
    for charge in range(1, 7):
        block = blocks.get(charge, mp.eye(len(charged_labels[charge])))
        for parity in ("R", "I"):
            for i, first in enumerate(charged_labels[charge]):
                for j, second in enumerate(charged_labels[charge]):
                    tree[lookup[first + parity], lookup[second + parity]] = block[i, j]
    full_basis = [data[label][1] for label in full_labels]
    rotated = [eigenbasis.T * matrix * eigenbasis for matrix in full_basis]
    masses = [abs(value) for value in signed_mass]
    eta = mp.matrix(6)
    for i in range(6):
        for j in range(6):
            eta[i, j] = mp.sign(signed_mass[i]) if i == j else (masses[i] - masses[j]) / (signed_mass[i] - signed_mass[j])
    loop_hessian = mp.matrix(21)
    quadratic = mp.matrix(21)
    for i in range(21):
        for j in range(21):
            loop_hessian[i, j] = sum(rotated[i][r, s] * rotated[j][r, s] * eta[r, s] / 2 for r in range(6) for s in range(6))
            quadratic[i, j] = sum(rotated[i][r, s] * rotated[j][r, s] / (4 * (masses[r] + masses[s])) for r in range(6) for s in range(6))
    flat_hessian = tree - loop_hessian
    spectrum, directions = mp.eigsy(flat_hessian)
    tolerance = mp.power(10, -mp.dps / 2)
    kernel_indices = [index for index, value in enumerate(spectrum) if abs(value) < tolerance]
    mass_generator = eigenbasis.T * generator * eigenbasis
    mass_matrix = mp.diag(signed_mass)
    commutator = mass_generator * mass_matrix - mass_matrix * mass_generator
    sylvester = mp.matrix([[commutator[i, j] / (masses[i] + masses[j]) for j in range(6)] for i in range(6)])
    sylvester_squared = sylvester**2
    absolute_term = mp.matrix([[eta[i, j] * sylvester_squared[i, j] for j in range(6)] for i in range(6)])
    angular_gradient = (sylvester * mass_generator - mass_generator * sylvester - absolute_term) / 2
    potential_gradient = mp.diag([mp.sign(value) for value in signed_mass]) / 8 - mu_squared * angular_gradient
    full_gradient = mp.matrix([inner(matrix, potential_gradient) for matrix in rotated])
    full_auxiliary = mp.zeros(21, 1)
    for index, label in enumerate(labels):
        full_auxiliary[lookup[label]] = auxiliary[index]
    full_coordinate = mp.matrix([inner(matrix, hessian) for matrix in full_basis])
    full_gap_rhs = mp.matrix([sum(rotated[index][r, r] * masses[r] / 2 for r in range(6)) for index in range(21)])
    ell = mp.matrix([inner(linear, matrix) for matrix in rotated])
    next_gradient = ell - 2 * quadratic * full_auxiliary
    tangent_residual = max((abs((directions[:, index].T * next_gradient)[0]) for index in kernel_indices), default=mp.mpf(0))
    return {
        "tree_normalization": "Displayed matrix is K_hat=4*pi*K in the orthonormal symmetric-matrix basis.",
        "basis_label": full_labels,
        "tree_K_hat": [[mp.nstr(tree[i, j], 55) for j in range(21)] for i in range(21)],
        "coordinate": [mp.nstr(value, 55) for value in full_coordinate],
        "auxiliary": [mp.nstr(value, 55) for value in full_auxiliary],
        "flat_hessian_spectrum": [mp.nstr(value, 45) for value in spectrum],
        "kernel_dimension": len(kernel_indices),
        "minimum_absolute_nonzero_hessian_eigenvalue": mp.nstr(min(abs(value) for index, value in enumerate(spectrum) if index not in kernel_indices), 30),
        "interpolation_residual": mp.nstr(interpolation_residual, 8),
        "gap_residual": mp.nstr(max(abs(value) for value in tree * full_coordinate - full_gap_rhs), 8),
        "shape_residual": mp.nstr(max(abs(value) for value in flat_hessian * full_auxiliary + full_gradient), 8),
        "tangent_auxiliary_residual": mp.nstr(tangent_residual, 8),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--M", default="10")
    parser.add_argument("--neutral-fraction", default="0.1")
    parser.add_argument("--difference", default="2")
    parser.add_argument("--sum", default="3")
    parser.add_argument("--digits", type=int, default=70)
    parser.add_argument("--construct", action="store_true")
    parser.add_argument("--neutral-normal", default="1")
    args = parser.parse_args()
    mp.dps = args.digits
    scale = mp.mpf(args.M)
    neutral_fraction = mp.mpf(args.neutral_fraction)
    difference, summation = mp.mpf(args.difference), mp.mpf(args.sum)
    amplitude = [3 * scale + mp.mpf(1) / 2, mp.mpf(1), scale]
    neutral = [neutral_fraction * value for value in amplitude]
    data = basis_data()
    labels = ["n1", "n2", "n3", "self1R", "diff13R", "self2R", "sum13R", "self3R"]
    basis = [data[label][1] for label in labels]
    coordinate = mp.matrix([
        *(mp.sqrt(2) * value for value in neutral),
        mp.sqrt(2) * amplitude[0], 2 * difference,
        mp.sqrt(2) * amplitude[1], 2 * summation,
        mp.sqrt(2) * amplitude[2],
    ])
    hessian = sum((coordinate[i] * basis[i] for i in range(8)), mp.zeros(6))
    positive = mp.matrix([[hessian[2 * i, 2 * j] for j in range(3)] for i in range(3)])
    negative = mp.matrix([[hessian[2 * i + 1, 2 * j + 1] for j in range(3)] for i in range(3)])
    if min(mp.eigsy(positive, eigvals_only=True)) <= 0 or max(mp.eigsy(negative, eigvals_only=True)) >= 0:
        raise ValueError("The chosen point leaves the Hx>0, Hy<0 chamber.")
    signed_mass, eigenbasis = mp.eigsy(hessian)
    h = list(signed_mass)
    generator = mp.zeros(6)
    for flavor, weight in enumerate((1, 2, 3)):
        generator[2 * flavor, 2 * flavor + 1] = -weight
        generator[2 * flavor + 1, 2 * flavor] = weight
    mass_trace = 2 * sum(amplitude)
    angular = sum((flavor + 1) ** 2 * amplitude[flavor] for flavor in range(3))
    mu_squared = mass_trace / (8 * angular)
    connection = mp.sqrt(mu_squared) * eigenbasis.T * generator * eigenbasis
    b0, linear, masses = determinant_data(h, connection)
    rotated_basis = [eigenbasis.T * matrix * eigenbasis for matrix in basis]
    ell = mp.matrix([inner(linear, matrix) for matrix in rotated_basis])
    quadratic = mp.matrix(8)
    for i in range(8):
        for j in range(8):
            quadratic[i, j] = sum(
                rotated_basis[i][r, s] * rotated_basis[j][r, s] / (4 * (masses[r] + masses[s]))
                for r in range(6) for s in range(6)
            )
    absolute_derivative = mp.zeros(8)
    for first, second in ((0, 3), (1, 5), (2, 7), (4, 6)):
        absolute_derivative[first, second] = absolute_derivative[second, first] = mp.mpf(1) / 2
    gap_rhs = absolute_derivative * coordinate
    gradient = mp.zeros(8, 1)
    for index, weight in ((3, 1), (5, 2), (7, 3)):
        gradient[index] = (mp.mpf(1) / 4 - mu_squared * weight**2) / mp.sqrt(2)
    groups = [[0, 1, 2], [3, 4], [5, 6], [7]]
    constraints = mp.matrix(3, 8)
    rhs = mp.matrix(3, 1)
    for row, group in enumerate(groups[:3]):
        for column in range(8):
            constraints[row, column] = sum(coordinate[index] * absolute_derivative[index, column] for index in group)
            if column in group:
                constraints[row, column] -= gap_rhs[column]
        rhs[row] = sum(coordinate[index] * gradient[index] for index in group)
    kkt = mp.zeros(11)
    target = mp.matrix(11, 1)
    for i in range(8):
        target[i] = ell[i]
        for j in range(8):
            kkt[i, j] = 2 * quadratic[i, j]
        for j in range(3):
            kkt[i, 8 + j] = kkt[8 + j, i] = constraints[j, i]
    for i in range(3):
        target[8 + i] = rhs[i]
    solution = mp.lu_solve(kkt, target)
    auxiliary = solution[:8, 0]
    linear_term = (ell.T * auxiliary)[0]
    quadratic_term = -(auxiliary.T * quadratic * auxiliary)[0]
    upper = b0 + linear_term + quadratic_term
    output = {
        "scope": "Compatibility-constrained upper bound; a positive value still needs an invariant coupling and full kernel check.",
        "parameter": {"M": args.M, "neutral_fraction": args.neutral_fraction, "difference": args.difference, "sum": args.sum},
        "physical_heavy_charge": [1, 2, 3],
        "T": mp.nstr(mass_trace, 45),
        "G": mp.nstr(angular, 45),
        "mu_squared": mp.nstr(mu_squared, 45),
        "signed_mass": [mp.nstr(value, 45) for value in h],
        "B0": mp.nstr(b0, 45),
        "auxiliary_linear": mp.nstr(linear_term, 45),
        "auxiliary_quadratic": mp.nstr(quadratic_term, 45),
        "B_compatibility_upper": mp.nstr(upper, 45),
        "auxiliary_label": labels,
        "auxiliary": [mp.nstr(value, 45) for value in auxiliary],
        "compatibility_residual": mp.nstr(max(abs(value) for value in constraints * auxiliary - rhs), 8),
    }
    if args.construct:
        construction = construct_coupling(
            data, labels, coordinate, auxiliary, gap_rhs, absolute_derivative,
            gradient, hessian, eigenbasis, h, generator, mu_squared, linear,
            mp.mpf(args.neutral_normal),
        )
        output["scope"] = "Constructed unprotected tuned planar flat branch; the full active Hubbard space is retained. No physical odd-R protection, finite-N fixed point, global branch dominance, or CFT counterexample is established."
        output["parameter"]["neutral_normal_K_hat"] = args.neutral_normal
        output["parameter"]["uncondensed_odd_charge_K_hat"] = "Identity in each q=1,3,5 multiplicity space."
        output["B_constructed_saddle"] = mp.nstr(upper, 45)
        output["charge_normalization"] = {
            "relation": "Q=2*N*Lambda*G*mu; all six real heavy fields counted once.",
            "condensate_charge_gcd": 2,
            "inverse_charge_coefficient_per_N_squared": mp.nstr(2 * angular * mp.sqrt(mu_squared) * upper, 45),
        }
        output["construction"] = construction
        destination = Path(__file__).with_name("critical-sign-resonance.json")
        destination.write_text(json.dumps(output, indent=2) + "\n")
        output["construction"] = {key: value for key, value in construction.items() if key not in ("tree_K_hat", "coordinate", "auxiliary")}
        output["artifact"] = str(destination)
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
