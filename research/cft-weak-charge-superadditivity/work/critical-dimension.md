# Critical operator dimension and local continuation

The same dressed supergraphs that produced the critical beta function give a Hubbard anomalous-dimension matrix at a fixed point. At the nonzero root labeled trial 5, the two charge-two, \(CT\)-even scalar primaries have dimensions

\[
\boxed{\Delta_- =1-\frac{8.457935848}{\pi^2N}+O(N^{-2}),\qquad
\Delta_+=1+\frac{5.450702713}{\pi^2N}+O(N^{-2}).}
\]

The original critical charged field is not by itself a scaling eigenoperator: it mixes with a finite Hubbard channel of the same charge and discrete symmetry. This is a concrete finite-\(N\) correction to the leading mass-coordinate description. It does not obstruct a locally two-dimensional moduli branch. The parity and Hessian argument in [critical symmetry](critical-symmetry.md) supplies a local protection criterion stronger than assuming that a leading flat ansatz remains flat.

These results use the derived leading-\(1/N\) resummation and the numerical fixed point in [critical fixed point](critical-fixed-point.md). Both remain research results pending external review. No finite-\(N\) CFT existence proof or global charge-spectrum conclusion is claimed.

## Hubbard anomalous matrix

Use the conventions and twenty-channel basis of [noncommuting running](noncommuting-running.md). At a critical zero, let \(P\) be the charged critical projector, \(G_0=QG_0Q\) the finite quartic representative, and \(\Pi\) the orthogonal projector onto the active auxiliary space

\[
\mathcal A=\operatorname{Im}G_0\oplus\operatorname{Im}P.
\]

The inverse \(G_0^+\) below is the inverse on \(\operatorname{Im}G_0\), extended by zero. Define

\[
A=32G_0(G_0^2+16I)^{-1},\qquad
B=8G_0^2(G_0^2+16I)^{-1}+8P,
\]

\[
E=\mathcal R(B,I),\quad K=\mathcal R(A,B),\quad
H=\mathcal R(A,A)-\mathcal R(B,B),\quad M=E+\frac18H.
\]

All anomalous matrices are hatted, \(\widehat\Gamma=\pi^2N\Gamma\). The result for the Hubbard bottom scalars is

\[
\boxed{\widehat\Gamma_\sigma=-\Pi\big(M+KG_0^+\big)\Pi.}
\]

Its eigenvalues correct the leading dimension one. In general this real matrix is not symmetric in the original Hubbard coordinates. Its nonlocal two-point metric is proportional to \(B\) restricted to \(\mathcal A\); that restriction is positive. At a fixed point the matrix satisfies

\[
\widehat\Gamma_\sigma B=B\widehat\Gamma_\sigma^T.
\]

Consequently \(B^{-1/2}\widehat\Gamma_\sigma B^{1/2}\) is symmetric on the active space. Left eigenvectors of \(\widehat\Gamma_\sigma\), normalized with \(B\), define the scaling primaries. Zero directions of \(G_0\) outside \(P\) are not auxiliary fields and must be removed before diagonalization; otherwise spurious zero anomalous dimensions appear.

### Supergraph derivation

