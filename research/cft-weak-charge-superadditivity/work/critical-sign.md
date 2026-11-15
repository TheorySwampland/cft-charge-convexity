# Stationary critical matching and a positive resonant example

The full local auxiliary saddle does not, by itself, force the leading large-\(N\) inverse-charge coefficient to be nonpositive. A six-real-field construction with a linear signed mass matrix, a compact circle action, and all 21 symmetric Hubbard directions retained gives a positive coefficient after both normal and tangent auxiliary stationarity. Its two-dimensional flat branch is tuned and has no established odd-\(R\) protection. The construction is a planar matching example, not a CFT counterexample.

There is also an analytic sign theorem for an isolated charged two-field mass block. The positive example evades that theorem by mixing distinct mass components in the same circle representation. The [algebraic RG constraint](critical-algebraic-constraint.md) excludes this particular example from an isolated algebraic zero of the canonical leading beta function: its nonzero signed trace requires a transcendental Hubbard coupling. These results distinguish a limitation of stationary matching from the additional requirements of an actual fixed point.

## Stationary quadratic form

Use the conventions of [matrix-auxiliary.md](matrix-auxiliary.md). Let \(H(y)=y^IT_I\) be an invertible real symmetric heavy mass matrix, \(h_i\) its signed eigenvalues, and \(m_i=|h_i|\). The independent \(T_I\) span the active scalar shift space. The antisymmetric rotating-frame connection is \(A=\mu J\). All real heavy fields are counted once.

For \(D=F^IT_I\), the complete inverse-mass coefficient is

\[
B(F)=B_0+\ell^TF-F^T\mathcal QF,
\qquad
\mathcal Q_{IJ}=\frac14\sum_{ij}
\frac{(T_I)_{ij}(T_J)_{ij}}{m_i+m_j}.
\tag{1}
\]

Here \(B_0\) includes the boson and fermion determinants at zero scalar shift. The linear coefficient is \(\ell_I=\sum_{ij}L_{ij}(T_I)_{ij}\), where

\[
L_{ij}=\frac{\delta_{ij}}{48m_i}
+\sum_k\frac{
A_{ik}A_{kj}
[m_im_j+m_k(m_i+m_j)-3m_k^2]}
{6(m_i+m_j)(m_i+m_k)(m_j+m_k)}.
\tag{2}
\]

The positive-definite form \(\mathcal Q\) provides a useful geometry for the auxiliary problem. Set

\[
F_*=\frac12\mathcal Q^{-1}\ell,\qquad
B_{\max}=B_0+\frac14\ell^T\mathcal Q^{-1}\ell.
\]

Then

\[
B(F)=B_{\max}-(F-F_*)^T\mathcal Q(F-F_*).
\tag{3}
\]

For a tree superpotential \(W_{\rm tree}/N=y^TKy/2\), define

\[
\widehat K=4\pi K,\qquad
z_I=\frac12\operatorname{Tr}(T_I|H|),\qquad
\mathcal R_{IJ}
=\frac12\operatorname{Tr}
\bigl(T_I\mathcal D_{\mathrm{abs},H}[T_J]\bigr).
\]

The matrix derivative of the absolute value has spectral entries

\[
\bigl(\mathcal D_{\mathrm{abs},H}[Z]\bigr)_{ij}
=\eta_{ij}Z_{ij},
\qquad
\eta_{ij}=\frac{|h_i|-|h_j|}{h_i-h_j},
\]

with the continuous value \(\operatorname{sgn}h_i\) at equal signed eigenvalues. The flat gap equation and cylinder shape equation are

\[
\widehat K y=z,\qquad
\mathcal M F=-v,\qquad
\mathcal M=\widehat K-\mathcal R.
\tag{4}
\]

Here \(v=\nabla_yV_0\),

\[
V_0=\frac T8-\mu^2G,\qquad
T=\operatorname{Tr}|H|,\qquad
G=\frac14\operatorname{Tr}([J,H]X),\qquad
|H|X+X|H|=[J,H].
\tag{5}
\]

On a two-modulus cone, radial solvability fixes \(\mu^2=T/(8G)\); the other tangent is the circle orbit. If \(Z\) spans \(\ker\mathcal M\), the next auxiliary equation is

\[
Z^T(\ell-2\mathcal QF)=0.
\tag{6}
\]

Equations (4) and (6) maximize the strictly concave quadratic (1) on the affine space \(\mathcal M F=-v\). Consequently, if that space is nonempty,

\[
\boxed{
B_{\mathrm{stat}}
=B_{\max}
-r^T(\mathcal M\mathcal Q^{-1}\mathcal M)^+r,
\qquad
r=\mathcal M F_*+v.
}
\tag{7}
\]

