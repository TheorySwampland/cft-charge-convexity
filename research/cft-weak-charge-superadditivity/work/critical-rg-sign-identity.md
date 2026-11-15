# Gap contraction of the dressed critical beta function

The simplest proposed sign obstruction does not work on the protected branch: every beta-function contraction between its two flat tangents vanishes identically by block parity. A nontrivial constraint must involve the normal sector or a different contraction. The independent [weighted Jordan contraction](critical-rg-contraction.md) does provide an analytic necessary condition for a nonzero finite-quartic fixed point,

\[
\|G_0\|_{\rm op}>4\sqrt2,
\tag{1}
\]

when the charged critical projector is orthogonal to the Jordan unit. This excludes a finite operator-norm ball, but neither result proves a universal sign for the inverse-charge coefficient.

The relations below use the dressed beta function of [noncommuting running](noncommuting-running.md) and the symmetry-complete quotient in [critical flip running](critical-flip-running.md). No numerical search or determinant calculation is performed here.

## Active inverse coupling

Use the complete bilinear basis \(\operatorname{Tr}(T_IT_J)/2=\delta_{IJ}\), and write

\[
H(\sigma)=\sum_I\sigma_IT_I,\qquad
w_I(\sigma)=\operatorname{Tr}(T_I|H|).
\]

Let \(P\) be the critical projector, \(F\) the projector onto the nonzero finite-coupling image of \(G_0\), and \(S=P+F\) the active Hubbard projector. The remaining ambient bilinears are not active auxiliary fields. Define

\[
L=G_0^+,\qquad L=FLF.
\]

At a gapped branch, the gap equations are

\[
L\sigma=-\frac{Sw}{4\pi},\qquad
\sigma=S\sigma,\qquad Pw=0.
\tag{2}
\]

Equivalently, \(\sigma_F=-G_0w/(4\pi)\), while \(\sigma_P\) is the critical expectation value.

Write the dressed Jordan matrices as

\[
\begin{aligned}
A&=32G_0(G_0^2+16I)^{-1},\\
B&=8G_0^2(G_0^2+16I)^{-1}+8P,\\
\mathscr M&=\mathcal R(B,I)
+\frac18[\mathcal R(A,A)-\mathcal R(B,B)],\\
\mathscr K&=\mathcal R(A,B).
\end{aligned}
\tag{3}
\]

If the finite beta, projector beta, and inverse critical-mass beta all vanish, a necessary inverse-coupling equation on the active space is

\[
\boxed{
S\left[-\{L,\mathscr M\}
-L\mathscr K L+\frac{\mathscr K}{16}\right]S=0.
}
\tag{4}
\]

For invertible finite coupling this is simply
\(-G^{-1}\widehat\beta_GG^{-1}=0\). At the critical boundary, regulate \(G=G_0+\Lambda P\) on \(S\) and let \(\Lambda\to\infty\). The \(F\)-\(F\) block follows from the finite beta, the \(F\)-\(P\) block from the projector beta, and the \(P\)-\(P\) block from \(P\mathscr KP=0\). Equation (4) must not be extended by an inverse on the inactive ambient kernel.

## Exact radial norm relation

Completeness of the ambient bilinear basis gives

\[
|H|=\frac12\sum_Iw_IT_I,\qquad
\|w\|^2=2\operatorname{Tr}H^2=4\|\sigma\|^2.
\tag{5}
\]

Using (2) and orthogonality of \(F\) and \(P\) therefore yields

\[
\boxed{
w^T(G_0^2-4\pi^2I)w
=-16\pi^2\|\sigma_P\|^2.
}
\tag{6}
\]

The \(w\) in this equation is the full ambient absolute-mass vector, including its possible inactive components. It is not \(Sw\). A nonzero critical expectation value makes the right-hand side strictly negative.

Thus a gapped critical branch requires a negative Rayleigh quotient of \(G_0^2-4\pi^2I\) in the particular positive-mass direction \(w\). This does not bound \(\|G_0\|_{\rm op}\) above: large-coupling eigendirections can have small overlap with \(w\), and inactive components contribute to the norm in (5). It is compatible with the independent lower bound (1).

In the finite, fully active case without \(P\), equation (6) reduces to a zero Rayleigh quotient. It recovers the necessary presence of coupling magnitudes on both sides of \(2\pi\), or an exact magnitude \(2\pi\), for an uncondensed nonzero flat solution. It is weaker than a complete fixed-point obstruction.

## Tangent identity

Define the active absolute-value derivative

\[
\mathscr D_{IJ}
=\frac12\operatorname{Tr}\!\left(
T_I D|H|[T_J]\right),\qquad
\mathscr W=\frac{S\mathscr DS}{2\pi}.
\tag{7}
\]

