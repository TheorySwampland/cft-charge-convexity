# An adverse matrix threshold with bounded heavy charges

Status: a positive complete one-loop matrix threshold has been derived in a conditional superconformal sigma-model setting. The example has globally regular polynomial mass entries, a bounded heavy flavor connection, and a globally minimizing classical helix. The bosonic mixing, fermionic connection, sphere curvature and ordinary vacuum subtraction are all included. The two-derivative threshold is explicit and cannot be omitted. A quantum fixed-point completion is not supplied, and the gauge-invariant weight-one coordinates of the singlet version obstruct interpreting it as an interacting unitary SCFT.

## Exact threshold

Take two canonical heavy chiral multiplets with

\[
W=gz_1H_1H_2+\frac g2z_2H_2^2,
\qquad
\mathcal M(z)=g\begin{pmatrix}0&z_1\\z_1&z_2\end{pmatrix}.
\tag{1}
\]

The compact flavor charges are

\[
q(z_1,z_2,H_1,H_2)=(1,0,-1,0).
\]

At a homogeneous light orbit with $|z_1|=|z_2|$ and $z_1\propto e^{i\nu t}$, $z_2$ constant, the rotating-frame data are

\[
\mathcal M_0=m\begin{pmatrix}0&1\\1&1\end{pmatrix},
\qquad B=\nu\begin{pmatrix}-1&0\\0&0\end{pmatrix},
\qquad
\mathcal M(t)=e^{-iBt}\mathcal M_0e^{-iBt}.
\]

The supported mass-entry frequencies are $\nu$ and zero. Nevertheless $[B,\mathcal M_0^\dagger\mathcal M_0]\ne0$. Both singular values grow with $m$, so the heavy gap is parametrically large at large cone radius.

Let

\[
\zeta=\frac{3+\sqrt5}{2}.
\]

The full finite one-loop grand energy after the two-derivative subtraction is $A\nu^2+D\nu^4$, where

\[
A=\frac1{10}-\frac{\sqrt5}{100}\log\zeta,
\qquad
D=-\frac{73}{1200}+\frac{19\sqrt5}{1000}\log\zeta.
\tag{2}
\]

Here $A$ includes the sphere-curvature contribution and $D$ includes the complete scalar and fermion fourth-order connection terms. Subtracting the ordinary two-chiral vacuum energy gives

\[
C(\nu)=A\nu^2+D\nu^4-\frac5{96}.
\tag{3}
\]

The rotating operators and exact momentum integration are derived in the [matrix operator note](kahler-matrix-loop-operator.md) and the [bounded-charge analytic calculation](kahler-matrix-loop-bounded.md). An independent Sylvester expansion of the frequency traces gives, at $\nu=1$,

\[
A=0.0784795529517997\ldots,
\quad D=-0.0199444839417531\ldots,
\quad C(1)=0.0064517356767135\ldots.
\]

This result is not an isolated Paneitz term or a fermion-only sign. The mass-dependent bosonic gyroscopic operator is essential.

## Globally minimizing classical background

The [bounded-charge geometry note](kahler-matrix-loop-bounded-geometry.md) constructs a smooth Kähler cone with globally defined weight-one coordinates $z_1,z_2$. In its Sasakian description, $a\in[-1/2,1/2]$ and

\[
\begin{aligned}
h(a)&=H+a^4\left(1-\frac83a^2\right)(-\epsilon+48a),\\
H&=\frac12+\frac\epsilon{48},\qquad \epsilon>24,\\
F(a)&=h(a)-(a+1/2)^2.
\end{aligned}
\]

The circle rotating $z_1$ alone has norm squared $h(a)$ on the unit link. The endpoint conditions give a smooth compact link, and $h$ has a unique quartically flat global maximum $H>1$ at $a=0$. The projected transverse scalar matrices saturate the four-dimensional zero-logarithm condition there. The chiral coordinate normalization can be chosen so that $|z_1|=|z_2|$ at this orbit.

For this saturation statement, let $E$ be the homothety and $\mathcal A=\nabla k$ at the maximum. The cone and Killing identities give $\mathcal A E=k$ and $\mathcal A k=-HE$, while holomorphicity gives $[\mathcal A,J]=0$. Because the orbit is not Reeb-collinear in real dimension four, $E,k,JE,Jk$ span the tangent space, so $\mathcal A^2=-HI$. The vanishing shape Hessian gives projected mass matrix zero, and $\nu^2H=1$ makes the canonical transverse gyroscopic square $-I$. This proves the zero scalar logarithm condition for the new geometry. The previous moduli-fermion result then applies within its stated two-derivative EFT scope.

The full two-derivative Kähler potential is

\[
K_{\rm total}=K_{\rm cone}+|H_1|^2+|H_2|^2.
\]

If $\rho$ is the light cone radius, the total homothetic norm is $R_{\rm tot}^2=\rho^2+2|H_1|^2+2|H_2|^2$. The full flavor norm obeys

\[
|k_{\rm total}|^2
=\rho^2h(a)+2|H_1|^2
\le H R_{\rm tot}^2.
\tag{4}
\]

The F-term potential is nonnegative. The charge Cauchy inequality, the conformal potential and the arithmetic-geometric mean inequality therefore imply the classical bound

\[
E\ge\frac{|Q|}{\sqrt H}.
\]

The homogeneous balanced light helix with $H_1=H_2=0$ attains it. Thus the additional heavy-field branches and off-moduli configurations cannot undercut this helix in the stated classical model. Its phase frequency is $\nu=1/\sqrt H<1$; both heavy chemical eigenvalues are also bounded by one.

Choose $\epsilon=25$. Then $H=49/48$, $\nu^2=48/49$, and the exact finite threshold is

