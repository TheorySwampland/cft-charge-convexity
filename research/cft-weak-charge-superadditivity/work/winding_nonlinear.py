# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Nonlinear mass projection, gapped contraction, and one-loop metric identities."""

import sympy as sp


def main() -> None:
    identity = sp.eye(2)
    sx = sp.Matrix([[0, 1], [1, 0]])
    sz = sp.diag(1, -1)
    matrices = [
        sp.kronecker_product(identity, sz),
        -sp.kronecker_product(sz, sx),
        sp.kronecker_product(sx, sx),
    ]
    for i, first in enumerate(matrices):
        assert first * first == sp.eye(4)
        for second in matrices[i + 1 :]:
            assert first * second + second * first == sp.zeros(4)
    print("The three real symmetric mass matrices form the required Clifford triple.")

    u, v, a, b = sp.symbols("u v a b", real=True)
    radius = sp.symbols("r", positive=True)
    f, fp, mass, mp = sp.symbols("f fp m mp", real=True)
    heavy = (u, v, a, b)
    q = 2 * (a * b - u * v)
    invariant = a * v + b * u
    s = u**2 + v**2 + a**2 + b**2
    d = a**2 - b**2 + u**2 - v**2
    assert sp.expand(s**2 - d**2 - q**2 - 4 * invariant**2) == 0
    potential2 = f * q + mass * invariant
    hessian = sp.hessian(potential2, heavy)
    assert hessian * hessian == (4 * f**2 + mass**2) * sp.eye(4)

    mixing = sp.Matrix(
        [
            [sp.diff(fp * q + mp * invariant, field) for field in heavy],
            [3 * f * sp.diff(d, field) / radius for field in heavy],
        ]
    )
    tf = 8 * f * fp**2 - 2 * f * mp**2 + 4 * mass * fp * mp - 72 * f**3 / radius**2
    tm = 16 * f * fp * mp - 8 * mass * fp**2 + 2 * mass * mp**2 - 72 * f**2 * mass / radius**2
    assert sp.expand(sp.trace(mixing * hessian * mixing.T) - tf * q - tm * invariant) == 0
    for polynomial, expected in ((s * q, 16 * q), (s * invariant, 16 * invariant), (d * q, 0), (d * invariant, 0)):
        assert sp.expand(sum(sp.diff(polynomial, field, 2) for field in heavy) - expected) == 0
    print("Exact quadratic threshold mixing and all four quartic traces verified.")

    eigenvalue = sp.symbols("ell", nonzero=True, real=True)
    threshold = eigenvalue / (1 + eigenvalue**2)
    divided_difference = sp.factor((sp.diff(threshold, eigenvalue) - 1) / eigenvalue)
    assert sp.simplify(divided_difference + eigenvalue * (3 + eigenvalue**2) / (1 + eigenvalue**2) ** 2) == 0
    print("Light-heavy divided difference:", divided_difference)

    momentum = sp.symbols("p", positive=True)
    heavy_mass = sp.symbols("M", positive=True)
    bubble = sp.atan(momentum / (2 * heavy_mass)) / (4 * sp.pi * momentum)
    bubble_expansion = sp.series(bubble, momentum, 0, 5).removeO()
    radial_boson = -2 * heavy_mass**2 * bubble_expansion.coeff(momentum, 2)
    # Two Majoranas each contribute one quarter of the spin trace.
    radial_fermion = sp.expand((2 * heavy_mass**2 + momentum**2 / 2) * bubble_expansion).coeff(momentum, 2)
    angular_fermion = sp.expand(heavy_mass**2 * momentum**2 * bubble_expansion / 2).coeff(momentum, 2)
    assert sp.simplify(radial_boson - 1 / (48 * sp.pi * heavy_mass)) == 0
    assert sp.simplify(radial_fermion - 1 / (24 * sp.pi * heavy_mass)) == 0
    assert sp.simplify(angular_fermion - heavy_mass / (16 * sp.pi)) == 0
    print("Radial metric coefficient:", sp.simplify(radial_boson + radial_fermion))
    print("Mass-phase metric coefficient:", angular_fermion)

    t = sp.symbols("t", nonnegative=True)
    cone_squared = (1 + sp.Rational(9, 4) * t) / (1 + t)
    nu_squared = sp.Rational(9, 16) / cone_squared
    kernel = sp.factor(-(4 * nu_squared - 1) * (4 * nu_squared - 3) / 192)
    assert sp.simplify(kernel - 5 * (1 + 6 * t) / (64 * (4 + 9 * t) ** 2)) == 0
    print("Finite-bare-metric determinant kernel:", kernel)


if __name__ == "__main__":
    main()
