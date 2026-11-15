# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Check the inverse-mass sign under a source-free critical scale equation."""

import sympy as sp

a, b, x = sp.symbols("a b x", positive=True)
z = sp.symbols("z", real=True)
total = a + b
difference = a - b
radial = a**2 - a * b + b**2
mean_shift = sp.Rational(1, 4) - x
shift_1 = mean_shift + b * z
shift_2 = mean_shift - a * z
t1 = shift_1 - sp.Rational(1, 12)
t2 = shift_2 - sp.Rational(1, 12)

boson = (
    -(t1 + x * difference * (a + 3 * b) / (3 * total**2)) ** 2 / (8 * a)
    -(t2 - x * difference * (3 * a + b) / (3 * total**2)) ** 2 / (8 * b)
    - total / (360 * a * b)
    - 8 * x**2 * difference**2 / (45 * total**3)
)
fermion = (
    -total / (240 * a * b)
    + x / (6 * total)
    - 2 * x**2 * (2 * a**2 + a * b + 2 * b**2) / (15 * total**3)
)
coefficient = sp.factor(boson + fermion)
z_star = sp.factor(sp.solve(sp.diff(coefficient, z), z)[0])
maximum = sp.factor(coefficient.subs(z, z_star))

c2 = 16 * a * b * (9 * a**4 - 4 * a**3 * b + 38 * a**2 * b**2 - 4 * a * b**3 + 9 * b**4)
c1 = -8 * a * b * total**2 * (7 * a**2 - 2 * a * b + 7 * b**2)
c0 = total**4 * (2 * a**2 - a * b + 2 * b**2)
numerator = c2 * x**2 + c1 * x + c0
denominator = 288 * a * b * total**3 * radial
assert sp.factor(maximum + numerator / denominator) == 0
assert sp.factor(coefficient - maximum + total * radial * (z - z_star)**2 / (8 * a * b)) == 0
discriminant = sp.factor(c1**2 - 4 * c2 * c0)
expected = -384 * a * b * difference**2 * total**4 * radial * (3 * a**2 - 2 * a * b + 3 * b**2)
assert sp.factor(discriminant - expected) == 0

common_shift = sp.factor(coefficient.subs(z, 0))
common_expected = -(total**2 * (4 * x - 1)**2 + 32 * difference**2 * x**2) / (96 * a * b * total)
assert sp.factor(common_shift - common_expected) == 0

print("Weighted scale constraint: a F1 + b F2 = (a+b)(1/4-nu^2)")
print("Optimal shift difference z:", z_star)
print("Discriminant of the negative-bound numerator:", discriminant)
print("Common-shift coefficient:", common_shift)
print("Equal-mass common-shift coefficient:", sp.factor(common_shift.subs(b, a)))
print("All symbolic identities passed.")
