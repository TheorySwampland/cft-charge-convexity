# Finite-rank rational beta deformation and the flavor orbit

Status: a new one-loop calculation gives a shape-dependent two-derivative metric in the actual weakly coupled $SU(3)$ SCFT at real $\beta=1/3$. The balanced clock/shift flavor orbit does not have the scalar-log saturation required by the proposed construction. This does not classify the larger six-complex-dimensional Higgs branch or its global flavor maximum, and it does not determine the complete finite large-charge constant. No counterexample to weak charge superadditivity follows.

The calculation and scope distinction below concern fixed finite rank. The primary literature's enhanced supersymmetry and exact classical effective action in a deconstruction large-rank limit do not justify a flat finite-rank metric. The source analysis and the additional $SU(n)$ moduli are recorded in [the literature note](beta-moduli-literature.md).

## Model

Use canonical chiral kinetic terms $\sum_i\operatorname{Tr}\Phi_i^\dagger\Phi_i$ and

\[
W=h\operatorname{Tr}(qXYZ-q^{-1}XZY),
\qquad q=e^{-i\pi/n},\qquad \omega=q^{-2}=e^{2\pi i/n}.
\]

Changing the sign of beta exchanges equivalent conventions. Let $UV=\omega VU$, $U^n=V^n=1$, and choose

\[
X=aU,\qquad Y=bV,\qquad Z=c(UV)^{-1}.
\tag{1}
\]

For $n\ge3$, these matrices are traceless and the configuration is F-flat and D-flat. The gauge group $SU(n)$ is completely Higgsed if $a,b\ne0$. The three coordinates in (1) are gauge covariant and have dilation weight one. Gauge-invariant operators such as $\operatorname{Tr}X^n$ have dimension $n$, so there is no gauge-invariant dimension-one free-field obstruction.

The fixed-finite-rank one-loop conformality condition is

\[
g^2=|h|^2 f_n+O(g^4),
\qquad f_n=1-\frac{4\sin^2(\pi/n)}{n^2}.
\tag{2}
\]

