# General auxiliary matrix and matching at a coupled critical branch

The inverse-mass coefficient is now available for an arbitrary real symmetric scalar shift, including shifts that do not commute with the signed fermion mass matrix. Its source dependence is a finite concave quadratic form. Combining that form with the full Hubbard Hessian gives a consistent normal and tangent auxiliary saddle.

At the gapped two-modulus branch of the nonzero RG candidate saved as trial 5, this calculation gives \(B_{\mathrm{full}}\simeq-41.8147853\), corresponding to an inverse-charge coefficient \(-79.9682716\,N^2\) at leading large \(N\). This is a local branch calculation, not a proof of global charge-sector dominance or a finite-\(N\) CFT construction.

## Arbitrary symmetric shift

Let \(H\) be the dimensionless signed heavy Hessian, with nonzero eigenvalues \(h_i\), and work in its orthonormal eigenbasis. Define \(m_i=|h_i|>0\). Let \(A=\mu J\) be the real antisymmetric rotating-frame connection. An arbitrary real symmetric shift \(D\) enters the scalar mass-squared matrix as

\[
\Lambda^2H^2+D,
\]

in the convention where the conformal curvature contribution is already included by the scalar momentum \(p=\ell+1/2\). The fermion masses and connection are held fixed when varying \(D\).

Write \(B_0=B(D=0)\), including both scalar and fermion determinants. Then

\[
\boxed{
B(D)=B_0+\sum_{i,j}L_{ij}D_{ij}
-\frac14\sum_{i,j}\frac{D_{ij}^2}{m_i+m_j},
}
\]

where all indices are summed, so an independent off-diagonal entry is counted twice. The symmetric linear coefficient is

\[
\boxed{
L_{ij}=\frac{\delta_{ij}}{48m_i}
+\sum_k
\frac{A_{ik}A_{kj}
\left[m_im_j+m_k(m_i+m_j)-3m_k^2\right]}
{6(m_i+m_j)(m_i+m_k)(m_j+m_k)}.
}
\]

No commutativity condition on \(D,H,A\) is imposed.

### Derivation

With \(R=(q^2+H^2)^{-1}\), the scalar Euclidean log determinant contains the second-order vertex \(A^2+D\). The change of its fourth-order continuum term is

\[
\frac1\pi\int_0^\infty dq\,q^2
\left[
-\operatorname{tr}(RA^2RD)
-\frac12\operatorname{tr}(RDRD)
+\frac43q^2\operatorname{tr}(RARARD)
\right].
\]

The scalar second endpoint adds \(\sum_iD_{ii}/(48m_i)\); the fermion determinant does not change. The needed integrals are

\[
\begin{aligned}
\frac1\pi\int_0^\infty
\frac{dq\,q^2}{(q^2+m_i^2)(q^2+m_j^2)}
&=\frac1{2(m_i+m_j)},\\
\frac1\pi\int_0^\infty
\frac{dq\,q^4}
{(q^2+m_i^2)(q^2+m_k^2)(q^2+m_j^2)}
&=\frac{m_im_k+m_im_j+m_km_j}
{2(m_i+m_k)(m_i+m_j)(m_k+m_j)}.
\end{aligned}
\]

These are the two- and three-node divided-difference kernels used in [sourced-matrix-sign.md](sourced-matrix-sign.md). Combining them gives the displayed \(L\) and quadratic term.

For \(D=F I\), summing the diagonal entries reproduces the earlier common-source formula. For a genuinely off-diagonal example, take absolute masses \((1,2,3)\) and

\[
A=\begin{pmatrix}
0&-1/2&0\\
1/2&0&-1/3\\
0&1/3&0
\end{pmatrix}.
\]

Then \(L_{13}=-1/2160\). A shift with only \(D_{13}=D_{31}=d_{13}\) changes the coefficient by

\[
\delta B=-\frac{d_{13}}{1080}-\frac{d_{13}^2}{8}.
\]

Thus discarding the off-diagonal shift can miss a linear contribution, not merely a negative square.

## Auxiliary basis and constrained stationarity

Let the allowed shifts be \(D=\sum_I F^I T_I\), where the real symmetric matrices \(T_I\) are expressed in the same mass basis. Define

\[
\ell_I=\sum_{ij}L_{ij}(T_I)_{ij},\qquad
\mathcal Q_{IJ}
=\frac14\sum_{ij}
\frac{(T_I)_{ij}(T_J)_{ij}}{m_i+m_j}.
\]

Then

\[
B(F)=B_0+\ell^TF-F^T\mathcal QF.
\]

