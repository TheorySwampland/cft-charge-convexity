# Charged ray on a line

Status: derived all-order line-positivity theorem, 2026-11-15. Independent review is pending. The result is an obstruction for a restricted bootstrap strategy, not a higher-dimensional CFT counterexample.

## Result

Set

\[
a=\frac{d-2}{2},\qquad \beta=\delta-a\ge a>0,
\qquad t=\frac uv.
\]

Consider the neutral ray and its charged crossing transform from [the current functional note](current-crossing-functional.md):

\[
N_M(u,v)=1+t^\delta+M(t^a+t^\beta),
\]

\[
C_M(u,v)=u^\delta\left[1+v^{-\delta}+M(v^{-a}+v^{-\beta})\right],
\qquad M\ge0.
\tag{1}
\]

**Proposition.** On the line \(z=\bar z\in(0,1)\), the charged correlator \(C_M\) has a convergent expansion in positive \(SL(2,\mathbb R)\) blocks for every \(M\ge0\). Its line dimensions are \(2\delta+2m\), \(m=0,1,\ldots\), and every coefficient is strictly positive. The homogeneous \(M\) term already has such an expansion by itself.

Consequently, adding charged line-block positivity to the positive neutral ray does not bound \(M\), at any derivative order. A separating functional must use additional information, for example the higher-dimensional spin decomposition or independently fixed OPE coefficients. This statement does not say that the ray has a positive \(d\)-dimensional charged block expansion. The negative four-dimensional scalar coefficient found in the linked note is compatible with the proposition.

## Exact coefficient

Use

\[
G_D(z)=z^D{}_2F_1(D,D;2D;z),
\qquad p=2\delta,\quad q=2a,\quad x=q-\frac p2.
\]

First expand a single monomial:

\[
z^p(1-z)^{-q}=\sum_{n=0}^\infty c_n(p,q)G_{p+n}(z).
\tag{2}
\]

The triangular expansion in powers of \(z\), or equivalently its shadow-block residue projector, gives

\[
c_n(p,q)=\sum_{j=0}^n
\frac{(1-p-n)_j^2\,(q)_{n-j}}
{j!\,(2-2p-2n)_j\,(n-j)!}.
\tag{3}
\]

Apparent singularities in this finite formula are interpreted by continuation. A representation regular for \(p>0\) is

\[
\boxed{
 c_n(p,q)=\frac{(-1)^n(p)_n^2}{n!(2p+n-1)_n}
 {}_3F_2\!\left(\begin{matrix}-n,\ 2p+n-1,\ q\\p,\ p\end{matrix};1\right).
}
\tag{4}
\]