\[
\boxed{
C\left(\sqrt{\frac{48}{49}}\right)
=-\frac{72029}{5762400}
+\frac{2532\sqrt5}{300125}\log\zeta
=0.0056558659756355667\ldots>0.
}
\tag{5}
\]

For a rational certificate, $\sqrt5\log\zeta=2\sqrt5\operatorname{arctanh}(1/\sqrt5)>2$ gives

\[
C\left(\sqrt{\frac{48}{49}}\right)
>\frac{125999}{28812000}>0.
\]

Consequently a universal nonpositive matrix-threshold inequality does not follow from regular weight-one mass entries, compact-link frequency bounds, bounded heavy charges, and classical global phase dominance alone.

## Matched two-derivative action

The same heavy determinant induces the complete matrix Kähler threshold

\[
K_1=-\frac1{32\pi^2}
\operatorname{Tr}\left[
S\left(\log\frac S{\mu_{\rm RG}^2}-1\right)\right]
+K_{\rm fin},
\qquad S=\mathcal M^\dagger\mathcal M.
\tag{6}
\]

The source and renormalization convention are the same as in the [scalar-pair metric calculation](kahler-loop-metric.md#pair-threshold). Equation (6) retains the matrix spectrum; replacing it by independent entrywise scalar thresholds would miss its mixed derivatives.

For $X=gz_1$, $Y=gz_2$, $x=|X|^2$ and $y=|Y|^2$, the two eigenvalues of $S$ are

\[
s_\pm=x+\frac y2\pm\frac12\sqrt{y(4x+y)}.
\]

Thus (6), followed by $\delta g_{a\bar b}=\partial_a\partial_{\bar b}K_1$, specifies every component of the induced metric. At the balanced point $x=y=m^2$, writing $L=\log(m^2/\mu_{\rm RG}^2)$ and temporarily setting finite counterterms to zero,

\[
\begin{aligned}
K_1&=-\frac{m^2}{32\pi^2}
\left[3(L-1)+\sqrt5\log\zeta\right],\\
\delta g_{X\bar X}
&=-\frac1{32\pi^2}
\left[2L+\frac85+\frac6{5\sqrt5}\log\zeta\right].
\end{aligned}
\tag{7}
\]

Since $Y$ is constant on this flavor orbit, the kinetic correction there is $\nu^2m^2\delta g_{X\bar X}$. In the homogeneous renormalization-spurion D-density curvature convention, the two-derivative grand energy is accordingly

\[
\begin{aligned}
\Omega_2^{(1)}
=\frac{m^2}{16}\Bigg[
&(2\nu^2-3)L+3+\frac85\nu^2\\
&+\left(\frac{6\nu^2}{5\sqrt5}-\sqrt5\right)\log\zeta
\Bigg]+\Omega_{2,\rm fin}.
\end{aligned}
\tag{8}
\]

Other finite curvature-improvement prescriptions must be matched consistently; they do not alter (5) after the same ordinary vacuum subtraction. The invariant logarithmic metric threshold and its order in the charge expansion cannot be removed by changing this convention.

Under cone rescaling, the logarithm in (6) gives

\[
K_1(\lambda z)
=\lambda^2K_1(z)
-\frac{\lambda^2\log\lambda}{16\pi^2}
\operatorname{Tr}S(z).
\tag{9}
\]

This is a genuine order-$\rho^2\log\rho$ change of the two-derivative metric. It is parametrically earlier than (5). A physical fixed-charge calculation must use the matched two-derivative action and reoptimize the saddle. In particular, the bare quartically flat maximum can be displaced by (6). At formal first order in the loop expansion, (5) is the finite threshold evaluated on the leading saddle; it does not establish that the exact large-charge minimum retains this geometry or a zero logarithmic term at every order.

One may specify the displayed cone as renormalized two-derivative data at a matching scale, but that is conditional matching data. An actual SCFT must supply the remaining sectors and anomalous dimensions that make its full cone and its spectrum consistent. The isolated matrix loop is not permission to discard (6)–(9).

## What this does and does not exclude

The earlier polynomial chain with heavier flavor charge $(-3,+1)$ has a positive complete threshold too, but its literal cubic model has a cheaper heavy-field axis. More generally, in a finite collection of gauge-singlet fields with invariant cubic superpotential, an axis of maximal absolute nonzero flavor charge is F-flat: an F-term on that axis would require a field with twice the opposite charge. A finite sequence of cubic flipping fields merely moves this issue to another maximal-charge axis. This team observation explains that failed realization. The bounded-charge example above instead proves the norm inequality (4), so that particular objection does not apply.

There remains a separate exact-CFT obstruction: the globally defined gauge-invariant coordinates $z_1,z_2$ have weight one. If they were scalar chiral primaries of a unitary four-dimensional SCFT, they would be free. The curved light-cone metric and genuine cubic interactions cannot then be interpreted as their interacting SCFT dynamics. A nontrivial gauge bundle or gauge-covariant mass matrix can evade this immediate operator argument, but requires a complete gauge-theory realization.

The bounded geometry note also describes a formal finite quotient that turns the mass entries and heavy fields into sections of an orbifold bundle. That geometric quotient alone does not prove an anomaly-free gauging or a unitary UV completion; it is not used to claim a CFT counterexample here.

The result is therefore an explicit failure of the proposed matrix sign inference at the level of complete, curved, one-loop matching data, with classical global phase dominance included. The original weak-superadditivity problem remains open: UV existence, the full renormalized cone and the total asymptotic finite coefficient are still required.

## Reproduction

`uv run work/kahler-matrix-loop-matching.py` checks the metric derivative (7), the finite value (5), and its rational positivity certificate. The operator note records the independent analytic determinant calculation; `kahler-matrix-loop-scan.py` and `kahler-matrix-loop-bounded.py` contain the exploratory Sylvester integrations.
