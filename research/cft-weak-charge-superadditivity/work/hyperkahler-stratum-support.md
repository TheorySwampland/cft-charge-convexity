# Flavor speed across a quotient stratum

Status: a finite-dimensional continuity lemma and a flow-completeness statement supporting the extension from smooth links to flat hyperkähler quotients with orbit-type singularities. The continuity proof below uses only a compact orthogonal gauge action and a commuting linear flavor generator. It does not assume a smooth quotient or a constant orbit dimension.

## Projected norm

Let a compact Lie group \(G\) act orthogonally on a finite-dimensional real inner-product space \(V\). Let \(F\) be a skew-adjoint linear map commuting with the whole \(G\)-action. Define

\[
h(v)=\min_{A\in\mathfrak g}\|Fv-Av\|^2
=\operatorname{dist}(Fv,\mathfrak g v)^2.
\tag{1}
\]

The minimum is attained because \(\mathfrak g v\) is a finite-dimensional linear subspace. The function is \(G\)-invariant. On a zero-level hyperkähler quotient, it is the squared norm of the induced flavor Killing field on each smooth orbit-type stratum.

Even without the commutation assumption, the infimum expression makes \(h\) upper semicontinuous: it is the infimum over \(A\) of continuous functions. Thus a maximum exists on a compact invariant level set. Commutation gives the stronger conclusion needed for continuous passage across singular orbit types.

**Lemma.** Under the stated commutation assumption, \(h\) is continuous on \(V\), hence descends continuously to \(V/G\) and to any invariant closed subset of that quotient.

## Proof at an orbit-dimension drop

Fix \(v_0\). Write \(H=G_{v_0}\), \(\mathfrak h=\operatorname{Lie}H\), and choose an \(\operatorname{Ad}H\)-invariant orthogonal complement \(\mathfrak m\) in \(\mathfrak g\). Put

\[
N_0=(\mathfrak g v_0)^\perp.
\]

The normal space \(N_0\) is \(H\)-invariant. Every sufficiently nearby orbit has a representative \(v=v_0+\delta\), with \(\delta\in N_0\) and \(\delta\to0\). For a direct construction, minimize \(\|gv-v_0\|\) over compact \(G\). Differentiation in a gauge direction gives \(\langle\delta,Av_0\rangle=0\), since \(\langle\delta,A\delta\rangle=0\).

The linear map

\[
T_{\mathfrak m}(v):\mathfrak m\longrightarrow V,
\qquad A\longmapsto Av
\]

is injective at \(v_0\), so its Gram matrix stays invertible nearby. The orthogonal projector \(P(v)\) onto \(\mathfrak m v\) is therefore smooth in a neighborhood of \(v_0\), even if the full gauge-orbit rank changes. In particular,

\[
\|P(v)-P(v_0)\|=O(\|\delta\|).
\]

Set

\[
w(v)=(I-P(v))Fv,\qquad w_0=w(v_0).
\]

Then \(w(v)=w_0+O(\|\delta\|)\). Because \(F\) commutes with \(H\), the vector \(Fv_0\) is \(H\)-fixed. The vertical space \(\mathfrak g v_0\) is \(H\)-invariant, so its orthogonal projection preserves fixed vectors. Hence \(w_0\) is also \(H\)-fixed:

\[
Aw_0=0\qquad(A\in\mathfrak h).
\tag{2}
\]

The remaining gauge directions at \(v\) are \(A\delta\) for \(A\in\mathfrak h\). Since \(\delta\in N_0\) and \(N_0\) is \(H\)-invariant, these vectors belong to \(N_0\). Their part orthogonal to \(\mathfrak m v\) spans

\[
U(v)=(I-P(v))\mathfrak h\delta.
\]

For \(u=(I-P(v))A\delta\), the smooth-projector estimate gives

\[
\|u\|\ge(1-O(\|\delta\|))\|A\delta\|.
\tag{3}
\]

Also, since \(w(v)\perp\mathfrak m v\) and (2) holds,

\[
\begin{aligned}
\langle w(v),u\rangle
&=\langle w(v),A\delta\rangle\\
&=\langle w(v)-w_0,A\delta\rangle,
\end{aligned}
\]

so

\[
|\langle w(v),u\rangle|
\le O(\|\delta\|)\|A\delta\|.
\tag{4}
\]

