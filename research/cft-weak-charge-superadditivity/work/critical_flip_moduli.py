# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "mpmath>=1.3"]
# ///
"""Fixed-chart flat-gap and full-source matching for the 42-bilinear model.

The gap ansatz preserves time reversal and charge conjugation. Auxiliary
matching retains Im(G0) plus both critical directions, normally dimension40.
The optional beta diagnostic evaluates only supplied points. No
beta-function fixed-point search is performed.
"""

import argparse
from fractions import Fraction
import json
from pathlib import Path

import numpy as np
from mpmath import mp
from scipy.optimize import least_squares

import critical_flip_running as rg
from critical_flip_moderate import seed_point
from critical_sign_resonance import determinant_data


FOLDER = Path(__file__).parent
REAL_INDEX = np.array([i for i, label in enumerate(rg.LABEL) if not label.endswith("I")])
REAL_LABEL = [rg.LABEL[i] for i in REAL_INDEX]
LOCAL_T = rg.LOCAL_T[REAL_INDEX]
B_ODD = np.zeros((42, len(REAL_INDEX)))
B_EVEN = np.zeros_like(B_ODD)
for column, index in enumerate(REAL_INDEX):
    B_ODD[index, column] = B_EVEN[index, column] = 1 / np.sqrt(2)
    B_ODD[index + 21, column] = -1 / np.sqrt(2)
    B_EVEN[index + 21, column] = 1 / np.sqrt(2)
GENERATOR_LOCAL = np.zeros((6, 6))
for flavor, weight in enumerate((1, 2, 3)):
    GENERATOR_LOCAL[2 * flavor, 2 * flavor + 1] = -weight
    GENERATOR_LOCAL[2 * flavor + 1, 2 * flavor] = weight
GENERATOR = np.zeros((12, 12))
GENERATOR[:6, :6] = GENERATOR[6:, 6:] = GENERATOR_LOCAL


def absolute_data(matrix):
    values, rotation = np.linalg.eigh(matrix)
    absolute = (rotation * np.abs(values)) @ rotation.T
    left, right = values[:, None], values[None, :]
    difference = left - right
    close = np.abs(difference) < 1e-11 * max(1., np.max(np.abs(values)))
    divided = np.empty_like(difference)
    np.divide(np.abs(left) - np.abs(right), difference, out=divided, where=~close)
    divided[close] = np.broadcast_to(np.sign((left + right) / 2), difference.shape)[close]
    return absolute, values, rotation, divided


def reduced_problem(parameters, charge):
    """Return unit-source problem; physical M12=diag(H6,-H6)/sqrt(2)."""
    parameters = np.asarray(parameters, dtype=float)
    matrix, projector, _ = rg.chart_matrix(parameters, charge)
    direction = rg.critical_frame(parameters[-1], charge)[2]
    real = rg.EMBEDDING[charge][0][0] @ direction
    imaginary = rg.EMBEDDING[charge][1][0] @ direction
    source = B_ODD.T @ real
    coupling = B_ODD.T @ matrix @ B_EVEN

    def data(h):
        mass = np.einsum("a,aij->ij", h, LOCAL_T)
        absolute, signed, rotation, divided = absolute_data(mass)
        rotated = np.einsum("ji,ajk,kl->ail", rotation, LOCAL_T, rotation)
        tadpole = np.einsum("aij,ji->a", LOCAL_T, absolute)
        derivative = np.einsum("aij,bij,ij->ab", rotated, rotated, divided)
        return mass, tadpole, derivative

    def residual(h):
        return h - source + coupling @ data(h)[1] / (4 * np.pi)

    def jacobian(h):
        return np.eye(len(source)) + coupling @ data(h)[2] / (4 * np.pi)

    return {
        "matrix": matrix, "projector": projector, "real": real,
        "imaginary": imaginary, "source": source, "coupling": coupling,
        "data": data, "residual": residual, "jacobian": jacobian,
    }


def solve_gap(parameters, charge=2, initial_h=None, bound=300., max_nfev=400):
    """One local solve at the supplied chart; no random or RG search."""
    problem = reduced_problem(parameters, charge)
    start = problem["source"] if initial_h is None else np.asarray(initial_h, dtype=float)
    if np.max(np.abs(start)) >= bound:
        raise ValueError("Initial mass coordinate exceeds the requested gap-search bound.")
    fit = least_squares(
        problem["residual"], start, jac=problem["jacobian"],
        bounds=(-bound, bound), max_nfev=max_nfev,
        xtol=1e-13, ftol=1e-13, gtol=1e-13,
    )
    report = {
        "mass_coordinate": fit.x.tolist(), "initial_mass_coordinate": start.tolist(),
        "residual_norm": float(np.linalg.norm(problem["residual"](fit.x))),
        "nfev": fit.nfev, "status": fit.status, "message": fit.message,
        "coordinate_bound": bound, "max_nfev": max_nfev,
        "critical_real_amplitude": float(problem["source"] @ fit.x),
        "jacobian_singular_values": np.linalg.svd(problem["jacobian"](fit.x), compute_uv=False).tolist(),
    }
    return fit.x, problem, report


