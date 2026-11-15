# Analytic sign of the source-free massive chain

The complete one-loop inverse-mass coefficient of the source-free polynomial chain is nonpositive for every nonzero mass ratio, after its induced helix is fixed by the critical scale equation. An explicit sum-of-squares formula proves strict negativity away from the equal-mass case. The repaired model with a marginal singlet source is not covered by this theorem. Its auxiliary source can be positive, so the negative-source pattern in the earlier scan cannot serve as a general proof.

## Exact family result

Consider the source-free chain in [mass-chain-matching.md](mass-chain-matching.md), with signed heavy masses

\[
(a,-b,b,-a),\qquad a,b>0.
\]

They are related to the original couplings by

\[
a+b=\sqrt{c^2+4d^2},\qquad a-b=c,\qquad ab=d^2.
\]

All four heavy modes and the complete rotating-frame connection are retained. The scalar auxiliary shifts vanish at the stationary point, as established in the matching note. The induced critical angular velocity is

\[
\mu_*^2=
\frac{(a+b)^4}{(a+b)^4+16ab(a-b)^2}.
\]

The coefficient \(B\) of the inverse common mass scale is

\[
\boxed{
B=-\frac{(a-b)^2(a+b)^3
\left[(3a^2-14ab+3b^2)^2+176a^2b^2\right]}
{36ab\left[(a+b)^4+16ab(a-b)^2\right]^2}.
}
\]

Every denominator is positive. The bracket in the numerator is strictly positive for \(a,b>0\). Hence \(B<0\) for \(a\ne b\), and \(B=0\) exactly when \(a=b\), corresponding to \(c=0\). The gap-closing limit \(b\to0\) is outside a uniform four-heavy-mode derivative expansion.

The fixed-charge coefficient differs from \(B\) by the positive factor given by the leading Legendre transform in the matching note. Thus this proves the one-loop sign throughout that critically matched family. It is not a theorem about all massive matrices, all charge branches, higher orders in \(1/N\), or existence of a finite-\(N\) CFT.

## Exact determinant reduction

The derivation is implemented in [matrix_sign_general.py](matrix_sign_general.py):

    uv run research/cft-weak-charge-superadditivity/work/matrix_sign_general.py

Normalize \(a=1\) and write \(t=b/a=x^2>0\). In the signed mass basis,

\[
H=\operatorname{diag}(1,-t,t,-1),\qquad
J=\begin{pmatrix}0&-C\\C^T&0\end{pmatrix},
\]

where

\[
C=
\begin{pmatrix}
\dfrac{2\sqrt t}{1+t}&\dfrac{3t-1}{2(1+t)}\\[5pt]
\dfrac{3-t}{2(1+t)}&\dfrac{2\sqrt t}{1+t}
\end{pmatrix}.
\]

The polynomial mass dependence implies \([J,[J,H]]=-H\). This identity is verified algebraically in the script; arbitrary winding mass matrices need not satisfy it.

For the continuum term, put \(R=(q^2+H^2)^{-1}\), \(L=RJ\), and \(M=RHJ\). Expanding the Euclidean scalar and fermion log determinants to fourth order in the angular velocity and performing the three-dimensional angular average gives the combined coefficient

\[
\begin{aligned}
C_4=\frac1\pi\int_0^\infty dq\,q^2\bigg[
&-\frac12\operatorname{tr}(RJ^2RJ^2)
+\frac43q^2\operatorname{tr}(RJRJRJ^2)
-\frac56q^4\operatorname{tr}L^4\\
&+\frac23q^2\operatorname{tr}(M^2L^2)
-q^2\operatorname{tr}(MLML)
+\frac12\operatorname{tr}M^4\bigg].
\end{aligned}
\]

The integrand is rational in \(q^2\), with poles only at \(-1\) and \(-t^2\), of order at most four. The script decomposes it into its principal parts, verifies the exact reconstruction, and integrates using

\[
\frac1\pi\int_0^\infty\frac{dq}{(q^2+m^2)^n}
=\frac{\binom{2n-2}{n-1}}
{2\,4^{n-1}m^{2n-1}}.
\]

No numerical fit is used. The result before critical matching is

\[
B(\mu;t)=\mu^4C_4(t)+\mu^2E_2(t)+E_0(t),
\]

with

\[
\begin{aligned}
C_4(t)
&=-\frac{
81t^8+136t^7-292t^6+5048t^5-9690t^4
+5048t^3-292t^2+136t+81}
{192t(t+1)^7},\\
E_2(t)
&=\frac{9t^4-4t^3+6t^2-4t+9}
{48t(t+1)^3},\\
E_0(t)&=-\frac{t+1}{64t}.
\end{aligned}
\]

The terms \(E_2,E_0\) are the scalar half-integer and fermion integer Euler–Maclaurin endpoint contributions. Omitting them would not compute the cylinder coefficient.

Substitution of

\[
\mu_*^2=\frac{(t+1)^4}{D(t)},\qquad
D(t)=(t+1)^4+16t(t-1)^2
\]

gives

\[
B(\mu_*;t)=
-\frac{(t-1)^2(t+1)^3
(3t^4-28t^3+130t^2-28t+3)}
{12tD(t)^2}.
\]

The positivity certificate is the polynomial identity

\[
3t^4-28t^3+130t^2-28t+3
=\frac{(3t^2-14t+3)^2+176t^2}{3}.
\]

Restoring the overall mass scale yields the boxed formula. The partial-fraction derivation assumes \(t\ne1\); the final rational expression is regular at \(t=1\) and extends there by continuity.

## Exact perturbative-ratio sample

The earlier numerical identification at \(c=1,d=1/2\) is now an exact consequence of the family result:

