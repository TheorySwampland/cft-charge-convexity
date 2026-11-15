# Critical mass matrix and two-modulus branch

Status: an explicit leading-\(N\), three-dimensional critical-saddle construction, 2026-11-15. The model below retains two charged moduli, generates the winding-three Schur sector from a polynomial mass matrix, and includes a marginal singlet source absent from the source-free stationarity theorem. Its tested inverse-mass coefficient is nevertheless negative. A finite-\(N\) conformal fixed point and its exact charged spectrum remain unestablished; derived statements are pending external review.

## Critical scaling

The [polynomial chain](polynomial-mass-chain.md) has a qualitatively different infrared scaling from its canonical microscopic description. If a singlet enters the masses of \(N\) vector multiplets linearly, its leading critical dimension is one and its kinetic term is induced by the vector determinant. In particular, the charged field \(\Phi\) in that chain cannot simultaneously be treated as a canonical dimension-\(1/2\) modulus in the critical calculation.

Use the following critical variables:

* \(\Phi\) is a complex singlet of internal charge two.
* \(A,Y\) are neutral real singlets.
* Each vector copy contains complex \(\Psi,\Chi\) of charges three and one, respectively.
* The vector fields have leading dimension \(1/2\); \(A,Y,\Phi\) have leading dimension one.

This is a large-\(N\) saddle assignment, not a proof of exact dimensions or a fixed point at finite \(N\). The original singlet kinetic terms are irrelevant in this counting. The term \(AY\) has dimension two and is marginal as an \(\mathcal N=1\) superpotential term; \(AY^2\) and \(A|\Phi|^2\) instead have dimension three and cannot serve as leading critical constraints.

## Polynomial action

Let \(H(\Phi,Y)\) be the real Hessian in the four real components of \((\Psi,\Chi)\) of

\[
W_h=
\frac a2Y|\Psi|^2+\frac b2Y|\Chi|^2
+\frac c2\operatorname{Re}(\overline\Phi\,\Chi^2)
+d\operatorname{Re}(\overline\Phi\,\Psi\overline\Chi).
\]

There are \(N\) copies of each of two parity-related vector blocks. Write their real fields as \(V_{+,i},V_{-,i}\in\mathbb R^4\). The proposed critical superpotential is

\[
W_{\mathrm{crit}}
=N\tau AY+
\frac12\sum_{i=1}^{N}
\left[
V_{+,i}^{T}(AI_4+H)V_{+,i}
+V_{-,i}^{T}(AI_4-H)V_{-,i}
\right].
\]

The compact charge assignment is integral and faithful. A time-reversal action takes \(A\) odd, \(Y\) even, conjugates \(\Phi\), and exchanges the conjugated vector blocks. The real superpotential is odd. Thus the singlet source preserves the same local protection mechanism as the parity-doubled chain.

The condensate has charge two and leaves a \(\mathbb Z_2\) subgroup unbroken. Its ground-state tower is naturally tested on even physical charges. Odd-charge states require additional information about excitations carrying the residual charge; neither their dimension nor their large-charge asymptotic is fixed by the even-tower determinant.

This action has an ordinary polynomial microscopic interpretation before taking the critical limit. For example, with canonical singlets and Yukawa scales \(g_A,g_Y\), define the dimension-one variables \(A=g_AA_{\rm can}\), \(Y=g_YY_{\rm can}\). A microscopic quadratic coupling \(m_{AY}A_{\rm can}Y_{\rm can}\) becomes \(m_{AY}AY/(g_Ag_Y)\), so the dimensionless critical coefficient can be identified with \(N\tau=m_{AY}/(g_Ag_Y)\). Integrating out a massive canonical auxiliary pair instead presents quartic vector interactions. Neither rewriting proves that the required finite-\(N\) critical point exists.

## Flat quantum branch

