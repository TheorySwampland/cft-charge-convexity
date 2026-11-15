# Dispersive cone and possible completion of the axio-dilaton example

The adverse coefficient vector in [moduli-saturation.md](moduli-saturation.md) lies inside the complete leading forward dispersive cone for two real scalar modes. That particular vector requires an odd-spin absorptive contribution, but another adverse vector below admits scalar exchanges alone at the vacuum four-point level. The remaining obstruction is therefore stronger than a spin selection rule: a positive exchange decomposition is available, while a completion respecting the nonlinear dilaton and axion symmetries has not been constructed.

## Crossing-compatible spectral decomposition

Use the flat-vacuum quartic coefficients

\[
\mathcal L_4=\frac1{v^6}\left[
A(\partial\varphi)^4+B(\partial\pi)^4
+C(\partial\varphi)^2(\partial\pi)^2
+D(\partial\varphi\cdot\partial\pi)^2\right].
\]

The coefficient \(F_{ij,kl}\) of the forward amplitude, with the common \(s^2/v^6\) removed, is

\[
F=
\begin{pmatrix}
4A&C+D/2&0&0\\
C+D/2&4B&0&0\\
0&0&D&C+D/2\\
0&0&C+D/2&D
\end{pmatrix}
\]

in the ordered pair basis \((11,22,12,21)\). Ordinary forward matrix positivity by itself is not the definition of the dispersive cone. The relevant optical-theorem representation is a positive sum of tensors \(m_{ij}m_{kl}+m_{il}m_{kj}\), with symmetric or antisymmetric \(m\) for even or odd spin. This is the framework of [Li et al., equations 3–4 and the two-scalar example](https://arxiv.org/html/2101.01191v2); their equations 6–7 give the complete leading two-scalar bounds.

For an explicit decomposition in the present normalization, let the integrated positive-channel spectral matrix be

\[
R=
\begin{pmatrix}
a&c&0&0\\
c&b&0&0\\
0&0&d+e&d-e\\
0&0&d-e&d+e
\end{pmatrix},
\qquad
a,b,d,e\geq0,\quad c^2\leq ab.
\]

The last block has a symmetric eigenvector with weight \(2d\) and an antisymmetric eigenvector with weight \(2e\). Adding the crossed channel,

\[
F_{ij,kl}=R_{ij,kl}+R_{il,kj},
\]

gives

\[
a=2A,\qquad b=2B,\qquad
D=2(d+e),\qquad C=c-2e.
\]

Therefore such a decomposition exists exactly when

\[
A,B,D\geq0,\qquad
[C,C+D]\cap[-2\sqrt{AB},\,2\sqrt{AB}]\ne\varnothing.
\]

Equivalently,

\[
\boxed{A,B,D\geq0,\qquad
C\leq2\sqrt{AB},\qquad
C+D\geq-2\sqrt{AB}.}
\]

Necessity follows from \(c=C+2e\), \(0\leq e\leq D/2\), and the positive-semidefinite first block. For sufficiency choose any \(c\) in the displayed intersection and set \(e=(c-C)/2\), \(d=(D-c+C)/2\). This constructs the positive spectral matrix directly.

For the adverse example \((A,B,C,D)=(1,1,-3,8)\), one possible choice is

\[
a=b=2,\qquad c=0,\qquad d=\frac52,\qquad e=\frac32.
\]

Thus the candidate is inside the leading forward dispersive cone, not merely inside the cone of positive forward matrices. This conclusion concerns the twice-subtracted forward coefficient. It does not assert satisfaction of all non-forward, higher-derivative, or higher-point constraints of a complete amplitude.

## Specific odd-spin requirement

If the integrated odd-spin weight vanishes, \(e=0\), then \(C=c\) and

\[
|C|\leq2\sqrt{AB}.
\]

The candidate has \(|C|=3>2\), so any such positive dispersive representation requires an odd-spin channel. A convenient coefficient-level decomposition is

\[
(1,1,-3,8)
=(1,1,0,5)+(0,0,-3,3).
\]

The first term has an even-spin representation and can be modeled by scalar exchanges at the four-point coefficient level. The second is the antisymmetric-channel ray \(C=-D\), characteristic of an odd-spin exchange. A spin-two exchange belongs to the even channel and cannot replace the needed odd part in this decomposition.

For healthy scalar exchange alone, integrating out fields coupled to quadratic derivative sources produces a sum of squares,

\[
\sum_\alpha\frac1{2M_\alpha^2}
\left[g_{\alpha1}(\partial\varphi)^2
+g_{\alpha2}(\partial\pi)^2
+g_{\alpha3}\partial\varphi\cdot\partial\pi\right]^2.
\]

After the parity restrictions are imposed, Cauchy–Schwarz gives \(C\geq-2\sqrt{AB}\). This explains directly why purely scalar tree exchange cannot generate the adverse vector. It is not a restriction to scalar particles in the full UV theory: multiparticle intermediate states made of scalars can carry odd angular momentum.

## Adverse scalar-exchange vector

The odd-spin requirement just derived is specific to the first coefficient choice. Instead take

\[
(c_1,c_3,c_5)=\left(\frac14,-3,-11\right),
\qquad
(A,B,C,D)=(1,4,-4,12).
\]

The helical combination is still \(32c_1+c_5=-3\). At the vacuum four-point level, however, the interaction is a positive sum of scalar-source squares:

\[
\left[(\partial\varphi)^2-2(\partial\pi)^2\right]^2
+12(\partial\varphi\cdot\partial\pi)^2.
\]

The two forward blocks are

\[
\begin{pmatrix}4&2\\2&16\end{pmatrix},
\qquad
\begin{pmatrix}12&2\\2&12\end{pmatrix},
\]

both positive definite. The dispersive choice \(a=2\), \(b=8\), \(c=-4\), \(d=6\), \(e=0\) has no odd-spin weight. Thus removing odd-spin exchange would not eliminate every adverse coefficient vector.

More generally the axio-dilaton relation is

\[
C=-A-\frac D4,\qquad
32c_1+c_5=5A+B+3C.
\]

The scalar-exchange bound only gives

\[
32c_1+c_5\geq5A+B-6\sqrt{AB}.
\]

For \(A>0\) the right side is negative when \(1<B/A<25\). This is why a vacuum scalar-square representation alone cannot establish the sign of the large-charge correction.

## Conformally covariant scalar source

There is nevertheless an obstruction to the simplest nonlinear realization of those scalar squares. Let \(\chi_\alpha\) be dimensionless heavy real fields in the invariant metric \(\widehat g=r^4g\), with a positive mass Hessian \(M^2\) at the moduli branch. Restrict to a local two-derivative completion whose terms linear in the heavy fields are

\[
\sqrt{-\widehat g}\,\chi^T J,\qquad
J=a\,\widehat R+b\,\widehat Y+c\,\widehat\Box\theta,
\qquad
\widehat Y=\widehat g^{\mu\nu}\partial_\mu\theta\partial_\nu\theta,
\]

and whose quadratic potential is \(-\sqrt{-\widehat g}\,\chi^TM^2\chi/2\). The branch has no potential tadpole. Derivative mixing of a scalar with the angle can be integrated by parts into the displayed \(\widehat\Box\theta\) term.

The leading axio-dilaton equations on a curved background give

\[
\widehat R=-8\widehat Y,\qquad
\widehat\Box\theta=0.
\]

For example, \(\widehat R=r^{-4}(\mathcal R-8\Box r/r)\) and the radial equation \(\Box r=r(\partial\theta)^2+\mathcal Rr/8\) imply the first identity. Thus the linear source reduces on shell to \(J=(b-8a)\widehat Y\). Eliminating the heavy scalars at tree level gives

\[
\delta\mathcal L_4
=\frac{\sqrt{-\widehat g}}2
J^T(M^2)^{-1}J
\simeq
\frac{\sqrt{-\widehat g}}2
(b-8a)^T(M^2)^{-1}(b-8a)\,\widehat Y^2.
\]

It follows that this completion class produces only a nonnegative \(c_5\) after leading-equation field redefinitions. In vacuum coefficient language it has \(A=C=D=0\) and \(B\geq0\); in the fixed-charge energy it produces a nonpositive inverse-charge correction. Heavy kinetic corrections and cubic potential terms start at six derivatives because \(\chi=O(\partial^2)\).

The angular and radial sources in an arbitrary vacuum sum of squares therefore cannot be chosen independently in this conformally covariant class. A local symmetry-adapted frame can neutralize charges carried by massive fields along the broken circle, but that observation has not been used here as a theorem that the displayed source class exhausts every possible UV completion. Nonminimal higher-derivative interactions, loops, additional light sectors, and global behavior at the cone tip remain outside this argument.

## Minimal conformal vector completion

The generic vector-exchange interpretation needs additional care in a moduli problem. Consider a neutral heavy Proca field \(B_\mu\), expressed in the invariant metric \(\widehat g=r^4g\), with minimal action

\[
S_B=\int d^3x\sqrt{-\widehat g}
\left[
-\frac Z4F_{\mu\nu}F^{\mu\nu}
-\frac{M^2}{2}B_\mu B^\mu
+\kappa B^\mu\partial_\mu\theta
\right],
\]

where \(Z,M^2>0\) and the coefficients are constant. Constant coefficients are compatible with the nonlinear scale symmetry and the axion shift. Completing the square gives

\[
-\frac{M^2}{2}
\left(B_\mu-\frac{\kappa}{M^2}\partial_\mu\theta\right)^2
+\frac{\kappa^2}{2M^2}(\widehat\partial\theta)^2.
\]

The shifted field has the same field strength because \(d(d\theta)=0\) locally. Consequently

\[
B_\mu=\frac{\kappa}{M^2}\partial_\mu\theta
\]

solves its field equation for arbitrary smooth \(r,\theta\). Integrating it out at tree level generates only the two-derivative cone-angle shift, and no four-derivative interaction. The resulting two-dimensional cone remains locally flat away from its tip, provided the total angular kinetic coefficient stays positive.

Thus an isolated broken-vacuum cubic vector coupling does not establish a conformal completion: the symmetry-required mixing and additional interactions may cancel the putative four-derivative effect. This calculation excludes only the displayed minimal neutral Proca construction. It does not exclude nonminimal curvature couplings, charged heavy sectors, additional heavy fields, or loops.

### Gauge quotient on a rank-one cone

The same cancellation has a geometric interpretation for a conventional two-derivative gauged linear sigma model with an exact two-real-dimensional scale-invariant Higgs branch. Parameterize its branch by a radial variable \(\rho\) and a global internal orbit angle \(\theta\). The algebraic gauge connection obtained by minimizing the scalar kinetic energy is homogeneous of degree zero in \(\rho\). It has no radial component, because a compact gauge generator is orthogonal to radial dilation in the scalar kinetic metric.

If the global circle commutes with the gauge action, a symmetry-adapted gauge therefore has

\[
A_{\mathrm{alg}}=a\,d\theta,
\]

with a constant Lie-algebra element \(a\). Its pullback field strength vanishes:

\[
F[A_{\mathrm{alg}}]=d(a\,d\theta)+a\,d\theta\wedge a\,d\theta=0.
\]

Consequently evaluating the microscopic Maxwell term on the algebraic solution generates no tree-level four-derivative correction. Shifting the massive vector by this connection removes its leading derivative source. This statement is local on the smooth branch, which is the scope relevant to the derivative expansion; possible global holonomy does not change the vanishing pullback curvature.

This argument applies to the vector contribution in that conventional construction, not to every possible completion. Relaxation of massive normal scalars can still generate four-derivative terms, and loops can carry odd angular momentum even when the elementary massive fields are scalars. Nonminimal terms such as \(\widehat R_{\mu\nu}B^\mu B^\nu\) could evade the displayed minimal calculation, but already introduce higher-derivative couplings of the dilaton and need their own UV justification.

## Neutral scalar loop

A simple loop contribution also has the favorable sign. Consider one real heavy scalar whose Euclidean fluctuation operator in the invariant metric is

\[
\mathcal O=-\widehat\Box+M^2+\xi\widehat R,
\qquad M>0.
\]

The connection is trivial, and its mass is constant in invariant units. The local four-derivative heat coefficient, omitting total derivatives, is

\[
a_2=
\frac{\widehat R_{\mu\nu\rho\sigma}^2-\widehat R_{\mu\nu}^2}{180}
+\frac12\left(\xi-\frac16\right)^2\widehat R^2.
\]

This is the scalar specialization of [Vassilevich, equation 4.28](https://arxiv.org/pdf/hep-th/0306138). Here the coefficient is called \(a_2\) because it multiplies proper time squared; the cited source labels the corresponding integrated coefficient \(a_4\).

The proper-time integral in three dimensions gives

\[
\Gamma_{E,4}
=-\frac{1}{2(4\pi)^{3/2}}
\int_0^\infty ds\,s^{-1/2}e^{-M^2s}
\int d^3x\sqrt{\widehat g}\,a_2
=-\frac1{16\pi M}\int d^3x\sqrt{\widehat g}\,a_2.
\]

Write \(\kappa=(16\pi M)^{-1}>0\). After continuation to the Lorentzian action, the local term is \(+\kappa a_2\). The three-dimensional identity \(\widehat R_{\mu\nu\rho\sigma}^2=4\widehat R_{\mu\nu}^2-\widehat R^2\), followed by \(\widehat R=-8\widehat Y\), yields

\[
c_1=\frac{\kappa}{60},\qquad c_3=0,\qquad
c_5=\kappa\left[
32\left(\xi-\frac16\right)^2-\frac{16}{45}\right].
\]

Consequently

\[
\boxed{32c_1+c_5
=\kappa\left[\frac8{45}
+32\left(\xi-\frac16\right)^2\right]>0.}
\]

The fixed-charge inverse-power correction is negative. Directly on the unit cylinder, the same sign follows from

\[
a_2\big|_{\mathrm{cylinder}}
=\frac1{90}+2\left(\xi-\frac16\right)^2>0
\]

and the negative Euclidean effective-action coefficient.

This is a matching contribution after the induced potential and the two-derivative coefficients have been removed or matched so that the stipulated moduli branch and leading normalization persist. A standalone bosonic heavy scalar does not protect that branch: its lower-order determinant terms generally generate a dilaton potential. In a completed theory the fields or symmetry that cancel this potential may also change the four-derivative answer. The calculation does not cover a noncommuting mass matrix, angularly varying massive eigenspaces, or fermion and vector loops.

## Next constraint

The exact operator-spectrum statement remains open. The next useful step is a constraint that links nonlinear conformal soft identities and the existence of a two-real-dimensional moduli cone to the full massive exchange amplitude. Neither removing odd-spin weight nor requiring scalar-source squares in one vacuum suffices. Alternatively, a controlled CFT whose massive spectrum generates the adverse combination

\[
32c_1+c_5=2A+B-\frac{3D}{4}<0
\]

would make the EFT mechanism concrete. A conventional local tree-level scalar completion has an additional reason to favor the opposite sign: relaxing a massive normal direction lowers the constrained energy relative to its value on the moduli cone. Quantum corrections, global operator realization, and protection of the moduli space must all be controlled before this observation can be promoted to a statement about a CFT.
