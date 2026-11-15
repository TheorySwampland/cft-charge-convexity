# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "sympy>=1.13"]
# ///
"""Derive and explore the symmetry-closed polynomial mass-chain beta function.

Run with uv run <this file> [--trials 5000] [--seed 614] [--output <file.json>].
Numerical multistart roots are exploratory and do not certify completeness.
"""

import argparse
import json
from itertools import combinations_with_replacement
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.optimize import root


def derive():
    coupling = sp.symbols("u v w e f a b c d", real=True)
    u, v, w, e, f, a, b, c, d = coupling
    field = sp.symbols("A Y p q sp tp xp yp sm tm xm ym", real=True)
    A, Y, p, q, ps, pt, px, py, ms, mt, mx, my = field
    potential = u * A**3 / 6 + v * A * (p**2 + q**2) / 2 + w * A * Y**2 / 2
    for sign, s, t, x, y in [(1, ps, pt, px, py), (-1, ms, mt, mx, my)]:
        potential += e * A * (s**2 + t**2) / 2 + f * A * (x**2 + y**2) / 2
        potential += sign * (
            a * Y * (s**2 + t**2) / 2
            + b * Y * (x**2 + y**2) / 2
            + c * (p * (x**2 - y**2) + 2 * q * x * y) / 2
            + d * (p * (s * x + t * y) + q * (t * x - s * y))
        )
    h = [sp.hessian(sp.diff(potential, coordinate), field) for coordinate in field]
    wave = sp.Matrix(12, 12, lambda i, j: sp.expand(sp.trace(h[i] * h[j])))
    representative = [(0, 0, 0), (0, 2, 2), (0, 1, 1), (0, 4, 4), (0, 6, 6), (1, 4, 4), (1, 6, 6), (2, 6, 6), (2, 4, 6)]

    def component(i, j, k):
        wave_term = sum(
            h[i][j, m] * wave[k, m]
            + h[i][k, m] * wave[j, m]
            + h[j][k, m] * wave[i, m]
            for m in range(12)
        ) / 2
        return sp.expand(-h[i][j, k] / 2 + wave_term + 2 * sp.trace(h[i] * h[j] * h[k]))

    beta = sp.Matrix([sp.factor(component(*index)) for index in representative])
    substitution = dict(zip(coupling, beta))
    expected_h = [matrix.applyfunc(lambda entry: entry.xreplace(substitution)) for matrix in h]
    closure_residual = []
    for i, j, k in combinations_with_replacement(range(12), 3):
        residual = sp.expand(component(i, j, k) - expected_h[i][j, k])
        if residual != 0:
            closure_residual.append(((i, j, k), str(residual)))
    return coupling, beta, closure_residual


def canonicalize(point):
    point = np.array(point, dtype=float)
    point[np.abs(point) < 1e-8] = 0
    if point[1] < 0:
        point[:5] *= -1
    if point[6] < 0 or (point[6] == 0 and point[5] < 0):
        point[5:7] *= -1
    point[7:9] = np.abs(point[7:9])
    return point


def summarize(point, beta_numeric, jacobian_numeric):
    u, v, w, e, f, a, b, c, d = point
    result = {
        "coupling": dict(zip("u v w e f a b c d".split(), map(float, point))),
        "residual": float(np.linalg.norm(beta_numeric(point), ord=np.inf)),
        "beta_eigenvalue": sorted(float(value.real) for value in np.linalg.eigvals(jacobian_numeric(point))),
    }
    if v * w < 0:
        kappa_squared = -v / w
        kappa = np.sqrt(kappa_squared)
        denominator = b * b * kappa_squared - c * c
        result["kappa_squared"] = float(kappa_squared)
        if abs(denominator) > 1e-12:
            result["schur_average_over_Y"] = float(a - d * d * b / denominator)
            result["hierarchy_parameter"] = float(max(abs(d / (b * kappa + c)), abs(d / (b * kappa - c))))
        result["full_heavy_eigenvalue_over_radius"] = sorted(
            float(value)
            for sign in (1, -1)
            for value in np.linalg.eigvalsh([[a * kappa, d], [d, b * kappa + sign * c]])
        )
    return result


