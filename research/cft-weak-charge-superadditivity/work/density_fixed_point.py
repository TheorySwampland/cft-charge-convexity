# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Derive an isolated two-coupling zero of the resummed density beta function."""

import sympy as sp

p, v = sp.symbols("p v", real=True)
matrix = sp.Matrix([
    [p, v / 2, 0, v / 2],
    [v / 2, 0, -v / 2, 0],
    [0, -v / 2, -p, -v / 2],
    [v / 2, 0, -v / 2, 0],
])
inverse = (matrix**2 + 16 * sp.eye(4)).inv()
chain_even = 32 * matrix * inverse
chain_odd = 8 * matrix**2 * inverse
diagonal = sp.diag(*chain_odd.diagonal())
hadamard_cross = chain_even.multiply_elementwise(chain_odd)
hadamard_difference = (
    chain_even.multiply_elementwise(chain_even)
    - chain_odd.multiply_elementwise(chain_odd)
)
flow = (
    diagonal * matrix + matrix * diagonal + hadamard_cross
    + (matrix * hadamard_difference + hadamard_difference * matrix) / 8
    - matrix * hadamard_cross * matrix / 16
)
assert sp.factor(flow[1, 1]) == 0
assert sp.factor(flow[0, 1] - flow[0, 3]) == 0
beta = sp.Matrix([sp.factor(flow[0, 0]), sp.factor(2 * flow[0, 1])])
point = {p: 4 * sp.sqrt(3), v: 8 * sp.sqrt(3)}
assert beta.subs(point).applyfunc(sp.simplify) == sp.zeros(2, 1)
jacobian = beta.jacobian([p, v]).subs(point).applyfunc(sp.simplify)
assert jacobian == sp.Matrix([[-sp.Rational(39, 8), sp.Rational(3, 4)], [-sp.Rational(75, 8), 3]])

print("Scaled beta_p:", beta[0])
print("Scaled beta_v:", beta[1])
print("Mixed zero: p=4 sqrt(3), v=8 sqrt(3)")
print("Scaled Jacobian:", jacobian)
print("Characteristic polynomial:", sp.factor(jacobian.charpoly().as_expr()))
print("All symbolic identities passed.")
