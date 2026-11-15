# Charged flip of the positive planar branch

Parity doubling followed by one charged complex flip repairs the local symmetry problem of the positive construction in [critical-sign.md](critical-sign.md). The resulting model has a positive induced metric on its full 40-dimensional active mass space, exactly two local moduli under the stated rank condition, a time-reversal-odd superpotential protecting that local flat branch, and a positive complete leading large-\(N\) inverse-charge coefficient. Both the auxiliary-aligned flip and the simpler projection onto a single self-pair channel work.

This is a protected local planar construction. It does not establish a finite-\(N\) RG fixed point or global dominance in the charge sector. Unlike the unpaired example, its signed mass trace vanishes identically, so the [algebraic gap obstruction](critical-algebraic-constraint.md) does not exclude it.

## Action and branch

Let \(K\), \(H(\sigma)=\sigma^IT_I\), \(y\), and \(F_0\) denote the saved single-copy construction in [critical-sign-resonance.json](critical-sign-resonance.json). There are 21 real mass coordinates, with \(\widehat K=4\pi K\). Each of the two new copies has \(N\) real six-component vector superfields \(v_{\pm,a}\). Their complex flavor charges are \((1,2,3)\).

Introduce a two-real-component charged flip \(X\) and a real intertwiner \(C:\mathbb R^{21}\to\mathbb R^2\). The action has superpotential

\[
\begin{aligned}
W={}&
\frac12\sum_{a=1}^N
\left[v_{+,a}^TH(\sigma_+)v_{+,a}
+v_{-,a}^TH(\sigma_-)v_{-,a}\right]\\
&+\frac N2\sigma_+^TK\sigma_+
-\frac N2\sigma_-^TK\sigma_-
+\frac{N}{4\pi}X^TC(\sigma_++\sigma_-).
\end{aligned}
\tag{1}
\]

The charged dot product is invariant when \(X\) and the projected mass coordinate transform in the same real circle representation. Its overall nonzero coefficient can be absorbed into \(X\). The branch is

\[
v_\pm=0,\qquad
\sigma_+=\Lambda y(\theta),\qquad
\sigma_-=-\Lambda y(\theta),\qquad X=0.
\tag{2}
\]

The paired heavy masses are \(\Lambda H\) and \(-\Lambda H\). Thus \(\operatorname{Tr}H_{\rm full}|H_{\rm full}|=0\), although the signed trace of either copy separately is nonzero.

Write the single-copy flat superpotential as

\[
f(\sigma)=\frac12\sigma^TK\sigma
-\frac{\operatorname{Tr}H(\sigma)|H(\sigma)|}{16\pi}.
\]

The doubled flat superpotential is

\[
\frac{W_{\rm eff}}N
=f(\sigma_+)-f(-\sigma_-)
+\frac1{4\pi}X^TC(\sigma_++\sigma_-).
\tag{3}
\]

The seed gap equation \(\nabla f(y)=0\) proves stationarity of (2). All statements below use this leading Gaussian-vector action and its induced derivative expansion.

## Full Hessian and active mass space

Let \(\mathcal M=\widehat K-\mathcal R\) be the single-copy flat Hessian in the conventions of [matrix-auxiliary.md](matrix-auxiliary.md). Its kernel is spanned by the radial and circle tangents, assembled into a \(21\times2\) matrix \(Z\). Assume

\[
\operatorname{rank}\mathcal M=19,\qquad
\det(CZ)\ne0.
\tag{4}
\]

With coordinates \((\sigma_+,\sigma_-,X)\), \(4\pi\) times the doubled flat Hessian is

\[
\mathcal M_{\rm full}=
\begin{pmatrix}
\mathcal M&0&C^T\\
0&-\mathcal M&C^T\\
C&C&0
\end{pmatrix}.
\tag{5}
\]

Its kernel consists exactly of

\[
(\delta\sigma_+,\delta\sigma_-,\delta X)=(z,-z,0),
\qquad z\in\ker\mathcal M.
\tag{6}
\]

