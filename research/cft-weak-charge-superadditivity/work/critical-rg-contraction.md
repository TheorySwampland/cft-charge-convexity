# A positive contraction of the dressed critical beta function

The dressed Jordan beta function has a positive weighted trace throughout a finite operator-norm ball. If the charged critical projector \(P\) is orthogonal to the Jordan unit, every fixed point with a nonzero finite quartic matrix must satisfy

\[
\boxed{\|G_0\|_{\mathrm{op}}>4\sqrt2.}
\tag{1}
\]

This follows directly from the leading-\(1/N\) dressed beta function in [noncommuting-running.md](noncommuting-running.md). It is a necessary RG condition, independent of the flat-branch gap equation. It neither excludes strong finite-quartic fixed points nor determines an inverse-charge coefficient.

## Complete algebra and critical chart

Use the complete real symmetric bilinear algebra, or a direct sum of such algebras, normalized by

\[
\frac12\operatorname{Tr}(T_IT_J)=\delta_{IJ},
\qquad
d_{IJK}=\frac12\operatorname{Tr}(T_IT_JT_K).
\]

The real tensor \(d\) is fully symmetric. Let

\[
\mathcal R(X,Y)_{IJ}
=\sum_{ab}d_{Iab}d_{Jab}X_aY_b
\tag{2}
\]

when \(X,Y\) are diagonal in the common channel eigenbasis. Let \(P\) be the critical projector, \(Q=I-P\), and \(G_0=QG_0Q\). Define

\[
\begin{aligned}
A&=32G_0(G_0^2+16I)^{-1},\\
B&=8G_0^2(G_0^2+16I)^{-1}+8P,\\
K&=\mathcal R(A,B),\\
\mathscr M&=\mathcal R(B,I)
+\frac18\{\mathcal R(A,A)-\mathcal R(B,B)\}.
\end{aligned}
\tag{3}
\]

Here the braces in the definition of \(\mathscr M\) only group terms. The physical finite beta function is

\[
\widehat\beta_{G_0}^{\perp}
=Q\left(\mathscr M G_0+G_0\mathscr M
+K-\frac1{16}G_0KG_0\right)Q.
\tag{4}
\]

All beta functions in this note are hatted, \(\widehat\beta=\pi^2N\beta\). The projector beta and forbidden inverse-critical-coupling beta are separate equations. Only (4) is needed for the bound.

Diagonalize \(G_0\) within \(\mathcal F=\ker P\), and set

\[
g_i=4x_i,\qquad D_i=1+x_i^2,\qquad i\in\mathcal F.
\tag{5}
\]

Every zero-eigenvalue channel in \(\ker P\) is retained in \(\mathcal F\), including channels that do not correspond to active Hubbard fields. They are part of the complete bilinear algebra used by the RG calculation. The indices \(p\in\operatorname{Im}P\) instead have \(A_p=0\), \(B_p=8\).

The Jordan unit is the coordinate vector \(e\) satisfying \(\sum_Ie_IT_I=I\), with the identity taken on every direct-sum block. The assumption \(Pe=0\) holds for a charged critical projector, because a nonzero-charge bilinear has zero overlap with the invariant identity.

## Positive matrix in the beta function

For finite eigenvalues put \(\theta_i=\arctan x_i\); put \(\theta_p=\pi/2\) on the critical image. Then

\[
A_i=8\sin\theta_i\cos\theta_i,\qquad
B_i=8\sin^2\theta_i
\]

holds on both sectors. Symmetry under exchange of the internal indices gives the exact identities

\[
\boxed{
\mathscr M_{IJ}
=4\sum_{ab}d_{Iab}d_{Jab}
\sin^2(\theta_a+\theta_b),
}
\tag{6}
\]

\[
\boxed{
K_{IJ}
=32\sum_{ab}d_{Iab}d_{Jab}
\sin\theta_a\sin\theta_b\sin(\theta_a+\theta_b).
}
\tag{7}
\]

In particular, \(\mathscr M\) is positive semidefinite for every \(G_0\) and \(P\). For two finite indices, the respective scalar weights are

\[
\frac{4(x_a+x_b)^2}{D_aD_b},
\qquad
\frac{32x_ax_b(x_a+x_b)}{D_aD_b}.
\tag{8}
\]

For one critical and one finite index, the weights are \(4/D_b\) and \(32x_b/D_b\). Both weights vanish when both internal indices are critical. Positivity of \(\mathscr M\) alone does not make (4) positive: the \(K\) terms have no uniform sign.

## Exact weighted trace

For three real variables define

\[
s_1=x+y+z,\qquad s_2=xy+yz+zx,\qquad s_3=xyz,
\]

\[
\Omega(x,y,z)
=2s_2^2-s_1s_2s_3+3s_3^2,
\qquad
\Psi(x,y)=(x+y)^2-xy(x^2+y^2).
\tag{9}
\]

Then the full finite-chart contraction is

\[
\boxed{
\begin{aligned}
\operatorname{Tr}
\left(A\widehat\beta_{G_0}^{\perp}\right)
={}&\frac{256}{3}
\sum_{i,j,k\in\mathcal F}
\frac{d_{ijk}^2\,\Omega(x_i,x_j,x_k)}
{D_iD_jD_k}\\
&+256
\sum_{\substack{p\in\operatorname{Im}P\\i,j\in\mathcal F}}
\frac{d_{pij}^2\,\Psi(x_i,x_j)}
{D_iD_j}.
\end{aligned}}
\tag{10}
\]

