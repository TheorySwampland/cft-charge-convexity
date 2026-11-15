# Critical branch protection and time-reversal anomaly

The nonzero critical root found at trial 5 has a stronger local protection mechanism than cancellation of its leading vector determinant. In the eighteen-dimensional active Hubbard space, a time-reversal symmetry has ten even scalar directions and eight odd directions. The computed normal Hessian has rank sixteen. Consequently its supersymmetric gap equations define a locally two-dimensional fixed locus, and every sufficiently small symmetry-preserving correction retains that locus. A potential for the resulting two light real superfields is forbidden exactly. This statement does not establish the finite-\(N\) critical theory or bound the corrections needed to reach it.

The starting RG zero, gap solution, and full Hessian are recorded in [critical fixed point](critical-fixed-point.md) and [critical moduli](critical-moduli.md). This note does not repeat either numerical search.

## Real-component convention

The [quartic-channel convention](quartic-channel.md#actual-symmetry) specifies transformations on real field components. Thus \(\mathsf C\) acts by ordinary conjugation on each complex scalar, and the stated \(\mathsf T\) acts by conjugation and block exchange on the vectors. On the charged critical scalar,

\[
\mathsf T:(\operatorname{Re}\Phi,\operatorname{Im}\Phi)
\longmapsto(\operatorname{Re}\Phi,-\operatorname{Im}\Phi).
\]

Define the equally exact antiunitary symmetry \(\mathsf S=\mathsf C\mathsf T\). It acts by plain block exchange on the vector scalars and fixes both real components of \(\Phi\). This real-component statement avoids an ambiguity in writing an antiunitary operator transformation solely in complex notation.

In three-dimensional \(\mathcal N=1\) supersymmetry the real superpotential is odd under the time-reversal action. The superspace selection rule and its application to exact moduli are explained in [Gaiotto, Komargodski, and Wu, section 2](https://arxiv.org/html/1804.02018#S2). Since the action is \(\mathsf C\)-even, it is odd under both \(\mathsf T\) and \(\mathsf S\).

## Local regular-value argument

Let \(E\) exchange the two ten-dimensional bilinear blocks. The invariant quartic matrix obeys

\[
EG_0E=-G_0.
\]

Since a Hubbard field multiplies its vector bilinear in the superpotential, its \(\mathsf S\) action is \(\sigma\mapsto-E\sigma\). The nonzero spectrum of the real symmetric \(G_0\) occurs in opposite pairs. On its rank-sixteen image at trial 5, the \(E\)-even and \(E\)-odd dimensions are therefore eight each. The two critical charged Hubbard components lie in the \(E\)-odd image of \(P\), so they are both \(\mathsf S\)-even. The active source space

\[
\mathcal A=\operatorname{Im}G_0\oplus\operatorname{Im}P
\]

has the scalar parity split

\[
\boxed{\dim\mathcal A_{\mathsf S,+}=10,
\qquad\dim\mathcal A_{\mathsf S,-}=8.}
\]

Write the even coordinates as \(x\in\mathbb R^{10}\) and the odd coordinates as \(y\in\mathbb R^8\). Any smooth local superpotential respecting this symmetry has

\[
W(x,-y)=-W(x,y),\qquad
W(x,y)=\sum_{a=1}^{8}y_aF_a(x)+O(|y|^3).
\]

At \(y=0\), the even-field equations \(\partial_xW=0\) hold identically. The odd-field equations reduce to eight real equations,

\[
F(x)=0.
\]

At a solution, the Hessian has the off-diagonal form

\[
W''\big|_{y=0}=
\begin{pmatrix}
0&(DF)^T\\
DF&0
\end{pmatrix}.
\]

The recorded full auxiliary Hessian at trial 5 has rank sixteen, so \(DF\) has rank eight. The regular-value theorem gives a locally two-dimensional smooth supersymmetric locus contained in the \(\mathsf S\)-fixed subspace. This proves more than the identity \(W(x,0)=0\): it includes all equations normal to that subspace.

Every sufficiently small smooth symmetry-preserving correction to \(W\) retains the rank condition and a nearby zero of \(F\), after solving for eight transverse even coordinates in terms of the remaining two. The eight odd coordinates stay zero. The vector mass gap and the sixteen nonzero auxiliary masses are open conditions, so they also persist under sufficiently small corrections. The leading calculation gives a nonzero quantitative margin: the smallest nonzero absolute eigenvalue of the normalized auxiliary Hessian is approximately \(0.02087647\). No bound on the exact finite-\(N\) correction has been established, so this number is not yet a numerical lower bound on an admissible \(N\).

This mechanism applies order by order in a controlled \(1/N\) expansion and also to sufficiently small nonperturbative corrections that obey the same local symmetry. No independent tuning of a modulus potential is required after such a continuation. A failure of the continuation must instead involve loss of the required critical theory, loss of the gap or regularity, a different realization of the symmetry, or additional low-energy degrees of freedom.

## Exact local selection rule

Once the transverse multiplets are integrated out locally, both remaining real scalar coordinates are \(\mathsf S\)-even. Their derivative-free real superpotential must therefore obey

\[
W_{\rm light}=-W_{\rm light},
\qquad\boxed{W_{\rm light}=0.}
\]

The same conclusion follows using only the original \(\mathsf T\) and the compact circle: write the light charged coordinate as \(\phi=re^{i\vartheta}\). The circle forces a single-valued local potential to depend only on \(r\), while \(\mathsf T\) fixes \(r\) and the superpotential is odd. This forbids arbitrary radial functions, not merely analytic polynomials. The radial and angular kinetic coefficients can still renormalize, and this argument does not fix the scaling dimension of \(\phi\).

A small symmetry-preserving deformation cannot lift this regular branch through a generated superpotential term. However, a statement that an arbitrary strongly coupled theory has a two-field Wilsonian description is an additional assumption. In particular, the familiar nonperturbative counterexample in [Gaiotto, Komargodski, and Wu, section 6](https://arxiv.org/html/1804.02018#S6) retains an unbroken gauge sector that subsequently breaks supersymmetry; its low-energy theory is not just the apparently flat mesons. Here the computed gapped vector spectrum and full auxiliary Hessian address that issue at leading order, but do not constitute a nonperturbative finite-\(N\) construction.

Spontaneous time-reversal breaking is another possible way to evade the two-field argument: two heavy-sector branches could be exchanged by the symmetry and have opposite nonzero effective superpotentials. Such a situation is absent in the local continuation of the present regular symmetry-fixed saddle. Establishing that no separate symmetry-breaking phase controls the full theory is a global question, distinct from the existence of this local supersymmetric branch.

## Pure time-reversal anomaly

For a Pin\(^+\) time reversal with square \((-1)^F\), each real Majorana fermion contributes its transformation sign to the \(\mathbb Z_{16}\) index. In the supersymmetry convention where an even scalar has the negative Majorana sign, the index is the number of odd real scalars minus the number of even real scalars, modulo sixteen. Reversing the overall fermionic convention reverses every displayed index. The fermionic index and its supersymmetric parity assignment are reviewed in [Razamat and Tong, section IV](https://arxiv.org/abs/2009.05037).

For the specified original \(\mathsf T\), every exchanged vector pair has equal even and odd multiplicities. The charged critical scalar also has one component of each parity. Thus its pure Pin\(^+\) index is

\[
\nu_{\mathsf T}=0.
\]

For \(\mathsf S=\mathsf C\mathsf T\), the exchanged vector sectors still cancel, but the two components of \(\Phi\) are both even. The minimal vector-plus-critical-scalar description therefore has

\[
\boxed{\nu_{\mathsf S}=-2\pmod{16}.}
\]

The sixteen active noncritical Hubbard directions split into eight opposite-parity pairs and do not change this difference. The two massless modulus fermions on the branch have precisely the same \(\nu_{\mathsf S}=-2\), while their original-\(\mathsf T\) signs cancel. Thus the desired two-field low-energy sector matches both pure time-reversal indices. The nonzero \(\mathsf S\) anomaly is not an inconsistency and does not force an extra light sector. It is an obstruction to a completely trivial, symmetry-preserving gapped endpoint, not to the local CFT or the massless moduli theory.

These are pure Pin\(^+\) indices. They do not claim a complete bordism classification including independent flavor backgrounds, the circle, or the residual \(\mathbb Z_2\).

## Circle contact term

There are \(2N\) vector Dirac fermions of charge three and \(2N\) of charge one. A canonical charged Hubbard completion adds one Dirac fermion of charge two. On an oriented spin manifold, the fractional circle Chern–Simons contact term is consequently

\[
\kappa_{UU}=-\frac12\sum_jq_j^2\pmod1
=-(10N+2)\pmod1=0.
\]

The standard contact-term formula and its integer counterterm ambiguity are developed in [Closset, Dumitrescu, Festuccia, Komargodski, and Seiberg](https://arxiv.org/abs/1206.5218). Additional local auxiliary fields can be introduced in massive symmetry-paired representations and do not alter this fractional class. This calculation excludes the elementary half-integral circle parity anomaly; it does not assert that every possible mixed anomaly vanishes.

In any event, a background-field 't Hooft anomaly does not permit a forbidden flat-space radial superpotential. The local selection rule is applied at vanishing background field and curvature. Anomaly matching and possible background response terms must be treated separately from a potential that would lift constant moduli.

## Finite-rank implication

The computed rank and symmetry assignments provide a specific conditional persistence statement: if the nonzero RG zero admits a sufficiently smooth finite-\(N\) continuation with the computed gapped local sector, it has a nearby supersymmetric branch with exactly two real light multiplets, and symmetry forbids its local superpotential to all orders. There is no additional perturbative lifting coefficient to calculate or tune. The open issue is the existence and control of that finite-\(N\) continuation, together with global phase dominance and the charged sphere spectrum. Neither the anomaly match nor the regular-value argument resolves those questions.
