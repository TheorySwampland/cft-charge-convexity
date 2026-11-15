# A massive chiral pair on a rotating cylinder

Status: a complete one-loop heavy-pair threshold on the specified homogeneous background, with a conditional sign theorem. After separating the matched two-derivative action and subtracting the ordinary pair vacuum energy, its finite term is

\[
C_{\rm pair}(\omega)
=-\frac{(\omega^2-1)(\omega^2-5)}{96}.
\]

A globally regular scalar holomorphic mass of cone weight one satisfies $|\omega|\le1$ on the globally minimizing projected helix, so this entire threshold is nonpositive in that class. Local mass branches can enter the positive interval $1<\omega^2<5$, but neither their global validity nor an exact conformal completion follows. The induced two-derivative logarithm is retained explicitly; the isolated cubic chiral model is not an interacting four-dimensional SCFT.

## Model and definition of the threshold

Consider a canonical heavy chiral pair with

\[
K=K_{\rm light}+|H_+|^2+|H_-|^2,
\qquad W=M(z)H_+H_-.
\]

The light background has zero leading auxiliaries and fermions. On the unit ordinary Lorentzian cylinder, with signature $(-+++)$ and zero background R connection, take

\[
M(t)=m e^{i\omega t},\qquad m>0.
\]

The heavy scalar mass is constant and its conformal curvature mass is one. Assume the heavy gap is larger than all flavor chemical shifts. The calculation is the one-loop threshold from these two multiplets, not the sum of all terms in an unspecified CFT.

The microscopic matching convention contains the canonical two-derivative action above and no independently added four-derivative Wilson term. Renormalization allows the analytic two-derivative counterterms and pure gravitational counterterms of this model. In a larger EFT, additional four-derivative matching data must of course be added separately.

Let $\Omega_{\rm pair}^{\rm ren}$ denote the heavy contribution to the rotating grand energy, and let $\Omega_{2,\rm pair}^{\rm ren}$ be its complete matched two-derivative part, including the curvature improvement in the chosen background-supergravity scheme. Define

\[
C_{\rm pair}(\omega)=
\lim_{m\to\infty}
\left[\Omega_{\rm pair}^{\rm ren}(m,\omega)
-\Omega_{2,\rm pair}^{\rm ren}(m,\omega)
-E_{0,\rm pair}\right].
\tag{1}
\]

The first-order fixed-charge correction is the grand-energy correction evaluated on the leading saddle. Shifts of its radius and chemical potential cancel by stationarity. Equation (1) therefore extracts the full finite pair contribution, rather than one selected four-derivative coefficient.

## Full quadratic spectrum

Write

\[
n=\ell+1,\qquad p=\ell+\frac32,
\qquad \nu=\frac\omega2,
\qquad f_m(x)=\sqrt{x^2+m^2}.
\]

The two complex scalars have frequency $f_m(n)$ and degeneracy $n^2$. Their flavor shifts cancel between particles and antiparticles in the gapped vacuum.

Removing the mass phase from both Weyl fermions makes the mass real and introduces an axial temporal connection $\nu$. In a sphere-helicity block the resulting two-state Hamiltonian has eigenvalues $\pm\sqrt{m^2+(p\pm\nu)^2}$. Thus the fermionic frequencies are

\[
f_m(p+\nu),\qquad f_m(p-\nu),
\]

each with degeneracy $p^2-1/4=(\ell+1)(\ell+2)$. A vector flavor shift from unequal heavy charges cancels from the gapped vacuum energy and does not change this result. The complete formal sum is consequently

\[
\Omega_{\rm pair}
=2\sum_{n=1}^\infty n^2f_m(n)
-\sum_{p=3/2,5/2,\ldots}
\left(p^2-\frac14\right)
\left[f_m(p+\nu)+f_m(p-\nu)\right].
\tag{2}
\]

The factor of two in the bosonic term and the two fermionic branches both refer to the pair. Equation (2) is not the massless-moduli frequency-shift calculation: the axial connection does not commute with the signed massive fermion block.

## Large-mass finite term

One can extend the fermion sum to $p=1/2,3/2,\ldots$ because the added degeneracy vanishes. Expanding in fixed $\nu$ at large $m$ gives

\[
f_m(p+\nu)+f_m(p-\nu)
=2f_m(p)+\nu^2\frac{m^2}{(p^2+m^2)^{3/2}}
+\frac{\nu^4}{4}
\frac{m^2(4p^2-m^2)}{(p^2+m^2)^{7/2}}+\cdots.
\tag{3}
\]

For these even smooth summands, the integer and half-integer Euler–Maclaurin expansions have no endpoint power correction. Their continuum integrals determine the power-law large-$m$ terms; the remaining sphere effects decay exponentially for fixed $\nu$. The common fourth-order divergences cancel between the bosons and fermions. The remaining $m^2$ terms belong to two-derivative matching.

