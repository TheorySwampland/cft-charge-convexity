# Global mass matrix on a cone with a quartically flat flavor maximum

Status: this note constructs a smooth compact-link Kähler cone, globally regular weight-one holomorphic mass entries, and a genuinely noncommuting heavy mass matrix on the unique flavor-inertia maximum. It is a conditional superconformal EFT geometry. Its globally defined weight-one coordinates exclude an interacting unitary SCFT realization with these coordinates as local gauge-invariant chiral operators. No loop determinant or finite-constant sign is independently computed here.

## Cone deformation

Use the same Sasaki ansatz as [the saturation construction](kahler-saturation.md), but fix the endpoint at $A=1/2$ and add a sixth-order term:

\[
ds^2=d\rho^2+\rho^2g_L,
\qquad
g_L=(d\psi+a\,d\phi)^2+\frac{da^2}{4F(a)}+F(a)d\phi^2,
\]

\[
-\frac12\le a\le\frac12,
\qquad
F(a)=H-a^2-\varepsilon a^4+\frac{8\varepsilon}{3}a^6,
\qquad
H=\frac14+\frac{\varepsilon}{48},
\qquad \varepsilon>0.
\tag{1}
\]

Take globally periodic angular coordinates $\theta_1,\theta_2\sim\theta_1,\theta_2+2\pi$, with

\[
\psi=\frac12(\theta_1+\theta_2),\qquad
\phi=\theta_1-\theta_2.
\]

The factorization

\[
F(a)=\left(\frac14-a^2\right)
\left[1+\varepsilon\left(\frac1{12}+\frac{a^2}{3}-\frac{8a^4}{3}\right)\right]
\tag{2}
\]

proves positivity in the open interval. The polynomial in the second parentheses is nonnegative for $0\le a^2\le1/4$, vanishing only at the outer endpoint. Moreover,

\[
F(\pm1/2)=0,\qquad F'(\pm1/2)=\mp1.
\]

These are the primitive smooth polar-circle endpoint conditions with the stated angular lattice. The $\theta_1$ circle collapses at $a=-1/2$ and the $\theta_2$ circle at $a=1/2$. The link is smooth and has the standard $S^3$ topology. The Kähler form and potential are

\[
\omega=\frac12d\!\left[\rho^2(d\psi+a\,d\phi)\right],
\qquad \mathcal K=\frac{\rho^2}{2}.
\]

## Global holomorphic coordinate

The toric holomorphic coordinates can be normalized as

\[
z_1=\rho\exp\left[\int_0^a\frac{1-2u}{4F(u)}\,du\right]e^{i\theta_1},
\qquad
z_2=\rho\exp\left[-\int_0^a\frac{1+2u}{4F(u)}\,du\right]e^{i\theta_2}.
\tag{3}
\]

The smooth endpoint behavior gives $z_1\sim\sqrt{a+1/2}$ at its axis and $z_2\sim\sqrt{1/2-a}$ at its axis. The opposite coordinate remains finite and nonzero there. Thus the complex cone is $\mathbb C^2$, and the two coordinates are globally regular holomorphic functions. Each has Euler and Reeb weight one, since radial scaling changes only the overall $\rho$ in (3). The cone metric need not extend smoothly through its apex.

Because $F$ is even, the exchange symmetry $a\mapsto-a$, $z_1\leftrightarrow z_2$ is explicit. At the balanced orbit,

\[
a=0:\qquad |z_1|=|z_2|=\rho.
\tag{4}
\]

The common normalization in (4) is convenient for matching equal mass entries; it has no effect on the coordinate weights.

## Minimizing helix

Normalize the physical compact flavor action by integer charges

\[
q(z_1)=2,\qquad q(z_2)=-2,
\qquad k=2\partial_{\theta_1}-2\partial_{\theta_2}=4\partial_\phi.
\]

Its normalized inertia is

\[
\frac{|k|^2}{\rho^2}
=16\big(a^2+F(a)\big)
=16\left[H-\varepsilon a^4\left(1-\frac83a^2\right)\right].
\tag{5}
\]

Since $1-8a^2/3\ge1/3$ throughout the interval, equation (5) has its unique global maximum at $a=0$. The maximum is quartically flat. The Reeb vector is $\xi=\partial_\psi$, and $g_L(k,\xi)=4a$ vanishes at this orbit. Hence the maximizing flavor direction is not Reeb-collinear.

For a unit ordinary cylinder, the classical fixed-charge chemical potential and light phase frequency are

\[
\mu=\frac1{4\sqrt H},\qquad
\nu=2\mu=\frac1{2\sqrt H}
=\frac1{\sqrt{1+\varepsilon/12}}<1.
\tag{6}
\]

The helix is therefore

\[
z_1(t)=\rho e^{i\nu t},\qquad
z_2(t)=\rho e^{-i\nu t}.
\]

