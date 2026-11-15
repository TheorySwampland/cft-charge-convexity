# Saturated moduli expansion and forward positivity

The projected three-dimensional moduli EFT bound has a sharp equality condition: a vanishing scalar constant term forces a conformal free fluctuation spectrum, but does not force the interacting EFT to be free. A separate axio-dilaton example below has a positive inverse-charge correction while its leading flat-space forward scattering matrix is strictly positive. These are EFT results, not a counterexample furnished by an admissible CFT. The missing UV completion is essential.

## Quadratic saturation

Use the canonical transverse matrices of [Popov–Sharon, Section 3](../input/arxiv-2607.28726v1/source/draft.tex), with the projected minimum satisfying \(M\geq0\). Their variational comparison gives

\[
\alpha_0^{\mathrm{scalar}}
=\sum_i\xi(\kappa_i-\tfrac14)-D,
\qquad D\geq0,
\qquad \kappa_i\in\operatorname{Spec}(M-A^2).
\]

Here \(A\) is antisymmetric. The convergent definition of the scalar Casimir function is

\[
\xi(x)=\sum_{\ell=0}^{\infty}
\left[a_\ell\sqrt{a_\ell^2+x}-a_\ell^2-\frac{x}{2}\right],
\qquad a_\ell=\ell+\frac12.
\]

For \(x\geq-1/4\), strict concavity of the square root makes every summand nonpositive, and strictly negative when \(x\ne0\). Therefore

\[
\boxed{\alpha_0^{\mathrm{scalar}}=0
\quad\Longleftrightarrow\quad M-A^2=\frac14 I.}
\]

Necessity follows because every term in the reference Casimir sum is nonpositive and \(D\geq0\). For sufficiency, \(M=A^2+I/4\) commutes with \(A\), so the actual and reference frequency sums agree and \(D=0\). An antisymmetric block of \(A\) of magnitude \(\nu\) obeys \(0\leq\nu\leq1/2\), because \(M\geq0\), and gives frequencies

\[
\omega_{\ell,\pm}=\ell+\frac12\pm\nu.
\]

Unpaired modes have frequency \(\ell+1/2\). If the total constant term vanishes, the separately nonpositive fermion and gauge contributions must vanish as well. This deduction uses the source's established Casimir comparison; it does not require re-proving that comparison.

## Curved cone with saturated quadratic spectrum

Consider a bosonic conformal cone sigma model in three dimensions, with target metric

\[
ds^2=d\rho^2+\rho^2\left[dx^2+f_\epsilon(x)d\theta^2\right],
\quad
f_\epsilon(x)=\cos^2x+\epsilon\sin^4x\cos^4x,
\]

where \(-\pi/2\leq x\leq\pi/2\), \(\theta\sim\theta+2\pi\), and \(0<|\epsilon|<1\). The base is a smooth deformed sphere. Its inertia function has its global maximum \(f_\epsilon=1\) at \(x=0\). On the unit cylinder, the projected helical minimum is \(\rho=v\), \(x=0\), \(\theta=t/2\). Since

\[
f_\epsilon(0)=1,\qquad f'_\epsilon(0)=0,\qquad f''_\epsilon(0)=-2,
\]

the transverse canonical field \(z=vx\) has \(A=0\), \(M=1/4\), and zero scalar constant term. Nevertheless its base curvature is

\[
K_{\mathrm{base}}(x)=1-6\epsilon x^2+O(x^4).
\]

The cone is nonflat arbitrarily close to the orbit. Thus the equality condition fixes the relevant quadratic data while leaving higher fluctuation interactions. This model by itself gives neither a CFT completion nor the field theory inverse-charge coefficient. Spatial zero-mode quantum mechanics cannot supply that coefficient without controlling the other modes.

## Four-derivative axio-dilaton example

Take Lorentzian signature \((-++)\), a compact angle \(\theta\sim\theta+2\pi\), and

\[
\mathcal L_2=-\frac12(\partial r)^2
-\frac12r^2(\partial\theta)^2-\frac{\mathcal R}{16}r^2.
\]

The two-derivative theory is locally a free complex scalar. Define the Weyl-invariant metric \(\widehat g_{\mu\nu}=r^4g_{\mu\nu}\). Add

\[
S_4=\int d^3x\sqrt{-\widehat g}\left[
c_1\widehat R_{\mu\nu}\widehat R^{\mu\nu}
+c_3\widehat R^{\mu\nu}\partial_\mu\theta\partial_\nu\theta
+c_5\big(\widehat g^{\mu\nu}\partial_\mu\theta\partial_\nu\theta\big)^2
\right].
\]

