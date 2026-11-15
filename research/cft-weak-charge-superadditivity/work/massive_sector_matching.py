# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Exact algebra for the rotating massive-pair one-loop matching."""

import sympy as sp


def main():
    a, b, nu = sp.symbols("a b nu", positive=True)
    x, u, v = sp.symbols("x u v", positive=True)
    t1, t2 = sp.symbols("t1 t2", real=True)
    total = a + b
    difference = a - b
    delta_squared = (a * a - b * b) ** 2

    scalar_integrand = (
        -2 * delta_squared * x**2 / (x**4 - delta_squared) ** 2
        - delta_squared**2 / (2 * x**6 * (x**4 - delta_squared))
    )
    scalar_primitive = (
        delta_squared
        * (4 * x**4 + delta_squared)
        / (10 * x**5 * (x**4 - delta_squared))
    )
    assert sp.factor(sp.diff(scalar_primitive, x) - scalar_integrand) == 0
    scalar_i4 = sp.factor(-scalar_primitive.subs(x, total))
    scalar_i4_expected = (
        -difference**2 * (4 * total**2 + difference**2)
        / (40 * a * b * total**3)
    )
    assert sp.factor(scalar_i4 - scalar_i4_expected) == 0

    r1 = -difference * (a + 3 * b) / (12 * a * total**2)
    r2 = difference * (3 * a + b) / (12 * b * total**2)
    scalar_b = (
        -t1**2 / (8 * a)
        - t2**2 / (8 * b)
        - total / (360 * a * b)
        + nu**2 * (r1 * t1 + r2 * t2)
        + nu**4 * scalar_i4
    )
    scalar_squares = (
        -(t1 + nu**2 * difference * (a + 3 * b) / (3 * total**2)) ** 2
        / (8 * a)
        -(t2 - nu**2 * difference * (3 * a + b) / (3 * total**2)) ** 2
        / (8 * b)
        - total / (360 * a * b)
        - 8 * nu**4 * difference**2 / (45 * total**3)
    )
    assert sp.factor(scalar_b - scalar_squares) == 0

    fermion_integrand = (
        2 * u**2 * (x**2 - u**2) * (x**2 - v**2)
        / (x**4 - u**2 * v**2) ** 2
        - u**4 * (x**2 - v**2) ** 2
        / (2 * x**6 * (x**4 - u**2 * v**2))
    )
    fermion_primitive = (
        3 * u**4 * v**4
        - 10 * u**4 * v**2 * x**2
        - 20 * u**2 * x**6
        + x**4 * (15 * u**4 + 12 * u**2 * v**2)
    ) / (30 * x**5 * (x**4 - u**2 * v**2))
    assert sp.factor(sp.diff(fermion_primitive, x) - fermion_integrand) == 0
    fermion_i4_opposite = sp.factor(
        -fermion_primitive.subs({x: total, u: total, v: difference})
    )
    fermion_i4_same = sp.factor(
        -fermion_primitive.subs({x: total, u: difference, v: total})
    )

    fermion_b_opposite = (
        -total / (240 * a * b)
        + nu**2 / (6 * total)
        - nu**4 * fermion_i4_opposite
    )
    fermion_b_same = (
        -total / (240 * a * b) - nu**4 * fermion_i4_same
    )
    scalar_conformal = scalar_b.subs(
        {t1: -sp.Rational(1, 12), t2: -sp.Rational(1, 12)}
    )
    block_opposite = sp.factor(
        (scalar_conformal + fermion_b_opposite).subs(nu, sp.Rational(1, 2))
    )
    block_same = sp.factor(
        (scalar_conformal + fermion_b_same).subs(nu, sp.Rational(1, 2))
    )
    assert sp.factor(
        block_opposite + difference**2 / (48 * a * b * total)
    ) == 0
    assert sp.factor(
        block_same
        + (a**4 + 2 * a**3 * b + 2 * a * b**3 + b**4)
        / (48 * a * b * total**3)
    ) == 0
    degenerate_block = sp.factor(
        (scalar_conformal + fermion_b_opposite).subs(b, a)
    )
    assert sp.factor(
        degenerate_block + (4 * nu**2 - 1) * (4 * nu**2 - 3) / (192 * a)
    ) == 0
    winding_three = sp.factor(degenerate_block.subs(nu, sp.Rational(3, 4)))
    assert winding_three == sp.Rational(5, 1024) / a

    print("Scalar fourth-order continuum integral:", scalar_i4)
    print("Fermion integral, opposite mass signs:", fermion_i4_opposite)
    print("Fermion integral, equal mass signs:", fermion_i4_same)
    print("Supersymmetric block, opposite mass signs:", block_opposite)
    print("Supersymmetric block, equal mass signs:", block_same)
    print("Degenerate opposite-sign block, general rotation:", degenerate_block)
    print("Rotation frequency 3/4:", winding_three)
    print("All symbolic identities passed.")


if __name__ == "__main__":
    main()
