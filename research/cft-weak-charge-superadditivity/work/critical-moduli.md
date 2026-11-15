# Moduli at the full critical matrix roots

Status: leading-\(N\) flat-space gap equations and a bounded numerical search at the already recorded critical RG roots, 2026-11-15; pending external review. A gapped two-real-modulus branch was found at one nonzero root orbit and at the source-free root. No beta-function root search was repeated. The other searches are negative observations within the stated ansatz and bounds, not nonexistence proofs.

The calculation is [critical_moduli.py](critical_moduli.py), with inputs [critical-fixed-point.json](critical-fixed-point.json) and results [critical-moduli.json](critical-moduli.json):

    uv run research/cft-weak-charge-superadditivity/work/critical_moduli.py

## Hubbard interpretation

Use the complete normalized bilinears \(J_I=\frac12\sum_i v_i^TT_Iv_i\), with \(\operatorname{Tr}(T_IT_J)/2=\delta_{IJ}\). Let \(P\) project onto the two real components of the charged critical channel, \(Q=I-P\), and let \(G_0=QG_0Q\) be the finite quartic matrix supplied by the critical chart.

Introduce real mass sources \(\sigma=\sigma_P+\sigma_Q\), where \(\sigma_P\in\operatorname{Im}P\) and \(\sigma_Q\in\operatorname{Im}G_0\). The auxiliary form of the superpotential is

\[
W_{\rm HS}=\sigma^TJ-\frac N4\sigma_Q^TG_0^+\sigma_Q.
\]

Here \(G_0^+\) is the inverse on its image. Eliminating the finite sources gives \(J^TG_0J/N\), while the two critical sources remain Lagrange fields. A zero eigenvalue of \(G_0\) outside \(P\) does not introduce an additional mass source.

The real vector mass matrix is

\[
M(\sigma)=\sum_I\sigma_I T_I.
\]

Integrating the \(N\) vector copies gives the leading flat superpotential

\[
\boxed{
\frac{W_{\rm eff}}N
=-\frac14\sigma_Q^TG_0^+\sigma_Q
-\frac1{16\pi}\operatorname{Tr}\!\left[M|M|\right].
}
\]

The determinant convention is the same as in [critical mass matrix](critical-mass-matrix.md) and [critical continuation](wess-zumino-continuation.md). Define

\[
w_I(M)=\operatorname{Tr}(T_I|M|).
\]

The gapped saddle equations are

\[
\boxed{
\sigma_Q=-\frac1{4\pi}G_0w(M),\qquad Pw(M)=0.
}
\]

They are homogeneous in the mass sources. A nonzero solution therefore supplies a radial family; the internal circle supplies its phase orbit. Whether the solution has exactly these two light directions requires a normal-mode calculation.

These equations explain why a generic full RG root cannot inherit the old \(AI\pm H(\Phi,Y)\) geometry without recalculation. Additional finite couplings induce additional neutral and charged mass sources through their vector expectation values.

## Time-reversal and conjugation reduction

Choose the critical field real and positive. A background preserving time reversal and charge conjugation can be written

\[
M_8=\frac1{\sqrt2}
\begin{pmatrix}H_4&0\\0&-H_4\end{pmatrix},
\qquad
H_4=\sum_{\alpha=1}^{6}h_\alpha T_\alpha^{\rm loc},
\]

where the six real channels are ordered as

\[
h=(P,C,\operatorname{Re}U,\operatorname{Re}V,
\operatorname{Re}W,\operatorname{Re}Z).
\]

The matrices \(T_\alpha^{\rm loc}\) have trace norm two. Let \(B_{\rm odd}\) and \(B_{\rm even}\) embed these six directions as block differences and sums, each divided by \(\sqrt2\). Put

\[
C_6=B_{\rm odd}^TG_0B_{\rm even},\qquad
k=\left(0,0,0,\frac{R}{\sqrt{R^2+2}},0,
\frac{\sqrt2}{\sqrt{R^2+2}}\right),
\quad R=\frac cd.
\]

Then \(\sigma=B_{\rm odd}h\) and \(w_{20}=B_{\rm even}a(h)\), with

\[
a_\alpha(h)=\operatorname{Tr}\left(T_\alpha^{\rm loc}|H_4(h)|\right).
\]

The full gap equations reduce to

\[
\boxed{
h=k-\frac1{4\pi}C_6a(h).
}
\]

There is no additional factor of \(\sqrt2\) in this equation. Since \(G_0P=0\), \(k^TC_6=0\), and every solution satisfies \(k\cdot h=1\). This fixes the radial normalization, rather than imposing an independent dynamical constraint.

The paired signed masses make \(Pw=0\) automatic in this ansatz. They also make \(W_{\rm eff}=0\) along its time-reversal-invariant subspace, but not its derivative normal to that subspace. The latter derivative is precisely the nontrivial gap equation above.

### Bare charged axis