The superscript \(+\) denotes the Moore–Penrose inverse. This is an exact reduction of the normal and tangent auxiliary equations. It is not a sign proof: \(B_{\max}\) can be positive, and the size of the constraint penalty matters.

More generally, necessary linear conditions \(CF=b\) give the upper bound

\[
B_{\mathrm{stat}}\leq
B_{\max}-(CF_*-b)^T
(C\mathcal Q^{-1}C^T)^+
(CF_*-b).
\tag{8}
\]

For the actual radial and angular tangent matrices \(H\) and \([J,H]\), respectively,

\[
\mathcal Q(H,H)=\frac T8,\qquad
\mathcal Q([J,H],[J,H])=G.
\]

Thus the auxiliary penalty and the induced moduli metric use the same positive spectral kernel.

## Circle compatibility and inverse construction

The circle acts on mass coordinates through \(\mathcal JH=[J,H]\). An invariant real symmetric \(\widehat K\) commutes with this representation. Let \(P_q\) project onto a real circle isotypic component. Combining the two equations

\[
\widehat K y=z,\qquad
\widehat K F=\mathcal RF-v
\]

with self-adjointness of the \(q\) block gives the necessary linear condition

\[
\boxed{
y_q^T(\mathcal RF-v)_q=z_q^TF_q.
}
\tag{9}
\]

These constraints can be used in (8) before specifying the Hubbard coupling. They contain information absent from common radial stationarity.

For completeness, compatibility with any polynomial \(P(\mathcal J)\) can be expressed in matrix form as

\[
\frac12
\left\langle
\mathcal D_{\mathrm{abs},H}[PH]-P|H|,\ D
\right\rangle
=\langle PH,V\rangle,
\tag{10}
\]

where \(V=\nabla_HV_0\) and \(\langle U,V\rangle=\operatorname{Tr}(UV)\). This follows by moving the self-adjoint \(\widehat K\) from \(D\) onto \(PH\), and then using its commutation with \(P\). At the conjugation-real point used below, the phase-odd conditions vanish separately.

The even conditions can also construct a coupling. In one multiplicity space, write

\[
U=(y_q,F_q),\qquad
V=(z_q,(\mathcal RF-v)_q).
\]

Suppose \(U\) has rank two. Equation (9) says that \(U^TV\) is symmetric. With \(U^+=(U^TU)^{-1}U^T\), the symmetric solution

\[
\widehat K_q
=VU^++(U^+)^TV^T
-(U^+)^T(U^TV)U^+
+c_q(I-UU^+)
\tag{11}
\]

satisfies \(\widehat K_qU=V\). For a one-dimensional channel, use \(\widehat K_q=z_q/y_q\), with the second equation guaranteed by compatibility. Repeating the same real block on the two phase components produces an invariant coupling. A full Hessian calculation is still needed: interpolation alone does not establish that only two moduli remain.

## Isolated pair and failed smaller construction

For an isolated charged pair with signed masses \(a,-b\), \(a,b>0\), and connection \(\nu J_2\), the charged gap and shape equations imply

\[
bF_1+aF_2=(a+b)(1/4-\nu^2).
\]

The [pair certificate](critical-sign-pair.md) proves

\[
B\leq-
\frac{
3(a+b)^4(4\nu^2-1)^2
+32(a-b)^2(3a^2+4ab+3b^2)\nu^4}
{288ab(a+b)^3}\leq0.
\tag{12}
\]

The complete formula subtracts further nonnegative squares for deviations from the optimal diagonal auxiliary and for its off-diagonal entry. Several isolated blocks remain nonpositive, even with neutral couplings between their auxiliaries. The condition is isolation of the charged mass channel, not merely block diagonalization of \(H\).

A four-real-field seed with signed masses \((1,-1,2,-2)\), matter weights \((2,1)\), and \(\mu^2=1/8\) has \(B_0=1/512\). It does not provide a positive stationary example: the two isolated charged constraints give \(B\leq-3/128\), and the zero-neutral-coordinate seed also fails the neutral gap equation.

Adding neutral coordinates and two real cross channels in that four-field representation does not immediately repair it. In the chamber

\[
H_x=
\begin{pmatrix}t_1+a_1&g_1+g_3\\g_1+g_3&t_2+a_2\end{pmatrix}>0,
\qquad
H_y=
\begin{pmatrix}t_1-a_1&g_1-g_3\\g_1-g_3&t_2-a_2\end{pmatrix}<0,
\]

one has

\[
\operatorname{Tr}(H|H|)
=4(t_1a_1+t_2a_2+2g_1g_3).
\]

Circle-invariant quadratic couplings separate the real-slice flat superpotential into the \((t_1,t_2,a_1,a_2)\) sector and the \((g_1,g_3)\) sector. When both nonzero sectors solve their homogeneous stationary equations, they can be rescaled independently. The circle supplies an independent phase tangent, leaving at least three real moduli. [critical_sign_design.py](critical_sign_design.py) records the representation decomposition and this exact obstruction.

