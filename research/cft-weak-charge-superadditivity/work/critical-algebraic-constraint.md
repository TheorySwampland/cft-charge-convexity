# Algebraic RG zero and the signed mass trace

Status: a necessary condition for a gapped planar Hubbard branch at algebraic couplings, proved below within the specified leading large-\(N\) effective action. It separates a stationary planar construction from an isolated zero of the derived leading-\(1/N\) RG equations. It is not a general CFT theorem, and does not exclude the parity-paired branch already found. The result remains pending external review.

## Statement

Let \(T_1,\ldots,T_s\) be fixed real symmetric matrices with real algebraic entries, and let \(K\) be a real symmetric matrix with real algebraic entries on the active Hubbard coordinate space. Define

\[
H(y)=\sum_Iy_I T_I,
\qquad
\mathcal T(y)=\operatorname{Tr}\bigl(H(y)|H(y)|\bigr),
\qquad
q(y)=y^TKy.
\]

Consider the leading flat-space superpotential in the canonical normalization used in [matrix auxiliary](matrix-auxiliary.md):

\[
\frac{W_{\rm eff}}N
=\frac12q(y)-\frac1{16\pi}\mathcal T(y).
\]

**Proposition.** Every stationary point with an invertible heavy mass matrix satisfies

\[
\boxed{q(y)=0,\qquad \mathcal T(y)=0.}
\]

The coordinates \(y_I\) themselves need not be algebraic. The matrix \(K\) may be singular or indefinite. The conclusion concerns its quadratic form evaluated on the branch, not the vanishing of its matrix or of the individual masses.

## Proof

On the open set where \(H\) is invertible, the matrix absolute value is smooth and

\[
w_I(y)=\operatorname{Tr}(T_I|H|),
\qquad \partial_I\mathcal T=2w_I.
\]

Stationarity gives

\[
Ky=\frac{w(y)}{8\pi},
\qquad \nabla\mathcal T=8\pi\nabla q.
\tag{1}
\]

Both functions are homogeneous of degree two under positive radial rescaling. Euler's identity therefore also gives

\[
\mathcal T(y)=8\pi q(y).
\tag{2}
\]

Suppose \(q(y)\ne0\), and rescale \(y\) so that \(q(y)=\varepsilon\), where \(\varepsilon=+1\) or \(-1\). Equation (1) is unchanged by that positive rescaling. The point is a critical point of the smooth function \(\mathcal T\) restricted to

\[
\mathcal M_\varepsilon
=\{y:q(y)=\varepsilon,\ \det H(y)\ne0\}.
\]

This is a smooth semialgebraic manifold defined over the real algebraic numbers: \(\nabla q=2Ky\) cannot vanish when \(q=\pm1\). The function \(\mathcal T\) is also semialgebraic over that field. One explicit description introduces a symmetric positive-definite matrix \(S\) satisfying

\[
S^2=H^2,
\qquad \mathcal T=\operatorname{Tr}(HS).
\]

The unique positive square root is \(S=|H|\). Positive definiteness is a finite system of polynomial inequalities, so this is a semialgebraic graph with algebraic coefficients.

The critical values of \(\mathcal T|_{\mathcal M_\varepsilon}\) form a finite set. For the needed scalar-valued case this follows directly: its critical locus is semialgebraic and has finitely many semialgebraically path-connected components; along a piecewise smooth path in that locus, the derivative of \(\mathcal T\) is zero. Each component therefore has one value. Compactness of the manifold is unnecessary.

