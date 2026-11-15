# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13", "mpmath>=1.3"]
# ///
"""Heavy-pair cylinder threshold: finite coefficients and discrete-sum check."""

import mpmath as mp
import sympy as sp

t, omega = sp.symbols("t omega", real=True)
integral_quartic = sp.integrate(
    t**2 * (4 * t**2 - 1) / (1 + t**2) ** sp.Rational(7, 2),
    (t, 0, sp.oo),
)
integral_curvature = sp.integrate(
    (4 * t**2 - 1) / (1 + t**2) ** sp.Rational(7, 2),
    (t, 0, sp.oo),
)
assert integral_quartic == sp.Rational(2, 3)
assert integral_curvature == 0

vacuum = sp.simplify(
    2 * sp.zeta(-3)
    - 2 * (sp.zeta(-3, sp.Rational(3, 2)) - sp.zeta(-1, sp.Rational(3, 2)) / 4)
)
assert vacuum == sp.Rational(5, 96)
finite = (6 * omega**2 - omega**4) / 96 - vacuum
assert sp.factor(finite + (omega**2 - 5) * (omega - 1) * (omega + 1) / 96) == 0
anomaly = (omega**4 + 2 * omega**2 - 3) / 96
assert sp.factor(finite - anomaly + (omega**2 - 1) ** 2 / 48) == 0
assert sp.simplify(finite.subs(omega, 2 / sp.sqrt(5))) == -sp.Rational(7, 800)

mp.mp.dps = 35
cutoff = 8000
for mass_value in (5, 10):
    mass = mp.mpf(mass_value)
    mass_squared = mass**2
    quadratic_terms = []
    quartic_terms = []
    for index in range(cutoff):
        momentum = mp.mpf(index) + mp.mpf("0.5")
        denominator = momentum**2 + mass_squared
        degeneracy = momentum**2 - mp.mpf("0.25")
        quadratic_terms.append(degeneracy * mass_squared / denominator ** mp.mpf("1.5"))
        quartic_terms.append(
            degeneracy
            * mass_squared
            * (4 * momentum**2 - mass_squared)
            / (4 * denominator ** mp.mpf("3.5"))
        )
    continuum_kinetic = mass_squared * (
        mp.asinh(cutoff / mass) - cutoff / mp.sqrt(cutoff**2 + mass_squared)
    )
    coefficient_nu_squared = -mp.fsum(quadratic_terms) + continuum_kinetic
    coefficient_nu_fourth = -mp.fsum(quartic_terms)
    assert abs(coefficient_nu_squared - mp.mpf("0.25")) < mp.mpf("0.00001")
    assert abs(coefficient_nu_fourth + mp.mpf(1) / 6) < mp.mpf("0.00001")
    print(
        f"m={mass_value}: nu^2 coefficient={mp.nstr(coefficient_nu_squared, 14)}, "
        f"nu^4 coefficient={mp.nstr(coefficient_nu_fourth, 14)}"
    )

print("Pair vacuum:", vacuum)
print("Vacuum-subtracted finite threshold:", sp.factor(finite))
print("Discrete-sum and coefficient checks passed.")
