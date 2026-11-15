# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "sympy>=1.13"]
# ///
"""Exact center cubic at the charged-flip product corner.

Uses the complete Sym4+ and Sym4- Jordan basis for species1,2. The fixed
species3 factor decouples. No float fitting or numerical root search.
"""

import json
from pathlib import Path

import numpy as np
import sympy as s

import critical_flip_corner as corner


LOCAL_CHANNEL = [0, 1, 3, 4, 7, 8, 11, 12, 13, 14]
CHANNEL = LOCAL_CHANNEL + [index + 21 for index in LOCAL_CHANNEL]
RAW = corner.RAW[CHANNEL]
SCALE = [corner.SCALE[index] for index in CHANNEL]
TRACE = np.einsum("aij,bjk,cki->abc", RAW, RAW, RAW, optimize=True)
STRUCTURE = {}
for k in range(20):
    for l in range(20):
        STRUCTURE[k, l] = [(int(i), s.Integer(TRACE[i, k, l]) / (2*SCALE[i]*SCALE[k]*SCALE[l]))
                           for i in np.flatnonzero(TRACE[:, k, l])]


def pair(left, right):
    output = {}
    for k, m, x in corner.sparse(left):
        for l, n, y in corner.sparse(right):
            for i, first in STRUCTURE[k, l]:
                for j, second in STRUCTURE[m, n]:
                    output[i, j] = output.get((i, j), 0) + x*y*first*second
    return s.MutableSparseMatrix(20, 20, {key: s.expand(value) for key, value in output.items() if value})


def project(matrix):
    embedded = s.MutableSparseMatrix(42, 42, {
        (CHANNEL[i], CHANNEL[j]): value for i, j, value in corner.sparse(matrix)
    })
    return corner.chart_project(embedded)


def main():
    a, b, c, d = s.symbols("a b c d", real=True)
    coordinates = [s.Integer(0)] * 22
    coordinates[3], coordinates[4], coordinates[16] = a, b, c
    coordinates[9], coordinates[15] = d, -d
    G = s.SparseMatrix(corner.chart_linear(coordinates).extract(CHANNEL, CHANNEL))
    P = s.SparseMatrix.zeros(20)
    for odd, _ in corner.EMBEDDING[2]:
        direction = odd[:, 0].extract(CHANNEL, [0])
        P += direction * direction.T
    I = s.SparseMatrix.eye(20)
    Q = I - P
    G2, G3 = G*G, G*G*G
    m2 = pair(G2, I)/2 + pair(G, G)/2 - pair(P, G2)
    cubic = Q * (m2*G + G*m2 + pair(G, G2) - pair(G3, P) - G*pair(G, P)*G) * Q
    projected = [s.expand(value) for value in project(cubic)]
    indices = [0, 1, 3, 4, 9, 15, 16]
    outside = [s.simplify(value) for index, value in enumerate(projected) if index not in indices]
    assert outside == [0] * len(outside)
    center = s.Matrix([projected[3], projected[4], projected[16], (projected[9]-projected[15])/2])
    fast = s.Matrix([projected[0], projected[1], (projected[9]+projected[15])/2])
    expected_center = s.Matrix([
        (2*a**3 + 3*a**2*b + 4*a*b**2 + 8*a*c**2 + 8*a*d**2 + 4*b*d**2)/4,
        (a**3 + 4*a**2*b + 4*a*d**2 + 12*b**3 + 16*b*c**2 + 8*b*d**2 + 8*c**3)/4,
        c*(a**2 + 2*b**2 + 3*b*c + c**2),
        d*(a**2 + a*b + b**2 + 3*d**2)/2,
    ])
    expected_fast = s.Matrix([a*d**2, b*d**2, d**2*(3*a + 3*b - 2*c)/4])
    assert (center - expected_center).applyfunc(s.expand) == s.zeros(4, 1)
    assert (fast - expected_fast).applyfunc(s.expand) == s.zeros(3, 1)
    weighted = s.expand(a*center[0] + b*center[1] + 2*c*center[2] + 4*d*center[3])
    sos = (a**2*(a+b)**2/2 + 3*a**2*b**2/2 + 4*a**2*c**2
           + 4*d**2*(a**2+a*b+b**2) + 3*b**4 + 2*c**2*(2*b+c)**2 + 6*d**4)
    assert s.expand(weighted - sos) == 0
    output = {
        "scope": "Exact20-channel Jordan-trace center cubic and strict quartic positivity certificate; no numerical fitting or root search.",
        "channel_basis": [corner.LABEL[i] + "+" for i in LOCAL_CHANNEL] + [corner.LABEL[i] + "-" for i in LOCAL_CHANNEL],
        "center_coordinates": {"a": "x3", "b": "x4", "c": "x16", "d": "(x9-x15)/2"},
        "fast_coordinates": {"p": "x0", "q": "x1", "e": "(x9+x15)/2"},
        "projected_cubic": {"x" + str(i): str(projected[i]) for i in indices},
        "center_cubic": {name: str(s.factor(value)) for name, value in zip("abcd", center)},
        "fast_cubic": {name: str(s.factor(value)) for name, value in zip(("p", "q", "e"), fast)},
        "fast_stationary_slaving_cubic": {name: str(s.factor(-value/8)) for name, value in zip(("p", "q", "e"), fast)},
        "weighted_quartic": str(weighted),
        "sum_of_squares": str(sos),
        "outside_seven_sector_exactly_zero": True,
        "center_formula_exactly_verified": True,
        "fast_formula_exactly_verified": True,
        "sum_of_squares_exactly_verified": True,
        "strict_positivity_argument": "If the nonnegative sum vanishes, 3*b^4 and6*d^4 force b=d=0; the remainder is a^4/2+4*a^2*c^2+2*c^4, forcing a=c=0.",
        "local_isolation_argument": "The three fast directions have invertible linearization8I. Analytic stationary slaving starts at cubic order and cannot change the projected cubic. The strictly positive weighted quartic has a positive minimum on the unit sphere; the reduced higher-order remainder is O(|center|^6) after contraction. Hence no nonzero reduced beta zero exists sufficiently near the corner. The full19-dimensional fast complement has invertible linearization, and exact invariance of this seven-dimensional sector makes its stationary slaving identical to the full unique slaving.",
    }
    destination = Path(__file__).with_name("critical-flip-center.json")
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print("Center cubic:", center)
    print("Fast cubic:", fast)
    print("Stationary fast slaving:", -fast/8)
    print("Weighted quartic:", s.factor(weighted))
    print("Exact SOS difference:", s.expand(weighted-sos))
    print("Saved", destination)


if __name__ == "__main__":
    main()
