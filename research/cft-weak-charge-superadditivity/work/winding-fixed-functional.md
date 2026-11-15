# Regular core and winding fixed function

Status: the complete regular marginal coupling sector has been classified and its leading strictly three-dimensional beta functions computed. Their positive radial flow excludes a nonzero weak fixed point in that sector. An explicit invariant fixed-function equation and a linearized regularity obstruction are also derived. These are not a solution or exclusion of the full nonlinear fixed functional. Results remain pending external review.

The target is the three-complex-field repair in [nonpolynomial-completion.md](nonpolynomial-completion.md), with charges \((2,3,-3)\), canonical real-field normalization, and a real superpotential odd under simultaneous complex conjugation. That model has a unique classical flat branch and positive local one-loop matching, but lacks a complete quantum fixed point.

Two executable records accompany this note:

    uv run research/cft-weak-charge-superadditivity/work/winding_quartic_beta.py
    uv run research/cft-weak-charge-superadditivity/work/winding_fixed_functional.py

The first contracts the beta tensor and verifies the positive polynomial identity below. The second enumerates the allowed operators and checks the quotient Hessian and Kummer reduction. Both were executed successfully.

## Regular polynomial sector

Define

\[
\rho=|\Phi|^2,\quad\sigma=|\Psi|^2,\quad\tau=|A|^2,
\quad u=\operatorname{Re}(A\Psi),\quad v=\operatorname{Im}(A\Psi),
\qquad u^2+v^2=\sigma\tau.
\]

Complex conjugation changes the sign of \(v\), leaving the other four invariants unchanged. Charge enumeration gives the following complete derivative-free superpotential basis through degree five:

| Degree | Conjugation-odd neutral basis | Gaussian bottom dimension |
| --- | --- | --- |
| Two | \(v\) | \(1\) |
| Three | None | — |
| Four | \(v\rho,v\sigma,v\tau,vu\) | \(2\) |
| Five | \(\operatorname{Im}(\Phi^3\overline\Psi^2),\operatorname{Im}(\Phi^3 A\overline\Psi),\operatorname{Im}(\Phi^3A^2)\) | \(5/2\) |

Thus the relevant superpotential mixing is \(mv\), and the regular marginal sector is exactly

\[
W_4=v\big(\lambda_0\rho+\lambda_1\sigma+\lambda_2\tau+\lambda_3u\big).
\]

The coefficient \(\lambda_3\) multiplies \(u\) without an extra factor of two. The repair's heavy self-interaction is the ray \(\lambda_0=\lambda_3=0\), \(\lambda_1=\lambda_2=\lambda\). The winding couplings are absent from the marginal basis. A regular fixed-point search must allow the relevant mixing and all four quartics, together with higher operators; retaining only the repair's self-interaction is not a general parametrization.

## Strictly three-dimensional beta function

