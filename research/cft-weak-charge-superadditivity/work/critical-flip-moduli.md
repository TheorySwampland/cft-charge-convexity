# Full source matching in the charge-\((1,2,3)\) chart

Status: a reusable fixed-chart gap and auxiliary solver, applied to the supplied \(M=30\) positive seeds and two explicit algebraic-coupling perturbations, 2026-11-15. No RG root search was performed. The supplied charts have large nonzero beta residuals and are not fixed points.

[critical_flip_moduli.py](critical_flip_moduli.py) extends the earlier [critical moduli solver](critical_moduli.py) and [auxiliary matching](critical_auxiliary_matching.py) to the symmetry-complete 42-bilinear model. The flat-gap ansatz has 12 real coordinates, while the fluctuation and auxiliary calculation retains all 40 active source directions at these examples. The numerical results are in [critical-flip-moduli-M30.json](critical-flip-moduli-M30.json).

## Basis and source normalization

Let \(E_I\), \(I=1,\ldots,21\), be the real symmetric \(6\times6\) basis of [critical_sign_resonance.py](critical_sign_resonance.py), with

\[
\operatorname{Tr}(E_IE_J)=\delta_{IJ}.
\]

The RG basis uses \(T_I=\sqrt2E_I\), independently in the two parity blocks, so its 42 elements obey \(\operatorname{Tr}(T_IT_J)/2=\delta_{IJ}\). Write \(B_{\rm o}\) and \(B_{\rm e}\) for the orthonormal embeddings

\[
B_{\rm o}v=\frac{(v,-v)}{\sqrt2},\qquad
B_{\rm e}v=\frac{(v,v)}{\sqrt2}.
\]

For a native single-copy mass \(H_{\rm native}=\sum_Iy_IE_I\), its paired physical mass is represented by

\[
\sigma=B_{\rm o}y,\qquad
M=\sum_I\sigma_IT_I
=\operatorname{diag}(H_{\rm native},-H_{\rm native}).
\tag{1}
\]

Thus the native odd-coordinate vector \(y\) is unchanged. Inserting \(y\) separately in each normalized parity block without the \(1/\sqrt2\) would introduce an erroneous mass rescaling.

For the supplied native coupling \(\widehat K\) and flip row \(\ell\) in the charged multiplicity space, set

\[
u=\frac{\widehat K^{-1}\ell}
{\|\widehat K^{-1}\ell\|},\qquad
P=U_RU_R^T+U_IU_I^T,
\]

where \(U_R=B_{\rm o}u_R\) and \(U_I=B_{\rm o}u_I\) insert the real and imaginary critical directions. The finite quartic chart is

\[
G_{\rm bare}
=-\pi\operatorname{diag}(\widehat K^{-1},-\widehat K^{-1}),
\qquad
G_0=(I-P)G_{\rm bare}(I-P).
\tag{2}
\]

This construction uses the \(M=30\) data explicitly, rather than the older seed loaded by default in the RG module. The aligned \(M=30\) critical amplitude is

\[
\rho_0=u^Ty=126.79820914901654.
\]

To impose unit critical amplitude, divide \(y\), \(\sigma\), and the physical mass by \(\rho_0\). The coupling \(G_0\) stays fixed. The original flip-row pairing \(\ell^Ty\) differs from \(\rho_0\): the chart critical source is the direction \(\widehat K^{-1}\ell\), not \(\ell\).

The physical generator remains

\[
J_6=\operatorname{diag}(J_2,2J_2,3J_2),
\qquad
J_2=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad J_{12}=\operatorname{diag}(J_6,J_6).
\tag{3}
\]

The condensate's charge gcd is two, but the physical heavy charges are still \(1,2,3\). No division of \(J\) by two is made, and \(N\) counts heavy vectors per parity copy.

## Twelve-coordinate gap equation

Select the three neutral labels and the real component of every nonzero-charge bilinear. These 12 labels, in the module's order, are

\[
(n_1,n_2,n_3,\mathrm{diff12}_R,\mathrm{diff23}_R,
\mathrm{self1}_R,\mathrm{diff13}_R,\mathrm{sum12}_R,
\mathrm{self2}_R,\mathrm{sum13}_R,\mathrm{sum23}_R,
\mathrm{self3}_R).
\]

Restrict the embeddings to these columns and write

\[
H(h)=\sum_{a=1}^{12}h_aT_a,\qquad
M(h)=\frac1{\sqrt2}\operatorname{diag}(H(h),-H(h)).
\]

The leading Hubbard potential in the ambient active space is

\[
\frac{W_{\rm eff}}N
=-\frac14\sigma^TG_0^+\sigma
-\frac{\operatorname{Tr}M|M|}{16\pi}.
\tag{4}
\]

The allowed ambient source is in \(\operatorname{Im}G_0+\operatorname{Im}P\). With unit real critical source \(k=B_{\rm o}^TU_R\), define

\[
C=B_{\rm o}^TG_0B_{\rm e},\qquad
a_a(h)=\operatorname{Tr}(T_a|H(h)|).
\]

