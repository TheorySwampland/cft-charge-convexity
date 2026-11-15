# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "mpmath>=1.3"]
# ///
"""Track selected supplied homotopy charts through the local gapped phase.

Only the gap equation and its complete auxiliary matching are solved.
No beta-function calls or RG search are performed by this script.
"""

import argparse
import json
from pathlib import Path

import numpy as np

import critical_flip_moduli as mod
import critical_flip_running as rg


FOLDER = Path(__file__).parent
CHAMBER_SIGN = np.diag([1., -1., 1., -1., 1., -1.])
CHAMBER_LINEAR = np.einsum("aij,jk,bki->ab", mod.LOCAL_T, CHAMBER_SIGN, mod.LOCAL_T)


def parameter_derivative(point, h, charge=2):
    """Analytic chart derivative by complex step, holding the tadpole fixed."""
    tadpole = mod.reduced_problem(point, charge)["data"](h)[1]
    result = np.zeros((12, 23))
    for column in range(23):
        shifted = np.asarray(point, dtype=complex).copy()
        shifted[column] += 1e-25j
        matrix = rg.chart_matrix(shifted, charge)[0]
        direction = rg.critical_frame(shifted[-1], charge)[2]
        source = mod.B_ODD.T @ rg.EMBEDDING[charge][0][0] @ direction
        coupling = mod.B_ODD.T @ matrix @ mod.B_EVEN
        result[:, column] = np.imag(-source + coupling @ tadpole / (4 * np.pi)) / 1e-25
    return result


def mass_block(h):
    return np.einsum("a,aij->ij", h, mod.LOCAL_T) / np.sqrt(2)


def definite_chamber(point, charge=2):
    """Exact linear candidate for the original Hx>0, Hy<0 real chamber."""
    problem = mod.reduced_problem(point, charge)
    jacobian = np.eye(12) + problem["coupling"] @ CHAMBER_LINEAR / (4 * np.pi)
    candidate = np.linalg.solve(jacobian, problem["source"])
    matrix = mass_block(candidate)
    x = np.linalg.eigvalsh(matrix[::2, ::2])
    y = np.linalg.eigvalsh(matrix[1::2, 1::2])
    return {
        "candidate_mass_coordinate": candidate.tolist(),
        "x_block_eigenvalue": x.tolist(), "y_block_eigenvalue": y.tolist(),
        "inside_original_definite_chamber": bool(x[0] > 0 and y[-1] < 0),
        "linear_gap_jacobian_minimum_singular_value": float(np.linalg.svd(jacobian, compute_uv=False)[-1]),
        "linear_gap_residual": float(np.linalg.norm(jacobian @ candidate - problem["source"])),
        "scope": "Within this definite TR+C chamber the gap is exactly linear. An invertible linear map with a candidate outside the chamber excludes a root in that chamber, not other chambers or symmetry-breaking branches.",
    }


def directional_mass_diagnostic(point, h, velocity, charge=2):
    problem = mod.reduced_problem(point, charge)
    derivative = -np.linalg.solve(problem["jacobian"](h), parameter_derivative(point, h, charge) @ velocity)
    values, vectors = np.linalg.eigh(mass_block(h))
    velocities = np.diag(vectors.T @ mass_block(derivative) @ vectors)
    zeros = [-float(value / slope) if value * slope < 0 else None
             for value, slope in zip(values, velocities)]
    return {
        "parameter_velocity": np.asarray(velocity).tolist(),
        "mass_coordinate_velocity": derivative.tolist(),
        "signed_mass": values.tolist(), "signed_mass_velocity": velocities.tolist(),
        "positive_linear_mass_zero_distance": zeros,
        "first_linear_mass_zero_distance": min(
            (value for value in zeros if value is not None), default=None),
        "scope": "First derivative along the supplied tangent, not a nonlinear boundary location.",
    }


