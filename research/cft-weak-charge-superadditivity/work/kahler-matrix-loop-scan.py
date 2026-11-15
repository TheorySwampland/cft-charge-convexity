# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14"]
# ///
"""Exploratory matrix heavy-loop integral using a Sylvester expansion."""

import numpy as np
from scipy.integrate import quad_vec


def sqrt_coefficients(c1, c2, roots, order=4):
    denominator = roots[:, None] + roots[None, :]
    coefficients = [np.diag(roots)]
    for degree in range(1, order + 1):
        residual = c1.copy() if degree == 1 else c2.copy() if degree == 2 else np.zeros_like(c1)
        for index in range(1, degree):
            residual -= coefficients[index] @ coefficients[degree - index]
        coefficients.append(residual / denominator)
    return coefficients


def threshold(mass, charge):
    eigenvalue, orthogonal = np.linalg.eigh(mass)
    charge = orthogonal.T @ charge @ orthogonal
    diagonal_mass = np.diag(eigenvalue)
    charge_squared = charge @ charge
    size = len(eigenvalue)
    zeros = np.zeros_like(mass)
    c2 = np.block([[charge_squared, zeros], [zeros, charge_squared]])
    commutator = charge @ diagonal_mass - diagonal_mass @ charge

    def integrand(momentum):
        energy_squared = np.diag(momentum**2 + eigenvalue**2)
        roots = np.tile(np.sqrt(momentum**2 + eigenvalue**2), 2)
        cb1 = np.block(
            [[zeros, -2 * charge], [-(energy_squared @ charge + charge @ energy_squared), zeros]]
        )
        sb = sqrt_coefficients(cb1, c2, roots)
        boson_fourth = np.trace(sb[4]) / 2
        fermion_second = 0.0
        fermion_fourth = 0.0
        for sign in (-1, 1):
            cf1 = np.block(
                [[2 * sign * momentum * charge, commutator], [-commutator, 2 * sign * momentum * charge]]
            )
            sf = sqrt_coefficients(cf1, c2, roots)
            fermion_second += np.trace(sf[2]) / 4
            fermion_fourth += np.trace(sf[4]) / 4
        return np.array([momentum**2 * (boson_fourth - fermion_fourth), fermion_second / 4])

    integral, error = quad_vec(integrand, 0, np.inf, epsabs=1e-10, epsrel=1e-9, limit=200)
    return {
        "flat_fourth": integral[0],
        "curvature_second": integral[1],
        "finite_threshold": np.sum(integral) - size * 5 / 192,
        "integration_error": error,
    }


if __name__ == "__main__":
    charge_chain = np.diag([-1.5, 0.5])
    for ratio in (0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0):
        mass_chain = np.array([[0.0, 1.0], [1.0, ratio]])
        print("chain", ratio, threshold(mass_chain, charge_chain))
