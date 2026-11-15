# Kähler saturation without a protected minimizing orbit

Status: an explicit smooth Kähler-cone countergeometry to a proposed rigidity step, pending external review. The four-dimensional zero-logarithm condition does not force the projected helical minimum to be a Reeb orbit, even with a compact smooth link and an ordinary affine complex cone. No CFT realizing this particular metric has been constructed, and the sign of its finite four-derivative matching term remains open.

The input is the [four-dimensional scalar logarithm](higher-dimension.md): with canonical transverse matrices \(A_{m gyr}\) and \(M\), its vanishing is equivalent to \(M-A_{m gyr}^2=I\). The non-Reeb example \(\mathcal K=S^\alpha\) in [flavor projection](kahler-flavor-projection.md) has a strictly negative logarithm for \(\alpha<1\). The construction here instead makes the projected inertia maximum quartically flat while preserving Kähler structure.

## Regular Sasakian link

Take two angular coordinates \(\theta_1,\theta_2\) of period \(2\pi\), and define

\[
\psi=a_* (\theta_1+\theta_2),\qquad
\varphi=\theta_1-\theta_2,
\qquad -a_*\le a\le a_*.
\]

The two circles degenerate at opposite endpoints as specified below. For \(0<a_*<1/2\), set

\[
\epsilon=\frac{1-2a_*}{4a_*^3}>0,\qquad
H=a_*^2+\epsilon a_*^4,
\qquad F(a)=H-a^2-\epsilon a^4.
\]

Then \(F>0\) in the interior and

\[
F(\pm a_*)=0,\qquad F'(-a_*)=1,\qquad F'(a_*)=-1.
\]

Define the contact form and link metric

\[
\eta=d\psi+a\,d\varphi,
\qquad
g_L=\eta^2+\frac{da^2}{4F(a)}+F(a)d\varphi^2.
\]

At \(a=a_*\), the \(\theta_2\) circle collapses, while at \(a=-a_*\), the \(\theta_1\) circle collapses. The endpoint slopes above give standard smooth polar metrics for these primitive \(2\pi\) circles. Thus the link is a smooth compact \(S^3\), rather than an interval with unexamined conical endpoints. The Reeb vector \(\xi=\partial_\psi\) has unit norm and period \(4\pi a_*\).

The cone metric is

\[
g_C=d\rho^2+\rho^2g_L,
\]

with positive compatible two-form

\[
\Omega=\frac12d(\rho^2\eta)
=\rho\,d\rho\wedge\eta+\frac{\rho^2}{2}da\wedge d\varphi.
\]

The following explicit complex coordinates establish integrability and its global complex type; Kählerness is not inferred merely from a positive real cone metric.

## Holomorphic coordinate

Define \(z_i=e^{x_i+i\theta_i}\), where locally

\[
\begin{aligned}
x_1&=\frac{\log\rho}{2a_*}
+\int^a\frac{a_*-s}{4a_*F(s)}\,ds,\\
x_2&=\frac{\log\rho}{2a_*}
-\int^a\frac{a_*+s}{4a_*F(s)}\,ds.
\end{aligned}
\]

The compatible almost-complex structure has a \((1,0)\) coframe

\[
\zeta_0=d\log\rho+i\eta,
\qquad
\zeta_1=\frac{da}{2F}+i\,d\varphi.
\]

Indeed,

\[
\begin{aligned}
d\log z_1&=\frac{\zeta_0}{2a_*}
+\frac{a_*-a}{2a_*}\zeta_1,\\
d\log z_2&=\frac{\zeta_0}{2a_*}
-\frac{a_*+a}{2a_*}\zeta_1.
\end{aligned}
\]

These are closed and independent, proving integrability in the interior. At the endpoints, \(z_1\) vanishes as \(\sqrt{a+a_*}\) and \(z_2\) as \(\sqrt{a_*-a}\), with their respective angular phases. Their other factors are smooth and nonzero, so the coordinates extend over both polar charts. Also

\[
\frac{d}{da}\log\left|\frac{z_1}{z_2}\right|^2=\frac1{F(a)}>0,
\]

and the ratio ranges from zero to infinity. Together with \(\rho>0\), this identifies the punctured complex cone with \(\mathbb C^2\setminus\{0\}\); its affine complex completion adds the ordinary origin. The metric can remain singular there, as expected for an interacting moduli-cone candidate.

