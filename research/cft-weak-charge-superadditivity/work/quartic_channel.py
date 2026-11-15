# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Exact invariant enumeration and flavor-matrix algebra.

Run: uv run research/cft-weak-charge-superadditivity/work/quartic_channel.py
This is not a loop integration or a computation of beta functions.
"""

from itertools import combinations_with_replacement

import sympy as sp


def off_diagonal(i, j, value=1):
    matrix = sp.zeros(4)
    matrix[i, j] = matrix[j, i] = value
    return matrix


def bilinear(matrix, vector):
    return sp.expand((vector.T * matrix * vector)[0] / 2)


def invariant_enumeration():
    """Degree-two products of O(N)-singlet vector bilinears."""
    channel_charge = {
        "P": 0, "C": 0,
        "U": 6, "Ub": -6,
        "V": 2, "Vb": -2,
        "W": 4, "Wb": -4,
        "Z": 2, "Zb": -2,
    }
    conjugate_channel = {
        "P": "P", "C": "C",
        "U": "Ub", "Ub": "U",
        "V": "Vb", "Vb": "V",
        "W": "Wb", "Wb": "W",
        "Z": "Zb", "Zb": "Z",
    }
    labels = [(channel, block) for block in ("p", "m")
              for channel in channel_charge]
    label_index = {label: index for index, label in enumerate(labels)}
    monomials = [
        pair for pair in combinations_with_replacement(range(len(labels)), 2)
        if sum(channel_charge[labels[index][0]] for index in pair) == 0
    ]
    monomial_index = {pair: index for index, pair in enumerate(monomials)}

    def permutation(conjugate=False, exchange=False):
        result = sp.zeros(len(monomials))
        for column, pair in enumerate(monomials):
            transformed = []
            for index in pair:
                channel, block = labels[index]
                if conjugate:
                    channel = conjugate_channel[channel]
                if exchange:
                    block = {"p": "m", "m": "p"}[block]
                transformed.append(label_index[channel, block])
            row = monomial_index[tuple(sorted(transformed))]
            result[row, column] = 1
        return result

    charge_conjugation = permutation(conjugate=True)
    block_exchange = permutation(exchange=True)
    identity = sp.eye(len(monomials))
    assert charge_conjugation**2 == identity
    assert block_exchange**2 == identity
    assert charge_conjugation * block_exchange == block_exchange * charge_conjugation
    projector = (identity + charge_conjugation) * (identity - block_exchange) / 4
    time_reversal_only = (identity - charge_conjugation * block_exchange) / 2
    assert len(monomials) == 34
    assert projector.rank() == 10
    assert time_reversal_only.rank() == 12

    def vector(terms):
        result = sp.zeros(len(monomials), 1)
        for coefficient, left, right in terms:
            pair = tuple(sorted((label_index[left], label_index[right])))
            result[monomial_index[pair]] += coefficient
        return result

    basis = {}
    for left, right, name in [
        ("P", "P", "P_squared"),
        ("C", "C", "C_squared"),
        ("P", "C", "PC"),
        ("U", "Ub", "U_norm"),
        ("V", "Vb", "V_norm"),
        ("W", "Wb", "W_norm"),
        ("Z", "Zb", "Z_norm"),
    ]:
        basis[name] = vector([
            (1, (left, "p"), (right, "p")),
            (-1, (left, "m"), (right, "m")),
        ])
    half = sp.Rational(1, 2)
    basis["VZ_real"] = vector([
        (half, ("Vb", "p"), ("Z", "p")),
        (half, ("V", "p"), ("Zb", "p")),
        (-half, ("Vb", "m"), ("Z", "m")),
        (-half, ("V", "m"), ("Zb", "m")),
    ])
    basis["cross_PC"] = vector([
        (1, ("P", "p"), ("C", "m")),
        (-1, ("C", "p"), ("P", "m")),
    ])
    basis["cross_VZ_real"] = vector([
        (half, ("Vb", "p"), ("Z", "m")),
        (half, ("V", "p"), ("Zb", "m")),
        (-half, ("Zb", "p"), ("V", "m")),
        (-half, ("Z", "p"), ("Vb", "m")),
    ])
    for element in basis.values():
        assert projector * element == element
    assert sp.Matrix.hstack(*basis.values()).rank() == 10
    print("Neutral bilinear-product monomials:", len(monomials))
    print("Complete C-even/T-odd quartic basis dimension:", len(basis))
    print("T-only dimension if the extra exact C symmetry is discarded:", time_reversal_only.rank())


def matrix_algebra():
    a, b, c, d, e, f, tau = sp.symbols("a b c d e f tau", real=True)
    p = sp.diag(1, 1, 0, 0)
    q = sp.diag(0, 0, 1, 1)
    ur = sp.diag(1, -1, 0, 0)
    ui = off_diagonal(0, 1)
    vr = sp.diag(0, 0, 1, -1)
    vi = off_diagonal(2, 3)
    wr = off_diagonal(0, 2) - off_diagonal(1, 3)
    wi = off_diagonal(0, 3) + off_diagonal(1, 2)
    zr = off_diagonal(0, 2) + off_diagonal(1, 3)
    zi = off_diagonal(1, 2) - off_diagonal(0, 3)
    basis = [p, q, ur, ui, vr, vi, wr, wi, zr, zi]
    gram = sp.Matrix([[sp.trace(left * right) for right in basis] for left in basis])
    assert gram == sp.diag(2, 2, 2, 2, 2, 2, 4, 4, 4, 4)
    assert sp.Matrix.hstack(*(matrix.reshape(16, 1) for matrix in basis)).rank() == 10

    t = c * (vr + sp.I * vi) + d * (zr + sp.I * zi)
    tw = wr + sp.I * wi
    tu = ur + sp.I * ui
    density = a * p + b * q
    assert sp.simplify(t**2 - 2 * c * d * tw) == sp.zeros(4)
    assert sp.simplify(t**3 - 4 * c * d**2 * tu) == sp.zeros(4)
    assert sp.simplify(t * density * t - 2 * b * c * d * tw) == sp.zeros(4)
    assert sp.simplify(
        density * t + t * density
        - 2 * b * c * (vr + sp.I * vi)
        - (a + b) * d * (zr + sp.I * zi)
    ) == sp.zeros(4)

    s, tfield, x, y = sp.symbols("s t x y", real=True)
    real_vector = sp.Matrix([s, tfield, x, y])
    assert bilinear(vr + sp.I * vi, real_vector) == sp.expand((x + sp.I*y)**2 / 2)
    assert bilinear(zr + sp.I * zi, real_vector) == sp.expand((s + sp.I*tfield)*(x - sp.I*y))
    assert bilinear(tw, real_vector) == sp.expand((s + sp.I*tfield)*(x + sp.I*y))
    assert bilinear(tu, real_vector) == sp.expand((s + sp.I*tfield)**2 / 2)

    gp, gc = -e*a/tau, -f*b/tau
    gs, gx = -(e*b + f*a)/tau, (e*b - f*a)/tau
    assert sp.factor(gs**2 - gx**2 - 4*gp*gc) == 0

    print("Bilinear Gram matrix diagonal:", list(gram.diagonal()))
    print("Verified T^2=2cd T_W; T^3=4cd^2 T_U; TDT=2bcd T_W.")
    print("Verified restricted density relation g_s^2-g_x^2=4g_Pg_C.")
    print("Crossed-chain q=4 contraction coefficient:", 4*b*c**2*d**2)


def independence_example():
    chi = sp.Matrix([2, sp.I])
    psi_values = [sp.Matrix([3, 14*sp.I]), sp.Matrix([13, -6*sp.I])]
    data = []
    for psi in psi_values:
        density_p = (psi.conjugate().T * psi)[0] / 2
        density_c = (chi.conjugate().T * chi)[0] / 2
        v = (chi.T * chi)[0] / 2
        z = (psi.T * chi.conjugate())[0]
        w = (psi.T * chi)[0]
        data.append((density_p, density_c, v, z, sp.expand(w*sp.conjugate(w))))
    assert data[0][:-1] == data[1][:-1]
    assert (data[0][-1], data[1][-1]) == (64, 1024)
    print("Independent q=4 channel at N=2:", data)


if __name__ == "__main__":
    invariant_enumeration()
    matrix_algebra()
    independence_example()
