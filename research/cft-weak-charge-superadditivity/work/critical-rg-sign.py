# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "mpmath>=1.3"]
# ///
"""Projected Newton steps in an exact constant-matching Hubbard family.

Eleven charge-equivariant tree directions annihilate the branch coordinate
on the left and the stationary auxiliary on the right. They preserve the
heavy spectrum and full leading coefficient, while changing the RG flow.
No full-chart RG root solve or random scan is performed.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import null_space

import critical_flip_running as rg
from critical_sign_resonance import basis_data


FOLDER = Path(__file__).parent


def build():
    seed = json.loads((FOLDER / "critical-sign-resonance.json").read_text())
    flip_data = json.loads((FOLDER / "critical-flip.json").read_text())
    source = seed["construction"]
    tree = np.asarray(source["tree_K_hat"], dtype=float)
    y = np.asarray(source["coordinate"], dtype=float)
    auxiliary = np.asarray(source["auxiliary"], dtype=float)
    labels = source["basis_label"]
    basis = np.asarray([basis_data()[label][1].tolist() for label in labels], dtype=float)
    mass = np.einsum("a,aij->ij", y, basis)
    signed, rotation = np.linalg.eigh(mass)
    masses = np.abs(signed)
    difference = signed[:, None] - signed[None, :]
    eta = np.zeros((6, 6))
    np.divide(masses[:, None] - masses[None, :], difference, out=eta,
              where=np.abs(difference) > 1e-12)
    np.fill_diagonal(eta, np.sign(signed))
    rotated = np.einsum("ji,ajk,kl->ail", rotation, basis, rotation)
    loop = np.einsum("aij,bij,ij->ab", rotated, rotated, eta) / 2
    flip = np.asarray(flip_data["flip"]["C_hat_rows"], dtype=float)
    constraint_basis = null_space(flip)
    start, _ = rg.repaired_seed(2)
    directions, names = [], []
    for charge in (0, 1, 3, 4, 5):
        suffix = "" if charge == 0 else "R"
        indices = [labels.index(label + suffix) for label in rg.GROUP[charge]]
        dimension = len(indices)
        if charge in (0, 4):
            left = null_space(y[indices][None, :])
            right = null_space(auxiliary[indices][None, :])
        else:
            left = right = np.eye(dimension)
        for i in range(left.shape[1]):
            for j in range(right.shape[1]):
                local = np.outer(left[:, i], right[:, j])
                full = np.zeros((21, 21))
                for phase in ([""] if charge == 0 else ["R", "I"]):
                    phase_indices = [labels.index(label + phase) for label in rg.GROUP[charge]]
                    full[np.ix_(phase_indices, phase_indices)] = local
                directions.append(full)
                names.append(f"q{charge}_{i}{j}")
    directions = np.asarray(directions)
    assert len(directions) == 11
    weights = np.r_[np.full(9, np.sqrt(2)), np.full(14, 2.)]

    def chart(knobs):
        local_tree = tree.astype(np.result_type(knobs, float)) + np.einsum("a,aij->ij", knobs, directions)
        answer = []
        cursor = 0
        for charge, families in rg.GROUP.items():
            count = len(families)
            if charge == 2:
                answer.extend(start[cursor:cursor + count])
                cursor += count
            else:
                suffix = "" if charge == 0 else "R"
                indices = [labels.index(label + suffix) for label in families]
                block = -np.pi * np.linalg.inv(local_tree[np.ix_(indices, indices)]).T
                answer.extend(block.ravel())
                cursor += count**2
        return np.r_[answer, start[-1]], local_tree

    def residual(knobs):
        point, _ = chart(knobs)
        return weights * rg.chart_beta(point, 2)

    def diagnostics(knobs):
        point, local_tree = chart(knobs)
        flat = (local_tree - loop) @ constraint_basis
        gap = np.linalg.svd(flat, compute_uv=False)[-1]
        tree_gap = np.linalg.svd(local_tree @ constraint_basis, compute_uv=False)[-1]
        return {
            "point": point.tolist(),
            "Khat_even_odd_extension": local_tree.tolist(),
            "normal_gap": float(gap),
            "tree_normal_gap": float(tree_gap),
            "gap_preservation_residual": float(np.linalg.norm((local_tree - tree).T @ y)),
            "auxiliary_preservation_residual": float(np.linalg.norm((local_tree - tree) @ auxiliary)),
            **rg.serialize(rg.chart_beta(point, 2, diagnostics=True)),
        }

    return seed, tree, y, auxiliary, directions, names, residual, diagnostics


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steps", type=int, default=5)
    parser.add_argument("--radius", type=float, default=.5)
    args = parser.parse_args()
    seed, tree, y, auxiliary, directions, names, residual, diagnostics = build()
    knobs = np.zeros(11)
    initial = diagnostics(knobs)
    history = []
    radius = args.radius
    initial_gap = initial["normal_gap"]
    for iteration in range(args.steps):
        value = residual(knobs)
        jacobian = np.column_stack([
            np.imag(residual(knobs.astype(complex) + 1e-20j * np.eye(11)[i])) / 1e-20
            for i in range(11)
        ])
        step = np.linalg.lstsq(jacobian, -value, rcond=1e-12)[0]
        untruncated_norm = np.linalg.norm(step)
        if untruncated_norm > radius:
            step *= radius / untruncated_norm
        accepted = None
        for half in range(8):
            trial = knobs + step * 2.**(-half)
            try:
                check = diagnostics(trial)
            except np.linalg.LinAlgError:
                continue
            if (check["normal_gap"] > initial_gap / 100 and
                    check["tree_normal_gap"] > 1e-6 and
                    check["full_residual"] < np.linalg.norm(value)):
                accepted = trial, check, half
                break
        record = {
            "iteration": iteration,
            "initial_residual": float(np.linalg.norm(value)),
            "jacobian_singular_values": np.linalg.svd(jacobian, compute_uv=False).tolist(),
            "linear_least_squares_floor": float(np.linalg.norm(value + jacobian @ np.linalg.lstsq(jacobian, -value, rcond=1e-12)[0])),
            "untruncated_step_norm": float(untruncated_norm),
            "trust_radius": float(radius),
            "accepted": accepted is not None,
        }
        if accepted is None:
            history.append(record)
            break
        knobs, check, half = accepted
        record.update({
            "step_halvings": half,
            "accepted_knobs": knobs.tolist(),
            "accepted_residual": check["full_residual"],
            "accepted_normal_gap": check["normal_gap"],
        })
        history.append(record)
        print(json.dumps(record), flush=True)
        radius = min(2 * radius, 4.)
    final = diagnostics(knobs)
    payload = {
        "scope": "Deterministic projected Newton adjustment within an exact constant-H,F,B matching family; no RG root claimed.",
        "knob_label": names,
        "tree_direction": directions.tolist(),
        "initial": initial,
        "history": history,
        "final_knob": knobs.tolist(),
        "final": final,
        "matching": {
            "source_seed": "critical-sign-resonance.json",
            "source_flip": "critical-flip.json",
            "B_full_preserved": str(2 * float(seed["B_constructed_saddle"])),
            "reason": "deltaS^T y=0 and deltaS F=0; fixed critical q2 block and positive normal rank.",
        },
    }
    destination = FOLDER / "critical-rg-sign.json"
    destination.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({"saved": str(destination), "initial_residual": initial["full_residual"],
                      "final_residual": final["full_residual"], "normal_gap": final["normal_gap"],
                      "finite_rank": final["finite_rank"]}, indent=2))


if __name__ == "__main__":
    main()
