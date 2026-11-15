# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Full rotating heavy-matrix inverse-mass matching on the unit cylinder.

This computes the coefficient B in the one-loop grand potential B/Lambda.
It does not identify the microscopic cubic mass scale Lambda with a CFT
compensator squared or infer a CFT spectrum. Scalar conformal coupling is
already included by using p = ell + 1/2; ``shift`` is the additional O(1)
mass-squared matrix in that convention.

Examples:
    uv run research/cft-weak-charge-superadditivity/work/mass_chain_matching.py --check
    uv run research/cft-weak-charge-superadditivity/work/mass_chain_matching.py --e 1 --f 1 --source-polynomial
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
from scipy.integrate import quad


@dataclass
class Contribution:
    continuum: float
    endpoint_second: float
    endpoint_fourth: float
    quadrature_error: float

    @property
    def total(self) -> float:
        return self.continuum + self.endpoint_second + self.endpoint_fourth

    def report(self) -> dict:
        return asdict(self) | {"total": self.total}


class HeavyMatrix:
    """Fixed signed Hessian, antisymmetric frame connection, and scalar shift."""

    def __init__(self, hessian, connection, shift=None):
        hessian = np.asarray(hessian, dtype=float)
        connection = np.asarray(connection, dtype=float)
        self.n = hessian.shape[0]
        if hessian.shape != (self.n, self.n):
            raise ValueError("The Hessian must be square.")
        if connection.shape != hessian.shape:
            raise ValueError("Connection and Hessian dimensions differ.")
        if shift is None:
            shift = np.zeros_like(hessian)
        shift = np.asarray(shift, dtype=float)
        if shift.shape != hessian.shape:
            raise ValueError("Shift and Hessian dimensions differ.")
        if not np.allclose(hessian, hessian.T):
            raise ValueError("The Hessian must be symmetric.")
        if not np.allclose(connection, -connection.T):
            raise ValueError("The connection must be antisymmetric.")
        if not np.allclose(shift, shift.T):
            raise ValueError("The scalar shift must be symmetric.")
        self.h, basis = np.linalg.eigh(hessian)
        if np.min(np.abs(self.h)) < 1e-12:
            raise ValueError("Inverse-mass matching requires a nonzero heavy gap.")
        self.a = basis.T @ connection @ basis
        self.f = basis.T @ shift @ basis

    @staticmethod
    def sqrt_coefficients(k_coefficients, energies):
        """Taylor coefficients of the principal square root through order four."""
        denominator = energies[:, None] + energies[None, :]
        coefficients = [np.diag(energies).astype(complex)]
        for order in range(1, 5):
            rhs = k_coefficients[order].astype(complex).copy()
            for left in range(1, order):
                rhs -= coefficients[left] @ coefficients[order - left]
            coefficients.append(rhs / denominator)
        return coefficients

    def frequency_coefficients(self, momentum, fermion=False):
        """Return s2,s4 for half the trace of sqrt(K(epsilon))."""
        n = self.n
        zero = np.zeros((n, n))
        identity = np.eye(n)
        energies = np.sqrt(momentum**2 + self.h**2)
        doubled_energies = np.tile(energies, 2)
        if fermion:
            h0 = np.block(
                [[momentum * identity, np.diag(self.h)],
                 [np.diag(self.h), -momentum * identity]]
            )
            perturbation = np.kron(np.eye(2), -1j * self.a)
            k_coefficients = [
                np.diag(doubled_energies**2),
                h0 @ perturbation + perturbation @ h0,
                perturbation @ perturbation,
                np.zeros((2 * n, 2 * n)),
                np.zeros((2 * n, 2 * n)),
            ]
        else:
            d = [
                np.block([[zero, identity], [-np.diag(energies**2), zero]]),
                np.block([[-self.a, zero], [zero, -self.a]]),
                np.block([[zero, zero], [-self.f, zero]]),
            ]
            k_coefficients = []
            for order in range(5):
                coefficient = np.zeros((2 * n, 2 * n))
                for left in range(3):
                    right = order - left
                    if 0 <= right < 3:
                        coefficient -= d[left] @ d[right]
                k_coefficients.append(coefficient)
        root = self.sqrt_coefficients(k_coefficients, doubled_energies)
        result = [np.trace(root[order]) / 2 for order in (2, 4)]
        if max(abs(value.imag) for value in result) > 1e-8:
            raise ArithmeticError("Frequency sum acquired a non-negligible imaginary part.")
        return tuple(float(value.real) for value in result)

    def contribution(self, fermion=False, tolerance=2e-10):
        # Split at each mass scale to retain the light-heavy hierarchy.
        edges = [0.0] + sorted(set(float(abs(mass)) for mass in self.h))
        edges.append(np.inf)
        integral = 0.0
        error = 0.0
        for lower, upper in zip(edges[:-1], edges[1:]):
            value, estimate = quad(
                lambda momentum: momentum
                * self.frequency_coefficients(momentum, fermion)[1],
                lower,
                upper,
                epsabs=tolerance,
                epsrel=tolerance,
                limit=250,
            )
            integral += value
            error += estimate
        second = self.frequency_coefficients(0.0, fermion)[0]
        inverse_mass_sum = np.sum(1 / np.abs(self.h))
        if fermion:
            return Contribution(-integral, second / 12, -inverse_mass_sum / 240, error)
        return Contribution(integral, second / 24, -7 * inverse_mass_sum / 1920, error)

    def leading_coefficient(self, numerical=False):
        """Coefficient C1 of Lambda, with power divergences subtracted.

        The paired second-order integrals reduce exactly to the displayed
        signed-mass expression. A scalar source has a linear power divergence;
        dimensional regularization retains -sum(F_ii |h_i|)/2.
        """
        mass = np.abs(self.h)
        endpoint = np.sum(mass) / 8
        rotation = -sum(
            self.a[i, j] ** 2 * (self.h[i] - self.h[j]) ** 2
            / (2 * (mass[i] + mass[j]))
            for i in range(self.n) for j in range(i + 1, self.n)
        )
        source = -np.sum(np.diag(self.f) * mass) / 2
        result = {
            "endpoint": float(endpoint),
            "rotation": float(rotation),
            "source_dimensional_regularization": float(source),
            "total": float(endpoint + rotation + source),
        }
        if numerical:
            rotation_only = HeavyMatrix(np.diag(self.h), self.a)
            integral, error = quad(
                lambda momentum: momentum * (
                    rotation_only.frequency_coefficients(momentum)[0]
                    - rotation_only.frequency_coefficients(momentum, True)[0]
                ),
                0,
                np.inf,
                epsabs=2e-9,
                epsrel=2e-9,
                limit=250,
            )
            result["rotation_numerical"] = integral
            result["rotation_quadrature_error"] = error
            result["rotation_identity_residual"] = integral - rotation
        return result

    def report(self):
        boson = self.contribution()
        fermion = self.contribution(fermion=True)
        return {
            "signed_mass": self.h.tolist(),
            "boson": boson.report(),
            "fermion": fermion.report(),
            "total": boson.total + fermion.total,
            "leading_coefficient": self.leading_coefficient(),
        }


