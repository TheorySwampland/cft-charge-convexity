# Completion of the winding-three mass function

Status: a Gaussian-neighborhood obstruction, a truncated functional-RG nonclosure result, and a competing-branch obstruction for the two-field model have been derived. An explicit three-field repair removes the extra classical branch while retaining the positive one-loop coefficient. Derived results remain pending external review; no nonperturbative CFT completion or general no-go theorem has been established.

Consider the local model in [massive-sector-matching.md](massive-sector-matching.md),

\[
W=g\,\operatorname{Im}\left[
\frac{\Phi^3}{|\Phi|}\overline\Psi^{\,2}\right],
\qquad q_\Phi=2,\quad q_\Psi=3.
\]

Its positive one-loop inverse-charge coefficient is a calculation on \(\Phi\ne0,\Psi=0\). Extending that calculation to a conformal vacuum requires more than assigning a beta function to the single parameter \(g\). The results below identify a concrete obstruction to the original global model and then show how an additional heavy multiplet pair removes that particular obstruction.

The symbolic identities and charge enumeration are reproduced by [nonpolynomial_completion.py](nonpolynomial_completion.py):

    uv run research/cft-weak-charge-superadditivity/work/nonpolynomial_completion.py

## Gaussian operator obstruction

In the free three-dimensional theory, each real scalar superfield has bottom dimension \(1/2\). A supersymmetric marginal superpotential deformation is the top component of a local scalar superfield with bottom dimension two. At that dimension, the nonredundant derivative-free candidates are normal-ordered quartic polynomials in the scalar fields.

The apparent alternative of a scalar fermion bilinear does not produce an additional marginal deformation. For free real superfields, \(D^2\Phi_i=0\), and

\[
D^2(\Phi_i\Phi_j)\propto D^\alpha\Phi_iD_\alpha\Phi_j.
\]

Its bottom fermion bilinear is a superdescendant, and its integrated top component is a spacetime total derivative. Other dimension-two states with derivatives are not scalar superpotential primaries. The free radial Fock spectrum makes this a finite-dimensional operator classification, not an assumption that every conceivable interacting theory has a polynomial action.

Write a scalar monomial as \(\Phi^a\overline\Phi^{\,b}\Psi^c\overline\Psi^{\,d}\). Charge neutrality requires

\[
2(a-b)+3(c-d)=0.
\]

At total degree four, the only solutions are

\[
|\Phi|^4,\qquad |\Phi|^2|\Psi|^2,\qquad |\Psi|^4.
\]

All are even under simultaneous complex conjugation. The local model uses the discrete R/time-reversal selection rule under which \(W\) must instead be odd. The same charge enumeration shows that there is no nontrivial odd neutral superpotential polynomial of degree below four. The first allowed polynomial is

\[
\operatorname{Im}(\Phi^3\overline\Psi^{\,2}),
\]

of degree five. Its bottom dimension is \(5/2\), and its integrated supersymmetric deformation has dimension \(7/2\), so its coupling has mass dimension \(-1/2\). More generally the upper critical dimension of a degree-\(p\) superpotential coupling is

\[
d_c=\frac{2p-2}{p-2};
\qquad d_c(p=5)=\frac83<3.
\]

Therefore the nonpolynomial function, despite its classical homogeneous degree four, is not a marginal local operator of the Gaussian CFT. There is no conventional symmetry-preserving weak fixed-point branch obtained by treating \(gW/g\) as a marginal Gaussian perturbation. In the usual quasilocal perturbative theory space, the stated field content and discrete symmetry have no nonredundant relevant or marginal interaction in this superpotential sector. Kinetic normalizations are redundant and do not change this conclusion.

This excludes that perturbative construction, not an isolated strongly coupled fixed point, a completion with additional fields, or a family with a nonuniform singular Gaussian limit. In particular, a moduli EFT coordinate with engineering weight \(1/2\) must not automatically be identified with a dimension-\(1/2\) local primary at the apex. If such an identification were exact, conformal unitarity shortening would instead impose the free scalar equation of motion.

## Explicit Gaussian smoothing

The obstruction can also be seen without a formal inverse-field expansion. Let