The $\nu^2$ coefficient is

\[
\begin{aligned}
A_2(m)
&=\sum_{p=1/2,3/2,\ldots}
\left(p^2-\frac14\right)
\frac{m^2}{(p^2+m^2)^{3/2}}\\
&=m^2\int_0^\infty
\frac{p^2\,dp}{(p^2+m^2)^{3/2}}
-\frac14+o(1).
\end{aligned}
\]

The integral is the logarithmically divergent kinetic threshold. The finite term uses

\[
m^2\int_0^\infty\frac{dp}{(p^2+m^2)^{3/2}}=1.
\]

The fourth-order coefficient is finite:

\[
A_4(m)=\frac14\sum_p
\left(p^2-\frac14\right)
\frac{m^2(4p^2-m^2)}{(p^2+m^2)^{7/2}}
=\frac16+o(1).
\]

Indeed, after $p=mt$,

\[
\int_0^\infty
\frac{t^2(4t^2-1)}{(1+t^2)^{7/2}}\,dt=\frac23,
\qquad
\int_0^\infty
\frac{4t^2-1}{(1+t^2)^{7/2}}\,dt=0.
\]

The higher even Taylor terms have zero continuum integral after integration by parts; they produce no further order-$m^0$ contribution. The $\nu=0$ combination has no order-$m^0$ term after its two-derivative subtraction. Thus

\[
\boxed{
\Omega_{\rm pair}^{\rm ren}-\Omega_{2,\rm pair}^{\rm ren}
=\frac{\nu^2}{4}-\frac{\nu^4}{6}+o(1)
=\frac{6\omega^2-\omega^4}{96}+o(1)
}
\tag{4}
\]

in the ordinary free-field Casimir convention.

The order-$m^0$ coefficients in (4) are not altered by symmetry-restoring changes from a harmonic cutoff to a covariant supersymmetric regulator. Analytic microscopic counterterms affect $m^4$, $m^2$, $m^2\omega^2$, or a charge-independent curvature constant. Producing a finite $\omega^2$ or $\omega^4$ shift independent of $m$ would instead require an independently specified nonanalytic four-derivative term containing inverse powers of $M$, excluded from the stated matching convention.

## Vacuum and anomaly matching

The ordinary massless pair vacuum energy in the same free-field convention is

\[
E_{0,\rm pair}
=2\zeta(-3)
-2\left[\zeta\left(-3,\frac32\right)
-\frac14\zeta\left(-1,\frac32\right)\right]
=\frac5{96}.
\]

Subtracting it from (4) proves

\[
\boxed{
C_{\rm pair}(\omega)
=\frac{6\omega^2-\omega^4-5}{96}
=-\frac{(\omega^2-1)(\omega^2-5)}{96}.
}
\tag{5}
\]

