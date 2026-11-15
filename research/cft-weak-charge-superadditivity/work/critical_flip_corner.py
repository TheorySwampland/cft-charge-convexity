# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "sympy>=1.13"]
# ///
"""Exact Jordan-trace beta and Jacobian certificate at the product corner.

No RG root search and no reconstruction of exact coefficients from floats.
"""

import json
from pathlib import Path

import numpy as np
import sympy as s


LABEL = ["n1", "n2", "n3", "diff12R", "diff12I", "diff23R", "diff23I",
         "self1R", "self1I", "diff13R", "diff13I", "sum12R", "sum12I",
         "self2R", "self2I", "sum13R", "sum13I", "sum23R", "sum23I", "self3R", "self3I"]
GROUP = {0: ["n1", "n2", "n3"], 1: ["diff12", "diff23"],
         2: ["self1", "diff13"], 3: ["sum12"], 4: ["self2", "sum13"],
         5: ["sum23"], 6: ["self3"]}


def raw_basis():
    result, scale = [], []
    for label in LABEL:
        matrix = np.zeros((6, 6), dtype=int)
        if label.startswith("n"):
            i = 2 * (int(label[1]) - 1)
            matrix[i, i] = matrix[i + 1, i + 1] = 1
            factor = s.Integer(1)
        elif label.startswith("self"):
            i = 2 * (int(label[4]) - 1)
            if label[-1] == "R":
                matrix[i, i], matrix[i + 1, i + 1] = 1, -1
            else:
                matrix[i, i + 1] = matrix[i + 1, i] = 1
            factor = s.Integer(1)
        else:
            first, second = int(label[-3]) - 1, int(label[-2]) - 1
            if label.startswith("diff"):
                block = np.eye(2, dtype=int) if label[-1] == "R" else np.array([[0, 1], [-1, 0]])
            else:
                block = np.diag([1, -1]) if label[-1] == "R" else np.array([[0, 1], [1, 0]])
            matrix[2*first:2*first+2, 2*second:2*second+2] = block
            matrix[2*second:2*second+2, 2*first:2*first+2] = block.T
            factor = s.sqrt(2)
        result.append(matrix)
        scale.append(factor)
    full = np.zeros((42, 12, 12), dtype=int)
    full[:21, :6, :6] = np.array(result)
    full[21:, 6:, 6:] = np.array(result)
    return full, scale + scale


RAW, SCALE = raw_basis()
TRACE = np.einsum("aij,bjk,cki->abc", RAW, RAW, RAW, optimize=True)
STRUCTURE = {}
for k in range(42):
    for l in range(42):
        STRUCTURE[k, l] = [(int(i), s.Integer(TRACE[i, k, l]) / (2*SCALE[i]*SCALE[k]*SCALE[l]))
                           for i in np.flatnonzero(TRACE[:, k, l])]


def sparse(matrix):
    return [(i, j, value) for (i, j), value in matrix.todok().items() if value]


def pair(left, right):
    output = {}
    for k, m, x in sparse(left):
        for l, n, y in sparse(right):
            for i, a in STRUCTURE[k, l]:
                for j, b in STRUCTURE[m, n]:
                    output[i, j] = output.get((i, j), 0) + x*y*a*b
    return s.MutableSparseMatrix(42, 42, {key: s.simplify(value) for key, value in output.items() if value})


I = s.SparseMatrix.eye(42)
EMBEDDING = {}
for charge, names in GROUP.items():
    sectors = []
    for suffix in ([""] if charge == 0 else ["R", "I"]):
        odd, even = s.zeros(42, len(names)), s.zeros(42, len(names))
        for j, name in enumerate(names):
            index = LABEL.index(name + suffix)
            odd[index, j] = even[index, j] = 1 / s.sqrt(2)
            odd[index + 21, j] = -1 / s.sqrt(2)
            even[index + 21, j] = 1 / s.sqrt(2)
        sectors.append((s.SparseMatrix(odd), s.SparseMatrix(even)))
    EMBEDDING[charge] = sectors


