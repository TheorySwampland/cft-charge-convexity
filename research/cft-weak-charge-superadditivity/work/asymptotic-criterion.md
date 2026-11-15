# Asymptotic criterion for weak superadditivity

These elementary sequence-level results identify the uniform asymptotic information needed to obtain one charge unit that works for every positive pair. They do not establish such information from the CFT axioms and do not supply a CFT counterexample. The target and its occupied-sector requirement are specified in [the problem statement](../input/93-cft-weak-charge-superadditivity.md).

Write \(f(q)=\Delta_{\min}(q)\) when discussing the intended application. The arguments below concern finite real-valued functions on all sufficiently large positive integers. They apply equally on an occupied sublattice after rescaling its generator. If superadditivity holds for every pair of charges above a threshold, choosing the charge unit above that threshold proves the exact inequality for all positive multiples of that unit.

## Uniform remainder criterion

**Proposition.** Suppose there are constants \(A>0\), \(p>1\), \(C\ge0\), and an integer \(N\ge1\) such that

\[
f(q)=Aq^p+R(q),\qquad |R(q)|\le Cq^{p-1}\quad(q\ge N).
\]

Then \(f(x+y)\ge f(x)+f(y)\) for all integers \(x,y\ge N'\), where it suffices to take

\[
N'\ge N,\qquad
N'\ge \frac{C(2^{p-1}+2)}{A(p-1)}.
\]

**Proof.** By symmetry take \(N'\le x\le y\). Since \(p>1\),

\[
\begin{aligned}
(x+y)^p-y^p-x^p
&=p\int_0^x(y+t)^{p-1}\,dt-x^p\\
&\ge px\,y^{p-1}-x^p\\
&\ge(p-1)x\,y^{p-1}.
\end{aligned}
\]

The total possible error obeys

\[
|R(x+y)|+|R(x)|+|R(y)|
\le C(2^{p-1}+2)y^{p-1}.
\]

Consequently,

\[
f(x+y)-f(x)-f(y)
\ge y^{p-1}\bigl[A(p-1)x-C(2^{p-1}+2)\bigr]\ge0.
\]

This estimate is uniform even when \(y/x\) is arbitrarily large. In particular, any remainder \(O(q^r)\) with \(r\le p-1\) suffices, because \(q^r\le q^{p-1}\) for \(q\ge1\).

## Finite expansion criterion

**Proposition.** Suppose

\[
f(q)=Aq^p+\sum_{j=1}^{J}a_jq^{r_j}+R(q),
\qquad A>0,\quad p>1,\quad r_j<p,
\qquad |R(q)|\le Cq^{p-1}
\]

for all sufficiently large integers \(q\). The number of displayed lower powers is finite; their coefficients and real exponents may have either sign. Then \(f\) is superadditive on a sufficiently large tail.

**Proof.** For every real \(r\), define

\[
K_r=|r|\max\{1,2^{r-1}\}.
\]

For \(1\le x\le y\), the mean value estimate on \([y,y+x]\subseteq[y,2y]\) gives

\[
\bigl|(x+y)^r-y^r\bigr|\le K_r x y^{r-1}.
\]

Thus, if \(r<p\),

\[
\begin{aligned}
\frac{|(x+y)^r-x^r-y^r|}{xy^{p-1}}
&\le K_r y^{r-p}+x^{r-1}y^{1-p}\\
&\le(K_r+1)x^{r-p}.
\end{aligned}
\]

The last inequality uses \(r-p<0\) and \(1-p<0\), so it also covers negative and zero lower exponents. Combining this estimate with the preceding leading-power and remainder estimates yields

\[
\begin{aligned}
f(x+y)-f(x)-f(y)
\ge xy^{p-1}\Bigl[
A(p-1)
-\sum_{j=1}^{J}|a_j|(K_{r_j}+1)x^{r_j-p}
-\frac{C(2^{p-1}+2)}{x}
\Bigr].
\end{aligned}
\]

The bracket tends to \(A(p-1)>0\) as \(x\to\infty\), uniformly for \(y\ge x\). This proves the claim.

This result means that a controlled finite expansion can replace derivative estimates. For example, a hypothetical four-dimensional spectrum of the form \(Aq^{4/3}+Bq^{2/3}+O(1)\), with \(A>0\), satisfies the criterion. The less precise statement \(Aq^{4/3}+O(q^{2/3})\) alone does not, as the construction below shows. Neither statement is being inferred here from the CFT axioms.

## Increasing counterexample sequence

The exponent \(p-1\) in the first criterion is sharp when the only additional information is monotonicity.

Fix \(p>1\) and any \(r\) with \(p-1<r<p\). Set \(a=p-r\in(0,1)\), choose \(0<s<\min\{1,r\}\), and define

\[
f(0)=0,\qquad
f(n)=\lfloor n^a\rfloor^{p/a}+n^s\quad(n\ge1).
\]

The first term is nondecreasing and the second is strictly increasing, so \(f\) is strictly increasing. Moreover, \(\lfloor n^a\rfloor=n^a+O(1)\), whence

\[
f(n)=n^p+O(n^{p-a})+O(n^s)
=n^p+O(n^r).
\]

Nevertheless, every positive integer \(q_0\) fails the exact sublattice inequality. To see this, the intervals

\[
I_j=[j^{1/a},(j+1)^{1/a})
\]

have lengths tending to infinity because \(1/a>1\). For every sufficiently large \(j\), the interval \(I_j\) contains a multiple \(n=kq_0\) and its successor \(n+q_0\). For instance, an interval length greater than \(2q_0\) suffices. Both arguments have the same value of \(\lfloor n^a\rfloor\), so

\[
f(n+q_0)-f(n)=(n+q_0)^s-n^s
\le sq_0n^{s-1}\longrightarrow0.
\]

Since \(f(q_0)>0\), arbitrarily large such pairs obey

\[
f((k+1)q_0)<f(kq_0)+f(q_0).
\]

A simple example matching the leading and first possible error exponents of a four-dimensional superfluid expansion is

\[
f(n)=\lfloor n^{2/3}\rfloor^2+n^{1/3}
=n^{4/3}+O(n^{2/3}).
\]

This construction shows that strict monotonicity and regular variation \(f(n)\sim n^p\) do not imply weak superadditivity. It is a sequence-level obstruction, with no claimed local CFT realization or OPE.

## Smooth counterexample

Smoothness by itself does not repair the missing uniform control. Let \(\rho\) be a smooth, nonnegative, one-periodic function with mean one that vanishes on \([1/4,3/4]\) modulo one. Define, for \(t\ge0\),

\[
h(t)=1+\int_0^t\rho(u)\,du.
\]

Then \(h(t)\ge1\), \(h(t)=t+O(1)\), and \(h\) is nondecreasing with a constant segment in every period. With the same choices of \(p,a,s\), set

\[
F(x)=h(x^a)^{p/a}+x^s\qquad(x\ge1).
\]

The positive offset in \(h\) ensures that its noninteger power causes no smoothness issue. The function \(F\) is smooth and strictly increasing on this domain, and

\[
F(x)=x^p+O(x^{p-a}).
\]

The intervals where \(x^a\in[j+1/4,j+3/4]\) have lengths tending to infinity. On each such interval the first term in \(F\) is constant. The preceding multiple-of-\(q_0\) argument therefore proves failure for every charge unit upon restricting \(F\) to the positive integers. The value at zero may separately be set to zero; the smoothness claim concerns the large positive domain, which is all that the argument uses.

## Increment control criterion

A sufficient condition stronger than smoothness is monotonicity of the energy-to-charge ratio. If \(f(x)/x\) is nondecreasing for \(x\ge N\), then for \(x,y\ge N\),

\[
f(x)+f(y)
\le x\frac{f(x+y)}{x+y}+y\frac{f(x+y)}{x+y}
=f(x+y).
\]

For a differentiable interpolation

\[
f(x)=Ax^p+R(x),\qquad A>0,\quad p>1,
\]

the condition

\[
|R(x)|+x|R'(x)|=o(x^p)
\]

implies

\[
\left(\frac{f(x)}x\right)'
=\frac{A(p-1)x^p+xR'(x)-R(x)}{x^2}>0
\]

eventually. Consequently this condition gives uniform superadditivity on a tail, even if the value remainder is larger than \(x^{p-1}\).

There is also a purely discrete sufficient condition. If

\[
f(n)=An^p+o(n^p),\qquad
f(n+1)-f(n)=Apn^{p-1}+o(n^{p-1}),
\]

then

\[
\frac{f(n+1)}{n+1}-\frac{f(n)}n
=\frac{n[f(n+1)-f(n)]-f(n)}{n(n+1)}>0
\]

for all sufficiently large integers \(n\). The same ratio argument proves superadditivity for all sufficiently large integer pairs.

## Branch minimization

Suppose each member of a family \(f_i\) is superadditive for all pairs in a common tail, and the pointwise infimum \(f=\inf_i f_i\) is finite there. Then

\[
\begin{aligned}
f(x+y)
&=\inf_i f_i(x+y)\\
&\ge\inf_i\bigl[f_i(x)+f_i(y)\bigr]\\
&\ge\inf_i f_i(x)+\inf_i f_i(y)
=f(x)+f(y).
\end{aligned}
\]

Thus switching among finitely many branches cannot spoil the property if each branch is superadditive above a finite threshold: take the largest threshold. If finitely many branches have different occupied sublattices on which the inequality holds, restrict to a common multiple of their generators. An infinite family requires a genuinely uniform threshold. This observation concerns pointwise minimization of branches evaluated at the same charge; it does not prove closure under infimal convolution over different charge distributions in a tensor product.

## Remaining CFT gap

These results reduce one technical issue to a concrete target: obtain uniform increment control, or a finite asymptotic expansion accurate through an \(O(q^{p-1})\) remainder, on an occupied charge sublattice. A leading superlinear law alone does not settle the exact quantifiers. No argument here derives such control from locality, unitarity, the stress tensor, the OPE, or the other axioms in the problem, and no claim is made that known EFT phases exhaust the admissible theories.

For asymptotically linear finite products, the later [product-tail theorem](product-tail.md) supplies a different reduction to finitely many impurity remainders. Its [analytic counterexample](product-tail-obstruction.md) shows that all-zero formal inverse-power series cannot replace an exact affine statement at saturation: exponentially small oscillations can still decide the exact inequality. This does not contradict the nonzero-leading-term criteria above.
