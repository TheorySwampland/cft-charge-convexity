# Bounded heavy flavor charge and the full classical minimum

Status: the proposed cone has a positive metric, smooth compact link, and a unique quartically flat maximum of the normalized flavor inertia. After adding both heavy chirals and their full nonnegative supersymmetric potential, the homogeneous light helix still attains the global bosonic classical fixed-charge minimum. This is a conditional EFT construction. No loop coefficient, quantum charge-sector minimum, or UV SCFT existence is established here.

## Positive cone metric

Take the Kähler-cone ansatz

\[
ds^2=d\rho^2+\rho^2g_L,
\qquad
g_L=(d\psi+a\,d\phi)^2+\frac{da^2}{4F(a)}+F(a)d\phi^2,
\]

with $-1/2\le a\le1/2$ and periodic angles

\[
\psi=\frac12(\theta_1+\theta_2),\qquad
\phi=\theta_1-\theta_2,\qquad \theta_i\sim\theta_i+2\pi.
\]

Write

\[
u(a)=a^4\left(1-\frac83a^2\right),\qquad
H=\frac12+\frac{\varepsilon}{48},\qquad \varepsilon>24,
\]

\[
h(a)=H+u(a)(-\varepsilon+48a),
\qquad
F(a)=h(a)-(a+1/2)^2.
\tag{1}
\]

The useful exact factorization is

\[
\boxed{F(a)=\left(\frac14-a^2\right)
\left[1+(1-4a^2)(1+8a^2)
\left(\frac{\varepsilon}{12}-4a\right)\right].}
\tag{2}
\]

For the entire closed interval, $1-4a^2\ge0$, $1+8a^2>0$, and $\varepsilon/12-4a>0$. The bracket is therefore at least one. It follows that $F>0$ in the open interval. At the endpoints,

\[
F(\pm1/2)=0,\qquad F'(\pm1/2)=\mp1.
\tag{3}
\]

These are the smooth primitive-circle endpoint conditions with the stated torus lattice. The link is smooth with $S^3$ topology. The Kähler form is $\omega=\tfrac12d[\rho^2(d\psi+a\,d\phi)]$, and $\mathcal K=\rho^2/2$. A single symbolic calculation with `uv run --with sympy python` verified the polynomial identity (2) and endpoint values (3); positivity follows directly from the displayed factors.

The holomorphic coordinates of [the preceding construction](kahler-matrix-loop-geometry.md) apply to this positive $F$:

\[
z_1=\rho\exp\left[\int_0^a\frac{1-2v}{4F(v)}\,dv\right]e^{i\theta_1},
\qquad
z_2=\rho\exp\left[-\int_0^a\frac{1+2v}{4F(v)}\,dv\right]e^{i\theta_2}.
\tag{4}
\]

They extend holomorphically over their respective axes, have Euler weight one, and identify the complex cone with $\mathbb C^2$. Their normalization gives $|z_1|=|z_2|=\rho$ at $a=0$. This equality is a coordinate normalization; the present $F$ is not even in $a$, and no exchange symmetry is assumed.

## Unique flavor maximum

Assign light charges $q(z_1)=1$, $q(z_2)=0$. The flavor Killing vector is

\[
k=\partial_{\theta_1}=\frac12\partial_\psi+\partial_\phi,
\qquad
\frac{|k|^2}{\rho^2}=(a+1/2)^2+F(a)=h(a).
\]

For $a\ne0$, $u(a)>0$ throughout the interval, while $-\varepsilon+48a<0$. Therefore

\[
h(a)<H\quad(a\ne0),\qquad h(0)=H>1.
\tag{5}
\]

The maximum is quartically flat:

\[
h'(0)=h''(0)=h'''(0)=0,\qquad h^{(4)}(0)=-24\varepsilon<0.
\]

For clarity, the corresponding cone data obey $F'(0)=-1$ and $F''(0)=-2$. The saturation fluctuation calculation is not repeated here. The flavor direction is not Reeb-collinear at $a=0$, since its horizontal component is nonzero and $F(0)=H-1/4>0$.

At the endpoints, $h(-1/2)=0$ and $h(1/2)=1$. The balanced light helix has

\[
\mu=\frac1{\sqrt H}<1,
\qquad z_1(t)=\rho e^{i\mu t},\qquad z_2(t)=\rho.
\tag{6}
\]

The limit $\varepsilon\downarrow24$ gives $\mu\uparrow1$. Conversely, any $\mu<1$ is realized by $\varepsilon=48\mu^{-2}-24>24$.

## Flavor-invariant heavy sector

Add canonical heavy chirals with $q(H_1)=-1$, $q(H_2)=0$ and

\[
K_{\rm total}=K_{\rm cone}+|H_1|^2+|H_2|^2,
\qquad
W=gz_1H_1H_2+\frac g2z_2H_2^2.
\tag{7}
\]

Both superpotential terms are flavor neutral. On the balanced helix the mass matrix is

\[
M(t)=e^{-iBt}M_0e^{-iBt},\qquad
B=\operatorname{diag}(-\mu,0),\qquad
M_0=g\rho\begin{pmatrix}0&1\\1&1\end{pmatrix}.
\tag{8}
\]