Moreover, this finite critical-value set is defined over the real algebraic numbers by projection of its critical-locus equations. Every point of a finite semialgebraic subset of the real line defined over that field is algebraic. To see the last step, use a quantifier-free description by univariate polynomial signs. A point at which none of the nonzero polynomials vanish would have a neighborhood with the same signs, contradicting finiteness. These finite-component and elimination properties are standard results of real algebraic geometry. [Basu–Pollack–Roy, *Algorithms in Real Algebraic Geometry*, chapters on semialgebraic topology and quantifier elimination](https://link.springer.com/book/10.1007/978-3-662-05355-3)

But equation (2) makes the critical value exactly \(8\pi\varepsilon\), which is transcendental. This contradiction excludes \(q(y)\ne0\). Equation (2) then gives \(\mathcal T(y)=0\), proving the proposition.

## Application to the leading RG system

In the canonical vector normalization, the [noncommuting leading beta function](noncommuting-running.md) is rational in the finite coupling matrix, with algebraic structure constants and algebraic projector coordinates. The common factor \(1/(\pi^2N)\) does not affect its zeros. An isolated real zero of this algebraic system has algebraic coordinates. The same is true after clearing the nonsingular bubble denominators or adding algebraic variables for the square-root normalization of the charged projector.

At such a zero, choose an algebraic basis of the active space. The tree Hubbard matrix is

\[
K=-\frac12G_0^+
\]

with zero extension on the critical directions, so it is algebraic as well. The proposition consequently applies to every gapped stationary branch of that leading system. It does not assume that the branch coordinates have been solved algebraically or that they preserve time reversal.

An exactly nondegenerate RG zero is locally isolated. A small floating-point residual and a numerically nonsingular Jacobian suggest that situation, but are not an interval proof of an exact zero. The algebraic implication above is stated for the exact isolated system, not inferred solely from a numerical tolerance.

The canonical normalization is essential. Rescaling all couplings by \(\pi\) moves the transcendental factor into the beta-function coefficients and does not evade the argument. The joint RG and gap equations must be compared in one normalization; algebraicity of a parameter by itself is not a scheme-independent physical criterion.

## Why the paired branch survives

For a parity-paired heavy matrix

\[
H=\operatorname{diag}(H_0,-H_0),
\]

the signed trace vanishes identically. A time-reversal-odd quadratic Hubbard action also vanishes on its invariant branch. Thus \(q=\mathcal T=0\) holds without removing the heavy gap. The nonzero trial-5 branch satisfies precisely this possibility.

The proof deliberately does not divide by \(q\) on that null locus. There is no normalized quadric \(q=\pm1\) there, and its remaining gap equations can have solutions even when \(\pi\) is transcendental. This is the essential exception, rather than a loophole in the critical-value argument.

The result also does not imply pairwise cancellation of signed masses: \(\sum_i h_i|h_i|=0\) is weaker than an exact \(\pm\) pairing. Whether the unpaired null-trace class permits a positive stationary inverse-charge coefficient remains a separate question.

## Directed positive planar example

The [resonant positive-coefficient construction](critical-sign.md) uses a six-real-field mass matrix with signed blocks \(H_x>0\), \(H_y<0\), diagonal data

\[
a=(3000.5,1,1000),\qquad t_i=a_i/10,
\]

and the two cross-channel parameters \(g_{\rm diff}=2\), \(g_{\rm sum}=3\). Its signed trace is exactly

\[
\mathcal T
=4\sum_i t_i a_i+8g_{\rm diff}g_{\rm sum}
=4{,}001{,}248.5>0.
\]

The inverse construction fixes an algebraic matrix \(\widehat K=4\pi K\). Its physical \(K\) therefore contains the required inverse \(\pi\), and, when invertible, its canonical quartic coupling is \(G=-2\pi\widehat K^{-1}\). This permits a stationary planar branch and a positive matched coefficient, but it cannot coincide with an isolated algebraic zero of the same rational leading RG system. The obstruction is already visible from the nonzero signed trace and does not require rescanning its beta functions.

This leaves the example's main inference intact: stationary planar matching alone does not enforce a nonpositive coefficient. A complete fixed-point construction must add information beyond that stationarity. The later [parity-doubled charged flip](critical-flip.md) gives a protected null-trace planar repair, and [nearby algebraic couplings](critical-flip-moduli.md) also have positive local matching. This avoids the particular signed-trace obstruction proved here. Their beta functions remain nonzero, so no admissible CFT follows.

## Scope

The argument uses the specific Gaussian-vector leading superpotential and an isolated algebraic zero of its leading RG equations. A continuous fixed locus can contain transcendental couplings; higher-order corrections can change the arithmetic structure; gapless or condensed sectors need a different effective action. None of those possibilities is excluded. The proposition is a completion constraint on this controlled model class, not an all-orders sign theorem or a resolution of weak charge superadditivity.
