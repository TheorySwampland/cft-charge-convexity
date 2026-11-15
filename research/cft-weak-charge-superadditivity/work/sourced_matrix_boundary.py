# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Boundary asymptotic of the source-matched matrix family.

Set d=epsilon, a=alpha*epsilon^2, b=-1, c=1 and
kappa=1+s*epsilon, with fixed real s and 0<alpha<4. The four signed
masses consist of epsilon*p, -epsilon*q, epsilon^2*(alpha+1/2), -2
at leading order, where p*q=1 and p+q=sqrt(s^2+4).

The critical scale limit is taken first: Lambda*epsilon^2 >> 1.
The result is for the doubled heavy determinant, not a finite-N CFT.

The isolated ultralight mass supplies the entire epsilon^-2 term.
At q of its order, the scalar logarithm contributes
    -(F_A-9/4)^2/(8*m_light).
The scalar second Euler-Maclaurin endpoint contributes
    (F_A-9/4)/(48*m_light).
The combined scalar/fermion fourth endpoints contribute
    -1/(128*m_light).
All other log-determinant terms involve intermediate masses of order
epsilon and are O(epsilon^-1) or smaller after radial integration.
The fermion second endpoint also has no inverse-ultralight-mass term.
"""

import sympy as sp


def main():
    s = sp.symbols("s", real=True)
    alpha = sp.symbols("alpha", positive=True)
    source = sp.symbols("F_A", real=True)
    length = sp.sqrt(s**2 + 4)
    p = (length - s) / 2
    q = (length + s) / 2
    assert sp.simplify(p * q - 1) == 0

    # Eigenprojector weights in the plus block are (q,p)/L on Psi
    # and (p,q)/L on Chi. The frame charges are 3/2 and 1/2.
    g1_light = sp.Rational(9, 8) * (p * q / length + q * p / length)
    g1_heavy = (s + (p**2 - 3 * q**2) / length) / 8
    g1 = sp.simplify(g1_light + g1_heavy)
    g1_closed = (16 - s**2) / (8 * length) - s / 8
    assert sp.simplify(g1 - g1_closed) == 0

    t1 = s + length
    mu1 = sp.simplify(t1 / 2 - 4 * g1)
    assert sp.simplify(mu1 - (s + (s**2 - 6) / length)) == 0
    t_prime = sp.diff(t1, s)
    g_prime = sp.diff(g1, s)
    f0 = sp.simplify((2 * g_prime - t_prime / 4) / (2 - t_prime))
    f0_closed = -(1 + s * (s**2 + 14) / length**3) / (2 * (1 - s / length))
    assert sp.simplify(f0 - f0_closed) == 0

    delta = source - sp.Rational(9, 4)
    doubled_coefficient = -delta**2 / 4 + delta / 24 - sp.Rational(1, 64)
    negative_square = -(source - sp.Rational(7, 3)) ** 2 / 4 - sp.Rational(1, 72)
    assert sp.expand(doubled_coefficient - negative_square) == 0
    boundary_coefficient = negative_square.subs(source, f0_closed) / (alpha + sp.Rational(1, 2))
    at_s_zero = sp.simplify(boundary_coefficient.subs(s, 0))
    assert sp.simplify(at_s_zero + sp.Rational(97, 48) / (alpha + sp.Rational(1, 2))) == 0

    print("L =", length)
    print("T = 2 + epsilon *", t1, "+ O(epsilon^2)")
    print("G = 1/4 + epsilon *", g1_closed, "+ O(epsilon^2)")
    print("mu^2 = 1 + epsilon *", mu1, "+ O(epsilon^2)")
    print("F_A =", f0_closed, "+ O(epsilon)")
    print("m_light = (alpha+1/2)*epsilon^2 + O(epsilon^3)")
    print("Coefficient of 1/m_light in doubled B =", negative_square)
    print("Coefficient of epsilon^-2 in doubled B =", boundary_coefficient)
    print("At s=0 this coefficient is", at_s_zero)
    print("Strictly negative for every fixed real s and alpha>0.")


if __name__ == "__main__":
    main()
