# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""One-loop extension and leading three-dimensional determinant calculation.

Run: uv run research/cft-weak-charge-superadditivity/work/wess_zumino_extension.py

The calculation does not establish a finite-N three-dimensional fixed point.
"""

from itertools import permutations, product

import sympy as sp


u, v, w, a, b, coupling, rank = sp.symbols("u v w a b lambda N", real=True)


def tensor_beta(number_of_pairs):
    """Contract the published tensor formula before inferring the rank factor."""
    tensor = {}
    nonzero = [((0, 0, 0), u), ((0, 1, 1), v), ((0, 2, 2), v), ((0, 3, 3), w)]
    for pair in range(number_of_pairs):
        z_index = 4 + 2 * pair
        w_index = z_index + 1
        nonzero.extend(
            [
                ((0, z_index, z_index), a),
                ((0, w_index, w_index), b),
                ((3, z_index, w_index), coupling),
            ]
        )
    for index, value in nonzero:
        for permuted in set(permutations(index)):
            tensor[permuted] = value

    def h(i, j, k):
        return tensor.get((i, j, k), sp.S.Zero)

    dimension = 4 + 2 * number_of_pairs
    component = []
    for i, j, k in [(0, 0, 0), (0, 1, 1), (0, 3, 3), (0, 4, 4), (0, 5, 5), (3, 4, 5)]:
        wave = sum(
            h(i, j, m) * h(k, p, q) * h(m, p, q)
            + h(i, k, m) * h(j, p, q) * h(m, p, q)
            + h(j, k, m) * h(i, p, q) * h(m, p, q)
            for m, p, q in product(range(dimension), repeat=3)
        ) / 2
        triangle = 2 * sum(
            h(i, m, p) * h(j, p, q) * h(k, q, m)
            for m, p, q in product(range(dimension), repeat=3)
        )
        component.append(sp.factor(-h(i, j, k) / 2 + wave + triangle))
    return sp.Matrix(component)


# A one-loop contraction contains at most one closed flavor-index sum.
at_one = tensor_beta(1)
at_two = tensor_beta(2)
beta = (at_one + (rank - 1) * (at_two - at_one)).applyfunc(sp.factor)
print("Symmetry-closed one-loop beta / epsilon:")
for name, expression in zip((u, v, w, a, b, coupling), beta):
    print(f"  B_{name} = {expression}")

print("Generated A Z^2 and A W^2 couplings at a=b=0:")
print(" ", [sp.factor(beta[index].subs({a: 0, b: 0})) for index in (3, 4)])

g = sp.symbols("g", real=True)
symmetric_beta = beta.subs({a: g, b: g}).extract([0, 1, 2, 3, 5], [0])
rank_value = 100
initial = [
    -2 / (2 * rank_value) ** 0.5,
    1 / (2 * rank_value) ** 0.5,
    -2 / (2 * rank_value) ** 0.5,
    1 / (2 * rank_value) ** 0.5,
    1 / (2 * rank_value) ** 0.5,
]
solution = sp.nsolve(
    symmetric_beta.subs(rank, rank_value),
    [u, v, w, g, coupling],
    initial,
    tol=1e-28,
    maxsteps=100,
    prec=40,
)
print("Illustrative epsilon-expansion fixed point at N=100:")
print("  (u,v,w,g,lambda) =", [float(value) for value in solution])
print("  v/g =", float(solution[1] / solution[3]))

mass, auxiliary = sp.symbols("M F", positive=True)


def spectral_sum_expansion(offset, argument):
    return (
        -sp.Rational(2, 3) * argument**3
        - sp.bernoulli(2, offset) * argument
        - sp.bernoulli(4, offset) / (4 * argument)
    )


determinant = spectral_sum_expansion(sp.Rational(1, 2), sp.sqrt(mass**2 + auxiliary)) - spectral_sum_expansion(1, mass)
print("Three-dimensional determinant asymptotic expansion:")
print(" ", sp.series(determinant, mass, sp.oo, 2))
inverse_coefficient = -auxiliary**2 / 4 + auxiliary / 24 - sp.Rational(1, 64)
print("  inverse-mass coefficient at F=1/4 =", inverse_coefficient.subs(auxiliary, sp.Rational(1, 4)))

charge, ratio, number = sp.symbols("Q r N", positive=True)
chemical_potential = sp.sqrt(1 + ratio) / 2
leading_mass = ratio * charge / (2 * number * chemical_potential)
shift = sp.factor(-number / (48 * leading_mass))
print("  fixed-charge shift =", shift)
print("  coefficient at r=1 =", sp.factor((shift * charge).subs(ratio, 1)))