The same power-divergence-subtracted one-loop superpotential used in [critical continuation](wess-zumino-continuation.md#quantum-branch-at-leading-order) gives

\[
W_{\rm eff}
=N\tau AY-\frac{N}{16\pi}
\operatorname{Tr}\left[
(AI+H)|AI+H|+(AI-H)|AI-H|
\right].
\]

In the chamber \(|A|<\min|\operatorname{eig}H|\), each opposite pair obeys

\[
(A+\lambda)|A+\lambda|+(A-\lambda)|A-\lambda|
=4A|\lambda|.
\]

Therefore this leading-\(N\) flat-space result is exactly

\[
W_{\rm eff}=NA\,G(\Phi,Y),\qquad
G=\tau Y-\frac{\operatorname{Tr}|H(\Phi,Y)|}{4\pi}
\]

throughout that chamber. A nondegenerate equation \(G=0\) fixes \(Y=\kappa|\Phi|\), while \(A=0\). The \(A\) and normal singlet combination are lifted; the modulus magnitude and compact phase remain.

At \(\Phi=R>0\), the two real internal Hessian blocks are

\[
H_+=
\begin{pmatrix}aY&dR\\dR&bY+cR\end{pmatrix},
\qquad
H_-=
\begin{pmatrix}aY&dR\\dR&bY-cR\end{pmatrix}.
\]

Choose

\[
\boxed{
a=\frac13,\quad b=-1,\quad c=1,\quad d=\frac12,\quad
\kappa=\frac12,\quad
\tau=\frac{\sqrt{10}+\sqrt{34}}{6\pi}.
}
\]

At \(Y=R/2\), the signed eigenmasses divided by \(R\) are

\[
\frac{2+\sqrt{10}}6,\quad
\frac{2-\sqrt{10}}6,\quad
\frac{-4+\sqrt{34}}6,\quad
\frac{-4-\sqrt{34}}6.
\]

All are nonzero. The trace norm is

\[
\operatorname{Tr}|H|
=\frac{\sqrt{10}+\sqrt{34}}3R,
\]

and \(G=0\) holds. The normal derivative at fixed \(R\) is

\[
\partial_YG
=\frac1{2\pi}\left(\frac4{\sqrt{10}}+\frac8{\sqrt{34}}\right)>0.
\]

The Schur masses obtained by eliminating the \(\Chi\) block are \(-R/3,+R/3\). Their eigenbasis retains the winding-three rotation from [polynomial mass mixing](polynomial-mass-chain.md). These Schur masses are not substitutes for the complete canonically normalized determinant.

### Unique branch in the small-\(A\) chamber

More generally, write \(b=-B\), with \(a,B,c,d>0\), and assume the two internal blocks remain indefinite. Then, at \(Y=\kappa R\),

\[
T(\kappa):=\frac{\operatorname{Tr}|H|}{R}
=\sqrt{[(a+B)\kappa-c]^2+4d^2}
+\sqrt{[(a+B)\kappa+c]^2+4d^2}.
\]

The branch equation is \(4\pi\tau=T(\kappa)/\kappa\). This ratio is strictly decreasing for positive \(\kappa\). To see this, put \(x=1/\kappa\) and \(k=a+B\):

\[
\frac{T(\kappa)}{\kappa}
=h(x)
=\sqrt{(k-cx)^2+4d^2x^2}
+\sqrt{(k+cx)^2+4d^2x^2}.
\]

The function is even and strictly convex: each norm has a strictly positive second derivative because \(kd\ne0\). Hence \(h'(0)=0\) and \(h'(x)>0\) for \(x>0\). Its range is \((2k,\infty)\). Consequently every \(\tau>k/(2\pi)\) yields exactly one positive \(\kappa\) in this chamber. This statement alone does not exclude other \(A\) chambers or vector condensates.

## Competing branch

The simpler model omitting \(A,Y\),

\[
W=\sum_i\left[
\frac c2\operatorname{Re}(\overline\Phi\,\Chi_i^2)
+d\operatorname{Re}(\overline\Phi\,\Psi_i\overline\Chi_i)
\right],
\]

does have a locally two-dimensional \(\Phi\ne0\) branch. It also has an unavoidable competing branch at \(\Phi=\Chi_i=0\), with arbitrary charged \(\Psi_i\). At leading \(N\) its vector metric is canonical and its charge-three condensate has slope \(1/6\). Thus a winding-three Schur sector by itself does not identify the projected minimum.

The source model avoids this elementary classical competitor. In the explicit example,

\[
\det H_\pm
=-\frac{Y^2}{3}\pm\frac{YR}{3}-\frac{R^2}{4}<0
\]

for every \((Y,R)\ne(0,0)\); the discriminant is \(-2/9\). More generally, \(a>0>b\) and

\[
(ac)^2+4abd^2<0
\]

make \(H\) invertible away from the origin.

For completeness, consider classical vector condensates in the full polynomial source action. Let

\[
S=\frac12\sum_{\epsilon,i}\|V_{\epsilon,i}\|^2\ge0,\qquad
T_Y=\frac12\sum_{\epsilon,i}
\epsilon V_{\epsilon,i}^T(\partial_YH)V_{\epsilon,i}.
\]

The \(A,Y\) equations give \(S+N\tau Y=0\) and \(T_Y+N\tau A=0\). The two \(\Phi\) equations, the vector equations, and linear homogeneity of \(H\) give \(AS+YT_Y=0\). A nonzero condensate has \(S>0\), hence \(Y\ne0\), and substitution forces \(A=0\). Its vector equation would then require a kernel of \(H\), which is impossible. This excludes nonzero classical vector condensates in this example.

Quantum flat-vacuum selection requires retaining the determinant in these equations. The stronger leading-\(N\) analysis, including other mass chambers and possible vector condensates, is recorded separately in [critical branch selection](critical-branch-selection.md). Under

\[
0<a<B=-b,\qquad c,d>0,\qquad
4Bd^2>ac^2,\qquad
\tau>\tau_B:=\frac{3B^2+a^2}{4\pi B},
\]

that analysis excludes every other nonzero supersymmetric flat-vacuum branch at this order. The explicit tuple obeys \(\tau>\tau_B=7/(9\pi)\). This is a statement about flat supersymmetric vacua of the leading-\(N\) effective action, not automatically the full finite-charge sphere spectrum.

## Induced cone and cylinder source

Let \(H=R\widehat H(\kappa,\theta)\) on the branch, with signed eigenvalues \(\lambda_i\) of \(\widehat H\). In an eigenbasis, let \(J\) generate the angular rotation of the real heavy fields; in the original \((\Psi,\Chi)\) basis it has rotation magnitudes \(3/2,1/2\) with respect to \(\theta=\arg\Phi\). Define

\[
L(\kappa)=\sum_{i<j}
\frac{(\lambda_i-\lambda_j)^2}{|\lambda_i|+|\lambda_j|}
J_{ij}^2,\qquad
T(\kappa)=\sum_i|\lambda_i|.
\]

The induced two-derivative metric and the complete matrix determinant are derived in [mass-chain matching](mass-chain-matching.md). For the doubled sector the canonical radius and cone coefficient are

\[
\rho^2=\frac{NT R}{2\pi},\qquad
ds^2=d\rho^2+c_{\rm cone}\rho^2d\theta^2,\qquad
c_{\rm cone}=\frac LT.
\]

The elementary bound

\[
\frac{(\lambda_i-\lambda_j)^2}{|\lambda_i|+|\lambda_j|}
\le|\lambda_i|+|\lambda_j|
\]

gives \(c_{\rm cone}\le\|J\|^2=9/4\). In the \(\Phi\)-only chain this inequality is strict when the full heavy matrix is invertible, since the trace weights also sample the \(\Chi\) directions with \(J^2=-1/4\). Its charge-two branch therefore has leading physical-charge slope strictly greater than \(1/6\), confirming the competing-vector problem above.

For the explicit source example, the induced cone coefficient is

\[
c_{\rm cone}
=\frac{1241\sqrt5+805\sqrt{17}}
{340(9\sqrt5+5\sqrt{17})}
\simeq0.439952024178734882.
\]

Thus the leading angular velocity is \(\mu^2=1/(4c_{\rm cone})\). The physical circle charge is twice the charge conjugate to \(\theta\), so the leading dimension slope is

\[
\alpha_1=\frac{\mu}{2}
=\frac1{4\sqrt{c_{\rm cone}}}
\simeq0.376909729638978688.
\]

The singlet source matters for the auxiliary saddle. Let \(F_A\) denote the common scalar mass-square shift. On the parity-symmetric \(A=0\) background, the leading sphere Routhian is

\[
\Omega_{\rm lead}
=NR\left[
\frac T4-\mu^2L+F_A(4\pi\tau\kappa-T)
\right].
\]

The source contribution is \(4\pi N\tau YF_A\), with the unit-sphere volume included. Its cancellation against the determinant implements the flat branch constraint. Radial and shape stationarity then give

\[
\mu^2=\frac{T}{4L},\qquad
F_A=
-\frac{T'/4-\mu^2L'}{4\pi\tau-T'}.
\]

All shape derivatives hold \(a,b,c,d\) fixed; retuning the Schur relation during differentiation would change the theory. At the displayed sample, the matrix calculation gives

\[
\mu^2\simeq0.56824377718611204,\qquad
F_A\simeq-0.081122752380047776.
\]

The common auxiliary shift cannot be replaced by \(1/4\), by zero, or by the source-free value before solving these equations. This model consequently lies outside the hypotheses of [source-free critical mass stationarity](critical-mass-stationarity.md).

The full determinant calculation at this sample nevertheless gives a negative inverse-mass coefficient; see [mass-chain matching](mass-chain-matching.md) for its normalization and numerical method. The present construction therefore supplies a concrete additional critical completion test that favors superadditivity at the tested point, rather than an adverse CFT spectrum.

## Remaining requirement

The action and its leading quantum branch make the next steps specific. One needs the strictly three-dimensional finite-\(N\) beta functions selecting \(\tau\) and the mass-matrix ratios, survival of the branch and its induced metric at those fixed points, and control of the exact sphere minimum including other large-charge phases. Neither a continuous leading-\(N\) family nor a small neighborhood with a negative computed coefficient establishes the conjecture throughout the stated CFT class.
