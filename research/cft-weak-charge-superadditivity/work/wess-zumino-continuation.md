# Three-dimensional continuation of the Wess–Zumino candidate

Two new results sharpen the [four-field candidate](wess-zumino-candidate.md). First, its symmetry class can be reached by relevant real-superfield flips from a familiar finite-field three-dimensional \(\mathcal N=2\) SCFT, preserving the desired internal circle. Second, a symmetry-closed large-\(N\) extension retaining only two light moduli has a calculable negative inverse-charge term at leading order in a three-dimensional critical saddle. The second result favors superadditivity in that extension. Neither result yet establishes a finite-\(N\) three-dimensional counterexample or the endpoint of the four-field flow.

The calculation in the large-\(N\) section is reproduced by [wess_zumino_extension.py](wess_zumino_extension.py):

```sh
uv run research/cft-weak-charge-superadditivity/work/wess_zumino_extension.py
```

## Relevant deformation from a protected parent

Start with the three-dimensional \(\mathcal N=2\), \(O(3)\) Wess–Zumino model

\[
W_{\rm hol}=\frac g2 Z(P_1^2+P_2^2+P_3^2).
\]

The \(O(N)\) family has localization and bootstrap evidence for its interacting three-dimensional fixed point; the superpotential implies \(\Delta_P=r_P\), \(\Delta_Z=2-2r_P\). See [Chester–Iliesiu–Pufu–Yacoby, arXiv:1511.07552v1, Section 2](https://arxiv.org/html/1511.07552v1#S2). This is a physically well-supported SCFT parent, rather than a constructive axiomatic existence theorem.

Express the parent in \(\mathcal N=1\) superspace with real superpotential \(\operatorname{Re}W_{\rm hol}\), add four free real superfields \(B_0,B_1,B_2,B_3\), and turn on

\[
\delta W=B_0\operatorname{Im}Z+B_1\operatorname{Im}P_1+B_2\operatorname{Im}P_2+B_3\operatorname{Re}P_3.
\]

The coefficients of these terms are relevant mass-type parameters, suppressed in the notation. The resulting constraints leave

\[
A=\operatorname{Re}Z,\quad
X_1=\operatorname{Re}P_1,\quad
X_2=\operatorname{Re}P_2,\quad
Y=\operatorname{Im}P_3,
\]

with restricted cubic superpotential

\[
W_{\rm reduced}=\frac g2 A(X_1^2+X_2^2-Y^2).
\]

This is the \(u=0,\ v=-w\) starting point of the candidate. Subsequent \(\mathcal N=1\) matching and RG flow can generate \(A^3\).

The desired \(U(1)\subset O(3)\), rotating \(P_1,P_2\), survives exactly: assign \((B_1,B_2)\) the same real doublet transformation. The \(P_3\mapsto-P_3\) reflection is preserved as well. Take the two real \(Z\) components to be odd and the \(P_i\) components to be even under the \(\mathcal N=1\) time-reversal assignment; \(B_0\) is then even and \(B_{1,2,3}\) odd. Every superpotential term is odd, and the desired assignment \(A\) odd, \(X_i,Y\) even is inherited.

Relevance of the flips follows directly from protected parent data. Unitarity and the superpotential relation give

\[
\frac12\le r_P\le\frac34,\qquad \frac12\le\Delta_Z\le1.
\]

A free real flip field has dimension \(1/2\); therefore each flip bottom component has dimension at most \(3/2<2\), the \(\mathcal N=1\) superpotential relevance threshold in three dimensions. The classical charged branch is the real slice of the parent quadric \(\sum_i P_i^2=0\).

This construction supplies a finite-field, symmetry-preserving relevant flow in actual \(d=3\). It does not prove that its infrared endpoint is a nontrivial \(\mathcal N=1\) SCFT, identify an epsilon-expansion root, or protect the matching after supersymmetry is reduced. Integrating out the flip pairs justifies the classical restriction and its symmetry class; an exact quantum Kähler metric or real superpotential must not be inferred from holomorphy of the undeformed parent.

## Extension with a large parameter and two moduli

Add \(N\) pairs of real superfields \(Z_i,W_i\), and consider

\[
\begin{aligned}
\mathcal W={}&\frac u6 A^3+\frac v2 A(X_1^2+X_2^2)+\frac w2 AY^2\\
&+\frac a2 A\sum_i Z_i^2+\frac b2 A\sum_i W_i^2
+\lambda Y\sum_i Z_iW_i.
\end{aligned}
\]

All couplings in the beta-function subsection use the same \(4\pi\sqrt\epsilon\) normalization as the earlier note. The diagonal \(O(N)\), the charged \(O(2)\), and the reflection \((Y,Z_i)\mapsto(-Y,-Z_i)\) are preserved. Assign \(A,Z_i\) odd and \(X_1,X_2,Y,W_i\) even under time reversal. These symmetries close the displayed cubic coupling space. The linearly allowed \(A\) deformation must again be tuned.

For \(v>0>w\), \(\lambda\ne0\), the branch

\[
A=Z_i=W_i=0,\qquad v|X|^2+wY^2=0
\]

still has only two real moduli. At a generic branch point every extra pair has fermion masses \(+\lambda Y,-\lambda Y\) and equal positive scalar mass squares. The local time-reversal protection mechanism therefore remains available. In the symmetric subspace \(a=b>0\), together with \(v>0\), no additional *classical charged* flat direction at \(Y=0\) is possible: the \(A\) equation is then a sum of positive squares. This does not classify the exact quantum moduli space.

### Closed beta function

Define

\[
S=u^2+2v^2+w^2+N(a^2+b^2).
\]

Contraction of the same one-loop tensor formula used in the previous note yields

\[
\begin{aligned}
B_u={}&-\frac u2+\frac32uS+2\bigl[u^3+2v^3+w^3+N(a^3+b^3)\bigr],\\
B_v={}&\frac v2\bigl[S+8v^2+4uv-1\bigr],\\
B_w={}&\frac w2\bigl[S+8w^2+4uw-1\bigr]+2N\lambda^2(w+a+b),\\
B_a={}&\frac a2\bigl[S+8a^2+4ua-1\bigr]+2\lambda^2(w+a+b),\\
B_b={}&\frac b2\bigl[S+8b^2+4ub-1\bigr]+2\lambda^2(w+a+b),\\
B_\lambda={}&\lambda\left[-\frac12+(w+a+b)^2+(N+4)\lambda^2\right].
\end{aligned}
\]

Here \(\beta=\epsilon B\). In particular, \(B_a=B_b=2\lambda^2w\) at \(a=b=0\); merely adding \(Y\sum_iZ_iW_i\) to the original model is not RG closed.

The subspace \(a=b=g\) is closed and has a large-\(N\) fixed-point branch with

\[
g\sim\lambda\sim v\sim\frac1{\sqrt{2N}},\qquad
u\sim w\sim-\sqrt{\frac2N}.
\]

For completeness, set \((u,v,w,g,\lambda)=(U,V,W,G,L)/\sqrt N\). The leading equations give \(G^2=L^2=1/2\), \(U=W=-2G\), leaving \(V\) undetermined. In the next-order \(B_g\) equation, the correction to \(G\) obeys \(4G\,G_1=-(4+2V^2)\). Substituting this into the next-order \(B_v\) equation gives \(4V(2V-\sqrt2)=0\), hence the nonzero branch has \(V=G=1/\sqrt2\).

An illustrative numerical solution of these one-loop equations at \(N=100\) is

\[
(u,v,w,g,\lambda)
\simeq(-0.125981008,\ 0.074171434,\ -0.125870682,\ 0.068943749,\ 0.069327511),
\]

with \(v/g\simeq1.075825371\). This establishes a perturbative extension of the candidate, not an epsilon-independent existence theorem.

## Critical saddle directly in three dimensions

There is a useful large-\(N\) critical description that does not substitute \(\epsilon=1\) into the preceding beta functions. In the symmetric subspace, rescale \(A,Y\) so that the putative critical superpotential is

\[
\mathcal W_{\rm crit}
=\frac r2 A|X|^2+\frac A2\sum_i(Z_i^2+W_i^2)+Y\sum_iZ_iW_i,
\qquad r=\frac vg>0.
\]

The vector superfields have dimension \(1/2\) at leading \(N\), while the induced singlets \(A,Y\) have dimension one. Their bare kinetic terms and polynomial cubic self-interactions are irrelevant at this critical saddle. Integrating out the \(N\) vector pairs gives the leading effective action. The singlet propagators are induced by the vector determinant, rather than being discarded.

At \(N=\infty\), \(r\) is marginal at this order. Its finite-\(N\) beta function in *three dimensions* has not been computed here. The epsilon calculation motivates a nonzero branch and \(r\to1\), but cannot establish its three-dimensional survival. The determinant calculation below is conditional on a critical theory with a fixed positive \(r\); its sign result holds for every such \(r\).

### Quantum branch at leading order

The charged branch can also be seen directly in the three-dimensional flat-space determinant. A real massive multiplet with superpotential mass \(m\) contributes

\[
\delta W=-\frac{m|m|}{16\pi}
\]

in the power-divergence-subtracted convention. Its derivative follows from the scalar tadpole: \(\tfrac12(\partial m)\int d^3p/(2\pi)^3(p^2+m^2)^{-1}=-(\partial m)|m|/(8\pi)\). With \(N\) pairs of masses \(m_\pm=A\pm Y\), the critical effective superpotential is therefore

\[
W_{\rm eff}=\frac r2 A\rho^2
-\frac{N}{16\pi}\bigl[(A+Y)|A+Y|+(A-Y)|A-Y|\bigr].
\]

For \(Y=M>0\) and \(|A|<M\), this reduces to

\[
W_{\rm eff}=A\left(\frac r2\rho^2-\frac{NM}{4\pi}\right).
\]

The supersymmetric equations consequently admit

\[
A=0,\qquad \rho^2=\frac{NM}{2\pi r},
\]

with arbitrary positive \(M\) and the phase of \(X\). This explicitly produces two moduli in the leading three-dimensional critical description. It replaces the bare classical relation involving the irrelevant \(AY^2\) term; simply dropping that term without retaining the vector determinant would incorrectly lose the charged branch. As elsewhere, the statement is a leading large-\(N\) saddle result, not a construction of its finite-\(N\) completion.

### Sphere determinant

Work on \(\mathbb R\times S^2\) with unit radius and \(\Omega=4\pi\). On the charged saddle take \(A=0\), \(Y=M>0\), and write \(F\) for the real auxiliary variable entering the common scalar mass square. The two heavy Majorana masses are \(+M,-M\). The \(Y\)-auxiliary variable vanishes on the symmetric saddle. Its absence is consistent with the interchange symmetry of the two heavy towers.

For one pair, the two real conformally coupled scalars and two Majoranas contribute the regulated energy

\[
\mathcal D(M,F)
=\sum_{\ell=0}^{\infty}(2\ell+1)
\sqrt{(\ell+\tfrac12)^2+M^2+F}
-\sum_{n=1}^{\infty}2n\sqrt{n^2+M^2}.
\]

The curvature mass of the leading-order vector scalars is \(1/4\). The spinor spectrum starts at \(n=1\). The sum includes its bosonic and fermionic zero-point factors; there is no additional factor of two to insert. Use the same removal of local power divergences as in the supplied large-charge EFT sources. The massless conformal reference has zero vacuum energy.

To expand the determinant, define

\[
S_\eta(z)=\sum_{k=0}^{\infty}2(k+\eta)\sqrt{(k+\eta)^2+z^2}.
\]

Euler–Maclaurin with Bernoulli polynomials gives

\[
S_\eta(z)
=-\frac23z^3-B_2(\eta)z-\frac{B_4(\eta)}{4z}+O(z^{-3}).
\]

Using \(B_2(1/2)=-1/12\), \(B_2(1)=1/6\), \(B_4(1/2)=7/240\), and \(B_4(1)=-1/30\), one obtains

\[
\mathcal D(M,F)
=M\left(\frac14-F\right)
+\frac{P(F)}{M}+O(M^{-3}),
\qquad
P(F)=-\frac{F^2}{4}+\frac F{24}-\frac1{64}.
\]

This is a controlled large-mass expansion at fixed \(F=O(1)\). Its \(1/M\) term retains the curvature dependence; it is not a flat-space exchange estimate.

### Fixed-charge Legendre transform

Let \(\rho=|X|\). After Legendre transforming the charged free-field kinetic term, the leading large-\(N\) stationary energy functional is

\[
\mathcal E_Q(\rho,M,F)
=\frac{Q^2}{2\Omega\rho^2}
+\Omega\rho^2\left(\frac18+\frac{rF}{2}\right)
+N\mathcal D(M,F).
\]

The auxiliary variable is a saddle variable; the calculation uses stationarity and does not assume minimization in every off-shell direction. The leading equations are

\[
F_0=\frac14,\qquad
\frac{\Omega r\rho_0^2}{2}=NM_0,\qquad
\mu_0^2=\frac14+rF_0=\frac{1+r}{4},\qquad
Q=\Omega\rho_0^2\mu_0.
\]

Consequently,

\[
\mu_0=\frac{\sqrt{1+r}}2,\qquad
M_0=\frac{rQ}{2N\mu_0},\qquad
\Delta_0(Q)=\mu_0Q.
\]

The relation to the two-modulus cone is \(c=1/(1+r)\). Evaluating the first correction on the leading stationary solution is sufficient: all first-order shifts of \(\rho,M,F\) multiply leading stationary derivatives and drop out. Since

\[
P\left(\frac14\right)=-\frac1{48},
\]

the first correction is

\[
\delta\Delta(Q)
=-\frac{N}{48M_0}
=-\frac{N^2\mu_0}{24r\,Q}.
\]

Thus the leading large-\(N\) inverse-charge coefficient is strictly negative for every physical positive \(r\). If \(r=1+O(1/N)\), the coefficient becomes

\[
b=-\frac{\sqrt2}{48}N^2+O(N).
\]

The expansion requires \(Q/N\gg1\), followed within a fixed sufficiently large finite theory if such a fixed point exists. Terms from the next massive determinant coefficient are of order \(N^4/Q^3\); singlet and light-field loops are subleading in \(N\) and can affect the stated \(O(N)\) part of \(b\). A uniform bound on the finite-\(N\) remainder has not been established.

## Consequence and remaining gap

The direct three-dimensional determinant gives a substantive reason to deprioritize this particular extension as a source of a positive \(1/Q\) correction: its leading contribution has the sign required by superadditivity, including the relevant curvature terms. It could instead provide a non-BPS example saturating \(\alpha_0=0\) while satisfying weak superadditivity through a negative subleading term.

The protected-parent flow improves the physical motivation for the original four-field theory, but it does not solve its infrared dynamics. The large-\(N\) extension supplies a controlled conditional saddle and an adverse sign for a counterexample, while leaving the finite-\(N\), strictly three-dimensional RG question open. The remaining useful calculations are the three-dimensional \(1/N\) beta function selecting \(r\), and the analogous higher-derivative matching for the original four-field endpoint if its existence is independently established.