The undeformed charged axis is \(h=k\). It solves the full equations only if \(C_6a(k)=0\). To make this condition explicit, use arbitrary nonzero \(c,d\), and set

\[
S=c^2+2d^2,\qquad L=\sqrt{c^2+4d^2}.
\]

For \(H_4=(cT_V+\sqrt2\,dT_Z)/\sqrt S\), using the normalized real matrices of the preceding six-channel basis,

\[
a(k)=\frac1{L\sqrt S}
\left(4d^2,\ 2S,\ 0,\ 0,\ 2\sqrt2cd,\ 0\right).
\]

In particular, the absolute mass matrix has a charge-four component even though the original mass source has only charge two. A nonzero charge-four quartic therefore backreacts directly on the gap.

For the ten finite-coordinate convention of [quartic running](quartic-running.md), with \(cd\ne0\), the pure charged axis requires

\[
2pd^2+\frac{s+x}{2}S=0,\qquad
(s-x)d^2+qS=0,\qquad w=0.
\]

The charge-six and charge-two finite couplings do not enter this initial tadpole condition. Failure of these conditions disproves the unmodified-axis ansatz; it does not exclude a deformed moduli branch.

## Local existence and mode count

The tadpole map \(a\) is globally two-Lipschitz in the Euclidean norm. Indeed, for Hermitian matrices,

\[
\big\||H|-|K|\big\|_F\le\|H-K\|_F.
\]

One proof uses \(\operatorname{Tr}(|H||K|)\ge\operatorname{Tr}(HK)\), obtained by splitting each matrix into positive and negative spectral parts. The orthonormal matrix embedding and projection then each contribute a factor \(\sqrt2\).

Consequently

\[
\|C_6\|_{\rm op}<2\pi
\]

is a sufficient condition for a unique global solution of the reduced equation, by the contraction theorem. It is nonzero because \(k\cdot h=1\). A sufficient condition for preserving the gap of \(H_4(k)\) is

\[
\frac{\sqrt2\,\|C_6a(k)\|}
{4\pi\left(1-\|C_6\|_{\rm op}/(2\pi)\right)}
<\min|\operatorname{eig}H_4(k)|.
\]

This criterion controls a neighborhood of the source-free theory. None of the nonzero RG roots tested below satisfies the simple norm bound, so the numerical gap equations are still needed there.

Existence is not automatic at arbitrary finite couplings. A symmetry-compatible two-real-vector block has normalized matrices \(I_2,\sigma_3,\sigma_1\), with a charge-two critical field and a neutral finite channel \(C_{00}=-4\pi\lambda\). For the real background

\[
H=uI_2+R\sigma_3,\qquad R>0,\qquad\lambda>0,
\]

the paired-block gap equation becomes

\[
u=\lambda\left(|u+R|+|u-R|\right).
\]

It has the unique gapped solution \(u=2\lambda R\) for \(0<\lambda<1/2\); at \(\lambda=1/2\), every \(u\ge R\) solves it and an additional flat direction appears; for \(\lambda>1/2\), it has no solution. The first case has \(\|C\|<2\pi\), while the threshold has \(\|C\|=2\pi\). This is an exact leading-saddle example showing that the universal small-norm sufficient bound cannot be enlarged without additional assumptions. It is not asserted to be an RG fixed point or to classify symmetry-breaking vacua.

A nonsingular six-dimensional reduced Jacobian alone would not exclude extra modes that break conjugation. The numerical calculation therefore evaluates the full auxiliary Hessian on

\[
\mathcal A=\operatorname{Im}G_0\oplus\operatorname{Im}P.
\]

For a gapped mass matrix, let \(\mathcal D_{\!|M|}\) be the derivative matrix of \(w_I\). Then

\[
\frac1N W_{\rm eff}''
=-\frac12G_0^+-\frac1{8\pi}\mathcal D_{\!|M|},
\]

restricted to \(\mathcal A\). In an eigenbasis of \(M\), the derivative of the absolute value multiplies the \(ij\) entry by

\[
\frac{|\lambda_i|-|\lambda_j|}{\lambda_i-\lambda_j},
\]

with its coincident-eigenvalue limit \(\operatorname{sign}\lambda_i\).

The induced two-derivative metric is positive on independent active source directions when every vector mass is nonzero: its quadratic form is proportional to a sum of squared matrix elements divided by \(|\lambda_i|+|\lambda_j|\). Hence the nullity of this restricted superpotential Hessian counts local massless multiplets in the leading effective description. Two zero modes are expected from radial homogeneity and the broken circle.

## Bounded search

The input contained 14 recorded critical-chart RG roots. For each, the search used the pure charged axis, twelve deterministic displaced starts, and 36 random starts, for 49 starts total. Each real \(h_\alpha\) was bounded by 300, with at most 400 least-squares evaluations per start. The random seed was 930. A hit required reduced residual below \(10^{-8}\), followed by the full twenty-dimensional gap and auxiliary-Hessian evaluations.