def active_data(h, problem):
    """All active sources, not only the TR+C gap coordinates."""
    matrix = problem["matrix"]
    sigma = B_ODD @ h
    mass = np.einsum("a,aij->ij", sigma, rg.T)
    absolute, signed, rotation, divided = absolute_data(mass)
    tadpole = np.einsum("aij,ji->a", rg.T, absolute)
    values, vectors = np.linalg.eigh(matrix)
    cutoff = max(1e-9, 1e-10 * np.max(np.abs(values)))
    retained = np.abs(values) > cutoff
    inverse = (vectors[:, retained] / values[retained]) @ vectors[:, retained].T
    active = np.column_stack((problem["real"], problem["imaginary"], vectors[:, retained]))
    basis = np.einsum("Ia,Iij->aij", active, rg.T)
    rotated_basis = np.einsum("ji,ajk,kl->ail", rotation, basis, rotation)
    derivative = np.einsum("aij,bij,ij->ab", rotated_basis, rotated_basis, divided)
    leading_hessian = -2 * np.pi * active.T @ inverse @ active - derivative / 2
    leading_hessian = (leading_hessian + leading_hessian.T) / 2
    eigenvalues, eigenvectors = np.linalg.eigh(leading_hessian)
    normal = np.abs(eigenvalues) > 1e-8
    report = {
        "physical_mass_block": mass[:6, :6].tolist(),
        "physical_signed_mass_block": np.linalg.eigvalsh(mass[:6, :6]).tolist(),
        "minimal_absolute_physical_mass": float(np.min(np.abs(signed))),
        "ambient_source": sigma.tolist(),
        "finite_coupling_rank": int(np.count_nonzero(retained)),
        "finite_coupling_rank_threshold": float(cutoff),
        "finite_coupling_eigenvalues": values[retained].tolist(),
        "active_source_dimension": int(active.shape[1]),
        "leading_hessian_4pi_W_eigenvalues": eigenvalues.tolist(),
        "leading_hessian_nullity": int(np.count_nonzero(~normal)),
        "leading_hessian_nullity_threshold": 1e-8,
        "minimum_nonzero_absolute_hessian_eigenvalue": float(np.min(np.abs(eigenvalues[normal]))),
        "residual": {
            "full_gap": float(np.linalg.norm(sigma - problem["real"] + matrix @ tadpole / (4 * np.pi))),
            "critical_tadpole": float(np.linalg.norm(problem["projector"] @ tadpole)),
            "active_orthonormality": float(np.linalg.norm(active.T @ active - np.eye(active.shape[1]))),
            "parity_mass_pairing": float(np.linalg.norm(mass[:6, :6] + mass[6:, 6:])),
        },
    }
    return {
        "mass": mass, "signed": signed, "rotation": rotation, "divided": divided,
        "active": active, "rotated_basis": rotated_basis, "hessian": leading_hessian,
        "eigenvalues": eigenvalues, "eigenvectors": eigenvectors, "normal": normal,
        "report": report,
    }


def linear_matrix(masses, connection):
    count = len(masses)
    answer = np.diag(1 / (48 * masses))
    for i in range(count):
        for j in range(count):
            for k in range(count):
                mi, mj, mk = masses[i], masses[j], masses[k]
                answer[i, j] += connection[i, k] * connection[k, j] * (
                    mi * mj + mk * (mi + mj) - 3 * mk**2
                ) / (6 * (mi + mj) * (mi + mk) * (mj + mk))
    return (answer + answer.T) / 2


def zero_source_constant(mass_block, mu, digits=70):
    """Arbitrary gapped signed6 block, using the existing algebraic kernel."""
    with mp.workdps(digits):
        block = mp.matrix([[mp.mpf(repr(float(x))) for x in row] for row in mass_block])
        signed, rotation = mp.eigsy(block)
        generator = mp.matrix(GENERATOR_LOCAL.tolist())
        connection = mp.mpf(repr(float(mu))) * rotation.T * generator * rotation
        value, _, _ = determinant_data(list(signed), connection)
        return mp.nstr(2 * value, max(30, digits - 10))