def analytic_pair(a, b, nu, shifts=(0.0, 0.0), opposite=True):
    """Independent closed formulas from massive-sector-matching.md."""
    total = a + b
    difference = a - b
    t1, t2 = (shift - 1 / 12 for shift in shifts)
    boson = (
        -(t1 + nu**2 * difference * (a + 3 * b) / (3 * total**2)) ** 2 / (8 * a)
        -(t2 - nu**2 * difference * (3 * a + b) / (3 * total**2)) ** 2 / (8 * b)
        -total / (360 * a * b)
        -8 * nu**4 * difference**2 / (45 * total**3)
    )
    fermion = -total / (240 * a * b)
    if opposite:
        fermion += nu**2 / (6 * total)
        fermion -= 2 * nu**4 * (2 * a**2 + a * b + 2 * b**2) / (15 * total**3)
    else:
        fermion -= 4 * nu**4 * difference**2 / (15 * total**3)
    return boson, fermion


def check_pair():
    cases = [
        (1.0, 1.0, 0.75, (0.0, 0.0), True),
        (0.7, 2.1, 0.63, (0.13, -0.09), True),
        (0.7, 2.1, 0.63, (0.13, -0.09), False),
    ]
    maximum_error = 0.0
    for a, b, nu, shifts, opposite in cases:
        matrix = HeavyMatrix(
            np.diag([a, -b if opposite else b]),
            nu * np.array([[0.0, -1.0], [1.0, 0.0]]),
            np.diag(shifts),
        )
        expected = analytic_pair(a, b, nu, shifts, opposite)
        actual = (matrix.contribution().total, matrix.contribution(True).total)
        error = max(abs(x - y) for x, y in zip(actual, expected))
        maximum_error = max(maximum_error, error)
        if not np.allclose(actual, expected, rtol=2e-8, atol=2e-10):
            raise AssertionError((actual, expected))
    return {"analytic_pair_case_count": len(cases), "maximum_absolute_error": maximum_error}


