# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13", "numpy>=2.0", "scipy>=1.14"]
# ///
"""Cone expansion and directed positive-source tests for the critical family."""

import json
from pathlib import Path

import numpy as np
import sympy as sp

from mass_chain_matching import HeavyMatrix, chain_invariant


def cone_expansion():
    kappa, a, d = sp.symbols("kappa a d", real=True)
    rotation = sp.diag(sp.Rational(3, 2), sp.Rational(1, 2))
    blocks = []
    trace_mass = 0
    for sign in (1, -1):
        hessian = sp.Matrix([[a * kappa, d], [d, -kappa + sign]])
        trace = sp.trace(hessian)
        gap = sp.sqrt(((a + 1) * kappa - sign) ** 2 + 4 * d**2)
        trace_mass += gap
        blocks.append([
            (
                (trace + branch * gap) / 2,
                sp.eye(2) / 2 + branch * (hessian - trace * sp.eye(2) / 2) / gap,
                branch,
            )
            for branch in (1, -1)
        ])
    angular = 0
    for first, first_projector, first_sign in blocks[0]:
        for second, second_projector, second_sign in blocks[1]:
            angular += (
                (first - second) ** 2
                * sp.trace(first_projector * rotation * second_projector * rotation)
                / (2 * (first_sign * first + second_sign * second))
            )
    cone = 2 * angular / trace_mass
    constant = sp.factor(cone.subs(kappa, 0))
    quadratic = sp.factor(sp.diff(cone, kappa, 2).subs(kappa, 0) / 2)
    sample = {a: sp.Rational(1, 125), d: sp.Rational(1, 10)}
    sample_quadratic = sp.factor(quadratic.subs(sample))
    assert sample_quadratic > 0
    return {
        "constant": str(constant),
        "quadratic": str(quadratic),
        "directed_sample_quadratic": str(sample_quadratic),
        "source_leading_coefficient": str(
            sp.factor((quadratic / (2 * constant)).subs(sample))
        ),
    }


def directed_points():
    a, d = 0.008, 0.1
    zero = np.zeros((2, 2))
    rotation = np.diag([1.5, 0.5])
    generator = np.block([[zero, -rotation], [rotation, zero]])
    rows = []
    for kappa in (0.2, 0.5, 1.0):
        trace_mass, angular = chain_invariant(a, d, kappa)
        angular_derivative = chain_invariant(a, d, kappa + 1e-20j)[1].imag / 1e-20
        trace_derivative = sum(
            (a + 1) * ((a + 1) * kappa - sign)
            / np.sqrt(((a + 1) * kappa - sign) ** 2 + 4 * d**2)
            for sign in (1, -1)
        )
        mu = np.sqrt(trace_mass / (8 * angular))
        source = (
            2 * angular_derivative * mu**2 - trace_derivative / 4
        ) / (trace_mass / kappa - trace_derivative)
        plus = np.array([[a * kappa, d], [d, 1 - kappa]])
        minus = np.array([[a * kappa, d], [d, -1 - kappa]])
        hessian = np.block([[plus, zero], [zero, minus]])
        model = HeavyMatrix(hessian, mu * generator, source * np.eye(4))
        boson = model.contribution()
        fermion = model.contribution(True)
        rows.append({
            "a": a,
            "b": -1.0,
            "c": 1.0,
            "d": d,
            "kappa": kappa,
            "tau": float(trace_mass / (4 * np.pi * kappa)),
            "cone": float(2 * angular / trace_mass),
            "mu": float(mu),
            "F_A": float(source),
            "B_doubled": 2 * (boson.total + fermion.total),
            "quadrature_error_doubled_sum": 2 * (
                boson.quadrature_error + fermion.quadrature_error
            ),
        })
    return rows


def main():
    artifact = {
        "scope": (
            "Analytic cone expansion directs three stationary source-family "
            "tests outside the earlier grid. Positive source values disprove "
            "monotonicity as a general shortcut; negative coefficients at "
            "these points do not establish a universal sign."
        ),
        "cone_expansion": cone_expansion(),
        "row": directed_points(),
    }
    output = Path(__file__).with_name("matrix-sign-source.json")
    output.write_text(json.dumps(artifact, indent=2) + "\n")
    print(json.dumps(artifact, indent=2))


if __name__ == "__main__":
    main()
