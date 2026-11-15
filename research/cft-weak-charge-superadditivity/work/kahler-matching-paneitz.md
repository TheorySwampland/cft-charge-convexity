# Supersymmetric Paneitz contribution to the finite large-charge constant

Status: an explicit, globally smooth superconformal EFT interaction gives a positive finite cylinder-energy contribution on the non-Reeb helix from [the saturation construction](kahler-saturation.md), while its flat-space order-$p^4$ scalar forward contribution has the usual nonnegative sign at every smooth moduli vacuum. This closes the narrower question of whether the simple first-derivative D-term exhausts the possible sign. It does not provide a unitary UV CFT, determine the total finite constant after matching, or resolve weak charge superadditivity. The derivation is new work and remains subject to review.

## Setting

Use a four-dimensional $\mathcal N=1$ two-derivative sigma model on a Kähler cone. The ordinary radial-quantization cylinder has unit spatial radius, Lorentzian signature $(-+++)$, background R-symmetry connection zero, and

\[
R=6,\qquad R^{00}=0,\qquad \operatorname{Vol}(S^3)=2\pi^2.
\]

The higher-derivative interaction is treated perturbatively in the large-modulus EFT. Set the matter auxiliary fields, gravitino, and old-minimal supergravity auxiliaries to zero when evaluating the bosonic background. A four-derivative action used as a fundamental kinetic theory would have additional degrees of freedom; no such interpretation is used here.

On the open set $z_1z_2\ne0$, introduce weight-zero chiral fields

\[
Y=\frac{z_2}{z_1},\qquad Z=\log Y.
\]

The physical flavor circle acts by $(z_1,z_2)\mapsto(e^{i\vartheta}z_1,e^{-i\vartheta}z_2)$, hence $Z\mapsto Z-2i\vartheta$. A branch change of the logarithm is a constant shift. The derivative action below is invariant under these shifts.

At the balanced orbit of the explicit saturation cone,

\[
Y(t)=e^{-2i\mu t},\qquad Z(t)=-2i\mu t,
\qquad \mu=\frac{3}{\sqrt5}.
\]

This note takes the background and its fluctuation analysis from the saturation construction without repeating them.

## Actual superconformal invariant

For a super-Weyl-inert chiral field $Z$, Kuzenko gives the invariant

\[
I[Z]=\frac1{16}\int d^{4|4}z\,E\left[
(\mathcal D^2 Z)(\bar{\mathcal D}^2\bar Z)
-8\mathcal D^\alpha Z\,G_{\alpha\dot\alpha}
\bar{\mathcal D}^{\dot\alpha}\bar Z\right].
\]

