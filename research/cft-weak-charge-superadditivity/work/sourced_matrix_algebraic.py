# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Quadrature-free matching for the stationary sourced four-mass family.

All radial integrals are evaluated by confluent divided differences of
power functions. Matrix projectors, T, G, and their shape derivatives are
algebraic. Arithmetic uses 80 decimal digits by default; this is a finite
algebraic evaluator, not an exact symbolic sign theorem or a CFT result.

The default parameters reproduce the previously integrated sample
(a,b,c,d,kappa)=(1/3,-1,1,1/2,1/2). The optional --compare-reference checks
normalization against that recorded quadrature value without rerunning it.
Distinct absolute masses are required; repeated indices inside each
integral kernel are handled by Hermite divided differences.
"""

from __future__ import annotations

import argparse
import json
from functools import lru_cache

from mpmath import mp


def number(text):
    if "/" in text:
        numerator, denominator = text.split("/", 1)
        return mp.mpf(numerator) / mp.mpf(denominator)
    return mp.mpf(text)


def trace(matrix):
    return sum(matrix[i, i] for i in range(matrix.rows))


def trace_product(left, right):
    return sum(left[i, j] * right[j, i] for i in range(left.rows) for j in range(left.cols))


def block_data(a, b, c, d, kappa, sign):
    block = mp.matrix([[a * kappa, d], [d, b * kappa + sign * c]])
    block_trace = (a + b) * kappa + sign * c
    z = (a - b) * kappa - sign * c
    gap = mp.sqrt(z**2 + 4 * d**2)
    gap_prime = z * (a - b) / gap
    traceless = block - block_trace * mp.eye(2) / 2
    traceless_prime = mp.matrix([[(a - b) / 2, 0], [0, (b - a) / 2]])
    result = []
    for branch in (1, -1):
        eigenvalue = (block_trace + branch * gap) / 2
        derivative = (a + b + branch * gap_prime) / 2
        projector = mp.eye(2) / 2 + branch * traceless / gap
        projector_prime = branch * (traceless_prime / gap - traceless * gap_prime / gap**2)
        if mp.sign(eigenvalue) != branch:
            raise ValueError("Both 2x2 blocks must be indefinite on this branch.")
        result.append((eigenvalue, derivative, projector, projector_prime))
    return result, gap, gap_prime


def stationary_data(a, b, c, d, kappa):
    plus, gap_plus, prime_plus = block_data(a, b, c, d, kappa, 1)
    minus, gap_minus, prime_minus = block_data(a, b, c, d, kappa, -1)
    rotation = mp.diag([mp.mpf(3) / 2, mp.mpf(1) / 2])
    angular = mp.mpf(0)
    angular_prime = mp.mpf(0)
    for hi, hi_prime, pi, pi_prime in plus:
        for hj, hj_prime, pj, pj_prime in minus:
            weight = trace(pi * rotation * pj * rotation)
            weight_prime = trace(pi_prime * rotation * pj * rotation + pi * rotation * pj_prime * rotation)
            difference = hi - hj
            difference_prime = hi_prime - hj_prime
            mass_sum = abs(hi) + abs(hj)
            mass_sum_prime = mp.sign(hi) * hi_prime + mp.sign(hj) * hj_prime
            kernel = difference**2 / (2 * mass_sum)
            kernel_prime = difference * difference_prime / mass_sum - difference**2 * mass_sum_prime / (2 * mass_sum**2)
            angular += weight * kernel
            angular_prime += weight_prime * kernel + weight * kernel_prime
    mass_trace = gap_plus + gap_minus
    mass_trace_prime = prime_plus + prime_minus
    mu_squared = mass_trace / (8 * angular)
    fa = (2 * angular_prime * mu_squared - mass_trace_prime / 4) / (mass_trace / kappa - mass_trace_prime)
    tau = mass_trace / (4 * mp.pi * kappa)
    full_projectors = []
    signed_masses = []
    for offset, data in ((0, plus), (2, minus)):
        for eigenvalue, _, projector, _ in data:
            full = mp.zeros(4)
            for i in range(2):
                for j in range(2):
                    full[offset + i, offset + j] = projector[i, j]
            full_projectors.append(full)
            signed_masses.append(eigenvalue)
    generator = mp.matrix([
        [0, 0, -mp.mpf(3) / 2, 0],
        [0, 0, 0, -mp.mpf(1) / 2],
        [mp.mpf(3) / 2, 0, 0, 0],
        [0, mp.mpf(1) / 2, 0, 0],
    ])
    return {
        "T": mass_trace, "T_prime": mass_trace_prime,
        "G": angular, "G_prime": angular_prime,
        "mu_squared": mu_squared, "mu": mp.sqrt(mu_squared),
        "F_A": fa, "tau": tau,
    }, signed_masses, full_projectors, mp.sqrt(mu_squared) * generator


def make_kernel(masses):
    squared = [mass**2 for mass in masses]
    if len(set(squared)) != len(squared):
        raise ValueError("This evaluator expects distinct absolute masses; index repetitions remain supported.")

    @lru_cache(maxsize=None)
    def confluent_kernel(power, indices):
        nodes = sorted(squared[i] for i in indices)
        exponent = mp.mpf(power) + mp.mpf(1) / 2
        table = [[node**exponent] for node in nodes]
        for order in range(1, len(nodes)):
            for i in range(order, len(nodes)):
                if nodes[i] == nodes[i - order]:
                    falling = mp.mpf(1)
                    for j in range(order):
                        falling *= exponent - j
                    value = falling * nodes[i] ** (exponent - order) / mp.factorial(order)
                else:
                    value = (table[i][order - 1] - table[i - 1][order - 1]) / (nodes[i] - nodes[i - order])
                table[i].append(value)
        return (-1) ** (power + len(nodes)) * table[-1][-1] / 2

    def kernel(power, *indices):
        # The integral is symmetric in its nodes.
        return confluent_kernel(power, tuple(sorted(indices)))

    return kernel, confluent_kernel


def algebraic_coefficient(signed_masses, projectors, connection, source):
    masses = [abs(value) for value in signed_masses]
    kernel, cached_kernel = make_kernel(masses)
    pa = [projector * connection for projector in projectors]
    pa_squared = [projector * connection**2 for projector in projectors]
    pair = [[pa[i] * pa[j] for j in range(4)] for i in range(4)]
    continuum = mp.mpf(0)
    for i in range(4):
        for j in range(4):
            continuum -= trace_product(pa_squared[i], pa_squared[j]) * kernel(0, i, j) / 2
            for k in range(4):
                continuum += mp.mpf(4) / 3 * trace_product(pair[i][j], pa_squared[k]) * kernel(1, i, j, k)
                for ell in range(4):
                    loop = trace_product(pair[i][j], pair[k][ell])
                    hi, hj, hk, hl = (signed_masses[index] for index in (i, j, k, ell))
                    continuum += loop * (
                        -mp.mpf(5) / 6 * kernel(2, i, j, k, ell)
                        + (mp.mpf(2) / 3 * hi * hj - hi * hk) * kernel(1, i, j, k, ell)
                        + hi * hj * hk * hl * kernel(0, i, j, k, ell) / 2
                    )
    inverse_sum = sum(1 / mass for mass in masses)
    endpoint_second = mp.mpf(0)
    source_linear = inverse_sum / 48
    for i in range(4):
        for j in range(i + 1, 4):
            mi, mj = masses[i], masses[j]
            weight = -trace(pair[i][j])
            difference_squared = (mi - mj)**2
            endpoint_second += weight * (
                -difference_squared / (48 * mi * mj * (mi + mj))
                + (1 - mp.sign(signed_masses[i] * signed_masses[j])) / (12 * (mi + mj))
            )
            source_linear += weight * difference_squared / (4 * mi * mj * (mi + mj))
    endpoint_fourth = -inverse_sum / 128
    source_quadratic = -inverse_sum / 8
    zero_source = continuum + endpoint_second + endpoint_fourth
    result = zero_source + source * source_linear + source**2 * source_quadratic
    return {
        "signed_continuum": continuum,
        "second_endpoint": endpoint_second,
        "fourth_endpoint": endpoint_fourth,
        "zero_source_B_single": zero_source,
        "source_linear_coefficient": source_linear,
        "source_quadratic_coefficient": source_quadratic,
        "source_linear_contribution": source * source_linear,
        "source_quadratic_contribution": source**2 * source_quadratic,
        "B_single": result,
        "B_doubled": 2 * result,
        "kernel_count": cached_kernel.cache_info().currsize,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a", default="1/3")
    parser.add_argument("--b", default="-1")
    parser.add_argument("--c", default="1")
    parser.add_argument("--d", default="1/2")
    parser.add_argument("--kappa", default="1/2")
    parser.add_argument("--digits", type=int, default=80)
    parser.add_argument("--compare-reference", action="store_true")
    args = parser.parse_args()
    mp.dps = args.digits
    parameters = {name: number(getattr(args, name)) for name in ("a", "b", "c", "d", "kappa")}
    stationary, signed_masses, projectors, connection = stationary_data(**parameters)
    coefficient = algebraic_coefficient(signed_masses, projectors, connection, stationary["F_A"])
    output = {
        "scope": "Finite algebraic evaluation at a stationary source saddle; no universal sign or CFT claim.",
        "arithmetic_digits": mp.dps,
        "derivative_method": "Analytic derivatives of 2x2 spectral projectors.",
        "parameter": {key: mp.nstr(value, 60) for key, value in parameters.items()},
        "stationary": {key: mp.nstr(value, 60) for key, value in stationary.items()},
        "signed_mass": [mp.nstr(value, 60) for value in signed_masses],
        "coefficient": {key: value if isinstance(value, int) else mp.nstr(value, 60) for key, value in coefficient.items()},
    }
    if args.compare_reference:
        expected_parameters = {"a": mp.mpf(1) / 3, "b": mp.mpf(-1), "c": mp.mpf(1), "d": mp.mpf(1) / 2, "kappa": mp.mpf(1) / 2}
        if parameters != expected_parameters:
            raise ValueError("The recorded quadrature comparison is only for the default sample.")
        reference = mp.mpf("-0.34984374685935193")
        difference = coefficient["B_doubled"] - reference
        if abs(difference) > mp.mpf("1e-12"):
            raise AssertionError("The algebraic coefficient disagrees with the recorded quadrature normalization.")
        output["recorded_quadrature_comparison"] = {
            "reference": str(reference),
            "difference": mp.nstr(difference, 60),
            "new_quadrature_performed": False,
        }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
