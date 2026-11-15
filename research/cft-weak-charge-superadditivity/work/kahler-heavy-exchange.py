# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Symbolic coefficient match for conformal heavy-chiral exchange."""

import sympy as sp

nu, omega = sp.symbols("nu omega", real=True)
box_f = omega**2
mixed_source = 2 * nu * omega + nu**2 - 1
paneitz = omega**2 * (omega**2 - 4)
mixed = mixed_source**2 + 2 * box_f * mixed_source + 4 * omega**2
total = ((nu + omega) ** 2 - 1) ** 2
assert sp.expand(paneitz + mixed - total) == 0

example = {nu: 2 / sp.sqrt(5), omega: -3 / sp.sqrt(5)}
values = tuple(sp.simplify(term.subs(example)) for term in (paneitz, mixed, total))
assert values == (-sp.Rational(99, 25), sp.Rational(115, 25), sp.Rational(16, 25))
assert sp.simplify((omega + 3 * nu / 2).subs(example)) == 0
print("Lagrangian coefficients (Paneitz, mixed, total):", values)
print("Total fixed-charge coefficient divided by pi^2 c:", -2 * values[2])
print("Conformal-square decomposition passed.")
