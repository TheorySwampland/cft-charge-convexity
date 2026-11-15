# Vector-condensate criterion at the critical root

Status: a leading-large-\(N\) flat supersymmetric saddle criterion and a bounded search at the supplied trial-5 RG root; pending external review. The zero-Hubbard-background condensate is excluded under an explicit invertibility condition. General competing branches remain unexcluded.

The RG root and its gapped two-modulus saddle are inputs from [critical fixed point](critical-fixed-point.md) and [critical moduli](critical-moduli.md). Their beta and gap searches were not repeated. The purpose here is to include vector expectation values in the same normalized Hubbard equations.

The reproducible bounded calculation is [critical_condensate.py](critical_condensate.py), with output [critical-condensate.json](critical-condensate.json):

    uv run research/cft-weak-charge-superadditivity/work/critical_condensate.py

The default run uses 24 starts in each of two charge-conjugation-preserving kernel blocks and completed successfully.

## Full positive-covariance criterion

Use the normalized bilinear convention of [noncommuting running](noncommuting-running.md),

\[
\frac12\operatorname{Tr}(T_IT_J)=\delta_{IJ},
\qquad J_I=\frac12\sum_{a=1}^N V_a^TT_IV_a,
\qquad W_4=N^{-1}J^TG_0J.
\]

Let \(P\) project onto the critical charged Hubbard direction, and let \(G_0^+\) be the inverse on \(\operatorname{Im}G_0\). The active Hubbard space is \(\operatorname{Im}P\oplus\operatorname{Im}G_0\), with

\[
\sigma=\sigma_P+\sigma_Q,
\qquad M=\sum_I\sigma_IT_I.
\]

For vector condensates \(v_a=\langle V_a\rangle\), define the positive-semidefinite covariance

\[
C=\frac1N\sum_a v_av_a^T\ge0,
\qquad c_I(C)=\operatorname{Tr}(T_IC),
\qquad t_I(M)=\operatorname{Tr}(T_I|M|).
\]

The two parity sectors have independent vector-flavor groups, so only their block-diagonal covariances are needed. At large \(N\), every finite-rank positive covariance within each four-dimensional internal block can be represented by finitely many condensate flavor directions.

The leading effective superpotential, including the classical condensate term, is

\[
\frac{W_{\mathrm{eff}}}{N}
=\frac12\operatorname{Tr}(MC)
-\frac14\sigma_Q^TG_0^+\sigma_Q
-\frac1{16\pi}\operatorname{Tr}(M|M|).
\]

Its first derivatives remain continuous when an eigenmass vanishes. Removing finitely many condensate directions from the Gaussian determinant changes the leading vector result only beyond order \(N\). Stationarity gives

\[
\boxed{
\sigma_Q=G_0\left(c-\frac{t}{4\pi}\right),
\qquad P\left(c-\frac{t}{4\pi}\right)=0,
\qquad MC=0,
\qquad C\ge0.}
\]

The third equation is equivalent to every condensate vector lying in the kernel of the mass matrix. No equation should be imposed in a kernel direction of \(G_0\) outside the critical projector, since the corresponding auxiliary field was not introduced. These equations reduce exactly to the existing uncondensed gap equations at \(C=0\).

They classify only leading flat supersymmetric saddles. A solution would still require its induced metric, additional massless directions, charged-cylinder stability, and finite-\(N\) continuation to be assessed before a claim about \(\Delta_{\min}\).

## Exclusion at zero Hubbard background

A useful sufficient criterion is

\[
I_8\in\operatorname{span}\left\{\sum_I s_IT_I:
s\in\operatorname{Im}P\oplus\operatorname{Im}G_0\right\}.
\]

At \(M=0\), independence of the bilinear matrices implies \(\sigma=0\), and \(t=0\). The active stationarity equations then make \(c\) orthogonal to every active Hubbard direction. Pairing with the identity gives \(\operatorname{Tr}C=0\). Since \(C\ge0\), this forces \(C=0\).

For the present invariant family, an explicit condition guarantees the identity is active. The four neutral density channels are untouched by the charged projector. In their block-odd/block-even basis,

\[
G_{\mathrm{density}}
=\begin{pmatrix}0&K_d\\K_d^T&0\end{pmatrix},
\qquad
K_d=\begin{pmatrix}
p&(s+x)/2\\
(s-x)/2&q
\end{pmatrix}.
\]

Therefore

