# Cubic running in the complete quartic channel

Status: exact two-loop, leading-\(1/N\) result for the ten **finite local quartic** couplings, 2026-11-15; pending external review. This calculation supplies a dynamical calibration for the noncommuting resummed problem. It does not obtain the critical charged Hubbard beta function by taking a large coupling in the cubic approximation.

The main artifacts are [quartic_running.py](quartic_running.py), the complete rational coefficient record [quartic-running.json](quartic-running.json), and the analytic [leading-color derivation](quartic-running-derivation.md). Run:

    uv run research/cft-weak-charge-superadditivity/work/quartic_running.py

## Coupling convention

Use the bilinears of [quartic channel](quartic-channel.md):

\[
P=\frac12\sum|\Psi|^2,\quad C=\frac12\sum|\Chi|^2,\quad
U=\frac12\sum\Psi^2,\quad V=\frac12\sum\Chi^2,\quad
W=\sum\Psi\Chi,\quad Z=\sum\Psi\overline\Chi.
\]

The ten coordinates are ordered as \(\mathbf g=(p,q,s,x,u,v,w,z,h,k)\), with

\[
\begin{aligned}
NW_4={}&p(P_+^2-P_-^2)+q(C_+^2-C_-^2)
+s(P_+C_+-P_-C_-)+x(P_+C_--C_+P_-)\\
&+u(|U_+|^2-|U_-|^2)+v(|V_+|^2-|V_-|^2)
+w(|W_+|^2-|W_-|^2)+z(|Z_+|^2-|Z_-|^2)\\
&+h\,\operatorname{Re}(\overline V_+Z_+-\overline V_-Z_-)
+k\,\operatorname{Re}(\overline V_+Z_--\overline Z_+V_-).
\end{aligned}
\]

Here \(N\) counts the real orthogonal flavor index; each \(\Psi\) or \(\Chi\) still has \(N\) complex components. The beta convention is \(\beta=\mu\,d/d\mu\), and \(\widehat\beta=\pi^2N\beta\).

## Normalized matrix implementation

The script provides twenty block-diagonal real symmetric matrices spanning

\[
\operatorname{Sym}(4)_+\oplus\operatorname{Sym}(4)_-,
\qquad \frac12\operatorname{Tr}(T_IT_J)=\delta_{IJ}.
\]

The real and imaginary \(W,Z\) matrices in the channel note are divided by \(\sqrt2\); the other matrices need no rescaling. With \(J_I=\frac12\sum_a v_a^TT_Iv_a\), the invariant matrix \(G(\mathbf g)\) is defined by \(W_4=J^TGJ/N\).

| Helper | Result |
| --- | --- |
| normalized_basis() | Twenty matrices with the stated trace normalization |
| invariant_coupling_matrix(g) | Normalized \(20\times20\) matrix \(G(\mathbf g)\) |
| invariant_coordinates(G) | Ten coordinates of a matrix already in the invariant subspace |
| full_quartic_tensor(G, N) | Full real tensor \(Y\) in \(W=Y_{abcd}\varphi_a\varphi_b\varphi_c\varphi_d/4!\) |
| finite_rank_beta_exact(g, N) | Exact rational cubic \(\pi^2N\beta_{\mathbf g}\), including the subleading \(1/N\) term |
| leading_beta_exact(g) | Exact leading-color coefficient |
| weak_matrix_beta(G) | Analytic Jordan-matrix expression below |
| critical_projector(c, d) | Two real charged critical directions |
| critical_quotient_coordinates(g, c, d) | Eight local coordinates modulo Hubbard shifts, for \(cd\ne0\) |

The floating full-tensor helper accepts a general symmetric matrix on the complete basis. The ten-coordinate projection helpers assume the input or result has the stated symmetries.

### Compact beta formula

Define matrices \(F_I\) on bilinear-index space by

\[
(F_I)_{AB}=\operatorname{Tr}(T_IT_AT_B).
\]

Completeness gives \(\{T_A,T_B\}=\sum_I(F_I)_{AB}T_I\). Put

\[
S=\sum_{A,B}(G^2)_{AB}F_AF_B,\qquad
K_{IJ}=\operatorname{Tr}(GF_IGF_J),\qquad
C_{IJ}=\operatorname{Tr}(G^2F_IGF_J).
\]

All products and traces here are over bilinear indices. The complete leading-color cubic result is

\[
\boxed{
\widehat\beta_G=\frac18\{S+K,G\}+\frac14 C
+O(G^5)+O(N^{-1}).
}
\]

The final remainder means order \(N^{-2}\) in \(\beta_G\). The full ten-coordinate map is specified by this formula and the invariant matrix convention. Its expanded rational polynomials are saved in the JSON record; 123 distinct cubic monomials have at least one nonzero component.

## Real-tensor derivation