Write \(W=Y_{ijkl}\phi_i\phi_j\phi_k\phi_l/4!\), where the six real fields have canonical kinetic terms and \(Y=W''''\) is fully symmetric. Restricting the ungauged two-loop Yukawa result of [Jack–Poole, equations (2.4) and (A.1)](https://arxiv.org/html/1607.00236v3) gives

\[
\begin{aligned}
(8\pi)^2\beta_{ijkl}
={}&2\sum_{\text{six external pairs }ij}
Y_{ijab}Y_{kacd}Y_{lbcd}
+\frac13\sum_{\text{four external legs }i}
H_{im}Y_{mjkl},\\
H_{ij}={}&Y_{iabc}Y_{jabc},
\qquad \eta_{ij}=\frac{H_{ij}}{96\pi^2}.
\end{aligned}
\]

Repeated internal indices are summed. Each external pair and its complement enters once in the first sum. The single-real-field convention check is \(\beta_Y=5Y^3/(24\pi^2)\). The supplied script makes all combinatorial factors explicit.

Introduce coordinates

\[
x=\lambda_0,\qquad s=\lambda_1+\lambda_2,
\qquad d=\lambda_1-\lambda_2,
\qquad z=\lambda_3,\qquad q=d^2+z^2.
\]

The complete leading beta functions in this symmetry sector are

\[
\boxed{\begin{aligned}
(8\pi)^2\beta_x&=32x(5x^2+6xs+4s^2+q),\\
(8\pi)^2\beta_s&=32(2x^3+4x^2s+18s^3+19sq),\\
(8\pi)^2\beta_d&=32d(x^2+19s^2+2q),\\
(8\pi)^2\beta_z&=32z(x^2+19s^2+2q).
\end{aligned}}
\]

These are ordinary three-dimensional logarithmic beta functions, not a \(4-\epsilon\) continuation. Their radial contraction is particularly useful:

\[
\frac{d(x^2+s^2+d^2+z^2)}{d\log\mu}
=\frac{P}{\pi^2}+O(\lambda^6),
\]

\[
\boxed{
P=5x^2\left(x+\frac45s\right)^2
+\frac{24}{5}x^2s^2+18s^4
+2(x^2+19s^2)q+2q^2.}
\]

Every term is nonnegative, and simultaneous vanishing forces \(x=s=d=z=0\). Hence the leading two-loop system has only the Gaussian fixed point, and all sufficiently weak trajectories run toward zero in the infrared after relevant couplings are tuned. The strict quartic lower bound on the unit coupling sphere also prevents higher perturbative orders from producing a fixed-point branch arbitrarily close to zero within this regular coupling sector.

On the self-interaction ray, the result simplifies to

\[
\beta_\lambda=\frac{36}{\pi^2}\lambda^3+O(\lambda^5).
\]

The extra polynomial interaction in the repair therefore cannot simply be declared a weak exactly marginal parameter. This conclusion does not exclude an isolated fixed point at order-one coupling, a nonuniform singular limit involving infinitely many operators, gauge interactions, or additional fields.

### Anomalous dimension

The calculation also gives nonzero wavefunction running at the same leading order. For the \(\Phi\) complex plane,

\[
\eta_\Phi=\frac{x^2}{2\pi^2}.
\]

The fields \((\Psi,\overline A)\) have the same circle charge, so they admit flavor mixing. In that complex flavor basis the real symmetric anomalous-dimension matrix is

\[
\boxed{
\eta_{\mathrm{heavy}}=\frac1{\pi^2}\left[
\left(\frac{x^2}{4}+\frac{s^2+q}{2}\right)I
+\frac{s}{2}\begin{pmatrix}d&z\\z&-d\end{pmatrix}
\right].}
\]

Its positivity follows either from the displayed eigenvalues or directly from \(H=YY^T\). A fixed-function computation that sets the anomalous dimension to zero solely because there is no cubic superpotential misses these quartic two-loop contributions.

## Invariant fixed-function equation

A direct nonlinear search can eliminate the internal circle before discretization. On the chart \(\Phi=re^{i\theta}\ne0\), define invariant heavy coordinates

\[
e^{-3i\theta/2}\Psi=u+iv,
\qquad e^{3i\theta/2}A=a+ib,
\qquad y=(u,v,a,b).
\]

The coordinate names in this section are local Cartesian heavy coordinates, not the polynomial invariants used above. The chart has the residual identification \(y\sim-y\), because increasing \(\theta\) by \(2\pi\) changes both heavy coordinates' signs. Write \(F(r,y)\) for the superpotential in this chart. Conjugation oddness becomes

\[
F(r,u,-v,a,-b)=-F(r,u,v,a,b).
\]

Define the orbit differential operator

\[
\mathscr L=\frac32\left(v\partial_u-u\partial_v
-b\partial_a+a\partial_b\right).
\]

The original canonical Cartesian Hessian, evaluated at \(\Phi=r>0\), is exactly

\[
\boxed{
H[F]=\begin{pmatrix}
F_{rr}&\mathscr L F_r/r-\mathscr LF/r^2&(\nabla_yF_r)^T\\
\mathscr L F_r/r-\mathscr LF/r^2&F_r/r+\mathscr L^2F/r^2&(\nabla_y\mathscr LF)^T/r\\
\nabla_yF_r&\nabla_y\mathscr LF/r&F_{yy}
\end{pmatrix}.}
\]

The terms involving \(1/r\) are coordinate terms, not optional interactions. They follow from \(\partial_{\operatorname{Im}\Phi}=\mathscr L/r\) at the gauge slice and the second Cartesian derivative of the radial coordinate. The script checks the formula against the full Cartesian Hessian of a polynomial winding invariant.

For the restricted approximation with a common constant anomalous dimension \(\eta\), the optimized-regulator LPA′ equation is

\[
\boxed{
0=-2F+\frac{1+\eta}{2}\big(rF_r+y\cdot\nabla_yF\big)
-\kappa_\eta\operatorname{tr}\left[H(F)(1+H(F)^2)^{-1}\right],
\quad \kappa_\eta=\frac{3-\eta}{24\pi^2}.}
\]

The single-field regulator coefficient follows from [Synatschke–Braun–Wipf, equation (33)](https://arxiv.org/html/1001.2399#S3.SS2); diagonalizing the constant Hessian yields the trace version with common \(\eta\). This is an explicit five-variable fixed PDE, but is not the full field-dependent-metric flow. The actual perturbative matrix above is generally not common across all fields. Replacing the threshold factor by a guessed noncommuting matrix is not justified by this derivation.

Regular Cartesian origin data impose useful boundary conditions. The coefficients of the three heavy-quadratic winding-three structures must behave as

\[
f_3(r)=r^3h(r^2)
\]

with regular \(h\). The neutral \(\operatorname{Im}(A\Psi)\) coefficient instead has \(f_0(r)=h_0(r^2)\). The outer nonpolynomial mass behaves as \(r^2\) and therefore needs a nontrivial interpolation.

Keeping only a quadratic function of the heavy fields does not close this PDE: its heavy-quadratic flow depends on fourth heavy derivatives of \(F\), hence on heavy quartic interactions and their radial dependence. Nor does the simplest constant-wavefunction origin projection close the problem. That projection depends on cubic vertices at the origin, which vanish in this symmetry class, while the explicit beta calculation shows two-loop anomalous dimensions are nonzero. A reliable interacting numerical search must use a richer metric projection or supply the appropriate perturbative metric data.

## Solvable linear winding obstruction

There is nevertheless an exact result for the linearized fixed PDE. For one winding structure,

\[
w=f(r)\operatorname{Im}(e^{3i\theta}\overline\Psi^2),
\]

linearization around zero superpotential gives

\[
0=(\eta-1)f+\frac{1+\eta}{2}rf'
-\kappa_\eta\left(f''+\frac{f'}r-\frac{9f}{r^2}\right).
\]

Here \(\eta\) is treated as a prescribed common constant to test whether such a scaling correction could repair the linear mode; it is not a self-consistent nonzero anomalous dimension of the Gaussian theory.

Set

\[
x_r=\frac{1+\eta}{4\kappa_\eta}r^2,
\qquad f=r^3Y(x_r),
\qquad \alpha=\frac{1+5\eta}{2(1+\eta)}.
\]

The equation reduces exactly to Kummer's equation,

\[
x_rY''+(4-x_r)Y'-\alpha Y=0.
\]

For \(0\le\eta<3\), one has \(\kappa_\eta>0\) and \(\alpha>0\). Its regular solution is \(r^3{}_1F_1(\alpha;4;x_r)\), which grows exponentially at large \(r\). Its power-growing solution is \(r^3U(\alpha,4,x_r)\), which diverges as \(r^{-3}\) at the origin. The nonzero coefficient of that singular term cannot be canceled by the regular solution. Hence there is no nonzero, origin-regular, polynomial-growth linearized fixed mode in this sector.

At \(\eta=0\), the power-growing solution has exactly the desired \(r^2\) outer behavior, but is singular at the origin. Conversely the regular solution behaves exponentially, approximately \(r^{-4}e^{r^2/(4\kappa_0)}\). The allowed Gaussian eigenoperators instead have beta eigenvalues

\[
\vartheta_n=\frac12+n,\qquad n=0,1,2,\ldots,
\]

corresponding to the regular degree-\(5+2n\) winding polynomials and their normal-ordering completions. They are all irrelevant. This makes the regular-core obstruction quantitative; it does not exclude a nonlinear fixed-function core, where the linearized differential equation no longer applies.

## Decoupled interacting core

### The heavy self-interaction as a density difference

The repair's self-interaction has a useful exact real-field reformulation. Write \(A=a+ib\), \(\Psi=u+iv\), and make the orthogonal change of variables

\[
X=\frac1{\sqrt2}(a+v,b+u),\qquad
Y=\frac1{\sqrt2}(a-v,b-u).
\]

Then

\[
\operatorname{Im}(A\Psi)=\frac{|X|^2-|Y|^2}{2},\qquad
|A|^2+|\Psi|^2=|X|^2+|Y|^2,
\]

and therefore

\[
W_{\rm self}=\frac\lambda2\bigl[(|X|^2)^2-(|Y|^2)^2\bigr].
\]

On this ray the heavy action is a product of two real-vector quartic models with opposite couplings. A vector enlargement replaces the two real components in each block by \(2N\) components and scales \(W_{\rm self}=\lambda[(X^2)^2-(Y^2)^2]/(2N)\). With the complex-density convention \(J=X^2/2\), the couplings of [Aharony–Sharon](https://arxiv.org/html/1905.07146#S3.SS2.SSS2) are \(\widetilde\omega_\pm=\pm2\lambda\). Their strong leading-\(1/N\) roots \(\widetilde\omega=\pm\sqrt{48}\) consequently give possible interacting heavy-sector limits; this does not contradict the absence of a fixed point arbitrarily near the Gaussian origin. The \(N=1\) six-real-field model is not established by that large-\(N\) root.

The neutral interaction \(|\Phi|^2\operatorname{Im}(A\Psi)\) becomes a mixed density coupling \(|\Phi|^2(X^2-Y^2)/2\), connecting this representation to [the density-sector fixed-point route](density-fixed-point.md). The winding interaction does not become a density coupling under this rotation. Its relevance must be analyzed separately, as follows.

### Exact bound on a regular winding perturbation

Replacing the heavy Gaussian theory by an interacting fixed point also has an exact limitation if \(\Phi\) remains a decoupled free multiplet. A regular winding-three superpotential perturbation then contains

\[
\Phi^3\mathcal O_{-6},
\]

where \(\mathcal O_{-6}\) is a heavy-sector scalar operator carrying the opposite diagonal circle charge. Tensor-product dimensions add, and scalar unitarity in three dimensions implies

\[
\Delta(\Phi^3\mathcal O_{-6})
=\frac32+\Delta(\mathcal O_{-6})\ge2.
\]

The supersymmetric top component therefore has dimension at least three. Equality requires \(\Delta(\mathcal O_{-6})=1/2\), namely a free charged scalar multiplet. If the relevant charged sector contains no such free scalar, this deformation is strictly irrelevant even when the heavy fixed point is strongly coupled. Descendants and spinning alternatives do not lower the bound.

This statement addresses infinitesimal regular deformations of a decoupled product. It does not exclude an isolated fully coupled fixed point, a change of local operator coordinates, or a singular limit. It shows why merely finding a heavy-sector quartic fixed point does not automatically turn the winding mass into a relevant route away from the product theory.

## Remaining requirement

The current evidence rules out the simple weak route in a stronger way than dimensional counting alone: the entire allowed regular quartic sector has positive leading radial beta flow, its anomalous dimensions have been computed, and the linearized winding interpolation fails the two endpoint conditions. A decoupled interacting heavy sector does not fix the latter through a relevant scalar perturbation unless a new free charged field appears.

A remaining candidate must therefore involve a genuinely nonlinear, potentially strongly coupled fixed functional, or a different completion with additional structure. The explicit five-variable PDE and boundary conditions provide a starting point, but a converged field-dependent kinetic calculation and the preservation of the required large-field metric, branch dominance, and inverse-charge sign are still missing. No universal CFT obstruction or admissible counterexample follows from this pass.