\[
\boxed{
\det G_{\mathrm{density}}
=\left[pq-\frac{s^2-x^2}{4}\right]^2.}
\]

If the bracket is nonzero, the entire density subspace, including the identity, lies in \(\operatorname{Im}G_0\). This excludes every zero-mass-background vector condensate, without a rank-one or symmetry-preserving condensate assumption.

At the supplied trial-5 numerical point,

\[
pq-\frac{s^2-x^2}{4}=-5.655934940772538,
\]

and the density-block eigenvalues are approximately \(\pm21.5695305795\), \(\pm0.262218731183\). Its determinant is \(31.9896000543\). The same condition holds for the sign-partner root. These values are well separated from degeneracy at the supplied numerical precision; they are not an interval certification of the underlying RG root. The analytic exclusion applies to any exact root in the corresponding nonsingular neighborhood.

## Bounded nonzero-background search

For a concrete further test, preserve the paired time-reversal and charge-conjugation ansatz used by the existing gap solve. Write

\[
\sigma=B_oh,\qquad
M=\frac1{\sqrt2}\operatorname{diag}(H,-H),
\qquad H=\sum_{i=1}^6h_iT_i,
\qquad K=B_o^TG_0B_e,
\]

where the six local real channels are ordered \((P,C,U_r,V_r,W_r,Z_r)\). Let \(k\) be the unit real critical source already defined in the gap calculation.

Normalize a reduced rank-one condensate covariance to \(nn^T\), \(n^Tn=1\), and take

\[
C_8=\frac1{\sqrt2}\operatorname{diag}(nn^T,nn^T).
\]

Homogeneity makes this normalization a choice of overall scale. The critical Hubbard amplitude \(\varphi\) is then free, including zero. With \(c_i(n)=n^TT_in\), the reduced equations are

\[
\boxed{
h-\varphi k-K\left[c(n)-\frac{t(H)}{4\pi}\right]=0,
\qquad Hn=0.}
\]

The critical tadpole constraint vanishes by block parity in this subset. The matrix \(H\) splits into two real two-by-two blocks, on internal components \((0,2)\) and \((1,3)\). A generic charge-conjugation-preserving rank-one condensate lies in one of them. The script uses \(n=(\cos\alpha,\sin\alpha)\) within the selected block, so convergence cannot erase the condensate and return the old uncondensed solution.

The supplied trial-5 point was tested with 24 deterministic-seeded starts per block, \(|h_i|,|\varphi|\le100\), and at most 400 least-squares evaluations per start. No solution with residual below \(2\times10^{-8}\) was found. The best residuals were

| Condensed component block | Starts | Best residual norm |
| --- | --- | --- |
| \((0,2)\) | 24 | \(0.4324911595\) |
| \((1,3)\) | 24 | \(0.3728289776\) |

This is bounded negative evidence only. It does not exclude roots outside the coordinate box, other basins, higher-rank kernel covariances, or condensates breaking the imposed discrete symmetries. No competing slope is reported because no condensate saddle was found.

### Lower-dimensional formulation for continuation

The same restricted problem admits a useful algebraic reduction. Parameterize the condensed two-by-two block by

\[
H_R=\ell\,n_\perp n_\perp^T,
\qquad n=(\cos\alpha,\sin\alpha),
\]

and the other block by

\[
H_I=R(\beta)\operatorname{diag}(a,b)R(\beta)^T.
\]

For fixed angles and fixed signs of \(\ell,a,b\), the absolute matrix \(|H|\) is linear in these three signed mass parameters. The six gap equations are then linear in \((\ell,a,b,\varphi)\), leaving two compatibility conditions in the two angles. Any candidate must also satisfy the assumed mass-sign chamber; an algebraic zero obtained after replacing \(|\ell|,|a|,|b|\) by incorrect signs is not a saddle. Degenerate-mass boundaries and multiple-kernel condensates require separate treatment.

This reduction provides a route to a more systematic future exclusion, but no global angle/chamber certificate is claimed here.

## Consequence for the gapped branch

The new criterion removes the simplest possible competitor: an arbitrary nonzero vector covariance at vanishing Hubbard mass. The bounded nonzero-background search also found no competitor in its stated paired rank-one subset. Neither result establishes global branch dominance of the trial-5 gapped saddle. Its previously computed slope and inverse-charge correction remain local branch data until the remaining kernel-condensate possibilities and the charged-cylinder minimum are controlled.
