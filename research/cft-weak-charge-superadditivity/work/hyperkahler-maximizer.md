# Aligned maximizer on a hyperkähler cone

Status: a geometric theorem for a smooth hyperkähler cone with compact smooth link, together with a conditional protected-ring consequence. A maximum of the flavor inertia need not itself be aligned with an R-symmetry orbit. Nevertheless an aligned maximizing point always exists. This excludes the particular geometric mechanism in which every leading minimizing orbit is non-BPS, under the stated smoothness assumptions. It is not a lower bound on the full CFT spectrum and does not resolve weak charge superadditivity. The derivation remains pending external review.

The [abelian quotient construction](hyperkahler-quotient.md) supplies a separate elementary proof and explicit charge examples, including singular quotient strata. The general proof here uses maximum propagation for a sum-of-squares operator.

## Geometry and statement

Let

\[
\mathcal C=(0,\infty)\times L,
\qquad g_{\mathcal C}=dr^2+r^2g_L,
\qquad E=r\partial_r,
\]

be a Riemannian hyperkähler cone of real dimension \(4n\), with parallel complex structures \(I_1,I_2,I_3\) satisfying the quaternion algebra. Assume that \(L\) is smooth, compact, and without boundary. Let \(k\) be a nonzero tri-holomorphic Killing field commuting with \(E\). It consequently commutes with the three fields \(\xi_a=I_aE\). A compact flavor circle is the intended application, although the existence proof only needs a globally defined such Killing field.

On \(r=1\), set

\[
h=|k|^2,
\qquad \mu_a=\frac12\langle k,I_aE\rangle,
\qquad M=\max_L h>0.
\]