def match_auxiliaries(data, digits=70):
    """Solve normal leading stationarity and tangent inverse-mass stationarity."""
    signed, rotation = data["signed"], data["rotation"]
    masses = np.abs(signed)
    if np.min(masses) < 1e-9:
        raise ValueError("Mass-zero boundary: gapped determinant matching is unavailable.")
    if np.count_nonzero(~data["normal"]) != 2:
        raise ValueError("This branch does not have exactly the expected radial/circle kernel.")
    angular = rotation.T @ GENERATOR @ rotation
    denominator = masses[:, None] + masses[None, :]
    commutator = angular * (signed[None, :] - signed[:, None])
    sylvester = commutator / denominator
    angular_coefficient = np.sum(commutator * sylvester) / 4
    mass_trace = np.sum(masses)
    if angular_coefficient <= 0:
        raise ValueError("The branch has no charged angular kinetic coefficient.")
    mu_squared = mass_trace / (8 * angular_coefficient)
    mu = np.sqrt(mu_squared)
    gradient_angular = (
        sylvester @ angular - angular @ sylvester
        - data["divided"] * (sylvester @ sylvester)
    ) / 2
    gradient_cylinder = np.diag(np.sign(signed)) / 8 - mu_squared * gradient_angular
    basis = data["rotated_basis"]
    gradient = np.einsum("aij,ji->a", basis, gradient_cylinder)
    values, vectors, normal = data["eigenvalues"], data["eigenvectors"], data["normal"]
    tangent = vectors[:, ~normal]
    normal_auxiliary = -vectors[:, normal] @ ((vectors[:, normal].T @ gradient) / values[normal])
    linear = linear_matrix(masses, mu * angular)
    ell = np.einsum("ij,aij->a", linear, basis)
    quadratic = np.einsum("aij,bij,ij->ab", basis, basis, 1 / denominator) / 4
    tangent_coordinates = np.linalg.solve(
        2 * tangent.T @ quadratic @ tangent,
        tangent.T @ (ell - 2 * quadratic @ normal_auxiliary),
    )
    auxiliary = normal_auxiliary + tangent @ tangent_coordinates
    shift_eigenbasis = np.einsum("a,aij->ij", auxiliary, basis)
    shift_original = rotation @ shift_eigenbasis @ rotation.T
    linear_term = float(ell @ auxiliary)
    quadratic_term = float(-auxiliary @ quadratic @ auxiliary)
    zero = zero_source_constant(data["mass"][:6, :6], mu, digits)
    with mp.workdps(digits):
        coefficient = mp.mpf(zero) + mp.mpf(repr(linear_term)) + mp.mpf(repr(quadratic_term))
        charge_coefficient = 2 * mp.mpf(repr(float(angular_coefficient * mu))) * coefficient
        coefficient_text = mp.nstr(coefficient, max(30, digits - 10))
        charge_text = mp.nstr(charge_coefficient, max(30, digits - 10))
    return {
        "T_full": float(mass_trace), "G_full": float(angular_coefficient),
        "mu_squared": float(mu_squared), "leading_slope_physical_charge": float(mu),
        "zero_source_B_full": zero, "auxiliary_linear": linear_term,
        "auxiliary_quadratic": quadratic_term, "B_full": coefficient_text,
        "inverse_charge_coefficient_per_N_squared": charge_text,
        "normal_auxiliary_active": normal_auxiliary.tolist(),
        "tangent_auxiliary_coordinates": tangent_coordinates.tolist(),
        "ambient_auxiliary": (data["active"] @ auxiliary).tolist(),
        "scalar_shift_original": shift_original.tolist(),
        "scalar_shift_eigenvalues": np.linalg.eigvalsh(shift_original).tolist(),
        "minimum_auxiliary_quadratic_eigenvalue": float(np.min(np.linalg.eigvalsh(quadratic))),
        "residual": {
            "leading_scale": float(mass_trace / 8 - mu_squared * angular_coefficient),
            "leading_shape": float(np.linalg.norm(data["hessian"] @ auxiliary + gradient)),
            "shape_gradient_tangent": float(np.linalg.norm(tangent.T @ gradient)),
            "tangent_inverse_mass_stationarity": float(np.linalg.norm(tangent.T @ (ell - 2 * quadratic @ auxiliary))),
            "equal_parity_auxiliary_blocks": float(np.linalg.norm(shift_original[:6, :6] - shift_original[6:, 6:])),
        },
        "arithmetic_digits_zero_source": digits,
        "precision_scope": "Gap and auxiliary data are double precision; divided-difference determinant uses higher precision. No interval certification.",
    }


def analyze_chart(parameters, charge=2, initial_h=None, digits=70, bound=300., max_nfev=400):
    """Public entry point for a supplied finite chart; never evaluates beta."""
    h, problem, solve = solve_gap(parameters, charge, initial_h, bound, max_nfev)
    answer = {"point": np.asarray(parameters).tolist(), "critical_charge": charge, "gap": solve}
    if solve["residual_norm"] > 1e-8:
        answer["matching_status"] = "Gap solve failed tolerance; no auxiliary matching attempted."
        return answer
    data = active_data(h, problem)
    answer["branch"] = data["report"]
    try:
        answer["matching"] = match_auxiliaries(data, digits)
        answer["matching_status"] = "Completed local gapped auxiliary matching."
    except ValueError as error:
        answer["matching_status"] = str(error)
    return answer


