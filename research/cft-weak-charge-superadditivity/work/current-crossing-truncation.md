# Finite charged crossing moment

Status: derived six-derivative obstruction, 2026-11-15. Independent review is pending. This supplements [the charged moment note](current-crossing-moment.md); it is neither full crossing data nor a CFT counterexample.

Use the identical scalar O(2) crossing system and the positive line blocks from that note. Write the external dimension as \(h\), and put \(r_\Delta=G'_\Delta(1/2)/G_\Delta(1/2)\), with \(r_0=0\). Three-dimensional unitarity permits singlet dimensions at least \(1/2\) and antisymmetric dimensions at least \(2\). The construction below uses no extra dimension-zero operator and requires positivity on the current block rather than subtraction of its prescribed coefficient.

## Third derivative obstruction

The Casimir equation at \(z=1/2\), with \(C=\Delta(\Delta-1)\), gives

\[
\frac{F'}H=v=r-4h,
\quad
\frac{F'''}H=w=8(C+1+6h^2)r-96hC-16h(2h+1)(2h+2),
\]

\[
\frac{H''}H=u=(2-8h)r+8C+8h(2h+1).
\tag{5}
\]

For coefficients \((a_1,a_3,b_1,b_3,c_0,c_2)\), the normalized channel vectors are

\[
\mathcal V_S=(0,0,v,w,1,u),
\quad
\mathcal V_T=(v,w,0,0,-2,-2u),
\quad
\mathcal V_A=(-v,-w,v,w,-1,-u).
\tag{6}
\]

Already at external dimension \(h=2\), a positive combination of six neutral vectors cancels the identity exactly. Let \(M\) have columns

\[
\mathcal V_S(3),\mathcal V_S(4),\mathcal V_S(9),
\mathcal V_A(2),\mathcal V_A(4),\mathcal V_A(5),
\]

and define \(c=-M^{-1}\mathcal V_S(0)\). The six entries are, respectively,

\[
(8.28006739435,\ 0.110569268412,\ 0.171062827137,
\ 6.68714413315,\ 0.942704532553,\ 1.93185082420),
\tag{7}
\]

and every entry is strictly positive. This is an exact finite-derivative obstruction, not an inference from a sampled positivity grid. To reproduce the sign certificate using rational interval arithmetic, set \(Q_0=\log2/2\), \(Q_1=3Q_0-1\), and

\[
Q_n=\frac{3(2n-1)Q_{n-1}-(n-1)Q_{n-2}}n,
\qquad
r_\Delta=(\Delta-1)\left(\frac{Q_{\Delta-2}}{Q_{\Delta-1}}-3\right)
\]

for the integer dimensions in (7). These are the Legendre functions \(Q_n(3)\). Bound \(\log2\) by the first 81 terms of

\[
\log2=2\sum_{k\ge0}\frac{3^{-(2k+1)}}{2k+1},
\]

with tail bounded above by \(2\,3^{-163}/[163(1-1/9)]\). Outward rounding every rational interval operation to 70 decimal places and interval Gaussian elimination gives intervals of width at most \(3.1\times10^{-54}\) around the six numbers in (7), all positive. The exact matrix definition specifies the coefficients independently of their displayed decimals.

Consequently no functional made from these six derivatives can be positive on the identity and nonnegative on every allowed neutral block, regardless of the proposed charged gap. The example contains neither an extra dimension-zero nonsinglet nor a charged block. It is a solution only of six truncated crossing equations; it is not a full crossing solution, and it does not imply that higher derivative or nonlocal functionals fail. Specifying the current coefficient separately also changes the feasible problem.
