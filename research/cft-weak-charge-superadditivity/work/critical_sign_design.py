# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Obstruction to a two-modulus inverse design near the adverse two-pair toy.

The active Hubbard space is all Sym(4), with heavy circle generator
J=diag(2*J2,J2) and a circle-invariant quadratic tree superpotential.
At a conjugation-real point, order the heavy fields as (x1,x2;y1,y2).
In the chamber Hx>0, Hy<0, the flat one-loop superpotential is exactly
quadratic on this real slice and splits into a core and a mixing sector.
Any stationary point with both sectors nonzero has two independent real
radial tangents, plus the imaginary circle tangent. Its local moduli
dimension is therefore at least three, not two.

The script verifies the representation decomposition and exact real-slice
splitting. Kernel and local-family conclusions use homogeneity, conjugation
symmetry, and preservation of the open signature chamber. No determinant
quadrature, beta scan, or finite-N CFT claim is involved.
"""

import sympy as sp


def main():
    t1, t2, a1, a2, g1, g3 = sp.symbols("t1 t2 a1 a2 g1 g3", real=True)
    b1, b2, h1, h3 = sp.symbols("b1 b2 h1 h3", real=True)
    j2 = sp.Matrix([[0, -1], [1, 0]])
    sigma1 = sp.Matrix([[0, 1], [1, 0]])
    sigma3 = sp.diag(1, -1)
    zero = sp.zeros(2)

    def diagonal(first, second):
        return sp.BlockMatrix([[first, zero], [zero, second]]).as_explicit()

    def cross(matrix):
        return sp.BlockMatrix([[zero, matrix], [matrix.T, zero]]).as_explicit()

    basis = [
        diagonal(sp.eye(2), zero), diagonal(zero, sp.eye(2)),
        diagonal(sigma3, zero), diagonal(sigma1, zero),
        diagonal(zero, sigma3), diagonal(zero, sigma1),
        cross(sp.eye(2)), cross(j2), cross(sigma3), cross(sigma1),
    ]
    coordinates = [t1, t2, a1, b1, a2, b2, g1, h1, g3, h3]
    generator = sp.diag(2 * j2, j2)
    representation = sp.diag(sp.zeros(2), 4 * j2, 2 * j2, j2, 3 * j2)
    for column, matrix in enumerate(basis):
        transformed = sum((representation[row, column] * basis[row] for row in range(10)), sp.zeros(4))
        assert generator * matrix - matrix * generator == transformed

    k11, k12, k22, k4, k2, k1, k3 = sp.symbols("k11 k12 k22 k4 k2 k1 k3", real=True)
    tree_matrix = sp.diag(sp.Matrix([[k11, k12], [k12, k22]]), k4 * sp.eye(2), k2 * sp.eye(2), k1 * sp.eye(2), k3 * sp.eye(2))
    assert tree_matrix * representation == representation * tree_matrix
    full_h = sum((coordinate * matrix for coordinate, matrix in zip(coordinates, basis)), sp.zeros(4))
    conjugation = sp.diag(1, -1, 1, -1)
    imaginary_flip = {b1: -b1, b2: -b2, h1: -h1, h3: -h3}
    assert conjugation * full_h * conjugation == full_h.subs(imaginary_flip, simultaneous=True)

    hx = sp.Matrix([[t1 + a1, g1 + g3], [g1 + g3, t2 + a2]])
    hy = sp.Matrix([[t1 - a1, g1 - g3], [g1 - g3, t2 - a2]])
    trace_h_abs_h = sp.expand(sp.trace(hx**2) - sp.trace(hy**2))
    assert trace_h_abs_h == 4 * (t1 * a1 + t2 * a2 + 2 * g1 * g3)

    core = sp.Matrix([t1, t2, a1, a2])
    mixing = sp.Matrix([g1, g3])
    w_core = (
        (k11 * t1**2 + 2 * k12 * t1 * t2 + k22 * t2**2 + k4 * a1**2 + k2 * a2**2) / 2
        - (t1 * a1 + t2 * a2) / (4 * sp.pi)
    )
    w_mixing = (k1 * g1**2 + k3 * g3**2) / 2 - g1 * g3 / (2 * sp.pi)
    w_real = w_core + w_mixing
    tree_real = (sp.Matrix(coordinates).T * tree_matrix * sp.Matrix(coordinates))[0].subs({b1: 0, b2: 0, h1: 0, h3: 0}) / 2
    assert sp.expand(w_real - tree_real + trace_h_abs_h / (16 * sp.pi)) == 0
    core_hessian = sp.hessian(w_core, core)
    mixing_hessian = sp.hessian(w_mixing, mixing)
    assert core_hessian * core == sp.Matrix([sp.diff(w_core, variable) for variable in core])
    assert mixing_hessian * mixing == sp.Matrix([sp.diff(w_mixing, variable) for variable in mixing])
    for first in core:
        for second in mixing:
            assert sp.diff(w_real, first, second) == 0

    toy_abs_h = sp.diag(1, 1, 2, 2)
    neutral_gap_rhs = sp.Matrix([sp.trace(matrix * toy_abs_h) / 2 for matrix in basis[:2]])
    assert neutral_gap_rhs == sp.Matrix([1, 2])

    print("Circle decomposition: two neutral directions and charge pairs 4,2,1,3.")
    print("At the original toy, neutral coordinates vanish but the gap RHS is", neutral_gap_rhs)
    print("In the chamber Hx>0, Hy<0: Tr H|H| =", trace_h_abs_h)
    print("Core Hessian =", core_hessian)
    print("Mixing Hessian =", mixing_hessian)
    print("At a nonzero stationary core and mixing, each Hessian annihilates its own coordinate vector.")
    print("Conjugation makes the real/imaginary Hessian block vanish on the real slice.")
    print("The independent circle tangent is imaginary: kernel dimension is at least three.")
    print("Independent core and mixing rescalings preserve the gap locally within this open chamber.")


if __name__ == "__main__":
    main()
