# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "sympy>=1.13"]
# ///
"""Exact Jordan-trace calculation of the critical source-free local Jacobian."""
import numpy as np
import sympy as s

import quartic_running as qr

raw = qr.raw_basis()
traces = np.einsum("aij,bjk,cki->abc", raw, raw, raw, optimize=True)
scales = [s.sqrt(s.Integer(np.trace(t @ t)) / 2) for t in raw]
vectors = {}
for k in range(20):
    for l in range(20):
        vectors[k, l] = [(i, s.Integer(traces[i, k, l]) / (2 * scales[i] * scales[k] * scales[l])) for i in range(20) if traces[i, k, l]]


def pair(left, right):
    answer = s.zeros(20)
    first = [(k, m, left[k, m]) for k in range(20) for m in range(20) if left[k, m]]
    second = [(l, n, right[l, n]) for l in range(20) for n in range(20) if right[l, n]]
    for k, m, a in first:
        for l, n, b in second:
            for i, x in vectors[k, l]:
                for j, y in vectors[m, n]:
                    answer[i, j] += a * b * x * y
    return answer.applyfunc(s.simplify)


real, imag = s.zeros(20, 1), s.zeros(20, 1)
for offset, sign in ((0, 1), (10, -1)):
    real[offset + 4] = sign / s.sqrt(3)
    real[offset + 8] = sign / s.sqrt(6)
    imag[offset + 5] = sign / s.sqrt(3)
    imag[offset + 9] = sign / s.sqrt(6)
P = real * real.T + imag * imag.T
Q = s.eye(20) - P
E = pair(P, s.eye(20)) - pair(P, P)
columns = []
for index in (0, 1, 2, 3, 4, 6, 8, 9):
    coefficients = np.zeros(10, dtype=int)
    coefficients[index] = 1
    twice_raw = qr.raw_coupling_twice(coefficients)
    G = s.Matrix(20, 20, lambda i, j: s.Integer(twice_raw[i, j]) * scales[i] * scales[j] / 2)
    G = Q * G * Q
    beta = (8 * Q * (E * G + G * E + 2 * pair(G, P)) * Q).applyfunc(s.simplify)
    columns.append(s.Matrix([
        beta[0, 0], beta[1, 1], 2 * beta[0, 1], 2 * beta[0, 11], beta[2, 2], beta[6, 6] / 2,
        s.sqrt(2) * beta[4, 8] - beta[4, 4] / 2 - beta[8, 8],
        s.sqrt(2) * beta[4, 18] + beta[4, 4] / 2 - beta[8, 8],
    ]))
J = s.Matrix.hstack(*columns).applyfunc(s.simplify)
x = s.Symbol("x")
print("Exact Jacobian:", J)
print("Characteristic polynomial:", s.factor(J.charpoly(x).as_expr()))
f = 6561*x**5 - 113724*x**4 + 594864*x**3 - 1101888*x**2 + 672768*x - 114688
print("Positive-rescaled Sturm chain:")
for p in s.sturm(f, x):
    print(s.Poly(p, x).clear_denoms()[1].primitive()[1].as_expr())
