# Finite N running of the critical singlet source

The [critical mass-matrix family](critical-mass-matrix.md) has no established finite-\(N\) fixed point at its chosen \(\tau\) and mass ratios. There is, however, an exact reduction to vector quartic interactions and a commuting subfamily for which the published three-dimensional leading-\(1/N\) beta function applies. In that subfamily the planar flat-ray tuning is explicitly different from the finite-\(N\) fixed-point tuning. The noncommuting chain also requires a larger RG coupling space than the source coefficient alone.

## Quartic reduction

For the critical action

\[
W=N\tau AY+A J_0+Y J_Y+\operatorname{Re}(\overline\Phi K),
\]

define the vector bilinears

\[
\begin{aligned}
J_0={}&\frac12\sum_i
\left(|\Psi_{+,i}|^2+|\Chi_{+,i}|^2+|\Psi_{-,i}|^2+|\Chi_{-,i}|^2\right),\\
J_Y={}&\frac12\sum_i
\left[a(|\Psi_{+,i}|^2-|\Psi_{-,i}|^2)+b(|\Chi_{+,i}|^2-|\Chi_{-,i}|^2)\right],\\
K={}&\sum_i\left[
\frac c2(\Chi_{+,i}^2-\Chi_{-,i}^2)
+d(\Psi_{+,i}\overline\Chi_{+,i}-\Psi_{-,i}\overline\Chi_{-,i})\right].
\end{aligned}
\]

The complex fields here use the real-component normalization of the mass-matrix note. For \(\tau\ne0\), the algebraic singlet equations give

\[
A=-\frac{J_Y}{N\tau},\qquad
Y=-\frac{J_0}{N\tau},
\]

and hence

\[
\boxed{
W_{\rm quartic}=-\frac{J_0J_Y}{N\tau}
+\operatorname{Re}(\overline\Phi K).
}
\]

The charged \(\Phi\) channel is still in its critical Hubbard form. This rewriting is useful for RG calculations, but is not an identification with a one-channel \((\overline q q)^2\) vector model for general \(a,b,c,d\).

## Explicit three-dimensional calibration

Take the commuting subfamily

\[
H=Y I_4,\qquad a=b=1,\quad c=d=0.
\]

The \(\Phi\) sector is absent or a decoupled spectator in this limit. Combine each real pair into a canonically normalized complex superfield, so that each parity block contains \(2N\) complex fields. Let \(J_+,J_-\) be their respective \(\overline q q\) sums. Then

\[
J_0=J_++J_-,\qquad J_Y=J_+-J_-,
\]

and the quartic superpotential factorizes:

\[
W_{\rm quartic}=-\frac{J_+^2}{N\tau}+\frac{J_-^2}{N\tau}.
\]

In the convention \(W=\widetilde\omega J^2/n\) with \(n\) complex vector fields, the two independent sectors therefore have

\[
n=2N,\qquad \widetilde\omega_+=-\frac2\tau,
\qquad \widetilde\omega_-=\frac2\tau.
\]

