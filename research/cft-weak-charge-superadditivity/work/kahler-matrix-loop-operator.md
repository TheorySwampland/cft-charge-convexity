# Matrix connection and an adverse complete threshold

Status: an analytic one-loop matching result for canonical heavy chiral multiplets. A two-by-two noncommuting mass chain has a strictly positive finite threshold even though every nonzero mass entry has phase frequency of magnitude one. This includes the coupled boson determinant, fermion connection, sphere curvature term and ordinary vacuum subtraction. It refutes a direct extension of the scalar-mass sign inequality to matrices. It is not a complete CFT or a proof that this helix dominates every branch of a UV model.

## Rotating operators

Let the symmetric heavy mass be

\[
M(t)=e^{-iBt}\,rM_0\,e^{-iBt},
\]

where $B$ and $M_0$ are real symmetric matrices, $B$ can initially be chosen diagonal, and $r\to\infty$ is the common heavy scale. The heavy Kähler metric is canonical, the light auxiliaries vanish, and the background is the ordinary unit $S^3\times\mathbb R$ cylinder with zero R connection. Assume all singular values of $M_0$ are nonzero.

The field redefinition $H=e^{iBt}\eta$ makes the mass constant and produces $D_t=\partial_t+iB$. For scalar harmonic $n=\ell+1$, the frequency pencil is

\[
(E-B)^2-n^2-r^2M_0^2=0.
\]

Its linearization is

\[
L_b(n)=
\begin{pmatrix}
B&I\\
n^2+r^2M_0^2&B
\end{pmatrix}.
\]

The scalar vacuum sum per harmonic is $\tfrac12\operatorname{tr}|L_b|$, where the trace is over its real gapped eigenvalues. In particular, diagonalizing $M_0^2$ and discarding the connection would not give this spectrum when $[B,M_0^2]\ne0$.

For a Weyl sphere eigenvalue $p=\ell+3/2$, the two helicity matrices are

\[
H_\pm(p)=
\begin{pmatrix}
\pm p+B&rM_0\\
rM_0&\mp p-B
\end{pmatrix}.
\]

They are Hermitian and have opposite eigenvalue pairs. The positive fermion vacuum sum is

\[
z_f(p)=\frac14\operatorname{tr}
\left(|H_+(p)|+|H_-(p)|\right).
\]

The grand energy is the scalar sum with degeneracy $n^2$, minus the fermion sum with degeneracy $p^2-1/4$. Reversing the convention for the rotating frame replaces $B$ by $-B$ and leaves the threshold below unchanged.

## Finite matrix integral

The large-$r$ expansion has a two-derivative part of order $r^2$, a finite fourth-order part, and smaller terms. The order-$r^2$ part must be matched using the full matrix Kähler threshold

\[
K_1=-\frac1{32\pi^2}\operatorname{Tr}
\left[M^\dagger M
\left(\log\frac{M^\dagger M}{\mu^2}-1\right)\right]
+\text{local two-derivative counterterm},
\]

with the corresponding curved completion. No part of this term is interpreted as the finite constant. The metric and running issue is the matrix version of [the scalar-pair matching issue](kahler-loop-metric.md).

To express the complete finite contribution, orthogonally diagonalize the real symmetric $M_0$ as $D=\operatorname{diag}(m_i)$, retaining its signed eigenvalues and transforming $B$ by the same orthogonal matrix. Set

\[
R(q)=(q^2+D^2)^{-1},\qquad K=[B,D].
\]

The fourth-order continuum contribution to the grand energy is

\[
\begin{aligned}
\Omega_{4,\mathrm{flat}}
=\frac14\int_0^\infty q^3dq\,
\operatorname{tr}\bigg[{}
&-2q^2(RB)^2RB^2+(RK)^2RB^2
+2q^4(RB)^4\\
&-3q^2(RB)^2(RK)^2
-\frac32q^2(RB\,RK)^2
+\frac14(RK)^4\bigg].
\end{aligned}
\tag{1}
\]

All products in (1) retain their indicated order. The expression is invariant under the initial orthogonal change of basis, so one can equivalently use $R=(q^2+M_0^2)^{-1}$ and $K=[B,M_0]$ in any real basis.

For completeness, the Euclidean quadratic kernels that produce (1) are

\[
\begin{aligned}
\mathcal O_b&=q_0^2+p^2+D^2+2iq_0B-B^2,\\
\mathcal O_f&=q_0^2+(p+B)^2+D^2+i[B,D],
\end{aligned}
\]

with the fermion expression averaged over $p\mapsto-p$. Expanding $\operatorname{tr}\log(T+L+Q)$ through fourth order in $B$ gives

\[
-\frac12\operatorname{tr}(RQ)^2
+\operatorname{tr}(RL\,RL\,RQ)
-\frac14\operatorname{tr}(RL)^4.
\]

The $Q^2$ terms cancel between the bosons and fermions. The angular averages in four Euclidean dimensions are $\langle q_0^2\rangle=q^2/4$, $\langle p^2\rangle=3q^2/4$, $\langle q_0^4\rangle=q^4/8$, and $\langle p^4\rangle=5q^4/8$. The measure $p^2dp\,dq_0/(2\pi)$ becomes $q^3dq/4$. These facts give (1) directly.

The remaining finite sphere contribution comes from the $-1/4$ in the fermion degeneracy. It is

\[
\Omega_{4,\mathrm{curv}}
=\frac14\sum_{i,j}B_{ij}^2 I(m_i,m_j),
\tag{2}
\]

where