The Kähler potential is \(\mathcal K=\rho^2/2\). Both holomorphic coordinates have Euler weight \(1/(2a_*)\):

\[
\rho\partial_\rho z_i=\frac{z_i}{2a_*},
\qquad
\xi z_i=\frac{i z_i}{2a_*}.
\]

Thus in a formal four-dimensional chiral-coordinate interpretation their dimensions would be \(\Delta_z=1/(2a_*)>1\), rather than the free-scalar unitarity-bound value.

## Saturated projected orbit

Choose the closed faithful flavor circle

\[
k=\partial_{\theta_1}-\partial_{\theta_2}=2\partial_\varphi.
\]

Its squared norm on the link is

\[
h(a)=|k|^2=4[a^2+F(a)]=4(H-\epsilon a^4).
\]

It has a unique maximum in the shape coordinate at \(a=0\); all remaining maximizing points lie on its torus orbit. The maximum is quartically flat:

\[
h'(0)=h''(0)=h'''(0)=0,
\qquad h^{(4)}(0)=-96\epsilon<0.
\]

Moreover \(g_L(k,\xi)=2a\), so the maximizing flavor direction is perpendicular to the Reeb direction. In particular it is not a BPS/Reeb helical orbit.

The leading four-dimensional helix has angular velocity

\[
\mu=\frac1{\sqrt{h(0)}}=\frac1{2\sqrt H}.
\]

At \(a=0\), the two real transverse directions may be taken as

\[
e_a=2\sqrt H\,\partial_a,\qquad e_\psi=\partial_\psi.
\]

Since the Hessian of \(h\) vanishes there, the projected transverse potential matrix is

\[
M=-\frac{\mu^2}{2}\operatorname{Hess}h=0.
\]

For the gyroscopic matrix, the Killing one-form is

\[
k^\flat=2[a\,d\psi+(a^2+F)d\varphi],
\]

so at the orbit

\[
\frac12dk^\flat(e_a,e_\psi)=2\sqrt H.
\]

The Killing equation identifies this with the corresponding matrix element of \(\nabla k\). Multiplying by \(\mu\), the transverse gyroscopic matrix has magnitude one:

\[
A_{\rm gyr}^2=-I,
\qquad
\boxed{M-A_{\rm gyr}^2=I.}
\]

Hence the scalar logarithm vanishes exactly at quadratic order. The construction satisfies both projected stability \(M\ge0\) and the saturation condition, with a non-Reeb maximum and nontrivial interactions beginning beyond the quadratic jet. The zero shape Hessian is compatible with a genuine maximum because the first shape variation is the negative quartic term.

## Explicit algebraic value

A convenient choice is

\[
a_*=\frac13,\qquad\epsilon=\frac94,\qquad H=\frac5{36}.
\]

Putting \(u=3a\), the positive interior function becomes

\[
F=\frac{(1-u^2)(5+u^2)}{36},\qquad-1<u<1.
\]

The holomorphic coordinates may be normalized as

\[
\begin{aligned}
z_1={}&\rho^{3/2}\left(\frac5{5+u^2}\right)^{1/4}
\sqrt{1+u}\,
\exp\left[\frac1{2\sqrt5}\arctan\frac u{\sqrt5}\right]e^{i\theta_1},\\
z_2={}&\rho^{3/2}\left(\frac5{5+u^2}\right)^{1/4}
\sqrt{1-u}\,
\exp\left[-\frac1{2\sqrt5}\arctan\frac u{\sqrt5}\right]e^{i\theta_2}.
\end{aligned}
\]

In particular,

\[
\log\left|\frac{z_1}{z_2}\right|^2
=2\operatorname{arctanh}u
+\frac2{\sqrt5}\arctan\frac u{\sqrt5}.
\]

The classical projected energy and the formal holomorphic-coordinate tower have different slopes:

\[
\frac{E_{\rm cl}(Q)}Q=\frac3{\sqrt5}
<\frac32=\Delta_z.
\]

If the reduced protected coordinate ring is \(\mathbb C[z_1,z_2]\), its flavor charges are \((1,-1)\), and every positive-charge holomorphic monomial has dimension at least \(3Q/2\), attained by \(z_1^Q\). Thus the geometry supplies no chiral tower at the smaller projected slope. Saturation alone cannot be used to restore the protected-tower inference excluded by the general flavor example.

