# Unprotected impurity and charge-dependent wrapping

Status: a genuine anomalous-dimension analogue of the [product-tail obstruction](product-tail-obstruction.md), with explicit limitations, 2026-11-15. Real-\(\beta\)-deformed four-dimensional \(\mathcal N=4\) super Yang–Mills supplies unprotected planar impurity energies with charge-dependent wrapping phases. This is stronger evidence for the mechanism than protected large-charge correlator corrections. It does not supply the minimum-energy spectrum of one fixed finite-rank CFT, or a counterexample to weak charge superadditivity.

The related [local quantum-mechanical construction](charge-tunneling-qm.md) proves that compact integral charge, a unique vacuum, finite spectral multiplicity, and linear asymptotics to every algebraic order do not alone force exact additivity. The additional conformal and operator-algebra constraints remain essential.

## A correction to an actual dimension

Consider the real deformation with superpotential

\[
W=h\,\operatorname{Tr}
\left(e^{i\pi\beta}XYZ-e^{-i\pi\beta}XZY\right).
\]

It belongs to the \(\mathcal N=1\) marginal-deformation setting of [Leigh–Strassler](https://arxiv.org/abs/hep-th/9503121). The planar calculations below use their own planar conformal coupling relation; that relation must not be copied unchanged to finite rank.

For the single-impurity operator

\[
\mathcal O_{1,L}=\operatorname{Tr}(XZ^{L-1}),
\]

the planar asymptotic anomalous dimension is

\[
\gamma_{\mathrm{as}}
=-1+\sqrt{1+16\lambda\sin^2(\pi\beta)},
\qquad
\lambda=\frac{g_{\mathrm{YM}}^2N}{16\pi^2}.
\tag{1}
\]

It is independent of \(L\). The operator is unprotected. Wrapping first changes its anomalous dimension at perturbative order \(\lambda^L\); individual wrapping color factors contain

\[
C_{L,j}=-8\sin^2(\pi\beta)
\cos\!\left[2\pi\beta(L-j-1)\right].
\tag{2}
\]

These are corrections to the renormalization eigenvalue, not a correlator normalization. The full correction includes the subtracted asymptotic diagrams, the relevant integrals, and the sum over diagrams; (2) alone is not the sign of the final energy correction. [Fiamberti–Santambrogio–Sieg–Zanon, equations (1.5), (2.10), and (2.14)–(2.15)](https://arxiv.org/pdf/0811.4594)

Thus a physical CFT calculation already combines an unprotected impurity, a charge-independent asymptotic defect, and phases depending on a continuous coupling times the long charge. This identifies a mechanism absent from the protected descendant towers in [protected residue](protected-residue.md).

There are two different asymptotic statements. At every fixed loop order, sufficiently long operators have no wrapping correction at that order. This does not by itself prove an exact large-\(L\) estimate at fixed nonzero coupling: such a conclusion requires control of the coefficients and of the resummation over arbitrarily many loops. Nor does the factor \(\lambda^L\) establish that every inverse-\(L\) defect vanishes in the fixed-rank spectrum.

## A finite-size energy with a winding phase

The corresponding strong-coupling string calculation makes the exponential dependence explicit. Write \(g=\sqrt{\lambda_{\mathrm{tH}}}/(2\pi)\), with \(\lambda_{\mathrm{tH}}=g_{\mathrm{YM}}^2N\), and let \(J\) be the long internal angular momentum. In the non-dyonic limit, the leading classical finite-size result reads

\[
E-J
=2g\sin\frac p2
-8g\sin^3\frac p2\,
\cos(2\pi\beta J)
\exp\!\left[-\frac{J}{g\sin(p/2)}-2\right]
+\cdots.
\tag{3}
\]

Here \(0<p<2\pi\). Equation (3) follows by taking the non-dyonic limit of the corrected phase formula, with integer winding \(n_2\) dropping out of \(\cos[2\pi(n_2-\beta J)]\). This is an energy correction in the planar, large-string-tension regime. [Ahn–Bombardelli–Kim, equations (1.5)–(1.8) and their Lüscher calculation](https://arxiv.org/pdf/1201.2635)

The underlying reason is that the TsT transformation trades the deformation for boundary conditions whose twists depend on the internal charges. Local infinite-length dynamics can be independent of the twist while finite-length propagation detects it. [Bykov–Frolov, section 1](https://arxiv.org/pdf/0805.1070)

The corrected phase in (3) matters: the earlier expression reproduced as equation (1.4) in the 2012 paper has an additional momentum-dependent denominator and is explicitly replaced there. We use the later equations, not that earlier phase.

Equation (3) supplies a physical signed exponential in an unprotected energy. It does not fix the exact all-coupling remainder, its subleading winding contributions, the finite-\(N\) answer, or which state minimizes a single specified charge. The momentum and winding must also obey the physical state conditions; they are not freely adjustable independently at every charge in one CFT.

## Projection onto one internal circle

The first obstruction to using this family is minimization over all the other quantum numbers. Let the chosen compact internal circle assign positive integer charges \(a\) to \(Z\) and \(b\) to \(X\), after clearing any common denominator. At planar length \(L\),

\[
q_L=a(L-1)+b,\qquad
E_L=L+\gamma_{\mathrm{as}}+\delta\gamma_L.
\]

Relative to the \(Z\)-carrier slope \(1/a\), the asymptotic impurity defect is

\[
E_L-\frac{q_L}{a}
=1+\gamma_{\mathrm{as}}-\frac ba+\delta\gamma_L.
\tag{4}
\]

For a scalar impurity to have a negative constant in (4), one needs \(b>a(1+\gamma_{\mathrm{as}})\). In the regime of (1), \(\gamma_{\mathrm{as}}\ge0\), so \(b>a\). But the pure-\(X\) chiral axis then has slope \(1/b<1/a\). For \(SU(N)\), a nonzero generator such as \(\operatorname{Tr}X^k\), and its powers, supplies a protected lattice with that smaller slope. Its existence prevents treating the \(Z\)-branch as the globally cheapest asymptotic carrier. This argument only rules out the direct scalar version of this charge assignment.

An R-symmetry admixture changes the conclusion for a superdescendant. Let a nonannihilating Poincaré supercharge carry integer charge \(s\) under the specified circle. The algebra gives, exactly,

\[
q'_L=a(L-1)+b+s,\qquad
E'_L=L+\gamma_L+\frac12.
\]

Its defect is

\[
E'_L-\frac{q'_L}{a}
=\frac32+\gamma_{\mathrm{as}}-\frac{b+s}{a}
+\delta\gamma_L.
\tag{5}
\]

A suitable flavor–R combination can make \(s>0\), so the constant in (5) can be negative even with \(b\le a\). Therefore the cheaper-\(X\)-axis argument is not a general exclusion. This descendant inherits the anomalous dimension of the unprotected parent; it is not the protected descendant of a pure-\(Z\) chiral primary. The exact half-unit dimension shift does not remove the parent's wrapping correction.

This refinement still leaves all competing protected descendants, other impurity sectors, and charge-compatible multitraces to minimize. In particular, protected descendants of the carrier itself supply exact shifted-charge towers. One must establish the desired residue minimum rather than infer it from a negative value of (5).

## Why fixed finite rank is a separate problem

The conjecture asks for one fixed admissible CFT and unbounded charge within it. Taking \(N\to\infty\) before \(L\to\infty\) does not meet that quantifier. Two concrete finite-rank effects prevent directly importing the planar impurity dispersion.

First, there is a finite-rank operator identity. Let \(e_k(Z)\) be the elementary invariant coefficients of the characteristic polynomial. Cayley–Hamilton gives

\[
Z^N-\sum_{k=1}^N(-1)^{k+1}e_k(Z)Z^{N-k}=0.
\]

Multiplication by \(XZ^{L-N-1}\) and a trace, for \(L\ge N+1\), yields

\[
\operatorname{Tr}(XZ^{L-1})
=\sum_{k=1}^N(-1)^{k+1}e_k(Z)
\operatorname{Tr}(XZ^{L-k-1}).
\tag{6}
\]

The \(e_k\) can be expressed in pure-\(Z\) traces. Hence the one-\(X\) polynomial operators form a finite module over the pure-\(Z\) invariant ring: increasing \(L\) beyond the rank does not furnish an indefinitely independent single-trace basis. Renormalized operators must respect the underlying relations and mix with the resulting multitrace basis. Equation (6) does not imply additive dimensions of those products; it shows why an infinite planar spin chain is insufficient to determine them.

Second, the fixed-rank large-charge expansion has a different mass scale. On a diagonal \(Z\) background,

\[
Z=\operatorname{diag}(z_1,\ldots,z_N),\qquad X=Y=0,
\]

the quadratic superpotential is

\[
W_{\mathrm{quad}}
=h\sum_{i,j}
\left(e^{i\pi\beta}z_i-e^{-i\pi\beta}z_j\right)
X_{ij}Y_{ji},
\tag{7}
\]

up to relabeling the two indices. Thus the generic transverse supersymmetric mass is

\[
m_{ij}
=|h|\left|e^{i\pi\beta}z_i-e^{-i\pi\beta}z_j\right|.
\tag{8}
\]

For diagonal entries, before the traceless projection, this is \(2|h\sin(\pi\beta)|\,|z_i|\). On a cylinder of unit radius, a homogeneous rotating carrier with frequency of order one has charge proportional to \(\sum_i|z_i|^2\). At fixed \(N\), a generic fixed-shape charged background therefore has \(z_i\sim\sqrt Q\) and transverse masses of order \(\sqrt Q\). A fixed shift from an R-charged supercharge does not cancel this growing mass. The \(O(1)\) planar magnon defect is consequently not a uniform prediction for such a finite-rank large-\(Q\) saddle.

The qualifier “generic” is necessary. Zero eigenvalues, residual unbroken blocks, or relations \(e^{i\pi\beta}z_i=e^{-i\pi\beta}z_j\) can leave some transverse modes light. Equations (7)–(8) do not exclude those special allocations. Their D-term constraints, interactions, and competition for the projected charge must be solved. A light mode on a special background is not yet evidence that all its inverse-charge energy corrections vanish.

## Result and remaining construction

The two physical lessons are distinct:

* An unprotected CFT energy can detect a charge-dependent phase only through wrapping or finite-size propagation. Protected-dimension arguments do not prohibit that mechanism.
* The presently identified realization is planar. Finite-rank operator relations, mass scales, and charge-sector minimization obstruct its direct use for the conjecture. R-admixed descendants evade the elementary scalar-axis objection but do not solve these fixed-rank problems.

No theorem has been obtained that promotes a vanishing algebraic expansion to exact protected additivity in a CFT. The quantum-mechanical example shows that such a theorem would require genuinely conformal input. Conversely, the planar wrapping example does not yet produce an unprotected residue minimum with all algebraic defects absent in one fixed CFT.

The specific open target is a fixed-rank light impurity on a charged moduli branch whose ordinary inverse-charge corrections vanish for a demonstrable reason, whose surviving finite-size effect changes the balanced residue minimum, and whose competitors are controlled. Establishing that target, or excluding it using the conformal operator algebra, remains the bottleneck.