The terminating hypergeometric polynomial is a continuous Hahn polynomial with all four parameters equal to \(p/2\), evaluated at an imaginary argument. This identification follows directly from [DLMF 18.20.9](https://dlmf.nist.gov/18.20.E9). It is useful because its three-term recurrence has an elementary sign after continuation.

Define the monic polynomial

\[
P_n(x)=n!\,c_n(p,p/2+x).
\]

Specializing the continuous Hahn recurrence in [DLMF 18.22.5–18.22.6](https://dlmf.nist.gov/18.22.E5) gives

\[
P_0(x)=1,\qquad P_1(x)=x,
\qquad
P_{n+1}(x)=xP_n(x)+\lambda_nP_{n-1}(x),
\tag{5}
\]

\[
\lambda_n=
\frac{n(n+2p-2)(n+p-1)^2}
{4(2n+2p-3)(2n+2p-1)}.
\tag{6}
\]

For \(n=1\), cancel the removable factor to obtain \(\lambda_1=p^2/[4(2p+1)]\). Thus \(\lambda_n>0\) for every \(p>0\) and \(n\ge1\). Alternatively, if \(H_n(y)\) is the monic continuous Hahn polynomial, the normalization is \(P_n(x)=i^nH_n(-ix)\); its usual negative recurrence term becomes the positive term in (5).

Induction in (5) shows that \(P_{2m}\) is a polynomial in \(x^2\) with strictly positive coefficients, including its constant term. It also shows \(P_n(-x)=(-1)^nP_n(x)\). Therefore

\[
c_n(p,q)+c_n(p,p-q)=
\begin{cases}
2P_{2m}(q-p/2)/(2m)!>0,&n=2m,\\
0,&n\text{ odd}.
\end{cases}
\tag{7}
\]

This coefficient positivity in fact holds for any real \(q\) and \(p>0\). Only the range \(0\le q\le p\) is needed here.

On the line, equation (1) becomes

\[
C_M(z)=z^p\left[1+(1-z)^{-p}+M\big((1-z)^{-q}+(1-z)^{-(p-q)}\big)\right].
\]

Its coefficient at line dimension \(p+2m\) is consequently

\[
\boxed{
 A_{2m}=\frac{2}{(2m)!}
 \left[P_{2m}(p/2)+M P_{2m}(q-p/2)\right]>0.
}
\tag{8}
\]

All odd coefficients vanish. For example,

\[
P_2(x)=x^2+\frac{p^2}{4(2p+1)}.
\]

In particular, no low-level negative coefficient is being hidden by an asymptotic argument.

To justify convergence rather than only formal matching, expand each \(G_{p+2m}/z^{p+2m}\) in its positive Taylor series. The coefficients in (8) are positive, and triangular matching makes the resulting common-\(z^p\) Taylor series equal to the explicit analytic function above. Tonelli's theorem then identifies the block sum with that function for \(0<z<1\), where the Taylor sum is finite. This proves the proposition.

## Positive kernel derivation

There is an independent proof in the physical range \(\beta\ge a>0\). Let \(\boldsymbol z=(z_1,z_2)\) and \(\boldsymbol w=(w_1,w_2)\) lie in the unit disk, and consider

\[
K_{\beta,a}(\boldsymbol z,\boldsymbol w)
=\prod_{i=1}^2(1-z_i\bar w_i)^{-2\beta}
\prod_{i\ne j}(1-z_i\bar w_j)^{-2a}.
\]

Factor it as

\[
K_{\beta,a}
=\prod_{i=1}^2(1-z_i\bar w_i)^{-2(\beta-a)}
\exp\!\left[
2a\sum_{k\ge1}
\frac{(z_1^k+z_2^k)(\bar w_1^k+\bar w_2^k)}k
\right].
\tag{9}
\]

The first factor is a positive semidefinite kernel because each binomial-series coefficient is nonnegative. The exponent is itself a positive semidefinite kernel. Its exponential is positive semidefinite by its convergent power series and the Schur product theorem. Their product is therefore positive semidefinite.

The kernel is invariant under simultaneous exchange of the two \(z\)'s and the two \(w\)'s. Projecting onto the symmetric pair subspace preserves positivity. Up to a positive overall normalization, its kernel is

\[
K_{\beta,a}(\boldsymbol z,\boldsymbol w)
+K_{\beta,a}(z_2,z_1;\boldsymbol w).
\]

Each coordinate has total conformal weight \(a+\beta=\delta\). Restoring the common four-point prefactor identifies the two mixed pairings with \(u^\delta(v^{-a}+v^{-\beta})\). Thus the homogeneous charged term is a positive pair-state kernel for the line conformal group. Its positive irreducible decomposition is the expansion proved explicitly above. The disk-kernel argument uses only line conformal covariance; it does not preserve the higher-dimensional rotation representation that distinguishes individual spacetime spins.

## Heavy limit

Fix \(a\) and a line level \(m\), and let \(\delta\to\infty\). For fixed recurrence index, \(\lambda_n=np/8+O(1)\), whereas \(|x|=p/2-q\sim p/2\). The leading term of \(P_{2m}\) is \(x^{2m}\), and the lower powers are suppressed at this scaling. Equations (5)–(6) give

\[
\frac{c_{2m}(2\delta,2a)}{c_{2m}(2\delta,0)}
=1-\frac{4ma}{\delta}+O(\delta^{-2}).
\tag{10}
\]

Thus every fixed charged line level sees the homogeneous ray approach the baseline coefficient. This asymptotic statement is supplementary: positivity holds exactly at all levels and at every allowed \(\delta\), so increasing the number of line derivatives cannot reveal a negative coefficient.

In the coincident case \(\delta=2a\), the two homogeneous monomials coincide. The parameter \(M\) in (1) is half the one-monomial coefficient used in the dimension-two, four-dimensional example of the linked note. Its full four-dimensional obstruction \(M_{\mathrm{one}}\le4\) therefore reads \(M\le2\) here, while every line coefficient remains positive for all \(M\ge0\). The scalar and spin-two contributions recombine into positive line coefficients; the line projection has discarded precisely the separating information.

## Scope of the obstruction

The theorem concerns this specified family and ordinary positive line blocks. It neither constructs a local theory in \(d\ge3\) nor holds the stress or current Ward coefficient fixed while varying \(M\). Those coefficients vary along the neutral ray. It also does not settle whether the full \(d\)-dimensional charged expansion is positive at some heavy external dimensions. It does establish that line restriction alone cannot remove this unbounded neutral direction, even after imposing the charged OPE and excluding additional dimension-zero operators.