Equations (3)–(4) uniformly bound the projection of \(w(v)\) onto \(U(v)\) by \(O(\|\delta\|)\), independently of the dimension of \(U(v)\) or additional degenerations inside it. Since

\[
\mathfrak g v=\mathfrak m v\mathbin{\oplus^\perp}U(v),
\]

equation (1) becomes

\[
h(v)=\|w(v)\|^2-\|P_{U(v)}w(v)\|^2
=\|w_0\|^2+O(\|\delta\|).
\]

But \(\|w_0\|^2=h(v_0)\). This proves continuity along the chosen representatives and, by \(G\)-invariance, along the original sequence. A continuous invariant function descends continuously to the quotient topology. ∎

No inverse of the full rank-changing gauge Gram matrix was used. The only inverted block is the uniformly nonsingular map from \(\mathfrak m\), while newly appearing vertical directions have a vanishing overlap with the limiting horizontal flavor velocity.

## Why commutation matters

Projection onto a rank-changing vertical space is not automatically continuous. Let \(G=SO(2)\) rotate the \(xy\)-plane of \(\mathbb R^3\), and let \(F(x,y,z)=(z,0,-x)\), the rotation generator in the \(xz\)-plane. At \(v_0=(0,0,1)\), the gauge orbit is a point and \(h(v_0)=1\). At \(v_t=(0,t,1)\), with \(t\ne0\), the vector \(Fv_t=(1,0,0)\) lies in the gauge tangent line, so \(h(v_t)=0\).

This is an upward jump consistent with upper semicontinuity. Here \(F\) does not commute with \(G\), so it does not define the residual flavor symmetry used in the hyperkähler problem. The example shows why the common-generator hypothesis belongs in the continuity proof.

## Hyperkähler stratum and complete flow

Now let \(V=\mathbb H^n\), with \(G\) preserving the flat hyperkähler structure, and let the flavor circle commute with \(G\) and all three complex structures. The zero-level quotient is partitioned into smooth hyperkähler orbit-type strata. For each chosen complex structure \(I_a\), the finite-dimensional linear setting has the affine Kempf–Ness description

\[
X=\mu_G^{-1}(0)/G
\cong\mu_{G,\mathbb C}^{-1}(0)//G_{\mathbb C}.
\]

The compact and complex stabilizer-type partitions agree, with compatible stratum complex structures. These facts are stated in [Mayrand, arXiv:1807.05992v2, Theorem 1.1, Theorem 2.18 and section 4.2](https://arxiv.org/html/1807.05992v2).

The linear complexified flavor action commutes with \(G_{\mathbb C}\). Its invertible finite-time transformations map closed gauge orbits to closed gauge orbits and preserve their stabilizer groups. The induced action therefore preserves each connected orbit-type stratum for every finite real flow time. It fixes the cone apex and cannot map a nonzero quotient point to the apex at finite time.

Let \(\varphi_t\) be the real subgroup with infinitesimal generator \(-I_a k\) on the quotient. It commutes with positive cone scaling. On the unit link, define

\[
\Phi_t(x)=\rho(\varphi_t x)^{-1}\varphi_t x.
\]

This exists for every finite \(t\in\mathbb R\), is a group of transformations, and preserves orbit type. Its vector field on every smooth stratum is

\[
Z_a=-I_a k-2\mu_aE=\operatorname{grad}_L\mu_a,
\qquad \mu_a=\frac12\langle k,I_aE\rangle.
\]

The equality follows by subtracting the radial derivative of the degree-two cone moment map. Thus this specific stratum gradient flow is complete even though the stratum itself need not be metrically complete. A compact-limit point as \(t\to\pm\infty\) may lie in a smaller stratum; finite-time stratum preservation does not exclude that asymptotic behavior.

The cone radius and moment maps are continuous quotient functions. The lemma above supplies continuity of \(h\) as well. For a maximum-preserving flow it would already suffice to use upper semicontinuity: if \(h(x_t)=M=\max_Lh\) and \(x_{t_j}\to x_\infty\), then \(h(x_\infty)\ge\limsup_jh(x_{t_j})=M\), hence equality. These facts supply the singular-limit step, rather than assuming that a maximizing trajectory stays in a complete smooth stratum.