To prove this, add and subtract the first two null equations. Projection onto \(\ker\mathcal M\), followed by invertibility of \(CZ\), sets \(\delta X=0\). The sum of the two sigma variations is then in \(\ker\mathcal M\) and annihilated by \(C\), so it vanishes. The remaining variation gives (6).

There is an important distinction between this 44-coordinate Hessian and the physical induced kinetic space. The flip has no direct vector mass coupling in (1), so its bubble kinetic term is zero in these redundant coordinates. Eliminating \(X\) imposes

\[
C(\sigma_++\sigma_-)=0.
\tag{7}
\]

Let

\[
a=\frac{\sigma_+-\sigma_-}{\sqrt2},\qquad
b=\frac{\sigma_++\sigma_-}{\sqrt2},
\]

and let \(V\) be a \(21\times19\) orthonormal basis for \(\ker C\). The 40-dimensional active mass space has coordinates \(a\in\mathbb R^{21}\), \(b=V\beta\), and Hessian

\[
\mathcal M_{\rm active}=
\begin{pmatrix}
0&\mathcal MV\\
V^T\mathcal M&0
\end{pmatrix}.
\tag{8}
\]

The map \(\mathcal MV\) has rank 19 by (4); hence (8) has 19 positive, 19 negative, and two zero eigenvalues. The induced auxiliary/metric form is

\[
\mathcal Q_{\rm active}
=\operatorname{diag}(\mathcal Q,V^T\mathcal QV)>0.
\tag{9}
\]

This is the appropriate positive kinetic space. The 44-coordinate form must not be described as having a positive-definite vector-induced kinetic term.

The restricted tree form also has two null directions, with active mass vectors proportional to

\[
(\widehat K^{-1}C^Tu,-\widehat K^{-1}C^Tu),
\qquad u\in\mathbb R^2.
\tag{10}
\]

Thus the physical description contains 38 finite Hubbard directions and two critical mass directions. It is the chart used by the separate RG continuation.

## Auxiliary equation and exact penalty

Let \(v=\nabla V_0(y)\), with \(V_0=T/8-\mu^2G\) as in the single-copy calculation. Since \(V_0(-y)=V_0(y)\), the full shape gradient is \((v,-v,0)\). The equations for all auxiliary fields are

\[
\begin{aligned}
\mathcal MF_++C^TF_X&=-v,\\
-\mathcal MF_-+C^TF_X&=+v,\\
C(F_++F_-)&=0.
\end{aligned}
\tag{11}
\]

Condition (4) forces \(F_X=0\). Define \(\overline F=(F_++F_-)/2\). The remaining normal equations give

\[
\mathcal M\overline F=-v,\qquad C\overline F=0,
\qquad F_+-F_-\in\ker\mathcal M.
\tag{12}
\]

The complete single-copy determinant is

\[
B(F)=B_0+\ell^TF-F^T\mathcal QF.
\]

Reversing all signed heavy masses leaves this function unchanged: the scalar determinant depends on \(H^2\), and the fermion inverse-mass kernels contain even products of signed masses. The two copies have no mixed Gaussian-vector determinant. Consequently

\[
B_{\rm full}
=2B(\overline F)
-\frac12(F_+-F_-)^T\mathcal Q(F_+-F_-).
\tag{13}
\]

Stationarity along the two surviving tangent auxiliaries sets \(F_+=F_-=\overline F\). This includes the flip auxiliary equation; assuming \(F_X=0\) without (11) would be insufficient.

The saved single-copy auxiliary \(F_0\) obeys both its normal and tangent equations. Therefore the uniquely allowed mean is

\[
\overline F=F_0-\delta F,\qquad
\delta F=Z(CZ)^{-1}CF_0.
\tag{14}
\]

Since \(Z^T(\ell-2\mathcal QF_0)=0\), the entire effect of an arbitrary admissible flip is the nonnegative penalty

\[
\boxed{
B_{\rm full}=2B_{\rm seed}
-2\,\delta F^T\mathcal Q\,\delta F.
}
\tag{15}
\]

Thus doubling alone does not justify doubling the matched coefficient. A suitably chosen flip can preserve it, and a neighborhood of that flip also remains positive.

## Explicit flip and coefficient