The correction denoted $O(g^4)$ is irrelevant to the one-loop result; the formula is not an all-orders relation. The planar real-beta condition $|h|=g$ is insufficient here. [Tyler, equation (3.5)](https://arxiv.org/pdf/0805.3574)

The crucial $SU(n)$ equations are projected equations,

\[
qXY-q^{-1}YX\in\mathbb C1,
\]

and cyclically, rather than unprojected zero q-commutators. Consequently, (1) is a sublocus of a larger branch. There are six physical massless chiral fields in the full quadratic system, not three. A regular six-parameter F-flat chart near $a,b\ne0,c=0$ is given in [the literature note](beta-moduli-literature.md). Complete breaking of the complexified gauge stabilizer lets these nearby stable F-flat configurations be represented by D-flat fields.

## Complete quadratic mass system

Set

\[
A=|a|^2,\quad B=|b|^2,\quad C=|c|^2,\quad s_n=4\sin^2(\pi/n),
\]

and define the lattice eigenvalues

\[
\lambda_{pq}=4\left[A\sin^2\frac{\pi p}{n}
+B\sin^2\frac{\pi q}{n}
+C\sin^2\frac{\pi(p+q)}{n}\right],
\quad (p,q)\in\mathbb Z_n^2\setminus\{(0,0)\}.
\tag{3}
\]

A relabeling of lattice momenta interchanges $A$ and $B$ and changes the sign inside the last sine without changing the spectrum. The complete physical spectrum for the irreducible $SU(n)$ background is:

* $n^2-1$ massive vector multiplets, with squared masses $g^2\lambda_{pq}$. Each contains a vector, a real scalar, and the gaugino/eaten-chiral fermion pair.
* $2n^2-8$ massive chiral multiplets. Begin with two copies of every $|h|^2\lambda_{pq}$, and remove two copies of each of
    \[
    |h|^2s_n(A+B),\quad |h|^2s_n(B+C),\quad |h|^2s_n(C+A).
    \tag{4}
    \]
* Six massless chiral multiplets.

The holomorphic Hessian $W''$ before eating has $n^2+5$ zero singular values: $n^2-1$ gauge directions and six physical light fields. It has $2n^2-8$ nonzero singular values. This accounts for all $3(n^2-1)$ chiral multiplets. The superpotential and gauge mass matrices have different overall couplings at finite rank by (2).

One way to derive the finite-rank deletion rule is to first use the $U(n)$ clock/shift momentum decomposition. Its chiral Hessian has two equal nonzero singular values $|h|\sqrt{\lambda_{pq}}$ per nonzero lattice momentum, together with its gauge kernel. Write a fluctuation as $\delta X=U\eta_X$, $\delta Y=V\eta_Y$, $\delta Z=(UV)^{-1}\eta_Z$. The three original identity fluctuations occur at three distinct special momenta. At each such momentum, the removed component is perpendicular to the gauge kernel because the corresponding generator commutes with the corresponding background field. Removing it from the holomorphic Hessian deletes one massive pair and leaves one additional zero mode. The three resulting masses are exactly (4). This argument assumes $n\ge3$; the $n=2$ coincidence and $SU(2)$ cubic-tensor degeneration are excluded.

[The accompanying script](beta-moduli-spectrum.py) independently constructs an orthonormal Hermitian adjoint basis, differentiates the cubic superpotential, builds the ordinary gauge commutator mass operator, and supplies the analytic multiset (3)–(4). The direct matrices agree with the multiset for $n=3,4,5$, including unequal nonzero $a,b,c$.

For $n=3$, $a=b=1,c=0$, before multiplying the respective couplings, the spectrum is particularly small:

| Multiplet | Squared mass | Multiplicity |
| --- | --- | --- |
| Massive vector | $3g^2$ | $4$ |
| Massive vector | $6g^2$ | $4$ |
| Massive chiral | $3|h|^2$ | $4$ |
| Massive chiral | $6|h|^2$ | $6$ |
| Massless chiral | $0$ | $6$ |

These are flat-vacuum masses. A cylinder calculation on the flavor helix must also keep the full chemical-potential, Goldstone, gauge-fixing, and fermionic mixing terms. The vacuum eigenvalues alone are not the complete rotating determinant. Elander's Higgs calculation provides useful $U(N)$ formulae, but its transfer to $SU(N)$ explicitly assumes large $m=N/n$. [Elander, section 4 and Appendix C](https://arxiv.org/pdf/0809.0687)

## One-loop metric

On a supersymmetric background, the one-loop Kähler threshold is

\[
32\pi^2K_1
=-\operatorname{Tr}_{\rm chiral}F(W''^\dagger W'')
+2\operatorname{Tr}_{\rm vector}F(M_V^2),
\quad F(x)=x\left(\log\frac{x}{\mu^2}-1\right).
\tag{5}
\]

Zero eigenvalues give zero in (5). This is the usual chiral-plus-vector superspace determinant, with the same relative factor as the undeformed $\mathcal N=4$ cancellation. Tyler's Coulomb result supplies a convention check for the relative sign and normalization. [Tyler, section 3](https://arxiv.org/pdf/0805.3574)

Equations (3)–(4) therefore give the complete massive one-loop threshold on the clock/shift sublocus:

\[
32\pi^2K_1
=2\sum_{(p,q)\ne(0,0)}\left[F(g^2\lambda_{pq})-F(|h|^2\lambda_{pq})\right]
+2\sum_{\mathrm{cyc}}F\bigl(|h|^2s_n(A+B)\bigr).
\tag{6}
\]

The logarithmic scale dependence cancels at (2), since

\[
\sum_{p,q}\lambda_{pq}=2n^2(A+B+C),
\qquad \sum_{\mathrm{cyc}}s_n(A+B)=2s_n(A+B+C).
\]

Terms proportional to $A+B+C$ only renormalize the common flat kinetic coefficient. The remaining shape dependence is physical.

At $n=3,c=0$, equation (3) contains $3A$ twice, $3B$ twice, and $3(A+B)$ four times. Since $|h|^2=3g^2/2$ at this order, (6) simplifies to

\[
K_1=\frac{3g^2}{32\pi^2}
\left[A\log\frac{A}{A+B}+B\log\frac{B}{A+B}\right]
+c_{\rm flat}(g)\,(A+B).
\tag{7}
\]

The displayed shape term is nonzero. In the prescription (5), $c_{\rm flat}=-36g^2\log(3/2)/(32\pi^2)$, but this coefficient is immaterial to the shape conclusion. No choice of this linear term removes the nonzero mixed derivative $\partial_A\partial_B K_1=-3g^2/[32\pi^2(A+B)]$.

For the numerical script convention $g=1$, at $A=1+t,B=1-t$, the differences $32\pi^2[K_1(t)-K_1(0)]$ are $0.0300502011$ at $t=0.1$, $0.2742032492$ at $t=0.3$, and $1.1564685421$ at $t=0.6$. The exact expression is $3[(1+t)\log(1+t)+(1-t)\log(1-t)]$.

Equation (7) disproves exact flatness of the fixed-finite-rank two-derivative metric on this sublocus at weak coupling. It also identifies the effect as suppressed relative to the rank-enhanced classical metric, rather than something captured by imposing the planar relation $h=g$ and retaining the $U(n)$ spectrum.

## Flavor inertia and saturation

Choose the compact flavor circle

\[
q_X=1,\qquad q_Y=-1,\qquad q_Z=0.
\]

On the two-coordinate sublocus, its holomorphic Killing vector is $k=(ia,-ib)$ and the classical Kähler potential is $K_0=3(A+B)$. For any homogeneous $K(A,B)$,

\[
|k|^2=K-4ABK_{AB}.
\]

Thus (7) gives the normalized inertia, in a normalization where a Reeb circle has inertia one,

\[
\mathcal I=\frac{|k|^2}{K}
=1+\frac{g^2}{8\pi^2}\frac{AB}{(A+B)^2}+O(g^4).
\tag{8}
\]

At $t=(A-B)/(A+B)$,

\[
\mathcal I(t)=1+\frac{g^2}{32\pi^2}(1-t^2)+O(g^4).
\tag{9}
\]

The balanced orbit therefore has a nonzero negative second derivative in the relative-amplitude direction at every sufficiently small nonzero fixed-point coupling. The same exchange symmetry makes $k$ perpendicular to the Reeb vector there.

This is enough to rule out the proposed scalar-log saturation at this orbit, provided it is a stationary minimizing orbit in the full branch. The cone identities give $(\nabla k)E=k$ and $(\nabla k)k=-\mathcal I E$, with the corresponding pair on $JE,Jk$. The normalized gyroscopic operator consequently obeys $\mathcal A^2=-1$ on the transverse span of $JE,Jk$. A nonzero negative Hessian of the inertia in the $Jk$ shape direction makes the corresponding quadratic potential $M$ strictly positive, so

\[
v^T(M-\mathcal A^2-1)v=v^TMv>0
\]

for that direction. The squared-operator expression for the projected scalar logarithm cannot vanish. Adding extra tangent directions cannot remove this nonzero quadratic form on the existing direction. If the orbit is not stationary in the full branch, it is not the required minimizing saddle in the first place.

This argument does not show that the balanced sublocus is the global maximum of the six-field branch. Another maximizing orbit elsewhere remains a separate question. The extra three massless fields also invalidate calculations that retain only the three orbifold moduli when evaluating the light determinant.

## Competing branch and next calculation

There are ordinary one-field Coulomb branches, and protected towers made from $\operatorname{Tr}X^k$ have dimension equal to positive flavor charge. For $SU(3)$, $\operatorname{Tr}X^2$ and $\operatorname{Tr}X^3$ generate protected states with $\Delta=Q$ for every sufficiently large positive integer charge. This supplies a genuine competing slope-one sector. It does not automatically dominate a mixed orbit whose inertia exceeds one: (9) instead gives a candidate leading slope $\mu=\mathcal I(0)^{-1/2}<1$. Establishing the actual minimum still requires the full branch.

The most tractable continuation is the finite $SU(3)$ theory, not a large-rank extrapolation. Use the regular six-field F-flat chart, solve the D-flat quotient near the balanced two-VEV locus, and compute the full leading inertia and light Hessian. The one-loop source (6), or the same full adjoint determinant evaluated off the restricted sublocus, then gives the quantum shape correction. Only after finding a genuine saturated global maximizing orbit would the complete cylinder vector/chiral determinant and anomaly subtraction address the finite constant relevant to a counterexample.

At present, the concrete model constraint is stronger than a lack of a nonrenormalization theorem: finite $SU(3)$ already supplies an explicit shape correction that spoils saturation at the suggested balanced orbit.