def ball_estimate(point, center, charge=2):
    """Conservative exact theorem evaluated numerically, not interval-certified."""
    problem = mod.reduced_problem(point, charge)
    jacobian = problem["jacobian"](center)
    inverse = np.linalg.inv(jacobian)
    eta = np.linalg.norm(inverse @ problem["residual"](center))
    epsilon = np.linalg.norm(np.eye(12) - inverse @ jacobian, 2)
    preconditioned_coupling = np.linalg.norm(inverse @ problem["coupling"], 2)
    mass_gap = np.min(np.abs(np.linalg.eigvalsh(mass_block(center))))
    radius = max(2 * eta, 1e-14 * max(1., np.linalg.norm(center)))
    kappa = float("inf") if radius >= mass_gap else (
        epsilon + preconditioned_coupling * radius / (np.pi * (mass_gap - radius))
    )
    succeeds = bool(kappa < 1 and eta + kappa * radius <= radius)
    return {
        "physical_mass_gap_at_center": float(mass_gap),
        "eta_frozen_inverse_residual": float(eta),
        "epsilon_inverse_defect": float(epsilon),
        "norm_inverse_times_C": float(preconditioned_coupling),
        "radius": float(radius),
        "kappa_upper_estimate": float(kappa) if np.isfinite(kappa) else None,
        "sufficient_inequalities_hold_in_floating_point": succeeds,
        "scope": "The inequality is a sufficient local contraction criterion with exact bounds; these floating-point inputs are not a validated numerical certificate.",
    }


def align_hessian(old_data, new_data):
    old_frame, new_frame = old_data["active"], new_data["active"]
    if old_frame.shape != new_frame.shape:
        return {"same_active_dimension": False}
    left, singular, right = np.linalg.svd(new_frame.T @ old_frame)
    rotation = left @ right
    aligned = rotation.T @ new_data["hessian"] @ rotation
    change = np.linalg.norm(aligned - old_data["hessian"], 2)
    old_gap = np.min(np.abs(old_data["eigenvalues"][old_data["normal"]]))
    report = {
        "same_active_dimension": True,
        "minimum_active_subspace_overlap": float(singular[-1]),
        "aligned_hessian_change_norm": float(change),
        "previous_normal_gap": float(old_gap),
        "weyl_normal_gap_lower_bound": float(old_gap - change),
    }
    # Geometric radial/circle tangents remain defined at a predictor point,
    # where the two Hessian eigenvalues need not yet vanish exactly.
    def normal_frame(data):
        mass = data["mass"]
        orbit = mod.GENERATOR @ mass - mass @ mod.GENERATOR
        source = np.einsum("aij,ji->a", rg.T, mass) / 2
        source_orbit = np.einsum("aij,ji->a", rg.T, orbit) / 2
        tangents = data["active"].T @ np.column_stack((source, source_orbit))
        frame = np.linalg.qr(tangents, mode="complete")[0][:, 2:]
        return data["active"] @ frame, frame.T @ data["hessian"] @ frame

    old_normal, old_compressed = normal_frame(old_data)
    new_normal, new_compressed = normal_frame(new_data)
    left, overlap, right = np.linalg.svd(new_normal.T @ old_normal)
    transport = left @ right
    delta = transport.T @ new_compressed @ transport - old_compressed
    eigenvalues, eigenvectors = np.linalg.eigh(old_compressed)
    inverse_absolute_sqrt = (eigenvectors / np.sqrt(np.abs(eigenvalues))) @ eigenvectors.T
    relative = inverse_absolute_sqrt @ delta @ inverse_absolute_sqrt
    relative_norm = np.linalg.norm(relative, 2)
    report["normal_relative_comparison"] = {
        "minimum_normal_subspace_overlap": float(overlap[-1]),
        "relative_compressed_hessian_change_norm": float(relative_norm),
        "endpoint_inertia_bound_below_one": bool(relative_norm < 1),
        "scope": "Congruence-relative sufficient endpoint inertia test in transported geometric normal frames; predictor values are provisional and floating-point, not a uniform path certificate.",
    }
    return report