\[
f(z)=\frac{z^3}{|z|}=|z|^2e^{3i\arg z},\qquad f(0)=0,
\]

and integrate a circular Gaussian fluctuation \(\chi\), whose two real components each have variance \(\sigma^2>0\). At linear order in the interaction, a Gaussian Wilsonian blocking acts on this factor by

\[
(P_\sigma f)(z)=\frac1{2\pi\sigma^2}
\int_{\mathbb R^2}d^2w\,
e^{-|w-z|^2/(2\sigma^2)}f(w).
\]

Because \(f\) has polynomial growth, the convolution is smooth and real analytic in the finite-field region. Rotation covariance fixes its angular harmonic to three. For \(z=\rho e^{i\alpha}\), angular integration gives

\[
(P_\sigma f)(z)
=\frac{e^{3i\alpha-\rho^2/(2\sigma^2)}}{\sigma^2}
\int_0^\infty dr\,r^3e^{-r^2/(2\sigma^2)}
I_3\left(\frac{r\rho}{\sigma^2}\right).
\]

Using \(I_3(t)=t^3/48+O(t^5)\), or evaluating the integral, yields

\[
\boxed{
(P_\sigma f)(z)
=\frac{5\sqrt{2\pi}}{32\sigma}\,z^3\,
{}_1F_1\left(\frac12;4;-\frac{|z|^2}{2\sigma^2}\right)
=\frac{5\sqrt{2\pi}}{32\sigma}\,z^3
\left[1-\frac{|z|^2}{16\sigma^2}+\cdots\right].}
\]

An independent circular Gaussian fluctuation of \(\Psi\) leaves \(\overline\Psi^{\,2}\) unchanged under its expectation. Thus the blocked superpotential near the origin begins with the irrelevant quintic operator

\[
\frac{5\sqrt{2\pi}\,g}{32\sigma}
\operatorname{Im}(\Phi^3\overline\Psi^{\,2}),
\]

followed by higher polynomial operators. The smoothing scale cannot be discarded when analyzing the apex. For \(|z|\gg\sigma\), the same exact expression approaches \(z^3/|z|\), so it can retain the original mass winding on a large-field patch while having a different small-field operator expansion.