def critical_scan():
    """Source-free mixed chain with its leading induced helix fixed by C1=0."""
    result = []
    zero = np.zeros((2, 2))
    rotation = np.diag([1.5, 0.5])
    generator = np.block([[zero, -rotation], [rotation, zero]])
    for ratio in (0.1, 0.3, 0.5, 1.0, 3.0):
        plus = np.array([[0.0, ratio], [ratio, 1.0]])
        minus = np.array([[0.0, ratio], [ratio, -1.0]])
        hessian = np.block([[plus, zero], [zero, minus]])
        at_unit_mu = HeavyMatrix(hessian, generator)
        leading = at_unit_mu.leading_coefficient(numerical=ratio == 0.5)
        c0 = leading["endpoint"]
        angular = -leading["rotation"]
        mu = np.sqrt(c0 / angular)
        full = HeavyMatrix(hessian, mu * generator).report()
        row = {
            "c": 1.0,
            "d": ratio,
            "C0": c0,
            "G_theta": angular,
            "critical_mu": mu,
            "full_matrix": full,
        }
        if ratio == 0.5:
            row["leading_integral_check"] = leading
            angular_source = generator @ hessian - hessian @ generator
            source_values = {}
            for name, matrix in (("F_R", hessian), ("F_I", angular_source)):
                positive = HeavyMatrix(hessian, mu * generator, matrix).contribution().total
                negative = HeavyMatrix(hessian, mu * generator, -matrix).contribution().total
                base = full["boson"]["total"]
                source_values[name] = {
                    "linear": (positive - negative) / 2,
                    "quadratic": (positive + negative) / 2 - base,
                }
            together = HeavyMatrix(hessian, mu * generator, hessian + angular_source).contribution().total
            source_values["mixed_FR_FI"] = (
                together - full["boson"]["total"]
                -sum(item["linear"] + item["quadratic"] for item in source_values.values())
            )
            row["source_dependence"] = source_values
        result.append(row)
    return result


def critical_source():
    """Repaired parity-doubled critical sample including its auxiliary source.

    The leading grand potential per N*R is
        T/4 - 2*G*mu^2 + F_A*(4*pi*tau*kappa - T).
    Exact two-by-two spectral-projector derivatives fix F_A. The common
    scalar shift is F_A*I in both parity blocks, while fermion masses reverse.
    """
    a, b, c, d, kappa = 1 / 3, -1.0, 1.0, 0.5, 0.5
    root10, root34 = np.sqrt(10), np.sqrt(34)
    tau = (root10 + root34) / (6 * np.pi)
    trace_mass = (root10 + root34) / 3
    trace_derivative = -2 * root10 / 15 + 10 * root34 / 51
    angular = -root10 / 8 + 123 * root34 / 680
    angular_derivative = 11 * root10 / 100 - 2803 * root34 / 28900
    mu_squared = trace_mass / (8 * angular)
    fa = (
        2 * angular_derivative * mu_squared - trace_derivative / 4
    ) / (4 * np.pi * tau - trace_derivative)
    mu = np.sqrt(mu_squared)
    plus = np.array([[a * kappa, d], [d, b * kappa + c]])
    minus = np.array([[a * kappa, d], [d, b * kappa - c]])
    zero = np.zeros((2, 2))
    hessian = np.block([[plus, zero], [zero, minus]])
    rotation = np.diag([1.5, 0.5])
    connection = mu * np.block([[zero, -rotation], [rotation, zero]])
    full = HeavyMatrix(hessian, connection, fa * np.eye(4)).report()
    determinant_leading = 2 * full["leading_coefficient"]["total"]
    tree_leading = 4 * np.pi * tau * kappa * fa
    kappa_residual = (
        trace_derivative / 4 - 2 * angular_derivative * mu_squared
        + fa * (4 * np.pi * tau - trace_derivative)
    )
    return {
        "scope": "Parity-doubled critical matching sample with a tree auxiliary source; no finite-N CFT claim.",
        "parameter": {"a": a, "b": b, "c": c, "d": d, "kappa": kappa, "tau": tau},
        "T": trace_mass,
        "T_prime": trace_derivative,
        "G": angular,
        "G_prime": angular_derivative,
        "mu_squared": mu_squared,
        "mu": mu,
        "F_A": fa,
        "single_block": full,
        "doubled_B": 2 * full["total"],
        "leading_stationarity": {
            "gap_residual": 4 * np.pi * tau * kappa - trace_mass,
            "determinant": determinant_leading,
            "tree_auxiliary": tree_leading,
            "sum": determinant_leading + tree_leading,
            "kappa_derivative_residual": kappa_residual,
        },
    }


