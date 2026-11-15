# Aligned maximum on an abelian hyperkähler quotient

Status: an exact geometric result for finite-dimensional flat abelian hyperkähler quotients at zero moment-map level, with a conditional protected-ring application. A flavor-circle norm always has at least one globally maximizing orbit aligned with an \(SU(2)\) Reeb direction. Not every maximizing point need be aligned. No general theorem for nonabelian quotients or arbitrary hyperkähler cones is asserted, and the result does not identify the complete CFT charge minimum.

## Quotient convention

Start with \(\mathbb H^n\simeq T^*\mathbb C^n\), with complex coordinates \((z_i,w_i)\), flat norm \(\rho^2=\sum_i(|z_i|^2+|w_i|^2)\), and gauge torus \(T^r\) acting with integer charge columns \(a_i\in\mathbb Z^r\):

\[
(z_i,w_i)\longmapsto
(e^{ia_i\cdot\alpha}z_i,e^{-ia_i\cdot\alpha}w_i).
\]

The real and complex gauge moment maps are

\[
\mu_{\mathbb R}=\frac12\sum_i a_i(|z_i|^2-|w_i|^2),
\qquad
\mu_{\mathbb C}=\sum_i a_i z_iw_i.
\]

Take their zero level and divide by the torus. The quotient remains a metric cone. These are the standard hypertoric action and moment maps. [Proudfoot, *Properties of the residual circle action on a toric hyperkähler variety*, section 1](https://msp.org/pjm/2004/214-2/pjm-v214-n2-p04-s.pdf)

A flavor circle in the residual torus has a lift with integer weights \(b_i\), acting with weights \(b_i,-b_i\) on \(z_i,w_i\). Gauge-equivalent lifts define the same quotient Killing field \(k\). All charges below use one fixed lift and the corresponding normalization of the physical circle.

On the unit link put \(s_i=|z_i|^2+|w_i|^2\), so \(s_i\ge0\), \(\sum_i s_i=1\). Subtracting an arbitrary vertical gauge Killing field and minimizing its norm gives

\[
\boxed{
h(s)=|k|^2
=\min_{\lambda\in\mathbb R^r}
\sum_i s_i(b_i-a_i\cdot\lambda)^2.}
\tag{1}
\]

The hyperkähler moment-map constraints still restrict which norm vectors occur; the proof below constructs an actual point satisfying all of them.

## Chebyshev formula

Define

\[
c_*:=\min_{\lambda\in\mathbb R^r}
\max_i|b_i-a_i\cdot\lambda|.
\tag{2}
\]

The minimum exists because it is the distance to a closed linear subspace in a finite-dimensional normed space. The trivial quotient action has \(c_*=0\); assume \(c_*>0\).

**Proposition.** On the metric quotient of the zero moment level,

\[
\boxed{\max_{\rho=1}|k|^2=c_*^2.}
\]

At least one maximizer satisfies \(k=c_*I_3E\), after choosing a complex structure in the hyperkähler sphere, where \(E=\rho\partial_\rho\). If the gauge action on the unit zero level is free, the point lies on a smooth quotient link. In a singular quotient, the constructed maximizer can lie on a singular stratum and requires extra care in a moduli-EFT interpretation.

**Proof.** Let \(\lambda_*\) attain (2). At any quotient point, equation (1) gives

\[
h(s)\le\sum_i s_i(b_i-a_i\cdot\lambda_*)^2\le c_*^2.
\tag{3}
\]

Subgradient optimality for the convex maximum in (2) supplies nonnegative weights \(s_i\), summing to one and supported on active residuals,

\[
b_i-a_i\cdot\lambda_*=\varepsilon_i c_*,
\qquad \varepsilon_i\in\{+1,-1\},
\qquad
\sum_i s_i\varepsilon_i a_i=0.
\tag{4}
\]

Set \(z_i=\sqrt{s_i},w_i=0\) when \(\varepsilon_i=+1\), and \(z_i=0,w_i=\sqrt{s_i}\) when \(\varepsilon_i=-1\). Every complex moment-map summand vanishes separately, while (4) gives the real moment-map equation. Thus this is an actual point on the zero hyperkähler level.

The derivative of the quadratic in (1) at \(\lambda_*\) is

\[
-2\sum_i s_i a_i(b_i-a_i\cdot\lambda_*)
=-2c_*\sum_i s_i\varepsilon_i a_i=0.
\]

It is a convex quadratic, so \(\lambda_*\) minimizes it and (3) is saturated. On every occupied \(z_i\), the horizontal circle action has weight \(+c_*\). On every occupied \(w_i\), its opposite flavor weight combines with \(\varepsilon_i=-1\) to give the same \(+c_*\). Therefore the horizontal vector is exactly \(c_*I_3E\). ∎

This proof holds at any finite gauge rank. In particular, it does not assume that polygon inequalities appropriate to one gauge factor characterize feasibility at higher rank.

## Protected monomial at the same slope

For integer \(a_i,b_i\), equation (2) is a rational linear program. A rational optimum and rational weights in (4) may be chosen. Multiplying the weights by a common positive integer gives nonnegative integers \(m_i\) with

\[
\sum_i m_i\varepsilon_i a_i=0.
\]

Let \(u_i=z_i\) for \(\varepsilon_i=+1\) and \(u_i=w_i\) otherwise. Then

\[
\mathcal O=\prod_i u_i^{m_i}
\]

is gauge invariant and nonzero at the constructed point, hence nonnilpotent in the reduced affine quotient ring. Its polynomial degree and flavor charge are

\[
D=\sum_i m_i,
\qquad
q_{\mathcal O}=\sum_i m_i\varepsilon_i b_i=c_*D>0.
\tag{5}
\]

If the quotient is the actual Higgs-branch chiral ring with its usual protected grading in a three-dimensional \(\mathcal N=4\) or four-dimensional \(\mathcal N=2\) SCFT, the corresponding dimension is \(\Delta_{\mathcal O}=m_dD\), where \(m_d=(d-2)/2\). This identification is additional CFT input, not a consequence of the Riemannian metric alone. Under it,

\[
\frac{\Delta_{\mathcal O}}{q_{\mathcal O}}
=\frac{m_d}{c_*}.
\]

This equals the leading projected homogeneous-helix slope \(m_d/\max|k|\). Thus this quotient class has a protected tower at the smallest classical moduli slope, unlike the general Kähler example whose projected slope lies below its holomorphic-coordinate slope.

It is still only an exact tower upper bound for the full spectrum. As explained in [protected tower](protected-tower.md), neither a global lower bound \(D_{\rm radial}\ge(m_d/c_*)Q\) nor the exclusion of lower unprotected states follows. The result alone does not prove weak superadditivity.

## Two exact examples

For one gauge circle with

\[
a=(1,2,3),\qquad b=(0,1,0),
\]

take \(\lambda_*=1/5\), \(c_*=3/5\). The active residuals are \(r_2=3/5,r_3=-3/5\), with weights \(s_2=3/5,s_3=2/5\). Equation (4) is \(2(3/5)-3(2/5)=0\). The maximizing point has \(|z_2|^2=3/5,|w_3|^2=2/5\), and

\[
\mathcal O=z_2^3w_3^2,\qquad D=5,\qquad q_{\mathcal O}=3.
\]

The gauge action is free away from the apex: a nonzero zero-moment point needs at least two nonzero quaternionic coordinates, and every pair of these gauge charges is coprime. Thus this example has a smooth compact seven-dimensional quotient link. Under the protected Higgs-ring interpretation, the three-dimensional slope is \(5/6\).

For two gauge circles, take

\[
a_1=(1,0),\quad a_2=(0,1),\quad a_3=(1,1),
\qquad b=(0,0,1).
\]

An optimum is \(\lambda_*=(1/3,1/3)\), with \(c_*=1/3\), residual signs \((-,-,+)\), and equal weights \(1/3\). The monomial is \(w_1w_2z_3\), with degree three and charge one. Invariants \(x=w_1w_2z_3\), \(y=z_1z_2w_3\), \(t=z_3w_3\) obey \(xy=t^3\). This is the \(A_2\) surface cone with its smooth lens-space link, and the protected three-dimensional slope is \(3/2\).

The script [hyperkahler-quotient.py](hyperkahler-quotient.py) verifies the exact rational primal and dual certificates and the monomial ratios in these examples. Run `uv run work/hyperkahler-quotient.py` from this research unit. That calculation completed successfully during this exploration; it was not rerun solely for confirmation.

## Nonaligned maximizer can coexist

The stronger assertion that every maximizing point is aligned fails already on flat \(\mathbb H^2\). With equal flavor weights \(b_1=b_2=1\), one has \(|k|^2=\rho^2\), so every point of the unit \(S^7\) is a maximizer. At

\[
z_1=1/\sqrt2,\qquad w_2=1/\sqrt2,
\qquad z_2=w_1=0,
\]

all three flavor moment maps vanish: \(k\) is orthogonal to every \(I_aE\), although \(|k|=1\). At \(z_1=1\) with all other coordinates zero, the same circle instead satisfies \(k=I_3E\). A nonaligned maximizing orbit therefore does not establish absence of a protected orbit at the same projected slope.

The proposition settles this existential issue for the stated abelian quotient class. Nonabelian quotients and general compact three-Sasakian links remain outside this quotient proof. The separate [maximum-propagation theorem](hyperkahler-maximizer.md) establishes the existential statement for general smooth compact hyperkähler-cone links, while its extension across arbitrary singular strata remains open.
