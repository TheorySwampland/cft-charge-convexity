# Product tail at equal effective slope

Status: exact conditional sequence theorem, 2026-11-15; pending external review. A finite weighted infimal convolution preserves weak superadditivity when all factors have the same effective asymptotic slope and nonpositive constant offsets in every residue. No inverse-power expansion or derivative estimate is needed. These spectral hypotheses are not derived here from the CFT axioms.

The result extends the [strong-factor closure theorem](product-spectrum.md#strong-factor-closure): it does not assume that any factor is superadditive at all positive charges. Its equal-slope hypothesis excludes the cancellation mechanism of [the analytic tail obstruction](product-tail-obstruction.md).

## Assumption and theorem

Let \(r\ge2\), let \(a_i\in\mathbb Z_{>0}\), and let \(f_i:\mathbb Z\to[0,\infty)\) be finite even sequences with \(f_i(0)=0\). Assume \(\alpha>0\) and finite residue periods \(p_i\ge1\) such that

\[
f_i(n)=\alpha a_i n+b_{i,n\bmod p_i}+o(1)
\qquad(n\to+\infty),
\tag{1}
\]

with

\[
b_{i,s}\le0
\quad\text{for every factor and every residue}.
\tag{2}
\]

There are only finitely many residues, so the remainder in (1) is uniform across them. The slope per unit of the total charge \(a_i n\) is the same \(\alpha\) for every factor.

Assume at least one factor admits a positive integer \(h\) on whose positive multiples it is superadditive. Define

\[
F(Q)=\min_{\sum_i a_i n_i=Q}\sum_i f_i(n_i),
\]

with the minimum taken whenever the sector is nonempty. Then some positive \(q_0\) has all sectors \(F(nq_0)\) occupied and satisfies

\[
F((m+n)q_0)\ge F(mq_0)+F(nq_0)
\qquad(m,n\ge1).
\]

Only one factor needs the weak property; assuming it for every factor is sufficient but stronger than necessary.

## Residual limit of the convolution

Set

\[
\delta_i(n)=f_i(n)-\alpha a_i n,
\qquad
H=\operatorname{lcm}_i(a_i p_i).
\]

Each \(\delta_i\) is bounded below. For positive \(n\), this follows from (1) and the finite initial segment. For negative \(n\), evenness gives

\[
\delta_i(n)=f_i(|n|)+\alpha a_i|n|\longrightarrow+\infty.
\]

For each carrier index \(j\), let the other integer charges be denoted \(n_i\), and put \(S_j=\sum_{i\ne j}a_i n_i\). Define the finite number

\[
B=\min_j\inf_{\substack{n_i\in\mathbb Z,\ i\ne j\\S_j\equiv0\ (\mathrm{mod}\ a_j)}}
\left[
b_{j,\,(-S_j/a_j)\bmod p_j}
+\sum_{i\ne j}\delta_i(n_i)
\right].
\tag{3}
\]

The lower bound on every residual bounds this expression below. Setting all frozen charges to zero bounds it above. The infimum need not be attained.

We claim that

\[
\boxed{F(Q)=\alpha Q+B+o(1)
\quad(Q\to\infty,\ Q\in H\mathbb Z_{>0}).}
\tag{4}
\]

Every such sector is occupied by assigning all its charge to any one factor. The minimum is attained: (1) and evenness imply \(f_i(n)\ge\alpha a_i|n|-C_i\), so an allocation of bounded energy has bounded component charges.

For the lower bound in (4), take any allocation of total charge \(Q>0\). Its positive weighted subtotal is at least \(Q\), so some positive component satisfies \(a_jn_j\ge Q/r\). Consequently \(n_j\to\infty\) uniformly as \(Q\to\infty\). Replacing \(\delta_j(n_j)\) by its residue limit incurs a uniform \(o(1)\) error. Since \(Q\) is divisible by \(a_jp_j\), the remaining allocation satisfies the congruence in (3), with

\[
n_j\bmod p_j=(-S_j/a_j)\bmod p_j.
\]

Therefore every allocation has residual energy at least \(B-o(1)\).

For the upper bound, fix a carrier and a finite frozen allocation whose expression in (3) is within any prescribed \(\varepsilon>0\) of \(B\). The remaining charge \(n_j=(Q-S_j)/a_j\) is positive for sufficiently large \(Q\), and has the fixed residue appearing in (3). Its residual converges to that residue's \(b_j\). This gives \(\limsup(F(Q)-\alpha Q)\le B+\varepsilon\); letting \(\varepsilon\to0\) proves (4).

## Strict deficit propagates to the constant term

Suppose one charge \(Q_*\in H\mathbb Z_{>0}\) has

\[
F(Q_*)<\alpha Q_*.
\tag{5}
\]

An attaining allocation then contains some index \(i\) with \(\delta_i(n_i)<0\). Choose any distinct carrier \(j\), possible because \(r\ge2\). Keep \(n_i\) fixed. For every remaining frozen index \(k\ne i,j\), increase \(n_k\) by a sufficiently large nonnegative multiple of \(H/a_k\). The resulting charge is positive and, by (1)–(2), has \(\delta_k(n_k)\le\varepsilon\).

These changes preserve the carrier congruence in (3), because each changes \(S_j\) by a multiple of \(H\). They also preserve its residue modulo \(p_j\), since \(H\) is divisible by \(a_jp_j\). The carrier limit itself is nonpositive by (2). Hence (3) gives

\[
B\le\delta_i(n_i)+(r-2)\varepsilon<0
\]

for a sufficiently small \(\varepsilon\). For \(r=2\), there are no remaining frozen indices and the inequality is immediate. We have proved

\[
\boxed{F(Q_*)<\alpha Q_*\text{ at one }Q_*\in H\mathbb Z_{>0}
\quad\Longrightarrow\quad B<0.}
\tag{6}
\]

This is where having a second factor with the same effective slope, and nonpositive limits on every residue, is essential. A higher-slope carrier would impose an increasing residual cost. A positive residue offset could cancel the frozen strict deficit.

## Completion of the proof

There are two cases.

If (5) holds at any multiple of \(H\), then \(B<0\). Equation (4) gives a uniform tail bound \(|F(Q)-\alpha Q-B|\le\varepsilon\) on that lattice. For sufficiently large lattice charges \(x,y\),

\[
F(x+y)-F(x)-F(y)\ge-B-3\varepsilon>0.
\]

Choose \(\varepsilon<-B/3\), and then choose \(q_0\) a multiple of \(H\) above the resulting threshold. Every positive pair of its multiples satisfies the desired inequality.

Otherwise \(F(Q)\ge\alpha Q\) for every positive multiple of \(H\). Let factor \(j\) be superadditive on \(h\mathbb Z_{>0}\). Iteration gives, for each fixed \(n\ge1\),

\[
f_j(knh)\ge kf_j(nh).
\]

Dividing by \(k\) and using (1) as \(k\to\infty\) yields

\[
f_j(nh)\le\alpha a_jnh.
\tag{7}
\]

Choose \(q_0\) divisible by both \(H\) and \(a_jh\). Assigning all the total charge \(nq_0\) to factor \(j\) and using (7) gives \(F(nq_0)\le\alpha nq_0\). The opposite inequality holds by this case's assumption, so

\[
F(nq_0)=\alpha nq_0\qquad(n\ge1).
\]

The resulting lattice is exactly additive. This proves the theorem in both cases.

## Specialization and limitation

For unit weights the theorem states ordinary convolution closure at a common slope. In this case any factor value below its asymptotic line already forces \(B<0\): freeze that value, choose a distinct carrier, and set the other factors to their vacua. If no factor lies below the line, the finite-slope argument makes a working factor lattice exactly linear.

For two arbitrary weights, there is also a direct arithmetic reduction. At total charge divisible by \(\operatorname{lcm}(a_1,a_2)\), the component charges are respectively multiples of \(a_2/\gcd(a_1,a_2)\) and \(a_1/\gcd(a_1,a_2)\). The restricted convolution is therefore unweighted after rescaling its common charge unit. The general proof above includes this case and avoids requiring that reduction for three or more factors.

The theorem permits arbitrary behavior at finite charges and arbitrary \(o(1)\) errors in the residue tails. It does not require analytic, polynomial, or monotone residuals. Its assumptions on a common effective slope and all-residue nonpositive offsets are substantive. The [unequal-slope obstruction](product-tail-obstruction.md) satisfies nonpositive residue offsets and arbitrarily accurate analytic tails, yet defeats every product charge unit by an exactly canceled offset. Neither result establishes that the corresponding spectral hypotheses hold for a general admissible CFT.
