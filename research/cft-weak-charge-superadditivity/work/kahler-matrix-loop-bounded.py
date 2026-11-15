# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Complete threshold for the bounded connection diag(-1, 0)."""

import sympy as sp

x, z = sp.symbols("x z", positive=True)
resolvent = sp.diag(1 / (x + z), 1 / (x + 1 / z))
connection = -sp.Matrix([[1, sp.sqrt(z)], [sp.sqrt(z), z]]) / (1 + z)
commutator = sp.Matrix([[0, 1], [-1, 0]])
rb, rk = resolvent * connection, resolvent * commutator
integrand = sp.factor(
    x / 8 * (
        -2 * x * sp.trace(rb * rb * resolvent * connection**2)
        + sp.trace(rk * rk * resolvent * connection**2)
        + 2 * x**2 * sp.trace(rb**4)
        - 3 * x * sp.trace(rb * rb * rk * rk)
        - sp.Rational(3, 2) * x * sp.trace(rb * rk * rb * rk)
        + sp.trace(rk**4) / 4
    )
)
flat, logarithmic_divergence = 0, 0
for pole in (z, 1 / z):
    regular_part = sp.cancel((x + pole) ** 4 * integrand)
    for power in range(1, 5):
        coefficient = sp.factor(
            sp.diff(regular_part, x, 4 - power).subs(x, -pole)
            / sp.factorial(4 - power)
        )
        if power == 1:
            logarithmic_divergence += coefficient
            flat -= coefficient * sp.log(pole)
        else:
            flat += coefficient * pole ** (1 - power) / (power - 1)
assert sp.factor(logarithmic_divergence) == 0
flat = sp.factor(flat)

cross_kernel = sp.Rational(1, 4) - sp.log(z) / (2 * (z - 1 / z))
curvature = sp.factor(
    (
        (connection[0, 0] ** 2 + connection[1, 1] ** 2) / 2
        + 2 * connection[0, 1] ** 2 * cross_kernel
    ) / 4
)
special_z = (3 + sp.sqrt(5)) / 2


def specialize(expression):
    log_coefficient = sp.factor(sp.expand(expression).coeff(sp.log(z), 1))
    rational_part = sp.factor(expression - log_coefficient * sp.log(z))
    return (
        sp.simplify(rational_part.subs(z, special_z))
        + sp.simplify(log_coefficient.subs(z, special_z)) * sp.log(special_z)
    )


coefficient_a = specialize(curvature)
coefficient_b = specialize(flat)
expected_a = sp.Rational(1, 10) - sp.sqrt(5) * sp.log(special_z) / 100
expected_b = -sp.Rational(73, 1200) + 19 * sp.sqrt(5) * sp.log(special_z) / 1000
assert sp.simplify(coefficient_a - expected_a) == 0
assert sp.simplify(coefficient_b - expected_b) == 0
frequency_squared = sp.Rational(48, 49)
threshold = sp.expand(
    coefficient_a * frequency_squared
    + coefficient_b * frequency_squared**2
    - sp.Rational(5, 96)
)
expected_threshold = (
    -sp.Rational(72029, 5762400)
    + sp.Rational(2532, 300125) * sp.sqrt(5) * sp.log(special_z)
)
assert sp.simplify(threshold - expected_threshold) == 0
lower_bound = -sp.Rational(72029, 5762400) + 2 * sp.Rational(2532, 300125)
assert lower_bound == sp.Rational(125999, 28812000)
assert lower_bound > 0
print("Curvature A:", coefficient_a)
print("Flat B:", coefficient_b)
print("Threshold at nu^2=48/49:", expected_threshold)
print("Numerical threshold:", sp.N(expected_threshold, 35))
print("Strict rational lower bound:", lower_bound)
print("Bounded-connection calculation passed.")