The reduced gap equation is

\[
\boxed{h-k+\frac{C\,a(h)}{4\pi}=0.}
\tag{5}
\]

For the paired physical mass, its ambient tadpole is \(w=B_{\rm e}a\). Equation (5) therefore agrees with the complete equation

\[
\sigma-U_R+\frac{G_0w}{4\pi}=0,\qquad Pw=0.
\tag{6}
\]

The second equation vanishes identically in the parity-preserving ansatz, but is still evaluated numerically in the output.

If \(\lambda_i\) are the eigenvalues of \(H\), the derivative of its absolute value uses the divided difference

\[
d_{ij}=
\begin{cases}
\dfrac{|\lambda_i|-|\lambda_j|}{\lambda_i-\lambda_j},
&\lambda_i\ne\lambda_j,\\
\operatorname{sgn}\lambda_i,&\lambda_i=\lambda_j\ne0.
\end{cases}
\]

Rotating \(T_a\) into that eigenbasis gives

\[
\partial_ba_a
=\sum_{ij}(T_a)_{ij}(T_b)_{ij}d_{ij},
\qquad
D_h(\text{gap})=I+\frac C{4\pi}D_ha.
\tag{7}
\]

The script supplies this Jacobian to one bounded local least-squares solve at each given chart. It neither varies the quartic couplings to solve their beta function nor searches randomly for additional gap branches. A failed local solve would establish only failure of that specified bounded attempt.

## All active source directions

The active space is built from the numerical range of \(G_0\), together with both columns \(U_R,U_I\). At the examples,

\[
\operatorname{rank}G_0=38,\qquad
\dim\mathcal S=40.
\]

For the native flip construction, equivalently

\[
\mathcal S=\operatorname{Im}B_{\rm o}
\oplus B_{\rm e}\ker\ell,
\]

including both phase components of the flip constraint. The excluded two directions are even flip-row directions. They are not the odd critical directions \(U_R,U_I\).

Let \(A\) be an orthonormal frame for \(\mathcal S\), and let \(\mathcal T_\alpha=\sum_IA_{I\alpha}T_I\). In the full signed mass eigenbasis, define

\[
D_{\alpha\beta}
=\sum_{ij}(\mathcal T_\alpha)_{ij}
(\mathcal T_\beta)_{ij}d_{ij}.
\]

The matrix used for leading auxiliary stationarity is

\[
\boxed{\mathcal M=4\pi\partial^2(W_{\rm eff}/N)
=-2\pi A^TG_0^+A-\frac12D.}
\tag{8}
\]

It is calculated on every active direction, including those outside the 12-coordinate gap ansatz. The examples have two zero eigenvalues and 38 normal eigenvalues. The zero eigenspace is the loop-corrected radial and circle tangent; it is generally not \(\operatorname{Im}P\). The code does not assume a symmetric native coupling block after a general chart perturbation.

The factor in (8) also explains a normalization comparison. Its minimum normal eigenvalue at the aligned seed is \(0.0260214052\), twice the native \(0.0130107026\) reported in [the seed note](critical-flip-seed.md). This is the expected change from the native \(\operatorname{Tr}E_IE_J=\delta_{IJ}\) convention, not a changed branch.

## Stationary auxiliary and inverse-charge coefficient

Let \(m_i=|\lambda_i|\), \(J\) be the physical generator in the mass eigenbasis, and define

\[
K=[J,M],\qquad X_{ij}=\frac{K_{ij}}{m_i+m_j},
\qquad
T=\sum_im_i,\qquad
G=\frac14\sum_{ij}\frac{K_{ij}^2}{m_i+m_j}.
\]

The radial stationarity equation sets

\[
\mu^2=\frac{T}{8G}.
\tag{9}
\]

The cylinder shape gradient uses

\[
\nabla_MG
=\frac12\left([X,J]-D_{\lvert M\rvert}[X^2]\right),
\qquad
g_\alpha
=\operatorname{Tr}\mathcal T_\alpha
\left(\frac{\operatorname{sgn}M}{8}-\mu^2\nabla_MG\right).
\]

Solve \(\mathcal MF_\perp=-g\) on the normal eigenspace. The full inverse-mass polynomial is

\[
B(F)=B_0+\ell^TF-F^T\mathcal QF,
\qquad
\mathcal Q_{\alpha\beta}
=\frac14\sum_{ij}
\frac{(\mathcal T_\alpha)_{ij}(\mathcal T_\beta)_{ij}}{m_i+m_j}.
\tag{10}
\]

The linear functional \(\ell\) is evaluated with the general matrix formula already derived in [critical auxiliary matching](critical_auxiliary_matching.py). The zero-source \(B_0\) is obtained from the existing arbitrary six-mass determinant helper in [critical_sign_resonance.py](critical_sign_resonance.py), evaluated on one parity block and doubled. This algebraic divided-difference computation performs no momentum quadrature.

For an orthonormal kernel frame \(Z\), the remaining auxiliary coordinates obey

