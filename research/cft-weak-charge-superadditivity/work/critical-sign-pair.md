# Charged shape equation and a pairwise critical sign bound

An isolated charged mass block satisfies a sign constraint stronger than common radial stationarity. Its circle-compatible gap and shape equations impose a weighted relation on the scalar shifts, and the full inverse-mass coefficient has an explicit nonpositive upper bound. This applies even when neutral Hubbard couplings connect different blocks. A resonance with another nonzero mass component in the same charged channel can remove the individual constraint; the result is therefore not a theorem for every noncommuting matrix.

## Isolated charged block

Consider a real two-by-two signed heavy Hessian

\[
H_{\mathrm{pair}}=tI+r\sigma_3,\qquad
r>|t|,\qquad
a=r+t>0,\quad b=r-t>0.
\]

Its signed eigenvalues are \(a,-b\). The angular generator is \(qJ_2\), where \(J_2=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\), so the charged mass component rotates at frequency \(2q\). On the cylinder define \(\nu=q\mu\).

Assume that this charged radial coordinate belongs to an isolated active circle channel, so that the quadratic Hubbard superpotential restricted to this pair contains \(\lambda r^2/2\), with no coupling to another nonzero charged mass component of the same frequency. Neutral quadratic couplings involving \(t\) may mix it with other neutral fields. This channel assumption must be checked in a proposed model; it is not implied merely by block diagonalizing the mass matrix at one point.

The pair contribution to the flat effective superpotential is

\[
-\frac{\operatorname{tr}H_{\mathrm{pair}}|H_{\mathrm{pair}}|}{16\pi}
=-\frac{tr}{4\pi}.
\]

Its charged gap equation therefore gives

\[
\lambda r=\frac{t}{4\pi}.
\]

The leading cylinder term of this pair is \(r(1/4-\nu^2)\). Let \(F_t,F_r\) be the auxiliary coefficients in its diagonal scalar shift

\[
D_{\mathrm{diag}}=F_tI+F_r\sigma_3
=\operatorname{diag}(F_1,F_2).
\]

The charged shape equation is

\[
4\pi\lambda F_r-F_t
=-\left(\frac14-\nu^2\right).
\]

Using the gap equation gives

\[
F_t-\frac tr F_r=\frac14-\nu^2,
\]

or equivalently

\[
\boxed{bF_1+aF_2=(a+b)\left(\frac14-\nu^2\right).}
\]

The weights are \(b,a\). They arise from the charged-shape equation above. The source-free radial-scale condition in [critical-mass-stationarity.md](critical-mass-stationarity.md) has weights \(a,b\) under different assumptions.

## Complete coefficient and upper bound

Write \(x=\nu^2\geq0\), \(S=a+b\), and \(\delta=a-b\). The zero-shift pair coefficient from [massive-sector-matching.md](massive-sector-matching.md) is

\[
B_0=
-\frac{
(48x^2+8x+3)\delta^2
+4ab(4x-1)(4x-3)}
{384abS}.
\]

The general auxiliary formula in [matrix-auxiliary.md](matrix-auxiliary.md) gives

\[
\begin{aligned}
B={}&B_0+L_1F_1+L_2F_2
-\frac{F_1^2}{8a}-\frac{F_2^2}{8b}
-\frac{D_{12}^2}{2S},\\
L_1={}&\frac1{48a}
-\frac{x\delta(a+3b)}{12aS^2},\\
L_2={}&\frac1{48b}
+\frac{x\delta(3a+b)}{12bS^2}.
\end{aligned}
\]

The off-diagonal shift has no linear term for this two-by-two block. Under the charged-shape constraint, the optimal diagonal shifts are

\[
\begin{aligned}
F_1^*&=\frac14
-\frac{x(7a^2+2ab+3b^2)}{3S^2},\\
F_2^*&=\frac14
-\frac{x(3a^2+2ab+7b^2)}{3S^2}.
\end{aligned}
\]

Direct substitution and completion of the remaining square give

\[
\boxed{\begin{aligned}
B={}&
-\frac{
3S^4(4x-1)^2
+32\delta^2(3a^2+4ab+3b^2)x^2}
{288abS^3}\\
&-\frac{S}{8a^2}(F_1-F_1^*)^2
-\frac{D_{12}^2}{2S}
\leq0.
\end{aligned}}
\]

The first line is strictly negative whenever \(a\ne b\). Equality in the complete expression requires \(a=b\), \(x=1/4\), both diagonal shifts zero, and \(D_{12}=0\). Thus the result does not depend on selecting a favorable sign of the auxiliary source.

The certificate is reproduced by [critical_sign_pair.py](critical_sign_pair.py):

    uv run research/cft-weak-charge-superadditivity/work/critical_sign_pair.py

The script derives the constrained optimum, verifies the complete square exactly, and evaluates the example below. It uses no quadrature or coupling scan.

## Several isolated blocks

Suppose \(H\) and the circle generator are simultaneous direct sums of such indefinite two-by-two blocks, and each nonzero charged mass component satisfies the isolated-channel hypothesis. The unshifted determinant is a sum over blocks. The linear auxiliary matrix is block diagonal because the connection has no paths between blocks. Every auxiliary shift between two different blocks consequently contributes only a negative quadratic term.

Summing the pair certificates therefore proves nonpositivity for the full coefficient. Neutral Hubbard interactions may correlate the actual auxiliary solutions, but they cannot evade a necessary charged-shape constraint that already holds in each isolated block.

For illustration, a pair with \(a=b=1\), \(\nu^2=1/2\), and another with \(a=b=2\), \(\nu^2=1/8\) have

\[
B_0^{\mathrm{sum}}=\frac1{512}>0
\]

if their scalar shifts are omitted. Their common radial equation can be arranged with matter rotation weights \(2,1\) and \(\mu^2=1/8\). Once both individual charged-shape constraints are imposed, however,

\[
B^{\mathrm{sum}}\leq-\frac3{128}<0.
\]

This is a constraint illustration, not a completed model: the zero-neutral-coordinate version also fails its neutral gap equations. It shows precisely why a positive determinant at a common angular velocity is insufficient.

## Resonance limitation

If another nonzero mass component carries the same circle frequency, the tree superpotential can mix its Hubbard coordinate with \(r\). The charged gap equation and its auxiliary shape equation then become coupled vector equations; the scalar relation \(bF_1+aF_2=S(1/4-\nu^2)\) need not hold for either matter block separately.

For example, with matter weights \(1,2,3\), the self-pairing mass of the weight-two field and the sum channel linking weights one and three both have frequency four. The two frequency-four Hubbard coordinates can exchange their shape constraint. Likewise, the frequency-two difference channel linking weights one and three resonates with the weight-one self-pairing mass. The pairwise theorem does not cover a branch with those inter-flavor mass components turned on.

The coupled constraints and an explicit positive stationary planar construction exploiting this resonance are recorded in [critical-sign.md](critical-sign.md). The construction does not have an established finite-\(N\) CFT completion. The isolated-pair result here concerns the one-loop critical matching assumptions; it establishes no universal CFT theorem or global branch selection.
