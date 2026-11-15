"""Check the algebra in cone-spectrum.md; this is quantum mechanics, not a CFT.

Run with: uv run --with sympy work/cone-spectrum.py
"""

import sympy as sp

t, epsilon = sp.symbols("t epsilon", real=True)
q = sp.symbols("q", positive=True)
h = 1 + epsilon * t**4 * (1 - t**2)
log_derivative = -q * t / (1 - t**2)
second_ratio = sp.diff(log_derivative, t) + log_derivative**2
operator_ratio = (
    -(1 - t**2) * second_ratio
    + (2 * t - (1 - t**2) * sp.diff(h, t) / (2 * h)) * log_derivative
    + q**2 / ((1 - t**2) * h)
)
residual = epsilon * q * t**4 * (2 - q - 3 * t**2) / h
assert sp.simplify(operator_ratio - q * (q + 1) - residual) == 0

moment = sp.Rational(3, 4) * (q + 1) / (
    (q + sp.Rational(3, 2))
    * (q + sp.Rational(5, 2))
    * (q + sp.Rational(7, 2))
)
eigenvalue_derivative = -q * (2 * q + 1) * moment / 2
degree_derivative = eigenvalue_derivative / (2 * q + 1)
assert sp.limit(eigenvalue_derivative, q, sp.oo) == -sp.Rational(3, 4)
assert sp.limit(q * degree_derivative, q, sp.oo) == -sp.Rational(3, 8)

print("Angular residual identity: verified")
print("d lambda_q / d epsilon at zero:", sp.factor(eigenvalue_derivative))
print("d nu_q / d epsilon at zero:", sp.factor(degree_derivative))
print("Large-q limits: lambda derivative = -3/4; q * nu derivative = -3/8")