The starting two-loop beta function is [Popov, 1907.02440, equation 4.3](https://arxiv.org/html/1907.02440#S4). It consists of four leg terms with \(\gamma_{ab}=Y_{ajkl}Y_{bjkl}/(192\pi^2)\), and six vertex permutations of \(Y_{anom}Y_{bfom}Y_{nfcd}/(32\pi^2)\). The script contracts the full tensor, including off-diagonal anomalous dimensions, rather than inserting the density formula.

For integer \(\mathbf g\), the tensor \(K=NY\) has integer entries. Contractions use integer arrays and become exact rational numbers only after projection. Ten independent tensor components at \(N=2\) define an invertible rational projection; their real-component and flavor labels are retained when changing \(N\).

The [analytic color count](quartic-running-derivation.md) shows that these diagrams have at most one closed vector-index loop. Therefore

\[
\pi^2N\beta_{\mathbf g}=A(\mathbf g)+\frac{B(\mathbf g)}N
\]

exactly at cubic order, and

\[
A=3\,\widehat\beta\big|_{N=3}
-2\,\widehat\beta\big|_{N=2}.
\]

Exact polarization determines every cubic coefficient. Independently, the analytic contraction gives the compact Jordan formula; only five of the 27 vertex-pairing choices carry a closed vector-index loop.

The implementation was checked against a generic point with every channel nonzero, the exact \(N=4\) relation \(4\widehat\beta_{N=4}-3\widehat\beta_{N=3}=A\), additional tensor components outside the projection, the Jordan formula, and the known density restriction. The generic calibration point

\[
\mathbf g=(-2,1,1,-3,1,-1,2,1,-1,1)
\]

gives

\[
\widehat\beta_{\mathbf g}
=\left(
-\frac{75}2,\frac{337}4,\frac{341}4,-\frac{475}4,
\frac{105}2,\frac{13}2,\frac{163}4,\frac{115}4,
-\frac{301}8,\frac{153}8
\right).
\]

These checks cover the cubic tensor result. They do not validate every order of a resummed formula or a critical endpoint.

## Generated charged interaction

Start with density and charge-two local quartics, setting \(u=w=0\). The charge-four source is

\[
\left.\widehat\beta_w\right|_{u=w=0}
=\frac{
3h^2v+6h^2z+k^2v+2k^2z+4v^2z+8vz^2
}{8}.
\]

It is independent of density coordinates at this initial order. Thus the density-plus-charge-two local interaction space is not closed at leading \(1/N\).

For example, take

\[
W_4=\frac{\lambda}{N}
\left(|cV_++dZ_+|^2-|cV_-+dZ_-|^2\right).
\]

Then \(v=\lambda c^2\), \(z=\lambda d^2\), \(h=2\lambda cd\), with all other coordinates zero, and

\[
\boxed{
\widehat\beta_w=2\lambda^3c^2d^2(c^2+2d^2),
\qquad
\widehat\beta_u=0
\quad\text{at the initial point}.
}
\]

Charge six is not directly generated from only density and charge two at this order. Once \(w\) is present, however,

\[
\left.\widehat\beta_u\right|_{u=0}
=\frac12(h^2+k^2)w+4w^2z+4wz^2,
\]

which is generally nonzero. This gives a definite dynamical sequence of generated interactions. It supersedes the earlier open-chain algebra witness for finite local quartics.

At cubic order, \(\widehat\beta_h\) is proportional to \(h\), and \(\widehat\beta_k\) to \(k\). Some smaller special subspaces consequently persist at this order; not every coupling is sourced at every point.

## Source-rank normal

The neutral two-mediator condition is \(\mathcal R=s^2-x^2-4pq=0\). Its derivative is

\[
\widehat\beta_{\mathcal R}
=2s\widehat\beta_s-2x\widehat\beta_x
-4(q\widehat\beta_p+p\widehat\beta_q).
\]

At \((p,q,s,x)=(-2g,g,g,-3g)\), with other channels zero, it is \(-2g^4\), agreeing with [matrix running](matrix-running.md). Adding the finite charge-two interaction with \(c=2,d=1\),

\[
(u,v,w,z,h,k)=(0,4\lambda,0,\lambda,4\lambda,0),
\]

instead gives

\[
\boxed{
\widehat\beta_{\mathcal R}=-2g(g^3-1296\lambda^3),\qquad
\widehat\beta_w=48\lambda^3,\qquad
\widehat\beta_u=0.
}
\]

Charged contributions can change the source-rank normal. A nonzero density-only normal cannot itself rule out a simultaneous fixed point of the coupled model. This is a finite-coupling calibration, not a calculation at the critical \(\Phi\) constraint.

## Critical Hubbard quotient

When the critical field \(\Phi\) is retained without a marginal quadratic superpotential, its equation imposes

\[
K_a=c(V_+-V_-)+d(Z_+-Z_-).
\]

For fixed nonzero \(c,d\), two local quartic directions are redundant under shifts of the Hubbard integration variable,

\[
\Phi\longmapsto
\Phi+\alpha(V_++V_-)+\beta(Z_++Z_-).
\]

These respect the internal circle, charge conjugation and time reversal, and shift the quartic coefficients in the directions

\[
(\delta v,\delta z,\delta h,\delta k)
=(c,0,d,-d)\alpha+(0,d,c,c)\beta.
\]

This is a statement in the critical auxiliary description. A retained microscopic kinetic term also produces derivative interactions under the shift; its irrelevance must be respected in the critical limit.

The ten local directions therefore have an eight-dimensional quotient at the critical channel. One chart for \(cd\ne0\) is

\[
\left(p,q,s,x,u,w,\
h-\frac dc v-\frac cd z,\
k+\frac dc v-\frac cd z\right).
\]

Equivalently, let \(P\) project onto the real and imaginary directions of \(K_a\) in the normalized bilinear space, and \(Q=I-P\). Every allowed \(G\) has \(PGP=0\); the map \(G\mapsto QGQ\) has rank eight on the ten-dimensional invariant space. The script implements this projector and checks both redundant directions.

If \(c/d\) runs, the quotient chart runs with it. Its beta function must include that dependence. The full resummed critical calculation is developed separately by the matrix-RG route; the cubic map above calibrates its noncommuting contractions without replacing its critical propagators.
