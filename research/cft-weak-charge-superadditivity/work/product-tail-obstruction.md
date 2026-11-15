# Product tail obstruction

Status: exact sequence counterexample, 2026-11-15; pending external review. It rules out a general finite-product closure argument based only on residue-wise asymptotic expansions, even when the expansions are accurate to every algebraic order and every constant offset is nonpositive. The two factor slopes differ. No CFT realization is supplied.

This improves the [earlier abstract obstruction](product-spectrum.md#weak-factor-obstruction), whose factor had different leading growth on odd and even charges. Here each factor has one uniform asymptotic slope, its residue tails are analytic, and both factors and their convolution are strictly increasing at positive integer charge.

## Factor spectrum

Choose a real \(\theta\) such that \(\theta/\pi\) is irrational; \(\theta=1\) is one explicit choice. Put

\[
e(q)=e^{-q}\cos\bigl(\theta(q+1)\bigr).
\]

Define even sequences on \(\mathbb Z\) by

\[
f_1(0)=f_2(0)=0,\qquad f_2(q)=3|q|,
\]

\[
f_1(q)=
\begin{cases}
2|q|,&q\ne0\text{ even},\\
2|q|-1+e(|q|),&q\text{ odd}.
\end{cases}
\]

Every sector has a finite positive value away from zero, and both sequences are coercive. The charge-two lattice of \(f_1\) is exactly additive; \(f_2\) is exactly additive at all nonnegative charges. Thus each factor satisfies the weak conjecture as an abstract sequence.

For positive odd \(q\), \(|e(q)|\le e^{-q}<1\). An even-to-odd increment of \(f_1\) is \(1+e(q)>0\), and an odd-to-even increment is \(3-e(q)>0\). Hence \(f_1\) is strictly increasing on the positive integers, as is \(f_2\).

The residue expansions are

\[
\begin{aligned}
f_1(q)&=2q &&(q\text{ even}),\\
f_1(q)&=2q-1+O(e^{-q}) &&(q\text{ odd}),\\
f_2(q)&=3q &&(q>0).
\end{aligned}
\]

All constant offsets are nonpositive. All inverse-power coefficients vanish: for every fixed \(M>0\), the odd-residue remainder is \(O(q^{-M})\). Its real interpolation \(e(x)\) is analytic, and every fixed derivative is \(O(e^{-x})\). The nontrivial effect therefore lies beyond every algebraic order, rather than in an uncontrolled power-size error.

## Exact convolution

Take the unweighted convolution

\[
F(Q)=\min_{n\in\mathbb Z}\bigl[f_1(Q-n)+3|n|\bigr].
\]

For every positive even \(Q\), the exact result is

\[
\boxed{F(Q)=2Q+\min\{0,e(Q-1)\}.}
\tag{1}
\]

For every positive odd \(Q\),

\[
\boxed{F(Q)=2Q-1+e(Q)=f_1(Q).}
\tag{2}
\]

To prove this, first take \(0\le n\le Q\). Relative to \(2Q\), an even positive charge in the first factor gives cost \(n\), while an odd charge gives \(n-1+e(Q-n)\). The endpoint \(Q-n=0\) costs \(n\). For even \(Q\), only \(n=0\) and \(n=1\) can minimize: every \(n\ge2\) costs more than zero. Their residual costs are respectively zero and \(e(Q-1)\). For odd \(Q\), \(n=0\) gives \(-1+e(Q)<0\), while every \(n\ge1\) has positive residual cost.

Negative \(n=-k\), \(k\ge1\), gives residual cost at least \(5k-1-e^{-(Q+k)}>0\). For \(n=Q+k\), \(k\ge1\), it is at least \(Q+5k-1-e^{-k}>0\). These signed allocations therefore do not change the minimum.

The convolution is itself strictly increasing at positive integer charge. From odd \(Q\) to even \(Q+1\), equations (1)–(2) give the increment \(3-\max\{0,e(Q)\}>0\). From even \(Q\) to odd \(Q+1\), the increment is at least \(1-e^{-(Q+1)}>0\).

## Failure of every charge unit

Fix any \(q_0>0\). The sequence \(\theta(2q_0n)\) is dense modulo \(2\pi\), by irrationality of \(\theta/\pi\). There are therefore arbitrarily large even multiples \(x\) of \(q_0\) such that

\[
\theta x\pmod{2\pi}\in\left(\frac\pi4,\frac\pi2\right).
\]

For these charges, \(\cos(\theta x)>0\), whereas \(\cos(2\theta x)<0\). Equation (1) gives

\[
F(x)=2x,
\qquad
F(2x)=4x+e^{-(2x-1)}\cos(2\theta x)<4x.
\]

Thus \(F(2x)<2F(x)\). Since \(x=mq_0\), this is an exact violating pair \((m,m)\) for the proposed unit. Every positive \(q_0\) fails despite both factors having an exactly additive lattice.

## Mechanism and scope

The higher-slope factor can hold the fixed charge one at an excess cost \(+1\) over the lower slope. That cost exactly cancels the odd-residue constant \(-1\) of the lower-slope factor. On even total charges, the resulting branch competes with the exactly linear branch, exposing the oscillatory exponential term. Taking their minimum produces arbitrarily late negative dips separated by exactly linear points.

Consequently, a finite residue expansion with nonpositive constants and favorable or exactly zero algebraic corrections on a good lattice is insufficient for general product closure when effective slopes differ. Even knowing every algebraic coefficient does not control an exactly canceled branch without additional information about its remainder. This conclusion does not exclude a theorem with a specified nonzero favorable subleading term or stronger structural assumptions.

The example consists only of energy sequences. It has no local operator algebra, stress tensor, conserved-current correlator, or CFT completion. The [equal-slope theorem](product-tail-equal-slope.md) shows that equal effective slopes and nonpositive offsets on every residue prevent this mechanism under the stated hypotheses.
