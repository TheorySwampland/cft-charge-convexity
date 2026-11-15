# /// script
# requires-python = ">=3.11"
# ///
"""Exact primal/dual certificates for aligned hypertoric maxima."""

from fractions import Fraction as F
from math import lcm


def certificate(name, columns, flavor, lagrange, optimum, weight):
    columns = [tuple(map(F, col)) for col in columns]
    flavor = list(map(F, flavor))
    lagrange = list(map(F, lagrange))
    optimum = F(optimum)
    weight = list(map(F, weight))
    residual = [b - sum(a * x for a, x in zip(col, lagrange))
                for col, b in zip(columns, flavor)]
    assert all(abs(r) <= optimum for r in residual)
    assert all(s >= 0 for s in weight) and sum(weight) == 1
    sign = [0 if not s else (1 if r > 0 else -1)
            for r, s in zip(residual, weight)]
    assert all(not s or abs(r) == optimum for r, s in zip(residual, weight))
    assert all(sum(s * e * col[j] for s, e, col in zip(weight, sign, columns)) == 0
               for j in range(len(lagrange)))
    assert sum(s * r * r for s, r in zip(weight, residual)) == optimum**2
    denominator = lcm(*(s.denominator for s in weight))
    exponent = [int(s * denominator) for s in weight]
    degree = sum(exponent)
    charge = sum(m * e * b for m, e, b in zip(exponent, sign, flavor))
    assert charge == optimum * degree
    print(name, {"lambda": lagrange, "max_norm_squared": optimum**2,
                 "residual": residual, "weight": weight,
                 "exponent": exponent, "sign": sign,
                 "degree": degree, "charge": charge})


certificate("rank_one", [(1,), (2,), (3,)], [0, 1, 0], [F(1, 5)], F(3, 5),
            [0, F(3, 5), F(2, 5)])
certificate("rank_two", [(1, 0), (0, 1), (1, 1)], [0, 0, 1],
            [F(1, 3), F(1, 3)], F(1, 3), [F(1, 3)] * 3)
