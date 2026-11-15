# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Exact source-free charged-projector orientation flows for six real fields."""
import sympy as s

a, b, r = s.symbols("a b r", real=True)


def self_pair(flavor):
    real, imag = s.zeros(6), s.zeros(6)
    i = 2 * flavor
    real[i, i], real[i + 1, i + 1] = 1, -1
    imag[i, i + 1] = imag[i + 1, i] = 1
    return real, imag


def cross_pair(first, second, kind):
    real, imag = s.zeros(6), s.zeros(6)
    blocks = (s.eye(2), s.Matrix([[0, 1], [-1, 0]])) if kind == "diff" else (s.diag(1, -1), s.Matrix([[0, 1], [1, 0]]))
    for matrix, block in zip((real, imag), blocks):
        for i in range(2):
            for j in range(2):
                matrix[2 * first + i, 2 * second + j] = block[i, j] / s.sqrt(2)
                matrix[2 * second + j, 2 * first + i] = block[i, j] / s.sqrt(2)
    return real, imag


for charge, first, second in ((2, self_pair(0), cross_pair(0, 2, "diff")), (4, self_pair(1), cross_pair(0, 2, "sum"))):
    real = a * first[0] + b * second[0]
    imag = a * first[1] + b * second[1]
    tangent = -b * first[0] + a * second[0]
    beta_theta = s.factor(s.trace(tangent * (2 * real**3 + real * imag**2 + imag * real * imag)))
    beta_ratio = s.factor(-(1 + r**2) * beta_theta.subs({a: r / s.sqrt(1 + r**2), b: 1 / s.sqrt(1 + r**2)}))
    print("Charge", charge, "beta_theta", beta_theta, "beta_ratio", beta_ratio)
    eigenvalue = s.Symbol("lambda")
    print("Real mass characteristic polynomial", s.factor((eigenvalue * s.eye(6) - real).det()))
    mixed = {a: s.sqrt(s.Rational(2, 3)), b: s.sqrt(s.Rational(1, 3))} if charge == 2 else {a: s.sqrt(s.Rational(1, 3)), b: s.sqrt(s.Rational(2, 3))}
    kr, ki = real.subs(mixed), imag.subs(mixed)
    vector_gamma = (kr**2 + ki**2).applyfunc(s.simplify)
    critical_gamma = s.simplify(-s.trace(kr**2 * (kr**2 + ki**2) + kr**4 + kr * ki * kr * ki))
    print("Mixed-root vector hatted gamma diagonal", list(vector_gamma.diagonal()))
    print("Mixed-root critical hatted gamma", critical_gamma)
