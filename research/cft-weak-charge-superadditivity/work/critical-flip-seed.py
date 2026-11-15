# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""A directed hierarchy evaluation, preserving the established M=1000 files.

Existing inverse-design and flip functions run with their output roots
redirected into this unit's tmp directory. Selected complete seeds are
exported under distinct names only when --export is supplied.
"""

import argparse
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import sys

from mpmath import mp

import critical_sign_resonance as inverse


def call_main(module, arguments, folder):
    original_file, original_argv = module.__file__, sys.argv
    try:
        module.__file__ = str(folder / Path(original_file).name)
        sys.argv = [module.__file__, *arguments]
        with contextlib.redirect_stdout(io.StringIO()):
            module.main()
    finally:
        module.__file__, sys.argv = original_file, original_argv


def metrics(seed, flip):
    tree = mp.matrix(seed["construction"]["tree_K_hat"])
    eigenvalues = mp.eigsy(tree, eigvals_only=True)
    return {
        "M": seed["parameter"]["M"],
        "B_single": seed["B_constructed_saddle"],
        "B_flip": flip["coefficient"]["B_total"],
        "b_per_N_squared": flip["coefficient"]["inverse_charge_coefficient_per_N_squared"],
        "flip_row": flip["flip"]["unit_multiplicity_row"],
        "flip_kernel_dimension": flip["physical40_hessian"]["kernel_dimension"],
        "flip_normal_gap": flip["physical40_hessian"]["minimum_nonzero_absolute_eigenvalue"],
        "seed_normal_gap": seed["construction"]["minimum_absolute_nonzero_hessian_eigenvalue"],
        "Khat_operator_norm": mp.nstr(max(abs(value) for value in eigenvalues), 30),
        "Khat_inverse_operator_norm": mp.nstr(1 / min(abs(value) for value in eigenvalues), 30),
        "Khat_condition_number": mp.nstr(max(abs(value) for value in eigenvalues) /
                                       min(abs(value) for value in eigenvalues), 30),
        "Khat_frobenius_norm": mp.nstr(mp.norm(tree), 30),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--M", required=True)
    parser.add_argument("--export", action="store_true")
    parser.add_argument("--reuse", action="store_true",
                        help="Use the existing tmp records without rerunning matching.")
    args = parser.parse_args()
    work = Path(__file__).resolve().parent
    tag = args.M.replace(".", "p").replace("-", "m")
    scratch = work.parent / "tmp" / "critical-flip-seed" / ("M-" + tag)
    scratch.mkdir(parents=True, exist_ok=True)
    spec = importlib.util.spec_from_file_location("critical_flip", work / "critical-flip.py")
    flip_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(flip_module)
    if not args.reuse:
        call_main(inverse, ["--M", args.M, "--construct", "--digits", "65"], scratch)
        call_main(flip_module, [], scratch)
        call_main(flip_module, ["--flip-mode", "self1"], scratch)
    else:
        mp.dps = 65
    seed = json.loads((scratch / "critical-sign-resonance.json").read_text())
    aligned = json.loads((scratch / "critical-flip.json").read_text())
    simple = json.loads((scratch / "critical-flip-self1.json").read_text())
    result = {
        "scope": "One-dimensional directed hierarchy comparison, no RG search.",
        "aligned": metrics(seed, aligned),
        "simple": metrics(seed, simple),
        "scratch": str(scratch),
    }
    if args.export:
        baseline_seed = json.loads((work / "critical-sign-resonance.json").read_text())
        baseline_flip = json.loads((work / "critical-flip.json").read_text())
        result["baseline_M1000"] = metrics(baseline_seed, baseline_flip)
        destination = work / ("critical-flip-seed-M" + tag + ".json")
        full = {
            "scope": "Protected positive planar matching seed, not an RG fixed point.",
            "single_copy_seed": seed,
            "aligned_flip": aligned,
            "simple_flip": simple,
            "metric": result,
        }
        destination.write_text(json.dumps(full, indent=2) + "\n")
        result["export"] = str(destination)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