The matrix \(\mathcal Q\) is positive definite on an independent shift basis. A dependent basis must first be reduced. If every symmetric \(D\) were freely variable, the stationary value would be

\[
(D_*)_{ij}=2(m_i+m_j)L_{ij},
\]

and completing the square would give

\[
B(D)=B_0+\sum_{ij}(m_i+m_j)L_{ij}^2
-\frac14\sum_{ij}
\frac{[D_{ij}-2(m_i+m_j)L_{ij}]^2}{m_i+m_j}.
\]

This unconstrained maximum is not the physical saddle in general: the leading critical mass and shape equations already constrain the auxiliaries.

The exact module [matrix_auxiliary.py](matrix_auxiliary.py) supplies \(L\), \(\ell,\mathcal Q\), the unconstrained stationary shift, and stationarity under linear constraints \(CF=b\). Its convention is

\[
2\mathcal QF+C^T\lambda=\ell,\qquad CF=b.
\]

The module executed symbolic common-source, off-diagonal, and constrained-stationarity checks without numerical quadrature.

## Hubbard gap and cylinder equation

Consider active real singlet coordinates \(\sigma^I\), with

\[
H(\sigma)=\sum_I\sigma^I T_I,\qquad
\frac{W_{\mathrm{tree}}}{N}
=\frac12\sigma^I\mathcal K_{IJ}\sigma^J.
\]

The leading flat-space effective superpotential in the same subtraction convention as the earlier critical calculations is

\[
\frac{W_{\mathrm{eff}}}{N}
=\frac12\sigma^T\mathcal K\sigma
-\frac1{16\pi}\operatorname{tr}H|H|.
\]

Set \(\sigma=\Lambda y\), and denote the dimensionless mass matrix by \(H(y)\). With the unit-sphere volume \(4\pi\) included, define

\[
g_I(y)=4\pi\mathcal K_{IJ}y^J
-\frac12\operatorname{tr}(T_I|H|).
\]

The flat branch satisfies \(g_I=0\). Define the scalar term

\[
V_0(y,\mu)=\frac{T(y)}8-\mu^2G(y),
\qquad T=\operatorname{tr}|H|.
\]

The leading cylinder Routhian is

\[
\frac{\Omega_{\mathrm{lead}}}{N}
=\Lambda\left[V_0(y,\mu)+F^Ig_I(y)\right].
\]

Its shape equation is

\[
\boxed{\mathcal M F=-\nabla_yV_0,\qquad
\mathcal M_{IJ}=\partial_Jg_I
=4\pi\mathcal K_{IJ}
-\frac12\sum_{ij}(T_I)_{ij}(T_J)_{ji}\,\eta_{ij},}
\]

\[
\eta_{ij}=
\begin{cases}
\dfrac{|h_i|-|h_j|}{h_i-h_j},&h_i\ne h_j,\\[6pt]
\operatorname{sgn}h_i,&h_i=h_j.
\end{cases}
\]

The symmetric matrix \(\mathcal M\) is \(4\pi\) times the flat superpotential Hessian. On a smooth moduli branch it has a kernel. Its radial solvability condition is \(V_0=0\), which fixes \(\mu\); any additional tangent solvability conditions select the appropriate helical branch.

### Analytic angular gradient

The shape gradient needs no numerical finite difference. Set \(S=|H|\), \(K=[J,H]\), and solve the Sylvester equation

\[
SX+XS=K.
\]

Then

\[
G=\frac14\operatorname{tr}(KX),\qquad
\nabla_HG=
\frac12\left([X,J]-\mathcal D_{\mathrm{abs},H}[X^2]\right),
\]

where \((\mathcal D_{\mathrm{abs},H}[Z])_{ij}=\eta_{ij}Z_{ij}\) in the signed mass basis. This follows by differentiating the Sylvester equation and using its self-adjointness. Consequently

\[
(\nabla_yV_0)_I
=\operatorname{tr}T_I
\left[\frac{\operatorname{sgn}H}{8}-\mu^2\nabla_HG\right].
\]

### Tangent auxiliaries

Choose a normal solution \(F_\perp\) of \(\mathcal MF=-\nabla V_0\), and let the columns of \(Z\) span \(\ker\mathcal M\). Write \(F=F_\perp+Zf\). The next auxiliary equation, projected onto the kernel, is

\[
Z^T(\ell-2\mathcal QF)=0.
\]

Therefore

\[
\boxed{
f=\frac12(Z^T\mathcal QZ)^{-1}
Z^T(\ell-2\mathcal QF_\perp).
}
\]

