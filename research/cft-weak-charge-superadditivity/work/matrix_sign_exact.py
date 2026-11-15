# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Exact inverse-mass matching for c=1,d=1/2 at its critical helix.

The result concerns the four-heavy-field determinant with zero auxiliary
shift. It is not a universal matrix inequality or a finite-N CFT result.
"""

import sys

import sympy as sp
from sympy.integrals.rationaltools import ratint


S = sp.symbols("S", positive=True)
k = sp.symbols("k", real=True)
root2 = sp.sqrt(2)
a = (root2 + 1) / 2
b = (root2 - 1) / 2
Ea = (S + root2 / S) / 2
Eb = (S - root2 / S) / 2
k_squared = (S**2 - 2) * (S**2 - 1) / (4 * S**2)
jacobian = (S**4 - 2) / (4 * S**3)


def reduce_entry(expression):
    numerator, denominator = sp.fraction(sp.cancel(expression))
    numerator = sp.rem(numerator, k**2 - k_squared, k)
    return sp.cancel(numerator / denominator, extension=root2)


def reduce_matrix(matrix):
    return matrix.applyfunc(reduce_entry)


def frequency_coefficient(fermion):
    # Exact diagonalization of H+ direct-sum H- gives signed masses
    # (a,-b,b,-a) and the off-diagonal frame block shown here.
    h = sp.diag(a, -b, b, -a)
    frame_block = sp.Matrix([[1 / root2, -b], [a, 1 / root2]])
    zero = sp.zeros(4)
    connection = sp.BlockMatrix([
        [sp.zeros(2), -frame_block / root2],
        [frame_block.T / root2, sp.zeros(2)],
    ]).as_explicit()
    energies = [Ea, Eb, Eb, Ea] * 2
    squared = sp.diag(Ea**2, Eb**2, Eb**2, Ea**2)
    if fermion:
        h0 = sp.BlockMatrix([[k * sp.eye(4), h], [h, -k * sp.eye(4)]]).as_explicit()
        perturbation = sp.diag(-sp.I * connection, -sp.I * connection)
        coefficients = [
            sp.diag(*[energy**2 for energy in energies]),
            h0 * perturbation + perturbation * h0,
            perturbation * perturbation,
            sp.zeros(8),
            sp.zeros(8),
        ]
    else:
        d0 = sp.BlockMatrix([[zero, sp.eye(4)], [-squared, zero]]).as_explicit()
        d1 = sp.diag(-connection, -connection)
        coefficients = [-d0 * d0, -(d0 * d1 + d1 * d0), -d1 * d1, sp.zeros(8), sp.zeros(8)]
    coefficients = [reduce_matrix(matrix) for matrix in coefficients]
    roots = [sp.diag(*energies)]
    for order in range(1, 5):
        rhs = coefficients[order].copy()
        for left in range(1, order):
            rhs -= roots[left] * roots[order - left]
        roots.append(sp.Matrix(8, 8, lambda i, j: reduce_entry(rhs[i, j] / (energies[i] + energies[j]))))
        print(("fermion" if fermion else "boson"), "square-root order", order, file=sys.stderr, flush=True)
    return tuple(reduce_entry(sp.trace(roots[order]) / 2) for order in (2, 4))


def main():
    inverse_mass_sum = sp.simplify(2 / a + 2 / b)
    total = 0
    for fermion in (False, True):
        second, fourth = frequency_coefficient(fermion)
        integrand = reduce_entry(jacobian * fourth)
        if integrand.has(k):
            raise AssertionError("The frequency trace retained odd momentum dependence.")
        primitive = ratint(integrand, S)
        primitive = sp.simplify(primitive)
        assert reduce_entry(sp.diff(primitive, S) - integrand) == 0
        continuum = sp.simplify(sp.limit(primitive, S, sp.oo) - primitive.subs(S, root2))
        endpoint_second = sp.simplify(second.subs(S, root2) / (12 if fermion else 24))
        endpoint_fourth = -inverse_mass_sum / (240 if fermion else sp.Rational(1920, 7))
        signed_continuum = -continuum if fermion else continuum
        result = sp.simplify(signed_continuum + endpoint_second + endpoint_fourth)
        print("fermion" if fermion else "boson")
        print("s2(S) =", sp.factor(second, extension=root2))
        print("s4(S) =", sp.factor(fourth, extension=root2))
        print("integrand =", sp.factor(integrand, extension=root2))
        print("primitive =", sp.factor(primitive, extension=root2))
        print("signed continuum =", signed_continuum)
        print("second endpoint =", endpoint_second)
        print("fourth endpoint =", endpoint_fourth)
        print("B =", result)
        total += result
    total = sp.simplify(total)
    assert total == -root2 / 24
    print("Total B =", total)


if __name__ == "__main__":
    main()
