# Irrational charge allocation at saturation

Status: geometric and classical variational results, 2026-11-15; pending external review. A smooth compact cone base can have saturated scalar quadratic data and a unique irrational allocation of its commuting charges. Saturation therefore does not force rational allocation. Under the geometric hypotheses below, it instead suppresses the classical rounding cost to \(O(Q^{-3})\).

**The integer-constrained classical minimum calculated here is not a quantum spectrum.** Saturated transverse blocks contain zero-frequency modes, whose quantization cannot be replaced by selecting the nearest integer allocation in a classical energy function. Their fluctuations, other spatial modes, higher-derivative terms, and matching to a CFT can contribute at order \(Q^{-1}\), which dominates the classical rounding effect. No sign for the complete quantum correction or admissible CFT realization is established.

The fluctuation conventions are those of [the saturated-moduli note](moduli-saturation.md), derived from [Popov–Sharon, Section 3 and the locally symmetric target appendix](../input/arxiv-2607.28726v1/source/draft.tex). The scalar saturation condition is

\[
M\ge0,\qquad A^T=-A,\qquad M-A^2=\frac14 I.
\]

## Smooth compact example

Write the round unit three-sphere using two complex coordinates

\[
z_1=\cos x\,e^{i\theta_1},\qquad
z_2=\sin x\,e^{i\theta_2},\qquad
0\le x\le\frac\pi2,
\]

and let \(t=\sin^2x\). Its metric and standard smooth contact form are

\[
g_0=dx^2+(1-t)d\theta_1^2+t\,d\theta_2^2,
\qquad
\eta=(1-t)d\theta_1+t\,d\theta_2.
\]

Both \(t=|z_2|^2\) and \(\eta=\operatorname{Im}(\bar z_1dz_1+\bar z_2dz_2)\) are globally smooth, despite degeneration of an angular coordinate at each endpoint. Choose an irrational \(\alpha\in(0,1)\) and \(0<\epsilon<1\), and define

\[
g=g_0-\epsilon(t-\alpha)^4\eta\otimes\eta,
\qquad
ds_{\mathrm{cone}}^2=d\rho^2+\rho^2g.
\]

The one-form \(\eta\) has unit norm in \(g_0\), so the metric is positive definite: it changes only its dual unit direction by the positive factor

\[
F(t)=1-\epsilon(t-\alpha)^4>0.
\]

The base is therefore a smooth compact \(S^3\) with a \(U(1)^2\) isometry. Choose the closed diagonal circle

\[
k=\partial_{\theta_1}+\partial_{\theta_2},
\qquad Q=q_1+q_2.
\]

Its squared norm is

\[
|k|_g^2=F(t),
\]

with a unique maximizing value \(t=\alpha\). Uniqueness here is modulo the torus orbit. On that orbit the preferred angular velocity is \(\mu=1/2\) on the unit three-dimensional cylinder. The classical charge density is proportional to the metric dual of \(k\), so the minimizing full charge ratio is

\[
\frac{(q_1,q_2)}{Q}=(1-\alpha,\alpha).
\]

No nonzero integer charge vector realizes it.

The deformation and its first three derivatives vanish at \(t=\alpha\). In particular the metric has the round metric's two-jet there. Hence the transverse quadratic fluctuation matrices equal those of the round Hopf orbit. On its two real transverse directions,

\[
A^2=-\frac14 I,
\qquad B=M-A^2=\frac14 I,
\qquad M=0.
\]

One can obtain these directly from \(A=\mu\nabla k|_{\perp}\), the unit sectional curvature, and \(\nabla k|_{\perp}\) squaring to \(-I\) for the round Hopf field. Thus the scalar constant term saturates even though the projected maximizer has an irrational ratio. The deformed metric has higher fluctuation interactions; no global free-metric conclusion has been used.

## Exact classical integer constraint

For \(0<t<1\), the angular metric is

\[
G(t)=D(t)-\beta(t)v(t)v(t)^T,
\quad
D(t)=\operatorname{diag}(1-t,t),
\quad v(t)=\begin{pmatrix}1-t\\t\end{pmatrix},
\quad\beta(t)=\epsilon(t-\alpha)^4.
\]

The rank-one inverse formula gives

\[
G(t)^{-1}=D(t)^{-1}+\frac{\beta(t)}{1-\beta(t)}
\begin{pmatrix}1&1\\1&1\end{pmatrix}.
\]

At fixed total charge \(Q>0\), write \(q_2=n\), \(q_1=Q-n\). It follows exactly that

\[
q^TG(t)^{-1}q
=\frac{Q^2}{F(t)}
+\frac{(n-tQ)^2}{t(1-t)}.
\]

The conformal homogeneous radial oscillator has mass \(m=1/2\). Minimizing its classical radial amplitude therefore gives the homogeneous energy \(\frac12\sqrt{q^TG^{-1}q}\). Define only for this classical integer-constrained problem

\[
E_{\mathrm{cl,int}}(Q)
=\frac12\min_{n\in\mathbb Z,\,0\le t\le1}
\sqrt{\frac{Q^2}{F(t)}
+\frac{(n-tQ)^2}{t(1-t)}}.
\]

At \(t=0,1\), the expression is interpreted by continuity when the charge of the collapsed circle is zero, and as infinite otherwise. The minimum is attained: the coordinate interval is compact, while the energy diverges as \(|n|\to\infty\).

Both terms show

\[
E_{\mathrm{cl,int}}(Q)\ge\frac Q2.
\]

Equality would require \(F(t)=1\) and \(n=tQ\), hence \(t=\alpha\) and \(n=\alpha Q\). Irrationality excludes this for every positive integer \(Q\), proving the strict inequality

\[
E_{\mathrm{cl,int}}(Q)>\frac Q2.
\]

