# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Leading strictly three-dimensional beta function of the regular quartic core.

Conventions:
  Phi=x+i*y, Psi=u+i*v, A=a+i*b; all six real fields have canonical kinetic terms.
  W=Im(A*Psi) * [l0*|Phi|^2+l1*|Psi|^2+l2*|A|^2+l3*Re(A*Psi)].
  In particular l3 multiplies Re(A*Psi), with no additional factor of two.
  Y_ijkl = partial_i partial_j partial_k partial_l W, so W=Y_ijkl phi_i...phi_l/4!.

Source: Jack--Poole, arXiv:1607.00236v3, equations (2.4), (A.1),
https://arxiv.org/html/1607.00236v3 . Their loop factor is (8*pi)^(-1) per loop.
For fully symmetric Y, the ungauged two-loop result reduces to

  (8*pi)^2 beta_ijkl = 2 sum_{six choices of ij} Y_ijab Y_kacd Y_lbcd
                      + (1/3) sum_{four external legs} H_im Y_mjkl,
  H_ij=Y_iabc Y_jabc, gamma=H/(192*pi^2), eta=2*gamma.

The component Yukawa sign Y_source=-W'''' cancels on both sides of its cubic
beta function. All printed beta numerators omit the common (8*pi)^(-2).
The calculation is for regular polynomial Wess--Zumino couplings, not for the
singular winding functions or a field-dependent kinetic functional.
"""

from functools import lru_cache
from itertools import combinations, product

import sympy as sp


FIELD = sp.symbols("x y u v a b", real=True)
LAMBDA = sp.symbols("l0:4", real=True)
x, y, u, v, a, b = FIELD
l0, l1, l2, l3 = LAMBDA
SUPERPOTENTIAL = (a * v + b * u) * (
    l0 * (x**2 + y**2)
    + l1 * (u**2 + v**2)
    + l2 * (a**2 + b**2)
    + l3 * (a * u - b * v)
)


@lru_cache(None)
def tensor(indices: tuple[int, ...]) -> sp.Expr:
    result = SUPERPOTENTIAL
    for index in sorted(indices):
        result = sp.diff(result, FIELD[index])
    return sp.expand(result)


@lru_cache(None)
def anomalous_numerator(i: int, j: int) -> sp.Expr:
    return sp.expand(
        sum(tensor((i, *rest)) * tensor((j, *rest)) for rest in product(range(6), repeat=3))
    )


@lru_cache(None)
def vertex(i: int, j: int, k: int, ell: int) -> sp.Expr:
    terms = []
    for alpha, beta, gamma, delta in product(range(6), repeat=4):
        first = tensor((i, j, alpha, beta))
        if first == 0:
            continue
        second = tensor((k, alpha, gamma, delta))
        if second == 0:
            continue
        third = tensor((ell, beta, gamma, delta))
        if third != 0:
            terms.append(first * second * third)
    return sp.expand(sum(terms))


def beta_tensor_numerator(indices: tuple[int, int, int, int]) -> sp.Expr:
    result = 0
    for pair in combinations(range(4), 2):
        complement = [position for position in range(4) if position not in pair]
        result += 2 * vertex(*(indices[position] for position in (*pair, *complement)))
    for position in range(4):
        remaining = list(indices)
        external = remaining.pop(position)
        result += sp.Rational(1, 3) * sum(
            anomalous_numerator(external, internal) * tensor((internal, *remaining))
            for internal in range(6)
        )
    return sp.factor(result)


def main() -> None:
    # Symmetry closes the four-dimensional quartic space. These tensor entries
    # extract its coefficients with their actual monomial factorials.
    selected = [(0, 0, 4, 3), (4, 3, 3, 3), (4, 4, 4, 3), (4, 4, 2, 3)]
    factorial = [2, 6, 6, 2]
    beta = [
        sp.factor(beta_tensor_numerator(indices) / factor)
        for indices, factor in zip(selected, factorial)
    ]
    for index, expression in enumerate(beta):
        print(f"(8*pi)^2 beta_l{index} = {expression}")

    radial, total, difference, mixing = sp.symbols("r s d z", real=True)
    substitution = {
        l0: radial,
        l1: (total + difference) / 2,
        l2: (total - difference) / 2,
        l3: mixing,
    }
    transformed = [
        sp.factor(expression.subs(substitution))
        for expression in (beta[0], beta[1] + beta[2], beta[1] - beta[2], beta[3])
    ]
    q = difference**2 + mixing**2
    expected = [
        32 * radial * (5 * radial**2 + 6 * radial * total + 4 * total**2 + q),
        32 * (2 * radial**3 + 4 * radial**2 * total + 18 * total**3 + 19 * total * q),
        32 * difference * (radial**2 + 19 * total**2 + 2 * q),
        32 * mixing * (radial**2 + 19 * total**2 + 2 * q),
    ]
    assert all(sp.expand(actual - target) == 0 for actual, target in zip(transformed, expected))

    radial_polynomial = sp.expand(
        sum(coordinate * expression for coordinate, expression in zip((radial, total, difference, mixing), transformed))
        / 32
    )
    positive_form = (
        5 * radial**2 * (radial + sp.Rational(4, 5) * total) ** 2
        + sp.Rational(24, 5) * radial**2 * total**2
        + 18 * total**4
        + 2 * (radial**2 + 19 * total**2) * q
        + 2 * q**2
    )
    assert sp.expand(radial_polynomial - positive_form) == 0
    print("Coordinates (r,s,d,z)=(l0,l1+l2,l1-l2,l3)")
    for coordinate, expression in zip((radial, total, difference, mixing), transformed):
        print(f"(8*pi)^2 beta_{coordinate} = {expression}")
    print("Radial polynomial P =", positive_form)
    print("d(r^2+s^2+d^2+z^2)/dlog(mu) = P/pi^2 + higher orders.")
    print("P is strictly positive for any nonzero real coupling vector.")

    hessian = sp.Matrix(6, 6, anomalous_numerator)
    print("Anomalous numerator H (gamma=H/(192*pi^2), eta=H/(96*pi^2)):")
    print(hessian)
    phi_eta = radial**2 / (2 * sp.pi**2)
    heavy_eta = (
        (radial**2 / 4 + (total**2 + q) / 2) * sp.eye(2)
        + total * sp.Matrix([[difference, mixing], [mixing, -difference]]) / 2
    ) / sp.pi**2
    print("eta_Phi =", phi_eta)
    print("eta on complex flavor pair (Psi, conjugate(A)) =", heavy_eta)


if __name__ == "__main__":
    main()