## Consequence and unresolved matching

This example rules out the geometric implication

\[
\text{Kähler cone}+\text{projected maximum}+\text{zero scalar log}
\Longrightarrow\text{Reeb-aligned minimizing orbit}.
\]

It does not construct a complete CFT, prove a positive constant in its charge energy, or determine the exact quantum spectrum of the quartically lifted zero modes. In particular, the commuting scalar quadratic matrices give free-shift frequencies, but the interacting sigma model and its finite four-derivative Wilson coefficients contain information beyond this jet.

Four-dimensional supersymmetric higher-derivative matching must retain curvature, auxiliary fields and the UV vacuum subtraction. The present countergeometry leaves this matching problem open rather than inferring the constant sign from scalar forward positivity alone.

The subsequent [moduli-fermion calculation](kahler-fermion.md) supplies the remaining massless Gaussian determinant in the stated \(\mathcal N=1\) sigma EFT. The flavor connection contributes no fermionic logarithm; at stable scalar saturation its shifts lie below the lowest spinor energy, so there is no folded-level constant. This strengthens the quadratic saturation statement without supplying the finite higher-derivative matching or a UV CFT.

### A conditional contribution with favorable sign

Locally, the ratio \(Y=z_2/z_1\) is a weight-zero chiral field. A superconformal completion of the usual ratio D-term has the schematic form

\[
\int d^4\theta\,\Lambda(Y,\overline Y)
(DY)^2(\overline D\overline Y)^2.
\]

On its leading zero-auxiliary bosonic branch, its derivative term is \(c(Y,\overline Y)(\partial Y)^2(\partial\overline Y)^2\). If an applicable infrared-subtracted forward-positivity argument supplies \(c\ge0\), its homogeneous fixed-charge correction is

\[
\delta E_Q=-\int_{S^3}c\,|\dot Y|^4\le0.
\]

It vanishes on Reeb motion, where the ratio is constant. This statement concerns that contribution only. It does not classify the matter-dependent curved invariants involving a compensator, the ratio field, and their mixed terms.

In the smaller dilaton/R-axion system, [Bobev–Elvang–Olson, Section 5.3](https://arxiv.org/html/1312.2925#S5.SS3) show that additional independently supersymmetric Weyl invariants, if present, are invisible to the relevant flat four-particle amplitudes; that test does not settle their existence. Their system does not include the extra ratio modulus here. Thus the full curved four-derivative constant is not determined by the conditional ratio-term argument.

### Anomaly and vacuum subtraction

A nonzero action on a BPS helix need not shift its scaling dimension. As a normalization check, evaluate the anomaly completion in [Bobev–Elvang–Olson, equation 4.2](https://arxiv.org/html/1312.2925#S4) on the unit ordinary cylinder with constant dilaton, R-axion \(\beta=t\), and zero background R-gauge field. The four-derivative density is \(-6\Delta a_{\rm BEO}\). Its first-order fixed-charge energy shift is consequently

\[
\delta E_Q=12\pi^2\Delta a_{\rm BEO}
=\frac34(a_{\rm UV}-a_{\rm IR}),
\]

where \(a_{\rm BEO}=a/(16\pi^2)\). This equals the ordinary vacuum-Casimir difference in the scheme with zero \(\Box R\) anomaly: \(E_0=3a/4\), as given in [Assel et al., equation 1.6](https://arxiv.org/html/1503.05537#S1). The IR vacuum contribution and anomaly shift therefore reproduce the UV vacuum energy; subtracting it leaves the BPS scaling dimension unchanged.

Pure background curvature counterterms also shift \(E_Q\) and \(E_0\) equally and cannot tune a physical superadditivity defect. The unresolved question concerns the complete matter-dependent superconformal action and anomaly matching on the non-Reeb saddle, evaluated in one consistent vacuum-subtraction convention.

## Reproduction

Run `uv run work/kahler_saturation.py` from this unit. It checks the endpoint conditions, flavor inertia derivatives, explicit holomorphic-coordinate derivatives, and the gyroscopic normalization. These identities establish the stated geometry; they do not verify CFT existence.