def chain_invariant(a, d, kappa):
    """Analytic T,G for two indefinite blocks, allowing complex kappa.

    Signs of the two eigenvalues in each block are fixed to (+,-). This
    avoids absolute values and permits a complex-step derivative of G.
    The caller ensures 0 < a < 4*d^2 and real kappa > 0.
    """
    rotation = np.diag([1.5, 0.5])
    eigenvalues = []
    projectors = []
    gaps = []
    for sign in (1, -1):
        block = np.array([[a * kappa, d], [d, -kappa + sign]])
        trace = (a - 1) * kappa + sign
        gap = np.sqrt(((a + 1) * kappa - sign) ** 2 + 4 * d**2)
        gaps.append(gap)
        eigenvalues.append([(trace + branch * gap) / 2 for branch in (1, -1)])
        projectors.append([
            np.eye(2) / 2 + branch * (block - trace * np.eye(2) / 2) / gap
            for branch in (1, -1)
        ])
    angular = 0.0
    signs = (1, -1)
    for i in range(2):
        for j in range(2):
            first, second = eigenvalues[0][i], eigenvalues[1][j]
            weight = np.trace(projectors[0][i] @ rotation @ projectors[1][j] @ rotation)
            angular += (
                (first - second) ** 2 * weight
                / (2 * (signs[i] * first + signs[j] * second))
            )
    return sum(gaps), angular


