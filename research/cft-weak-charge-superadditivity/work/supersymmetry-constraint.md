# Supersymmetry and the saturated inverse-charge coefficient

Status: a formal local \(3d\ \mathcal N=1\) superconformal completion has been constructed at the level of the on-shell four-derivative bosonic action; pending external review. The [full-supermultiplet forward analysis](superamplitude-positivity.md) also permits adverse coefficients. No UV-complete CFT realization has been established.

The three bosonic coefficients \(c_1,c_3,c_5\) in [the saturated-moduli note](moduli-saturation.md) can be varied independently while preserving local \(\mathcal N=1\) superconformal invariance of the effective action. Thus that symmetry, by itself, does not force \(K=32c_1+c_5\ge0\). This statement concerns an EFT around a nonzero modulus, not an admissible CFT at the cone tip.

## Rigid superspace calculation

First consider two real \(\mathcal N=1\) superfields \(R,\Theta\), with lowest components \(r,\theta\), fermions \(\psi_R,\psi_\Theta\), and auxiliary components \(F_R,F_\Theta\). The superfield \(R\) is positive in the local patch under consideration; the compact symmetry shifts \(\Theta\). With a conventional normalization of Grassmann integration, the bosonic top component of \(D^\alpha U D_\alpha V\), evaluated at vanishing fermions, is a common nonzero constant times

\[
\partial_\mu u\,\partial^\mu v+\sigma F_UF_V,
\]

