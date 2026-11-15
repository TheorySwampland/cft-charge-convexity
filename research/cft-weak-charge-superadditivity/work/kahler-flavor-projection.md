# Flavor projection and protected geometry

Status: an exact chiral-ring comparison in a standard four-dimensional SCFT, and conditional geometric deductions for moduli EFTs; pending external review. Supersymmetry and a holomorphic moduli space do not identify the minimum at fixed flavor charge with the scalar chiral-ring minimum. None of the results below is a counterexample to weak charge superadditivity.

## Exact SQCD comparison

Consider four-dimensional \(\mathcal N=1\) \(SU(N_c)\) SQCD in the interior of its conformal window,

\[
N_c\ge2,\qquad \frac32N_c<N_f<3N_c.
\]

Use a compact Cartan circle in the left flavor group with charges

\[
F(Q_1)=1,\qquad F(Q_2)=-1,\qquad
F(Q_i)=0\ (i>2),\qquad F(\widetilde Q_j)=0.
\]

A meson of charge one exists, so this is the faithful integer normalization on the local operator algebra. The exact superconformal quark R-charge and the scalar matter chiral-ring generators are the standard SQCD data of [Seiberg, *Electric-Magnetic Duality in Supersymmetric Non-Abelian Gauge Theories*](https://arxiv.org/html/hep-th/9411149):

\[
R_Q=R_{\widetilde Q}=1-\frac{N_c}{N_f},\qquad
M_i{}^j=Q_i\widetilde Q^j,\qquad B\sim Q^{N_c},\qquad\widetilde B\sim\widetilde Q^{N_c}.
\]

Their protected dimensions are

\[
\delta:=\Delta_M=3\left(1-\frac{N_c}{N_f}\right)>1,
\qquad \Delta_B=\Delta_{\widetilde B}=\frac{N_c}{2}\delta\ge\delta.
\]

Every meson has flavor charge \(-1,0,1\). A baryon is antisymmetric in flavor labels, so it cannot contain \(Q_1\) twice and its charge is also at most one. Antibaryons are neutral under the chosen left-flavor circle. Consequently every positive-charge scalar matter chiral-ring generator has dimension-to-charge ratio at least \(\delta\). Powers of a nonzero meson \(M_1{}^j\) attain this bound and are nonnilpotent. The minimum in this scalar matter ring, or moduli-coordinate ring, is therefore

\[
f_{\mathrm{matter}}(q)=\delta q\qquad(q\in\mathbb Z_{>0}).
\]

This all-charge statement is restricted to that ring. It does not assume that field-strength insertions or possible additional nilpotent chiral classes have already been exhausted by the moduli coordinates.

By contrast, the off-diagonal flavor-current multiplet has a scalar bottom component of charge two,

\[
J_+\sim Q_2^\dagger e^V Q_1,
\qquad F(J_+)=2,\qquad \Delta(J_+)=2.
\]

Its dimension is fixed by current-multiplet shortening; the scalar is nonchiral and has vanishing superconformal R-charge. The current multiplet and its dimension-two scalar bottom are part of the standard \(4d\ \mathcal N=1\) representation data used, for example, in [Li–Meltzer–Stergiou, *Bootstrapping Mixed Correlators in 4D \(\mathcal N=1\) SCFTs*](https://arxiv.org/abs/1702.00404).

Thus the complete sector minimum obeys the exact strict comparison

\[
\boxed{
\Delta_{\min}(2)\le2<2\delta=f_{\mathrm{matter}}(2).}
\]

For the concrete theory \(SU(2)\) with \(N_f=4\), one can make the charge-two scalar-chiral statement without extending the all-charge generator claim. Each quark has superconformal R-charge \(1/2\), so a quark contributes \(3/4\) to the protected dimension of a chiral product. A scalar chiral operator of flavor charge two needs at least two \(Q_1\)'s. The two-quark gauge singlet \(\epsilon_{ab}Q_1^aQ_1^b\) vanishes, while gauge invariance under the center requires an even number of fundamental quarks. The next possibility has at least four quarks and dimension at least three. Inserting a gauge field strength \(W_\alpha\), of dimension \(3/2\), together with the required quarks already costs at least three and does not produce a smaller scalar; additional field strengths or derivatives increase the dimension. The nonzero operator \((M_1{}^j)^2\) attains dimension three. Thus

\[
\boxed{\Delta_{\min}(2)\le2<3=f_{\mathrm{scalar\text{-}chiral}}(2)
\quad\text{in }SU(2)\text{ SQCD with }N_f=4.}
\]

Its enhanced flavor symmetry does not remove the selected circle or its charged current component.

The conclusion is deliberately about **chiral-ring minimization**. The current scalar is itself in a shortened multiplet, so this example does not say that the lightest operator is unprotected under every notion of shortening. It also does not determine \(\Delta_{\min}(1)\), all higher-charge minima, or the existence of a successful \(q_0\). It supplies an actual higher-dimensional CFT example of the inference that fails when chiral towers are substituted for the full flavor-charge spectrum.

## Why trial R-charge mixing does not repair the bound

The superconformal anticommutator contains the exact superconformal R-generator. A flavor generator commuting with the supercharges cannot be added to it while keeping the same algebraic positivity statement. Relabeling \(R'=R+tF\) merely rewrites the anticommutator in terms of \(R'-tF\); it does not remove the flavor term. The distinction between the superconformal R-generator and its possible mixing in a Lagrangian description is explicit in [Intriligator–Wecht, *The Exact Superconformal R-Symmetry Maximizes a*](https://arxiv.org/pdf/hep-th/0304128).

Accordingly, the bound \(\Delta\ge3|R|/2\) in four dimensions supplies no positive lower bound proportional to a fixed flavor charge after the other quantum numbers are minimized. The global lower-bound hypothesis in [protected-tower.md](protected-tower.md) remains an additional requirement.

## A Kähler cone whose projected helix is not a Reeb orbit

Kähler geometry itself does not force the missing selection. Consider the smooth cone away from its apex with complex coordinates \(z_1,z_2\), Kähler potential

\[
\mathcal K=S^\alpha,\qquad
S=|z_1|^2+|z_2|^2,\qquad0<\alpha<1.
\]

Its Hermitian metric is

\[
g_{i\bar j}=\alpha S^{\alpha-1}
\left(\delta_{ij}+(\alpha-1)\frac{\bar z_i z_j}{S}\right).
\]

The radial complex eigenvalue is \(\alpha^2S^{\alpha-1}\), and the transverse one is \(\alpha S^{\alpha-1}\), so the metric is positive. The holomorphic homothety is \(\chi^i=z_i/\alpha\), with \(g_{i\bar j}\bar\chi^{\bar j}=\partial_i\mathcal K\). Using the real metric \(ds^2=2g_{i\bar j}dz_i d\bar z_j\), its cone radius is \(\rho^2=2\mathcal K\). The associated Reeb generator is

\[
\xi=\frac1\alpha(\partial_{\theta_1}+\partial_{\theta_2}),
\qquad |\xi|^2=\rho^2.
\]

These are precisely the Kähler-cone conditions for the classical superconformal sigma-model construction; see [Kuzenko–Raptakis, Section 3.5, equations 3.28–3.36](https://arxiv.org/html/1912.08552v2#S3.SS5). This reference supplies the geometric interface, not a quantum CFT completion of the present cone.

Choose instead the faithful compact flavor circle

\[
k=\partial_{\theta_1}-\partial_{\theta_2},\qquad
t=\frac{|z_1|^2-|z_2|^2}{S}.
\]

A direct contraction gives

\[
\boxed{
\frac{|k|^2}{\rho^2}
=\alpha+\alpha(\alpha-1)t^2,
\qquad
\frac{g(k,\xi)}{\rho^2}=\alpha t.}
\]

The largest flavor inertia occurs at \(t=0\), where \(|k|^2/\rho^2=\alpha\) and \(k\perp\xi\). On either coordinate axis the two circles are collinear, but the inertia is only \(\alpha^2\). Thus the projected minimizing helical trajectory is not a Reeb trajectory.

For a homogeneous configuration on the unit sphere, minimizing its radius at fixed flavor charge gives the classical energy

\[
E_{\mathrm{cl}}(Q)=\frac{m_d Q}{\sqrt{\max |k|^2/\rho^2}}
=\frac{m_d Q}{\sqrt\alpha},\qquad m_d=\frac{d-2}{2}.
\]

In a four-dimensional \(\mathcal N=1\) interpretation, a holomorphic coordinate has the formal protected dimension \(\Delta_z=1/\alpha\). If the protected coordinate ring is \(\mathbb C[z_1,z_2]\), its flavor-charge minimum is \(Q/\alpha\). The classical projected minimum is strictly smaller,

\[
\frac Q{\sqrt\alpha}<\frac Q\alpha.
\]

Choosing \(\alpha<1\) avoids the trivial free-scalar unitarity-bound artifact: the coordinate weight is greater than one. Nevertheless no complete four-dimensional CFT realizing this particular cone has been supplied here. The result only proves that Kähler structure, positive metric and compact flavor action do not imply Reeb alignment or BPS dominance. It is compatible with the negative logarithmic correction studied in the accompanying higher-dimensional route.

## Additional rigidity with eight supercharges

The preceding cone is not hyperkähler for \(\alpha\ne1\). Indeed

\[
\det g=\alpha^3S^{2\alpha-2},\qquad
\operatorname{Ric}_{i\bar j}
=2(1-\alpha)\partial_i\partial_{\bar j}\log S\ne0.
\]

Hyperkähler cones are Ricci flat and carry additional complex structures; their role in sigma models with eight supercharges is developed in [Kuzenko, *\(\mathcal N=2\) supersymmetric sigma-models and duality*, Sections 4–5](https://arxiv.org/abs/0910.5771). The Kähler example therefore cannot be transferred unchanged to the Higgs-branch geometry required by five- or six-dimensional theories with eight supercharges.

There is a useful minimal-dimension rigidity statement. A real four-dimensional Ricci-flat metric cone with a smooth complete compact three-dimensional link has

\[
\operatorname{Ric}_{\rm link}=2g_{\rm link}.
\]

In three dimensions the Riemann tensor is determined by the Ricci tensor, so its sectional curvature is one. The link is a spherical space form, and the cone is locally flat, globally a finite quotient of \(\mathbb R^4\) under the stated regularity assumptions. A tri-holomorphic flavor circle on its flat cover has a direction aligned with a suitable Reeb generator. If its invariant holomorphic functions are realized as nonnilpotent Higgs-branch operators, they give a protected sublattice whose slope agrees with that classical cone minimum.

This yields an upper tower at the classical minimum slope and excludes a positive correction above that same slope on its sublattice, provided that the cone controls the asymptotic minimum. It does not by itself furnish a full-spectrum flavor lower bound, rule out another branch with a smaller slope, or prove pairwise superadditivity for a spectrum lying below the protected tower. For an actual finite quotient of a free hypermultiplet theory, the free spectral lower bound supplies the missing step and gives an exact additive sublattice; for an interacting CFT with the same moduli geometry, that inference needs additional input.

## A three-dimensional realization of the geometric gap

Although it is outside the higher-dimensional subtask, a standard \(3d\ \mathcal N=2\) Chern–Simons matter family makes the Kähler projection distinction concrete. Take \(U(1)_k\) with two chirals \(Q_1,Q_2\) of gauge charge \(+1\), one chiral \(P\) of gauge charge \(-1\), and no superpotential. Choose the parity-anomaly-compatible half-integer level with \(|k|>1/2\), and the flavor charges \((1,-1,0)\).

The mesonic coordinates are \(z_i=Q_iP\). The classical quotient gives \(\mathcal K=2\sqrt{|z_1|^2+|z_2|^2}\). No nonzero magnetic sector contributes a gauge-invariant scalar chiral monopole: all matter is massive in such a monopole background, while the effective gauge CS levels \(k\pm1/2\) are nonzero. This follows from the massless-dressing rule and magnetic-lattice restriction in [Cremonesi–Mekareeya–Zaffaroni, Sections 2.4 and 3.3](https://arxiv.org/html/1607.05728#S3.SS3). The scalar chiral ring is consequently mesonic, \(\mathbb C[z_1,z_2]\), in this regime.

At the standard weakly coupled large-level fixed point, \(\Delta_z\) approaches one. The flavor-current scalar has exact dimension one and flavor charge two, while the charge-two chiral-ring minimum is \(2\Delta_z>1\) for sufficiently large finite level. This is another strict current-versus-chiral comparison. If the two-derivative moduli EFT is used at fixed finite \(k\), its \(U(2)\) symmetry and conformal homogeneity fix the Kähler form to \(C S^\alpha\), with \(\alpha=1/(2\Delta_z)\). Its homogeneous flavor trial state has leading slope \(\sqrt{\Delta_z/2}<\Delta_z\). The latter is an EFT variational conclusion; it is not an exact formula for the full minimum or a superadditivity counterexample.

### Conditional strict Casimir sign

For this two-complex-dimensional cone, the three-dimensional projected scalar Casimir bound is strictly negative when \(0<\alpha<1\). This follows from the quadratic geometry without evaluating its full frequency sum.

Write \(t=\cos\beta\), \(\varphi=\theta_1-\theta_2\), and \(\psi=\theta_1+\theta_2\). The cone base metric is

\[
g_{\rm base}=\frac14\left[
\alpha(d\beta^2+\sin^2\beta\,d\varphi^2)
+\alpha^2(d\psi+\cos\beta\,d\varphi)^2\right].
\]

For \(k=2\partial_\varphi\), its inertia is

\[
h=|k|^2=\alpha+\alpha(\alpha-1)\cos^2\beta.
\]

The projected orbit is at \(\beta=\pi/2\). The shape Hessian is strictly negative there, while the orthogonal \(\psi\) circle is a flat angular direction. With \(\mu=1/(2\sqrt\alpha)\), the canonical transverse matrix \(M=-\mu^2\operatorname{Hess}h/2\) therefore has eigenvalues

\[
\operatorname{Spec}(M)=\left\{\frac{1-\alpha}{\alpha},0\right\}.
\]

The transverse space has only two real dimensions. Any antisymmetric matrix \(A\) on it has \(A^2=-\nu^2 I\), so a rank-one positive \(M\) cannot obey the scalar saturation condition \(M-A^2=I/4\). The [projected bound and its equality condition](moduli-saturation.md#quadratic-saturation) consequently imply

\[
\alpha_0^{\rm scalar}<0.
\]

The separately nonpositive fermion contributions in the stated moduli EFT cannot cancel this strict inequality. Hence, **if this smooth projected moduli phase describes the exact large-charge minimum on an occupied sublattice with a uniform expansion**, its constant term is strictly negative. The uniform remainder argument in [moduli saturation](moduli-saturation.md#uniform-passage-from-an-expansion-to-a-charge-unit) then gives a sufficiently large charge unit satisfying weak superadditivity for every positive pair of its multiples.

This implication does not establish that the Higgs-branch phase exhausts the full CFT minimum, determine the required charge unit, or replace the fixed-finite-\(k\) large-charge matching. It shows that failure of chiral-ring minimization in this example is compatible with, and conditionally supports, the weak conjecture.
