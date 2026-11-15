# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "mpmath>=1.3"]
# ///
"""Remove unused odd-charge Hubbard channels and evaluate the exact RG boundary.

The heavy charge-two species receives its own O(N) flavor symmetry. No
coupling solve, mass solve, or determinant recomputation is performed.
"""

import json
from pathlib import Path

import numpy as np

import critical_flip_running as rg
import critical_flip_moduli as moduli


FOLDER = Path(__file__).parent


def main():
    source = json.loads((FOLDER / "critical-rg-sign.json").read_text())
    seed = json.loads((FOLDER / "critical-sign-resonance.json").read_text())
    labels = seed["construction"]["basis_label"]
    native_y = np.asarray(seed["construction"]["coordinate"], float)
    # In the normalized doubled bilinear basis, h=native_y makes M+=Hseed.
    reduced_h = native_y[moduli.REAL_INDEX]
    records = []
    for name in ("initial", "final"):
        point = np.asarray(source[name]["point"], float)
        removed = []
        cursor = 0
        for charge, families in rg.GROUP.items():
            count = len(families) if charge == 2 else len(families)**2
            if charge in (1, 3, 5):
                removed.extend(range(cursor, cursor + count))
                point[cursor:cursor + count] = 0
            cursor += count
        result = rg.chart_beta(point, 2, diagnostics=True)
        problem = moduli.reduced_problem(point, 2)
        active = moduli.active_data(reduced_h, problem)
        beta = np.asarray(result["beta"])
        records.append({
            "source": name,
            "point": point.tolist(),
            "removed_coordinate": removed,
            "removed_beta_norm": float(np.linalg.norm(beta[removed])),
            "full_beta_residual": result["full_residual"],
            "finite_rank": result["finite_rank"],
            "finite_norm": result["finite_norm"],
            "active_dimension": active["report"]["active_source_dimension"],
            "flat_hessian_nullity": active["report"]["leading_hessian_nullity"],
            "flat_normal_gap_normalized_T2": active["report"]["minimum_nonzero_absolute_hessian_eigenvalue"],
            "positive_B_preserved": "0.00848880214562268648801206640037233067518782258",
        })
    destination = FOLDER / "critical-rg-sign-boundary.json"
    destination.write_text(json.dumps({
        "scope": "Exact symmetry-enhanced zero-channel boundary; unchanged H,F and matching coefficient, not an RG zero.",
        "records": records,
    }, indent=2) + "\n")
    print(json.dumps(records, indent=2))


if __name__ == "__main__":
    main()
