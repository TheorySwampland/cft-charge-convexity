# Moduli fermions on a saturated Kähler helix

Status: a conditional quadratic-EFT result, pending external review. In the four-dimensional \(\mathcal N=1\) Kähler sigma model described below, a flavor helix produces a target-space chemical connection rather than a Lorentz-scalar fermion mass. The fermions contribute no charge-dependent logarithm. At a stable projected saddle saturating the scalar logarithmic bound, they have no folded levels and their charge-dependent Gaussian Casimir contribution vanishes as well. This does not fix finite matter-dependent four-derivative matching terms or establish a UV CFT.

## Assumption and cylinder convention

The low-energy fields are chiral multiplets parametrizing a smooth Kähler cone, with vanishing effective superpotential on this moduli patch. Additional massive fields have already been integrated out. The chosen compact circle is a holomorphic **flavor** isometry, commuting with the supercharges, the cone homothety and its Reeb action. There is no additional interacting massless sector in this calculation.

Use the ordinary Lorentzian unit cylinder

\[
ds^2=-dt^2+d\Omega_3^2
\]

obtained by the conformal map used in radial quantization. The background R-gauge field is zero; this is not the R-twisted Hamiltonian used for the supersymmetric index or supersymmetric Casimir energy. The component action is the conformally coupled sigma model. On a bosonic moduli background its leading chiral auxiliaries vanish, and no superpotential Hessian gives a fermion mass.

The scalar conformal potential has canonical mass \(m_4=1\). Weyl covariance gives the usual massless spinor kinetic operator on the cylinder; it does not add a Majorana mass proportional to the sphere curvature. Higher-derivative operators and anomaly-matching terms are outside this leading quadratic action. This convention is consistent with the general massless-fermion action and shifted towers in [Cuomo–Rastelli–Sharon, equations `eq:Sfermions` through `eq_EFT_fermions_disp_rel`](../input/arxiv-2406.19441v2/source/draft.tex).

An internal R-circle requires a separate treatment of the superpartners' R-charge shift relative to their scalar coordinates. The tangent flavor action used here cannot silently be substituted for that action.

## Covariant operator

Let \(z^i\) be the holomorphic moduli coordinates, \(g_{i\bar j}\) the Kähler metric, and \(\chi^i\) their left-handed Weyl fermions. Up to conventional overall signs, the quadratic action is

\[
S_\chi^{(2)}=
i\int d^4x\sqrt{-g_{\rm cyl}}\,
g_{i\bar j}(z)\,
\overline\chi^{\bar j}\bar\sigma^\mu
\left(\nabla_\mu^{\rm spin}\chi^i
+\Gamma^i{}_{mn}(z)\partial_\mu z^m\chi^n\right).
\]

The target-curvature four-fermion interaction does not enter this Gaussian operator. Let \(k\) generate the holomorphic flavor isometry, with flow \(\varphi_s\), and consider the homogeneous helix

\[
z(t)=\varphi_{\mu t}(z_0).
\]

Transport the target fermion frame by the isometry pushforward, writing \(\chi(t)=\varphi_{\mu t*}\eta(t)\). Isometry transport keeps its Hermitian metric constant. Covariant differentiation gives

\[
\nabla_t\chi
=\varphi_{\mu t*}\left(\partial_t\eta+\mu K\eta\right),
\qquad
K^i{}_j=\nabla_j k^i\big|_{z_0}.
\]

For example, extend the transported vector by \([k,\eta]=0\). Torsion freedom gives \(\nabla_k\eta=\nabla_\eta k\), which yields the extra matrix. Thus using only the bare charges \(\partial_jk^i\) would omit the target connection.

The Killing equation makes \(K\) anti-Hermitian after canonical normalization. Holomorphicity and \(\nabla J=0\) give \([K,J]=0\), so it acts within the holomorphic tangent bundle. A constant unitary transformation diagonalizes it:

\[
\mu K\longrightarrow i\operatorname{diag}(\nu_1,\ldots,\nu_s),
\qquad\nu_j\in\mathbb R.
\]

The full quadratic Weyl operator therefore consists of the massless sphere operator and the constant temporal connection \(i\nu_j\). These act on different tensor factors. There is no noncommuting signed mass matrix of the type studied in [massive-sector matching](massive-sector-matching.md).

## Spectrum and logarithm

The positive massless spinor levels on the unit \(S^3\) are

