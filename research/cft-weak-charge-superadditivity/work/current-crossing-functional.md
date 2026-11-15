# Current crossing functional

Status: derived crossing-subsystem obstruction and exact block-coefficient calculation, 2026-11-15. Independent review is pending. This note supplies neither a full-CFT counterexample nor a proof of weak charge superadditivity.

The question is whether the Ward coefficients of an internal current and a local stress tensor can turn reflection-positive scalar crossing into a uniform charge-growth estimate. There is an exact obstruction to the simplest neutral-channel functional for every sufficiently heavy external scalar. A specified stress coefficient changes the functional problem, and charged-channel crossing detects information absent from the neutral subsystem.

## Convention

Write the spacetime dimension as \(d\), the external charged scalar dimension as \(\delta\), and an exchanged primary dimension as \(\Delta\). Normalize

\[
\langle O(x)O^\dagger(0)\rangle=|x|^{-2\delta}.
\]

For the alternating ordering, define

\[
\langle O(x_1)O^\dagger(x_2)O(x_3)O^\dagger(x_4)\rangle
=\frac{N(u,v)}{(x_{12}^2x_{34}^2)^\delta},
\qquad
u=\frac{x_{12}^2x_{34}^2}{x_{13}^2x_{24}^2},
\quad
v=\frac{x_{14}^2x_{23}^2}{x_{13}^2x_{24}^2}.
\]

Choose neutral conformal blocks \(b_{\Delta,\ell}\) with the reflection-positive sign convention:

\[
N(u,v)=1+\sum_{\mathcal O}p_{\mathcal O}b_{\Delta,\ell}(u,v),
\qquad p_{\mathcal O}\ge0.
\]

