# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "sympy>=1.13"]
# ///
"""Density-sector three-dimensional N=1 vector beta functions.

All exported beta functions return pi^2*N*beta_G.
Each density contains N complex, equivalently 2N real, vector superfields.
The resummed formula does not include the critical charged Phi channel.

Run: uv run research/cft-weak-charge-superadditivity/work/matrix_running.py
"""

import numpy as np
import sympy as sp


def parity_matrix(p, q, s, x):
    return np.array(
        [[p, s / 2, 0, x / 2], [s / 2, q, -x / 2, 0], [0, -x / 2, -p, -s / 2], [x / 2, 0, -s / 2, -q]],
        dtype=float,
    )


def parity_coordinates(matrix):
    return np.array([matrix[0, 0], matrix[1, 1], 2 * matrix[0, 1], 2 * matrix[0, 3]])


def resummed_beta(matrix):
    matrix = np.asarray(matrix, dtype=float)
    squared = matrix @ matrix
    inverse = np.linalg.inv(squared + 16 * np.eye(len(matrix)))
    chain_even = 32 * matrix @ inverse
    chain_odd = 8 * squared @ inverse
    diagonal = np.diag(np.diag(chain_odd))
    mixed = chain_even * chain_odd
    difference = chain_even * chain_even - chain_odd * chain_odd
    return (
        diagonal @ matrix
        + matrix @ diagonal
        + mixed
        + (matrix @ difference + difference @ matrix) / 8
        - matrix @ mixed @ matrix / 16
    )


def weak_beta(matrix):
    matrix = np.asarray(matrix, dtype=float)
    squared = matrix @ matrix
    hadamard_squared = matrix * matrix
    diagonal = np.diag(np.diag(squared))
    return (
        matrix @ hadamard_squared
        + hadamard_squared @ matrix
        + 2 * matrix * squared
        + diagonal @ matrix
        + matrix @ diagonal
    ) / 2


def topology_beta(matrix):
    """Evaluate the five topology expressions before canceling formal D^2/|p|."""
    matrix = np.asarray(matrix, dtype=float)
    identity = np.eye(len(matrix))
    inverse_chain = identity - 1j * matrix / 4
    chain = 2 * matrix @ np.linalg.inv(inverse_chain)
    diagonal = np.diag(np.diag(chain.imag))
    hadamard_squared = chain * chain
    logarithm = (
        -1j * chain @ diagonal @ chain / 4
        - 1j * chain @ hadamard_squared @ chain / 32
        - (chain @ hadamard_squared + hadamard_squared @ chain) / 8
        - 2 * chain.real * chain.imag
        - (diagonal @ chain + chain @ diagonal)
    )
    return -inverse_chain @ logarithm @ inverse_chain / 2


def finite_rank_two_loop(matrix, number_of_complex_components):
    """Direct quartic-tensor contraction of Popov 1907.02440, Eq. (4.3).

    Returns pi^2*N*beta_G including the two-loop subleading 1/N term.
    This intentionally uses the full real quartic tensor, not the matrix formula.
    """
    matrix = np.asarray(matrix, dtype=float)
    rank = number_of_complex_components
    species = np.repeat(np.arange(len(matrix)), 2 * rank)
    state_coupling = matrix[np.ix_(species, species)]
    identity = np.eye(len(species))
    tensor = (2 / rank) * (
        np.einsum("ab,cd,ac->abcd", identity, identity, state_coupling)
        + np.einsum("ac,bd,ab->abcd", identity, identity, state_coupling)
        + np.einsum("ad,bc,ab->abcd", identity, identity, state_coupling)
    )
    gamma_without_pi = np.einsum("ajkl,ajkl->a", tensor, tensor) / 192

    def vertex(a, b, c, d):
        contracted = np.einsum("nom,fom->nf", tensor[a], tensor[b], optimize=True)
        return np.einsum("nf,nf->", contracted, tensor[:, :, c, d])

    result = np.zeros_like(matrix)
    for first in range(len(matrix)):
        for second in range(first, len(matrix)):
            a = 2 * rank * first
            b = 2 * rank * second if second != first else a + 1
            wave = 2 * (gamma_without_pi[a] + gamma_without_pi[b]) * tensor[a, a, b, b]
            vertices = vertex(a, a, b, b) + 4 * vertex(a, b, a, b) + vertex(b, b, a, a)
            beta_tensor_without_pi = wave + vertices / 32
            result[first, second] = result[second, first] = rank**2 * beta_tensor_without_pi / 2
    return result


def symbolic_witness():
    g = sp.symbols("g", real=True)
    p, q, s, x = -2 * g, g, g, -3 * g
    matrix = sp.Matrix([[p, s / 2, 0, x / 2], [s / 2, q, -x / 2, 0], [0, -x / 2, -p, -s / 2], [x / 2, 0, -s / 2, -q]])
    squared = matrix * matrix
    denominator = 16 + 10 * g**2
    chain_even = 32 * matrix / denominator
    chain_odd = 8 * squared / denominator
    diagonal = sp.diag(*[chain_odd[i, i] for i in range(4)])
    mixed = chain_even.multiply_elementwise(chain_odd)
    difference = chain_even.multiply_elementwise(chain_even) - chain_odd.multiply_elementwise(chain_odd)
    beta = diagonal * matrix + matrix * diagonal + mixed + (matrix * difference + difference * matrix) / 8 - matrix * mixed * matrix / 16
    bp, bq, bs, bx = beta[0, 0], beta[1, 1], 2 * beta[0, 1], 2 * beta[0, 3]
    normal = sp.factor(2 * s * bs - 2 * x * bx - 4 * (q * bp + p * bq))
    return normal, [sp.factor(value) for value in (bp, bq, bs, bx)]


def main():
    sample = parity_matrix(-2, 1, 1, -3)
    first = finite_rank_two_loop(sample, 1)
    second = finite_rank_two_loop(sample, 2)
    extrapolated = 2 * second - first
    print("Quartic-tensor leading-1/N comparison:", np.max(np.abs(extrapolated - weak_beta(sample))))
    print("Weak parity-coordinate beta:", parity_coordinates(weak_beta(sample)))
    topology = topology_beta(sample)
    print("Uncanceled formal D component:", np.max(np.abs(topology.imag)))
    print("Topology/real-form difference:", np.max(np.abs(topology.real - resummed_beta(sample))))
    for value in (0.2, 2, 7):
        scalar = resummed_beta(np.array([[value]]))[0, 0]
        known = -16 * value**3 * (value**2 - 48) / (value**2 + 16) ** 2
        print(f"Single-channel residual at {value}:", scalar - known)
    normal, coordinates = symbolic_witness()
    print("Rank-surface normal beta:", normal)
    print("Resummed parity-coordinate beta:", coordinates)


if __name__ == "__main__":
    main()
