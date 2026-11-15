# Rational beta Higgs-branch literature

This note records the primary-literature status of the fixed finite-$N$ metric question. The candidate is real beta-deformed $SU(N)$ with $N=mn$, $\beta=1/n$, $n\geq3$, and clock/shift expectation values $X=a\mathbf1_m\otimes U_n$, $Y=b\mathbf1_m\otimes V_n$, $Z=c\mathbf1_m\otimes(V_nU_n)^{-1}$, up to convention-dependent phases. Literature checked 2026-11-15.

## Finding

The sources located do **not** establish an exactly flat two-derivative metric for this branch at fixed finite $N$. They protect the familiar orbifold family's existence and complex structure, give its classical flat covering-space description, and discuss enhanced-supersymmetry or determinant statements in specified limits. The companion [finite-rank calculation](beta-moduli-finite-n.md) supplies a direct one-loop test and finds nontrivial shape dependence for $SU(3)$ at $\beta=1/3$. In particular, “free at a fixed smooth vacuum in the strict infrared” does not establish zero curvature of the moduli-space metric as the vacuum is varied: derivative interactions are irrelevant in that infrared limit even for a curved sigma model.

## Dorey limit

[N. Dorey, hep-th/0310117](https://arxiv.org/pdf/hep-th/0310117), §3, pp. 14–16, identifies the complex orbifold branch and argues that non-anomalous symmetries protect its existence and complex structure. On p. 15 he explicitly restricts the enhancement to an infrared $\mathcal N=4$ theory for $H_1$ to $U(N)$: it does not occur for $SU(N)$.

His all-coupling classical-spectrum/effective-action claim in §5.3, pp. 28–29, uses $N=mn\to\infty$ with **$m$ fixed and $n\to\infty$**. Thus his deformation $\beta_{\rm Dorey}=2\pi/n$ tends to zero. Footnote 2, p. 2, defines this limit. It differs both from fixed finite $SU(n)$ and from a planar limit at fixed rational beta. The finite lattice does not preserve the enlarged supersymmetry.

## Finite-rank coupling

[S. J. Tyler, arXiv:0805.3574](https://arxiv.org/pdf/0805.3574), eq. (3.5), gives the one-loop conformality condition. In the convention $q=e^{i\pi\beta}$, for real beta it becomes

\[
g^2=|h|^2\left(1-\frac{4\sin^2(\pi\beta)}{N^2}\right).
\]

Setting $h=g$ is therefore a planar specialization. The paper also includes the traceless projection explicitly in its chiral mass operator, eq. (2.4), and finds nontrivial superconformal Kähler corrections on the **Coulomb branch**. Its conclusion after eq. (5.8) says that real beta does not generally remove the nontrivial mass dependence. These results do not themselves evaluate the clock/shift Higgs metric; they exclude a generic inference from real beta or conformality to Kähler nonrenormalization.

## Sphere determinant

[D. Elander, arXiv:0809.0687](https://arxiv.org/pdf/0809.0687), §4 and appendix C, is directly useful for a future rotating-background calculation. It treats $c=0$ with two clock/shift expectation values. Table 2 is explicitly a **$U(N)$** spectrum, with mass function

\[
X_{ij}=4|a|^2\sin^2(i\pi/n)+4|b|^2\sin^2(j\pi/n).
\]

At zero temperature and critical chemical potentials, eq. (53) gives a moduli-independent one-loop potential. Crucially, the paragraph following eq. (63), p. 16, says that using the same expressions for $SU(N)$ requires **large $m=N/n$**. This is a second large-rank limit, distinct from Dorey’s. The primary two-VEV calculation takes $\mu_1=\mu_2=R^{-1}$, so it is not by itself the opposite-sign flavor rotation $(1,-1,0)$ required here.

## Extra SU modulus

[Dorey, Hollowood and Kumar, hep-th/0210239](https://arxiv.org/pdf/hep-th/0210239), §4, eq. (4.1), explicitly imposes the traceless projector on the beta-deformed F-term equations for $SU(N)$. Therefore an F-term may be proportional to the identity before projection.

A useful exact algebraic construction occurs in [Berenstein, Jejjala and Leigh, hep-th/0005087](https://arxiv.org/pdf/hep-th/0005087), §4.4, eqs. (4.44)–(4.45). In their convention $[A,B]_q=AB-qBA$, with $PQ=qQP$ and $q^n=1$, a root-of-unity clock/shift pair yields

\[
\phi_1=aP-\frac{\zeta_3}{b}Q^{-1}P,\qquad
\phi_2=-bP^{-1}Q+\frac{\zeta_1}{c}Q,\qquad
\phi_3=cQ^{-1}+\frac{\zeta_2}{a}P^{-1},
\]

satisfying $[\phi_1,\phi_2]_q=(1-q)\zeta_3\mathbf1$ and cyclic permutations. The paper treats $\zeta_i$ as fixed coefficients of linear superpotential terms in a $U(N)$ theory.

**New application to the present $SU(n)$ problem:** all six matrix words in this expression are traceless for $n\geq3$. Thus the same construction satisfies the original beta-deformed projected $SU(n)$ F-term equations with the three $\zeta_i$ allowed to vary. The trace relations give $n^{-1}\operatorname{tr}(\phi_1\phi_2)=\zeta_3$ and cyclic permutations, so these are three additional gauge-invariant parameters. Near the irreducible clock/shift representation at nonzero $a,b,c$, irreducibility is open; the associated closed complex gauge orbit admits a D-flat representative. This identifies a six-complex-parameter local family, rather than just the three-coordinate orbifold slice. The parent calculation independently found six uneaten chiral zero modes from the full finite-$n$ Hessian for $n=3,4,5$; the explicit family explains their integrability. This paragraph is an inference/application, not a claim made about $SU(n)$ in the cited paper. The displayed BJL chart has denominators $abc$, so another chart is required at $c=0$.

The three extra invariants have scaling dimension two, consistent with being composite moduli. This is a new obstruction to treating $a,b,c$ as a complete low-energy field system.

## Regular two-field chart

The following direct construction avoids the singular $c=0$ parametrization. Retain $PQ=qQP$, let $a,b\ne0$, and set

\[
\begin{aligned}
X&=aP,\\
Y&=bQ+\frac{\zeta_3}{a}P^{-1},\\
Z&=cQ^{-1}P^{-1}
+\frac{\zeta_2}{a}P^{-1}
+\frac{\zeta_1}{b}Q^{-1}
+\frac{q\zeta_2\zeta_3}{a^2b}Q^{-1}P^{-2}.
\end{aligned}
\]

Then

\[
[X,Y]_q=(1-q)\zeta_3\mathbf1,\qquad
[Y,Z]_q=(1-q)\zeta_1\mathbf1,\qquad
[Z,X]_q=(1-q)\zeta_2\mathbf1.
\]

For the only nonlinear cancellation, write $u=\zeta_2/a$ and $t=q\zeta_2\zeta_3/(a^2b)$. The coefficient of $P^{-2}$ in $[Y,Z]_q$ is

\[
bt(1-q^{-1})+\frac{\zeta_3u}{a}(1-q)=0.
\]

All other noncentral terms cancel separately by the clock/shift relation. Every matrix word is traceless for primitive $q$ of order $n\geq3$. The pair $X,Y$ acts irreducibly: the simple eigenvalues of $P$ force an invariant subspace to be a sum of clock eigenspaces, while the nonzero cyclic-shift coefficient $b$ connects them all. Consequently the complex orbit is closed and has a D-flat representative. The representative displayed need not itself be D-flat when the $\zeta_i$ are nonzero; the metric must include the gauge transformation required to impose the moment map.

The three $\zeta_i$ are gauge-invariant by the trace identities above. The remaining local invariants can be taken from $n^{-1}\operatorname{tr}X^n$, $n^{-1}\operatorname{tr}Y^n$, and $n^{-1}\operatorname{tr}XYZ$; their derivatives distinguish $a,b,c$ near $c=\zeta_i=0$ with $ab\ne0$. Ordered as these three invariants followed by $\zeta_1,\zeta_2,\zeta_3$, their Jacobian with respect to $a,b,c,\zeta_1,\zeta_2,\zeta_3$ has determinant $n^2a^nb^n\ne0$. Thus this is a regular six-parameter family through precisely the two-field background under study. It establishes extra actual moduli, not merely a larger Zariski tangent space.

The new chart was checked by [direct numerical substitution](beta-moduli-chart.py), executed with `uv run research/cft-weak-charge-superadditivity/work/beta-moduli-chart.py`. With nonzero complex $\zeta_i$ and $c=0$, the maximum central F-term residual was $7.2\times10^{-16}$ for $n=3$ and $2.6\times10^{-16}$ for $n=4$. Traces vanished within $4.8\times10^{-16}$. The invariant Jacobian at the undeformed two-field point had rank six in both cases; its numerical determinant agreed with $n^2a^nb^n$ within relative error $2\times10^{-10}$.

## Finite-rank metric result

The companion calculation finds, on the $SU(3)$ clock/shift slice with $c=0$, $A=|a|^2$, $B=|b|^2$, $T=A+B$, and the finite-rank conformality condition imposed,

\[
K^{(1)}=\frac{3g^2}{32\pi^2}
\left[A\log\frac A T+B\log\frac B T\right]
\]

modulo a local term proportional to $T$. This is a direct finite-rank threshold, absent from a calculation that substitutes $h=g$ and the complete $U(N)$ spectrum. Its shape dependence changes the flavor inertia on the balanced slice. The full geometric conclusion must retain the three additional light moduli; this note does not infer ambient curvature solely from the intrinsic metric on a slice.

## Calculation requirement

A finite-$N$ computation must implement both the traceless chiral field space and the fixed-point value of $h/g$. Removing only a free overall vector from the $U(N)$ answer is insufficient: the three trace chirals interact for nonzero beta. For $N=n$ the unbroken gauge group is discrete, so no massless photon supplies the absent $\mathcal N=4$ multiplet.

The immediate tractable test is the complete one-loop Kähler supertrace, retaining every light modulus and treating the clock/shift family as a slice. After eliminating local quadratic wave-function terms, any remaining homogeneous ratio dependence in $K(a,b,c)$ requires a curvature calculation; a nonquadratic coordinate expression alone is not an invariant proof of a curved metric. A nonzero ambient curvature component at a smooth point would settle that exact flatness fails perturbatively. The finite-$N$ result, not either large-rank cancellation, must then feed the projected scalar-log calculation.