For sufficiently large \(Q\), choose \(n\) nearest to \(\alpha Q\), and set \(t=n/Q\in(0,1)\). The second term then vanishes, and

\[
0<E_{\mathrm{cl,int}}(Q)-\frac Q2
\le\frac Q2\left[
\left(1-\epsilon\frac{\operatorname{dist}(\alpha Q,\mathbb Z)^4}{Q^4}\right)^{-1/2}-1
\right]
=O(Q^{-3}).
\]

This exact bound is enough; it does not require treating the chosen trial point as the actual stationary solution. Expanding this trial energy gives leading excess \(\epsilon\operatorname{dist}(\alpha Q,\mathbb Z)^4/(4Q^3)\); the proven assertion about the minimum is the bound displayed above.

Consequently this classical sequence admits no superadditive positive sublattice. If one existed with unit \(q_0\), iteration would give

\[
\frac{E_{\mathrm{cl,int}}(Nq_0)}{Nq_0}
\ge\frac{E_{\mathrm{cl,int}}(q_0)}{q_0}>rac12,
\]

contradicting the limiting slope \(1/2\). This is the [finite-slope obstruction](charge-support.md#finite-slope-obstruction) applied to the classical optimization. It is not a CFT counterexample.

## General classical rounding lemma

The absence of a quadratic rounding cost also has a local geometric explanation. Consider a smooth cone base with a torus isometry and a chosen generator \(k\). Let \(p\) maximize \(h=|k|^2>0\), and let \(\mu=(2\sqrt{h(p)})^{-1}\). Use canonical transverse tangent vectors at \(p\), with

\[
A=\mu\nabla k|_{\perp},
\qquad
M=-\frac{\mu^2}{2}\operatorname{Hess}_p h|_{\perp}.
\]

The second identity follows by expanding the rotating-frame potential \(-\mu^2h/2\) at its stationary point. Assume the scalar saturation condition and independent commuting torus tangent vectors \(v_1,\ldots,v_b\) orthogonal to \(k\). The following argument concerns the corresponding broken transverse charges. It assumes that allowed integer charge vectors at fixed large \(Q\) can approximate the classical ratios within bounded charge distance, as holds for the full two-circle lattice in the explicit example.

Torus invariance of \(h\) gives \(Mv_i=0\). Saturation then gives

\[
A^2v_i=-\frac14v_i,
\qquad
MA v_i=0,
\qquad
\langle Av_i,Av_j\rangle=\frac14\langle v_i,v_j\rangle.
\]

In particular \(w_i=Av_i\) are independent Hessian-null directions. They are orthogonal to the torus orbit: for commuting torus fields, the pullback of \(d(k^\flat)\) to the orbit vanishes, while the Killing equation gives

\[
d(k^\flat)(v_i,v_j)=2\langle\nabla_{v_i}k,v_j\rangle.
\]

Thus \(w_i\) describe shape changes rather than additional torus translations.

For a commuting Killing field \(v_j\), differentiating its inner product with \(k\) gives the identity

\[
d\langle k,v_j\rangle(w_i)
=-2\langle w_i,\nabla_{v_j}k\rangle
=-\frac2\mu\langle Av_i,Av_j\rangle
=-\frac1{2\mu}\langle v_i,v_j\rangle.
\]

The matrix on the right is nonsingular. Since \(\langle k,v_j\rangle(p)=0\), the normalized allocation map \(\langle k,v_j\rangle/h\) has the same nonsingular derivative divided by \(h(p)\). The inverse function theorem on the local slice \(\exp_p\operatorname{span}\{w_i\}\) therefore realizes any sufficiently nearby allocation by an \(O(Q^{-1})\) shape displacement when the rounded charge mismatch is \(O(1)\).

On this slice, \(h\) has vanishing linear and quadratic terms. Its cubic restriction also vanishes because \(p\) is a local maximum: a nonzero cubic homogeneous polynomial would have opposite signs on opposite tangent vectors. Smoothness then yields

\[
h(p)-h(x)=O(\operatorname{dist}(p,x)^4)=O(Q^{-4}).
\]

Choose the trial angular velocity parallel to \(k\), with radial amplitude adjusted to the selected charge vector. Its energy is \(Q/(2\sqrt{h(x)})\), so the excess over the continuous projected minimum is \(O(Q^{-3})\). The trial configuration need not satisfy the shape equation to provide this upper bound. The global maximum of \(h\) supplies the corresponding nonnegative lower bound by Cauchy–Schwarz.

This lemma is local and classical. It suppresses a proposed \(Q^{-1}\) cost from ordinary integer rounding in the stated smooth saturated setting; it does not imply a rational optimum, flatness of the metric, or vanishing quantum inverse-charge corrections. In the explicit model the surviving quartic rounding obstruction is strict at every integer charge, while the quantum and CFT questions remain open.

## Dimensional obstruction

Suppose the cone has real dimension \(n\), and \(r\) independent commuting circles are broken at the projected helix, including the chosen direction. Their transverse Goldstone subspace \(L\) has dimension \(r-1\). The argument above proves that \(A\) maps \(L\) injectively into \(L^\perp\), so

\[
\dim(L\oplus AL)=2(r-1)\le n-2.
\]

Scalar saturation therefore requires

\[
n\ge2r.
\]

If \(n<2r\), the already established nonpositive scalar constant term must be strictly negative within this projected moduli calculation. For a cone over a pure \(r\)-torus, \(n=r+1\), so saturation is impossible when \(r>1\). The four-real-dimensional cone over the deformed \(S^3\) has \(n=4\), \(r=2\), and meets the bound. This dimension count is conditional on the smooth fluctuation setting and independent broken tangents; it is not a classification of all CFT moduli spaces.