\[
p_\ell=\ell+\frac32,
\qquad d_\ell=(\ell+1)(\ell+2),
\qquad\ell=0,1,\ldots.
\]

For each Weyl field the particle and antiparticle excitation energies in the rotating generator are

\[
|p_\ell-\nu_j|,\qquad |p_\ell+\nu_j|.
\]

At high harmonic the shifts cancel exactly, rather than only through a finite asymptotic order. The chemical-dependent grand-vacuum contribution relative to the corresponding unshifted massless field is the finite sum

\[
\begin{aligned}
\delta\Omega_F
&=-\frac12\sum_{j,\ell}d_\ell
\left(|p_\ell-\nu_j|+|p_\ell+\nu_j|-2p_\ell\right)\\
&=-\sum_j\sum_{p_\ell<|\nu_j|}
d_\ell\left(|\nu_j|-p_\ell\right)\le0.
\end{aligned}
\]

Only finitely many levels can fold for fixed \(\nu_j=O(1)\). Consequently the massless moduli fermions give no \(\log\Lambda\), and hence no \(\log Q\), in this setting. Folded levels can contribute a nonpositive order-one grand-potential correction. Its fixed-charge first-order contribution is evaluated on the leading saddle, with the finite change of fermion charge included by the Legendre transform.

This termwise subtraction concerns the charge-dependent Gaussian contribution. The absolute vacuum energy and UV/IR anomaly matching must still be handled in one consistent convention, as discussed in [Kähler saturation](kahler-saturation.md#anomaly-and-vacuum-subtraction).

## Saturation excludes folding

Let \(E=\rho\partial_\rho\) be the cone homothety, so \(\nabla E=I\), and normalize the link at \(\rho=1\). Set \(h=|k|^2\) on the link. At a stationary projected orbit, \(\operatorname{grad}_Lh=0\). Homogeneity and the Killing equation imply

\[
KE=k,\qquad Kk=-hE.
\]

Thus the real plane \(P=\operatorname{span}\{E,k\}\) is \(K\)-invariant, with rotation magnitude \(\sqrt h\). Since \(K\) is skew-adjoint, \(P^\perp\) is invariant as well. The leading helix satisfies \(\mu^2h=1\), so \(\mu K\) has rotation magnitude one on \(P\).

On \(P^\perp\), the same operator is the canonical scalar gyroscopic matrix \(A_{\rm gyr}\): the cone and link derivatives agree there because the vectors are orthogonal to \(k\). Suppose the projected scalar saddle is stable and its four-dimensional logarithm vanishes,

\[
M\ge0,\qquad M-A_{\rm gyr}^2=I.
\]

For any antisymmetric block with eigenvalues \(\pm i\nu\), these equations give \(M=(1-\nu^2)I\) on that block, hence \(|\nu|\le1\). Combining the universal plane and its orthogonal complement yields

\[
\|\mu K\|_{\rm op}\le1.
\]

Complex-linearity then bounds every fermion chemical eigenvalue by one. Since the lowest spinor energy is \(3/2\),

\[
\boxed{|\nu_j|\le1<\frac32,
\qquad\delta\Omega_F=0.}
\]

Therefore the massless moduli fermions do not spoil scalar logarithmic saturation or introduce a folded-level constant at such a saddle. They also do not force the finite matter-dependent four-derivative constant to vanish.

## Non-Reeb example

At the projected orbit of [the explicit saturated Kähler cone](kahler-saturation.md), \(k\perp\xi=JE\) and the cone has real dimension four. Holomorphicity gives

\[
K(JE)=Jk,\qquad K(Jk)=-hJE.
\]

On the two-dimensional complex tangent space, use \(E-iJE\) and \(k-iJk\). The matrix of \(K\) is

\[
\begin{pmatrix}0&-h\\1&0\end{pmatrix},
\]

whose eigenvalues are \(\pm i\sqrt h\). Thus the two complex moduli fermions have chemical shifts exactly \(\nu=(+1,-1)\), not the bare coordinate charges multiplied by \(\mu=3/\sqrt5\). Their frequencies are the massless \(S^3\) towers shifted by one, and no level folds.

The countergeometry therefore has vanishing full charge-dependent Gaussian logarithm and no extra massless-fermion constant from filled levels. It remains a geometric sigma-model construction: higher-derivative matching, absolute vacuum subtraction, quantum zero modes and an actual conformal completion are not supplied by this quadratic result.
