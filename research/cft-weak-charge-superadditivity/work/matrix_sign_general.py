# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Exact continuum and endpoint matching for the source-free mass-chain family.

The signed masses are (1,-x^2,x^2,-1). Instead of expanding an 8x8 square
root, expand the equivalent Euclidean log determinants to fourth order,
perform the three-dimensional angular average, and integrate rational
radial functions by their partial fractions. No numerical fitting enters.

The angular measure is k dk d omega/(2 pi) -> q^2 dq/pi. In the fermion
expansion, X=-omega I tensor L+i k sigma3 tensor L+i sigma1 tensor M,
where L=RJ and M=RHJ. The unsigned fourth-order term is -Tr(X^4)/4.
Angular averaging uses <omega^4>=q^4/5, <omega^2 k^2>=2q^4/15,
<k^4>=8q^4/15 and <omega^2-k^2>=-q^2/3.

The partial-fraction step initially assumes x != 1. The final rational
formula is regular there and extends by continuity to the equal-mass case.
The final sum-of-squares certificate proves strict negativity for x != 1.
"""

import sys

import sympy as sp


def integrate_radial(function, u, x):
    """Evaluate integral_0^infinity dq function(q^2)/pi exactly.

    Denominators are products of (u+1) and (u+x^4), of order at most four.
    The function is proper, so its principal parts at these poles suffice.
    """
    result = 0
    reconstruction = 0
    for mass in (sp.Integer(1), x**2):
        regular = sp.cancel(function * (u + mass**2) ** 4)
        derivative = regular
        for order in range(4, 0, -1):
            coefficient = sp.factor(derivative.subs(u, -mass**2) / sp.factorial(4 - order))
            reconstruction += coefficient / (u + mass**2) ** order
            result += coefficient * sp.binomial(2 * order - 2, order - 1) / (
                2 * 4 ** (order - 1) * mass ** (2 * order - 1)
            )
            derivative = sp.diff(derivative, u)
        print("integrated pole", mass, file=sys.stderr, flush=True)
    assert sp.cancel(reconstruction - function) == 0
    return sp.factor(result)


def main():
    x, u = sp.symbols("x u", positive=True)
    h = sp.diag(1, -x**2, x**2, -1)
    c = sp.Matrix([
        [2 * x / (1 + x**2), (-1 + 3 * x**2) / (2 * (1 + x**2))],
        [(3 - x**2) / (2 * (1 + x**2)), 2 * x / (1 + x**2)],
    ])
    j = sp.BlockMatrix([[sp.zeros(2), -c], [c.T, sp.zeros(2)]]).as_explicit()
    assert (j * (j * h - h * j) - (j * h - h * j) * j + h).applyfunc(sp.cancel) == sp.zeros(4)
    r = sp.diag(1 / (u + 1), 1 / (u + x**4), 1 / (u + x**4), 1 / (u + 1))
    l = r * j
    m = r * h * j
    trace_l4 = sp.factor(sp.trace(l**4))
    scalar = u * (
        -sp.trace(r * j**2 * r * j**2) / 2
        + sp.Rational(4, 3) * u * sp.trace(r * j * r * j * r * j**2)
        - sp.Rational(4, 5) * u**2 * trace_l4
    )
    fermion = u * (
        sp.Rational(1, 30) * u**2 * trace_l4
        - sp.Rational(2, 3) * u * sp.trace(m**2 * l**2)
        + u * sp.trace(m * l * m * l)
        - sp.trace(m**4) / 2
    )
    combined = sp.factor(scalar - fermion)
    print("formed combined continuum integrand", file=sys.stderr, flush=True)
    continuum = integrate_radial(combined, u, x)
    endpoint_second = (
        -4 * (1 - x**2) ** 2 / (24 * (1 + x**2) ** 3)
        + (c[0, 1] ** 2 + c[1, 0] ** 2 / x**2) / 12
    )
    endpoint_fourth = -(1 + x**2) / (64 * x**2)
    critical_mu_squared = (1 + x**2) ** 4 / (
        (1 + x**2) ** 4 + 16 * x**2 * (1 - x**2) ** 2
    )
    answer = sp.factor(
        critical_mu_squared**2 * continuum
        + critical_mu_squared * endpoint_second
        + endpoint_fourth
    )
    positive_denominator = (1 + x**2) ** 4 + 16 * x**2 * (1 - x**2) ** 2
    certificate = (
        -(1 - x**2) ** 2 * (1 + x**2) ** 3
        * ((3 * x**4 - 14 * x**2 + 3) ** 2 + 176 * x**4)
        / (36 * x**2 * positive_denominator**2)
    )
    assert sp.cancel(answer - certificate) == 0
    print("Combined continuum radial integrand =", combined)
    print("Signed continuum coefficient at mu=1 =", continuum)
    print("Second endpoint coefficient at mu=1 =", sp.factor(endpoint_second))
    print("Fourth endpoint =", endpoint_fourth)
    print("Critical mu squared =", sp.factor(critical_mu_squared))
    print("Critical B =", answer)
    print("Nonpositive sum-of-squares form =", certificate)


if __name__ == "__main__":
    main()
