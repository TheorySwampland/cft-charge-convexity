# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Exact rational-integral threshold for a two-by-two chiral mass chain."""

import sympy as sp

x, z = sp.symbols("x z", positive=True)
resolvent = sp.diag(1 / (x + z), 1 / (x + 1 / z))
connection = sp.Matrix(
    [[z - 3, -4 * sp.sqrt(z)], [-4 * sp.sqrt(z), 1 - 3 * z]]
) / (2 * (1 + z))
commutator = sp.Matrix([[0, 2], [-2, 0]])
rb = resolvent * connection
rk = resolvent * commutator
integrand = sp.factor(
    x
    / 8
    * (
        -2 * x * sp.trace(rb * rb * resolvent * connection**2)
        + sp.trace(rk * rk * resolvent * connection**2)
        + 2 * x**2 * sp.trace(rb**4)
        - 3 * x * sp.trace(rb * rb * rk * rk)
        - sp.Rational(3, 2) * x * sp.trace(rb * rk * rb * rk)
        + sp.trace(rk**4) / 4
    )
)

# Integrate the two fourth-order poles. The divergent logarithms cancel.
flat = 0
log_sum = 0
for pole in (z, 1 / z):
    regular_part = sp.cancel((x + pole) ** 4 * integrand)
    for power in range(1, 5):
        coefficient = sp.factor(
            sp.diff(regular_part, x, 4 - power).subs(x, -pole)
            / sp.factorial(4 - power)
        )
        if power == 1:
            log_sum += coefficient
            flat -= coefficient * sp.log(pole)
        else:
            flat += coefficient * pole ** (1 - power) / (power - 1)
assert sp.factor(log_sum) == 0
flat = sp.factor(flat)

cross_kernel = sp.Rational(1, 4) - sp.log(z) / (2 * (z - 1 / z))
curvature = sp.factor(
    (
        (connection[0, 0] ** 2 + connection[1, 1] ** 2) / 2
        + 2 * connection[0, 1] ** 2 * cross_kernel
    )
    / 4
)
golden_ratio_squared = (3 + sp.sqrt(5)) / 2


def specialize(expression):
    logarithm_coefficient = sp.factor(sp.expand(expression).coeff(sp.log(z), 1))
    rational_part = sp.factor(expression - logarithm_coefficient * sp.log(z))
    return sp.simplify(rational_part.subs(z, golden_ratio_squared)) + sp.simplify(
        logarithm_coefficient.subs(z, golden_ratio_squared)
    ) * sp.log(golden_ratio_squared)


coefficient_a = specialize(curvature)
coefficient_b = specialize(flat)
expected_a = sp.Rational(17, 80) - sp.sqrt(5) * sp.log(golden_ratio_squared) / 25
expected_b = -sp.Rational(157, 480) + 3 * sp.sqrt(5) * sp.log(golden_ratio_squared) / 25
assert sp.simplify(coefficient_a - expected_a) == 0
assert sp.simplify(coefficient_b - expected_b) == 0
physical = sp.simplify(coefficient_a + coefficient_b - sp.Rational(5, 96))
expected = -sp.Rational(1, 6) + 2 * sp.sqrt(5) * sp.log(golden_ratio_squared) / 25
assert sp.simplify(physical - expected) == 0
lower_bound = -sp.Rational(1, 6) + sp.Rational(4, 25) * (1 + sp.Rational(1, 15))
assert lower_bound == sp.Rational(1, 250)

print("Curvature coefficient A:", coefficient_a)
print("Flat coefficient B:", coefficient_b)
print("Vacuum-subtracted threshold:", expected)
print("Numerical value:", sp.N(expected, 35))
print("Exact positive lower bound:", lower_bound)
print("Rational-integral derivation passed.")
