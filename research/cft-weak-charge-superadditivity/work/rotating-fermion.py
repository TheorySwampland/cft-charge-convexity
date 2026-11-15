# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Derive the inverse-mass term of a rotating Majorana pair.

Run with: uv run work/rotating-fermion.py
This Gaussian matching calculation does not establish a CFT completion.
"""

import sympy as sp

p, nu, mass = sp.symbols("p nu mass", real=True, positive=True)
inverse_mass = sp.symbols("z", positive=True)
g = p * (sp.sqrt(mass**2 + (p + nu)**2) + sp.sqrt(mass**2 + (p - nu)**2))
integral = (
    -sp.Rational(2, 3) * (mass**2 + nu**2) ** sp.Rational(3, 2)
    + nu**2 * sp.sqrt(mass**2 + nu**2)
    + nu * mass**2 * sp.asinh(nu / mass)
)
omega_em = -integral + sp.diff(g, p).subs(p, 0) / 12 - sp.diff(g, p, 3).subs(p, 0) / 720
series = sp.series(omega_em.subs(mass, 1 / inverse_mass), inverse_mass, 0, 3)
coefficient = sp.expand(series.removeO()).coeff(inverse_mass, 1)
expected = (-10 * nu**4 + 10 * nu**2 - 1) / 120
assert sp.simplify(coefficient - expected) == 0
combined = sp.factor(coefficient - sp.Rational(7, 960))
assert sp.simplify(combined + (4 * nu**2 - 1) * (4 * nu**2 - 3) / 192) == 0

print("Rotating Majorana-pair grand potential:", series)
print("Inverse-mass coefficient:", coefficient)
print("At nu = 1/2:", coefficient.subs(nu, sp.Rational(1, 2)))
print("Adding two conformal scalar modes:", combined)