Normal shifts of the leading saddle affect the energy only at the following order, because its leading functional is stationary. The resulting inverse-mass coefficient must include this tangent auxiliary solution if it is nonzero. The auxiliary extremum is a saddle of the full off-shell problem, not a minimization over physical states.

## Application to the nonzero critical RG candidate

Use the saved trial-5 root in [critical-fixed-point.json](critical-fixed-point.json) and its gapped branch in [critical-moduli.json](critical-moduli.json). No new beta-function solve or flat-gap search is performed. The branch construction and its limitations are described in [critical-moduli.md](critical-moduli.md).

The implementation is [critical_auxiliary_matching.py](critical_auxiliary_matching.py):

    uv run research/cft-weak-charge-superadditivity/work/critical_auxiliary_matching.py --trial 5

The full signed mass matrix is the actual eight-real-field matrix

\[
H_8=\operatorname{diag}(H_4,-H_4)/\sqrt2.
\]

The normalized twenty-channel bilinear basis is retained as an ambient space. At this root the finite quartic matrix \(G_0\) has rank sixteen. Together with the two charged critical directions this gives eighteen active Hubbard variables, rather than twenty freely adjustable auxiliaries. The tree matrix on that active space is \(\mathcal K=-G_0^+/2\), where \(G_0^+\) is the pseudoinverse on its finite nonzero channels. The full active flat Hessian has a two-dimensional kernel.

The computed leading quantities are

\[
T_{\mathrm{full}}=7.999490773367984,\qquad
G_{\mathrm{full}}=0.2286037438404750,
\]

\[
\mu_\theta=2.091435657399205,\qquad
\frac{\Delta_0}{Q}=\frac{\mu_\theta}{2}
=1.045717828699602.
\]

The factor \(1/2\) is fixed by the faithful physical charge convention: the critical angle is \(\theta=\arg\Phi\), and \(\Phi\) has charge two. It is not an adjustable charge rescaling.

Solving the normal equations and then the two tangent equations gives tangent auxiliary coordinates of order \(10^{-13}\). The full scalar shift is not proportional to the identity and does not commute with the mass matrix. Its eigenvalues are approximately

\[
-7.555797,\quad-4.519918,\quad
0.411038,\quad0.455618,
\]

each appearing twice by parity. Replacing this shift by its trace or by a common source would change the calculation.

The complete coefficient decomposes as follows:

| Contribution | All eight real vector fields |
| --- | --- |
| Zero-shift scalar and fermion determinant | \(-0.8293338893291\) |
| Linear auxiliary term | \(-0.9937069075116\) |
| Quadratic auxiliary term | \(-39.9917445054832\) |
| Total \(B_{\mathrm{full}}\) | \(-41.8147853023239\) |

The zero-shift constant uses the divided-difference evaluator, applied to one actual four-field block and doubled. The general shift terms use the full eight-field basis and all eighteen active auxiliaries. No momentum quadrature is used.

For \(N\) vector copies,

\[
Q=4N\Lambda G_{\mathrm{full}}\mu_\theta,
\]

so first-order stationary evaluation gives

\[
\Delta_{\mathrm{branch}}(Q)
=\frac{\mu_\theta Q}{2}
+\frac{4N^2G_{\mathrm{full}}\mu_\theta B_{\mathrm{full}}}{Q}
+\cdots
=1.0457178287\,Q
-\frac{79.9682716\,N^2}{Q}+\cdots.
\]

This is the leading large-\(N\) branch result. It does not assert the omitted finite-\(N\) corrections or an exact formula for \(\Delta_{\min}\).

### Evidence and scope

The leading auxiliary-shape residual is \(5.71\times10^{-14}\), the tangent solvability residual is \(2.73\times10^{-14}\), and the next-order tangent auxiliary residual is \(8.90\times10^{-16}\). The leading scale equation vanishes at the displayed numerical precision. The full shift matrix, auxiliary coordinates, residuals, and coefficient components are saved in [critical-auxiliary-trial-5.json](critical-auxiliary-trial-5.json).

The RG and gap inputs and the auxiliary linear solves use the saved double-precision numerical root. Only the divided-difference evaluation uses 80-digit arithmetic; its extra digits do not certify equally precise physical input. No interval enclosure or nonperturbative CFT construction is claimed.

All heavy masses are nonzero at this branch. The large-\(\Lambda\) limit must make their squared gaps dominate the finite auxiliary and rotation shifts. Normal singlet and light-field loops are subleading in the stated large-\(N\) counting. Global comparison with other flat or condensed branches, dominance of this helical saddle in the projected charge sector, finite-\(N\) continuation, and a uniform exact charge expansion remain separate requirements.
