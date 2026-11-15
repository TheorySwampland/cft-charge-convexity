# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "mpmath>=1.3"]
# ///
"""Symmetry-complete 42-channel RG for a doubled six-vector charged flip.

The orthonormal critical chart has22 finite couplings and one real angle
for a flip in a multiplicity-two charged sector. Hatted betas are pi²N beta.
No spectral or gap conclusion follows from a zero of this module alone.
"""

import argparse
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import least_squares

from critical_sign_resonance import basis_data


FOLDER = Path(__file__).parent
SEED = json.loads((FOLDER / "critical-sign-resonance.json").read_text())
LABEL = SEED["construction"]["basis_label"]
SOURCE_BASIS = basis_data()
LOCAL_T = np.array([np.array(SOURCE_BASIS[label][1].tolist(), dtype=float) * np.sqrt(2) for label in LABEL])
T = np.zeros((42, 12, 12))
T[:21, :6, :6] = LOCAL_T
T[21:, 6:, 6:] = LOCAL_T
STRUCTURE = np.einsum("aij,bjk,cki->abc", T, T, T, optimize=True) / 2
IDENTITY = np.eye(42)
GROUP = {
    0: ["n1", "n2", "n3"],
    1: ["diff12", "diff23"],
    2: ["self1", "diff13"],
    3: ["sum12"],
    4: ["self2", "sum13"],
    5: ["sum23"],
    6: ["self3"],
}
EMBEDDING = {}
for charge, names in GROUP.items():
    sectors = []
    for suffix in ([""] if charge == 0 else ["R", "I"]):
        odd = np.zeros((42, len(names)))
        even = np.zeros_like(odd)
        for column, name in enumerate(names):
            index = LABEL.index(name + suffix)
            odd[index, column] = even[index, column] = 1 / np.sqrt(2)
            odd[index + 21, column] = -1 / np.sqrt(2)
            even[index + 21, column] = 1 / np.sqrt(2)
        sectors.append((odd, even))
    EMBEDDING[charge] = sectors


def pair(left, right):
    return np.einsum("iab,jba->ij", STRUCTURE @ left, STRUCTURE @ right, optimize=False)


def chain(matrix):
    squared = matrix @ matrix
    inverse = np.linalg.inv(squared + 16 * IDENTITY)
    return 32 * matrix @ inverse, 8 * squared @ inverse


def critical_frame(angle, charge):
    if len(GROUP[charge]) != 2:
        raise ValueError("The angle chart requires a multiplicity-two charged sector.")
    direction = np.array([np.cos(angle), np.sin(angle)])
    tangent = np.array([-np.sin(angle), np.cos(angle)])
    projector = np.zeros((42, 42), dtype=np.result_type(angle, float))
    derivative = np.zeros_like(projector)
    for odd, _ in EMBEDDING[charge]:
        u, t = odd @ direction, odd @ tangent
        projector += np.outer(u, u)
        derivative += np.outer(t, u) + np.outer(u, t)
    return projector, derivative, direction, tangent


def chart_matrix(parameters, charge):
    parameters = np.asarray(parameters)
    angle = parameters[-1]
    projector, derivative, direction, tangent = critical_frame(angle, charge)
    matrix = np.zeros((42, 42), dtype=np.result_type(parameters.dtype, float))
    cursor = 0
    for sector, names in GROUP.items():
        size = len(names)
        if sector == charge:
            block = np.outer(tangent, parameters[cursor:cursor + size])
            cursor += size
        else:
            block = parameters[cursor:cursor + size**2].reshape(size, size)
            cursor += size**2
        for odd, even in EMBEDDING[sector]:
            value = odd @ block @ even.T
            matrix += value + value.T
    assert cursor == 22
    return matrix, projector, derivative


def extract_chart(matrix, angle, charge):
    tangent = critical_frame(angle, charge)[3]
    output = []
    for sector in GROUP:
        odd, even = EMBEDDING[sector][0]
        block = odd.T @ matrix @ even
        output.extend((tangent @ block).ravel() if sector == charge else block.ravel())
    return np.asarray(output)


def critical_flow(matrix, projector):
    complement = IDENTITY - projector
    even, odd = chain(matrix)
    odd = odd + 8 * projector
    leg = pair(odd, IDENTITY)
    mixed = pair(even, odd)
    difference = pair(even, even) - pair(odd, odd)
    kernel = leg + difference / 8
    finite = complement @ (
        kernel @ matrix + matrix @ kernel + mixed - matrix @ mixed @ matrix / 16
    ) @ complement
    rotation = complement @ (kernel - matrix @ mixed / 16) @ projector
    inverse_mass = projector @ mixed @ projector / 16
    return finite, rotation + rotation.T, inverse_mass