[Aharony–Sharon, arXiv:1905.07146, equation 3.31](https://arxiv.org/html/1905.07146#S3.SS2.SSS2), gives the strictly three-dimensional, all-orders-in-\(\widetilde\omega\) leading-\(1/n\) result

\[
\beta_{\widetilde\omega}
=-\frac{16\widetilde\omega^3(\widetilde\omega^2-48)}
{\pi^2n(\widetilde\omega^2+16)^2}+O(n^{-2}).
\]

Applying the change of coupling \(\beta_\tau=-(\tau/\widetilde\omega)\beta_{\widetilde\omega}\) yields the concrete calibration

\[
\boxed{
\beta_\tau=
\frac{8\tau(1-12\tau^2)}{\pi^2N(1+4\tau^2)^2}
+O(N^{-2}).
}
\]

Its finite nonzero leading roots are \(\tau=\pm1/\sqrt{12}\); the linearized eigenvalue at either is \(-9/(\pi^2N)\). There are also the limiting critical/free descriptions at \(\tau=0\) and \(|\tau|=\infty\). These statements concern the factorized subfamily only.

For comparison, the leading vector determinant in the chamber \(|A|<|Y|\) gives

\[
W_{\rm eff}=NA\left(\tau Y-\frac{|Y|}{\pi}\right).
\]

On \(Y>0\), the planar flat-ray tuning is \(\tau=1/\pi\), whereas

\[
\beta_\tau\big|_{\tau=1/\pi}
=\frac{8(\pi^2-12)}{\pi N(\pi^2+4)^2}+O(N^{-2})
\simeq-\frac{0.0282015009}{N}+O(N^{-2})\ne0.
\]

Thus this explicit planar flat tuning is lifted by the leading finite-\(N\) flow. An \(O(1/N)\) shift of \(\tau\) cannot remove an already nonzero order-\(1/N\) beta coefficient at that point. This subfamily has no desired winding sector and is not a counterexample candidate; it demonstrates concretely why planar branch existence cannot replace the RG calculation. It also supplies a normalization check for any general matrix beta calculation.

## A larger coupling space is needed

The current \(AI_4\) coupling is not enforced by the stated symmetries. Write instead

\[
J_0=e(P_++P_-)+f(C_++C_-),\qquad
J_Y=a(P_+-P_-)+b(C_+-C_-),
\]

where \(P_\pm,C_\pm\) are the normalized \(\Psi,\Chi\) density bilinears. Even restricting to products of these densities, symmetry permits four independent quartic structures:

\[
P_+^2-P_-^2,\quad C_+^2-C_-^2,\quad
P_+C_+-P_-C_-,\quad P_+C_--P_-C_+.
\]

Eliminating only \(A,Y\) gives their coefficients, after extracting \(1/N\), as

\[
g_P=-\frac{ea}{\tau},\qquad
g_C=-\frac{fb}{\tau},\qquad
g_s=-\frac{eb+fa}{\tau},\qquad
g_x=-\frac{fa-eb}{\tau}.
\]

They obey the rank restriction

\[
\boxed{g_s^2-g_x^2=4g_Pg_C.}
\]

No listed symmetry imposes this relation on four general density couplings. Whether RG preserves the restricted surface must therefore be calculated, not assumed. Additional contractions of the vector flavor indices and charged bilinear channels are also allowed by the smaller symmetry of the noncommuting model. A full classification is not completed here.

The \(\Phi\) exchange already distinguishes \(\Psi\) and \(\Chi\) wave-function contractions: the latter receives an additional contribution proportional to \(c^2\). This makes separate \(A|\Psi|^2\) and \(A|\Chi|^2\) counterterms relevant to a closure analysis. A wave-function diagram alone does not establish their complete beta difference, because vertex corrections must be included.

## Why the published single-channel result does not transfer

The noncommuting chain couples the critical singlets to several vector bilinears \(J_I=\tfrac12V^TT_IV\). Their free bubble kernel depends on the Gram matrix \(\operatorname{Tr}(T_IT_J)\), but the next order also involves ordered traces of three and four mass matrices. Those tensors are not determined by the Gram matrix and do not reduce to a single scalar coupling when the matrices fail to commute.

The multi-flavor beta functions in [Aharony–Sharon, Section 6.2](https://arxiv.org/html/1905.07146#S6.SS2), impose a larger \(U(N_f)\) flavor symmetry and only two invariant quartics. They do not directly describe the four density structures above together with the critical charged channel. Its self-duality arguments likewise do not identify a fixed point of the present mass-chain action.

## Subsequent calculation

The program below has now been carried out at leading \(1/N\) in [noncommuting running](noncommuting-running.md), using the complete [quartic channel](quartic-channel.md) and its [exact cubic calibration](quartic-running.md). The chosen source sample is not a zero; a bounded search finds other coupled [critical candidates](critical-fixed-point.md). Their self-consistent quantum branches and finite-\(N\) CFT interpretation remain separate requirements. The following formulation records the ingredients that were needed for this extension.

A definite next calculation can use the auxiliary effective action

\[
\Gamma[\sigma]
=\frac N2\sigma_I g_{IJ}\sigma_J
+\frac12\sigma_I G_{2,IJ}\sigma_J
+\frac1{3!}G_{3,IJK}\sigma_I\sigma_J\sigma_K
+\frac1{4!}G_{4,IJKL}\sigma_I\sigma_J\sigma_K\sigma_L+\cdots,
\]

where \(\sigma=(A,Y,\operatorname{Re}\Phi,\operatorname{Im}\Phi)\), with extra channels added if required by closure. At leading order the \(G_k\) are free-vector correlators and are proportional to \(N\). The source is \(g_{AY}=g_{YA}=\tau\); inversion of the complete quadratic kernel retains its mixing with the induced bubble term.

The logarithmic order-\(1/N\) correction requires:

* The singlet self-energy with one \(G_4\) vertex and a singlet loop.
* The singlet self-energy with two \(G_3\) vertices and two singlet propagators.
* Field and vertex renormalization, or equivalently the corresponding complete vector four-point calculation, to separate \(\beta_\tau\) from singlet anomalous dimensions and to determine the running mass ratios.
* The local components in every symmetry-allowed quartic channel, including a check of the density rank restriction.

The five dressed vector topologies identified in the single-channel paper organize this calculation, with their noncommuting contractions evaluated in the subsequent note. Extracting only the local \(AY\) logarithm while holding all other ratios fixed would not establish a fixed point. The new numerical zeros solve the coupled leading equations, but do not by themselves establish a finite-\(N\) CFT.