## Six-field resonant example

Take three complex heavy flavors with faithful physical charges

\[
(w_1,w_2,w_3)=(1,2,3),
\qquad
J=\operatorname{diag}(J_2,2J_2,3J_2),
\qquad
J_2=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]

The real order is \((x_1,y_1,x_2,y_2,x_3,y_3)\). The full active Hubbard space is \(\operatorname{Sym}(6)\), with a Frobenius-orthonormal basis \(\operatorname{Tr}(T_IT_J)=\delta_{IJ}\). In each flavor block the neutral, real self-pair, and imaginary self-pair matrices are \(I_2/\sqrt2,\sigma_3/\sqrt2,\sigma_1/\sqrt2\). For two different flavors, the upper off-diagonal real difference and sum blocks are \(I_2/2,\sigma_3/2\); their phase partners are \(-J_2/2,\sigma_1/2\), with the transpose in the lower block. The corresponding charges are \(w_j-w_i\) and \(w_i+w_j\).

Choose

\[
a=(3M+1/2,1,M),\qquad t_i=a_i/10,\qquad
g_{\mathrm{diff}}=2,\qquad g_{\mathrm{sum}}=3.
\tag{13}
\]

Only the difference and sum channels linking flavors one and three condense. After ordering all \(x\)'s before all \(y\)'s,

\[
H_x=\operatorname{diag}(t_i+a_i)
+5(E_{13}+E_{31}),\qquad
H_y=\operatorname{diag}(t_i-a_i)
-(E_{13}+E_{31}).
\tag{14}
\]

For \(M=1000\), \(H_x>0\) and \(H_y<0\), so every heavy mode is gapped. The real condensed coordinate order is

\[
(n_1,n_2,n_3,\mathrm{self1},
\mathrm{diff13},\mathrm{self2},
\mathrm{sum13},\mathrm{self3}),
\]

and its coordinate vector is

\[
y=(\sqrt2t_1,\sqrt2t_2,\sqrt2t_3,
\sqrt2a_1,2g_{\mathrm{diff}},\sqrt2a_2,
2g_{\mathrm{sum}},\sqrt2a_3).
\tag{15}
\]

The absolute-value derivative restricted to this real slice is particularly simple: \(\mathcal R\) is one half the swap on the pairs of indices

\[
(0,3),\quad(1,5),\quad(2,7),\quad(4,6),
\]

where the indices in this line begin at zero. Thus \(z=\mathcal Ry\). The circle multiplicity spaces are

\[
q=0:\ (0,1,2),\quad
q=2:\ (3,4),\quad
q=4:\ (5,6),\quad
q=6:\ (7).
\tag{16}
\]

The \(q=2\) channel couples the weight-one self-pair to the difference channel of weights one and three. The \(q=4\) channel couples the weight-two self-pair to their sum channel. These resonances remove the separate pair constraints in (12).

In this signature chamber, solving the angular Sylvester equation gives

\[
T=2\sum_i a_i=8003,\qquad
G=\sum_iw_i^2a_i=12004.5,\qquad
\mu^2=\frac{T}{8G}=\frac1{12}.
\tag{17}
\]

The formula for \(G\) includes the cross channels. For example, in the reordered basis the mixed block of \(X\) is exactly \(\operatorname{diag}(w_i)\), since it solves \(H_xX-XH_y=H_x\operatorname{diag}(w_i)-\operatorname{diag}(w_i)H_y\). The only nonzero components of \(v\) in (15) are

\[
v_{\mathrm{self}i}
=\frac{1/4-\mu^2w_i^2}{\sqrt2}.
\]

The four compatibility equations (9) have one dependence, their sum being radial stationarity. Using three independent rows as \(CF=b\), solve the finite system

\[
\begin{pmatrix}
2\mathcal Q&C^T\\C&0
\end{pmatrix}
\begin{pmatrix}F\\\lambda\end{pmatrix}
=
\begin{pmatrix}\ell\\b\end{pmatrix}.
\tag{18}
\]

Equation (11) then constructs \(\widehat K\) on the four condensed multiplicity spaces. Set \(c_0=1\) on the unused neutral direction, and set \(\widehat K\) to the identity on the uncondensed \(q=1,3,5\) multiplicity spaces. All 21 real Hubbard directions are included, with the same charged block on both phase components.

The resulting determinant coefficient is

| Contribution | Value |
| --- | ---: |
| Zero-shift \(B_0\) | \(0.002309764940\) |
| Auxiliary linear term \(\ell^TF\) | \(0.004020928903\) |
| Auxiliary quadratic term \(-F^T\mathcal QF\) | \(-0.002086292770\) |
| Complete stationary \(B\) | **\(0.004244401073\)** |

