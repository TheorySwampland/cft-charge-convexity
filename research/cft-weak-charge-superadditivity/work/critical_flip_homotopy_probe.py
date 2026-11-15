# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14", "mpmath>=1.3"]
# ///
"""One corrected local probe of the saved homotopy, before the mass crossing."""

import argparse
import json
from pathlib import Path

import numpy as np

import critical_flip_running as rg
from critical_flip_continuation import jacobian


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fraction", type=float, choices=(.25, .5), default=.25)
    args = parser.parse_args()
    folder = Path(__file__).parent
    saved = json.loads((folder / "critical-flip-homotopy.json").read_text())
    seed = np.asarray(saved["seed"])
    scale = np.asarray(saved["coordinate_scale"])
    weight = np.asarray(saved["residual_weights"])
    forcing = np.asarray(saved["seed_beta"])
    tangent = np.asarray(saved["records"][0]["tangent"])
    origin = np.r_[np.zeros(23), 1.]
    predicted_crossing = .0103623627254
    requested = predicted_crossing * args.fraction
    predictor = origin + requested * tangent
    state = predictor.copy()
    normalization = np.linalg.norm(weight * forcing)
    for iteration in range(10):
        point = seed + scale * state[:-1]
        h = weight * (rg.chart_beta(point, 2) - state[-1] * forcing)
        plane = tangent @ (state - predictor)
        if np.linalg.norm(h) < 1e-8 and abs(plane) < 1e-11:
            break
        extended = np.column_stack((weight[:, None] * jacobian(point, 2) * scale,
                                    -weight * forcing)) / normalization
        correction = np.linalg.solve(np.vstack((extended, tangent)), -np.r_[h / normalization, plane])
        state += correction
    else:
        raise RuntimeError("The bounded local probe corrector did not converge.")
    result = {
        "scope": "One corrected local homotopy probe at a specified fraction of the independently predicted first heavy-mass zero; main continuation was not restarted.",
        "source": "critical-flip-homotopy.json sequence0",
        "phase_predictor_zero_arclength": predicted_crossing,
        "fraction_of_predicted_crossing": args.fraction,
        "requested_tangent_plane_offset": requested,
        "actual_scaled_displacement": float(np.linalg.norm(state - origin)),
        "s": float(state[-1]), "point": point.tolist(),
        "homotopy_full_residual": float(np.linalg.norm(h)),
        "plane_residual": float(abs(plane)), "corrector_iterations": iteration,
        **rg.serialize(rg.chart_beta(point, 2, diagnostics=True)),
    }
    name = "critical-flip-homotopy-probe.json" if args.fraction == .25 else "critical-flip-homotopy-probe-half.json"
    destination = folder / name
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print("Probe", "s", result["s"], "offset", requested, "homotopy residual", result["homotopy_full_residual"])
    print("Saved", destination)


if __name__ == "__main__":
    main()