This is a subfamily of the higher-derivative moduli actions described in [Cuomo–Rastelli–Sharon, Section 2](../input/arxiv-2406.19441v2/source/draft.tex), equation `eq_EFT_4derivatives`. All three coefficients are dimensionless. A positive common small factor may multiply them. The EFT is used only around large nonzero \(r\); no assertion about the singular point \(r=0\) is made.

### Fixed-charge energy

Let \(V=\operatorname{vol}(S^2)=4\pi\). The leading homogeneous fixed-charge solution has

\[
\mu=\dot\theta=\frac12,
\qquad Q=\frac{Vv^2}{2},
\qquad E_2=\frac Q2.
\]

On the unit cylinder \(R_{\mu\nu}R^{\mu\nu}=2\) and \(R^{tt}=0\). Consequently

\[
L_4\big|_{\mathrm{helix}}
=\frac{V}{v^2}\left(2c_1+\frac{c_5}{16}\right).
\]

At first order in the derivative correction, stationarity of the leading fixed-charge variational problem gives \(\delta E=-L_4|_{\mathrm{helix}}\). Changes of \(v\) and \(\mu\) contribute only at higher order. Thus

\[
\boxed{\Delta(Q)=\frac Q2-
\frac{V^2}{32Q}(32c_1+c_5)+o(Q^{-1})}
\]

within this large-charge EFT, with the two-derivative vacuum contribution normalized to zero. The constant term vanishes. The locally free two-derivative action has no interaction diagrams that could independently contribute at order \(Q^{-1}\); loops involving the four-derivative interaction are more suppressed in \(1/Q\).

### Flat-space scattering coefficient

