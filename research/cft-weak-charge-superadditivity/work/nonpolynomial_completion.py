# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Algebra for the winding-three nonpolynomial completion diagnostic."""

from itertools import product

import sympy as sp


def neutral_monomial(degree: int) -> list[tuple[int, int, int, int]]:
    """Exponents of Phi, Phi*, Psi, Psi* at the specified degree."""
    return [
        power
        for power in product(range(degree + 1), repeat=4)
        if sum(power) == degree
        and 2 * (power[0] - power[1]) + 3 * (power[2] - power[3]) == 0
    ]


def main() -> None:
    quartic = neutral_monomial(4)
    assert set(quartic) == {(2, 2, 0, 0), (1, 1, 1, 1), (0, 0, 2, 2)}
    for degree in range(1, 5):
        for a, b, c, d in neutral_monomial(degree):
            assert (a, b, c, d) == (b, a, d, c)
    assert (3, 0, 0, 2) in neutral_monomial(5)
    assert (0, 3, 2, 0) in neutral_monomial(5)
    print("Neutral quartics:", quartic)
    print("First conjugation-odd neutral polynomial degree: 5")

    r, sigma = sp.symbols("r sigma", positive=True)
    theta, u, v = sp.symbols("theta u v", real=True)
    g = sp.symbols("g", real=True)
    angular = sp.sin(3 * theta) * (u**2 - v**2) - 2 * sp.cos(3 * theta) * u * v
    w = g * r**2 * angular
    laplacian = (
        sp.diff(w, r, 2)
        + sp.diff(w, r) / r
        + sp.diff(w, theta, 2) / r**2
        + sp.diff(w, u, 2)
        + sp.diff(w, v, 2)
    )
    assert sp.simplify(laplacian + 5 * g * angular) == 0
    print("Field-space Laplacian W:", sp.simplify(laplacian))

    # Gaussian convolution: I_3(t)=t^3/48+O(t^5).
    leading_integral = sp.gamma(sp.Rational(7, 2)) * (2 * sigma**2) ** sp.Rational(7, 2) / 2
    convolution_coefficient = sp.simplify(leading_integral / (48 * sigma**8))
    assert sp.simplify(convolution_coefficient - 5 * sp.sqrt(2 * sp.pi) / (32 * sigma)) == 0
    print("Gaussian smoothing leading coefficient:", convolution_coefficient)

    # Hessian on Phi=r>0. The symbol rho selects a fixed ray in four-field space.
    hessian = g * sp.Matrix(
        [
            [-4 * u * v, 3 * (u**2 - v**2), -4 * r * v, -4 * r * u],
            [3 * (u**2 - v**2), 14 * u * v, 6 * r * u, -6 * r * v],
            [-4 * r * v, 6 * r * u, 0, -2 * r**2],
            [-4 * r * u, -6 * r * v, -2 * r**2, 0],
        ]
    )
    assert sp.trace(hessian) == 10 * g * u * v
    z = sp.symbols("z", real=True)
    hessian_ray = (hessian / g).subs({r: 1, u: 1, v: 1}) * z
    trace_flow = sp.factor(sp.trace(hessian_ray * (sp.eye(4) + hessian_ray**2).inv()))
    assert sp.limit(trace_flow / z, z, 0) == 10
    print("FRG Hessian trace function on the ray:", trace_flow)
    print("Small-z expansion:", sp.series(trace_flow, z, 0, 5))

    s, chi = sp.symbols("s chi", positive=True, real=True)
    phase = 3 * theta - 2 * chi
    w_polar = g * r**2 * s**2 * sp.sin(phase)
    potential = sp.trigsimp(
        (
            sp.diff(w_polar, r) ** 2
            + sp.diff(w_polar, theta) ** 2 / r**2
            + sp.diff(w_polar, s) ** 2
            + sp.diff(w_polar, chi) ** 2 / s**2
        )
        / 2
    )
    target = g**2 * (r**2 * s**4 * (4 + 5 * sp.cos(phase) ** 2) + 4 * r**4 * s**2) / 2
    assert sp.trigsimp(potential - target) == 0
    print("Classical scalar potential:", target)
    print("Both r=0 and s=0 are zero-potential branches by continuous extension.")

    a, b = sp.symbols("a b", real=True)
    lam = sp.symbols("lam", positive=True)
    invariant = a * v + b * u
    heavy_radius_squared = a**2 + b**2 + u**2 + v**2
    self_potential = lam * invariant * heavy_radius_squared
    self_gradient_norm = sp.expand(sum(sp.diff(self_potential, field) ** 2 for field in (a, b, u, v)))
    assert sp.expand(
        self_gradient_norm
        - lam**2 * (heavy_radius_squared**3 + 12 * invariant**2 * heavy_radius_squared)
    ) == 0
    assert sp.expand(sum(sp.diff(self_potential, field, 2) for field in (a, b, u, v)) - 16 * lam * invariant) == 0
    print("Repair gradient norm: lambda^2 [S^3 + 12 Im(A Psi)^2 S]")
    print("Repair field-space Laplacian: 16 lambda Im(A Psi)")

    h = sp.symbols("h", real=True)
    mass_at_theta_zero = -2 * r**2 * (g * u * v + h * a * b)
    repaired_at_theta_zero = mass_at_theta_zero + self_potential
    gamma = sp.symbols("gamma", positive=True)
    mixed_gradient = [
        sp.factor(sp.diff(repaired_at_theta_zero, field).subs({b: 0, u: a, v: 0, g: gamma, h: gamma}))
        for field in (a, b, u, v)
    ]
    expected_gradient = [0, 2 * a * (a**2 * lam - gamma * r**2), 0, 2 * a * (a**2 * lam - gamma * r**2)]
    assert all(sp.expand(actual - expected) == 0 for actual, expected in zip(mixed_gradient, expected_gradient))
    print("Equal-sign mixed branch condition: A=Psi=a real, a^2=lambda^(-1) gamma r^2")
    print("Opposite-sign uniqueness follows from g(A Psi)^2=h|A|^4 and Im(A Psi)=0.")


if __name__ == "__main__":
    main()
