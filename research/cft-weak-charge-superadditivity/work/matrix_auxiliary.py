# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Exact auxiliary-shift algebra in a signed-Hessian eigenbasis.

For positive absolute masses m_i and a real antisymmetric connection A,
    B(D)-B(0) = sum_ij L_ij D_ij - (1/4) sum_ij D_ij^2/(m_i+m_j).
All matrix indices are summed, so an independent off-diagonal entry is
counted twice. This module contains no determinant quadrature or RG scan.

The supplied connection and shift basis must already be expressed in the
same orthonormal eigenbasis of the signed heavy Hessian. Auxiliary
stationarity here optimizes this quadratic coefficient subject to the
provided linear constraints; it does not determine those physical
constraints or establish a CFT saddle.
"""

from __future__ import annotations

import sympy as sp


def _mass_vector(masses):
    result = tuple(sp.sympify(mass) for mass in masses)
    if not result:
        raise ValueError("At least one mass is required.")
    if any(mass.is_positive is False or mass.is_zero is True for mass in result):
        raise ValueError("Supply positive absolute masses, not signed eigenvalues.")
    return result


def _symmetric_matrix(matrix, dimension, name):
    result = sp.Matrix(matrix)
    if result.shape != (dimension, dimension):
        raise ValueError(f"{name} has the wrong dimension.")
    if (result - result.T).applyfunc(sp.simplify) != sp.zeros(dimension):
        raise ValueError(f"{name} must be symmetric.")
    return result


def auxiliary_linear_matrix(masses, connection):
    """Return the exact symmetric L for arbitrary finite dimension."""
    masses = _mass_vector(masses)
    dimension = len(masses)
    connection = sp.Matrix(connection)
    if connection.shape != (dimension, dimension):
        raise ValueError("Connection and mass dimensions differ.")
    if (connection + connection.T).applyfunc(sp.simplify) != sp.zeros(dimension):
        raise ValueError("The connection must be antisymmetric.")

    def entry(i, j):
        mi, mj = masses[i], masses[j]
        result = sp.Rational(1, 48) / mi if i == j else sp.Integer(0)
        for k, mk in enumerate(masses):
            result += connection[i, k] * connection[k, j] * (
                mi * mj + mk * (mi + mj) - 3 * mk**2
            ) / (6 * (mi + mj) * (mi + mk) * (mj + mk))
        return sp.factor(result)

    return sp.Matrix(dimension, dimension, entry)


def auxiliary_delta(masses, linear, shift):
    """Return B(D)-B(0), with symmetric D and all-index summation."""
    masses = _mass_vector(masses)
    dimension = len(masses)
    linear = _symmetric_matrix(linear, dimension, "Linear coefficient")
    shift = _symmetric_matrix(shift, dimension, "Auxiliary shift")
    return sp.factor(sum(
        linear[i, j] * shift[i, j]
        - shift[i, j] ** 2 / (4 * (masses[i] + masses[j]))
        for i in range(dimension) for j in range(dimension)
    ))


def unconstrained_stationary_shift(masses, linear):
    """Return D_star and the exact unconstrained improvement B_max-B(0)."""
    masses = _mass_vector(masses)
    dimension = len(masses)
    linear = _symmetric_matrix(linear, dimension, "Linear coefficient")
    shift = sp.Matrix(dimension, dimension, lambda i, j: 2 * (masses[i] + masses[j]) * linear[i, j])
    improvement = sp.factor(sum(
        (masses[i] + masses[j]) * linear[i, j] ** 2
        for i in range(dimension) for j in range(dimension)
    ))
    return shift, improvement


def auxiliary_basis(masses, linear, basis):
    """Return ell,Q for D=sum_I F_I T_I and delta B=ell.F-F.T*Q*F.

    Q is a positive Gram matrix when the symmetric T_I are linearly
    independent. A dependent basis gives a positive-semidefinite Q and
    should be reduced, or its null direction fixed by explicit constraints.
    """
    masses = _mass_vector(masses)
    dimension = len(masses)
    linear = _symmetric_matrix(linear, dimension, "Linear coefficient")
    basis = [_symmetric_matrix(matrix, dimension, "Shift basis element") for matrix in basis]
    if not basis:
        raise ValueError("At least one shift basis element is required.")
    ell = sp.Matrix([
        sp.factor(sum(linear[i, j] * matrix[i, j] for i in range(dimension) for j in range(dimension)))
        for matrix in basis
    ])
    quadratic = sp.Matrix(len(basis), len(basis), lambda first, second: sp.factor(sum(
        basis[first][i, j] * basis[second][i, j] / (4 * (masses[i] + masses[j]))
        for i in range(dimension) for j in range(dimension)
    )))
    return ell, quadratic


def stationary_auxiliary(ell, quadratic, constraint_matrix=None, constraint_rhs=None):
    """Solve the coefficient stationarity equations with optional C*F=b.

    The returned multiplier uses 2*Q*F+C.T*lambda=ell. If Q is positive
    definite, the result is the unique constrained maximum of delta B.
    A singular KKT system is rejected rather than selecting a null direction.
    """
    ell = sp.Matrix(ell)
    if ell.cols != 1:
        raise ValueError("ell must be a column vector.")
    dimension = ell.rows
    quadratic = _symmetric_matrix(quadratic, dimension, "Quadratic coefficient")
    if constraint_matrix is None:
        if constraint_rhs is not None:
            raise ValueError("A constraint right-hand side requires a constraint matrix.")
        values = quadratic.inv() * ell / 2
        multipliers = sp.zeros(0, 1)
    else:
        constraints = sp.Matrix(constraint_matrix)
        if constraints.cols != dimension:
            raise ValueError("Constraint matrix has the wrong number of columns.")
        rhs = sp.zeros(constraints.rows, 1) if constraint_rhs is None else sp.Matrix(constraint_rhs)
        if rhs.shape != (constraints.rows, 1):
            raise ValueError("Constraint right-hand side has the wrong shape.")
        kkt = (2 * quadratic).row_join(constraints.T).col_join(
            constraints.row_join(sp.zeros(constraints.rows))
        )
        solution = kkt.inv() * ell.col_join(rhs)
        values = solution[:dimension, 0]
        multipliers = solution[dimension:, 0]
    values = values.applyfunc(sp.factor)
    multipliers = multipliers.applyfunc(sp.factor)
    improvement = sp.factor((ell.T * values - values.T * quadratic * values)[0])
    return {"coefficient": values, "multiplier": multipliers, "improvement": improvement}


def main():
    masses = [sp.Integer(1), sp.Integer(2), sp.Integer(3)]
    connection = sp.Matrix([
        [0, -sp.Rational(1, 2), 0],
        [sp.Rational(1, 2), 0, -sp.Rational(1, 3)],
        [0, sp.Rational(1, 3), 0],
    ])
    linear = auxiliary_linear_matrix(masses, connection)
    assert linear[0, 2] == -sp.Rational(1, 2160)
    off_diagonal = sp.zeros(3)
    off_diagonal[0, 2] = off_diagonal[2, 0] = 1
    source = sp.symbols("D13", real=True)
    off_diagonal_delta = auxiliary_delta(masses, linear, source * off_diagonal)
    assert sp.expand(off_diagonal_delta + source / 1080 + source**2 / 8) == 0

    # Pairwise identity proves the common-source formula in every dimension.
    mi, mj, weight = sp.symbols("mi mj weight", positive=True)
    pair_diagonal = -weight * (
        (mi - mj) * (mi + 3 * mj) / (12 * mi * (mi + mj)**2)
        + (mj - mi) * (mj + 3 * mi) / (12 * mj * (mi + mj)**2)
    )
    common_pair = weight * (mi - mj)**2 / (4 * mi * mj * (mi + mj))
    assert sp.factor(pair_diagonal - common_pair) == 0
    common_source = sp.symbols("F", real=True)
    common_expected = common_source * sp.trace(linear) - common_source**2 * sum(1 / mass for mass in masses) / 8
    assert sp.factor(auxiliary_delta(masses, linear, common_source * sp.eye(3)) - common_expected) == 0

    optimum, improvement = unconstrained_stationary_shift(masses, linear)
    assert sp.factor(auxiliary_delta(masses, linear, optimum) - improvement) == 0
    ell, quadratic = auxiliary_basis(masses, linear, [sp.eye(3), off_diagonal])
    unrestricted = stationary_auxiliary(ell, quadratic)
    constraint = sp.Matrix([[1, 2]])
    constrained = stationary_auxiliary(ell, quadratic, constraint, sp.Matrix([0]))
    assert constraint * constrained["coefficient"] == sp.zeros(1, 1)
    assert 2 * quadratic * constrained["coefficient"] + constraint.T * constrained["multiplier"] == ell

    print("L =", linear)
    print("Off-diagonal shift delta B =", off_diagonal_delta)
    print("Common-source pair identity established exactly.")
    print("Unconstrained D_star =", optimum)
    print("Unconstrained improvement =", improvement)
    print("Basis (I,E13+E31): ell =", ell, "; Q =", quadratic)
    print("Unrestricted basis stationarity =", unrestricted)
    print("With F0+2F1=0, stationarity =", constrained)


if __name__ == "__main__":
    main()
