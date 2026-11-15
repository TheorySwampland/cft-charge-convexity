# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "sympy>=1.13"]
# ///
"""Exact cubic beta function for the ten parity-doubled quartic channels.

Returns pi**2 * N * beta in the convention W = J.T @ G @ J / N.
The critical charged Hubbard field is not a finite local quartic coupling.
"""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path

import numpy as np
import sympy as sp

COUPLING_NAMES = ("p", "q", "s", "x", "u", "v", "w", "z", "h", "k")
BILINEAR_NAMES = ("P", "C", "Ur", "Ui", "Vr", "Vi", "Wr", "Wi", "Zr", "Zi")


def raw_basis():
    def off(i, j):
        matrix = np.zeros((4, 4), dtype=np.int64)
        matrix[i, j] = matrix[j, i] = 1
        return matrix

    local = [
        np.diag([1, 1, 0, 0]), np.diag([0, 0, 1, 1]),
        np.diag([1, -1, 0, 0]), off(0, 1),
        np.diag([0, 0, 1, -1]), off(2, 3),
        off(0, 2) - off(1, 3), off(0, 3) + off(1, 2),
        off(0, 2) + off(1, 3), off(1, 2) - off(0, 3),
    ]
    result = np.zeros((20, 8, 8), dtype=np.int64)
    for block in range(2):
        for index, matrix in enumerate(local):
            result[10 * block + index, 4 * block:4 * block + 4, 4 * block:4 * block + 4] = matrix
    return result


def normalized_basis():
    """Twenty matrices with Tr(T_I T_J)/2 = delta_IJ."""
    result = raw_basis().astype(float)
    norms = np.sqrt(np.einsum("aij,aji->a", result, result) / 2)
    return result / norms[:, None, None]


def raw_coupling_twice(couplings):
    """Return 2*G in the integral, unnormalized bilinear basis."""
    p, q, s, x, u, v, w, z, h, k = couplings
    result = np.zeros((20, 20), dtype=np.asarray(couplings).dtype)

    def symmetric(i, j, value):
        result[i, j] += value
        if i != j:
            result[j, i] += value

    for block, sign in ((0, 1), (10, -1)):
        for index, value in ((0, p), (1, q), (2, u), (3, u),
                             (4, v), (5, v), (6, w), (7, w),
                             (8, z), (9, z)):
            symmetric(block + index, block + index, 2 * sign * value)
        symmetric(block, block + 1, sign * s)
        symmetric(block + 4, block + 8, sign * h)
        symmetric(block + 5, block + 9, sign * h)
    symmetric(0, 11, x)
    symmetric(1, 10, -x)
    symmetric(4, 18, k)
    symmetric(5, 19, k)
    symmetric(8, 14, -k)
    symmetric(9, 15, -k)
    return result


def invariant_coupling_matrix(couplings):
    """G on the normalized twenty-bilinear basis."""
    basis = raw_basis()
    scales = np.sqrt(np.einsum("aij,aji->a", basis, basis) / 2)
    return raw_coupling_twice(np.asarray(couplings, dtype=float)) * scales[:, None] * scales[None, :] / 2


def invariant_coordinates(matrix):
    """Project a normalized matrix known to lie in the invariant subspace."""
    matrix = np.asarray(matrix)
    return np.array([
        matrix[0, 0], matrix[1, 1], 2 * matrix[0, 1], 2 * matrix[0, 11],
        matrix[2, 2], matrix[4, 4], matrix[6, 6] / 2, matrix[8, 8] / 2,
        np.sqrt(2) * matrix[4, 8], np.sqrt(2) * matrix[4, 18],
    ])


def jordan_matrices():
    """F[I,A,B]=Tr(T_I T_A T_B), with Tr(T_I T_J)/2=delta_IJ."""
    basis = normalized_basis()
    return np.einsum("iab,jbc,kca->ijk", basis, basis, basis)


def weak_matrix_beta(matrix):
    """Analytic leading-color cubic beta on the complete normalized basis."""
    matrix = np.asarray(matrix, dtype=float)
    jordan = jordan_matrices()
    squared = matrix @ matrix
    sandwich = np.einsum("ab,aik,bkj->ij", squared, jordan, jordan, optimize=True)
    paired = np.einsum("ab,ibc,cd,jda->ij", matrix, jordan, matrix, jordan, optimize=True)
    cubic = np.einsum("ab,ibc,cd,jda->ij", squared, jordan, matrix, jordan, optimize=True)
    total = sandwich + paired
    return (total @ matrix + matrix @ total) / 8 + cubic / 4