def simple_model():
    c, d, rank = sp.symbols("c d N", real=True)

    def contract(number):
        field = sp.symbols("z:" + str(2 + 4 * number), real=True)
        p, q = field[:2]
        potential = 0
        for index in range(number):
            s, t, x, y = field[2 + 4 * index : 6 + 4 * index]
            potential += c * (p * (x**2 - y**2) + 2 * q * x * y) / 2
            potential += d * (p * (s * x + t * y) + q * (t * x - s * y))
        h = [sp.hessian(sp.diff(potential, coordinate), field) for coordinate in field]
        wave = [sp.expand(sp.trace(matrix * matrix)) for matrix in h]
        beta = []
        for i, j, k in [(0, 4, 4), (0, 2, 4)]:
            beta.append(sp.factor((-1 + wave[i] + wave[j] + wave[k]) * h[i][j, k] / 2 + 2 * sp.trace(h[i] * h[j] * h[k])))
        return sp.Matrix(beta), sp.Matrix([wave[0], wave[2], wave[4]]) / 2

    first, first_gamma = contract(1)
    second, second_gamma = contract(2)
    beta = (first + (rank - 1) * (second - first)).applyfunc(sp.factor)
    gamma = (first_gamma + (rank - 1) * (second_gamma - first_gamma)).applyfunc(sp.factor)
    print("Two-coupling rank-N beta:")
    print(" ", beta)
    print("Anomalous dimension Phi,Psi,Chi / epsilon:")
    print(" ", gamma)
    fixed_point = {c: 1 / sp.sqrt(3 * rank + 14), d: 1 / (2 * sp.sqrt(3 * rank + 14))}
    print("Mixed fixed-point residual:", beta.subs(fixed_point).applyfunc(sp.simplify))
    print("Mixed beta eigenvalue / epsilon:", [sp.simplify(value) for value in beta.jacobian([c, d]).subs(fixed_point).eigenvals()])
    print("Mixed anomalous dimension / epsilon:", gamma.subs(fixed_point).applyfunc(sp.simplify))
    print("Mass ratio:", 3 - 2 * sp.sqrt(2))


def classical_branch_diagnostic(entry):
    values = entry["coupling"]
    u, v, w, e, f, a, b, c, d = [values[name] for name in "u v w e f a b c d".split()]
    if not (abs(a) < 1e-7 and abs(b) < 1e-7 and u < 0 < v and w < 0 < e and f < 0):
        return None
    ray = {
        "Phi_Y": 4 / (1 - v / w),
        "Psi_Y": 9 / (1 - e / w),
        "Phi_Chi": (4 - v / f) / (1 - v / f),
        "Psi_Chi": (9 - e / f) / (1 - e / f),
    }
    kernel_root = np.roots([d * d, -e * c, -e * f])
    return {
        "ray_ratio": ray,
        "required_nonzero_A_z_squared": -u / (3 * v),
        "heavy_kernel_z_squared": [float(value.real**2) for value in kernel_root if abs(value.imag) < 1e-9],
        "light_normal_mass_over_radius": float(np.sqrt(v * (v - w))),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=614)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--simple", action="store_true")
    parser.add_argument("--analyze-json", type=Path)
    args = parser.parse_args()
    if args.simple:
        simple_model()
        return
    if args.analyze_json:
        data = json.loads(args.analyze_json.read_text())
        for entry in data["root"]:
            if entry.get("kappa_squared", 1) < 1 / 3 and entry["coupling"]["c"] > 1e-5 and entry["coupling"]["d"] > 1e-5:
                diagnostic = classical_branch_diagnostic(entry)
                if diagnostic:
                    print(json.dumps({"root": entry, "classical_branch": diagnostic}, indent=2))
        return
    coupling, beta, closure = derive()
    print("Closure residual:", closure)
    for name, expression in zip(coupling, beta):
        print(f"B_{name} = {expression}")
    beta_function = sp.lambdify([coupling], beta, modules="numpy", cse=True)
    jacobian_function = sp.lambdify([coupling], beta.jacobian(coupling), modules="numpy", cse=True)

    def beta_numeric(point):
        return np.asarray(beta_function(point), dtype=float).reshape(9)

    def jacobian_numeric(point):
        return np.asarray(jacobian_function(point), dtype=float)

    rng = np.random.default_rng(args.seed)
    unique = []
    converged = 0
    for _ in range(args.trials):
        initial = rng.normal(size=9) * rng.uniform(0.08, 0.30)
        solution = root(beta_numeric, initial, jac=jacobian_numeric, method="hybr", options={"xtol": 1e-10, "maxfev": 800})
        if not np.all(np.isfinite(solution.x)) or np.linalg.norm(beta_numeric(solution.x), ord=np.inf) > 1e-8:
            continue
        converged += 1
        point = canonicalize(solution.x)
        if any(np.linalg.norm(point - previous, ord=np.inf) < 2e-5 for previous in unique):
            continue
        unique.append(point)
    report = [summarize(point, beta_numeric, jacobian_numeric) for point in unique]
    mixing = [entry for entry in report if entry["coupling"]["c"] > 1e-5 and entry["coupling"]["d"] > 1e-5]
    charged = [entry for entry in mixing if "kappa_squared" in entry]
    target_angle = [entry for entry in charged if entry["kappa_squared"] < 1 / 3]
    print(json.dumps({"trials": args.trials, "converged": converged, "unique": len(unique), "nonzero_c_d": len(mixing), "charged_branch": len(charged), "target_angle": len(target_angle)}, indent=2))
    for entry in sorted(charged, key=lambda item: item["kappa_squared"])[:12]:
        print(json.dumps(entry, sort_keys=True))
    if args.output:
        args.output.write_text(json.dumps({"seed": args.seed, "trials": args.trials, "converged": converged, "closure_residual": closure, "root": report}, indent=2) + "\n")


if __name__ == "__main__":
    main()