def chart_beta(parameters, charge, diagnostics=False):
    matrix, projector, derivative = chart_matrix(parameters, charge)
    finite, projector_beta, inverse_mass = critical_flow(matrix, projector)
    angle_beta = np.sum(derivative * projector_beta) / 4
    local = extract_chart(finite, parameters[-1], charge)
    output = np.append(local, angle_beta)
    if not diagnostics:
        return output
    represented = chart_matrix(np.append(local, parameters[-1]), charge)[0]
    return {
        "beta": output,
        "full_residual": float(np.sqrt(np.linalg.norm(finite)**2 + np.linalg.norm(projector_beta)**2 + np.linalg.norm(inverse_mass)**2)),
        "finite_invariant_residual": float(np.linalg.norm(finite - represented)),
        "projector_tangent_residual": float(np.linalg.norm(projector_beta - angle_beta * derivative)),
        "inverse_mass_residual": float(np.linalg.norm(inverse_mass)),
        "finite_rank": int(np.linalg.matrix_rank(matrix, tol=1e-8)),
        "finite_norm": float(np.linalg.norm(matrix)),
    }


def repaired_seed(charge):
    construction = SEED["construction"]
    native = np.array(construction["tree_K_hat"], dtype=float)
    native_inverse = np.linalg.inv(native)
    indices = [LABEL.index(name + "R") for name in GROUP[charge]]
    auxiliary = np.array(construction["auxiliary"], dtype=float)[indices]
    flip = np.array([-auxiliary[1], auxiliary[0]])
    flip /= np.linalg.norm(flip)
    direction = native_inverse[np.ix_(indices, indices)] @ flip
    direction /= np.linalg.norm(direction)
    angle = np.arctan2(direction[1], direction[0])
    projector = critical_frame(angle, charge)[0]
    finite_bare = np.zeros((42, 42))
    finite_bare[:21, :21] = -np.pi * native_inverse
    finite_bare[21:, 21:] = np.pi * native_inverse
    complement = IDENTITY - projector
    matrix = complement @ finite_bare @ complement
    parameters = np.append(extract_chart(matrix, angle, charge), angle)
    return parameters, {
        "charge": charge, "flip_row": flip.tolist(), "critical_direction": direction.tolist(),
        "flip_seed_auxiliary_overlap": float(flip @ auxiliary),
        "chart_reconstruction_residual": float(np.linalg.norm(chart_matrix(parameters, charge)[0] - matrix)),
    }


def serialize(record):
    return {key: value.tolist() if isinstance(value, np.ndarray) else value for key, value in record.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solve", action="store_true")
    parser.add_argument("--max-nfev", type=int, default=160)
    parser.add_argument("--nearby", action="store_true")
    args = parser.parse_args()
    records = []
    for charge in (2, 4):
        seed, metadata = repaired_seed(charge)
        started = time.monotonic()
        initial = chart_beta(seed, charge, diagnostics=True)
        print("Seed charge", charge, "full residual", initial["full_residual"], "seconds", time.monotonic() - started, flush=True)
        record = {"seed": seed.tolist(), "metadata": metadata, "initial": serialize(initial), "trials": []}
        if args.solve:
            starts = [seed]
            if args.nearby:
                for factor, displacement in ((.9, -.025), (1.1, .025)):
                    point = seed.copy()
                    point[:22] *= factor
                    point[-1] += displacement
                    starts.append(point)
            bound = max(300., 2 * np.max(np.abs(seed[:22])))
            lower, upper = np.r_[-np.full(22, bound), seed[-1] - np.pi / 2], np.r_[np.full(22, bound), seed[-1] + np.pi / 2]
            for index, point in enumerate(starts):
                started = time.monotonic()
                fit = least_squares(lambda x: chart_beta(x, charge), point, jac="cs", bounds=(lower, upper),
                                    max_nfev=args.max_nfev, xtol=1e-10, ftol=1e-10, gtol=1e-10, x_scale="jac")
                result = chart_beta(fit.x, charge, diagnostics=True)
                item = {"start_index": index, "start": point.tolist(), "point": fit.x.tolist(),
                        "nfev": fit.nfev, "status": fit.status, "message": fit.message,
                        "seconds": time.monotonic() - started, **serialize(result)}
                record["trials"].append(item)
                print("Charge", charge, "trial", index, "full residual", result["full_residual"],
                      "nfev", fit.nfev, "seconds", item["seconds"], flush=True)
        records.append(record)
    payload = {"scope": "Symmetry-complete leading-1/N critical RG seeded by the repaired planar positive examples; bounded search only.", "records": records}
    destination = FOLDER / "critical-flip-running.json"
    destination.write_text(json.dumps(payload, indent=2) + "\n")
    print("Saved", destination, flush=True)


if __name__ == "__main__":
    main()