| Root index | Original RG trial | Found reduced solution | Best residual if none found |
| --- | --- | --- | --- |
| 0 | 0 | Source-free branch | — |
| 1 | 5 | Gapped nonzero-coupling branch | — |
| 2 | 6 | None in this search | \(0.339709\) |
| 3 | 17 | None in this search | \(0.596187\) |
| 4 | 25 | Sign-related partner of root 1 | — |
| 5 | 31 | None in this search | \(0.225356\) |
| 6 | 37 | None in this search | \(0.632277\) |
| 7 | 47 | None in this search | \(0.715169\) |
| 8 | 54 | None in this search | \(0.598752\) |
| 9 | 59 | None in this search | \(0.715169\) |
| 10 | 62 | None in this search | \(0.956340\) |
| 11 | 67 | None in this search | \(0.341483\) |
| 12 | 76 | None in this search | \(0.0493492\) |
| 13 | 79 | None in this search | \(0.341483\) |

The negative rows do not exclude solutions outside the bounds, other basins, conjugation- or time-reversal-breaking vacua, or branches with vector condensates. The solver also does not certify global uniqueness of a hit.

### Nonzero root orbit

At root 1, the RG ratio is \(c/d\simeq1.56874681977\). The gap solution is

\[
h\simeq
(0.573486858126,\,-2.08394090446,\,-0.0437447997125,\,
0.753814175211,\,-0.00221364501234,\,0.657295670181).
\]

The four signed eigenvalues of \(H_4\) are

\[
(-2.89959387894,\,-1.43910725334,\,
0.638722582503,\,0.679070457102).
\]

The full gap residual is approximately \(10^{-15}\). The minimum absolute eigenvalue of the reduced \(H_4\) is \(0.63872258\); the physical eight-component matrix used in the determinant is \(M_8=\operatorname{diag}(H_4,-H_4)/\sqrt2\), so its minimum absolute mass is \(0.63872258/\sqrt2\). The active auxiliary space has dimension 18. Its full superpotential Hessian has two numerical zero eigenvalues; the next smallest absolute eigenvalue is approximately \(0.02087647\). The six-coordinate fixed-amplitude gap Jacobian has minimum singular value approximately \(0.11121066\).

Root 4 is its sign-related partner. It has the same absolute masses and local cone coefficient. The source-free root has only the two charged auxiliary fields and reproduces its previously found two-modulus branch.

## Induced cone

For any of these gapped paired-mass solutions, let \(J\) be the real heavy-field angular generator, of magnitudes \(3/2\) on \(\Psi\) and \(1/2\) on \(\Chi\). In a mass eigenbasis define

\[
T=\sum_i|\lambda_i|,\qquad
L=\sum_{i<j}
\frac{(\lambda_i-\lambda_j)^2}{|\lambda_i|+|\lambda_j|}
J_{ij}^2.
\]

The induced cone coefficient is \(c_{\rm cone}=L/T\), with the same determinant normalization as [mass-chain matching](mass-chain-matching.md). Since the chosen modulus has physical charge two, its leading dimension slope is

\[
\alpha_1=\frac1{4\sqrt{c_{\rm cone}}}.
\]

For the nonzero root orbit,

\[
c_{\rm cone}\simeq0.0571545740390,\qquad
\alpha_1\simeq1.04571782870.
\]

The source-free point instead gives \(c_{\rm cone}=1/2\). These are local moduli-branch slopes, not a comparison against every charged state in the theory. The condensate leaves a residual \(\mathbb Z_2\), so its simplest ground-state tower is on even physical charges.

## Consequence

A nonzero leading-\(1/N\) RG-root orbit now has a self-consistent leading-\(N\) two-modulus geometry, with its complete induced mass matrix and normal modes computed. It is a more concrete candidate for a non-BPS conformal moduli branch than imposing the old source geometry after solving unrelated beta equations.

The subsequent [full auxiliary matching](matrix-auxiliary.md) computes the leading inverse-charge correction at this same nonzero branch and finds it negative. The [condensate criterion](critical-condensate.md) also excludes every vector condensate at zero Hubbard background, while a bounded search finds no paired rank-one competitor. These additions do not establish global phase dominance. Continuation of the RG zero and branch at finite \(N\), comparison with all charged phases, and control of the exact sphere minimum remain substantive requirements; the bounded absence of other gap solutions is not a phase classification.

The [operator-dimension calculation](critical-dimension.md) resolves the leading charged Hubbard mixing and shows why fixed renormalized mass-source ratios need logarithmic improvement at finite \(N\). The [symmetry argument](critical-symmetry.md) proves that the computed regular branch persists under sufficiently small symmetric corrections, with no allowed local superpotential for its two light fields. These are conditional continuation results, not a bound on the exact finite-\(N\) corrections.