def source_scan():
    """Bounded 27-point scan of the repaired source-matched family."""
    rows = []
    zero = np.zeros((2, 2))
    rotation = np.diag([1.5, 0.5])
    generator = np.block([[zero, -rotation], [rotation, zero]])
    for d in (0.3, 0.5, 1.0):
        for fraction in (0.2, 0.6, 0.9):
            a = 4 * d**2 * fraction
            for kappa in (0.2, 0.5, 1.0):
                trace_mass, angular = chain_invariant(a, d, kappa)
                angular_derivative = chain_invariant(a, d, kappa + 1e-20j)[1].imag / 1e-20
                trace_derivative = sum(
                    (a + 1) * ((a + 1) * kappa - sign)
                    / np.sqrt(((a + 1) * kappa - sign) ** 2 + 4 * d**2)
                    for sign in (1, -1)
                )
                tau = trace_mass / (4 * np.pi * kappa)
                mu_squared = trace_mass / (8 * angular)
                fa = (
                    2 * angular_derivative * mu_squared - trace_derivative / 4
                ) / (trace_mass / kappa - trace_derivative)
                plus = np.array([[a * kappa, d], [d, -kappa + 1]])
                minus = np.array([[a * kappa, d], [d, -kappa - 1]])
                hessian = np.block([[plus, zero], [zero, minus]])
                model = HeavyMatrix(hessian, np.sqrt(mu_squared) * generator, fa * np.eye(4))
                boson = model.contribution()
                fermion = model.contribution(True)
                leading_determinant = 2 * model.leading_coefficient()["total"]
                leading_tree = 4 * np.pi * tau * kappa * fa
                rows.append({
                    "a": a,
                    "b": -1.0,
                    "c": 1.0,
                    "d": d,
                    "fraction": fraction,
                    "kappa": kappa,
                    "tau": float(tau),
                    "mu": float(np.sqrt(mu_squared)),
                    "F_A": float(fa),
                    "T": float(trace_mass),
                    "T_prime": float(trace_derivative),
                    "G": float(angular),
                    "G_prime": float(angular_derivative),
                    "minimum_absolute_mass": float(np.min(np.abs(model.h))),
                    "B_boson_single": boson.total,
                    "B_fermion_single": fermion.total,
                    "B_doubled": 2 * (boson.total + fermion.total),
                    "quadrature_error_boson_single": boson.quadrature_error,
                    "quadrature_error_fermion_single": fermion.quadrature_error,
                    "quadrature_error_doubled_sum": 2 * (boson.quadrature_error + fermion.quadrature_error),
                    "leading_determinant_doubled": leading_determinant,
                    "leading_tree_auxiliary": float(leading_tree),
                    "leading_cancellation_residual": float(leading_determinant + leading_tree),
                })
    artifact = {
        "scope": "Bounded 27-point parity-doubled heavy determinant scan with leading auxiliary-source stationarity. Negative samples do not establish a universal sign or a finite-N CFT result.",
        "derivative_method": "Analytic 2x2 spectral projectors; complex step 1e-20 for G_prime and analytic T_prime.",
        "row": rows,
    }
    destination = Path(__file__).with_name("mass-chain-source-scan.json")
    destination.write_text(json.dumps(artifact, indent=2) + "\n")
    largest = max(rows, key=lambda row: row["B_doubled"])
    smallest = min(rows, key=lambda row: row["B_doubled"])
    return {
        "artifact": str(destination),
        "point_count": len(rows),
        "positive_count": sum(int(row["B_doubled"] > 0) for row in rows),
        "maximum_B": largest,
        "minimum_B": smallest,
        "maximum_quadrature_error_doubled_sum": max(row["quadrature_error_doubled_sum"] for row in rows),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kappa", type=float, default=0.3)
    parser.add_argument("--b-kappa", type=float, default=1.0)
    parser.add_argument("--c", type=float, default=2.0)
    parser.add_argument("--d", type=float, default=0.1)
    parser.add_argument("--a", type=float, help="Default: tune the Schur average mass to zero.")
    parser.add_argument("--mu", type=float, help="Default: sqrt(1+kappa^2)/2.")
    parser.add_argument("--fa", type=float, default=0.0)
    parser.add_argument("--e", type=float, default=0.0)
    parser.add_argument("--f", type=float, default=0.0)
    parser.add_argument("--shift-matrix", help="JSON symmetric 4x4 source matrix; multiplied by --fa.")
    parser.add_argument("--source-polynomial", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--critical-scan", action="store_true", help="Also match C1=0 for the no-Y/A chain.")
    parser.add_argument("--critical-source", action="store_true", help="Also match the repaired doubled sample with its auxiliary source.")
    parser.add_argument("--source-scan", action="store_true", help="Write the bounded 27-point source-matched scan artifact.")
    args = parser.parse_args()
    kappa, bk, c, d = args.kappa, args.b_kappa, args.c, args.d
    b = bk / kappa
    a = args.a if args.a is not None else d**2 * b / (bk**2 - c**2)
    mu = args.mu if args.mu is not None else np.sqrt(1 + kappa**2) / 2
    plus = np.array([[a * kappa, d], [d, bk + c]])
    minus = np.array([[a * kappa, d], [d, bk - c]])
    zero = np.zeros((2, 2))
    hessian = np.block([[plus, zero], [zero, minus]])
    rotation = np.diag([1.5, 0.5])
    connection = mu * np.block([[zero, -rotation], [rotation, zero]])
    source = (
        np.asarray(json.loads(args.shift_matrix), dtype=float)
        if args.shift_matrix
        else np.diag([args.e, args.f, args.e, args.f])
    )
    output = {
        "scope": "B/Lambda determinant matching; no identification of Lambda with CFT charge.",
        "parameter": {"kappa": kappa, "a": a, "b": b, "c": c, "d": d, "mu": mu, "fa": args.fa},
        "source_matrix": source.tolist(),
    }
    if args.check:
        output["check"] = check_pair()
    output["full_matrix"] = HeavyMatrix(hessian, connection, args.fa * source).report()
    schur_plus = a * kappa - d**2 / (bk + c)
    schur_minus = a * kappa - d**2 / (bk - c)
    schur_matrix = HeavyMatrix(
        np.diag([schur_plus, schur_minus]),
        1.5 * mu * np.array([[0.0, -1.0], [1.0, 0.0]]),
    )
    output["schur_only_zero_source"] = schur_matrix.report()
    if args.source_polynomial:
        values = []
        for scale in (0.0, 1.0, -1.0):
            values.append(HeavyMatrix(hessian, connection, scale * source).report()["total"])
        origin, positive, negative = values
        output["source_polynomial"] = {
            "constant": origin,
            "linear": (positive - negative) / 2,
            "quadratic": (positive + negative) / 2 - origin,
            "meaning": "total B(F_A) = constant + linear*F_A + quadratic*F_A^2",
        }
    if args.critical_scan:
        output["critical_chain_scan"] = critical_scan()
    if args.critical_source:
        output["critical_source_sample"] = critical_source()
    if args.source_scan:
        output["source_family_scan"] = source_scan()
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