def critical_projector(c, d):
    """Project onto real/imaginary components of c(V+−V−)+d(Z+−Z−)."""
    real = np.zeros(20)
    imaginary = np.zeros(20)
    for offset, sign in ((0, 1), (10, -1)):
        real[offset + 4], real[offset + 8] = sign * c, sign * np.sqrt(2) * d
        imaginary[offset + 5], imaginary[offset + 9] = sign * c, sign * np.sqrt(2) * d
    norm = np.linalg.norm(real)
    if norm == 0:
        raise ValueError("The charged critical channel must be nonzero.")
    real /= norm
    imaginary /= norm
    return np.outer(real, real) + np.outer(imaginary, imaginary)


def critical_quotient_coordinates(couplings, c, d):
    """Eight local coordinates after charged Hubbard shifts, for c*d != 0."""
    if c * d == 0:
        raise ValueError("This coordinate chart requires c*d != 0.")
    p, q, s, x, u, v, w, z, h, k = couplings
    return np.array([p, q, s, x, u, w, h - d*v/c - c*z/d, k + d*v/c - c*z/d])


def integral_quartic_tensor(couplings, rank):
    """K=N*Y, where W=Y_abcd phi_a phi_b phi_c phi_d/4!.

    Integral couplings produce an integral tensor and exact int64 contractions.
    State ordering is (real component among eight, O(N) index).
    """
    matrices = np.array([np.kron(matrix, np.eye(rank, dtype=np.int64)) for matrix in raw_basis()])
    dimension = 8 * rank
    flat = matrices.reshape(20, dimension**2)
    pair = (flat.T @ raw_coupling_twice(couplings) @ flat).reshape((dimension,) * 4)
    return pair + pair.transpose(0, 2, 1, 3) + pair.transpose(0, 2, 3, 1)


def full_quartic_tensor(matrix, rank):
    """Floating Y tensor for an arbitrary symmetric normalized 20x20 G."""
    matrices = np.array([np.kron(item, np.eye(rank)) for item in normalized_basis()])
    dimension = 8 * rank
    flat = matrices.reshape(20, dimension**2)
    pair = (flat.T @ np.asarray(matrix) @ flat).reshape((dimension,) * 4)
    return (2 / rank) * (pair + pair.transpose(0, 2, 1, 3) + pair.transpose(0, 2, 3, 1))


