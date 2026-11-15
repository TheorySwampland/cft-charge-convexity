# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Algebra for the saturated regular Sasakian cone in kahler-saturation.md."""

import sympy as sp

a, u = sp.symbols("a u", real=True)
radius = sp.symbols("rho", positive=True)
endpoint = sp.Rational(1, 3)
epsilon = sp.Rational(9, 4)
height = sp.Rational(5, 36)
f = height - a**2 - epsilon * a**4
h = 4 * (a**2 + f)

assert f.subs(a, endpoint) == 0
assert f.subs(a, -endpoint) == 0
assert sp.diff(f, a).subs(a, endpoint) == -1
assert sp.diff(f, a).subs(a, -endpoint) == 1
assert sp.diff(h, a).subs(a, 0) == 0
assert sp.diff(h, a, 2).subs(a, 0) == 0
assert sp.diff(h, a, 4).subs(a, 0) == -216

fu = sp.factor(f.subs(a, u / 3))
assert sp.factor(fu - (1 - u**2) * (5 + u**2) / 36) == 0
log_ratio = 2 * sp.atanh(u) + 2 * sp.atan(u / sp.sqrt(5)) / sp.sqrt(5)
assert sp.simplify(sp.diff(log_ratio, u) - sp.Rational(1, 3) / fu) == 0

x1 = (
    sp.Rational(3, 2) * sp.log(radius)
    + sp.Rational(1, 4) * sp.log(5 / (5 + u**2))
    + sp.log(1 + u) / 2
    + sp.atan(u / sp.sqrt(5)) / (2 * sp.sqrt(5))
)
x2 = (
    sp.Rational(3, 2) * sp.log(radius)
    + sp.Rational(1, 4) * sp.log(5 / (5 + u**2))
    + sp.log(1 - u) / 2
    - sp.atan(u / sp.sqrt(5)) / (2 * sp.sqrt(5))
)
assert sp.simplify(sp.diff(x1, u) - (endpoint - u / 3) / (12 * endpoint * fu)) == 0
assert sp.simplify(sp.diff(x2, u) + (endpoint + u / 3) / (12 * endpoint * fu)) == 0

frequency = 1 / sp.sqrt(h.subs(a, 0))
rotation = sp.simplify(frequency * 2 * sp.sqrt(height))
assert rotation == 1
print("Smooth pole slopes:", sp.diff(f, a).subs(a, -endpoint), sp.diff(f, a).subs(a, endpoint))
print("Flavor inertia:", sp.factor(h))
print("Projected four-dimensional slope:", frequency)
print("Holomorphic coordinate weight:", 1 / (2 * endpoint))
print("Transverse gyroscopic magnitude:", rotation)
print("Holomorphic-coordinate and saturation identities passed.")