where the sign \(\sigma\) depends on signature and auxiliary-field conventions. Only the nonzero derivative term matters on the leading \(F=0\) branch. This follows directly from \(D_\alpha U|_{\psi=0}\) being linear in the Grassmann coordinate, with coefficients \(\partial u\) and \(F_U\). The same mechanism underlies the type-II superspace operators discussed in [Queiruga, 1612.04727, Section II](https://arxiv.org/html/1612.04727#S2).

Define \(X=(\partial r)^2\), \(Y=(\partial\theta)^2\), and \(Z=\partial r\cdot\partial\theta\). Up to the same harmless normalization factor, the rigid superspace density

\[
\begin{aligned}
\mathcal U={}&a R^{-6}(D^\alpha R D_\alpha R)(\partial R)^2
+bR^{-2}(D^\alpha\Theta D_\alpha\Theta)(\partial\Theta)^2\\
&+cR^{-4}(D^\alpha R D_\alpha R)(\partial\Theta)^2
+dR^{-4}(D^\alpha R D_\alpha\Theta)
(\partial R\cdot\partial\Theta)
\end{aligned}
\]

has bosonic component

\[
\int d^2\zeta\,\mathcal U\big|_{\psi=F=0}
=a\frac{X^2}{r^6}+b\frac{Y^2}{r^2}
+c\frac{XY}{r^4}+d\frac{Z^2}{r^4}.
\]

The four real coefficients are unrestricted by rigid supersymmetry. In particular \((a,b,c,d)=(1,1,-3,8)\) reproduces the flat on-shell quartic structure of the adverse bosonic example. Each superspace term has engineering dimension two for \([R]=1/2\) and \([\Theta]=0\), and each preserves the shift of \(\Theta\).

This calculation alone is insufficient: scale invariance and rigid supersymmetry do not establish the required nonlinear conformal symmetry or fix curvature couplings on the cylinder. The compensated construction below addresses that additional requirement.

## Compensated superconformal construction

Use a nowhere-zero real primary compensator \(\varphi\) of Weyl weight \(1/2\), with lowest component \(r\), and a weight-zero real primary angle superfield \(\Theta\). In the construction of [Kuzenko–Novak–Tartaglino-Mazzucchelli, 1506.09063v3](https://arxiv.org/html/1506.09063v3), compensated covariant derivatives \(\mathscr D_A\) and torsions \(\mathscr S,\mathscr C_{\alpha\beta\gamma}\) are dimensionless primary objects. Equations (2.15), (2.16), and (2.24) provide the derivatives, scalar torsion, and action principle

\[
I[\mathfrak L]
=i\int d^{3|2}z\,E\,\varphi^4\mathfrak L.
\]

Any real dimensionless primary scalar \(\mathfrak L\), including one constructed from a weight-zero matter field and these derivatives, therefore produces a superconformal invariant. The compensated bosonic metric is \(\widehat g_{\mu\nu}=r^4g_{\mu\nu}\).

We evaluate the four-derivative correction on the leading bosonic auxiliary branch

\[
\psi=0,\qquad F_\Theta=0,\qquad
\mathscr S|=0.
\]

The last condition corresponds to the radial auxiliary field vanishing in a bosonic conformal-supergravity background with zero auxiliary scalar. It is the leading branch of the superpotential-free two-derivative sigma model. The cylinder is obtained through the conformal background construction; the curvature remains in higher components of the compensated torsions even when their auxiliary lowest components vanish.

### Pure Ricci-square term

The source's equations (2.37)–(2.41) construct the invariant

\[
I_{\mathrm{Ricci}}^{\mathrm{pure}}
=I_{\mathrm{Ricci}}-\frac{64}{3}I_{\mathrm{scalar}},
\]

whose bosonic curvature term on this branch is

\[
\int d^3x\sqrt{-\widehat g}\,
\widehat R_{ab}\widehat R^{ab}.
\]

It supplies an independent \(c_1\). This invariant includes the dilaton dependence automatically through \(\widehat g\); it is not obtained by adding an arbitrary flat-space radial interaction and guessing its curvature completion.

### Mixed Ricci–angle term

Consider the two additional superspace scalar densities

\[
\begin{aligned}
\mathfrak L_T&\propto
\mathscr C^{\alpha\beta\gamma}
(\mathscr D_\alpha\Theta)
(\mathscr D_{\beta\gamma}\Theta),\\
\mathfrak L_{RY}&=
\mathscr S\,(\mathscr D_a\Theta)(\mathscr D^a\Theta).
\end{aligned}
\]

Numerical real normalization factors, including the factors of \(i\) required by superspace conjugation conventions, are left free. Only their nonzero bosonic projections are needed to establish the independent span.

On the stated branch, \(\mathscr C|=\mathscr D_\alpha\Theta|=0\), so the first density receives a bosonic top component only from the product of the first Grassmann component of each of those two factors and the lowest component of \(\mathscr D_{\beta\gamma}\Theta\). The Bianchi identity

\[
\mathscr D^\gamma\mathscr C_{\alpha\beta\gamma}
=-\frac{4i}{3}\mathscr D_{\alpha\beta}\mathscr S
\]

makes \(\mathscr D_\delta\mathscr C_{\alpha\beta\gamma}|\) fully symmetric when \(\mathscr S|=0\). The curvature term in the derivative algebra identifies this nonzero rank-four spinor with the traceless Ricci tensor. The component contraction is therefore a nonzero multiple of

\[
I[\mathfrak L_T]\big|_{\mathrm{bos}}
\propto
\int d^3x\sqrt{-\widehat g}\,
\left(\widehat R_{ab}-\frac13\widehat R\,\widehat g_{ab}\right)
\partial^a\theta\,\partial^b\theta.
\]

The relevant derivative algebra and Bianchi identity are the source's equations (2.4c) and (2.5). The conclusion can also be seen directly from Lorentz representations: a symmetric rank-four spinor is the spin-two curvature component, and the two vector gradients supply its unique scalar contraction. The contraction does not vanish for generic curvature and gradient.

For the second density, \(\mathscr S|=\mathscr D_\alpha\mathscr S|=0\), so only the top component of \(\mathscr S\) contributes. Equation (2.65) gives, in the corresponding uncompensated gauge,

\[
\mathcal D^2\mathcal S|=6iS^2-\frac{i}{4}R+\text{fermions}.
\]

Thus

\[
I[\mathfrak L_{RY}]\big|_{\mathrm{bos}}
\propto\int d^3x\sqrt{-\widehat g}\,
\widehat R\,(\partial\theta)^2,
\]

with nonzero coefficient. After separately normalizing these two invariants to the displayed bosonic terms, their combination \(I_T+I_{RY}/3\) produces exactly \(\widehat R_{ab}\partial^a\theta\partial^b\theta\). It supplies an independent \(c_3\).

### Pure angle term

The invariant built from

\[
\mathfrak L_Y\propto
(\mathscr D^\alpha\Theta)(\mathscr D_\alpha\Theta)
(\mathscr D_a\Theta)(\mathscr D^a\Theta)
\]

has bosonic top component

\[
I[\mathfrak L_Y]\big|_{\mathrm{bos}}
\propto\int d^3x\sqrt{-\widehat g}\,
\big(\widehat g^{ab}\partial_a\theta\partial_b\theta\big)^2.
\]

Only the top component of the product of spinor derivatives contributes, by the same Grassmann-degree argument as in the rigid calculation. Its derivative contribution is nonzero, and the remaining vector-derivative pair is evaluated at its lowest component. No curvature term survives on this branch. It supplies an independent \(c_5\).

All these densities are invariant under \(\Theta\mapsto\Theta+\text{constant}\). Their bosonic terms have four spacetime derivatives, counting a curvature as two derivatives.

## Consequence and limitation

After normalizing each invariant by its nonzero bosonic projection, arbitrary real linear combinations reproduce

\[
\int d^3x\sqrt{-\widehat g}\left[
c_1\widehat R_{ab}\widehat R^{ab}
+c_3\widehat R^{ab}\partial_a\theta\partial_b\theta
+c_5\big((\widehat\partial\theta)^2\big)^2
\right]
\]

at the on-shell four-derivative order. In particular the tuple

\[
(c_1,c_3,c_5)=\left(\frac14,-2,-11\right)
\]

has such a formal completion, with \(K=32c_1+c_5=-3\). The leading bosonic fixed-charge correction in the saturated-moduli note is therefore unchanged by the requirement of a formal \(\mathcal N=1\) superconformal completion.

Eliminating the auxiliary fields does not alter the first-order correction evaluated on their leading solution. If \(S=S_2+\lambda S_4\), auxiliary shifts are \(O(\lambda)\), while their contribution beyond \(S_4(F_0)\) begins at \(O(\lambda^2)\) because \(S_2\) is stationary at \(F_0\). Such terms occur at higher derivative order; they need not first appear at eight derivatives. Higher-derivative auxiliary kinetic terms are treated perturbatively in this EFT statement.

The scalar forward matrices calculated in the saturated-moduli note remain positive for this bosonic projection. The supersymmetric completion also fixes interactions involving fermions and mixed boson–fermion states. The [full forward calculation](superamplitude-positivity.md) shows that Ward identities and locality fix their local four-derivative forward coefficient from the scalar block, and constructs a supersymmetric positive-pole witness with adverse \(K\). Thus this leading test does not select the desired sign either. It does not establish nonlinear conformal matching of the pole model, higher-order consistency, or a UV-complete CFT.

The remaining discriminating calculations concern nonlinear conformal matching, higher-point or non-forward constraints, and complete models. Merely imposing rigid or local superconformal \(\mathcal N=1\) invariance, or repeating the completed leading forward test, does not select the sign of \(K\).