Thus the exact geometry realizes the bounded chemical-charge family approaching $B=\operatorname{diag}(-1,0)$ from $\mu<1$. Its Takagi masses are $|g|\rho(\sqrt5\pm1)/2$, nonzero all along the helix and large at large $\rho$. The frequency-zero diagonal entry and frequency-$\mu$ off-diagonal entry make the rotating mass matrix genuinely noncommuting with $B$.

The extra flat branch is explicit. Positivity of the Kähler metric makes vanishing of the supersymmetric potential equivalent to $W_i=0$. Since $W_{z_2}=gH_2^2/2$, one first obtains $H_2=0$, and then $W_{H_2}=gz_1H_1=0$. Hence the classical moduli space is the union

\[
\{H_1=H_2=0\}
\quad\cup\quad
\{z_1=H_2=0\},
\]

with coordinates $(z_1,z_2)$ and $(z_2,H_1)$ respectively. The charged heavy direction on the second branch has classical slope one, larger than (6). The following bound controls even configurations away from either flat branch.

## Global classical bound

Use the real metric convention $ds^2=2K_{I\bar J}d\phi^I d\bar\phi^{\bar J}$. The product cone has total real radius

\[
\mathcal R^2=\rho^2+2|H_1|^2+2|H_2|^2.
\]

On its entire regular field space, not only on the moduli space,

\[
|k_{\rm total}|^2=\rho^2h(a)+2|H_1|^2
\le H\mathcal R^2.
\tag{9}
\]

Here $H>1$ and (5) were the only ingredients. Equality in (9) requires the balanced light shape and $H_1=H_2=0$ for a nonzero-radius configuration.

For an arbitrary bosonic configuration on the unit $S^3$, including spatial dependence, define

\[
T=\int_{S^3}|\dot\phi|^2,
\qquad S=\int_{S^3}\mathcal R^2.
\]

The conformal potential is $\mathcal R^2/2$, the spatial-gradient energy is nonnegative, and the supersymmetric potential is nonnegative. Consequently,

\[
E\ge\frac12(T+S)\ge\sqrt{TS}.
\]

The flavor charge obeys Cauchy–Schwarz and (9):

\[
|Q|^2=\left|\int_{S^3}\langle k_{\rm total},\dot\phi\rangle\right|^2
\le\left(\int_{S^3}|k_{\rm total}|^2\right)T
\le HST.
\]

Therefore

\[
\boxed{E\ge\frac{|Q|}{\sqrt H}.}
\tag{10}
\]

The spatially homogeneous solution (6), with $H_1=H_2=0$, saturates every inequality: the supersymmetric potential and gradients vanish, $T=S$, and $\dot\phi=\mu k$. Choosing $\rho^2=Q/(\sqrt H\operatorname{Vol}(S^3))$ realizes any positive classical charge. Thus (10) is the full bosonic classical fixed-charge minimum, not only a variational result within the light moduli branch. No extra heavy-field branch or off-moduli configuration can improve its leading slope in this two-derivative theory.

## Optional orbifold bundle geometry

At the level of classical geometry, consider the common $\mathbb Z_3$ quotient acting by

\[
(z_1,z_2,H_1,H_2)\mapsto
\zeta(z_1,z_2,H_1,H_2),\qquad \zeta^3=1.
\]

The cone metric, canonical heavy metric, and cubic superpotential (7) are invariant. The light branch becomes $\mathbb C^2/\mathbb Z_3$, whose compact link is $S^3/\mathbb Z_3$. The heavy fields are sections of the associated character-one bundle; the mass matrix transforms as the corresponding symmetric bilinear mass section, so the classical superpotential remains globally defined. Along the regular light branch this gives a nontrivial flat normal bundle rather than globally invariant scalar mass entries.

The flavor circle commutes with the quotient and remains faithful: the invariant holomorphic function $z_1z_2^2$ has flavor charge one. There are no invariant weight-one coordinate functions. The classical inequality (10) descends to the quotient unchanged. Since the ordinary cylinder $\mathbb R\times S^3$ is simply connected, the local fluctuation problem near this orbit is unchanged. A consistent quantum discrete projection is a separate issue and is not supplied here.

This optional construction is only an orbifold bundle geometry, not an established quantum finite gauging. The four chiral Weyl fermions all carry the same nontrivial $\mathbb Z_3$ character; discrete gauge and mixed gravitational anomaly cancellation must be checked and, if necessary, supplied by additional data. No anomaly-free spectator completion is given here. The quotient removes the immediate geometric availability of invariant weight-one coordinates, but it does not prove that unitarity or UV-completion obstructions disappear. In particular, hiding the coordinates in a finite quotient does not establish an interacting SCFT before or after the quotient.

## Remaining boundary

Without the quotient, interpreting the weight-one coordinates as genuine local gauge-invariant chiral primaries runs directly into the free-multiplet obstruction. In either version, finite two-derivative loop thresholds can change the metric and the maximizing shape, and must be incorporated in complete fixed-point matching before any quantum asymptotic spectrum is asserted. The positive-metric construction and global bound (10) settle the classical geometry and cheap-branch issue; they do not settle those quantum or CFT questions.
