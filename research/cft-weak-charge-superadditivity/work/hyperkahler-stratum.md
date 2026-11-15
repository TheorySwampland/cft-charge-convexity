# Aligned maximum across quotient strata

Status: an extension of the smooth-link maximum theorem to finite-dimensional linear hyperkähler quotients by compact groups, including nonabelian groups and nonprincipal orbit-type strata. The normalized complexified flavor flow is complete even when an individual stratum is metrically incomplete. This supplies an aligned maximizing point and identifies the classical projected slope with a protected-ring slope. It still does not supply a lower bound on the complete CFT spectrum. The derivation remains pending external review.

## Quotient and theorem

Let \(V\cong\mathbb H^n\) be a finite-dimensional quaternionic Hermitian representation of a compact group \(G\). Let \(\boldsymbol\nu\) be its quadratic hyperkähler moment map and put

\[
X=V\mathbin{///}_0G=\boldsymbol\nu^{-1}(0)/G,
\qquad
L=(\boldsymbol\nu^{-1}(0)\cap S(V))/G.
\]

Assume that \(L\) is nonempty. It is compact, although generally stratified. Let a linear tri-holomorphic flavor circle commute with \(G\), and write its skew-adjoint generator as \(F\). On the orbit-type stratum through \([v]\), its Killing norm is

\[
\boxed{h([v])=\min_{A\in\mathfrak g}\|(F-A)v\|^2,\qquad \|v\|=1.}
\tag{1}
\]

The formula is the norm of the horizontal projection of \(Fv\). Stabilizers need not be discrete. Assume \(M:=\max_Lh>0\), so the flavor action is nontrivial on the quotient.

**Theorem.** There is a point \(p_*\) in some orbit-type stratum of \(L\), possibly a nonprincipal one, such that

\[
\boxed{k(p_*)=\sqrt M\,I_aE(p_*).}
\tag{2}
\]

Here \(E\) and \(I_a\) are the homothety and complex structure on that stratum. The statement holds for any chosen axis \(a\), with the positive sign obtained if necessary by an \(SU(2)\) rotation. In particular,

\[
\boxed{\max_L|k|^2=4\max_L|\boldsymbol\mu|^2,}
\]

where \(\boldsymbol\mu\) is the flavor moment map restricted to the unit link. No assumption that the maximum lies on the principal stratum is needed.

## Norm and moment map at a singular point

The expression in (1) is independent of the representative because \(F\) commutes with \(G\). It is bounded by \(\|F\|_{\rm op}^2\). For each fixed \(A\), its value is continuous in \(v\); taking the infimum proves upper semicontinuity. Upper semicontinuity descends to the compact quotient and guarantees that \(M\) is attained. The stronger continuity statement is proved separately in [the slice-support note](hyperkahler-stratum-support.md), but is unnecessary for the limiting argument below.

The quotient moment maps are the continuous functions

\[
\mu_a([v])=\frac12\langle Fv,I_av\rangle.
\tag{3}
\]

Subtracting a vertical vector \(Av\) does not change (3), because the gauge moment map vanishes. Likewise \(I_av\) is horizontal on \(\boldsymbol\nu=0\), has unit norm on the link, and represents \(I_aE\). It follows at every orbit-type point that

\[
4|\boldsymbol\mu|^2\le h.
\tag{4}
\]

These statements do not require a continuous tangent bundle across different strata. The norm and moment values are defined from the common ambient representation, while their tangent interpretation is made on each stratum separately.

## Complete complexified flow

Each orbit-type piece of \(X\) is a smooth hyperkähler manifold, with the complex structures induced by reduction. In a fixed complex structure \(I_a\), the affine Kempf–Ness identification is

\[
X\cong\nu_{\mathbb C}^{-1}(0)\mathbin{//}G_{\mathbb C}.
\tag{5}
\]

Compact and complex orbit-type partitions agree, with compatible complex structures on their pieces. These facts, including the linear quotient identification, are provided by [Mayrand, Theorem 1.1, Theorem 2.18, and section 4.2](https://arxiv.org/html/1807.05992#S4.SS2).

The flavor circle complexifies to a linear \(\mathbb C^*\) action preserving \(\nu_{\mathbb C}^{-1}(0)\) and commuting with \(G_{\mathbb C}\). It therefore acts by automorphisms of the affine quotient. It sends a closed \(G_{\mathbb C}\) orbit to a closed orbit and preserves its stabilizer subgroup. Consequently its connected real one-parameter subgroup preserves each connected orbit-type stratum at every finite time.

Let \(\psi_t\) be the real subgroup whose infinitesimal generator on a stratum is \(-I_ak\). This is the cone gradient of \(\mu_a\) in the sign convention (3). The action is defined for all finite \(t\), fixes the apex, and is invertible; a nonzero quotient point therefore cannot reach the apex at finite time.

The quotient radius \(r([v])=\|v\|\), evaluated on a zero-moment representative, is continuous and positive away from the apex. The normalized flow

\[
\phi_t(p)=r(\psi_t(p))^{-1}\psi_t(p),\qquad p\in L,
\tag{6}
\]

is consequently defined for every finite real \(t\). Both the complexified action and dilation preserve the orbit type, so (6) stays in the starting stratum. Differentiating within that stratum gives

\[
\dot\phi_t=Z_a(\phi_t),\qquad
Z_a=-I_ak-2\mu_aE=\nabla_L\mu_a.
\tag{7}
\]

Thus the moment-gradient flow is complete even though the stratum link itself need not be compact or complete in its intrinsic metric. This is the point that cannot be inferred merely from smoothness of a stratum.

## Maximum propagation and the limiting stratum

Choose a global maximizer \(p\in L\), and let \(S\) be its orbit-type stratum. The local hyperkähler identity from [the smooth proof](hyperkahler-maximizer.md#a-subharmonicity-identity) applies on \(S\cap L\):

\[
\sum_b\operatorname{Hess}h(Z_b,Z_b)
+4\sum_b\mu_bZ_bh
=\frac32|\nabla h|^2\ge0.
\tag{8}
\]

Bony's maximum-propagation theorem is local, so it applies on this possibly noncompact stratum. It keeps the maximum value \(M\) along every finite segment of the complete flow (7). There is no need to apply a differential operator directly at a singular boundary point. The propagation theorem used is [Bony, Proposition 3.1 and Theorem 3.1](https://www.numdam.org/article/AIF_1969__19_1_277_0.pdf).

Along that flow, the moment identity gives

\[
\frac{d\mu_a}{dt}=M-4\mu_a^2.
\tag{9}
\]

If the initial point is not aligned, \(|\mu_a|<\sqrt M/2\), and hence \(\mu_a(t)\to\sqrt M/2\) as \(t\to\infty\). By compactness of the full link, a sequence \(\phi_{t_j}(p)\) converges to some \(p_*\in L\). This limit may lie in a smaller stratum. Upper semicontinuity and maximality give

\[
h(p_*)\ge\limsup_jh(\phi_{t_j}(p))=M,
\qquad h(p_*)\le M,
\]

so \(h(p_*)=M\). Continuity of the moment map gives \(\mu_a(p_*)=\sqrt M/2\). The pointwise inequality (4) then saturates in the tangent metric of the new stratum, proving (2).

If the starting point is positively aligned, the conclusion is immediate. If it is negatively aligned with the chosen axis, its gradient flow is stationary; an \(SU(2)\) half-turn reverses that axis and gives positive alignment. The right quaternionic \(SU(2)\) action preserves the zero gauge moment level and the flavor norm, including on singular strata.

This proves the extension. The limiting point is allowed to leave the starting stratum only at infinite time, where the ambient quotient topology, upper semicontinuity, and continuous moment maps replace differential arguments.

## The protected slope is determined by the graded ring

The affine quotient in (5) has a positively graded coordinate ring, with degree \(\ell\) inherited from linear scaling on \(V\). Let \(f\) be a nonzero homogeneous flavor eigenfunction, of degree \(\ell>0\) and integer flavor weight \(q_f\). For the normalized flow (7), holomorphicity gives

\[
\frac{d}{dt}f(\phi_t(p))
=\bigl(q_f-2\ell\mu_a(\phi_t(p))\bigr)
f(\phi_t(p)).
\tag{10}
\]

Since \(|\mu_a|\le\sqrt M/2\), a weight \(q_f>\ell\sqrt M\) would make \(|f|\) grow exponentially along every such trajectory starting where \(f\ne0\). This contradicts its boundedness on the compact full link. Reversing the flavor generator treats negative weights. Therefore

\[
\frac{|q_f|}{\ell}\le\sqrt M.
\tag{11}
\]

Conversely, invariant polynomials separate the nonzero affine point \(p_*\) from the apex. Decompose one such polynomial into homogeneous flavor eigenfunctions, and choose a positive-degree component nonzero at \(p_*\). The aligned tangent relation, or its horizontal lift to \(V\), gives

\[
q_f=\ell\sqrt M.
\tag{12}
\]

Gauge invariance removes the vertical part of the lift, so this reasoning is valid even when \(p_*\) is singular. The chosen function is nonnilpotent because its value at \(p_*\) is nonzero. Hence

\[
\boxed{\sqrt M
=\max_{f\ne0\ {m homogeneous\ eigenfunction}}
\frac{|q_f|}{\deg f}.}
\tag{13}
\]

For a finite homogeneous flavor-eigenfunction generating set of the reduced affine ring, the maximum in (13) is already the maximum generator ratio. Every homogeneous monomial has a degree-weight ratio bounded by that maximum, and relations cannot create an existing weight outside that bound.

When this coordinate ring is identified with a CFT Higgs chiral ring, its protected dimensions are \(\Delta_f=m_d\deg f\), with \(m_d=(d-2)/2\). The minimal protected slope is therefore

\[
\min\frac{\Delta_f}{|q_f|}=\frac{m_d}{\sqrt M},
\]

which equals the classical projected cone slope. Powers of the function in (12) furnish an exact protected lattice at that slope. This remains an upper bound on the full charge minimum; the flavor generator does not enter the superconformal lower bound in the same way as an R-generator.

## A nonprincipal point in conformal SQCD

An explicit example occurs in four-dimensional \(\mathcal N=2\) \(SU(3)\) gauge theory with six fundamental hypermultiplets. Its Higgs branch is a nonabelian linear hyperkähler quotient; the classical Higgs-branch geometry is protected by the standard nonrenormalization argument. The quotient description and conformal theory are discussed in [Argyres–Plesser–Seiberg, section 3](https://arxiv.org/html/hep-th/9603042), and [Gaiotto–Neitzke–Tachikawa](https://arxiv.org/abs/0810.4541).

Write \(Q\) as a \(3\times6\) matrix and \(\widetilde Q\) as a \(6\times3\) matrix. Choose flavor weights

\[
b=(1,-1,0,0,0,0),
\]

with opposite weights on \(\widetilde Q\). At unit ambient radius take only

\[
Q_{1,1}=\frac1{\sqrt2},\qquad
\widetilde Q_{2,1}=\frac1{\sqrt2}
\]

nonzero. Both the real gauge moment map and the complex gauge moment map vanish:

\[
QQ^\dagger-\widetilde Q^\dagger\widetilde Q=0,
\qquad Q\widetilde Q=0.
\]

The stabilizer contains the lower-color \(SU(2)\), so this is a nonprincipal orbit-type point. Both occupied complex coordinates have flavor weight \(+1\); the flavor vector is already horizontal and equals \(I_3E\). Since every ambient flavor weight has absolute value at most one, (1) gives \(h\le1\) everywhere. This nonprincipal point therefore attains the global maximum \(M=1\).

The gauge-invariant meson

\[
f=(\widetilde Q Q)_{2,1}
\]

has degree two, flavor charge two, and nonzero value \(1/2\) at the point. Its protected four-dimensional dimension is two, so its powers supply \(\Delta_{\min}(2n)\le2n\). The circle is faithful on the full local algebra because other mesons have charge one. The unbroken gauge sector at the nonprincipal point is precisely why a smooth sigma-model fluctuation calculation there must include extra light degrees of freedom; the protected polynomial statement does not discard them.

The explicit moment, stabilizer, horizontality, and charge calculations are reproduced by [hyperkahler-stratum.py](hyperkahler-stratum.py). Running `uv run work/hyperkahler-stratum.py` from this unit completed successfully. The example illustrates the theorem at a nonprincipal stratum; it does not prove the reverse spectral inequality \(\Delta_{\min}(2n)\ge2n\). A separate [four-dimensional \(\mathcal N=4\) Yang–Mills application](hyperkahler-stratum-n4.md) does obtain a full-spectrum lower bound for every allowed closed R-circle, using its larger superconformal algebra.

## Scope

The proof covers finite-dimensional zero-level linear hyperkähler quotients by compact groups, provided the flavor circle lifts to a commuting linear tri-holomorphic action. It does not assume that all quotient strata have complete induced metrics, and it does not require an aligned point in the principal stratum.

A general singular hyperkähler cone without this quotient presentation would need analogous global control of the complexified flavor flow and its topology. Nonzero FI parameters destroy the conical setup. An R-containing circle need not be tri-holomorphic. These cases are not included.

For the stated quotient class, singular orbit-type boundaries do not rescue an everywhere-nonaligned projected maximum. The missing step toward the full conjecture remains spectral: protected towers and the classical leading metric do not exclude lower unprotected states or other charge phases.