This is a linearized blocking result, not a solution of the interacting RG flow. It is consistent with the polynomial-eigenoperator decomposition of Gaussian-weighted perturbations discussed in [Morris, *Properties of the linearized functional renormalization group*](https://doi.org/10.1103/PhysRevD.105.105021). No claim about an interacting fixed point follows from smoothing alone.

## Functional-RG nonclosure

The canonical local-potential approximation supplies a more direct test of the unchanged homogeneous ansatz. For one real multiplet, [Synatschke–Braun–Wipf, equation (22)](https://arxiv.org/html/1001.2399#S3.SS1) gives

\[
\partial_t w=-2w+\frac12\varphi w'
-\frac1{8\pi^2}\frac{w''}{1+(w'')^2}.
\]

Keeping a canonical field-independent metric and using the same regulator for each real multiplet, diagonalization of the constant Hessian extends this projection to

\[
\partial_t w=-2w+\frac12\varphi_iw_i
-\frac1{8\pi^2}\operatorname{tr}\left[H(1+H^2)^{-1}\right],
\qquad H_{ij}=w_{ij}.
\]

This trace extension is the present calculation within that truncation. Field-dependent kinetic terms, higher auxiliary-field terms, and higher superderivative operators are not included, so it is not an exact beta functional of the completed theory.

For the winding-three function, write \(\Phi=re^{i\theta}\) and \(\Psi=u+iv\). Quartic homogeneity makes the first two terms cancel. However,

\[
\boxed{
\operatorname{tr}H=\Delta_{\mathrm{field}}w
=-5g\left[\sin3\theta\,(u^2-v^2)
-2\cos3\theta\,uv\right]
=-5g\,\operatorname{Im}(e^{3i\theta}\overline\Psi^{\,2}).}
\]

The \(\Phi\)-plane radial Laplacian gives the factor \(2^2-3^2=-5\); the \(\Psi\)-plane Laplacian vanishes. Under simultaneous field scaling by \(\rho\), the Hessian is \(O(g\rho^2)\), and therefore

\[
\operatorname{tr}\left[H(1+H^2)^{-1}\right]
=\operatorname{tr}H+O(g^3\rho^6).
\]

The generated leading function has field degree two, not four, and is not proportional to \(w\). It cannot be absorbed into a beta function for \(g\) alone. A constant anomalous-dimension matrix contributes degree-four scaling terms and cannot cancel this term.

For an explicit nonzero ray, take \(\Phi=\rho>0\), \(\Psi=\rho(1+i)\), and \(z=g\rho^2\). The Hessian calculation gives

\[
\operatorname{tr}\left[H(1+H^2)^{-1}\right]
=-\frac{6z(1-24z^2)}{(1+24z^2)^2+36z^2}
+\frac{16z(1-44z^2)}{(1+44z^2)^2+256z^2}
=10z-5560z^3+O(z^5).
\]

For every finite nonzero \(g\), sufficiently small \(\rho\) makes this nonzero. Thus the unchanged one-parameter homogeneous ansatz is not a fixed function in this canonical local-potential approximation. On the studied branch \(\Psi=0\), by contrast, the opposite Hessian eigenvalues cancel in the trace. Global nonclosure does not contradict the local selection rule forbidding a \(\Phi\)-only superpotential.

The flow expansion near a nonsmooth point is not uniform. The more singular functions appearing in its infinitesimal derivative should not be mistaken for the finite-blocked function; the explicit Gaussian convolution illustrates how a finite blocking instead produces a regular core.

## Competing branch under continuous extension

There is a separate obstacle if the model is extended by continuity while retaining its canonical kinetic terms. Put \(\Psi=se^{i\chi}\) and \(\alpha=3\theta-2\chi\). Then

\[
W=gr^2s^2\sin\alpha,
\]

and its classical scalar potential is exactly

\[
\boxed{
V=\frac12\sum_iW_i^2
=\frac{g^2}{2}\left[
r^2s^4(4+5\cos^2\alpha)+4r^4s^2
\right].}
\]

Both \(s=0\) and \(r=0\) are zero-potential branches of the continuously extended bosonic theory. The gradient of \(W\) tends to zero at \(r=0\) for every fixed \(s\), so the latter is not merely an isolated zero of \(W\). Its Yukawa Hessian lacks a direction-independent limit there; indeed the singular locus includes \(\Phi=0,\Psi\ne0\), not just the common origin.

With the canonical conformal scalar kinetic term on the unit sphere, a flat complex branch of elementary charge \(k\) has homogeneous classical fixed-charge energy \(Q/(2k)\). The two branches therefore give

\[
E_{\Phi,\mathrm{cl}}(Q)=\frac Q4,
\qquad
E_{\Psi,\mathrm{cl}}(Q)=\frac Q6.
\]

Thus a completion preserving both branches and their leading canonical normalization cannot identify the \(\Phi\) helix with the projected classical minimum. The gap is linear in \(Q\), so the computed inverse-charge term on that helix cannot overcome it. This is a conditional classical comparison: the unresolved fermionic theory on the second branch prevents treating it as an established quantum CFT tower. A proposed completion must specify whether the second branch is removed, lifted, or substantially changes metric, and then redo the dominance and matching analysis.

### Symmetry explanation in the two-field model

The two-axis statement is stronger than the displayed potential calculation. For these two complex fields, every continuously differentiable real superpotential invariant under the charge-\((2,3)\) circle and odd under simultaneous complex conjugation has both axes as F-flat loci.

At \(\Phi=0,\Psi\ne0\), complex conjugation is equivalent to an internal-circle transformation on the axis. Therefore invariance and oddness imply \(W=0\) all along that axis, and its tangent derivatives vanish. The residual \(\mathbb Z_3\) stabilizer of the point rotates the normal \(\Phi\) plane nontrivially. A differentiable invariant function cannot have a nonzero gradient in that normal representation. The normal derivatives therefore vanish as well. At \(\Psi=0,\Phi\ne0\), the residual \(\mathbb Z_2\) similarly flips the normal \(\Psi\) plane, giving the other F-flat axis.

This argument relies on the field content. An added field whose charge is divisible by three is invariant under the stabilizer of the \(\Psi\) axis, and its F-term can lift that axis even when \(W\) itself vanishes there.

## Three-field repair

Add a third canonically normalized complex scalar superfield \(A\) of charge \(-3\), and set

\[
\begin{aligned}
W={}&g\,\operatorname{Im}\left[
\frac{\Phi^3}{|\Phi|}\overline\Psi^{\,2}\right]
+h\,\operatorname{Im}\left[
\frac{\overline\Phi^{\,3}}{|\Phi|}\overline A^{\,2}\right]\\
&+\lambda\operatorname{Im}(A\Psi)(|A|^2+|\Psi|^2),
\qquad g>0,\quad h<0,\quad\lambda\ne0.
\end{aligned}
\]

Every term is circle invariant and odd under simultaneous complex conjugation. The real superpotential is again homogeneous of degree four. The sign choice \(gh<0\) is essential to the argument below; the one-loop mass determinant depends only on the magnitudes of these two couplings.

### Lifting the second axis

Write \(I=\operatorname{Im}(A\Psi)\) and \(S=|A|^2+|\Psi|^2\). In the four real heavy-field coordinates, \(|\nabla I|^2=S\) and \(\nabla I\cdot\nabla S=4I\). Consequently

\[
\boxed{\left|\nabla\big(\lambda I S\big)\right|^2
=\lambda^2(S^3+12I^2S).}
\]

For \(S>0\), this is strictly positive. Thus the self-interaction has only the critical point \(A=\Psi=0\). At \(\Phi=0\), the continuously extended nonpolynomial terms and their first derivatives vanish, so this result lifts the entire unwanted heavy-field axis and every other nonzero heavy-field critical point at \(\Phi=0\).

### Absence of mixed F-flat loci

For \(\Phi\ne0\), use the internal circle to set \(\Phi=r>0\). The radial and angular \(\Phi\) equations \(W_r=W_\theta=0\) are equivalent to

\[
g\Psi^2=h\overline A^{\,2}.
\]

They also set the quadratic heavy-field part \(W_{\mathrm{mass}}\) to zero. Euler's identity in the heavy fields, applied to a hypothetical full critical point, gives

\[
0=2W_{\mathrm{mass}}+4W_{\mathrm{self}},
\]

so \(\operatorname{Im}(A\Psi)=0\) whenever \(S>0\). On the other hand, multiplying the complex equation by \(A^2\) gives

\[
g(A\Psi)^2=h|A|^4.
\]

For \(gh<0\) and \(A\ne0\), this forces \(A\Psi\) to be purely imaginary and nonzero, contradicting \(\operatorname{Im}(A\Psi)=0\). If \(A=0\), the same equation before multiplication forces \(\Psi=0\). Therefore the only full F-flat locus is

\[
\boxed{A=\Psi=0,\qquad\Phi\text{ arbitrary}.}
\]

The statement includes the common origin by continuous extension. It is a classification of classical F-flat configurations; the Yukawa derivatives at \(\Phi=0\) still require a quantum definition.

The relative sign is not cosmetic. For \(g=h=\gamma>0\) and \(\lambda>0\), the configuration

\[
\Phi=r>0,\qquad A=\Psi=\sqrt{\gamma/\lambda}\,r
\]

is a mixed F-flat branch. The opposite-sign choice removes exactly this possibility.

### Heavy spectrum and matching coefficient

On the surviving \(\Phi\) branch, the self-interaction starts at fourth order in the heavy fields and does not enter the quadratic fluctuation operator. The two independent heavy blocks have signed fermion masses

\[
\pm2gr^2,\qquad\pm2|h|r^2,
\]

and positive boson masses squared. Their eigenframes rotate with opposite winding signs, but both have \(\nu^2=(3/4)^2\) on the modulus helix. Hence the two positive one-loop inverse-mass coefficients add. With the charge convention \(Q=4\pi r^2\),

\[
\boxed{\delta\Delta(Q)\big|_{Q^{-1},\,\mathrm{one\ loop}}
=\frac{5\pi}{512Q}
\left(\frac1g+\frac1{|h|}\right)>0.}
\]

For \(h=-g\), this is \(5\pi/(256gQ)\). It is still local matching data, with potential and two-derivative terms treated as in the original determinant calculation. The quartic heavy interaction first affects corrections beyond this one-loop Hessian determinant. The proof of a unique classical flat branch removes the earlier classical linear-slope competitor; it does not by itself establish the exact quantum charge minimum.

### Revised Gaussian and RG obstruction

The original statement that no marginal polynomial superpotential is allowed applies only to the two-field model. In the six-real-field repair, \(W_{\mathrm{self}}\) is an allowed quartic polynomial and supplies a genuine Gaussian marginal direction. Other terms are also allowed, for example \(|\Phi|^2\operatorname{Im}(A\Psi)\). Their beta functions and mixing cannot be set to zero by the branch-protection argument.

The winding couplings remain different: the first polynomial operators carrying the corresponding \(\Phi\)-phase dependence contain three \(\Phi\)'s and two heavy fields, and thus have degree five. Gaussian smoothing still turns their nonpolynomial factors into these irrelevant quintic operators near the origin. Adding \(W_{\mathrm{self}}\) therefore does not turn \(g\) and \(h\) into marginal Gaussian operator couplings.

Nor is the repaired three-parameter homogeneous family closed under the canonical local-potential flow. The additional self term obeys

\[
\Delta_{\mathrm{heavy}}W_{\mathrm{self}}
=16\lambda\operatorname{Im}(A\Psi).
\]

This degree-two function and the two winding-dependent degree-two Laplacians cannot cancel as functions of all fields. A putative fixed point needs the full symmetry-compatible functional data, including the inner-region terms, kinetic renormalization, and possible tuning of relevant couplings. No claim of vanishing quartic \(\mathcal N=1\) beta functions has been made.

## What remains possible

### Local field redefinition

There is a useful limit to rewriting the winding interaction as an apparently ordinary cubic superpotential. On a local angular patch, set

\[
Z=\frac{\Phi^3}{|\Phi|}=R e^{i\Theta},\qquad
R=|\Phi|^2,\qquad\Theta=3\arg\Phi.
\]

The interaction becomes \(g\operatorname{Im}(Z\overline\Psi^{\,2})\), but the canonical \(\Phi\) kinetic metric becomes

\[
ds_\Phi^2=\frac{dR^2}{4R}+\frac R9\,d\Theta^2.
\]

This metric is not Hermitian in the complex coordinate \(Z\): its radial and angular coefficients do not have the ratio required by \(f(R)|dZ|^2\). The map is also three-to-one away from the origin unless its covering information is retained. Replacing the metric and angular identification by those of an elementary cubic Wess–Zumino model therefore changes the theory and its helical normalization.

More directly, extra ordinary \(\mathcal N=2\) supersymmetry on a canonical flat target would require the real superpotential to be the real or imaginary part of a holomorphic function for a parallel complex structure. Such a function is harmonic for the flat metric, independently of the chosen constant complex structure. The nonzero field-space Laplacian calculated above excludes this interpretation of the two-field winding interaction. The independent winding and heavy-self-interaction Laplacians also do not cancel in the repaired model. This is a statement about the displayed classical canonical actions, not an exclusion of emergent supersymmetry at an unknown quantum fixed point.

### Quantum completion

Nonanalyticity of a one-particle-irreducible effective superpotential alone is not an exclusion criterion. The single-field FRG study above already has a regular finite-scale fixed function with a homogeneous nonanalytic large-field limit. A regular inner region and a nonpolynomial outer region can therefore coexist in an ordinary quantum-field-theory description. That observation does not construct the required multifield winding-three solution.

The present results rule out treating the original homogeneous function as an unchanged one-coupling weak Gaussian deformation or as a fixed function of the canonical local-potential truncation. The extra classical branch is unavoidable for the original two-field symmetry class, but the explicit three-field repair removes it and retains the positive local matching coefficient. Neither model currently supplies a regular complete quantum fixed functional. The analysis does not exclude a strongly coupled completion with additional kinetic and interaction terms or with a different global moduli geometry.

The next well-defined target is a regular, symmetry-preserving multifield fixed functional whose large-field branch has the required winding, metric, and hierarchy, together with a demonstration that this branch gives the full charge minimum. Without that construction, the positive loop coefficient remains local matching evidence rather than a counterexample to weak charge superadditivity.
