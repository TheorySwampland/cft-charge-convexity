"""Exact polynomial checks for the dressed critical beta contraction."""

import sympy as s


x, y, z, d = s.symbols("x y z d", real=True)


def a(t):
    return 8 * t / (1 + t**2)


def b(t):
    return 8 * t**2 / (1 + t**2)


def check(name, expression):
    assert s.factor(expression) == 0, (name, s.factor(expression))
    print(f"{name}: exact")


m_xy = (b(x) + b(y)) / 2 + (a(x) * a(y) - b(x) * b(y)) / 8
k_xy = (a(x) * b(y) + b(x) * a(y)) / 2
check("positive matrix weight", m_xy - 4 * (x + y) ** 2 / ((1 + x**2) * (1 + y**2)))
check("K matrix weight", k_xy - 32 * x * y * (x + y) / ((1 + x**2) * (1 + y**2)))

s1 = x + y + z
s2 = x * y + y * z + z * x
s3 = x * y * z
omega = 2 * s2**2 - s1 * s2 * s3 + 3 * s3**2


def numerator(u, v, w):
    return u * (v + w) * (u * (v + w) + (1 - u**2) * v * w)


check("cyclic trace numerator", numerator(x, y, z) + numerator(y, z, x) + numerator(z, x, y) - omega)
check("Omega square decomposition", omega - 2 * (s2 - s1 * s3 / 4) ** 2 - (3 - s1**2 / 8) * s3**2)

psi = (x + y) ** 2 - x * y * (x**2 + y**2)
mixed_xy = x * (x + (1 - x**2) * y)
mixed_yx = y * (y + (1 - y**2) * x)
check("mixed trace numerator", mixed_xy + mixed_yx - psi)
check("Psi square decomposition", psi - (x - y) ** 2 - x * y * (4 - x**2 - y**2))

m_scalar = m_xy.subs(y, x)
k_scalar = k_xy.subs(y, x)
beta_scalar = 8 * x * m_scalar + (1 - x**2) * k_scalar
check("scalar beta", beta_scalar - 64 * x**3 * (3 - x**2) / (1 + x**2) ** 2)
check("scalar trace calibration", a(x) * beta_scalar - s.Rational(256, 3) * omega.subs({y: x, z: x}) / (1 + x**2) ** 3)

m_mixed = 8 * d**2 / (1 + x**2)
k_mixed = 64 * d**2 * x / (1 + x**2)
beta_mixed = 8 * x * m_mixed + (1 - x**2) * k_mixed
check("one-finite one-critical beta", beta_mixed - 64 * d**2 * x * (2 - x**2) / (1 + x**2))
check("one-finite one-critical trace calibration", a(x) * beta_mixed - 256 * d**2 * psi.subs(y, x) / (1 + x**2) ** 2)

print("All new contraction identities and calibrations passed.")
