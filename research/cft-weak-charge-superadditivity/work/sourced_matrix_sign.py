# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Analytic weak-mixing limits of the stationary sourced mass chain."""

import sympy as sp


def main():
    kappa, alpha, epsilon = sp.symbols(
        "kappa alpha epsilon", positive=True
    )
    left, right = 1 - kappa, 1 + kappa
    light_a = alpha * kappa + 1 / right
    light_b = 1 / left - alpha * kappa

    # Four light/heavy transition classes in the exact spectral G sum.
    g_light = sp.Rational(9, 8) * (light_a + light_b)
    g_heavy = (
        sp.Rational(1, 4) / (1 - kappa**2)
        - sp.Rational(1, 4) * (left**-2 + right**-2)
        - sp.Rational(3, 2) / (left * right)
    )
    g_cross = (
        right * (sp.Rational(3, 2) / right + sp.Rational(1, 2) / left)**2
        + left * (sp.Rational(3, 2) / left + sp.Rational(1, 2) / right)**2
    ) / 2
    g2 = sp.factor(g_light + g_heavy + g_cross)
    assert sp.factor(g2 - sp.Rational(9, 2) / (1 - kappa**2)) == 0
    t2 = 4 / (1 - kappa**2)
    mu2_coefficient = sp.factor(t2 / 2 - 4 * g2)
    source_coefficient = sp.factor(
        (2 * sp.diff(g2, kappa) - sp.diff(t2, kappa) / 4) * kappa / 2
    )
    assert sp.factor(mu2_coefficient + 16 / (1 - kappa**2)) == 0
    assert sp.factor(
        source_coefficient - 8 * kappa**2 / (1 - kappa**2)**2
    ) == 0

    # Opposite-sign light pair at nu=3/2; the factor two is parity doubling.
    a, b, nu = sp.symbols("a b nu", positive=True)
    paired_coefficient = -(
        (48 * nu**4 + 8 * nu**2 + 3) * (a*a + b*b)
        + (-32 * nu**4 - 80 * nu**2 + 6) * a*b
    ) / (384 * a * b * (a + b))
    leading_low = sp.factor(2 * paired_coefficient.subs(nu, sp.Rational(3, 2)))
    certificate_low = -(
        11 * (a - b)**2 + 8*a*b
    ) / (8 * a*b*(a+b))
    assert sp.factor(leading_low - certificate_low) == 0

    # Above the crossover, the radial source denominator starts at epsilon^2.
    upper_difference = kappa**2 - 1
    t0_upper = 2 * kappa
    t2_upper = 2 * alpha * kappa + 4 * kappa / upper_difference
    g0_upper = 1 / (4 * kappa)
    denominator2 = sp.factor(
        t2_upper / kappa - sp.diff(t2_upper, kappa)
    )
    source_numerator0 = sp.factor(
        2 * sp.diff(g0_upper, kappa)
        * t0_upper / (8 * g0_upper)
        - sp.diff(t0_upper, kappa) / 4
    )
    source_upper = sp.factor(source_numerator0 / denominator2)
    assert sp.factor(
        source_upper + upper_difference**2 / (8 * kappa**2)
    ) == 0
    upper_a = alpha * kappa + 1 / (kappa - 1)
    upper_b = alpha * kappa + 1 / (kappa + 1)
    leading_upper = -source_upper**2 * (1/upper_a + 1/upper_b) / 4

    print("For fixed 0 < kappa < 1:")
    print("T = 2 + epsilon^2 *", t2)
    print("G = 1/4 + epsilon^2 *", g2)
    print("mu^2 = 1 + epsilon^2 *", mu2_coefficient)
    print("F_A = epsilon^2 *", source_coefficient)
    print("light positive magnitude A =", light_a)
    print("light negative magnitude B =", light_b)
    print("epsilon^2 B_doubled =", certificate_low)
    print("For fixed kappa > 1:")
    print("epsilon^2 F_A =", source_upper)
    print("epsilon^6 B_doubled =", sp.factor(leading_upper))
    print("All symbolic weak-mixing identities passed.")


if __name__ == "__main__":
    main()
