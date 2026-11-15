# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Metric Hessian and exact bounded-charge matrix threshold."""

import sympy as sp

x, y, scale_squared = sp.symbols("x y scale_squared", positive=True)
zeta = (3 + sp.sqrt(5)) / 2
discriminant = sp.sqrt(y * (4 * x + y))
eigenvalues = (x + y / 2 + discriminant / 2, x + y / 2 - discriminant / 2)
trace_function = sum(value * (sp.log(value / scale_squared) - 1) for value in eigenvalues)
metric_coefficient = sp.diff(trace_function, x) + x * sp.diff(trace_function, x, 2)
balanced = metric_coefficient.subs({x: 1, y: 1, scale_squared: 1})
inverse_zeta = (3 - sp.sqrt(5)) / 2
assert sp.simplify(zeta * inverse_zeta - 1) == 0
balanced = balanced.xreplace({sp.log(inverse_zeta): -sp.log(zeta)})
expected = sp.Rational(8, 5) + 6 * sp.log(zeta) / (5 * sp.sqrt(5))
assert sp.simplify(balanced - expected) == 0

curvature = sp.Rational(1, 10) - sp.sqrt(5) * sp.log(zeta) / 100
flat = -sp.Rational(73, 1200) + 19 * sp.sqrt(5) * sp.log(zeta) / 1000
frequency_squared = sp.Rational(48, 49)
finite = sp.expand(curvature * frequency_squared + flat * frequency_squared**2 - sp.Rational(5, 96))
expected_finite = -sp.Rational(72029, 5762400) + sp.Rational(2532, 300125) * sp.sqrt(5) * sp.log(zeta)
assert sp.simplify(finite - expected_finite) == 0
lower_bound = -sp.Rational(72029, 5762400) + 2 * sp.Rational(2532, 300125)
assert lower_bound == sp.Rational(125999, 28812000)
assert lower_bound > 0
print("Balanced metric bracket:", expected)
print("Finite matrix threshold:", sp.N(finite, 25))
print("Rational lower bound:", lower_bound)
print("Matrix matching identities passed.")