In four dimensions these are \(b_{\Delta,\ell}=(-1)^\ell g_{\Delta,\ell}\), where \(g\) is the block in [Poland–Simmons-Duffin, arXiv:1009.2087, Sections 2.1–2.3](https://arxiv.org/abs/1009.2087). Explicitly,

\[
b_{\Delta,\ell}(z,\bar z)
=\frac{1}{2^\ell}\frac{z\bar z}{z-\bar z}
\left[k_{\Delta+\ell}(z)k_{\Delta-\ell-2}(\bar z)
-(z\leftrightarrow\bar z)\right],
\]

\[
k_\beta(z)=z^{\beta/2}{}_2F_1(\beta/2,\beta/2;\beta;z),
\qquad k_0(z)=1,
\qquad u=z\bar z,
\quad v=(1-z)(1-\bar z).
\]

The alternating crossing relation is

\[
v^\delta N(u,v)=u^\delta N(v,u).
\]

Define

\[
F^{(\delta)}_{\Delta,\ell}(u,v)
=\frac{v^\delta b_{\Delta,\ell}(u,v)
-u^\delta b_{\Delta,\ell}(v,u)}{u^\delta-v^\delta}.
\]

Its continuous limit is understood on \(u=v\). Removing the identity gives

\[
1=\sum_{\mathcal O}p_{\mathcal O}F^{(\delta)}_{\Delta,\ell}.
\tag{1}
\]

For equal external dimensions, the blocks depend on the external dimension differences, which vanish, rather than on \(\delta\) separately. The external dimension remains in the crossing vectors \(F^{(\delta)}\). This distinction is essential below.

## Homogeneous ray

**Proposition.** Let \(d\ge3\) and \(\delta\ge d-2\). The neutral crossing equation admits a nonzero homogeneous solution with a nonnegative unitary block expansion, no identity, and a strictly positive coefficient for a spin-one conserved current.

Set

\[
a=\frac{d-2}{2},
\qquad \beta=\delta-a\ge a,
\qquad
H_\delta(u,v)=\left(\frac uv\right)^a+
\left(\frac uv\right)^\beta.
\tag{2}
\]

Then

\[
v^\delta H_\delta(u,v)=u^a v^\beta+u^\beta v^a
=u^\delta H_\delta(v,u).
\tag{3}
\]

To prove block positivity, consider a unitary complex generalized free scalar of dimension \(\gamma\ge a\). Wick contraction gives its alternating correlator

\[
N_\gamma^{\mathrm{GFF}}(u,v)=1+\left(\frac uv\right)^\gamma.
\]

Its neutral OPE has nonnegative squared coefficients. The identity is exactly the first term, so \((u/v)^\gamma\) has a positive expansion without an identity. This applies to both \(\gamma=a\) and \(\gamma=\beta\). Because the equal-external-dimension blocks themselves do not depend on \(\gamma\), the two expansions can be added and used in (3).

At \(\gamma=a\), the generalized free scalar is the ordinary free complex scalar. Its neutral bilinear spectrum contains a conserved current at \((\Delta,\ell)=(d-1,1)\), a stress tensor at \((d,2)\), and the conserved higher-spin tower, with positive coefficients. Thus

\[
H_\delta=\sum h_{\Delta,\ell}b_{\Delta,\ell},
\qquad h_{\Delta,\ell}\ge0,
\qquad h_{d-1,1}>0,
\]

and (3) implies

\[
0=\sum h_{\Delta,\ell}F^{(\delta)}_{\Delta,\ell}.
\tag{4}
\]

**Functional consequence.** There is no linear functional \(\alpha\) satisfying all three conditions

\[
\alpha(F^{(\delta)}_{d-1,1})>0,
\qquad
\alpha(F^{(\delta)}_{\Delta,\ell})\ge0
\quad\text{for every allowed nonidentity neutral block},
\]

and interchangeability with the convergent positive block sum in (4). Applying such a functional would make the right side of (4) strictly positive. Finite derivative functionals at an interior Euclidean point obey the required interchange under ordinary OPE convergence.

This is an obstruction for every \(\delta\ge d-2\), not only a failure of a particular derivative truncation. It also excludes a certificate which is nonnegative on every block and strictly positive on a positive combination of the current and stress blocks.

Equivalently,

\[
N_M(u,v)=1+\left(\frac uv\right)^\delta+M H_\delta(u,v),
\qquad M\ge0,
\tag{5}
\]

satisfies normalized neutral crossing with a nonnegative unitary block expansion and arbitrarily large current coefficient. This is only a solution of that subsystem. The generalized free constituent with dimension above its free value need not have its own local stress tensor; the free constituent introduces conserved higher-spin exchanges; and no complete set of correlators and Ward identities has been constructed for (5).

## Stress exception

Suppose the full coefficient of the conserved spin-two block is separately specified or upper bounded. A current-bound functional can then be negative on that block, because its total contribution can be moved to the known side of (1). The proposition does not exclude this strategy. Specifying only the Ward coefficient of a chosen stress tensor need not suffice: the target scope permits nonunique stress tensors, and additional orthogonal conserved spin-two operators contribute to the same conformal block.

There is an exact cost in four dimensions. With the block convention above, the free scalar contraction has the expansion

\[
\frac uv=\sum_{\ell=0}^\infty h_\ell b_{\ell+2,\ell}(u,v),
\qquad
h_\ell=\frac{2^\ell(\ell!)^2}{(2\ell)!}.
\tag{6}
\]

In particular,

\[
h_0=1,\qquad h_J=h_1=1,\qquad h_T=h_2=\frac23.
\]

These first coefficients can also be read directly from the expansions of \(k_2,k_4,k_6\). For every \(\delta>2\), the second monomial in (2) has lowest spin-one dimension \(2\beta+1>3\) and lowest spin-two dimension \(2\beta+2>4\); it introduces no additional current or stress block. At \(\delta=2\), the two monomials coincide and double both coefficients.

Normalize \(\alpha(F_J)=1\), allow \(\alpha(F_T)\) to be negative, and require positivity on every other allowed block. Equation (4) then implies

\[
0=1+\frac23\alpha(F_T)+R,
\qquad R\ge0,
\qquad
\boxed{\alpha(F_T)\le-\frac32}.
\tag{7}
\]

At the endpoint \(\delta=2\), divide (4) by the common factor two before applying this argument.

For comparison with physical normalizations, use

\[
\langle J_\mu(x)J_\nu(0)\rangle
=\frac{12\tau}{(2\pi)^4}\frac{I_{\mu\nu}(x)}{|x|^6},
\]

\[
\langle T_{\mu\nu}(x)T_{\rho\sigma}(0)\rangle
=\frac{40c}{\pi^4}\frac{I_{\mu\nu,\rho\sigma}(x)}{|x|^8}.
\]

Here \(I_{\mu\nu,\rho\sigma}\) denotes the symmetric traceless inversion tensor. The Ward coefficients in the present block convention are

\[
p_J=\frac{q^2}{3\tau},
\qquad
p_T=\frac{\delta^2}{90c}.
\tag{8}
\]

These normalizations and the current-bound functional are given in [Poland–Simmons-Duffin, Sections 4.2–4.3](https://arxiv.org/abs/1009.2087). Their finite derivative calculation establishes useful light-external-dimension bounds; it does not provide the uniform heavy bound considered here.

If the Ward coefficient in (8) is the full spin-two block coefficient, as when the stress tensor is unique, applying the modified functional to (1) gives

\[
\frac{q^2}{3\tau}
\le A(\delta)+B(\delta)\frac{\delta^2}{90c},
\qquad
A(\delta)=\alpha(1),
\quad B(\delta)=-\alpha(F_T)\ge\frac32.
\tag{9}
\]

Equation (9) is conditional on finding the functional and knowing the full spin-two coefficient. In general that coefficient is \(P_T=\delta^2/(90c)+P_T^{\mathrm{extra}}\), with \(P_T^{\mathrm{extra}}\ge0\), and the valid bound instead reads \(p_J\le A(\delta)+B(\delta)P_T\). Because \(B\ge3/2>0\), an unknown extra contribution cannot be dropped; an upper bound on the total \(P_T\) would suffice. Equation (7) is a necessary condition on any such functional with the stated positivity domain. It is not a proof that its total right side is bounded below by a quadratic polynomial: \(A(\delta)\) has not been controlled and might have either sign. It does show that the known spin-two contribution cannot be assigned an arbitrarily small coefficient within this functional class.

Thus finite \(C_T\) is not immaterial. Specifying the full spin-two coefficient can remove the unbounded direction of the neutral cone, but the chosen stress tensor's Ward coefficient alone does not do so in the permitted nonunique-stress setting. Whether there is a uniformly controlled family of these stress-exempt functionals remains open. A bound on one scalar's \(q\) and \(\delta\), even if obtained, would still require a separate argument to control charged ground-state increments; charge ground states have not been assumed scalar.

## Charged-channel test

The following exact four-dimensional calculation shows that charged crossing can constrain a ray invisible to neutral crossing. It does not optimize over all possible correlators.

Take \(\delta=2\) and use the one-monomial normalization

\[
N_M(u,v)=1+M\frac uv+\left(\frac uv\right)^2,
\qquad M\ge0.
\tag{10}
\]

Define the charged ordering by

\[
\langle O(x_1)O(x_2)O^\dagger(x_3)O^\dagger(x_4)\rangle
=\frac{C_M(u,v)}{(x_{12}^2x_{34}^2)^2}.
\]

Exchanging points 2 and 3 sends \((u,v)\) to \((1/u,v/u)\) and changes the prefactor. Therefore

\[
C_M(u,v)=u^2 N_M(1/u,v/u)
=u^2+\left(\frac uv\right)^2+M\frac{u^2}{v}.
\tag{11}
\]

Only even spins occur in this charged OPE, and their positive block convention agrees with \(b\).

Set \(u=z\bar z\). Through total degree two after factoring out \(u^2\), equation (11) gives

\[
\frac{C_M}{u^2}
=(2+M)+(2+M)(z+\bar z)
+(3+M)(z^2+\bar z^2)+(4+M)z\bar z+O_3.
\tag{12}
\]

Here \(O_3\) collects terms of total degree at least three in \(z,\bar z\). The needed block expansions are

\[
\frac{b_{4,0}}{u^2}
=1+(z+\bar z)+\frac9{10}(z^2+\bar z^2)
+\frac{16}{15}z\bar z+O_3,
\]

\[
\frac{b_{6,2}}{u^2}
=\frac14(z^2+z\bar z+\bar z^2)+O_3,
\qquad
\frac{b_{6,0}}{u^2}=z\bar z+O_3.
\tag{13}
\]

For example, \(k_2(z)=z+z^2/2+z^3/3+\cdots\) and \(k_4(z)=z^2+z^3+9z^4/10+\cdots\) give the \(b_{4,0}\) coefficients directly. Matching the leading term and the \(z^2+\bar z^2\) term fixes

\[
p_{4,0}=2+M,
\qquad
p_{6,2}=4\left[(3+M)-\frac9{10}(2+M)\right]
=\frac{24+2M}{5}.
\tag{14}
\]

The remaining \(z\bar z\) coefficient is

\[
\begin{aligned}
p_{6,0}
&=(4+M)-\frac{16}{15}(2+M)-\frac14\frac{24+2M}{5}\\
&=\boxed{\frac{4-M}{6}}.
\end{aligned}
\tag{15}
\]

Analyticity of this explicit correlator and positivity preclude additional lower noninteger powers; identical external bosons exclude odd spin. Thus the displayed coefficient is not contaminated by an unaccounted lower-dimension block. Positivity in the charge-\(2q\) channel requires

\[
M\le4.
\tag{16}
\]

The endpoint is consistent with the actual free-complex-scalar composite \(O=\phi^2/\sqrt2\), whose normalized Wick correlator has \(M=4\). This check is only a normalization check. The result is a necessary constraint within the one-parameter family (10); it is not a general bound \(p_J\le4\) for every dimension-two scalar in every four-dimensional CFT.

## Remaining gap

The homogeneous-ray result rules out a broad neutral functional strategy for all heavy scalar dimensions, even before attempting uniformity in charge. The stress exception identifies a precise way that additional local data can evade this obstruction. The charged-channel calculation shows that a second positive OPE can remove an otherwise unbounded neutral direction.

A general theorem would need a mixed or fully charged crossing certificate with controlled dependence on the heavy external dimensions, or another CFT argument relating those constraints to \(f(q+k)-f(q)\). Neither the positive homogeneous ray nor the restricted family (10) settles that problem. The missing normalized matrix-element estimate remains the one isolated in [the quantitative charge bridge](charge-bridge.md).
