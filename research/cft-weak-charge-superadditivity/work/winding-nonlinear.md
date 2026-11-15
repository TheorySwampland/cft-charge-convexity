# Nonlinear winding and its induced metric

Status: exact nonlinear projections within the specified LPA′ approximation, a gapped equivariant interpolation, and direct one-loop metric matching have been derived; pending external review. No self-consistent quantum fixed functional has been constructed.

The linear obstruction in [winding-fixed-functional.md](winding-fixed-functional.md) does not extend automatically to the repaired model. Neutral mixing and heavy quartic functions change the radial equations and their regular-origin data. There is also no mass-bundle index obstruction to smoothing the repaired pair. The new metric calculation identifies a separate consistency condition: when the metric is entirely induced by a pure winding massive pair, the cone angle moves its helical frequency to the cancellation endpoint. A finite canonical contribution does not have the same consequence.

The symbolic calculation is [winding_nonlinear.py](winding_nonlinear.py):

    uv run research/cft-weak-charge-superadditivity/work/winding_nonlinear.py

It verifies the mass-matrix algebra, nonlinear threshold contraction, quartic traces, and one-loop metric coefficients. This command passed during this exploration.

## Exact nonlinear mass projection

Use the circle quotient chart \(\Phi=r>0\), \(y=(u,v,a,b)\) from the fixed-function note, and define

\[
Q=2(ab-uv),\quad I=av+bu,\quad
S=u^2+v^2+a^2+b^2,\quad
D=a^2-b^2+u^2-v^2.
\]

For the equal-magnitude opposite-signed repair there is an additional real \(SO(2)\) rotating \((\Psi,\overline A)\). Its bilinears satisfy

\[
S^2=D^2+Q^2+4I^2.
\]

The quadratic heavy-field superpotential and the complete odd quartic basis preserving this extra symmetry can be written

\[
F_2=f(r)Q+m(r)I,
\qquad
F_4=a_4(r)SQ+b_4(r)SI+c_4(r)DQ+d_4(r)DI.
\]

The original repair is \(f=gr^2\), \(m=0\), \(b_4=\lambda\), with the other displayed quartics initially zero. The neutral function \(m(r)\) is symmetry allowed and must be retained.

The heavy Hessian is

\[
M=\begin{pmatrix}
0&-2f&0&m\\
-2f&0&m&0\\
0&m&0&2f\\
m&0&2f&0
\end{pmatrix},
\qquad
M^2=\Omega^2I_4,\quad\Omega^2=4f^2+m^2.
\]

Let

\[
\alpha=\frac{1-\Omega^2}{(1+\Omega^2)^2},
\qquad
\beta=\frac{3+\Omega^2}{(1+\Omega^2)^2},
\]

and define

\[
\begin{aligned}
T_f={}&8ff'^2-2fm'^2+4mf'm'-\frac{72f^3}{r^2},\\
T_m={}&16ff'm'-8mf'^2+2mm'^2-\frac{72f^2m}{r^2}.
\end{aligned}
\]

The exact quadratic part of the canonical threshold trace is