def chart_linear(coordinates):
    answer = s.SparseMatrix.zeros(42)
    cursor = 0
    for charge, names in GROUP.items():
        size = len(names)
        if charge == 2:
            block = s.Matrix([[0, 0], coordinates[cursor:cursor+2]])
            cursor += 2
        else:
            block = s.Matrix(size, size, coordinates[cursor:cursor+size**2])
            cursor += size**2
        for odd, even in EMBEDDING[charge]:
            item = odd * block * even.T
            answer += item + item.T
    return s.SparseMatrix(answer)


def chart_project(matrix):
    result = []
    for charge in GROUP:
        odd, even = EMBEDDING[charge][0]
        block = odd.T * matrix * even
        if charge == 2:
            result += [block[1, 0], block[1, 1]]
        else:
            result += list(block)
    return [s.simplify(value) for value in result]


def main():
    point = [s.Integer(0)] * 22
    point[8] = point[21] = g = -4*s.sqrt(3)
    G = chart_linear(point)
    P, Pprime = s.SparseMatrix.zeros(42), s.SparseMatrix.zeros(42)
    for odd, _ in EMBEDDING[2]:
        u, t = odd[:, 0], odd[:, 1]
        P += u*u.T
        Pprime += t*u.T + u*t.T
    Q = I - P
    inverse = (G*G + 16*I).inv()
    A = 32*G*inverse
    B = 8*G*G*inverse + 8*P
    E = pair(B, I)
    K = pair(A, B)
    H = pair(A, A) - pair(B, B)
    M = E + H/8
    S = M*G + G*M + K - G*K*G/16
    U = M - G*K/16
    base_finite = Q*S*Q
    base_projector = Q*U*P + P*U.T*Q
    assert base_finite == s.zeros(42) and base_projector == s.zeros(42)
    assert P*K*P == s.zeros(42)
    columns = []
    for coordinate in range(23):
        if coordinate < 22:
            direction = [s.Integer(int(i == coordinate)) for i in range(22)]
            dG, dP = chart_linear(direction), s.SparseMatrix.zeros(42)
        else:
            dG, dP = s.SparseMatrix.zeros(42), Pprime
        dG2 = dG*G + G*dG
        d_inverse = -inverse*dG2*inverse
        dA = 32*(dG*inverse + G*d_inverse)
        dB = 8*(dG2*inverse + G*G*d_inverse) + 8*dP
        dK = pair(dA, B) + pair(A, dB)
        dM = pair(dB, I) + (pair(A, dA) - pair(B, dB))/4
        dS = dM*G + M*dG + dG*M + G*dM + dK - (dG*K*G + G*dK*G + G*K*dG)/16
        d_finite = -dP*S*Q + Q*dS*Q - Q*S*dP
        dU = dM - (dG*K + G*dK)/16
        d_rotation = -dP*U*P + Q*dU*P + Q*U*dP
        d_projector = d_rotation + d_rotation.T
        column = chart_project(d_finite)
        column.append(s.simplify(s.trace(Pprime*d_projector)/4))
        columns.append(s.Matrix(column))
        print("Exact Jacobian column", coordinate, flush=True)
    jacobian = s.Matrix.hstack(*columns).applyfunc(s.simplify)
    t = s.Symbol("t")
    polynomial = s.factor(jacobian.charpoly(t).as_expr())
    kernel = jacobian.nullspace()
    result = {"scope": "Exact trace-based product-corner beta/Jacobian certificate; no root search.",
              "point": [str(value) for value in point] + ["0"],
              "full_beta_exactly_zero": True,
              "jacobian": [[str(value) for value in jacobian.row(i)] for i in range(23)],
              "characteristic_polynomial": str(polynomial),
              "jacobian_rank": jacobian.rank(),
              "kernel": [[str(value) for value in vector] for vector in kernel]}
    destination = Path(__file__).with_name("critical-flip-corner.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print("Characteristic polynomial:", polynomial)
    print("Kernel:", kernel)
    print("Saved", destination)


if __name__ == "__main__":
    main()