\[
a=\frac{\sqrt2+1}{2},\qquad
b=\frac{\sqrt2-1}{2},\qquad
\mu_*=\frac1{\sqrt2},\qquad
B=-\frac{\sqrt2}{24}.
\]

A direct principal-square-root derivation at this point is separately recorded in [matrix_sign_exact.py](matrix_sign_exact.py). It gives the following contributions:

| Contribution | Scalar | Fermion |
| --- | --- | --- |
| Signed continuum | \(-13\sqrt2/320\) | \(-121\sqrt2/960\) |
| Second endpoint | \(-\sqrt2/48\) | \(5\sqrt2/24\) |
| Fourth endpoint | \(-7\sqrt2/240\) | \(-\sqrt2/30\) |
| Total | \(-29\sqrt2/320\) | \(47\sqrt2/960\) |

Both symbolic scripts completed successfully. The general script proves the family result, while the specialized script retains a different exact integration representation of the original entry point.

## Dependence on a common scalar source

There is a useful general reduction when the scalar shift is a common \(F I\), with the signed fermion Hessian and rotation connection fixed. Let \(m_i=|h_i|>0\), let \(A\) be the full antisymmetric angular connection, and write

\[
\mathcal S=\sum_i\frac1{m_i},\qquad
\mathcal L=
\frac{\mathcal S}{48}
+\sum_{i<j}
\frac{A_{ij}^2(m_i-m_j)^2}
{4m_im_j(m_i+m_j)}>0.
\]

Then

\[
\boxed{B(F)=B(0)+F\mathcal L-\frac{F^2}{8}\mathcal S.}
\]

Only the scalar determinant changes. The curvature endpoint supplies \(F\mathcal S/48\), the zero-rotation continuum supplies \(-F^2\mathcal S/8\), and the mixed rotation term follows by differentiating

\[
I_{2B,ij}=
-\frac{A_{ij}^2(m_i-m_j)^2}{6(m_i+m_j)}
\]

with respect to a common mass-square shift:

\[
(\partial_{m_i^2}+\partial_{m_j^2})I_{2B,ij}
=\frac{A_{ij}^2(m_i-m_j)^2}
{4m_im_j(m_i+m_j)}.
\]

Thus \(F\leq0\) can only lower the coefficient relative to \(F=0\). This statement is exact at the four-derivative order for a common scalar shift; it does not assign the source its stationary value or compare different Hessians.

## Positive stationary source outside the earlier grid

For the repaired source family, write its induced cone coefficient as \(c_{\mathrm{cone}}=2G/T\). The stationary source from the matching note can be rewritten as

\[
F_A=
\frac{T\,c_{\mathrm{cone}}'}
{4c_{\mathrm{cone}}(T/\kappa-T')}.
\]

The denominator is positive in the globally indefinite family. For example,

\[
\frac{T}{\kappa}
=\sqrt{(a+1-\kappa^{-1})^2+4d^2\kappa^{-2}}
+\sqrt{(a+1+\kappa^{-1})^2+4d^2\kappa^{-2}}
\]

is strictly decreasing in \(\kappa>0\): as a function of \(z=1/\kappa\), the right side is even and strictly convex for \(d>0\).

However, \(c_{\mathrm{cone}}'\) need not be negative. Set \(b=-1,c=1\), \(q=d^2\), and expand about \(\kappa=0\):

\[
c_{\mathrm{cone}}=c_0+c_2\kappa^2+O(\kappa^4),
\qquad
c_0=\frac{16q^2+24q+1}{4(1+4q)^2},
\]

\[
c_2=
-\frac{4q\left(
4a^2q^2+a^2q-3a^2+8aq^2+26aq+4q^2+9q-1
\right)}
{(1+4q)^4}.
\]

The two-by-two projector expression for \(G\) gives this expansion directly. At \(a=1/125\), \(d=1/10\), the global gap condition \(0<a<4d^2\) holds, but

\[
c_0=\frac{97}{338},\qquad
c_2=\frac{4432153}{142805000}>0,\qquad
F_A=\frac{4432153}{81965000}\kappa^2+O(\kappa^4)>0
\]

for sufficiently small positive \(\kappa\). This is an analytic counterexample to using monotonic cone angle, or \(F_A\leq0\), as a universal shortcut for that family.

The expansion motivated three full stationary determinant calculations outside the previous grid:

| \(\kappa\) | \(F_A\) | Complete doubled \(B\) |
| --- | --- | --- |
| \(0.2\) | \(+0.0022891361\) | \(-31.1725057247\) |
| \(0.5\) | \(+0.0193646929\) | \(-26.7483332851\) |
| \(1\) | \(-0.5577138852\) | \(-82.0306527348\) |

The computed coefficients remain negative. The largest quadrature error estimate is below \(1.7\times10^{-9}\); these are estimates, not certified interval bounds. The symbolic expansion and directed calculations are reproduced by [matrix_sign_source.py](matrix_sign_source.py), with the full record in [matrix-sign-source.json](matrix-sign-source.json).

## Remaining question

The source-free four-field chain now has an analytic sign proof, not merely sampled evidence. Extending it to the repaired sourced family still requires relating its shape equation and noncommuting mass matrix to the complete four-derivative coefficient. The common-source formula is useful but does not finish that step, and the positive-source example shows why the earlier monotonicity shortcut fails.

The polynomial identity \([J,[J,H]]=-H\) used by the source-free chain becomes \([J,[J,H]]=-H+YT_Y\) when a neutral mass contribution is present and commutes with \(J\). Connecting this identity to the normal stationarity equation is a concrete possible next route. The explicit winding-three local model instead has \([J,[J,H]]=-9H\) in its phase convention, so the new theorem does not exclude that local mechanism.