Use the charge-two multiplicity space \((\mathrm{self1},\mathrm{diff13})\). Let \(C\) apply the same real row \(\ell_{\rm flip}\) to its real and imaginary components. The aligned choice is

\[
\ell_{\rm flip}
=\frac{(-F_{0,\mathrm{diff13}},F_{0,\mathrm{self1}})}
{\sqrt{F_{0,\mathrm{diff13}}^2+F_{0,\mathrm{self1}}^2}}
\simeq(0.9825096825,-0.1862115027).
\tag{16}
\]

It has \(CF_0=0\), while \(\det(CZ)\simeq3.47508745\times10^7\) for \(Z=(y,[J,H])\) in the orthonormal mass basis. It therefore preserves the auxiliary saddle exactly in the algebraic construction.

A simpler choice is

\[
\ell_{\rm flip}=(1,0),
\tag{17}
\]

which flips only the first self-pair mass. Here \(\det(CZ)=36{,}012{,}001\) exactly. The necessary radial auxiliary shift is small because \(F_{0,\mathrm{self1}}\simeq-0.0078565\), whereas \(y_{\mathrm{self1}}=\sqrt2(3000.5)\). Formula (15), including this shift, remains positive.

| Quantity | Aligned flip | Self-pair flip |
| --- | ---: | ---: |
| Complete \(B_{\rm full}\) | \(0.008488802146\) | \(0.008488795287\) |
| Smallest nonzero \(|\mathcal M_{\rm full}|\) | \(2.8060243233\times10^{-6}\) | \(2.8052968934\times10^{-6}\) |
| Smallest nonzero \(|\mathcal M_{\rm active}|\) | \(2.8060243233\times10^{-6}\) | \(2.8052968934\times10^{-6}\) |
| Smallest eigenvalue of \(\mathcal Q_{\rm active}\) | \(3.7872345440\times10^{-5}\) | \(3.7872345440\times10^{-5}\) |

Both calculations use the saved 55-digit matrix and coordinate data. The full new shape residual is below \(1.8\times10^{-55}\). The kernel structure follows analytically from (4); the input seed's rank and the positive numerical spectral gaps are high-precision evidence, not an interval certificate.

The separate RG continuation also uses the charge-four multiplicity space \((\mathrm{self2},\mathrm{sum13})\). Its aligned row is approximately \((-0.5875343520,-0.8091992247)\), with \(\det(CZ)\simeq129.3266780\). It has the same complete coefficient as (16), exactly two moduli under (4), and a computed physical nonzero Hessian gap \(2.6022782666\times10^{-6}\). These data are in [critical-flip-q4.json](critical-flip-q4.json); no new determinant was required.

There are \(N\) vectors in each copy. Therefore

\[
T_{\rm full}=16006,\qquad
G_{\rm full}=24009,\qquad
\mu^2=\frac1{12},\qquad
Q=2N\Lambda G_{\rm full}\mu.
\]

The leading planar local branch gives

\[
\Delta_{\rm branch}(Q)
=\frac Q{\sqrt{12}}
+\frac{bN^2}{Q}+\cdots,
\qquad
b=
\begin{cases}
117.6684020,&\text{aligned flip},\\
117.6683069,&\text{self-pair flip}.
\end{cases}
\tag{18}
\]

If the rank parameter is instead defined as the total number of vector copies, \(N_{\rm total}=2N\), divide these displayed \(b\)'s by four. The surviving condensate charges still have greatest common divisor two, so the local branch tower is naturally on the even-charge sublattice.

## Symmetry and local protection

The following antiunitary time-reversal action makes every term of (1) odd in the three-dimensional \(\mathcal N=1\) superpotential convention:

\[
\mathsf T:\quad
\sigma_+\mapsto-\sigma_-,
\quad \sigma_-\mapsto-\sigma_+,
\quad v_+\leftrightarrow v_-,
\quad X\mapsto X.
\tag{19}
\]

It fixes the entire branch (2) pointwise. It commutes with the real rotation matrices implementing the circle; antiunitarity consequently makes it charge reversing, \(\mathsf TQ\mathsf T^{-1}=-Q\).