The signs of the moment maps are a convention. The standard hyperkähler-cone homothety, three R-symmetry fields, and algebraic moment-map relation are described in [de Wit–Roček–Vandoren, equations (1.1), (1.2), and (2.1)–(2.3)](https://arxiv.org/html/hep-th/0104215#S2).

**Theorem.** There is a point \(p_*\in L\) and a unit vector \(a\in\mathbb R^3\) such that

\[
\boxed{k(p_*)=\sqrt M\,I_aE(p_*).}
\]

In fact, one may use any fixed member of the parallel complex-structure triple, and every connected component of the maximum set contains such a point. Equivalently,

\[
\boxed{\max_L|k|^2=4\max_L|\boldsymbol\mu|^2.}
\]

This is an existential statement. It does not say that every point attaining \(M\) is aligned.

## Moment-map identities

Write \(K=\nabla k\). The Killing equation makes \(K\) skew-adjoint, while tri-holomorphicity gives \([K,I_a]=0\). Since \([E,k]=0\) and \(\nabla E=I\), one has \(KE=k\). Differentiating the displayed moment map then gives

\[
\nabla_{\mathcal C}\mu_a=-I_ak.
\]

The functions \(\mu_a\) have radial homogeneity two. Their link gradients are therefore

\[
Z_a:=\nabla_L\mu_a=-I_ak-2\mu_aE.
\tag{1}
\]

Quaternionic orthogonality yields the useful matrix identity

\[
\boxed{\langle Z_a,Z_b\rangle
=h\delta_{ab}-4\mu_a\mu_b.}
\tag{2}
\]

In particular \(4|\boldsymbol\mu|^2\le h\). Equality holds precisely when \(k\) lies in the quaternionic vertical span of \(E\), namely \(\operatorname{span}\{I_aE\}\). At a critical point of one moment component, equation (1) gives the stronger one-axis alignment \(k=2\mu_aI_aE\).

## A subharmonicity identity

The extra hyperkähler structures provide the identity that is absent for a general Kähler cone. For any tangent vector \(v\), curvature invariance under each parallel complex structure and the first Bianchi identity imply

\[
\sum_{a=1}^3 R(v,I_av,v,I_av)=0.
\tag{3}
\]

For example, with \(I=I_1,J=I_2,K_3=I_3\), the three terms become, up to the same curvature convention,

\[
-R(v,Iv,Jv,K_3v),\quad
R(v,Jv,Iv,K_3v),\quad
-R(v,K_3v,Iv,Jv),
\]

whose sum vanishes by Bianchi. This does not require nonnegative sectional curvature.

For the squared length of a Killing field, the Hessian formula and (3), evaluated on the three vectors \(I_ak\), give

\[
\sum_a\operatorname{Hess}_{\mathcal C}h(I_ak,I_ak)
=6|Kk|^2.
\tag{4}
\]

The curvature terms cancel in the sum; \(KI_ak=I_aKk\) fixes the three norm terms. Also \(\nabla_{\mathcal C}h=-2Kk\). On the unit link, radial homogeneity gives

\[
|Kk|^2=h^2+\frac14|\nabla_Lh|^2.
\]

For a link-tangent vector \(Z\), the cone Hessian obeys

\[
\begin{aligned}
\operatorname{Hess}_{\mathcal C}h(Z,Z)
&=\operatorname{Hess}_Lh(Z,Z)+2h|Z|^2,\\
\operatorname{Hess}_{\mathcal C}h(E,Z)&=Zh,\qquad
\operatorname{Hess}_{\mathcal C}h(E,E)=2h.
\end{aligned}
\]

Substitute \(I_ak=-Z_a-2\mu_aE\) from (1) into (4), and use \(\sum_a|Z_a|^2=3h-4|\boldsymbol\mu|^2\). The radial terms cancel, leaving

\[
\boxed{
\sum_a\operatorname{Hess}_Lh(Z_a,Z_a)
+4\sum_a\mu_aZ_ah
=\frac32|\nabla_Lh|^2\ge0.
}
\tag{5}
\]

Thus \(h\) is subharmonic for the smooth degenerate elliptic operator

\[
\mathscr L
=\sum_a Z_a^2+
\left(4\sum_a\mu_aZ_a-\sum_a\nabla_{Z_a}Z_a\right).
\tag{6}
\]

The parenthesized expression is a first-order drift vector field. No bracket-generating hypothesis is asserted or needed below.

## Propagation to an aligned orbit

Let \(S=\{p:h(p)=M\}\). The maximum-propagation theorem for a smooth sum-of-squares operator states that, when \(\mathscr Lu\ge0\), its positive maximum set is invariant under the flows of each squared vector field. This is the local propagation statement, not the stronger conclusion that a maximum makes \(u\) constant everywhere. [Bony, Proposition 3.1 and Theorem 3.1, pp. 285–286](https://www.numdam.org/article/AIF_1969__19_1_277_0.pdf)

Apply it to (5)–(6). Every \(Z_a\) flow starting in \(S\) stays in \(S\). Compactness makes these smooth vector fields complete. Along a \(Z_a\) trajectory in \(S\), equation (2) gives

\[
\frac{d\mu_a}{dt}=M-4\mu_a^2,
\qquad
\frac{d\mu_b}{dt}=-4\mu_a\mu_b\quad(b\ne a).
\tag{7}
\]

If the initial point is not already aligned with the chosen axis, \(|\mu_a|<\sqrt M/2\), and the first equation has the explicit solution

\[
\mu_a(t)=\frac{\sqrt M}{2}
\tanh\left(2\sqrt M\,t+
\operatorname{arctanh}\frac{2\mu_a(0)}{\sqrt M}\right).
\]

It tends to \(\sqrt M/2\) as \(t\to\infty\). Any accumulation point \(p_*\) exists by compactness and remains in \(S\). Equation (2) implies \(Z_a(p_*)=0\), and (1) then gives \(k(p_*)=\sqrt M I_aE(p_*)\). The limit belongs to the same connected component of the closed maximum set. If the initial point has \(\mu_a=\sqrt M/2\), it is already positively aligned. If instead \(\mu_a=-\sqrt M/2\), its \(Z_a\) flow is stationary, but an \(SU(2)\) half-turn rotating \(I_a\) to \(-I_a\) sends it to a positively aligned point. The function \(h\) is \(SU(2)\)-invariant because the flavor field commutes with that action, and the connected \(SU(2)\) orbit remains in the same component of \(S\). This supplies the positive sign for any chosen axis.

This proves the theorem. The equality of the two maxima follows from \(4|\boldsymbol\mu|^2\le h\) and its saturation at \(p_*\). Since \([k,I_aE]=0\), equality of the vector fields at \(p_*\) extends along the corresponding orbit and, by homogeneity, along its cone ray.

## Why pointwise alignment is false

On flat \(\mathbb H^2\), use right quaternionic multiplication for the parallel complex structures and let the flavor circle act by simultaneous left multiplication:

\[
k(q_1,q_2)=(iq_1,iq_2).
\]

It is tri-holomorphic and has \(|k|^2=|q_1|^2+|q_2|^2=1\) at every point of \(S^7\). At

\[
p=\frac1{\sqrt2}(1,j),
\]

alignment would require one imaginary quaternion \(u\) with \(q_iu=iq_i\) for both components. The first equation forces \(u=i\), while the second would require \(ji=ij\), which is false. All three moment maps vanish at this point. Nevertheless points such as \((1,0)\) are aligned maximizers. The theorem propagates the nonaligned maximum toward one of those points; it does not discard the nonaligned configurations.

This also explains why the [quartically isolated non-Reeb Kähler example](kahler-saturation.md) cannot be transferred unchanged to a smooth hyperkähler cone. Here a nonaligned maximum must remain a maximum along the nontrivial moment-gradient trajectories. Its degeneracy cannot be lifted in all those directions while preserving the hypotheses.

## Protected-ring consequence

Normalize the Euler weight of a holomorphic homogeneous function by \(Ef=\ell f\). In the moduli EFT of a \(d\)-dimensional CFT, its protected scaling dimension is \(m_d\ell\), where \(m_d=(d-2)/2\). Euler weight and CFT scaling dimension should not be conflated.

Suppose, additionally, that this complex cone is identified with an affine Higgs chiral ring whose homogeneous functions separate \(p_*\) from the apex, and whose nonzero functions represent nonnull protected operators. Decompose such a function into homogeneous flavor eigenfunctions. At least one positive-degree component \(f\) is nonzero at \(p_*\). In the complex structure \(I_a\), holomorphicity gives

\[
\xi_af=i\ell f,
\qquad kf=iq_f f.
\]

At \(k=c\xi_a\), with \(c=\sqrt M\), evaluation at \(p_*\) gives

\[
\boxed{q_f=c\ell,\qquad
\Delta_f=m_d\ell=\frac{m_d}{c}q_f.}
\tag{8}
\]

The function is nonnilpotent because \(f(p_*)\ne0\). Its powers therefore provide a protected tower at exactly the classical projected slope. Indeed the leading homogeneous scalar energy minimized over the link is \(m_d Q/\sqrt M\), while motion on the aligned orbit is the corresponding supersymmetric R-orbit. The exact tower supplies

\[
\Delta_{\min}(nq_f)\le\frac{m_d}{c}nq_f.
\]

This is an upper bound on the full charge minimum. A superconformal R-bound alone does not turn it into a bound for arbitrary flavor charge. Other operators, mixed branches, or states below the tower remain possible. The abstract [product-tail obstruction](product-tail-obstruction.md) already shows why an exact linear tower does not by itself prove weak superadditivity of a lower spectrum.

For a closed flavor circle and the standard closed \(\xi_a\) circle, \(c\) is rational: an irrational relation \(k-c\xi_a=0\) at \(p_*\) would generate a dense subgroup of their two-torus stabilizer, forcing \(\xi_a(p_*)=0\), impossible on the unit link. Equation (8) gives the same rational relation directly when an integral homogeneous coordinate ring is available.

## Boundary of the result

The maximum theorem requires a smooth compact link. Many Higgs cones have singular strata at nonzero radius. A maximum can lie on such a stratum, and a moment-gradient trajectory can approach it; the smooth maximum-propagation proof does not automatically pass through that point. The abelian quotient proof covers the metric quotient directly, but a corresponding general stratified theorem is not claimed here.

The result also assumes tri-holomorphic flavor symmetry. A generic holomorphic circle in a merely Kähler cone does not obey the curvature cancellation (3), and an internal circle containing R-symmetry need not commute with every \(I_a\). Neither case is covered.

Within its geometric scope, the theorem supplies an aligned classical minimizing orbit and, under the stated chiral-ring identification, an exact protected tower at that slope. It excludes an everywhere-non-BPS maximizing set as a source of an above-line correction. It leaves the full CFT lower bound, other phases, singular geometry, and exact sublattice superadditivity unresolved.
