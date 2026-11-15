# Source-free charged-flip axis

For the parity-doubled six-real-field model with heavy complex charges \((1,2,3)\), the charge-two and charge-four critical projector flows have simple exact expressions when every finite quartic coupling vanishes. These give calibration roots for the full twenty-three-variable problem. Neither root supplies the repaired positive candidate by itself: the charge-two model has a free charged spectator, while the charge-four model has enhanced supersymmetry and a competing chiral branch.

All beta functions below are hatted, \(\widehat\beta=\pi^2N\beta\), where there are \(N\) copies of each parity block. The calculation uses the leading-\(1/N\) noncommuting beta function in [noncommuting running](noncommuting-running.md). Its exact trace implementation is [critical_flip_axis.py](critical_flip_axis.py).

## Normalization and trace reduction

Let \(S_R,S_I\) be the normalized real and imaginary self-pairing matrices, and \(C_R,C_I\) the normalized cross-pairing matrices, with \(\operatorname{Tr}(T_iT_j)=2\delta_{ij}\). Put

\[
K_R=aS_R+bC_R,\qquad K_I=aS_I+bC_I,
\qquad a^2+b^2=1,
\]

and use the block-odd critical matrices \(T_R=\operatorname{diag}(K_R,-K_R)/\sqrt2\), and similarly for \(T_I\). The orientation tangent is \(K_t=-bS_R+aC_R\). Write \(r=a/b\); this is a ratio of normalized channel coefficients, not a ratio of unnormalized coefficients in a complex polynomial.

At zero finite quartics,

\[
\widehat\beta_P=8Q[\mathcal R(P,I)-\mathcal R(P,P)]P+\text{transpose}.
\]

The \(\mathcal R(P,P)\) term has charges zero or twice the critical charge and hence annihilates the critical charge sector. The adjacent and alternating trace identity gives

\[
\widehat\beta_\theta
=\operatorname{Tr}\left[K_t(2K_R^3+K_RK_I^2+K_IK_RK_I)\right],
\qquad \widehat\beta_r=-(1+r^2)\widehat\beta_\theta.
\]

The factor includes parity doubling. A model with only one block and the same number \(N\) of copies would have twice these coefficients.

## Charge-two direction

The multiplicity pair is \((\mathrm{self}_1,\mathrm{diff}_{13})\). Direct evaluation gives

\[
\widehat\beta_\theta=2ab(a^2-2b^2),\qquad
\boxed{\widehat\beta_r=-\frac{2r(r^2-2)}{r^2+1}.}
\]

The projective fixed directions are \(r=0\), \(r=\infty\), and \(r=\pm\sqrt2\). There is a single positive mixed direction. Its linear eigenvalue is \(-8/3\). The endpoint eigenvalues in regular local coordinates are \(+4\) at \(r=0\) and \(+2\) at \(r=\infty\).

The local six-by-six mass matrix has characteristic polynomial

\[
\det(\lambda I-K_R)
=\lambda^2\left(\lambda^2-a\lambda-\frac{b^2}{2}\right)
\left(\lambda^2+a\lambda-\frac{b^2}{2}\right).
\]

The two zero eigenvalues are unavoidable: the charge-two heavy species \(z_2\) does not occur in this critical bilinear. At \(G_0=0\) its entire vector multiplet is exactly free and decoupled. In particular its powers provide states of physical charge \(2k\) and dimension \(k/2\), so this source-free point cannot be treated as a model with only two light real fields along its charged critical branch.

The nonfree sector also has the classical flat axis \(X=z_1=0\), with \(z_3\) arbitrary. This follows directly from the critical polynomial \(a z_1^2/2+b\bar z_1z_3/\sqrt2\). It supplies an additional leading-order competitor of charge three; no finite-\(N\) protection statement for this nonholomorphic axis is needed for the spectator obstruction.

## Charge-four direction

The multiplicity pair is \((\mathrm{self}_2,\mathrm{sum}_{13})\). The exact orientation flow is

\[
\widehat\beta_\theta=-2ab(2a^2-b^2),\qquad
\boxed{\widehat\beta_r=\frac{2r(2r^2-1)}{r^2+1}.}
\]

Its fixed directions are \(r=0\), \(r=\infty\), and \(r=\pm1/\sqrt2\), again with one positive mixed direction. The mixed linear eigenvalue is \(+8/3\). The regular endpoint eigenvalues are \(-2\) and \(-4\), respectively. Positive eigenvalues are irrelevant toward the infrared in the convention \(\beta=\mu\,d/d\mu\).

The mass characteristic polynomial is

\[
\det(\lambda I-K_R)=(\lambda^2-a^2)(\lambda^2-b^2/2)^2.
\]

Thus the mixed point \((a,b)=(1/\sqrt3,\sqrt{2/3})\) is fully gapped on the nonzero critical-field branch, with all six absolute local masses equal to \(1/\sqrt3\). The physical parity-doubled mass matrix has an additional overall factor \(1/\sqrt2\).

### Supersymmetric interpretation

The charge-four source-free superpotential is the real part of a holomorphic polynomial after choosing the critical chiral coordinate \(Y=\bar X\):

\[
\mathcal W=Y\sum_{i=1}^{N}\left[
\frac a2(z_{2,+,i}^2-z_{2,-,i}^2)
+\frac b{\sqrt2}(z_{1,+,i}z_{3,+,i}-z_{1,-,i}z_{3,-,i})\right].
\]

Consequently the canonical source-free theory admits \(\mathcal N=2\) supersymmetry throughout this two-coupling subspace. At the mixed fixed direction, each bracket is proportional to \(z_2^2+2z_1z_3\). A unitary change of complex variables diagonalizes this quadratic form, and multiplying every minus-block variable by \(i\) removes the relative minus sign. The result is the familiar \(\mathcal N=2\) vector model with \(6N\) chiral fields and \(\mathcal W\propto Y\sum_{A=1}^{6N}Z_A^2\). Its standard CFT interpretation and chiral-ring relation are discussed in [Chester–Iliesiu–Pufu–Yacoby, arXiv:1511.07552, equations 1.2 and 2.1](https://arxiv.org/abs/1511.07552).

The matrix anomalous-dimension formulas give a useful internal calibration at this point:

\[
\widehat\gamma_{z_1}=\widehat\gamma_{z_2}=\widehat\gamma_{z_3}=\frac23,
\qquad \widehat\gamma_X=-\frac43.
\]

They satisfy the \(\mathcal N=2\) superpotential constraint \(\Delta_Y+2\Delta_Z=2\). The original charge assignment is a flavor circle inside the enlarged symmetry, with \(Y\) of charge \(-4\).

There is also a holomorphic flat axis \(Y=z_1=z_2=0\), with a charge-three \(z_3\) unrestricted. Its powers survive in the chiral ring. Their leading large-\(N\) slope is \(\Delta_Z/3\to1/6\), below the critical-field slope \(\Delta_X/4\to1/4\). Thus the fully gapped local critical-field branch is not the leading projected minimum at this source-free point. The exact chiral powers further show why flowing to this calibration root would not retain an unprotected positive inverse-charge correction.

## Consequence for the repaired seed

Finite quartics are essential in both charge channels. They can remove the charge-two spectator and alter the charged branch and its competing axes, and they generally break the charge-four source-free \(\mathcal N=2\) structure. The full matrix residual and gap must therefore be evaluated at the same nonzero quartic RG root. The formulas here provide exact endpoint and orientation checks for that search, without implying that a nearby repaired seed reaches a suitable root.
