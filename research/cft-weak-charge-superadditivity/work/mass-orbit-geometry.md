# Mass rotation and the induced cone metric

Status: spectral identities and an induced-metric deduction, pending external review. A mass winding cannot be held fixed while selecting its critically induced helical frequency independently. In the simplest purely induced paired sector, every winding gives the cancellation frequency \(\nu=1/2\). A canonical metric contribution can change that conclusion, as in the local winding model; no universal CFT exclusion follows.

## Trace-norm identity

Let \(H\) be a real symmetric invertible mass matrix and let \(J^T=-J\). The angular orbit

\[
H(\theta)=e^{\theta J}He^{-\theta J}
\]

has constant trace norm \(T=\operatorname{tr}|H|\). In an orthonormal eigenbasis write \(h_i\) for its signed eigenvalues and \(m_i=|h_i|>0\). Define the nonnegative opposite-sign part of the angular spectral kernel by

\[
L_{\rm opp}=\sum_{\substack{i<j\\h_ih_j<0}}
\frac{(h_i-h_j)^2J_{ij}^2}{m_i+m_j}.
\]

The second derivative of the trace norm is

\[
0=\frac{d^2T}{d\theta^2}
=\operatorname{tr}\bigl(\operatorname{sign}H\,H''\bigr)
+\sum_{i\ne j}
\frac{\operatorname{sign}h_i-\operatorname{sign}h_j}{h_i-h_j}
|H'_{ij}|^2.
\]

The divided difference vanishes for equal mass signs. For opposite signs it is \(2/(m_i+m_j)\), while \(H'_{ij}=(h_j-h_i)J_{ij}\). Combining both orderings of each pair gives the exact identity

\[
\boxed{4L_{\rm opp}
=-\operatorname{tr}\bigl(\operatorname{sign}H\,[J,[J,H]]\bigr).}
\]

Coincident nonzero eigenvalues cause no problem; the trace norm is smooth in any chamber separated from zero and the divided differences have their continuous limits.

For a polynomial linear mass matrix

\[
H=YT_Y+R T_1,\qquad
[J,T_Y]=0,\quad [J,T_1]=T_2,\quad[J,T_2]=-T_1,
\]

one has \([J,[J,H]]=-H+YT_Y\). Therefore

\[
\boxed{4L_{\rm opp}=T-Y\partial_YT.}
\]

At \(Y=0\), the opposite-sign contribution is exactly \(T/4\). This explains one part of the source-free cone coefficient in [matrix sign](matrix-sign.md). The same-sign spectral kernel can still contribute, and this identity alone is not an upper bound on the full cone coefficient or a sign theorem for the inverse-charge term.

## Pure winding pair

Suppose instead a mass orbit is a single angular harmonic of integer winding \(n\), so \(H''=-n^2H\). Then

\[
L_{\rm opp}=\frac{n^2T}{4}.
\]

For a two-real-field signed pair \(\pm M\) there are no same-sign transitions. Its rotation generator has magnitude \(n/2\), because the symmetric mass matrix rotates through twice the eigenframe angle.

When the entire two-derivative modulus metric is induced by this gapped supersymmetric pair, its local quadratic action is proportional to

\[
\Gamma_2=\frac1{16\pi M}
\left[(\partial M)^2+M^2n^2(\partial\theta)^2\right].
\]

This is the paired-mass bubble matching used in the nonlinear winding analysis. Equivalently, the spectral construction of the critical metric gives \(c_{\rm cone}=L/T\). Setting \(\rho^2=M/(2\pi)\) puts the displayed kinetic term in the form

\[
\frac12(\partial\rho)^2
+\frac12\rho^2\frac{n^2}{4}(\partial\theta)^2,
\qquad c_{\rm cone}=\frac{n^2}{4}.
\]

The conformal helix on the unit three-dimensional cylinder then has

\[
\mu_\theta=\frac1{2\sqrt{c_{\rm cone}}}=\frac1{|n|},
\qquad
\nu=\frac{|n|}{2}\mu_\theta=\frac12.
\]

The paired determinant's inverse-mass coefficient consequently vanishes:

\[
-\frac{(4\nu^2-1)(4\nu^2-3)}{192M}=0.
\]

Thus a larger winding does not by itself retain the positive coefficient when the same massive sector entirely determines the light metric. This is a local induced-metric statement, not an assertion of global extra supersymmetry, a protected operator tower, or a conformal vacuum.

## Finite canonical contribution

The positive local model has an additional canonical kinetic term for \(\Phi=r e^{i\theta}\), with \(M=2gr^2\). For a single heavy pair, adding the displayed induced term gives at one loop

\[
Z_r=1+\frac g\pi,
\qquad
Z_\theta=1+\frac{n^2g}{4\pi},
\qquad
c_{\rm cone}=\frac{Z_\theta}{Z_r}.
\]

Its eigenframe frequency, evaluated using this matched two-derivative action, is

\[
\nu^2=\frac{n^2}{16}
\frac{1+g/\pi}{1+n^2g/(4\pi)}.
\]

For \(n=3\) and positive finite \(g\), this lies between \(1/4\) and \(9/16\), inside the positive interval of the paired inverse-mass kernel. At weak coupling the metric shift is higher order relative to the leading \(1/g\) coefficient, so this does not remove the local positive matching result. Sending \(g\) to infinity in a one-loop formula is not a controlled statement about the full theory; it only exhibits the purely induced limiting normalization.

For several independent gapped pairs of the same winding, their metric contributions add. Whether a bare kinetic contribution survives at a critical fixed point is a property of the ultraviolet completion and its scaling variables. Treating a dimension-one Hubbard coordinate as a canonical dimension-one-half modulus, or deleting a genuine canonical contribution without an RG argument, would interchange distinct theories.

## Remaining use

The trace identity is exact for the stated mass orbit and can constrain attempts to generalize the source-free sign proof. The induced-pair cancellation explains a recurrent failure of proposed winding completions. It leaves both the finite-canonical local mechanism and the sourced many-field critical problem open, and must be combined with branch dominance, RG closure and full spectral matching before addressing the conjecture.
