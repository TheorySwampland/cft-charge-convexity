# Four-field Wess–Zumino candidate for a vanishing constant term

A four-real-field \(\mathcal N=1\) Wess–Zumino ansatz has three fully interacting real fixed points at one loop in the \(4-\epsilon\) expansion, each with a classical two-real-dimensional branch that breaks an internal \(U(1)\). Two are attractive within the three symmetry-preserving cubic couplings. If one survives as a three-dimensional CFT with the same smooth branch and no extra massless sector, its two-derivative moduli EFT has \(\alpha_0=0\) without an identified exact BPS tower. This is a concrete candidate for studying the remaining subleading term; it is not an established three-dimensional CFT counterexample.

The computation is reproduced by [wess_zumino_candidate.py](wess_zumino_candidate.py):

```sh
uv run research/cft-weak-charge-superadditivity/work/wess_zumino_candidate.py
```

## Model and symmetry

Take real scalar superfields \(A,X_1,X_2,Y\), with canonical kinetic terms, and

\[
W=\kappa\left[\frac u6 A^3+\frac v2 A(X_1^2+X_2^2)+\frac w2 AY^2\right].
\]

The continuous internal circle rotates \(X_1+iX_2\) with charge one and leaves \(A,Y\) neutral. There is an independent reflection \(Y\mapsto-Y\). Assign the discrete R/time-reversal transformation so that \(A\) is odd and \(X_1,X_2,Y\) are even. The superpotential is then odd, as required for a three-dimensional \(\mathcal N=1\) invariant action. The use of such a symmetry to constrain the effective superpotential follows the mechanism discussed in [Gaiotto–Komargodski–Wu, Section 2](https://arxiv.org/html/1804.02018v2#S2), also reviewed in [the supplied moduli-space paper, Appendix B](../input/arxiv-2406.19441v2/source/draft.tex).

Within this symmetry class the three displayed terms exhaust cubic superpotentials. A linear term proportional to \(A\) is also symmetry-allowed and must be tuned when seeking the conformal point. The calculations below concern the cubic coupling space and do not count all relevant deformations.

## Beta function derivation

Use \(W=h_{ijk}\Phi_i\Phi_j\Phi_k/6\), and the one-loop tensor beta function in [Liendo–Rong, arXiv:2107.14515v1, equations 2.1 and 2.2](https://arxiv.org/html/2107.14515v1#S2):

\[
\begin{aligned}
\beta_{ijk}={}&-\frac\epsilon2h_{ijk}
+\frac1{16\pi^2}\left[
\frac12\left(h_{ijm}h_{kpq}h_{mpq}+h_{ikm}h_{jpq}h_{mpq}+h_{jkm}h_{ipq}h_{mpq}\right)
+2h_{imp}h_{jpq}h_{kqm}\right],\\
\gamma_{ij}={}&\frac1{32\pi^2}h_{imn}h_{jmn}.
\end{aligned}
\]

Normalize the dimensionless renormalized tensor couplings by \(h=4\pi\sqrt\epsilon\,\widehat h\), with

\[
\widehat h_{000}=u,\qquad
\widehat h_{011}=\widehat h_{022}=v,\qquad
\widehat h_{033}=w,
\]

and all symmetric permutations understood. Thus \(\kappa=4\pi\sqrt\epsilon\) in this normalized perturbative calculation, with the usual renormalization-scale factor implicit away from four dimensions. Writing \(\beta_u=\epsilon B_u\), and similarly for \(v,w\), contraction of the tensor formula gives

\[
\begin{aligned}
B_u&=\frac12\left(7u^3+6uv^2+3uw^2-u+8v^3+4w^3\right),\\
B_v&=\frac v2\left(u^2+4uv+10v^2+w^2-1\right),\\
B_w&=\frac w2\left(u^2+4uw+2v^2+9w^2-1\right).
\end{aligned}
\]

For nonzero \(v,w\), subtraction gives

\[
\frac{B_v}{v}-\frac{B_w}{w}
=2(v-w)(u+2v+2w).
\]

On the unequal-coupling branch, set \(w=tv\) and choose \(v>0\). The fixed-point equations reduce to

\[
u=-2(1+t)v,\qquad
v^2=\frac1{6+5t^2},\qquad
12t^3+41t^2+42t+12=0.
\]

All three roots are negative and real. Simultaneous sign reversal of \((u,v,w)\) is related by \(A\mapsto-A\), so only the representative with \(v>0\) is listed.

| \(t=w/v\) | \(u\) | \(v\) | \(w\) | Eigenvalue of \(\partial B\) |
| --- | --- | --- | --- | --- |
| \(-1.719062719\) | \(0.315512828\) | \(0.219391730\) | \(-0.377148144\) | \(0.243287231,\ 1,\ 1.321675134\) |
| \(-1.221296872\) | \(0.120647339\) | \(0.272591605\) | \(-0.332915275\) | \(-0.259487699,\ 1,\ 1.027490086\) |
| \(-0.476307076\) | \(-0.392129698\) | \(0.374388960\) | \(-0.178324111\) | \(0.346870283,\ 1,\ 1.769970704\) |

With \(\beta=\mu\,d/d\mu\), positive eigenvalues are attractive toward the IR. This statement is restricted to the symmetry-preserving cubic subspace and leading order in \(\epsilon\). An unstable direction would only require an additional tuning; it would not itself disqualify a fixed point.

The corresponding anomalous dimensions are

\[
\frac{\gamma_A}{\epsilon}=\frac12(u^2+2v^2+w^2),\qquad
\frac{\gamma_X}{\epsilon}=v^2,\qquad
\frac{\gamma_Y}{\epsilon}=w^2.
\]

| \(t\) | \(\gamma_A/\epsilon\) | \(\gamma_X/\epsilon\) | \(\gamma_Y/\epsilon\) |
| --- | --- | --- | --- |
| \(-1.719062719\) | \(0.169027265\) | \(0.048132731\) | \(0.142240723\) |
| \(-1.221296872\) | \(0.137000364\) | \(0.074306183\) | \(0.110832580\) |
| \(-0.476307076\) | \(0.232949687\) | \(0.140167093\) | \(0.031799488\) |

No field is decoupled in this perturbative description. The four-field irreducible classification in Liendo–Rong does not exclude these solutions: the \(O(2)\) representation here is reducible, with two singlets and a doublet. The unequal dimensions provide no sign of a simple elementary-field supersymmetry enhancement at this order; this is not an exclusion of an emergent three-dimensional enhancement.

## Classical branch and local protection

For \(v>0>w\), the F-term equations have the branch

\[
A=0,\qquad v(X_1^2+X_2^2)+wY^2=0.
\]

Each sign of \(Y\) gives a two-dimensional cone away from the common tip. Write \(X_1+iX_2=\rho e^{i\theta}\) and \(Y=\pm\sqrt{-v/w}\,\rho\). At a representative point with \(\theta=0\), the superpotential Hessian is

\[
W_{ij}=\kappa
\begin{pmatrix}
0&v\rho&0&wY\\
v\rho&0&0&0\\
0&0&0&0\\
wY&0&0&0
\end{pmatrix}.
\]

Its eigenvalues are \(+M,-M,0,0\), with

\[
M^2=\kappa^2(v^2\rho^2+w^2Y^2)
=\kappa^2v(v-w)\rho^2>0.
\]

Thus there are two massive real scalar multiplets and two massless real multiplets at a generic classical branch point. The scalar mass squared matrix is \((W_{ij})^2\), giving the same heavy gap. The massive fermions occur with opposite signed masses. In particular their standard one-loop effective-superpotential contributions proportional to \(m|m|\) cancel on the branch.

The stronger local argument uses the discrete symmetry. Every branch point is fixed by time reversal, and both light modulus coordinates are even. If the heavy pair remains gapped and can be integrated out with the symmetry preserved, a derivative-free effective superpotential depending only on these even coordinates must be both even and odd, so it vanishes. This protects the local branch against a potential in that regime. Near the weakly coupled branch, transverse F-term equations can be solved perturbatively because the heavy Hessian is invertible.

This argument does not prove that the branch reaches the origin of an interacting CFT at \(\epsilon=1\), nor that an additional light sector never appears there. It also does not replace an analysis of the complete quantum theory by the classical equation for the cone.

## Time reversal anomaly caveat

The charged pair of Majorana fermions is one charge-one Dirac fermion under the internal \(U(1)\). It has the usual three-dimensional parity anomaly when this circle is coupled to a background gauge field. One must therefore not claim a regulator preserving time reversal and background gauge invariance without the appropriate contact-term or inflow convention. The distinction from an inconsistency in a *dynamical* gauge theory is relevant; the circle here is global. The charge-one dynamical obstruction is stated explicitly in [Gaiotto–Komargodski–Wu, footnote 6](https://arxiv.org/html/1804.02018v2#S3).

The problem does not require global symmetries to have trivial ’t Hooft anomalies. Such an anomaly does not by itself invalidate flat-space Ward identities or the symmetry selection rule for a local scalar potential at zero background field. The opposite signed heavy pair is compatible with retaining the two light multiplets on a time-reversal-invariant branch. A complete nonperturbative construction would nevertheless have to specify and match its background and gravitational contact terms; that analysis is not completed here.

## Conditional vanishing of the constant term

The metric induced on the classical branch is

\[
ds^2=\left(1-\frac vw\right)d\rho^2+\rho^2d\theta^2
=dr^2+c\,r^2d\theta^2,
\qquad c=\frac{w}{w-v}>0.
\]

At the three one-loop roots the tree coefficients are respectively

\[
c\simeq0.632226210,\qquad0.549812539,\qquad0.322634148.
\]

These numbers are not exact three-dimensional EFT coefficients. The more robust observation is geometric: every smooth two-real-dimensional metric cone with an effective circle is locally flat away from its tip, although its cone angle can be nontrivial. If the IR branch contains only these two light real superfields, its two-derivative action can therefore be put in the same form with an unknown positive \(c\).

On the unit \(S^2\), the conformal mass is \(m_3=1/2\). The homogeneous helix has

\[
\dot\theta=\mu=\frac{m_3}{\sqrt c}.
\]

In an orthonormal cone frame, the tangent-fermion connection rotates at rate \(\sqrt c\,\dot\theta\). Its induced chemical potential is consequently

\[
\nu=\sqrt c\,\mu=m_3=\frac12.
\]

The lowest positive spinor energy on the unit \(S^2\) is one, so this two-Majorana block has no filled negative-energy level. The universal boson frequencies are \(\ell\) and \(\ell+1\), and their regulated Casimir contribution vanishes, as does the fermionic contribution below the crossing threshold. Under the stated EFT assumptions, this gives

\[
\Delta_{\min}(Q)=\frac{Q}{2\sqrt c}+\frac{b}{Q}+\cdots,
\qquad \alpha_0=0.
\]

The identification with the *minimum* also requires that this branch dominates the projected charge sector. Classically all charged flat directions in this ansatz belong to the displayed branch; this observation is not an exact spectral dominance proof in the interacting three-dimensional theory. Higher-derivative terms need not respect the additional supersymmetry that a locally flat two-dimensional sigma model has at the two-derivative level. Hence \(\alpha_0=0\) does not establish an exactly linear or BPS tower.

## Tree relaxation and the sign of a correction

There is a simple sign check for the underlying canonical scalar model. It does not compute the three-dimensional fixed-point coefficient \(b\).

Put the canonical theory on a unit sphere, give all four scalars the same positive curvature mass \(m\), and use a homogeneous configuration with \(A=0\). At fixed charge density \(j=Q/\operatorname{Vol}(S^{d-1})\), its energy density is

\[
\mathcal E(\rho,Y)
=\frac{j^2}{2\rho^2}
+\frac{m^2}{2}(\rho^2+Y^2)
+\frac{\kappa^2}{8}(v\rho^2+wY^2)^2.
\]

Restricting exactly to the flat branch gives \(\mathcal E_{\rm branch}=mj/\sqrt c\) after minimizing \(\rho\). Allowing the heavy normal direction to relax instead gives

\[
Y^2=-\frac vw\rho^2-\frac{2m^2}{\kappa^2w^2},
\]

provided the right-hand side is nonnegative. Substitution yields

\[
\mathcal E_{\rm relaxed}(\rho)
=\frac{j^2}{2\rho^2}+\frac{m^2}{2c}\rho^2
-\frac{m^4}{2\kappa^2w^2}.
\]

The radial minimum is at \(\rho^2=j\sqrt c/m\), hence

\[
\mathcal E_{\rm relaxed}
=\frac{mj}{\sqrt c}-\frac{m^4}{2\kappa^2w^2}
<\mathcal E_{\rm branch}.
\]

For sufficiently large \(j\) the solution lies within the branch neighborhood and the heavy \(A\) direction remains stable. More generally, the constrained helix is a trial configuration, so relaxing a healthy massive normal mode can only lower this classical fixed-charge minimum. This calculation supplies adverse evidence against obtaining a *positive* correction by elementary tree exchange alone.

In three dimensions the bare cubic coupling has positive mass dimension. The large-charge limit of this canonical UV Lagrangian at fixed coupling is not the fixed-theory large-charge limit of its proposed IR CFT. Its negative constant must therefore not be identified with either \(\alpha_0\) or \(b/Q\) of that CFT. RG matching, the conformal curvature completion, and quantum effects remain necessary.

## Alternative construction and obstruction

The literature search did not furnish an established finite-rank conformal manifold on which to tune a generic nonflat cone to the desired quadratic data.

* [Aharony–Sharon, arXiv:1905.07146](https://arxiv.org/abs/1905.07146), explicitly finds that the planar marginal couplings of its \(\mathcal N=1\) Chern–Simons matter theories acquire finite-\(N\) beta functions.
* [Bobev–Gautason–van Muiden, arXiv:2111.11461v2, Section 5](https://arxiv.org/html/2111.11461v2#S5), provides holographic \(\mathcal N=1\) conformal-manifold candidates but leaves their survival at finite \(N\) as an open question.
* [Bergshoeff–Cecotti–Samtleben–Sezgin, arXiv:1002.4411](https://arxiv.org/abs/1002.4411), constructs classically superconformal cone sigma-model actions; such an action alone does not establish the quantum CFT required by the problem. The concrete perturbative obstruction is illustrated by [de Carvalho Filho, arXiv:hep-th/9605198](https://arxiv.org/abs/hep-th/9605198): the three-dimensional sigma models studied there, including their supersymmetric extension, require nonrenormalizable counterterms at two loops even when one-loop Ricci-flat finiteness holds. This is not a theorem excluding nonperturbative UV completion or every special cone.
* [Forcella–Zaffaroni, arXiv:0911.2595v2, Section 3.1](https://arxiv.org/html/0911.2595v2#S3.SS1), supplies \(\mathcal N=1\) orientifold quiver candidates with Spin(7) cones, while explicitly anticipating quantum corrections to the moduli geometry. It does not provide the exact metric data needed here.

## Research status

The established result of this note is the one-loop algebraic fixed-point calculation and the conditional two-modulus EFT argument. The candidate is worth following because it removes the need to tune a nonflat cone or a marginal coupling merely to achieve \(\alpha_0=0\). Its main unresolved requirements are:

* Establish that at least one of these specific fixed points persists to a unitary local \(d=3\) CFT at finite field number.
* Establish the smooth charged two-modulus branch of that CFT, its anomaly matching, absence of an extra massless sector, and dominance in the projected charge sector.
* Match the first nonzero subleading fixed-charge coefficient, including curvature-dependent and quantum contributions. The tree relaxation calculation favors a negative correction in its own regime and provides no counterexample.
* Exclude or characterize any emergent supersymmetry and protected tower using genuinely three-dimensional information.

No conclusion about the truth of the full weak superadditivity conjecture follows yet.
