# Critical mass stationarity and the inverse-charge sign

Status: conditional determinant theorem, pending external review. A source-free critical equation for a common heavy mass scale forces the two-multiplet inverse-mass coefficient to be nonpositive, even when the angular connection does not commute with the signed mass matrix. This is an additional dynamical condition, not a consequence of the one-vacuum positivity tests. It does not apply automatically when the mass is a prescribed function of a light modulus.

## Setting

Use the two-field determinants derived in [massive-sector-matching.md](massive-sector-matching.md). The heavy Majorana masses are \(+\Lambda a,-\Lambda b\), with \(a,b>0\), and the rotating connection has magnitude \(\nu\). The bosonic mass squares are \(\Lambda^2a^2+F_1\), \(\Lambda^2b^2+F_2\), including real order-one auxiliary or curvature shifts beyond the canonical conformal mass. Set

\[
S=a+b,\qquad D=a-b,\qquad x=\nu^2,\qquad R=a^2-ab+b^2>0.
\]

The scale \(\Lambda\) is varied while \(a,b,\nu,F_i\) are held fixed. For example, a critical Hubbard field can supply such a variable. The assumptions needed below are that the leading \(\Lambda^3\) terms cancel between the partners, and that no additional leading term contributes to the \(\Lambda\) saddle equation. An explicit source, bare kinetic contribution, or another sector sharing the same scale can invalidate the latter assumption.

## Leading determinant and scale equation

The scalar and fermion terms at zero angular connection give the combined coefficient

\[
\Omega_{B+F}\big|_\Lambda
=\Lambda\left[\frac S8-\frac{aF_1+bF_2}{2}\right].
\]

The connection contribution follows from convergent continuum integrals. For the scalar pair,

\[
I_{2B}=-\frac{D^2}{6S}.
\]

For the opposite-sign fermion pair,

\[
I_{2F}=\frac S2-\frac{D^2}{6S}
=\frac{a^2+4ab+b^2}{3S}.
\]

For the latter identity, put \(z=\sqrt{p^2+a^2}+\sqrt{p^2+b^2}\). Then \(p\,dp=AB\,dz/z\), and the quadratic fermion integrand reduces to \(S^2(1/z^2-D^2/z^4)/2\), integrated from \(S\) to infinity. The fermion determinant carries a minus sign, so \(I_{2B}-I_{2F}=-S/2\).

Thus

\[
\Omega_{B+F}
=\Lambda\left[\frac S8-\frac{aF_1+bF_2}{2}-\frac{xS}{2}\right]
+\frac{P}{\Lambda}+O(\Lambda^{-3}).
\]

Source-free leading stationarity therefore requires

\[
\boxed{aF_1+bF_2=S\left(\frac14-x\right).}
\]

Only this one weighted condition is needed for the sign theorem. Independent variation of the mass ratio would impose further conditions, but is not assumed.

## Equal shift identity

The particularly transparent case has \(F_1=F_2=1/4-x\). Substitution in the full inverse-mass formulas gives

\[
\boxed{
P=-\frac{S^2(4x-1)^2+32D^2x^2}{96abS}\le0.}
\]

For \(a=b\), this becomes

\[
P=-\frac{(4\nu^2-1)^2}{48a}.
\]

This explains the difference from fixing the auxiliary shift to zero. The equal-mass, zero-shift block has the adverse interval \(1/4<\nu^2<3/4\); allowing its mass scale to impose the critical equation instead selects \(F=1/4-\nu^2\) and eliminates that interval. At \(\nu=3/4\), the critical shift is \(-5/16\), which is consistent with positive heavy scalar masses for large \(\Lambda\).

## Arbitrary diagonal shift

Parameterize every pair satisfying the scale equation by

\[
F_1=\frac14-x+bz,\qquad
F_2=\frac14-x-az,
\qquad z\in\mathbb R.
\]

The full inverse-mass coefficient is a concave quadratic in \(z\). Its maximizer is

\[
z_*=-\frac{D\,[4x(3a^2+2ab+3b^2)-S^2]}{6S^2R},
\]

and its exact decomposition is

\[
P=-\frac{SR}{8ab}(z-z_*)^2
-\frac{\mathcal N(x)}{288abS^3R},
\]

where

\[
\begin{aligned}
\mathcal N(x)&=C_2x^2+C_1x+C_0,\\
C_2&=16ab(9a^4-4a^3b+38a^2b^2-4ab^3+9b^4),\\
C_1&=-8abS^2(7a^2-2ab+7b^2),\\
C_0&=S^4(2a^2-ab+2b^2).
\end{aligned}
\]

The leading coefficient is strictly positive: its bracket equals \(3S^4+2S^2D^2+4D^4\). Its discriminant is

\[
C_1^2-4C_2C_0
=-384abD^2S^4R(3a^2-2ab+3b^2).
\]

For unequal masses this is strictly negative, so \(\mathcal N(x)>0\) for every real \(x\). Hence \(P<0\) for every allowed \(\nu,F_1,F_2\). If \(a=b\), \(\mathcal N(x)=48a^6(4x-1)^2\), and equality is possible only at

\[
a=b,\qquad \nu^2=\frac14,\qquad F_1=F_2=0.
\]

This proves the nonpositive sign under the weighted scale equation. For equal-sign heavy Majorana masses, the scalar and fermion inverse-mass coefficients in the earlier note are already separately negative, so no analogous condition is necessary within that two-field setting.

## Interpretation and limit

In a conformal critical description where \(\Lambda\propto Q\), evaluating the first correction at the leading stationary saddle transfers this sign to its inverse-charge contribution. Stationarity also justifies not separately adding first-order changes of the auxiliary variables or the mass scale. This remains a contribution from a specified block: other light sectors, matching terms, and independently sourced blocks must be included in a full spectrum calculation.

The local winding-three model has \(M=2g|\Phi|^2\). Varying its modulus also varies the tree charge energy, so its mass is not a source-free independent critical variable. The theorem therefore does not contradict that model's positive loop contribution. It identifies a condition a proposed critical completion may impose which would change the matching result.

Nor may one apply the theorem separately to several blocks when only the sum of their leading mass derivatives vanishes. Sharing a scale, having off-diagonal scalar shifts, or changing the mixing generator with the mass ratios requires a new argument. These distinctions are relevant to the proposed polynomial mass chain and its critical variants.

## Reproduction

Run `uv run work/critical-mass-stationarity.py` from this unit. The script verifies the constrained quadratic decomposition, discriminant, equal-shift identity and equality case algebraically. The determinant formulas and the physical stationarity assumptions are stated above; the calculation does not establish those assumptions for every CFT.
