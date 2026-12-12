"""Finite checks of the mixed SU(2) doublet and the four fermion towers.

The character calculation counts each colour, oscillator and antiparticle.
No statistical signs are inserted in the trace. The label calculation uses
only the reduced formula. Energies and charges are doubled in the character.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import accumulate, product
from math import comb, lcm

CUTOFF = 24  # twice the largest energy kept


def oscillator_multiplet(series, energy, charge, weight, multiplicity, fermion):
    """Multiply by (1 +/- t^energy z^charge y^weight)^(+/- multiplicity)."""
    out = defaultdict(int)
    limit = CUTOFF // energy
    if fermion:
        limit = min(limit, multiplicity)
    coeff = [
        comb(multiplicity, n) if fermion else comb(multiplicity + n - 1, n)
        for n in range(limit + 1)
    ]
    for (d, q, w), count in series.items():
        for n in range(min(limit, (CUTOFF - d) // energy) + 1):
            out[d + n * energy, q + n * charge, w + n * weight] += count * coeff[n]
    return out


def from_character():
    # At derivative order ell there are 2 ell + 1 traceless scalar modes,
    # or 2(ell + 1) spinor modes after the Dirac equation, per flavour.
    series = {(0, 0, 0): 1}
    for energy in range(1, CUTOFF + 1):
        fermion = energy % 2 == 0
        for sign, weight in product((-1, 1), repeat=2):
            series = oscillator_multiplet(
                series, energy, sign * (3 if fermion else 1), weight, energy, fermion
            )
    minima, multiplicities = {}, {}
    for d in range(CUTOFF + 1):
        for q in range(-2 * CUTOFF, 2 * CUTOFF + 1):
            # Each nontrivial even SU(2) highest weight contributes equally
            # at weights 0 and 2. Odd highest weights contribute at neither.
            count = series.get((d, 2 * q, 0), 0) - series.get((d, 2 * q, 2), 0)
            assert count >= 0
            if count and q not in minima:
                minima[q], multiplicities[q] = d, count
    for q, energy in minima.items():
        assert minima[-q] == energy and multiplicities[-q] == multiplicities[q]
    return {q: d for q, d in minima.items() if q >= 0}, multiplicities


def from_labels():
    # Independent minimization over a, y, x, h. Every term of the energy
    # is nonnegative, and e_j >= 1 bounds the number of fermions.
    modes = [2 * n for n in range(1, CUTOFF + 1) for _ in range(2 * n)]
    prefix = list(accumulate(modes, initial=0))
    minima = {}
    for a in range(CUTOFF // 4 + 1):
        for h in range(CUTOFF // 4 + 1):
            for total in range(CUTOFF // 3 + 1):
                cost = 4 * a + total + prefix[h + total] + prefix[h]
                if cost > CUTOFF:
                    break
                for x in range(total + 1):
                    y = total - x
                    q = a + y + 2 * x + 3 * h
                    minima[q] = min(minima.get(q, cost), cost)
    return minima


def four_towers():
    """Min-plus convolution on signed net counts with an exact energy cutoff."""
    charges = (2, 12, 15, 20)
    capacities = (1, 4, 2, 2)
    limit = sum(a * c for a, c in zip(charges, capacities))
    best = {0: 0}
    for a, cap in zip(charges, capacities):
        choices = {0: 0}
        d = 0
        for n in range(1, limit // a + 1):
            d += a + max(0, n - cap)
            if d > limit:
                break
            choices[a * n] = choices[-a * n] = d
        current = {}
        for q, u in best.items():
            for b, v in choices.items():
                if u + v <= limit:
                    current[q + b] = min(current.get(q + b, limit + 1), u + v)
        best = current
    unit = lcm(*charges)
    assert unit == 60 and limit == 120
    assert (best[unit], best[2 * unit]) == (61, 120)
    assert best[2 * unit] < 2 * best[unit]
    print(f"Four towers: f({unit}) = {best[unit]}, f({2 * unit}) = {best[2 * unit]}.")


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    minima, counts = from_character()
    assert minima == from_labels()
    assert [minima[q] for q in (0, 1, 2, 3, 4, 6)] == [0, 3, 3, 4, 6, 8]
    assert [counts[q] for q in (1, 2, 4, 6)] == [2, 2, 1, 1]
    assert minima[2] < 2 * minima[1] and minima[6] < minima[2] + minima[4]
    checks = 0
    for q in sorted(minima):
        if q % 3 == 0:
            for p in range(3, q, 3):
                assert minima[q] >= minima[p] + minima[q - p]
                checks += 1
    print("q   f(q)   ground multiplicity")
    for q, d in sorted(minima.items()):
        print(f"{q:2d}  {str(Fraction(d, 2)):>4}   {counts[q]}")
    print(f"Matched all minima through energy {CUTOFF // 2} and checked {checks} ordered pairs.")
    four_towers()


if __name__ == "__main__":
    main()