The full \(21\times21\) Hessian \(\mathcal M\) has the enforced radial and circle null directions. At 70-digit working precision, its spectrum has exactly two numerical null directions; the smallest absolute nonzero eigenvalue is approximately \(3.96694\times10^{-6}\). The gap, full normal shape, and tangent auxiliary residuals are respectively about \(1.5\times10^{-67}\), \(1.3\times10^{-71}\), and \(3.9\times10^{-75}\). These are high-precision algebraic calculations, not interval certificates for the nonzero spectrum. The small normal eigenvalue also means that the local large-charge expansion can require a large onset scale.

The hierarchy in (13) was chosen for a specific mechanism: auxiliary adjustment in masses of order \(M\) has a quadratic cost of order \(1/M\), while the weight-two flavor of mass order one retains an order-one determinant contribution. The first directed point \(M=10\) gave a negative compatibility upper bound, approximately \(-0.00459433\). The \(M=1000\) point above gives a positive bound and an actual invariant coupling attaining it. This calculation did not use a dense coupling scan or numerical quadrature.

The full matrix, coordinate, auxiliary, mass spectrum, Hessian spectrum, and residuals are stored in [critical-sign-resonance.json](critical-sign-resonance.json). The divided-difference calculation and coupling construction are in [critical_sign_resonance.py](critical_sign_resonance.py). Reproduce the saved example with:

    uv run research/cft-weak-charge-superadditivity/work/critical_sign_resonance.py --M 1000 --construct

The isolated-pair certificate is independently reproduced by:

    uv run research/cft-weak-charge-superadditivity/work/critical_sign_pair.py

## Charge coefficient and completion constraint

In this example \(J\) uses the physical charges directly. With heavy masses \(\Lambda H\),

\[
Q=2N\Lambda G\mu.
\]

The leading large-\(N\) local saddle therefore has

\[
\boxed{
\Delta_{\mathrm{branch}}(Q)
=\frac{Q}{\sqrt{12}}
+29.41710050\,\frac{N^2}{Q}
+\cdots .
}
\tag{19}
\]

The nonzero charged condensate coordinates have charges \(2,4,6\), so its natural local tower is on the even-charge sublattice. Formula (19) concerns the leading planar branch coefficient. It establishes neither the finite-\(N\) constant term nor the minimum over all states and phases.

The construction has an ordinary algebraic conjugation symmetry. It does not have an established physical time-reversal or odd-\(R\) symmetry making the three-dimensional \(\mathcal N=1\) superpotential odd. In the usual full \(\operatorname{Sym}(6)\) assignment, the two such parity sectors have dimensions 9 and 12; an odd superpotential Hessian would have at least three null directions. The numerically two-null example must therefore not be described as protected by that symmetry.

There is a sharper obstruction to identifying this same coupling with an isolated leading RG fixed point. Its signed trace is exactly

\[
\mathcal T=\operatorname{Tr}(H|H|)
=4\sum_i t_i a_i+8g_{\mathrm{diff}}g_{\mathrm{sum}}
=\frac{8{,}002{,}497}{2}>0.
\tag{20}
\]

The inverse construction makes \(\widehat K\) algebraic: the masses, divided differences, compatibility equations, and interpolation use algebraic operations on the specified algebraic input. Since

\[
y^T\widehat K y=\frac{\mathcal T}{2},
\qquad K=\frac{\widehat K}{4\pi},
\]

the physical Hubbard coupling contains the inverse-\(\pi\) normalization needed to sustain this nonzero signed trace. When \(\widehat K\) is invertible, the corresponding canonical quartic coupling is \(G_0=-2\pi\widehat K^{-1}\).

The [algebraic constraint theorem](critical-algebraic-constraint.md) proves that a gapped stationary point with algebraic \(K\) and algebraic mass basis must instead satisfy \(\mathcal T=y^TKy=0\), even if its branch coordinates are transcendental. It therefore excludes this specific positive example from an isolated algebraic zero of the rational leading beta function in the same canonical normalization. It leaves intact the result that stationary matching alone does not imply \(B\leq0\).

No finite-\(N\) beta-function fixed point, protection of the flat branch, or global charge-sector dominance has been established. The matrix calculation is local, with a positive induced kinetic form and a gapped normal Hessian as described above; it is not an exact CFT construction.

One possible continuation is to combine opposite-sign copies and add a charged critical flip coupling that locks their relative moduli. Opposite copies alone have four moduli and cancel the signed trace; a flip would have to remove exactly the relative two while preserving a healthy active auxiliary system. Whether that operation preserves the positive coefficient after all new auxiliary equations, supplies a genuine odd-\(R\) symmetry, and admits an RG fixed point is open. It is a proposed completion route, not part of the example proved or computed here.