Changing to the scheme with zero $\Box R$ anomaly shifts both the charged energy and vacuum by the same background term. The pair has $a=1/24$, hence $E_{0,\rm pair}=3a/4=1/32$ in that scheme, while (5) is unchanged. The anomaly normalization and ordinary-versus-supersymmetric vacuum distinction are recorded in [the metric and anomaly note](kahler-loop-metric.md#anomaly-convention).

There is a useful check against the curved supersymmetric anomaly action. The Bobev–Elvang–Olson representative contributes, after its own vacuum subtraction,

\[
C_{\rm anom}(\omega)
=\frac{\omega^4+2\omega^2-3}{96}.
\]

The full determinant differs by

\[
\boxed{
C_{\rm pair}-C_{\rm anom}
=-\frac{(\omega^2-1)^2}{48}.
}
\tag{6}
\]

This is the favorable conformal-square contribution with bosonic Lagrangian coefficient $b=1/(96\pi^2)$ in $b|(\Box-R/6)M|^2/|M|^2$, on this family of backgrounds. The positive sign of $b$ is the same type of completed invariant encountered in [tree exchange](kahler-heavy-exchange.md). Equation (6) is a match of the full homogeneous determinant, not an assumption that the anomaly representative exhausts it; no off-shell classification of invariants is required for (5). [Bobev–Elvang–Olson, equation (4.2)](https://arxiv.org/html/1312.2925#S4)

One must not reindex the divergent sum at $\nu=1/2$ and declare the determinant identically zero. Such a reindexing discards regulator boundary terms. Equations (4)–(5), ordinary vacuum subtraction, and the two-derivative matching must be retained together.

## Two-derivative matching is part of the result

The pair induces

\[
K_1=-\frac{|M|^2}{16\pi^2}
\left[\log\frac{|M|^2}{\mu_{\rm RG}^2}-1\right]
+\kappa_{\rm fin}|M|^2,
\]

and therefore

\[
\delta g_{a\bar b}
=-\frac{M_a\bar M_{\bar b}}{16\pi^2}
\left[\log\frac{|M|^2}{\mu_{\rm RG}^2}+1\right]
+\kappa_{\rm fin}M_a\bar M_{\bar b}.
\tag{7}
\]

The source, pair multiplicity, and derivative of $K_1$ are given in [the metric note](kahler-loop-metric.md#pair-threshold). The regulator-independent logarithmic part of the cylinder grand energy is

\[
\Omega_{2,\rm pair}^{\log}
=\frac{m^2}{8}(\omega^2-1)
\log\frac{m^2}{\mu_{\rm RG}^2}.
\tag{8}
\]

Finite $m^2$ terms must be matched in the same curvature-improvement convention. For example, choosing the homogeneous renormalization-spurion D-density completion of the displayed $K_1$ gives

\[
\Omega_{2,\rm pair}^{(1)}
=\frac{m^2}{8}\left[
(\omega^2-1)\log\frac{m^2}{\mu_{\rm RG}^2}
+\omega^2+1\right]
+2\pi^2\kappa_{\rm fin}m^2(1-\omega^2).
\tag{9}
\]

Here the light kinetic term uses $\partial_M\partial_{\bar M}K_1$, while the chosen conformal-potential term is $-RK_1/6$. A raw harmonic cutoff's finite order-$m^2$ constants are not a substitute for this matching prescription.

In particular, the classical value $\omega=1$ need not make the entire one-loop correction vanish: (9) gives $m^2/4$. For a canonical light field with $M=gX$, this is of the expected order $\gamma_XQ$, not an order-$Q^0$ anomaly constant. The all-singlet cubic model is running; its classical Reeb motion is not evidence for a protected interacting fixed-point tower.

At fixed renormalization scale $K_1$ is not homogeneous on the cone. The resulting $\rho^2\log\rho$ term is parametrically earlier than (5). A consistent energy calculation therefore first uses the matched two-derivative action and its minimizing saddle, and then adds the finite threshold evaluated there to the appropriate loop order. An exact fixed-point cone requires the full spectrum, anomalous dimensions and matching. Discarding (7)–(8) while keeping a positive portion of (5) does not define an asymptotic CFT counterexample.

## A global holomorphic-mass bound

The following team derivation removes the positive interval of (5) for a globally regular scalar mass on the actual projected minimum. Let the light target be a Kähler cone with compact link $L$, homothety $E=\rho\partial_\rho$, Reeb field $JE$, and a holomorphic flavor Killing field $k$. Suppose $M$ is a nonzero globally defined holomorphic scalar satisfying

\[
E(M)=M,\qquad k(M)=iq_M M.
\]

Choose a point $p\in L$ where $|M|$ reaches its positive maximum. All tangential derivatives of $\log|M|$ vanish there, and homogeneity gives

\[
\nabla\log|M|\big|_p=E,
\qquad
\nabla\arg M\big|_p=JE.
\]

The second identity is the Cauchy–Riemann equation on the Kähler cone. Therefore

\[
|q_M|
=|\langle k,JE\rangle_p|
\le |k(p)|
\le\max_L|k|.
\]

The leading global projected minimum on the unit four-dimensional cylinder has $|\mu|=1/\max_L|k|$. Its mass-phase frequency thus obeys

\[
|\omega|=|\mu q_M|\le1.
\tag{10}
\]

Combining (5) and (10),

\[
\boxed{
C_{\rm pair}(\omega)
=-\frac{(1-\omega^2)(5-\omega^2)}{96}\le0,
}
\]

with equality only at $|\omega|=1$. No analyticity assumption at the cone apex is used. The argument needs a scalar holomorphic function: mass sections in nontrivial Hermitian bundles, matrix-valued masses, singular mass branches, and noncanonical heavy kinetic metrics require further analysis.

For the earlier local branch $M=gz_1^{2/3}$ on the saturated example, $\omega=2/\sqrt5$ and (5) is $-7/800$. That branch is not promoted here to a globally defined mass or UV operator.

Finally, a globally defined dimension-one gauge-invariant chiral primary in a unitary four-dimensional SCFT is free and cannot participate in a genuine cubic interaction of this type. The all-singlet $XH_+H_-$ candidate is therefore excluded as an interacting SCFT. Gauge-covariant Higgs masses and local eigenvalue coordinates avoid that immediate operator argument, but their omitted sectors and matching must be supplied. The scalar-pair threshold and bound above are progress on that matching problem, not a proof of the full weak-superadditivity conjecture.

## Reproduction

Run `uv run work/kahler-loop-determinant.py` from this research unit. It derives the finite integral coefficients, the pair vacuum energy, the factorization (5), the anomaly difference (6), and numerically checks the large-mass coefficients of the discrete sums after their indicated two-derivative subtraction.