All sums are ordered sums; no multiplicity factor is implicit.

To derive the first term, the all-finite contribution to the diagonal beta is

\[
(\widehat\beta_{G_0}^{\perp})_{ii}
=32\sum_{j,k\in\mathcal F}
\frac{d_{ijk}^2(x_j+x_k)
\{x_i(x_j+x_k)+(1-x_i^2)x_jx_k\}}
{D_jD_k}
+\text{critical contribution}.
\tag{11}
\]

Multiply by \(A_i=8x_i/D_i\). The cyclic sum of its numerator is

\[
\sum_{\mathrm{cyc}}
x(y+z)\{x(y+z)+(1-x^2)yz\}
=\Omega(x,y,z).
\tag{12}
\]

Full symmetry of \(d_{ijk}^2/(D_iD_jD_k)\) supplies the factor \(1/3\) in (10).

For one internal critical index, both internal orders contribute, giving

\[
(\widehat\beta_{G_0}^{\perp})_{ii}\big|_{\rm critical}
=64\sum_{p,j}
\frac{d_{pij}^2\{x_i+(1-x_i^2)x_j\}}{D_j}.
\tag{13}
\]

After multiplication by \(A_i\), averaging under \(i\leftrightarrow j\) yields the second term of (10). Two internal critical indices contribute zero by (6)–(7).

## Strict positivity and the bound

The first polynomial has the square decomposition

\[
\Omega
=2\left(s_2-\frac14s_1s_3\right)^2
+\left(3-\frac18s_1^2\right)s_3^2.
\tag{14}
\]

If \(|x|,|y|,|z|\le\sqrt2\), then \(s_1^2\le18\), so the second coefficient is at least \(3/4\). Thus \(\Omega\ge0\), and it vanishes precisely when at most one of the three variables is nonzero.

For the second polynomial, if \(xy\le0\), its expression in (9) is nonnegative. If \(xy>0\), write

\[
\Psi(x,y)=(x-y)^2+xy(4-x^2-y^2).
\tag{15}
\]

This is nonnegative for \(|x|,|y|\le\sqrt2\). Therefore every term in (10) is nonnegative when \(\|G_0\|_{\mathrm{op}}\le4\sqrt2\).

The first sum is strictly positive whenever \(G_0\ne0\). Choose an eigenchannel \(i\) with \(x_i\ne0\). Completeness and \(Pe=0\) give

\[
\sum_{k\in\mathcal F}e_kd_{iik}
=\frac12\operatorname{Tr}(T_i^2)=1.
\tag{16}
\]

Hence some \(k\in\mathcal F\) has \(d_{iik}\ne0\). The triple \((x_i,x_i,x_k)\) has at least two nonzero arguments, so its \(\Omega\) is strictly positive. This remains true when \(x_k=0\). Omitting zero-quartic channels would invalidate precisely this argument.

Consequently,

\[
0<\operatorname{Tr}
\left(A\widehat\beta_{G_0}^{\perp}\right)
\qquad
\text{for }0<\|G_0\|_{\mathrm{op}}\le4\sqrt2,
\tag{17}
\]

proving (1). A zero with \(G_0=0\) is not excluded; its projector beta must still vanish separately.

## Calibration and limitation

For one finite scalar channel with \(d_{111}=1\), the formulas reduce to

\[
\widehat\beta_g
=\frac{64x^3(3-x^2)}{(1+x^2)^2},
\qquad
A\widehat\beta_g
=\frac{512x^4(3-x^2)}{(1+x^2)^3}.
\tag{18}
\]

Equation (10) agrees because \(\Omega(x,x,x)=6x^4(3-x^2)\).

For the contribution of one finite index \(i\), one critical index \(p\), and \(d_{iip}=d\), (13) gives

\[
\widehat\beta_{ii}\big|_{\rm mixed}
=\frac{64d^2x(2-x^2)}{1+x^2},
\qquad
A_i\widehat\beta_{ii}\big|_{\rm mixed}
=\frac{512d^2x^2(2-x^2)}{(1+x^2)^2}.
\tag{19}
\]

This agrees with \(256d^2\Psi(x,x)/(1+x^2)^2\). The second check isolates a tensor contribution; it does not assert that those two entries alone form a complete Jordan algebra.

The polynomial identities and these two calibrations are checked symbolically by [critical_rg_contraction.py](critical_rg_contraction.py):

    uv run --with sympy research/cft-weak-charge-superadditivity/work/critical_rg_contraction.py

The contraction is not globally positive. Already \(\Omega(x,x,x)<0\) for \(x^2>3\), and \(\Psi(x,x)<0\) for \(x^2>2\). Thus no all-coupling no-go follows from (10). The bound also does not involve the massive branch, auxiliary saddle, or coefficient \(B\). Its useful content is an analytic exclusion region for nonzero finite-quartic critical RG zeros, valid for arbitrary charged-projector orientation in the complete bilinear algebra.