The following computation tests whether leading forward positivity forces \(32c_1+c_5\geq0\). Standard analyticity constraints motivate positivity of leading irrelevant forward coefficients; see [Adams et al.](https://arxiv.org/abs/hep-th/0602178). The explicit calculation below only tests those conditions and is not a sufficient UV-completability test.

Write

\[
X=(\partial r)^2,\qquad Y=(\partial\theta)^2,\qquad Z=\partial r\cdot\partial\theta.
\]

The flat leading equations are \(\Box r=rY\) and \(\Box\theta=-2Z/r\). The Ricci tensor of \(\widehat g=r^4\eta\), after the leading equation is used, is

\[
\widehat R_{\mu\nu}
=-\frac{2}{r}\partial_\mu\partial_\nu r
+\frac{6}{r^2}\partial_\mu r\partial_\nu r
-2\eta_{\mu\nu}\left(Y+\frac X{r^2}\right).
\]

Integration by parts and these equations reduce the first two operators to

\[
\begin{aligned}
\sqrt{-\widehat g}\,\widehat R_{\mu\nu}\widehat R^{\mu\nu}
&\simeq \frac{4X^2}{r^6}-\frac{4XY}{r^4}+\frac{24Y^2}{r^2},\\
\sqrt{-\widehat g}\,\widehat R^{\mu\nu}\partial_\mu\theta\partial_\nu\theta
&\simeq-\frac{4Z^2}{r^4}+\frac{XY}{r^4}-\frac{3Y^2}{r^2}.
\end{aligned}
\]

Here \(\simeq\) denotes equivalence for on-shell amplitudes at this derivative order. For an explicit intermediate check, if \(S_{\mu\nu}=\partial_\mu\partial_\nu r\), the relevant integrated identities are

\[
\begin{aligned}
\int r^{-5}S_{\mu\nu}\partial^\mu r\partial^\nu r
&=\int\left(\frac{5X^2}{2r^6}-\frac{XY}{2r^4}\right),\\
\int r^{-4}S_{\mu\nu}S^{\mu\nu}
&=\int\left(\frac{10X^2}{r^6}-\frac{6XY}{r^4}+\frac{Y^2}{r^2}\right),\\
\int r^{-3}S_{\mu\nu}\partial^\mu\theta\partial^\nu\theta
&=\int\left(\frac{5Z^2}{r^4}-\frac{3XY}{2r^4}+\frac{Y^2}{2r^2}\right).
\end{aligned}
\]

Around \(r=v\), use local Cartesian fluctuations \(r\cos\theta=v+\varphi\), \(r\sin\theta=\pi\). The two-derivative action is exactly free, so no exchange graph is omitted at order \(p^4\). Two four-derivative cubic vertices connected by a massless propagator first contribute at order \(p^{4+4-2}=p^6\). The on-shell quartic interaction is

\[
\mathcal L_4^{(4)}\simeq\frac1{v^6}\left[
A(\partial\varphi)^4+B(\partial\pi)^4
+C(\partial\varphi)^2(\partial\pi)^2
+D(\partial\varphi\cdot\partial\pi)^2\right],
\]

with

\[
A=4c_1,\qquad B=24c_1-3c_3+c_5,\qquad
C=-4c_1+c_3,\qquad D=-4c_3.
\]

In units \(s^2/v^6\), the forward coefficient matrix has blocks

\[
\begin{pmatrix}4A&C+D/2\\ C+D/2&4B\end{pmatrix}
\quad\text{on }(\varphi\varphi,\pi\pi),
\qquad
\begin{pmatrix}D&C+D/2\\ C+D/2&D\end{pmatrix}
\quad\text{on }(\varphi\pi,\pi\varphi).
\]

Now choose

\[
\boxed{c_1=\frac14,\qquad c_3=-2,\qquad c_5=-11.}
\]

Then \((A,B,C,D)=(1,1,-3,8)\), and the two forward matrices are

\[
\begin{pmatrix}4&1\\1&4\end{pmatrix},
\qquad
\begin{pmatrix}8&1\\1&8\end{pmatrix}.
\]

Their eigenvalues are \(3,5,7,9\), all strictly positive. In particular, every elastic real polarization passes the leading forward positivity test, and the full displayed coefficient matrix is positive definite. Nevertheless \(32c_1+c_5=-3\), so the helical expansion is

\[
\Delta(Q)=\frac Q2+\frac{3\pi^2}{2Q}+o(Q^{-1}).
\]

If this were the exact large-charge asymptotic of a completed CFT for all sufficiently large occupied \(Q\), the equal-charge defect would be

\[
\Delta(2Q)-2\Delta(Q)=-\frac{9\pi^2}{4Q}+o(Q^{-1})<0.
\]

Taking \(Q=kq_0\to\infty\) would defeat every charge unit. At present, the conclusion is instead that these leading forward positivity inequalities alone do not fix the sign needed in the saturated moduli regime.

## Uniform passage from an expansion to a charge unit

The quantifier over all positive pairs requires a uniform estimate, including highly unequal charges. Suppose occupied charges on a fixed sublattice \(h\mathbb Z_{>0}\) obey

\[
f(q)=aq+b+R(q),\qquad |R(q)|\leq Cq^{-s},\qquad s>0
\]

for every sufficiently large \(q\) in that sublattice. If \(b<0\), then for \(x,y\) in the same tail,

\[
f(x+y)-f(x)-f(y)\geq-b-3C\min(x,y)^{-s}.
\]

Thus any sufficiently large multiple \(q_0\) of \(h\) makes every positive pair of its multiples superadditive. This supplies exact inequalities once the uniform remainder bound is assumed; it does not require checking infinitely many pairs individually.

For a saturated expansion, suppose instead

\[
f(q)=aq+cq^{-s}+R(q),\qquad
|R(q)|\leq Cq^{-s-\eta},\qquad s,\eta>0.
\]

If \(x\leq y\), then

\[
x^{-s}+y^{-s}-(x+y)^{-s}\geq x^{-s}.
\]

Consequently \(c<0\) gives

\[
f(x+y)-f(x)-f(y)\geq
|c|x^{-s}-3Cx^{-s-\eta}>0
\]

uniformly for sufficiently large \(x\). Again one sufficiently large multiple \(q_0\) of \(h\) works for every positive pair. If \(c>0\), the equal-charge defect is instead

\[
f(2Q)-2f(Q)=-(2-2^{-s})cQ^{-s}
+O(Q^{-s-\eta})<0.
\]

For any proposed \(q_0\), choose arbitrarily large \(Q\) divisible by both \(h\) and \(q_0\). This disproves that charge unit. Thus a positive leading inverse-power correction on even one such asymptotic sublattice would defeat every \(q_0\), provided the expansion describes the exact minimized spectrum.

## Remaining requirement

The mathematical deductions and EFT coefficient example have complete derivations above and remain pending independent human review. The research problem is still unresolved: neither an admissible CFT realizing these coefficients nor a universal CFT constraint excluding them has been established. Further useful constraints could involve supersymmetry, the global geometry and operator realization of the moduli cone, non-forward dispersion relations, higher-point amplitudes, or conditions on a conformal completion at the cone tip. Passing the displayed forward test does not establish locality, unitarity, or existence of such a completion.
