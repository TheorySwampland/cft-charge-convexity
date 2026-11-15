# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Exact sign certificate from an isolated charged-block shape equation.

The constraint is b*F1+a*F2=(a+b)*(1/4-nu^2), obtained from the
circle-compatible charged shape equation. It is distinct from a
source-free radial-scale constraint. No quadrature or coupling scan.
"""

import sympy as sp


def main():
    a, b = sp.symbols("a b", positive=True)
    x = sp.symbols("x", nonnegative=True)
    f1, f2, off = sp.symbols("F1 F2 off", real=True)
    total = a + b
    difference = a - b
    zero_source = -(
        (48 * x**2 + 8 * x + 3) * difference**2
        + 4 * a * b * (4 * x - 1) * (4 * x - 3)
    ) / (384 * a * b * total)
    linear1 = 1 / (48 * a) - x * difference * (a + 3 * b) / (12 * a * total**2)
    linear2 = 1 / (48 * b) + x * difference * (3 * a + b) / (12 * b * total**2)
    coefficient = (
        zero_source + linear1 * f1 + linear2 * f2
        - f1**2 / (8 * a) - f2**2 / (8 * b)
        - off**2 / (2 * total)
    )
    constrained = sp.factor(
        coefficient.subs(f2, (total * (sp.Rational(1, 4) - x) - b * f1) / a)
    )
    optimum1 = sp.Rational(1, 4) - x * (7 * a**2 + 2 * a * b + 3 * b**2) / (3 * total**2)
    optimum2 = sp.Rational(1, 4) - x * (3 * a**2 + 2 * a * b + 7 * b**2) / (3 * total**2)
    bound = -(
        3 * total**4 * (4 * x - 1)**2
        + 32 * difference**2 * (3 * a**2 + 4 * a * b + 3 * b**2) * x**2
    ) / (288 * a * b * total**3)
    certificate = bound - total * (f1 - optimum1)**2 / (8 * a**2) - off**2 / (2 * total)
    assert sp.factor(constrained - certificate) == 0
    assert sp.factor(
        b * optimum1 + a * optimum2 - total * (sp.Rational(1, 4) - x)
    ) == 0
    assert sp.factor(sp.diff(constrained, f1).subs(f1, optimum1)) == 0

    toy = (
        zero_source.subs({a: 1, b: 1, x: sp.Rational(1, 2)})
        + zero_source.subs({a: 2, b: 2, x: sp.Rational(1, 8)})
    )
    toy_bound = (
        bound.subs({a: 1, b: 1, x: sp.Rational(1, 2)})
        + bound.subs({a: 2, b: 2, x: sp.Rational(1, 8)})
    )
    assert toy == sp.Rational(1, 512)
    assert toy_bound == -sp.Rational(3, 128)

    print("x = nu^2 >= 0")
    print("F1 optimum =", sp.factor(optimum1))
    print("F2 optimum =", sp.factor(optimum2))
    print("Upper bound =", bound)
    print("Exact coefficient =", certificate)
    print("Unconstrained two-pair toy B0 =", toy)
    print("Bound after both charged shape constraints =", toy_bound)
    print("All symbolic circle-compatible identities passed.")


if __name__ == "__main__":
    main()
