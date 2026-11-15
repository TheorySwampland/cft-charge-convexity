# Two-coupling density fixed point

Status: an isolated zero of the strictly three-dimensional leading-\(1/N\), bubble-resummed density beta function; pending external review. Its symmetry class admits a protected local moduli branch. This is a more definite RG target than selecting arbitrary planar source parameters, but a finite-\(N\) exact CFT and its minimized charge spectrum are not established here.

## Closed symmetry class

Let \(\Psi_+,\Psi_-\) each be an \(N\)-component complex vector, and let \(\Chi\) be a \(2N\)-component complex vector. Define their nonnegative density superfields

\[
P_+=\overline\Psi_+\Psi_+,\qquad
P_-=\overline\Psi_-\Psi_-,\qquad
C=\overline\Chi\Chi.
\]

Use canonical kinetic terms and the real superpotential

\[
W=\frac1N\left[p(P_+^2-P_-^2)+v(P_+-P_-)C\right].
\]

The continuous symmetry is \(U(N)_+\times U(N)_-\times U(2N)_C\). Time reversal exchanges the two \(\Psi\) sectors and conjugates the charged fields, making \(W\) odd. Within this symmetry class the two displayed quartic couplings are complete: \(P_+P_-\) and \(C^2\) are even, while the only odd linear combination of the two mixed densities is \((P_+-P_-)C\). Relevant symmetry-allowed mass terms must still be tuned in seeking a critical point.

Splitting \(\Chi\) into two groups of \(N\) components embeds this model in the parity density matrix of [matrix-running.md](matrix-running.md) at

\[
(p,q,s,x)=(p,0,v,v),\qquad
G=\begin{pmatrix}
p&v/2&0&v/2\\
v/2&0&-v/2&0\\
0&-v/2&-p&-v/2\\
v/2&0&-v/2&0
\end{pmatrix}.
\]

The enhanced \(U(2N)_C\) symmetry explains why \(\beta_q=0\) and \(\beta_s=\beta_x\) on this subspace; the explicit matrix beta calculation confirms both identities. This model has no extra critical charged \(\Phi\) channel, so its density-only RG result must not be substituted for the noncommuting source model's beta function.

## Resummed beta function

Write \(\widehat\beta=\pi^2N\beta\). Substitution into the full density formula gives

\[
\begin{aligned}
\widehat\beta_p
&=-\frac{4[-v^4p+3v^3p^2-16v^3-64v^2p+4p^5-192p^3]}
{(v^2+p^2+16)^2},\\
\widehat\beta_v
&=-\frac{4v[-v^4+2v^3p-32v^2+vp^3-48vp+4p^4-64p^2]}
{(v^2+p^2+16)^2}.
\end{aligned}
\]

These expressions resum the density bubbles and are leading in \(1/N\), rather than a small-\(p,v\) truncation. They inherit the assumptions and diagrammatic derivation of the matrix note. A nonzero mixed root is

\[
\boxed{p_*=4\sqrt3,\qquad v_*=8\sqrt3.}
\]

Simultaneous sign reversal gives another representative. The exact Jacobian of the scaled beta function at the positive root is

\[
\mathcal J=\begin{pmatrix}-39/8&3/4\\-75/8&3\end{pmatrix},
\qquad
\det\mathcal J=-\frac{243}{32}\ne0.
\]

Its eigenvalues are

\[
\lambda_\pm=\frac{-15\pm3\sqrt{241}}{16}.
\]

The actual RG eigenvalues have the common factor \(1/(\pi^2N)\). With \(\beta=\mu\,d/d\mu\), one direction is IR attractive and one is repulsive, so realizing this point requires a coupling tuning. Nondegeneracy permits a formal order-by-order shift of the root if the higher-\(1/N\) beta expansion is regular. That observation is not a proof of convergence, a nonperturbative finite-\(N\) fixed point, or all the CFT axioms.

## Moduli branch and scope

For \(p,v>0\), write \(S_P=P_++P_-\). The density derivatives are

\[
\frac{\partial W}{\partial P_+}=\frac{2pP_++vC}{N},\qquad
\frac{\partial W}{\partial P_-}=-\frac{2pP_-+vC}{N}.
\]

The F-term of a vector component includes its corresponding vector amplitude. A nonzero \(\Psi_+\) would require \(2pP_++vC=0\), impossible for positive \(p,v\); the same argument applies to \(\Psi_-\). Hence the classical F-flat locus is exactly

\[
\Psi_+=\Psi_-=0,\qquad\Chi\text{ arbitrary}.
\]

On a nonzero point of this branch the two \(\Psi\) sectors are massive with opposite signed superpotential masses. If they remain gapped and are integrated out locally, \(U(2N)_C\) restricts a \(\Chi\)-only superpotential to a function of \(C\), which is time-reversal even. The required oddness therefore forbids that effective superpotential. This supplies the usual local protection mechanism, conditional on the branch and symmetry surviving in the quantum theory.

There are \(4N\) real moduli here, not two. The transverse massless spectrum and its Casimir correction must consequently be included before applying the saturated two-modulus analysis. A compact circle acting on \(\Chi\) is available, but neither a protected exact tower nor the full charge-minimizing spectrum has been computed. This fixed point therefore offers a concrete non-BPS moduli calculation to pursue, not a counterexample or a proof of the full conjecture.

The heavy quartic interaction of the repaired winding model can itself be rotated into a difference of two density squares, as shown in [winding fixed function](winding-fixed-functional.md#the-heavy-self-interaction-as-a-density-difference). This connects the two research routes, but not their full fixed-point problems: the winding operators are additional phase-sensitive couplings, and the original repair has a single complex modulus rather than the \(2N\)-component \(\Chi\) sector used here. In particular, the exact decoupled-product irrelevance bound in that note still applies to turning on a regular winding perturbation from a free modulus.

## Reproduction

Run `uv run work/density_fixed_point.py` from the unit. It derives the two beta functions directly from the matrix expression, verifies symmetry closure, and computes the mixed root and its exact Jacobian. The root was identified during a bounded numerical exploration and then established algebraically; no exhaustive classification of the density fixed points is claimed.