\[
2Z^T\mathcal QZ\,f
=Z^T(\ell-2\mathcal QF_\perp),
\qquad F=F_\perp+Zf.
\tag{11}
\]

Both normal stationarity and (11) are checked on the final auxiliary. With physical charge normalization (3),

\[
Q=2N\Lambda G\mu,\qquad
\Delta_{\rm branch}(Q)=\mu Q+\frac{N^2}{Q}\,b_*+\cdots,
\qquad
\boxed{b_*=2G\mu B.}
\tag{12}
\]

Rescaling the unit mass by \(1/\rho_0\) sends \(T,G\) to \(T/\rho_0,G/\rho_0\) and \(B\) to \(\rho_0B\). The coefficient \(b_*\) is invariant.

## Result at the supplied seed

| Chart | Minimum physical mass at unit source | Minimum normal eigenvalue of (8) | \(b_*\) | Full hatted beta residual |
| --- | ---: | ---: | ---: | ---: |
| \(M=30\), aligned | \(0.00709789204\) | \(0.0260214052\) | \(1.11450220370662\) | \(22489.6739085\) |
| \(M=30\), simple | \(0.00707678362\) | \(0.0254311647\) | \(1.11441196339499\) | \(22529.9059717\) |
| Aligned, algebraic perturbation | \(0.00709789204\) | \(0.0260214052\) | \(1.11450220361961\) | \(22489.6739085\) |
| Simple, algebraic perturbation | \(0.00707678362\) | \(0.0254311647\) | \(1.11441196315021\) | \(22529.9059717\) |

All four examples have 40 active directions and exactly two Hessian eigenvalues below the stated \(10^{-8}\) null threshold. The unperturbed matching agrees with the exported native \(b_*\) to about \(5\times10^{-16}\). Across the four records, reduced/full gap residuals are below \(4\times10^{-15}\), leading shape residuals are below \(4\times10^{-15}\), and tangent auxiliary residuals are below \(2\times10^{-17}\).

The original seed has \(\mu^2=1/12\). The rational perturbations shift it by approximately \(10^{-14}\), as recorded numerically. These decimal agreements do not amount to exact identities for the perturbed charts.

The hatted beta is the one implemented in [critical_flip_running.py](critical_flip_running.py), with \(\widehat\beta=\pi^2N\beta\). Its displayed full residual includes the finite matrix, critical-projector motion, and generated inverse-mass component. Each of these four supplied points was evaluated once. Their residuals are large, and none is claimed to be a fixed point.

## Exact algebraic prescription

For each finite chart coordinate, the script chooses its rational approximation with denominator at most \(10^6\), using the standard continued-fraction best-approximation prescription. It separately approximates the two components of the original unit critical direction by rationals with the same denominator bound and normalizes that rational pair. It does not round the angle and then take trigonometric functions of a rational angle.

For the aligned example the exact critical-direction ratio is

\[
r=-\frac{26569311260}{243616890369},
\qquad
u=\frac{(1,r)}{\sqrt{1+r^2}}.
\tag{13}
\]

For the simple example it is

\[
r=-\frac{24503332510}{285709100149},
\qquad
u=\frac{(1,r)}{\sqrt{1+r^2}}.
\tag{14}
\]

All 22 exact rational finite coordinates are recorded as fractions in the JSON, together with the rational pair before normalization. The orthogonal direction is \((-u_2,u_1)\), so the full matrix \(G_0\) constructed by the chart has algebraic entries. A floating-point angle is used only to call the existing numerical chart API; equations (13)–(14) and the saved rational coordinates define the intended exact couplings.

The two perturbation norms in the numerical chart are \(1.38\times10^{-11}\) and \(8.98\times10^{-12}\). This is a concrete local algebraic-coupling realization of the positive planar matching, not a claim that the fixed-point equations admit algebraic solutions. The numerical evaluations are not interval-certified sign proofs.

## Reproduction and interface

Run the supplied examples and their exact rational prescriptions with

    uv run research/cft-weak-charge-superadditivity/work/critical_flip_moduli.py --choice both --rational --beta-diagnostic

The reusable entry point is

    analyze_chart(parameters23, charge=2, initial_h=None, digits=70,
                  bound=300., max_nfev=400)

It returns the gap solve, physical mass spectrum, full active Hessian spectrum, and stationary auxiliary matching. It accepts charge-two or charge-four critical charts through the existing RG module. The numerical finite-rank and kernel thresholds are explicit in the implementation; branches with mass zero or a kernel other than the expected two directions are rejected for this gapped matching step. The determinant helper requires distinct absolute masses within one block.

Gap and auxiliary solves use double precision. Only the zero-source divided differences use 70-digit arithmetic; additional printed digits are not additional precision in the input root. The exported \(M=30\) construction provides the normalization calibration for this new code. No old artifact was overwritten.

This result supplies the physical branch calculation needed after a future accepted RG root or along a specified RG trajectory. It does not establish global branch dominance, finite-\(N\) conformality, anomaly-free symmetry implementation, or a charge-minimum counterexample.
