# Positive matrix threshold with bounded heavy charges

Status: an exact extension of [the matrix determinant calculation](kahler-matrix-loop-operator.md). The same noncommuting mass matrix gives a positive complete finite threshold when the heavy connection has eigenvalues $(-\nu,0)$ with $\nu<1$. The two-derivative subtraction, boson and fermion connection, curvature contribution and ordinary two-chiral vacuum subtraction use the convention already derived there. A separate global geometric or UV construction is not assumed merely from this determinant result.

## Bounded connection

Take

\[
M_0=\begin{pmatrix}0&1\\1&1\end{pmatrix},
\qquad
B_{\rm conn}=\nu\begin{pmatrix}-1&0\\0&0\end{pmatrix}.
\]

The nonzero entries of $M(t)=e^{-iB_{\rm conn}t}rM_0e^{-iB_{\rm conn}t}$ have phase frequencies $\nu$ and zero. The heavy connection norm is $|\nu|$. The curvature contribution is quadratic in $\nu$, and the fourth-order continuum contribution is quartic. Thus the complete finite threshold is

\[
C(\nu)=A\nu^2+B\nu^4-\frac5{96}.
\tag{1}
\]

Set $z=(3+\sqrt5)/2$. Evaluation of the previously derived matrix integrals gives

\[
\boxed{
A=\frac1{10}-\frac{\sqrt5}{100}\log z,
\qquad
B=-\frac{73}{1200}+\frac{19\sqrt5}{1000}\log z.
}
\tag{2}
\]

Numerically, $A=0.078479552951799798\ldots$ and $B=-0.019944483941752950\ldots$. In the signed mass eigenbasis, these coefficients follow from

\[
D=\operatorname{diag}(\sqrt z,-1/\sqrt z),
\quad
B_0=-\frac1{1+z}
\begin{pmatrix}1&\sqrt z\\\sqrt z&z\end{pmatrix},
\quad
[B_0,D]=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]

These data can be inserted directly into equations (1)–(3) of the operator note. The rational integral evaluation in the accompanying script retains the full matrix commutators; it does not assign independent scalar winding frequencies to mass eigenvalues.

At $\nu=1$,

\[
C(1)=-\frac{31}{2400}
+\frac{9\sqrt5}{1000}\log z
=0.006451735676713515083\ldots.
\]

More importantly, the proposed geometric value $\nu^2=48/49$ gives

\[
\boxed{
C\left(\sqrt{\frac{48}{49}}\right)
=-\frac{72029}{5762400}
+\frac{2532\sqrt5}{300125}\log z
=0.005655865975635566733\ldots>0.
}
\tag{3}
\]

An exact sign certificate follows from

\[
\sqrt5\log z
=2\sum_{n=0}^\infty\frac1{5^n(2n+1)}>2.
\]

Substitution into (3) gives the strict rational lower bound

\[
C\left(\sqrt{\frac{48}{49}}\right)
>\frac{125999}{28812000}>0.
\tag{4}
\]

Thus the adverse matrix threshold does not require a heavy connection eigenvalue larger than one.

## Matching interpretation

An equivariant polynomial realization of the mass entries is

\[
W=gXH_1H_2+\frac h2YH_2^2,
\]

with flavor charges $q_X=1$, $q_Y=0$, $q_{H_1}=-1$, and $q_{H_2}=0$. If a consistently matched light-cone geometry has a globally minimizing helix with chemical potential $\mu=\nu$ and $gX=hY$ in magnitude on the orbit, its gapped heavy pair has the matrix data above. In particular, the isolated $H_1$ axis has classical charge slope one, so it does not by itself undercut a light helix with $\nu<1$. Establishing the global norm bound on the entire field space is a separate geometric step.

The threshold still comes with the full matrix one-loop Kähler correction and its curvature improvement. Keeping (3) while discarding that earlier-order matching would not establish an exact CFT charge expansion. A globally defined weight-one gauge-invariant chiral coordinate also faces the usual free-multiplet obstruction in an interacting four-dimensional SCFT. The calculation establishes a positive full heavy threshold in this bounded connection class, not a UV completion or weak-superadditivity counterexample.

## Reproduction

Run `uv run work/kahler-matrix-loop-bounded.py` from the research unit. It evaluates the new rational integral, extracts (2), and verifies the exact value and positive lower bound in (3)–(4). It does not rerun the earlier connection's calculation.