In a heavy mass eigenbasis, \(D|H|\) multiplies a matrix entry by
\((|h_i|-|h_j|)/(h_i-h_j)\), using the continuous diagonal value. Consequently \(\|\mathscr D\|_{\rm op}\le1\), and
\(\|\mathscr W\|_{\rm op}\le1/(2\pi)\). This operator is not generally positive.

The active flat superpotential Hessian is proportional to

\[
\mathscr N=L+\mathscr W.
\tag{8}
\]

Every tangent \(z\) to the stationary branch obeys
\(\mathscr Nz=0\), or \(Lz=-\mathscr Wz\). Restrict \(\mathscr M,\mathscr K\) below to \(S\). Acting with (4) on such a tangent and using this equality gives

\[
\boxed{
\mathscr N(\mathscr M-\mathscr K\mathscr W)z
=\mathscr C z,
\qquad
\mathscr C=\{\mathscr W,\mathscr M\}
+\frac{\mathscr K}{16}
-\mathscr W\mathscr K\mathscr W.
}
\tag{9}
\]

The operator \(\mathscr C\) is symmetric. In particular, for any two flat tangents \(z,z'\),

\[
z'^T\mathscr C z=0.
\tag{10}
\]

This is an exact necessary gap-and-RG identity, not a new positivity theorem. On the complement of the tangent kernel, (9) involves the inverse normal Hessian. Dropping that normal sector discards part of the fixed-point condition.

## Why protected parity defeats the tangent contraction

Let \(\Pi\) exchange the two vector blocks on bilinear coordinates. At the protected branch,

\[
\Pi\sigma=-\sigma,\quad
\Pi w=w,\quad
\Pi G_0\Pi=-G_0.
\tag{11}
\]

The critical and active projectors commute with \(\Pi\). Linearity of the mass map, equivariance of the absolute value, and \(D|{-H}|=-D|H|\) give

\[
\Pi L\Pi=-L,\qquad
\Pi\mathscr W\Pi=-\mathscr W.
\]

The dressed kernels have

\[
\Pi\mathscr M\Pi=\mathscr M,\qquad
\Pi\mathscr K\Pi=-\mathscr K.
\tag{12}
\]

Therefore both the inverse beta matrix in (4) and \(\mathscr C\) in (9) are block-odd. The radial and circle tangents are block-odd vectors, because the circle generator commutes with block exchange. Their mutual contractions with either matrix vanish by parity alone, even before imposing a fixed point.

For example, contracting (4) with \(\sigma\) and using (2) gives

\[
0=
8\pi\,\sigma^T\mathscr M(Sw)
-(Sw)^T\mathscr K(Sw)
+\pi^2\sigma^T\mathscr K\sigma.
\tag{13}
\]

All three terms vanish separately: the first pairs an odd vector with an even one through an even matrix, and the other two contract an odd matrix with two vectors of equal parity. Equation (13) consequently supplies no obstruction to the protected model. The same issue affects the entire two-by-two tangent condition (10), not only the radial Euler equation.

## What positivity remains

There is a useful positive operator in the dressed formula. In a finite-coupling eigenbasis let \(g_a=4\tan\theta_a\), with critical directions represented by \(\theta_p=\pi/2\). Then

\[
\begin{aligned}
\mathscr M_{ij}
&=4\sum_{ab}d_{iab}d_{jab}
\sin^2(\theta_a+\theta_b),\\
\mathscr K_{ij}
&=32\sum_{ab}d_{iab}d_{jab}
\sin\theta_a\sin\theta_b\sin(\theta_a+\theta_b).
\end{aligned}
\tag{14}
\]

Thus \(\mathscr M\) is positive semidefinite. The \(\mathscr K\) weights have no definite sign, however, and \(\mathscr W\) in (9) is also indefinite. Positivity of \(\mathscr M\) does not make \(\mathscr C\) positive or turn its parity-zero tangent block into a sum of squares.

The [weighted contraction proof](critical-rg-contraction.md) instead uses the full finite-channel trace \(\operatorname{Tr}(A\widehat\beta_{G_0})\), retaining all zero-coupling ambient channels and the complete Jordan tensor. Its nonnegative polynomial decomposition establishes (1) without using the gap. Outside that ball its channel kernels can change sign, so it does not furnish a global no-go.

The remaining analytic target is a mixed normal–tangent constraint with a controlled sign, or a stronger global inequality for the complete dressed contraction that also uses (2). Radial homogeneity, the two tangent equations, and the positive matrix \(\mathscr M\) alone do not supply that missing sign. No conclusion about the exact finite-\(N\) spectrum follows from these partial constraints.