The derivative $F''(0)=-2$ is unchanged from the saturation jet used in the preceding construction. This note supplies that geometric input; it does not repeat the scalar or fermionic fluctuation calculation. As $\varepsilon\downarrow0$, the cone approaches the round flat cone, while $\nu\uparrow1$. Every fixed $\varepsilon>0$ retains the unique quartically flat maximum.

## Noncommuting mass matrix

Take canonical heavy chiral multiplets with integer flavor charges

\[
q(H_1)=-3,\qquad q(H_2)=1,
\]

and the symmetric holomorphic weight-one mass matrix

\[
M(z)=
\begin{pmatrix}
0&g z_1\\
g z_1&h z_2
\end{pmatrix}.
\tag{7}
\]

The superpotential $W=\tfrac12H^TM(z)H=gz_1H_1H_2+\tfrac h2z_2H_2^2$ is flavor neutral. All entries in (7) are globally regular, including both axes. On the minimizing helix,

\[
M(t)=e^{-iBt}M_0e^{-iBt},
\qquad
B=\begin{pmatrix}-3\nu/2&0\\0&\nu/2\end{pmatrix},
\qquad
M_0=\rho\begin{pmatrix}0&g\\g&h\end{pmatrix}.
\tag{8}
\]

After constant field rephasings, choose $g,h>0$ and write $m=g\rho$, $r=h/g$. Then

\[
M_0=m\begin{pmatrix}0&1\\1&r\end{pmatrix},
\qquad
[B,M_0^\dagger M_0]
=2\nu m^2r\begin{pmatrix}0&-1\\1&0\end{pmatrix}\ne0.
\tag{9}
\]

The Takagi singular values are

\[
m_\pm=\frac m2\left(\sqrt{r^2+4}\pm r\right)>0.
\]

In particular, $g=h$ realizes $r=1$ directly because of (4), with singular values $m(\sqrt5\pm1)/2$. The entire orbit is uniformly heavy as $\rho\to\infty$ for fixed nonzero couplings. The nonzero entry frequencies are exactly $\pm\nu$, strictly within the global weight-one bound when $\varepsilon>0$.

Thus global holomorphic regularity, compact flavor charges, an isolated maximizing shape, and nonsingular heavy masses along that orbit do not force $B$ to commute with $M_0^\dagger M_0$. A loop result continuous at $(\nu,r)=(1,1)$ can be tested at $\nu<1$ arbitrarily close to one using this same global family; its value and sign must come from the separate determinant calculation.

## Scope of global holomorphic bounds

For a homogeneous holomorphic function of weight $w$ and flavor charge $q$, maximize $|f|/\rho^w$ on the compact link. At a nonzero maximum, the gradient of $\log|f|$ is radial. Holomorphicity then gives

\[
q=w\,\frac{g(k,\xi)}{\rho^2}
\quad\text{at that point},
\qquad
|\mu q|\le w.
\]

Equality requires both maximal flavor inertia and Reeb collinearity. If every maximum is non-Reeb, as in (5), the inequality is strict for every nonzero globally regular charge eigenfunction. The matrix (7) respects this stronger strict inequality.

A $k\times k$ minor has weight $k$ and charge determined by the sum of its selected heavy charges. Its resulting frequency bound adds no restriction to the nonzero-entry bounds: a nonzero minor has at least one nonzero permutation product, and the minor's common frequency is the sum of the $k$ frequencies in that product. The triangle inequality proves the minor bound immediately.

Global regularity also must not be confused with global uniform heaviness. A positive-weight holomorphic function cannot be nowhere zero on the punctured cone when the complex dimension is at least two and the link is compact. Otherwise $\log|f|=w\log\rho+u$ would be harmonic, giving

\[
\Delta_Lu=-w(2\dim_{\mathbb C}C-2),
\]

whose integral over the compact link is impossible. Applied to $\det M$, this requires a massless locus somewhere. In (7), $\det M=-g^2z_1^2$, so that locus is explicit and does not intersect the balanced orbit. Integrating out the heavy block is a local operation near that orbit.

## CFT boundary

The cone and mass matrix above are legitimate classical supersymmetric EFT data, not a complete unitary SCFT. If the global coordinates $z_1,z_2$ are interpreted as local gauge-invariant chiral primaries of dimension one, they are free fields. Their nonzero superpotential couplings in (7) are then incompatible with an interacting fixed point. The corresponding one-loop two-derivative threshold also changes the cone metric; it cannot be discarded while retaining a selected finite four-derivative term. These issues are detailed in [the loop-metric note](kahler-loop-metric.md).

A genuine gauge-theory realization would need an appropriate mass section or local gauge coordinate, a complete fixed-point spectrum, and full metric and anomaly matching. This construction establishes the absence of the proposed purely geometric commutation obstruction. It does not establish the asymptotic charge energy of any actual CFT.