\[
\boxed{\begin{aligned}
\left.\operatorname{tr}\frac{H}{1+H^2}\right|_{y^2}
={}&\left(f''+\frac{f'}r-\frac{9f}{r^2}
+16\alpha a_4-\beta T_f\right)Q\\
&+\left(m''+\frac{m'}r+16\alpha b_4-\beta T_m\right)I.
\end{aligned}}
\]

This result is nonperturbative in the background Hessian \(M\), within the local-potential projection. To derive it, expand the full Hessian around the branch as

\[
H_0=\operatorname{diag}(0,0,M),
\qquad H_1=\begin{pmatrix}0&B\\B^T&0\end{pmatrix},
\]

where the rows of \(B\) are \(\nabla_yF_{2,r}\) and \(3f\nabla_yD/r\). For \(h(x)=x/(1+x^2)\), the light–heavy divided difference is

\[
\frac{h'(\ell)-h'(0)}{\ell}
=-\ell\frac{3+\ell^2}{(1+\ell^2)^2}.
\]

Consequently the second-order mixing contributes \(-\beta\operatorname{tr}(BMB^T)\). Direct multiplication gives \(\operatorname{tr}(BMB^T)=T_fQ+T_mI\). The heavy-quartic term contributes \(\alpha\Delta_yF_4\), with

\[
\Delta_yF_4=16a_4Q+16b_4I.
\]

The other two quartics are harmonic; their absence from this projection does not mean they can be omitted from their own flows.

### Radial fixed equation

With the common constant anomalous dimension and regulator of the earlier LPA′ note, put

\[
s_\eta=\frac{1+\eta}{2},\qquad
\kappa_\eta=\frac{3-\eta}{24\pi^2}.
\]

The necessary quadratic fixed equations are

\[
\boxed{\begin{aligned}
0={}&(\eta-1)f+s_\eta rf'
-\kappa_\eta\left[f''+\frac{f'}r-\frac{9f}{r^2}
+16\alpha a_4-\beta T_f\right],\\
0={}&(\eta-1)m+s_\eta rm'
-\kappa_\eta\left[m''+\frac{m'}r
+16\alpha b_4-\beta T_m\right].
\end{aligned}}
\]

Thus the original ansatz \(m=0,b_4=\lambda\ne0\) is not preserved: the neutral mixing is generated through \(-16\kappa_\eta\alpha\lambda\), except at an isolated threshold where \(\Omega^2=1\).

For regular origin data,

\[
f=c_3r^3+c_5r^5+\cdots,\quad
m=m_0+m_2r^2+\cdots,\quad
a_4=a_3r^3+\cdots,\quad b_4=b_0+\cdots,
\]

let \(\alpha_0,\beta_0\) denote the threshold functions at \(\Omega^2=m_0^2\). The equations imply

\[
\boxed{
m_2=\frac{(\eta-1)m_0/\kappa_\eta-16\alpha_0b_0}{4},
\qquad
c_5=\frac{(1+5\eta)c_3}{32\kappa_\eta}
-\alpha_0a_3+\frac32\beta_0m_0m_2c_3.}
\]

The free coefficient \(a_3\) and neutral mixing genuinely modify the linear Kummer recursion. Its previous endpoint obstruction therefore cannot be used as a nonlinear no-go theorem.

There is another useful matching condition. At any radius where \(\Omega^2=1\), one has \(\alpha=0\), \(\beta=1\). The quartic traces drop out, so a smooth fixed solution must satisfy

\[
\begin{aligned}
\frac{(\eta-1)f+s_\eta rf'}{\kappa_\eta}
&=f''+f'/r-9f/r^2-T_f,\\
\frac{(\eta-1)m+s_\eta rm'}{\kappa_\eta}
&=m''+m'/r-T_m.
\end{aligned}
\]

Such a crossing is unavoidable if \(m_0^2<1\) and the outer heavy mass grows without bound. Solving algebraically for arbitrary quartic traces without imposing these conditions would introduce a spurious pole at that radius.

This remains an exact projection of a specified approximation, not a closed fixed-point computation. Heavy-sixth-order functions enter the quartic flow, and a field-dependent metric changes both the Hessian and its flow. A numerical solution of these two equations alone would not establish a fixed functional. No such incomplete numerical solution is reported here.

## No paired mass-bundle index obstruction

The equal-magnitude repaired pair admits an explicit gapped contraction. Define real symmetric matrices

\[
T_1=I\otimes\sigma_z,\qquad
T_2=-\tau_z\otimes\sigma_x,\qquad
T_3=\tau_x\otimes\sigma_x.
\]

They obey \(T_i^2=I\) and \(\{T_i,T_j\}=0\) for \(i\ne j\). The winding mass and the permitted neutral mixing are

\[
M_{\mathrm w}=2f(r)
\big(\sin3\theta\,T_1+\cos3\theta\,T_2\big),
\qquad M_0=mT_3,
\]

where \(M_0\) is the Hessian of \(m\operatorname{Im}(A\Psi)\). Therefore

\[
(M_{\mathrm w}+M_0)^2=(4f^2+m^2)I_4.
\]

The family

\[
\cos t\big(\sin3\theta\,T_1+\cos3\theta\,T_2\big)
+\sin t\,T_3,\qquad0\le t\le\pi/2,
\]

has squared mass equal to the identity throughout and contracts the angular texture to a constant. The added term respects the internal circle. Thus the paired winding has no residual index forcing extra heavy states or a gap closing along this contraction.

An explicit smooth superpotential replaces each \(\Phi^3/|\Phi|\) by

\[
\frac{\Phi^3}{\sqrt{|\Phi|^2+\epsilon^2}},\qquad\epsilon>0,
\]

and adds \(mI+\lambda IS\), with \(m,\lambda>0\). The opposite mass signs retain the unique classical \(\Phi\) branch. Away from \(\Phi=0\), its modulus equations still give \(W_{\mathrm w}=0\) and \(g\Psi^2=h\overline A^2\), since the common radial profile has nonzero derivative. Heavy-field Euler scaling then gives \(I(m+2\lambda S)=0\), so \(I=0\) and both heavy fields vanish when \(gh<0\). At \(\Phi=0\),

\[
|\nabla[I(m+\lambda S)]|^2
=S(m+\lambda S)^2+8\lambda mI^2+12\lambda^2SI^2>0
\]

for \(S>0\). The heavy spectrum is gapped even at the origin. The scales \(m,\epsilon\) explicitly break conformal invariance; this is a counterexample to a topology-only obstruction, not a CFT completion. At finite RG cutoff, dimensionless analogues of such core parameters are possible, but they would have to solve the coupled functional equations.

## Direct one-loop metric matching

For two real bosons of equal mass \(M>0\) and two Majoranas with opposite signed masses, let the fermion mass orientation have angle \(\vartheta\):

\[
M_F=M(\cos\vartheta\,\sigma_z+\sin\vartheta\,\sigma_x).
\]

The leading local metric correction can be obtained directly in \(\mathcal N=1\) components. The Euclidean bubble is

\[
I(p)=\int\frac{d^3k}{(2\pi)^3}
\frac1{(k^2+M^2)((k+p)^2+M^2)}
=\frac1{4\pi p}\arctan\frac p{2M}
=\frac1{8\pi M}-\frac{p^2}{96\pi M^3}+\cdots.
\]

The two bosons give \((\partial M)^2/(48\pi M)\). The two Majoranas give the radial term \((\partial M)^2/(24\pi M)\), obtained from the spin trace \(2[(2M^2+p^2/2)I(p)-I_{\mathrm{tadpole}}]\) and their determinant factors. For the off-diagonal mass variation, only the fermions contribute; the opposite mass signs give \(M(\partial\vartheta)^2/(16\pi)\). The complete result is

\[
\boxed{\Gamma_{2,E}
=\int d^3x\,
\frac{(\partial M)^2+M^2(\partial\vartheta)^2}{16\pi M}.}
\]

This component derivation does not assume an extra supersymmetry of the light theory. Its normalization agrees with the metric obtained from the one-loop expression \(K^{(1)}=|M|/(4\pi)\) in [Buchbinder–Merzlikin–Samsonov, Section 2.1](https://arxiv.org/html/1201.5579#S2.SS1) when the mass is a chiral background.

For the winding model, \(M=2gr^2\), \(\vartheta=3\theta\). In the convention \(\mathcal L_{2,E}=\tfrac12Z_r(\partial r)^2+\tfrac12Z_\theta r^2(\partial\theta)^2\), one pair induces

\[
\delta Z_r=\frac g\pi,\qquad
\delta Z_\theta=\frac{9g}{4\pi}.
\]

The repaired pair of blocks adds their contributions, replacing \(g\) by \(g+|h|\). This supplies a calculated angle shift, rather than allowing the cone angle to be chosen independently of the winding mass.

### Purely induced and finite-bare metric

For a more general mass law \(M=c r^p\) and phase \(\vartheta=n\theta\), the same induced metric is proportional to

\[
c\big[p^2r^{p-2}dr^2+n^2r^p d\theta^2\big].
\]

After canonical radial normalization, its cone angle satisfies \(b^2=n^2/4\), independently of \(p\). A leading homogeneous helix on this purely induced cone has \(\dot\theta=1/(2b)=1/|n|\), so the rotating mass eigenframe has

\[
|\nu|=\left|\frac n2\dot\theta\right|=\frac12.
\]

The equal-opposite-mass determinant coefficient then vanishes. The root's [mass-orbit geometry](mass-orbit-geometry.md) extends this relation to a general trace-norm orbit identity.

With a canonical contribution retained, let \(t\ge0\) be the total calculated radial loop correction. Then

\[
Z_r=1+t,\qquad Z_\theta=1+\frac94t,
\qquad
b^2=\frac{1+9t/4}{1+t},
\qquad
\nu^2=\frac{9(1+t)}{4(4+9t)}.
\]

Substitution into the known one-loop determinant kernel gives

\[
\boxed{
-\frac{(4\nu^2-1)(4\nu^2-3)}{192M}
=\frac{5(1+6t)}{64(4+9t)^2M}>0
\quad\text{for finite }t\ge0.}
\]

Thus the calculated metric moves the frequency toward the cancellation endpoint, but a finite canonical term leaves this one-loop kernel positive. Using the expression at arbitrarily large \(t\) would require a controlled resummation or large-\(N\) limit; it is not an all-loop result. These local derivative coefficients also require external momenta much smaller than the heavy gap. They cannot be inserted through a gapless apex as a complete field-dependent RG metric.

## Primary coordinate and cone angle

There is an exact scaling constraint if a modulus is described by the expectation value \(z=Re^{i\theta}\) of one local scalar primary of dimension \(\Delta\). Along a one-complex-dimensional branch, dilatations map \(R\mapsto\lambda^\Delta R\), while a physical massive gap scales by \(M\mapsto\lambda M\). Hence an exact fixed-coupling mass law \(M=cR^p\) requires

\[
\boxed{p\Delta=1.}
\]

If a proposed completion retained the literal physical law \(M\propto|\langle\Phi\rangle|^2\) with \(\Phi\) the same local primary, it would force \(\Delta_\Phi=1/2\). Scalar unitarity shortening then gives a free field. Its decoupled vacuum expectation value cannot generate an interacting heavy mass. Thus an interacting completion must change this literal primary-coordinate interpretation, its mass exponent, or the accompanying kinetic normalization. This is not an obstruction to writing \(M\propto r^2\) in canonical moduli-EFT radius: that radius need not itself be a local primary expectation value.

The cone angle is not determined by \(\Delta\) alone in \(\mathcal N=1\). The general circle-invariant metric with the required closed homothety is

\[
ds^2=A R^{1/\Delta-2}dR^2
+B R^{1/\Delta}d\theta^2,
\qquad A,B>0.
\]

Closedness removes the radial–angular cross term. Setting \(r=2\Delta\sqrt A\,R^{1/(2\Delta)}\) gives

\[
ds^2=dr^2+b^2r^2d\theta^2,
\qquad b^2=\frac{B}{4\Delta^2A}.
\]

The familiar relation \(b=1/(2\Delta)\) requires the additional Hermitian-coordinate condition \(A=B\), which is not supplied by minimal supersymmetry. A smooth nondegenerate apex metric in the same Cartesian coordinate would force \(\Delta=1/2\) and \(A=B\), but the moduli EFT of an interacting CFT need not remain valid at its apex. Neither assumption can be imported without establishing it in the candidate theory.

## Remaining requirement

The nonlinear analysis leaves a sharper problem. Neutral mixing and quartic radial functions can alter the endpoint recursion, so the linear obstruction is insufficient; at the same time, their coupled flows and the metric must be solved rather than adjusted independently. Paired winding is topologically removable, so no index argument settles the issue. The one-loop metric supplies a genuine relation between mass winding and cone angle and explains cancellation when this metric is wholly induced, but a finite canonical contribution retains the adverse local kernel.

A useful completion must therefore produce a regular nonlinear fixed functional with its self-consistent kinetic term and a physically identified primary coordinate. The fixed-function hierarchy and physical mass scaling constrain that construction. No current result proves that it exists, excludes it for all strong couplings, or determines the full CFT charge minimum.