In the redundant singlet description, \(a\) and \(X\) are 23 even fields, while \(b\) comprises 21 odd fields. A symmetry-preserving local effective superpotential has

\[
W_{\rm eff}=b^Tf(a,X)+O(b^3).
\]

The derivative of \(f\) at the branch has rank 21 by (4). The implicit-function theorem thus leaves a smooth two-dimensional F-flat manifold of even fields under sufficiently small symmetry-preserving corrections. Equivalently, after the algebraic constraint there are 21 even and 19 odd physical mass coordinates, giving the same local count. This protects the local flat branch; it does not require that the original tuned single-copy branch remain separately protected.

Ordinary conjugation is also a symmetry for these real flip rows and the saved real coupling. Composing it with (19) gives a charge-preserving time reversal that reflects the angular modulus. In that description the circle symmetry additionally forbids an odd radial light superpotential. The precise symmetry, kernel proof, and anomaly scope are recorded in [critical-flip-symmetry.md](critical-flip-symmetry.md). Neither auxiliary-field counting nor this local argument establishes an anomaly-free ultraviolet regulator; the two formulations must be distinguished when discussing background symmetries.

## Scope and reproduction

The new construction removes the lack of a protective odd-\(R\) action and the nonzero total signed trace. It establishes a positive coefficient after the full local stationary matching, including the constrained flip auxiliary. It still supplies no simultaneous finite-\(N\) RG zero, no global comparison with other flat or condensed branches, and no exact charge-sector minimum. Symmetry protects a local potential; it does not supply conformal invariance when couplings run. Fixed-point matching is a separate calculation in the critical RG chart.

There is a further arithmetic distinction. The displayed seed still has finite couplings proportional to \(\pi\) times algebraic data, so that exact coupling is not an isolated algebraic zero of the rational leading RG system. What the repair provides is a locally open protected matching family: sufficiently small allowed coupling changes preserve the regular branch and its positive coefficient. Algebraic couplings are dense in this symmetry class. Thus the previous nonzero-signed-trace obstruction no longer excludes nearby positive protected models, even though it did exclude the unpaired construction. The explicit RG equations and failed bounded searches are recorded in [critical-flip-running.md](critical-flip-running.md).

The displayed inverse-designed coupling still has its original transcendental normalization, so it should not itself be identified with an isolated algebraic RG zero. The difference from the unpaired seed is local openness: sufficiently small allowed coupling deformations preserve the protected branch by the rank argument and preserve the positive coefficient by continuity. Algebraic couplings are dense in this symmetry-preserving parameter space. The signed-trace theorem therefore does not exclude nearby protected positive matching models, but it does not produce an RG zero among them.

The singlet and flip fluctuations are not included as additional order-\(N\) vector determinants. Their finite multiplicity contributes at lower order in \(N\). The tiny normal gap also requires a correspondingly large charge before the local derivative expansion is applicable. Neither observation changes the displayed leading planar coefficient, but neither supplies a finite-\(N\) spectrum.

The new script [critical-flip.py](critical-flip.py) reads the previous coefficient and evaluates only the new flip, induced metric, constrained Hessian, and auxiliary equations. It uses no fresh determinant quadrature or coupling scan. Its charge-two records are [critical-flip.json](critical-flip.json) and [critical-flip-self1.json](critical-flip-self1.json), with the charge-four variant linked above:

    uv run research/cft-weak-charge-superadditivity/work/critical-flip.py
    uv run research/cft-weak-charge-superadditivity/work/critical-flip.py --flip-mode self1
    uv run research/cft-weak-charge-superadditivity/work/critical-flip.py --channel q4

All three commands were executed successfully during this continuation. The exact kernel and penalty identities above explain the result; the numerical records specify its parameters and precision limits.

A [directed hierarchy continuation](critical-flip-seed.md) also finds positive protected models at \(M=30\), with a much larger normal gap. The [full forty-source solver](critical-flip-moduli.md) reproduces those results directly in the symmetry-complete RG chart and retains positivity at explicitly specified nearby algebraic couplings. It evaluates the complete gap, normal and tangent auxiliary equations; its large beta residuals are reported separately rather than being treated as a fixed point.