\[
I(m_i,m_j)=\frac14+
\frac{m_im_j}{2(m_i^2-m_j^2)}
\log\left|\frac{m_i}{m_j}\right|.
\tag{3}
\]

The continuous limits are $I(m,m)=1/2$ and $I(m,-m)=0$. One derivation starts from second-order perturbation theory for the positive fermion eigenvalues:

\[
z_f^{(2)}(p)=\sum_{ij}B_{ij}^2
\frac{E_iE_j-p^2+m_im_j}{2E_iE_j(E_i+E_j)},
\qquad E_i=\sqrt{p^2+m_i^2}.
\]

The integral of this kernel is (3). Its first part is half the integral of $d[p/(E_i+E_j)]/dp$, while

\[
\int_0^\infty\frac{dp}{E_iE_j(E_i+E_j)}
=\frac{\log|m_i/m_j|}{m_i^2-m_j^2}.
\]

The finite threshold for $N$ heavy chiral multiplets is therefore

\[
C=\Omega_{4,\mathrm{flat}}+
\Omega_{4,\mathrm{curv}}-\frac{5N}{192}.
\tag{4}
\]

The last term is their ordinary free-field vacuum energy. A pure gravitational scheme change shifts both energies equally and leaves (4) invariant. Equations (1)–(4) already combine the complete bosonic and fermionic threshold; there is no additional anomaly term to append to them.

## A two-by-two chain

Take

\[
M_0=\begin{pmatrix}0&1\\1&1\end{pmatrix},
\qquad
B_0=\begin{pmatrix}-3/2&0\\0&1/2\end{pmatrix}.
\tag{5}
\]

The nonzero mass entries rotate with frequencies $+1$ and $-1$. The connection is genuinely noncommuting:

\[
[B_0,M_0]=\begin{pmatrix}0&-2\\2&0\end{pmatrix},
\qquad [B_0,M_0^2]\ne0.
\]

Put $z=(3+\sqrt5)/2$. The signed mass eigenvalues are $\sqrt z$ and $-1/\sqrt z$. Evaluation of (2) and (1) gives respectively

\[
\begin{aligned}
A:=\Omega_{4,\mathrm{curv}}
&=\frac{17}{80}-\frac{\sqrt5}{25}\log z,\\
B:=\Omega_{4,\mathrm{flat}}
&=-\frac{157}{480}+\frac{3\sqrt5}{25}\log z.
\end{aligned}
\tag{6}
\]

For example, the entire flat contribution reduces to the elementary convergent integral

\[
B=\int_0^\infty
\frac{x(5x^5+16x^4-82x^3-412x^2-498x-88)}
{64(x^2+3x+1)^4}\,dx.
\]

Subtracting the two-chiral vacuum yields

\[
\boxed{
C=A+B-\frac5{96}
=-\frac16+\frac{2\sqrt5}{25}
\log\frac{3+\sqrt5}{2}
=0.005496909718934948889\ldots>0.
}
\tag{7}
\]

Positivity does not rely on numerical quadrature. Since $\log z=2\operatorname{arctanh}(1/\sqrt5)$,

\[
C=-\frac16+\frac4{25}
\sum_{n=0}^\infty\frac1{5^n(2n+1)}
> -\frac16+\frac4{25}\left(1+\frac1{15}\right)
=\frac1{250}>0.
\]

Bounding the remaining positive tail by a geometric series also gives $C<7/1250$.

Scaling the whole connection to $B_{\rm conn}=\nu B_0$ makes every entry frequency have magnitude $|\nu|$. The exact finite polynomial is

\[
\boxed{C(\nu)=A\nu^2+B\nu^4-\frac5{96},}
\tag{8}
\]

with the coefficients in (6). It remains positive in an open interval below $\nu=1$. This is the appropriate form for placing the same mass chain on a curved cone whose minimizing angular frequency is slightly smaller than the flat value.

## Scope of the adverse result

The polynomial mass chain can be written as

\[
M(z)=\begin{pmatrix}0&gX\\gX&hY\end{pmatrix},
\qquad
W=gXH_1H_2+\frac h2YH_2^2,
\]

where $X$ and $Y$ have flavor charges $+1$ and $-1$, and $H_1,H_2$ have charges $-3/2,+1/2$. Multiplying all charges by two gives integral faithful charges. Both entries are globally regular scalar holomorphic functions of weight one on a flat light cone. The mixed $X,Y$ helix minimizes charge energy within that light cone, and the two heavy singular values are nonzero on it.

This does not establish global dominance in the complete cubic model. In that literal model, $X=H_2=0$ leaves a flat $H_1$ branch carrying a larger charge magnitude than either light coordinate. Its classical slope undercuts the chosen light-cone helix. Moreover, globally gauge-invariant dimension-one chiral fields cannot support a nonzero interacting cubic coupling at a four-dimensional conformal fixed point. These are concrete UV and phase-completeness gaps, not failures of the matrix determinant calculation.

The result is therefore a precise failure of a proposed matching inequality: entrywise holomorphic frequency bounds, canonical positive heavy kinetic terms, and a gap on the chosen minimizing light-cone orbit do not force the complete matrix one-loop threshold to be nonpositive. An actual CFT application still needs the full globally minimizing moduli phase, the matched two-derivative geometry, and its remaining sectors.

## Reproduction

Run `uv run work/kahler-matrix-loop-analytic.py` from the research unit. The script forms (1), integrates its rational partial fractions, derives (6)–(7), and verifies the exact positive lower bound. The independent Sylvester calculation in `kahler-matrix-loop-scan.py` gives the same value; no repetition of its numerical checks is required here.
