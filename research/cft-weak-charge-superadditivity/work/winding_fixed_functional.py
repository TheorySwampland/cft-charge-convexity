# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Invariant classification and linear fixed-function identities for charges (2,3,-3)."""

from itertools import product

import sympy as sp


def odd_neutral_pair(degree: int) -> list[tuple[int, ...]]:
    """Choose one exponent representative per conjugate pair of neutral monomials."""
    result = []
    for powers in product(range(degree + 1), repeat=6):
        if sum(powers) != degree:
            continue
        p, pc, h, hc, a, ac = powers
        if 2 * (p - pc) + 3 * (h - hc) - 3 * (a - ac):
            continue
        conjugate = (pc, p, hc, h, ac, a)
        if powers > conjugate:
            result.append(powers)
    return result


def main() -> None:
    counts = {degree: len(odd_neutral_pair(degree)) for degree in range(1, 6)}
    assert counts == {1: 0, 2: 1, 3: 0, 4: 4, 5: 3}
    print("Conjugation-odd neutral monomial-pair counts:", counts)

    radius, kappa = sp.symbols("r kappa", positive=True)
    eta = sp.symbols("eta", real=True)
    coordinate = sp.symbols("x", positive=True)
    y = sp.Function("Y")
    rate = (1 + eta) / 2
    change = rate * radius**2 / (2 * kappa)
    f = radius**3 * y(change)
    fixed_operator = (
        (eta - 1) * f
        + rate * radius * sp.diff(f, radius)
        - kappa * (sp.diff(f, radius, 2) + sp.diff(f, radius) / radius - 9 * f / radius**2)
    )
    parameter = (1 + 5 * eta) / (2 * (1 + eta))
    kummer = coordinate * sp.diff(y(coordinate), coordinate, 2) + (4 - coordinate) * sp.diff(y(coordinate), coordinate) - parameter * y(coordinate)
    assert sp.simplify(fixed_operator + 2 * rate * radius**3 * kummer.subs(coordinate, change)) == 0
    print("Kummer parameter:", parameter)
    print("At eta=0, polynomial Gaussian eigenvalues are n+1/2, n>=0.")

    # Test the quotient Hessian on an actual polynomial winding invariant.
    x0, x1, u, v, a, b = sp.symbols("x0 x1 u v a b", real=True)
    fields = (x0, x1, u, v, a, b)
    angular = sp.symbols("theta", real=True)
    w_cartesian = (3 * x0**2 * x1 - x1**3) * (u**2 - v**2) - 2 * (x0**3 - 3 * x0 * x1**2) * u * v
    f_chart = -2 * radius**3 * u * v
    heavy = (u, v, a, b)

    def orbit(expression: sp.Expr) -> sp.Expr:
        return sp.Rational(3, 2) * (
            v * sp.diff(expression, u)
            - u * sp.diff(expression, v)
            - b * sp.diff(expression, a)
            + a * sp.diff(expression, b)
        )

    h_chart = sp.zeros(6)
    h_chart[0, 0] = sp.diff(f_chart, radius, 2)
    h_chart[0, 1] = h_chart[1, 0] = orbit(sp.diff(f_chart, radius)) / radius - orbit(f_chart) / radius**2
    h_chart[1, 1] = sp.diff(f_chart, radius) / radius + orbit(orbit(f_chart)) / radius**2
    for i, heavy_field in enumerate(heavy, 2):
        h_chart[0, i] = h_chart[i, 0] = sp.diff(f_chart, radius, heavy_field)
        h_chart[1, i] = h_chart[i, 1] = sp.diff(orbit(f_chart), heavy_field) / radius
        for j, second in enumerate(heavy, 2):
            h_chart[i, j] = sp.diff(f_chart, heavy_field, second)
    h_cartesian = sp.hessian(w_cartesian, fields).subs({x0: radius, x1: 0})
    assert all(sp.simplify(value) == 0 for value in h_chart - h_cartesian)
    print("Quotient Hessian agrees with the Cartesian winding polynomial Hessian.")


if __name__ == "__main__":
    main()