def predict_step(old_point, old_h, new_point, charge=2):
    old_problem = mod.reduced_problem(old_point, charge)
    new_problem = mod.reduced_problem(new_point, charge)
    parameter_change = np.asarray(new_point) - np.asarray(old_point)
    jacobian = old_problem["jacobian"](old_h)
    derivative = parameter_derivative(old_point, old_h, charge)
    delta_h = -np.linalg.solve(jacobian, derivative @ parameter_change)
    predicted = old_h + delta_h
    old_gap = np.min(np.abs(np.linalg.eigvalsh(mass_block(old_h))))
    mass_change = np.linalg.norm(mass_block(delta_h), 2)
    inverse_jacobian_change = np.linalg.norm(
        np.linalg.solve(jacobian, new_problem["jacobian"](predicted) - jacobian), 2
    )
    old_data = mod.active_data(old_h, old_problem)
    new_data = mod.active_data(predicted, new_problem)
    alignment = align_hessian(old_data, new_data)
    g_values = np.linalg.eigvalsh(old_problem["matrix"])
    retained = np.abs(g_values) > max(1e-9, 1e-10 * np.max(np.abs(g_values)))
    g_gap = np.min(np.abs(g_values[retained]))
    g_change = np.linalg.norm(new_problem["matrix"] - old_problem["matrix"], 2)
    fractions = [1.]
    for numerator, denominator in (
        (.25 * old_gap, mass_change), (.25, inverse_jacobian_change),
        (.25 * g_gap, g_change),
        (.25, alignment.get("normal_relative_comparison", {}).get(
            "relative_compressed_hessian_change_norm", float("inf"))),
    ):
        if denominator > 0:
            fractions.append(numerator / denominator)
    report = {
        "parameter_step_norm": float(np.linalg.norm(parameter_change)),
        "predicted_mass_coordinate_step_norm": float(np.linalg.norm(delta_h)),
        "previous_gap_jacobian_minimum_singular_value": float(np.linalg.svd(jacobian, compute_uv=False)[-1]),
        "predicted_physical_mass_change_norm": float(mass_change),
        "previous_physical_mass_gap": float(old_gap),
        "predicted_inverse_preconditioned_jacobian_change": float(inverse_jacobian_change),
        "finite_coupling_change_norm": float(g_change),
        "previous_nonzero_finite_coupling_gap": float(g_gap),
        "predicted_active_hessian": alignment,
        "linear_safety_fraction_estimate": float(max(0., min(fractions))),
        "safety_fraction_scope": "A quarter-margin predictor heuristic; it does not certify a nonlinear path or locate a phase transition.",
        "predicted_center_contraction": ball_estimate(new_point, predicted, charge),
    }
    return predicted, report


