# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Exact nonprincipal SU(3), six-flavor Higgs-quotient example."""

import sympy as s


def main():
    q = s.zeros(3, 6)
    qt = s.zeros(6, 3)
    q[0, 0] = 1 / s.sqrt(2)
    qt[1, 0] = 1 / s.sqrt(2)
    weights = s.diag(1, -1, 0, 0, 0, 0)
    real_moment = q * q.conjugate().T - qt.conjugate().T * qt
    complex_moment = q * qt
    assert real_moment == s.zeros(3)
    assert complex_moment == s.zeros(3)
    norm = s.trace(q.conjugate().T * q) + s.trace(qt.conjugate().T * qt)
    assert norm == 1

    flavor_q = s.I * q * weights
    flavor_qt = -s.I * weights * qt
    assert flavor_q == s.I * q
    assert flavor_qt == s.I * qt

    a, b, x, y, u, v, z, w = variables = s.symbols("a b x y u v z w", real=True)
    hermitian = s.Matrix([
        [a, x + s.I * y, u + s.I * v],
        [x - s.I * y, b, z + s.I * w],
        [u - s.I * v, z - s.I * w, -a - b],
    ])
    generator = s.I * hermitian
    gauge_q = generator * q
    gauge_qt = -qt * generator
    inner = s.re(s.trace(flavor_q.conjugate().T * gauge_q)
                 + s.trace(flavor_qt.conjugate().T * gauge_qt))
    assert s.simplify(inner) == 0
    entries = list(gauge_q) + list(gauge_qt)
    equations = [part for value in entries for part in (s.re(value), s.im(value))]
    stabilizer_system, _ = s.linear_eq_to_matrix(equations, variables)
    stabilizer_dimension = len(variables) - stabilizer_system.rank()
    assert stabilizer_dimension == 3

    meson = qt * q
    flavor_meson = flavor_qt * q + qt * flavor_q
    assert meson[1, 0] == s.Rational(1, 2)
    assert flavor_meson[1, 0] == 2 * s.I * meson[1, 0]

    qt_charge_one = s.zeros(6, 3)
    qt_charge_one[2, 0] = 1 / s.sqrt(2)
    assert q * qt_charge_one == s.zeros(3)
    assert q * q.conjugate().T - qt_charge_one.conjugate().T * qt_charge_one == s.zeros(3)
    charge_one_meson = qt_charge_one * q
    charge_one_variation = -s.I * weights * charge_one_meson + charge_one_meson * s.I * weights
    assert charge_one_meson[2, 0] == s.Rational(1, 2)
    assert charge_one_variation[2, 0] == s.I * charge_one_meson[2, 0]

    print("Gauge moment maps: zero; ambient radius squared:", norm)
    print("Flavor vector: horizontal and equal to I_3 E; h = 1")
    print("Gauge stabilizer dimension:", stabilizer_dimension)
    print("Nonzero degree-two meson charge: 2")
    print("Separate nonzero charge-one meson confirms faithful charge unit")


if __name__ == "__main__":
    main()