The relevant source construction is the mixed Hubbard–vector correlator, not a product of vector dimensions. The singlet two-point and mixed three-point graph organization is described in [Aharony–Sharon, arXiv:1905.07146, section 3.2.1 and Appendix B](https://arxiv.org/pdf/1905.07146). Retaining the noncommuting flavor contractions, put \(z=D^2/|p|\), \(z^2=-1\), and \(\mathcal C=A+zB\). Its active-space inverse is

\[
\mathcal C^{-1}=\frac12G_0^+-\frac z8\Pi.
\]

The two closed-loop topologies contributing to the Hubbard two-point function combine into

\[
L_{ab}=\mathcal C F\mathcal C,\qquad F=\frac1{16}K-\frac z4M.
\]

The one open-vector end in the mixed correlator, including its external vector anomalous dimensions, contributes \(\mathcal C U\), where

\[
U=-M-\frac z4K.
\]

At a fixed point the mixed Callan–Symanzik equation therefore reads

\[
\widehat\Gamma_\sigma\mathcal C+\mathcal C F\mathcal C+\mathcal C U=0.
\]

Solving it gives \(\widehat\Gamma_\sigma=-\mathcal C F-\mathcal C U\mathcal C^{-1}\). Substituting the inverse above, the terms proportional to \(z\) vanish by the critical beta-zero equations, and the real remainder is the boxed expression. This cancellation also tests whether the beta zero is a zero of the full matrix flow rather than only a projection onto chosen couplings.

The Hubbard two-point Callan–Symanzik equation provides a separate nonlocal consistency relation:

\[
\widehat\Gamma_\sigma\mathcal C+
\mathcal C\widehat\Gamma_\sigma^T+L_{ab}=-2K.
\]

The right-hand side is a momentum-independent contact term. Its nonlocal \(z\) component vanishes. It must not be misinterpreted as an anomalous dimension or an extra forbidden critical mass. In particular \(PKP=0\) by the discrete symmetry.

For the commuting one-channel theory at its finite root \(g^2=48\), this formula gives \(\widehat\gamma_\sigma=-6\), agreeing with the bilinear dimension in equation 3.30 of the cited source. Its critical inverse-coupling boundary gives \(\widehat\gamma_\sigma=0\) at this order. In the present doubled charged model, the source-free mixed root \(R=2\) instead has the single active charged eigenvalue \(-14/3\). The difference is the noncommuting flavor contraction, not an identification with the neutral singlet model.

## Vector dimension

The dressed vector self-energy gives

\[
\boxed{\widehat\Gamma_V=\frac14\sum_{IJ}B_{IJ}T_IT_J.}
\]

This is the matrix version of equation 3.12 of the same source. The exact flavor and circle symmetries make it diagonal and constant on each real pair. At trial 5,

\[
\begin{aligned}
\Delta_\Psi&=\frac12+\frac{5.246293290}{\pi^2N}+O(N^{-2})
=\frac12+\frac{0.53156065}{N}+O(N^{-2}),\\
\Delta_\Chi&=\frac12+\frac{2.441520549}{\pi^2N}+O(N^{-2})
=\frac12+\frac{0.24737775}{N}+O(N^{-2}).
\end{aligned}
\]

Both parity blocks have the same dimensions. The charged Hubbard corrections are respectively \(-0.85696807/N\) and \(+0.55227165/N\). All eighteen active Hubbard eigenvalues are real; the most negative hatted correction is approximately \(-8.480455492\). Thus no scalar unitarity violation appears at sufficiently large \(N\). These leading expansions do not justify extrapolating to small integer \(N\).

## Charged primary mixing

In the real, block-odd charge-two mass basis \((\sigma_{V_r,a},\sigma_{Z_r,a})\), the trial-5 anomalous matrix and two-point metric are

\[
\widehat\Gamma_{q=2,+}=\begin{pmatrix}
-12.951600730&5.003032750\\
-16.528731440&9.944367594
\end{pmatrix},\qquad
B_{q=2,+}=\begin{pmatrix}
4.417546777&3.973913312\\
3.973913312&3.591851164
\end{pmatrix}.
\]

The subscript \(+\) denotes \(CT\)-even scalar parity. The imaginary charged partners have the same spectrum by the circle symmetry. The metric eigenvalues are approximately \(0.0093979403\) and \(8\), both positive. One convenient pair of normalized primary rows is

\[
\mathcal O_-= -0.629658854\,\sigma_{V_r,a}
+0.171185302\,\sigma_{Z_r,a},\qquad
\mathcal O_+=-6.883166139\,\sigma_{V_r,a}
+7.663389800\,\sigma_{Z_r,a}.
\]

The normalization sets the nonlocal metric of these real components to the identity; an overall convention for their correlators remains. The original critical direction is nearly the right eigenvector of the negative anomalous eigenvalue, but only the diagonalized primary has a well-defined scaling dimension.

The charged mass coordinates of the gapped trial-5 branch are \((0.753814175,0.657295670)\). Both primaries have nonzero leading expectation values there, approximately \(-0.36212641\) and \(-0.15151527\) in this normalization. Two primary operators acquiring expectation values do not imply four real moduli: their expectation values are functions on the same two-dimensional vacuum family, and the full auxiliary Hessian still has only two zero modes.

## Mass law and moduli coordinate

At an exact conformal fixed point, a physical mass scale \(m\) along a vacuum ray has dimension one, while a primary expectation value \(v_\alpha\) has its full dimension \(\Delta_\alpha\). Consequently

\[
v_\alpha\propto m^{\Delta_\alpha},\qquad
m\propto |v_\alpha|^{1/\Delta_\alpha}
\]

whenever that primary has a nonzero expectation value. The leading relation between the Hubbard mass matrix and a single linearly scaling coordinate therefore requires logarithmic improvement at finite \(N\). In a fixed renormalization scheme the expectation-value vector scales as

\[
\sigma(m)=m\left[I+
\frac{\log(m/\mu)}{\pi^2N}\widehat\Gamma_\sigma+O(N^{-2}\log^2(m/\mu))\right]\sigma_0,
\]

with the usual interpretation as the expansion of a matrix power. At the trial-5 branch, the charged part of \(\widehat\Gamma_\sigma\sigma_0\) is approximately \((-6.47462846,-5.92320230)\), which is not parallel to its original charged mass vector. Thus maintaining all renormalized Hubbard-source ratios constant along the ray would be incorrect beyond leading order. This is operator mixing under dilatation, not running of the fixed-point couplings. Physical mass ratios can remain fixed after the vertex and propagator logarithms are included.

The locally canonical radial dilaton variable \(\rho\) has scale weight \(1/2\) in three dimensions, and its phase is dimensionless. A charged primary can restrict to \(C_\alpha\rho^{2\Delta_\alpha}e^{i\theta}\) on the moduli branch. This is compatible with different anomalous dimensions for primaries of the same charge. The two light fluctuations at a nonzero vacuum have the infrared free scalar dimension \(1/2\); that statement is distinct from the UV dimensions of the charged CFT primaries. Neither circle symmetry nor \(\mathcal N=1\) supersymmetry alone identifies the cone angle with the UV primary dimension.

## Local continuation constraint

The parity and anomaly calculation is recorded in [critical symmetry](critical-symmetry.md). Its decisive local statement uses the actually computed Hessian. The active eighteen-dimensional Hubbard space splits under \(CT\) into ten even and eight odd scalar coordinates. Writing them as \(x\in\mathbb R^{10}\) and \(y\in\mathbb R^8\), time reversal requires

\[
W(x,y)=y\cdot F(x)+O(y^3).
\]

At \(y=0\), supersymmetric stationarity is exactly \(F(x)=0\). The recorded rank-sixteen Hessian is equivalent to rank eight for \(DF\). Therefore a sufficiently small symmetry-preserving correction preserves a regular two-dimensional local supersymmetric locus. The effective superpotential on its two light fields vanishes by the circle and time-reversal symmetries. This excludes an independent perturbative superpotential-lifting coefficient once the local finite-\(N\) continuation and its gap are controlled.

The pure time-reversal and circle parity anomalies tested there are consistent with this light spectrum: the two modulus fermions match the nonzero \(CT\) index. An anomalous background response is not itself a violation of the flat-space selection rule. A full mixed-anomaly classification and a nonperturbative finite-\(N\) construction have not been established.

The outstanding completion question is thus control of the fixed point and its local gapped neighborhood at finite integer \(N\), rather than a missing leading anomalous dimension or an allowed local radiative superpotential on this branch. Global competing branches, the fixed-charge sphere spectrum, and uniform asymptotics of its projected minimum remain separate requirements.

## Reproduction

Run

```sh
uv run research/cft-weak-charge-superadditivity/work/critical_dimension.py
```

The script reads the existing RG-root data and evaluates the source-free root and the trial-5 sign pair. It performs no beta-function or gap search. [critical-dimension.json](critical-dimension.json) retains the vector dimensions, complete active Hubbard spectrum, charged primary rows, and Ward residuals. At trial 5, the nonlocal two-point residual is approximately \(6.1\times10^{-12}\), the mixed-correlator locality residual is \(2.9\times10^{-12}\), and the metric self-adjointness residual is \(1.2\times10^{-12}\).
