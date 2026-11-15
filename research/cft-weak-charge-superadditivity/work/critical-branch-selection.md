# Critical branch selection

Status: a leading-large-\(N\), flat-space supersymmetric saddle theorem, 2026-11-15; pending external review. In the critical matrix model below, an explicit open inequality on the marginal singlet coupling excludes other charged supersymmetric condensate branches at this order. The surviving nonzero saddle has two real moduli. This does not establish a finite-\(N\) fixed point, the global minimum on the charged cylinder, or the sign of its quantum inverse-charge correction.

The model and its motivation are developed in [critical-mass-matrix.md](critical-mass-matrix.md). The determinant convention is the one used in [the critical Wess–Zumino continuation](wess-zumino-continuation.md#quantum-branch-at-leading-order): a real massive multiplet contributes \(-m|m|/(16\pi)\) to the power-divergence-subtracted effective superpotential.

## Model and assumption

Let \(A,Y\) be real singlets and \(\Phi\) a complex charged singlet. Write \(R=|\Phi|\), and use its circle symmetry to set its phase to zero when calculating eigenvalues. One real four-component vector block has the symmetric mass matrix

\[
H(Y,R)=H_+(Y,R)\oplus H_-(Y,R),
\qquad
H_\sigma(Y,R)=
\begin{pmatrix}
aY&dR\\
dR&-BY+\sigma cR
\end{pmatrix},
\quad\sigma=\pm1.
\]

Here the label \(\sigma\) distinguishes the two real blocks within \(H\). It is separate from the parity copies introduced next. Assume

\[
0<a<B,\qquad c,d>0,
\qquad 4Bd^2>ac^2.
\tag{1}
\]

For each of \(N\) vector copies, introduce two parity-related real multiplets \(x_{+,i},x_{-,i}\), with mass matrices

\[
K_+=AI+H,\qquad K_-=AI-H.
\]

Their microscopic critical superpotential contains the quadratic vector terms and \(N\tau AY\), with \(\tau>0\). The critical dimension assignment is one for the singlets and one half for the vectors at leading \(N\), so \(AY\) is marginal at this order. This is a critical-saddle assumption, not a conclusion about the finite-\(N\) beta functions.

Condition (1) implies

\[
\det H_\sigma=-aBY^2+\sigma acYR-d^2R^2<0
\quad\text{for }(Y,R)\ne(0,0).
\tag{2}
\]

Thus every \(H_\sigma\) has one positive and one negative eigenvalue away from the origin. The matrix \(H\) is never singular there.

The leading effective superpotential for the singlets is

\[
W_0=N\tau AY
-\frac{N}{16\pi}\operatorname{Tr}
\left[(AI+H)|AI+H|+(AI-H)|AI-H|\right].
\tag{3}
\]

When vector fields condense, add their classical quadratic superpotential to (3) and impose all supersymmetric saddle equations. The condensates can scale as \(\sqrt N\). The usual leading vector saddle separates these expectation values from the Gaussian determinant; removing their finitely many collective directions changes the determinant only beyond leading \(N\). At a zero mass the first derivative of \(m|m|\) is continuous, so the same first-derivative saddle equations apply. These are the flat-space leading saddle equations being classified here.

## Statement

Define

\[
\tau_a=\frac{a+B}{2\pi},\qquad
\tau_B=\frac{3B^2+a^2}{4\pi B},
\qquad
\tau_B-\tau_a=\frac{(B-a)^2}{4\pi B}>0.
\]

**Theorem.** Under (1), if

\[
\boxed{\tau>\tau_B,}
\tag{4}
\]

the only nonzero flat supersymmetric saddles of the stated leading-\(N\) equations have vanishing vector condensates, \(A=0\), and

\[
Y=\kappa R>0,
\qquad
\tau Y=\frac{\operatorname{Tr}|H(Y,R)|}{4\pi}.
\tag{5}
\]

The ratio \(\kappa\) is unique and positive. The branch has the radial modulus and the phase of \(\Phi\), hence two real moduli. The origin is also a saddle.

## Spectral function

The interchange of parity copies with \(A\mapsto-A\) changes the sign of the full superpotential and preserves its stationary set. It suffices to consider \(A\ge0\).

For \(A>0\), define

\[
\varphi_A(x)=
\begin{cases}
x^2+A^2,&|x|\le A,\\
2A|x|,&|x|\ge A.
\end{cases}
\]

The scalar identity

\[
(A+x)|A+x|+(A-x)|A-x|=2\varphi_A(x)
\]

puts (3) in the form

\[
\frac{W_0}{N}=\tau AY-\frac1{8\pi}\operatorname{Tr}\varphi_A(H).
\tag{6}
\]

For fixed \(A>0,Y>0\), the trace on the right is an even, strictly convex function of \(R\). Convexity follows from the convex scalar function \(\varphi_A\) and its convex spectral trace. Evenness follows by interchanging the two blocks and reversing the sign of their off-diagonal entries when \(R\mapsto-R\).

For strictness, the spectral second-derivative formula contains

\[
2\frac{\varphi_A'(\lambda_+)-\varphi_A'(\lambda_-)}{\lambda_+-\lambda_-}
|C_{+-}|^2,
\qquad C=\partial_RH_\sigma,
\]

in each block. The two eigenvalues have opposite signs by (2), and \(\varphi_A'(x)=2\operatorname{clamp}(x,-A,A)\), so the divided difference is positive. Moreover \([C,H_\sigma]=Y[C,\operatorname{diag}(a,-B)]\ne0\), since \(d(a+B)Y\ne0\); hence \(C_{+-}\ne0\). All other Hessian terms are nonnegative. At the finitely many threshold crossings the trace remains continuously differentiable, and the same strict-monotonicity conclusion follows by continuity. In particular,

\[
\partial_R\operatorname{Tr}\varphi_A(H)>0
\qquad(A,Y,R>0).
\tag{7}
\]

## Euler constraint

Let \(S=\tfrac12\sum_i(|x_{+,i}|^2+|x_{-,i}|^2)\ge0\), and write \(T_Y,T_R\) for the corresponding classical derivatives of the vector superpotential with respect to \(Y,R\). The vector equations \(K_\pm x_{\pm,i}=0\), together with linearity of \(H\) in the real components of \(\Phi\) and in \(Y\), imply

\[
AS+YT_Y+RT_R=0.
\]

The singlet equations set these sources equal to minus the respective derivatives of \(W_0\). Since \(W_0\) is homogeneous of degree two in \((A,Y,\operatorname{Re}\Phi,\operatorname{Im}\Phi)\), Euler's identity therefore gives

\[
W_0=0
\tag{8}
\]

at every supersymmetric saddle, including a condensate saddle. For \(A>0\), (6) and positivity of \(\varphi_A\) imply \(Y>0\). This conclusion also holds for an uncondensed saddle, by the same Euler identity.

If \(A,Y,R>0\) and the vectors do not condense, their radial singlet equation contradicts (7). It remains to exclude condensates.

## Condensate exclusion at nonzero charged singlet

Set

\[
t=\frac AY>0,\qquad z=\frac RY>0,
\qquad
F(t,z)=\operatorname{Tr}\varphi_t(H(1,z)).
\]

Equation (8) gives

\[
\tau=\frac{F(t,z)}{8\pi t}.
\tag{9}
\]

Let \(s_j\ge0\) denote the squared condensate amplitudes divided by \(2NY\), after diagonalizing their mass kernels, and let \(s=\sum_j s_j=S/(NY)\). The \(A\) equation and (9) imply

\[
s=\frac1{8\pi}\left(F_t-\frac Ft\right).
\tag{10}
\]

Denote the eigenvalues of \(H_\sigma(1,z)\) by \(p_\sigma(z)>0\) and \(n_\sigma(z)<0\). The largest eigenvalue of an affine symmetric matrix is convex. Because \(p_\sigma'(0)=0\),

\[
p_\sigma'(z)\ge0\quad(z>0).
\]

The smallest eigenvalue is concave, and \(n_-'(0)=-c\), so \(n_-'(z)\le-c<0\). A kernel of \(K_-\) corresponds to a positive eigenvalue \(p_\sigma=t\), and contributes radial source \(-p_\sigma'\le0\). A kernel of \(K_+\) corresponds to a negative eigenvalue \(n_\sigma=-t\), and contributes \(n_\sigma'\). Consequently the only potentially positive radial source comes from \(n_+\).

The radial singlet equation is

\[
\sum_j s_j v_j=\frac{F_z}{8\pi}>0,
\tag{11}
\]

where \(v_j\) is the corresponding eigenmass derivative just described. Thus a condensate saddle must contain the \(n_+\) kernel, with \(n_+'(z)>0\). Write

\[
u(z)=-n_+(z)>0,
\qquad t=u(z),\qquad u'(z)<0.
\]

All other kernel sources are nonpositive. Even when several kernels coincide, (10)–(11) therefore imply

\[
F_z+\left(F_t-\frac Ft\right)u'\le0.
\tag{12}
\]

Consider the one-variable function

\[
f(z)=\frac{F(u(z),z)}{8\pi u(z)}.
\]

Condition (12) is precisely \(f'(z)\le0\). This condition bounds its value because \(f\) is convex, as follows.

Define \(h(v)=1+v^2\) for \(|v|\le1\) and \(h(v)=2|v|\) otherwise. Its perspective satisfies

\[
\frac{\operatorname{Tr}\varphi_t(H)}t
=t\operatorname{Tr}h(H/t)
=\sup_{\substack{V=V^T\\\|V\|_{\mathrm{op}}\le2}}
\left\{\operatorname{Tr}(VH)
+t\operatorname{Tr}\left(I-\frac{V^2}{4}\right)\right\}.
\tag{13}
\]

The last equality follows by maximizing each eigenvalue separately; the scalar maximizer is \(2\operatorname{clamp}(v,-1,1)\). Formula (13) proves joint convexity in \((t,H)\) as a supremum of affine functions. It also proves monotonicity in \(t\), since every coefficient \(\operatorname{Tr}(I-V^2/4)\) is nonnegative. Finally, \(u=-n_+\) is convex. Composition with this convex \(u(z)\), using monotonicity in its first argument and the affine dependence of \(H(1,z)\), proves convexity of \(f\).

For a convex differentiable function, \(f'(z)\le0\), \(z>0\), implies \(f(z)\le f(0)\). At zero, \(u(0)=B\) and the spectrum of \(H(1,0)\) is \((a,a,-B,-B)\). Therefore

\[
f(0)=\frac{2(a^2+B^2)+4B^2}{8\pi B}
=\tau_B.
\]

Together with (9), this gives \(\tau\le\tau_B\) at any nonzero-\(R\) condensate saddle. Assumption (4) excludes it.

## Remaining locus and surviving branch

At \(R=0\), a vector kernel with \(A>0\) can occur only at \(t=a\) or \(t=B\). Equation (9) then requires respectively \(\tau=\tau_a\) or \(\tau=\tau_B\). An uncondensed saddle requires \(\partial_t[F(t,0)/t]=0\). Direct substitution shows this is possible only for \(0<t\le a\), where the required coupling is \(\tau_a\). Thus (4) also excludes every \(A\ne0,R=0\) saddle.

At \(A=0\), condition (2) forbids vector condensation away from the origin. Equation (3) vanishes, and its only nontrivial first derivative is

\[
\frac1N\partial_AW_0
=\tau Y-\frac{\operatorname{Tr}|H(Y,R)|}{4\pi}.
\]

For a nonzero saddle this forces \(Y>0\). The trace norm is

\[
\operatorname{Tr}|H(1,z)|
=\sqrt{(a+B-cz)^2+4d^2z^2}
+\sqrt{(a+B+cz)^2+4d^2z^2}.
\tag{14}
\]

It is even, strictly convex, and strictly increasing for \(z>0\), beginning at \(2(a+B)\) and diverging as \(z\to\infty\). Since \(\tau>\tau_B>\tau_a\), equation \(4\pi\tau=\operatorname{Tr}|H(1,z)|\) has exactly one positive solution. This establishes (5), with \(\kappa=1/z\). Its nonzero derivative also makes the normal singlet constraint nondegenerate. At the origin the \(A\) equation reduces to \(S=0\), so it contains no additional nonzero vector condensate. This completes the stated saddle classification.

## Explicit winding-three choice

Choose

\[
a=\frac13,\quad B=1,\quad c=1,\quad d=\frac12,
\quad \kappa=\frac12,
\quad
\tau=\frac{\sqrt{10}+\sqrt{34}}{6\pi}.
\]

Then \(4Bd^2=1>1/3=ac^2\), and

\[
\tau_B=\frac7{9\pi},\qquad
\tau>\tau_B.
\]

The trace equation gives the displayed \(\kappa\). Its normal derivative is

\[
\partial_Y\left(\tau Y-\frac{\operatorname{Tr}|H|}{4\pi}\right)
=\frac{4/\sqrt{10}+8/\sqrt{34}}{2\pi}>0.
\]

The corresponding polynomial chain has \(b=-B=-1\) and obeys the Schur tuning \(a=d^2b/(b^2\kappa^2-c^2)\). Its reduced pair has signed masses \(-R/3,+R/3\), with the winding-three eigenbasis described in [the polynomial mass-chain note](polynomial-mass-chain.md). The theorem shows that this leading flat critical saddle is not accompanied by the large charged vector branches of the simpler model without \(A,Y\).

The result controls this particular source of branch competition. It does not compare every nonsupersymmetric finite-charge saddle on \(S^2\), prove that the two-modulus EFT gives the exact charged ground state, or replace the finite-\(N\) fixed-point and matching calculations. Those remain necessary before any conclusion about the specified CFT conjecture.
