# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Derive the one-loop four-field Wess-Zumino candidate.

Run with: uv run research/cft-weak-charge-superadditivity/work/wess_zumino_candidate.py

The tensor beta function is Eq. (2.1) of arXiv:2107.14515v1.
All dimensionless tensor couplings below are measured in units 4*pi*sqrt(epsilon).
This calculation does not establish a three-dimensional fixed point.
"""

from itertools import permutations, product

import sympy as sp


u, v, w, t = sp.symbols("u v w t", real=True)
tensor = {}
for index, value in [
    ((0, 0, 0), u),
    ((0, 1, 1), v),
    ((0, 2, 2), v),
    ((0, 3, 3), w),
]:
    for permuted in set(permutations(index)):
        tensor[permuted] = value


def h(i, j, k):
    return tensor.get((i, j, k), sp.S.Zero)


def beta_component(i, j, k):
    wave = sum(
        h(i, j, m) * h(k, p, q) * h(m, p, q)
        + h(i, k, m) * h(j, p, q) * h(m, p, q)
        + h(j, k, m) * h(i, p, q) * h(m, p, q)
        for m, p, q in product(range(4), repeat=3)
    ) / 2
    vertex = 2 * sum(
        h(i, m, p) * h(j, p, q) * h(k, q, m)
        for m, p, q in product(range(4), repeat=3)
    )
    return sp.factor(-h(i, j, k) / 2 + wave + vertex)


beta = sp.Matrix(
    [beta_component(0, 0, 0), beta_component(0, 1, 1), beta_component(0, 3, 3)]
)
print("One-loop beta / epsilon:")
for name, expression in zip(("u", "v", "w"), beta):
    print(f"  beta_{name} = {expression}")

print("Difference beta_v/v - beta_w/w:")
print(" ", sp.factor(beta[1] / v - beta[2] / w))

ratio_substitution = {u: -2 * (1 + t) * v, w: t * v}
reduced = sp.factor(
    sp.expand(beta[0].subs(ratio_substitution) / v).subs(v**2, 1 / (6 + 5 * t**2))
)
print("Reduced beta_u/v:")
print(" ", reduced)

ratio_polynomial = 12 * t**3 + 41 * t**2 + 42 * t + 12
jacobian = beta.jacobian([u, v, w])
print("Real fixed point with v > 0 and w < 0:")
for root in sp.nroots(ratio_polynomial, n=20):
    if abs(float(sp.im(root))) > 1e-12:
        continue
    ratio = float(sp.re(root))
    v_value = float(1 / sp.sqrt(6 + 5 * ratio**2))
    u_value = -2 * (1 + ratio) * v_value
    w_value = ratio * v_value
    point = {u: u_value, v: v_value, w: w_value}
    eigenvalues = sorted(
        float(sp.re(value)) for value in jacobian.subs(point).eigenvals()
    )
    anomalous = [
        (u_value**2 + 2 * v_value**2 + w_value**2) / 2,
        v_value**2,
        w_value**2,
    ]
    cone_coefficient = w_value / (w_value - v_value)
    print(f"  t={ratio:.12f}, u={u_value:.12f}, v={v_value:.12f}, w={w_value:.12f}")
    print(f"    beta eigenvalue / epsilon = {eigenvalues}")
    print(f"    gamma_A,X,Y / epsilon = {anomalous}")
    print(f"    classical cone coefficient c = {cone_coefficient:.12f}")

kappa, radial, neutral, mass, density = sp.symbols(
    "kappa radial neutral mass density", positive=True
)
mass_matrix = kappa * sp.Matrix(
    [
        [0, v * radial, 0, w * neutral],
        [v * radial, 0, 0, 0],
        [0, 0, 0, 0],
        [w * neutral, 0, 0, 0],
    ]
)
print("Superpotential Hessian characteristic polynomial on A=0:")
print(" ", sp.factor(mass_matrix.charpoly().as_expr()))

radial_squared, neutral_squared = sp.symbols("radial_squared neutral_squared", positive=True)
energy = (
    density**2 / (2 * radial_squared)
    + mass**2 * (radial_squared + neutral_squared) / 2
    + kappa**2 * (v * radial_squared + w * neutral_squared) ** 2 / 8
)
neutral_solution = sp.solve(sp.diff(energy, neutral_squared), neutral_squared)[0]
relaxed_energy = sp.factor(energy.subs(neutral_squared, neutral_solution))
print("Tree neutral-field stationary value and relaxed energy density:")
print("  neutral_squared =", neutral_solution)
print("  energy =", relaxed_energy)