def rational_chart(parameters, decimal_places=6):
    """Specify rational finite coordinates and an algebraic critical direction."""
    point = np.asarray(parameters, dtype=float).copy()
    finite = [Fraction(float(x)).limit_denominator(10**decimal_places) for x in point[:-1]]
    direction = np.array([np.cos(point[-1]), np.sin(point[-1])])
    rational_direction = [Fraction(float(x)).limit_denominator(10**decimal_places) for x in direction]
    point[:-1] = [float(x) for x in finite]
    point[-1] = np.arctan2(float(rational_direction[1]), float(rational_direction[0]))
    return point, {
        "finite_chart_coordinate_exact": [str(x) for x in finite],
        "critical_direction_before_unit_normalization_exact": [str(x) for x in rational_direction],
        "critical_direction_ratio_exact": str(rational_direction[1] / rational_direction[0]),
        "critical_direction_first_component_sign": int(np.sign(float(rational_direction[0]))),
        "maximum_denominator_per_rounded_coordinate": 10**decimal_places,
        "meaning": "Finite coordinates are rational; the normalized critical direction and full G0 are algebraic. Angle is only a numerical chart representation.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=Path, default=FOLDER / "critical-flip-seed-M30.json")
    parser.add_argument("--choice", choices=("aligned", "simple", "both"), default="aligned")
    parser.add_argument("--rational", action="store_true")
    parser.add_argument("--beta-diagnostic", action="store_true",
                        help="Evaluate full beta residual once at each supplied chart; never solve it.")
    parser.add_argument("--digits", type=int, default=70)
    parser.add_argument("--output", type=Path, default=FOLDER / "critical-flip-moduli-M30.json")
    args = parser.parse_args()
    payload = json.loads(args.seed.read_text())
    native = np.asarray(payload["single_copy_seed"]["construction"]["coordinate"], dtype=float)
    choices = ("aligned", "simple") if args.choice == "both" else (args.choice,)
    records = []
    for choice in choices:
        point, reconstruction = seed_point(payload, choice)
        source = reduced_problem(point, 2)["source"]
        amplitude = source @ native[REAL_INDEX]
        if abs(amplitude) < 1e-10:
            raise ValueError("Seed branch has zero critical amplitude.")
        # A negative amplitude is removed by the physical charged half-turn.
        # The projector/G0 are unchanged by angle -> angle+pi.
        if amplitude < 0:
            point[-1] += np.pi
            amplitude = -amplitude
        start = native[REAL_INDEX] / amplitude
        result = analyze_chart(point, 2, start, args.digits)
        result.update({
            "choice": choice, "native_to_unit_amplitude_scale": float(amplitude),
            "seed_chart_reconstruction_residual": reconstruction,
            "reference_inverse_charge_coefficient": payload[choice + "_flip"]["coefficient"]["inverse_charge_coefficient_per_N_squared"],
        })
        records.append(result)
        print(choice, result["matching_status"], result.get("matching", {}).get("inverse_charge_coefficient_per_N_squared"), flush=True)
        if args.rational:
            rounded, specification = rational_chart(point)
            result = analyze_chart(rounded, 2, np.asarray(result["gap"]["mass_coordinate"]), args.digits)
            result.update({"choice": choice + "_rational", "exact_chart": specification,
                           "point_displacement_norm": float(np.linalg.norm(rounded - point))})
            records.append(result)
            print(choice + "_rational", result["matching_status"],
                  result.get("matching", {}).get("inverse_charge_coefficient_per_N_squared"), flush=True)
    if args.beta_diagnostic:
        for record in records:
            diagnostic = rg.chart_beta(np.asarray(record["point"]), 2, diagnostics=True)
            record["beta_diagnostic"] = rg.serialize(diagnostic)
    output = {
        "scope": "Local TR+C flat-gap and complete-active-source matching at supplied planar couplings. No beta solve, finite-N fixed point, or global charge-minimum claim.",
        "input": str(args.seed), "real_mass_coordinate_label": REAL_LABEL,
        "normalization": "Tr(TI TJ)/2=delta; physicalM12=diag(sum h_a LOCAL_T_a,-sum h_a LOCAL_T_a)/sqrt2; unit real critical source; physical heavy charges1,2,3; N per parity copy.",
        "charge_relation": "Q=2*N*Lambda*G_full*mu; b/N^2=2*G_full*mu*B_full.",
        "records": records,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print("Saved", args.output, flush=True)


if __name__ == "__main__":
    main()