def match_point(old_record, supplied, digits=70):
    old_point = np.asarray(old_record["point"])
    old_h = np.asarray(old_record["gap"]["mass_coordinate"])
    point = np.asarray(supplied["point"])
    predicted, prediction = predict_step(old_point, old_h, point)
    result = mod.analyze_chart(point, initial_h=predicted, digits=digits)
    result["homotopy"] = {key: supplied[key] for key in
                          ("sequence", "s", "arclength", "full_residual", "homotopy_full_residual")
                          if key in supplied}
    result["prediction"] = prediction
    result["previous_matched_sequence"] = old_record["homotopy"]["sequence"]
    result["original_definite_chamber"] = definite_chamber(point)
    if result["gap"]["residual_norm"] <= 1e-8:
        old_data = mod.active_data(old_h, mod.reduced_problem(old_point, 2))
        h = np.asarray(result["gap"]["mass_coordinate"])
        new_data = mod.active_data(h, mod.reduced_problem(point, 2))
        result["accepted_branch_hessian_comparison"] = align_hessian(old_data, new_data)
        result["corrected_center_contraction"] = ball_estimate(point, h)
        result["predictor_correction_norm"] = float(np.linalg.norm(h - predicted))
        old_inertia = int(np.count_nonzero(np.linalg.eigvalsh(mass_block(old_h)) < 0))
        new_inertia = int(np.count_nonzero(np.linalg.eigvalsh(mass_block(h)) < 0))
        result["mass_inertia"] = {
            "previous_negative_count": old_inertia, "new_negative_count": new_inertia,
            "same_gapped_chamber_possible": old_inertia == new_inertia,
            "scope": "Different inertias cannot be connected within one gapped mass chamber. Equal inertia alone does not prove a continued branch.",
        }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sequence", type=int, nargs="*", default=[])
    parser.add_argument("--input", type=Path, default=FOLDER / "critical-flip-homotopy.json")
    parser.add_argument("--output", type=Path, default=FOLDER / "critical-flip-phase.json")
    parser.add_argument("--digits", type=int, default=70)
    args = parser.parse_args()
    if args.output.exists():
        output = json.loads(args.output.read_text())
    else:
        native = json.loads((FOLDER / "critical-sign-resonance.json").read_text())
        saved = json.loads((FOLDER / "critical-flip-running.json").read_text())
        point = np.asarray(next(r["seed"] for r in saved["records"] if r["metadata"]["charge"] == 2))
        y = np.asarray(native["construction"]["coordinate"], dtype=float)[mod.REAL_INDEX]
        amplitude = mod.reduced_problem(point, 2)["source"] @ y
        if amplitude <= 0:
            raise ValueError("The frozen homotopy seed requires a positive source convention.")
        baseline = mod.analyze_chart(point, initial_h=y / amplitude, digits=args.digits)
        baseline["homotopy"] = {"sequence": 0, "s": 1., "arclength": 0.}
        baseline["native_critical_amplitude"] = float(amplitude)
        baseline["reference_coefficient"] = json.loads((FOLDER / "critical-flip.json").read_text())["coefficient"]
        baseline["original_definite_chamber"] = definite_chamber(point)
        baseline["corrected_center_contraction"] = ball_estimate(point, np.asarray(baseline["gap"]["mass_coordinate"]))
        output = {
            "scope": "Selected leading-N local phase checks along an externally supplied homotopy. No RG search, global dominance, or finite-N CFT claim.",
            "seed": "Original M1000 aligned charge2, critical-flip-running.json frozen seed.",
            "records": [baseline],
        }
        args.output.write_text(json.dumps(output, indent=2) + "\n")
        print("Baseline", baseline.get("matching", {}).get("inverse_charge_coefficient_per_N_squared"),
              baseline["matching_status"], flush=True)
    if args.sequence:
        supplied = json.loads(args.input.read_text())["records"]
        for sequence in args.sequence:
            if any(r["homotopy"]["sequence"] == sequence for r in output["records"]):
                print("Already recorded", sequence, flush=True)
                continue
            record = next(r for r in supplied if r["sequence"] == sequence)
            previous = max((r for r in output["records"]
                            if r["homotopy"]["arclength"] < record["arclength"] and "matching" in r),
                           key=lambda r: r["homotopy"]["arclength"])
            result = match_point(previous, record, args.digits)
            output["records"].append(result)
            args.output.write_text(json.dumps(output, indent=2) + "\n")
            print("Sequence", sequence, "s", record["s"], result["matching_status"],
                  "b", result.get("matching", {}).get("inverse_charge_coefficient_per_N_squared"),
                  "gap", result["gap"]["residual_norm"], flush=True)
    if args.input.exists() and "seed_mass_tangent" not in output:
        supplied_data = json.loads(args.input.read_text())
        source = next(r for r in supplied_data["records"] if r["sequence"] == 0)
        baseline = next(r for r in output["records"] if r["homotopy"]["sequence"] == 0)
        velocity = np.asarray(source["tangent"][:23]) * supplied_data["coordinate_scale"]
        output["seed_mass_tangent"] = directional_mass_diagnostic(
            np.asarray(baseline["point"]), np.asarray(baseline["gap"]["mass_coordinate"]), velocity)
    for record in output["records"]:
        if "original_definite_chamber" not in record:
            record["original_definite_chamber"] = definite_chamber(record["point"])
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print("Saved", args.output, flush=True)


if __name__ == "__main__":
    main()