def projection_data():
    """Select ten independent quartic tensor components at N=2."""
    rank = 2
    tensors = [integral_quartic_tensor(np.eye(10, dtype=np.int64)[index], rank) for index in range(10)]
    echelon = {}
    selected = []
    rows = []
    for indices in combinations_with_replacement(range(16), 4):
        original = [int(tensor[indices]) for tensor in tensors]
        vector = list(map(Fraction, original))
        for pivot, row in sorted(echelon.items()):
            if vector[pivot]:
                coefficient = vector[pivot]
                vector = [left - coefficient * right for left, right in zip(vector, row)]
        pivot = next((index for index, value in enumerate(vector) if value), None)
        if pivot is None:
            continue
        scale = vector[pivot]
        echelon[pivot] = [value / scale for value in vector]
        selected.append(tuple((index // rank, index % rank) for index in indices))
        rows.append(original)
        if len(rows) == 10:
            break
    if len(rows) != 10:
        raise RuntimeError("Quartic projection has insufficient rank.")
    return selected, sp.Matrix(rows).inv()


def _cubic_numerator(tensor, entries):
    """192*pi^2*N^3*beta_Y from K=N*Y, without dividing by 192."""
    dimension = len(tensor)
    gamma_numerator = tensor.reshape(dimension, -1) @ tensor.reshape(dimension, -1).T
    pair_cache = {}

    def vertex(a, b, c, d):
        pair = tuple(sorted((a, b)))
        if pair not in pair_cache:
            left = tensor[pair[0]].reshape(dimension, dimension**2)
            right = tensor[pair[1]].reshape(dimension, dimension**2)
            pair_cache[pair] = left @ right.T
        return np.sum(pair_cache[pair] * tensor[:, :, c, d])

    values = []
    for a, b, c, d in entries:
        wave = (
            gamma_numerator[a] @ tensor[:, b, c, d]
            + gamma_numerator[b] @ tensor[a, :, c, d]
            + gamma_numerator[c] @ tensor[a, b, :, d]
            + gamma_numerator[d] @ tensor[a, b, c, :]
        )
        vertices = (
            vertex(a, b, c, d) + vertex(a, c, b, d) + vertex(a, d, b, c)
            + vertex(b, c, a, d) + vertex(b, d, a, c) + vertex(c, d, a, b)
        )
        values.append(wave + 6 * vertices)
    return values


def finite_rank_beta_exact(couplings, rank, projection=None):
    """Exact rational pi^2*N*beta_i at cubic order, including finite-N terms."""
    if projection is None:
        projection = projection_data()
    labels, inverse = projection
    entries = [tuple(component * rank + color for component, color in label) for label in labels]
    tensor = integral_quartic_tensor(np.asarray(couplings, dtype=np.int64), rank)
    numerator = _cubic_numerator(tensor, entries)
    return inverse * sp.Matrix([sp.Rational(int(value), 192 * rank) for value in numerator])


def leading_beta_exact(couplings, projection=None):
    """Extract the constant term of pi^2*N*beta=A+B/N."""
    if projection is None:
        projection = projection_data()
    return 3 * finite_rank_beta_exact(couplings, 3, projection) - 2 * finite_rank_beta_exact(couplings, 2, projection)


def finite_rank_beta_from_matrix(matrix, rank, projection=None):
    """Floating projection for a normalized G in the ten-invariant subspace."""
    if projection is None:
        projection = projection_data()
    labels, inverse = projection
    entries = [tuple(component * rank + color for component, color in label) for label in labels]
    tensor = full_quartic_tensor(matrix, rank) * rank
    numerator = np.asarray(_cubic_numerator(tensor, entries), dtype=float)
    return np.asarray(inverse, dtype=float) @ numerator / (192 * rank)


def cubic_polynomial(projection=None):
    """Polarize the exact cubic map; keys are sorted index triples."""
    if projection is None:
        projection = projection_data()
    unit = np.eye(10, dtype=np.int64)
    single = [leading_beta_exact(vector, projection) for vector in unit]
    coefficient = {(i, i, i): single[i] for i in range(10)}
    plus = {}
    for i, j in combinations(range(10), 2):
        plus[i, j] = leading_beta_exact(unit[i] + unit[j], projection)
        minus = leading_beta_exact(unit[i] - unit[j], projection)
        even = plus[i, j] - single[i] - single[j]
        odd = minus - single[i] + single[j]
        coefficient[i, i, j] = (even - odd) / 2
        coefficient[i, j, j] = (even + odd) / 2
    for i, j, k in combinations(range(10), 3):
        value = leading_beta_exact(unit[i] + unit[j] + unit[k], projection)
        coefficient[i, j, k] = value - plus[i, j] - plus[i, k] - plus[j, k] + single[i] + single[j] + single[k]
    return {key: value for key, value in coefficient.items() if any(value)}


def polynomial_value(coefficient, couplings):
    result = sp.zeros(10, 1)
    for (i, j, k), value in coefficient.items():
        result += value * couplings[i] * couplings[j] * couplings[k]
    return result


def main():
    projection = projection_data()
    print("Normalized bilinear Gram residual:", np.max(np.abs(np.einsum("aij,bji->ab", normalized_basis(), normalized_basis()) / 2 - np.eye(20))))
    sample = np.array([-2, 1, 1, -3, 1, -1, 2, 1, -1, 1], dtype=np.int64)
    leading = leading_beta_exact(sample, projection)
    matrix_beta = invariant_coordinates(weak_matrix_beta(invariant_coupling_matrix(sample)))
    assert np.allclose(matrix_beta, np.asarray(leading, dtype=float).ravel(), rtol=0, atol=1e-11)
    print("Analytic Jordan-matrix/tensor calibration passed.")
    critical = critical_projector(2, 1)
    complement = np.eye(20) - critical
    invariant_basis = [invariant_coupling_matrix(vector) for vector in np.eye(10)]
    quotient_basis = np.stack([(complement @ item @ complement).ravel() for item in invariant_basis], axis=1)
    assert np.linalg.matrix_rank(quotient_basis) == 8
    assert max(np.linalg.norm(critical @ item @ critical) for item in invariant_basis) < 1e-12
    print("Critical local-quartic quotient dimension:", np.linalg.matrix_rank(quotient_basis))
    finite_two = finite_rank_beta_exact(sample, 2, projection)
    finite_three = finite_rank_beta_exact(sample, 3, projection)
    finite_four = finite_rank_beta_exact(sample, 4, projection)
    assert 4 * finite_four - 3 * finite_three == leading
    assert 3 * finite_three - 2 * finite_two == leading
    print("Exact affine-in-1/N check passed; generic beta:", list(leading))
    coefficient = cubic_polynomial(projection)
    assert polynomial_value(coefficient, sample) == leading
    symbols = sp.symbols(" ".join(COUPLING_NAMES), real=True)
    polynomials = [sp.factor(value) for value in polynomial_value(coefficient, symbols)]
    payload = {
        "normalization": "pi^2*N*beta, leading 1/N, cubic in finite local quartic couplings",
        "coupling_names": COUPLING_NAMES,
        "terms": [
            {"powers": list(key), "coefficients": [str(entry) for entry in value]}
            for key, value in sorted(coefficient.items())
        ],
        "polynomials": {name: str(value) for name, value in zip(COUPLING_NAMES, polynomials)},
        "projection_labels": projection[0],
    }
    destination = Path(__file__).with_name("quartic-running.json")
    destination.write_text(json.dumps(payload, indent=2) + "\n")
    print("Nonzero cubic monomials:", len(coefficient))
    for name, expression in zip(COUPLING_NAMES, polynomials):
        print(f"beta_{name} =", expression)
    print("Saved", destination)


if __name__ == "__main__":
    main()