Here $G_{\alpha\dot\alpha}$ is the supergravity torsion superfield. Super-Weyl invariance, rather than scale invariance alone, is explicit. The same paper supplies a coordinate-invariant extension to arbitrary Kähler targets. [Kuzenko, equations (2.1) and (2.8)](https://arxiv.org/html/2006.00966#S2.SS1)

With the auxiliary and fermionic fields specified above set to zero, the scalar component is the complex Paneitz action. Normalize its coefficient $c$ so that its derivative representative is

\[
\mathcal L_P
=c\left[
(\Box Z)(\Box\bar Z)
-2\left(R^{\mu\nu}-\frac13Rg^{\mu\nu}\right)
\partial_\mu Z\,\partial_\nu\bar Z
\right].
\tag{1}
\]

The corresponding fourth-order operator is

\[
P_4=\Box^2+\nabla_\mu\left[
\left(2R^{\mu\nu}-\frac23Rg^{\mu\nu}\right)\nabla_\nu
\right].
\]

The supersymmetric Paneitz identification with vanishing supergravity auxiliaries is stated by Levy–Oz–Raviv-Moshe; their flat component action fixes the positive relative normalization of the scalar fourth-derivative term. The bilinear's phase symmetry gives the same operator for its real and imaginary scalar components. Their nonunitary Liouville theory is used only as a source for this off-shell invariant, not as an admissible CFT example. [Equations (3), (4), (16), and (27)](https://arxiv.org/html/1810.02746)

## Cylinder evaluation

For a homogeneous field, equation (1) reduces to

\[
\mathcal L_P
=c\left[|\ddot Z|^2-4|\dot Z|^2\right].
\tag{2}
\]

The logarithmic helix has $\ddot Z=0$ and $|\dot Z|^2=4\mu^2$. Therefore

\[
\mathcal L_P\big|_{\rm helix}=-16c\mu^2.
\tag{3}
\]

The first-order fixed-charge change of the optimized energy is minus the perturbing Lagrangian evaluated on the unperturbed saddle. This follows from the envelope theorem applied to the fixed-charge Routhian; changes in the radius, angular velocity, and shape cancel to this order by the leading stationarity equations. Consequently,

\[
\delta E_Q=32\pi^2c\mu^2
=\frac{288\pi^2}{5}c.
\tag{4}
\]

In particular, $c>0$ produces a positive order-$Q^0$ contribution. The interaction has no radial-field dependence, so its value does not grow with the large cone radius. The fact that the leading shape maximum is quartically flat does not alter this constant evaluation; shape readjustment requires a separate analysis of lower-order corrections, not a change of (3).

There is a boundary-term subtlety. Since $Z$ is linear in time, $P_4Z=0$. This does not make the energy vanish. Writing the action as $\bar ZP_4Z$ differs from (1) by boundary terms involving the unwrapped logarithm. That logarithm is not a single-valued function around the compact flavor orbit. The manifest derivative superspace action and (1) are the appropriate shift-invariant representatives for computing the charge and energy. Even an ordinary kinetic term has nonzero energy on a linear solution of its equations of motion.

## Local flat-space forward sign

Let $g_{a\bar b}$ and $\Gamma^a{}_{bc}$ denote the leading two-derivative cone metric and connection, not an auxiliary target metric used to define a nonlinear Paneitz action. For the holomorphic scalar function $Z(z)$, define

\[
H_{ab}=\partial_a\partial_b Z
-\Gamma^c{}_{ab}\partial_c Z.
\]

The leading flat sigma-model equations imply

\[
\Box Z=H_{ab}\,\partial_\mu z^a\partial^\mu z^b.
\tag{5}
\]

Thus, up to leading equations of motion, the flat order-$p^4$ scalar interaction from (1) is

\[
\mathcal L_{P,\rm flat}\simeq
c\,H_{ab}\bar H_{\bar c\bar d}
(\partial z^a\cdot\partial z^b)
(\partial\bar z^{\bar c}\cdot\partial\bar z^{\bar d}).
\tag{6}
\]

Its Hermitian coefficient tensor is positive semidefinite for $c\ge0$. In canonically normalized tangent coordinates, the forward elastic coefficient for complex polarizations $u,v$ is proportional to

\[
c\,|H(u,v)|^2\ge0.
\]

The contraction $H(u,u)\overline{H(v,v)}$ occurs with $t^2$ and drops out in the forward limit. Hence the positive cylinder shift in (4) is compatible with the ordinary local order-$p^4$ scalar forward sign. This is a tree-level EFT compatibility statement, not a complete dispersion-relation analysis with massless subtraction, higher-order terms, and all states included.

Equation (6) need not vanish: the Paneitz term is not generally an entirely redundant operator once $Z$ is a nonlinear function of the physical cone coordinates. If $\chi$ is the holomorphic cone homothety, $\chi Z=0$ and $\nabla_a\chi^b=\delta_a{}^b$ imply

\[
H(\chi,v)=-dZ(v).
\]

Thus it has a nontrivial mixed radial/flavor amplitude whenever $dZ(v)\ne0$, even though it vanishes for a purely radial pair.

The same reasoning clarifies why the curvature term survives on the helix. On the cylinder the conformal potential adds a term proportional to $\chi^a$ to the leading field equation. Contracting it with $dZ$ gives zero because $\chi Z=0$. Equation (5) therefore still holds on the leading cylinder solution. Its left-hand side is zero for the linear logarithm, while $|\dot Z|^2$ is nonzero. The surviving energy contribution is the curved completion, not a negative flat forward coefficient.

One may also add the standard weight-zero first-derivative superinvariant with bosonic coefficient $\lambda$,

\[
\mathcal L_D=\lambda(\partial Z)^2(\partial\bar Z)^2,
\qquad \lambda\ge0.
\]

It adds another positive semidefinite flat coefficient. With $\omega=2\mu$, the combined fixed-charge contribution is

\[
\delta E_Q=2\pi^2\left(4c\omega^2-\lambda\omega^4\right)>0
\quad\text{if}\quad 0\le\lambda<\frac{4c}{\omega^2}.
\]

For the concrete orbit this interval is $0\le\lambda<5c/9$. The sign effect is therefore not removed merely by demanding a strictly positive extra coefficient in the flavor direction.

## Global patching

The flat target metric $|dZ|^2=|dY|^2/|Y|^2$ is singular at the two axes, so the local logarithmic expression alone is not a globally smooth action on the entire projective ratio sphere. This patch issue can be removed at the level of the superconformal invariant.

Here is an explicit smooth completion. Define the smooth step function

\[
b(x)=
\begin{cases}
e^{-1/x},&x>0,\\
0,&x\le0,
\end{cases}
\qquad
\mathsf s(x)=\frac{b(x)}{b(x)+b(1-x)},
\]

and the even cutoff $\chi(t)=1-\mathsf s((t^2-1)/3)$. It equals one for $|t|\le1$ and zero for $|t|\ge2$. For $s=|Y|^2>0$, set

\[
h(s)=\frac{\chi(\log s)}{s}
+\frac{1-\chi(\log s)}{(1+s)^2}.
\tag{7}
\]

This metric is positive and $\mathsf U(1)$ invariant. It is exactly $|dY|^2/|Y|^2$ on $e^{-1}\le|Y|^2\le e$, and exactly the Fubini–Study metric for $|Y|^2\le e^{-2}$ or $|Y|^2\ge e^2$. In the second coordinate $W=1/Y$, the metric coefficient is $h(1/|W|^2)/|W|^4$. Since $\chi$ is even, this equals $h(|W|^2)$, which is smooth and positive at $W=0$. Thus (7) gives a globally regular positive metric on $\mathbb{CP}^1$, including both axes. Every Hermitian metric in complex dimension one is Kähler. This auxiliary target metric is separate from the leading physical cone metric.

Insert this target metric into Kuzenko's covariant superconformal action, whose first structure is

\[
\frac1{16}\int d^{4|4}z\,E\,h_{I\bar J}
\left[
\nabla^2Y^I\bar\nabla^2\bar Y^{\bar J}
-8\mathcal D^\alpha Y^I G_{\alpha\dot\alpha}
\bar{\mathcal D}^{\dot\alpha}\bar Y^{\bar J}
\right],
\]

where $\nabla^2Y^I=\mathcal D^2Y^I+\Gamma[h]^I{}_{JK}\mathcal D Y^J\mathcal D Y^K$. Its coefficient may be multiplied by $c$. In the annulus, the coordinate $Z=\log Y$ makes $h$ constant and its curvature zero. The interaction therefore agrees exactly with the quadratic Paneitz invariant in an open neighborhood of the orbit, without needing to infer the general nonlinear component expansion. The globally covariant action allows additional quartic tensor terms. [Grasso–Kuzenko, equations (1.1)–(1.2)](https://arxiv.org/html/2302.00957#S1)

Multiplying this global invariant by $c>0$ gives precisely the positive local flat coefficient in (6) and positive cylinder shift in (4); no Euclidean/Lorentzian sign reversal or change of coefficient is involved.

### Global scalar forward sign

Choose the independent target-curvature quartic coefficient in Kuzenko's equation (2.8) to be zero. This is allowed for $\mathcal N=1$; the extra restriction from extended supersymmetry is not imposed. The resulting globally smooth invariant has a nonnegative scalar forward coefficient everywhere, as follows directly in superspace.

The leading flat-superspace sigma-model equation is

\[
D^2K_{\bar a}
=g_{b\bar a}\left(D^2z^b+
\Gamma[g]^b{}_{cd}D^\alpha z^cD_\alpha z^d\right)=0.
\]

Define the covariant second derivative of the holomorphic map from the cone to the auxiliary ratio sphere,

\[
B_{ab}=
\partial_a\partial_bY
-\Gamma[g]^c{}_{ab}\partial_cY
+\Gamma[h]^Y{}_{YY}\partial_aY\partial_bY.
\]

The two connections refer to different metrics: $g$ is the physical two-derivative cone metric, while $h$ is the freely chosen auxiliary metric in the four-derivative invariant. The superspace chain rule and leading equations give

\[
\nabla[h]^2Y\simeq B_{ab}D^\alpha z^aD_\alpha z^b.
\]

Since the flat supergravity torsion is zero, the full invariant is therefore equivalent at this derivative order to

\[
\frac{c}{16}\int d^{4|4}z\,
h_{Y\bar Y}B_{ab}\bar B_{\bar c\bar d}
D^\alpha z^aD_\alpha z^b
\bar D_{\dot\alpha}\bar z^{\bar c}
\bar D^{\dot\alpha}\bar z^{\bar d}.
\tag{8}
\]

Its scalar coefficient is the positive semidefinite tensor

\[
T_{ab\bar c\bar d}
=c\,h_{Y\bar Y}B_{ab}\bar B_{\bar c\bar d},
\qquad c\ge0.
\]

Consequently the ordinary scalar forward coefficient is proportional to $c h|B(u,v)|^2\ge0$ at every smooth vacuum, including outside the annulus. The tensor is coordinate covariant, so the $W=1/Y$ chart establishes the same statement at the second axis. No compensating negative coefficient or unchecked target-curvature component is required for this reduction. On the annulus, changing to $Z=\log Y$ recovers (6).

This establishes global regularity and the ordinary tree-level scalar forward sign, with the positive cylinder contribution (4). It still does not establish all dispersion inequalities, a UV completion, or the total matched finite constant.

## Matching boundary

The operator is matter-dependent and vanishes when the ratio field is constant. It is not a pure background curvature counterterm. Pure background counterterms shift the charged and vacuum cylinder energies together and cannot tune $\Delta(Q)=E_Q-E_0$.

Nevertheless, (4) is only one contribution to the finite large-charge coefficient. A complete CFT fixes the Wilson coefficient together with anomaly matching, the UV vacuum subtraction, the remaining four-derivative couplings, and the fluctuation contribution. The EFT at large cone radius cannot compute the CFT vacuum energy at the cone tip. In particular, the freedom to write this invariant does not prove that $c$ can be varied independently of the total anomaly contribution in an actual SCFT.

The established implication is narrower and useful: **superconformal invariance, global regularity away from the cone apex, and the ordinary scalar forward-positivity sign do not, by themselves, force each allowed four-derivative contribution to the finite non-Reeb cylinder energy to be nonpositive.** The positive term (4) supplies an explicit missing structure in the first-derivative-D-term-only argument. A full UV-realizable model with the required saturated leading spectrum and positive total constant is still missing.

A subsequent [heavy-chiral exchange calculation](kahler-heavy-exchange.md) exhibits a concrete matching constraint: the same healthy tree exchange that supplies a Paneitz piece also fixes compensator and curvature terms completing a positive Lagrangian square, so its total fixed-charge contribution is nonpositive.
