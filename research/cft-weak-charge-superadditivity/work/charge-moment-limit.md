# Charged moment, preparation cost, and thermal limitation

Status: exact operator-theoretic deductions, a conditional local-net formulation, and a limitation example outside the CFT class; pending external review. No proof or admissible counterexample to weak charge superadditivity is obtained.

The [spectral bridge](charge-bridge.md) gives upper bounds on charged ground-energy increments from lower bounds on normalized moments. This note identifies the opposite moment estimate needed for superadditivity, quantifies one obstruction to uniformly inexpensive preparations in actual free CFTs, and shows why thermal convexity and nuclear damping alone cannot determine the required sign.

## Optimized normalized moment

Let \(D|q\rangle=f(q)|q\rangle\), with \(\|q\|=1\). Suppose a collection \(\mathcal A_k\) of charge-\(k\) preparations satisfies

\[
\overline{\{A|q\rangle:A\in\mathcal A_k\}}=\mathcal H_{q+k}.
\]

For every nonzero prepared vector, define

\[
Z_{q,A}(t)=
\frac{\langle Aq|e^{-t(D-f(q))}|Aq\rangle}{\|Aq\|^2},
\qquad t>0.
\]

The operator \(e^{-tD}\) is bounded. Its largest spectral value on \(\mathcal H_{q+k}\) is \(e^{-tf(q+k)}\). Density of the prepared vectors therefore proves

\[
\boxed{
\sup_{A\in\mathcal A_k,\,Aq\ne0}Z_{q,A}(t)
=e^{-t[f(q+k)-f(q)]}.}
\]

No quantitative bound on preparation norms is needed for this identity. Requiring \(\|A\|\le1\), when bounded preparations are used, does not change the supremum: each nonzero preparation can be rescaled, and the normalized moment is homogeneous in \(A\).

Consequently, under the density premise, the individual superadditivity inequality is equivalent to

\[
\boxed{
f(q+k)\ge f(q)+f(k)
\quad\Longleftrightarrow\quad
Z_{q,A}(t)\le e^{-tf(k)}
\text{ for every charge-}k\text{ preparation }A.}
\]

It suffices to impose the right side at any one fixed \(t>0\), because its supremum is known exactly. This is an upper bound on normalized moments. Reflection positivity supplies positivity of the measure; a lower moment bound, as in the earlier bridge, controls the other side of the ground-energy increment. Neither estimate should be relabeled as the other.

A fixed charge-\(k\) probe would still not settle every pair on a lattice. The target requires the appropriate inequalities for all positive multiples of the selected generator, not merely iteration of \(f(q+k)\ge f(q)+f(k)\) with one fixed \(k\).

### Local cyclicity and its scope

There is a standard route to the density premise in a bounded local field-net formulation. An energy-analytic nonzero vector is cyclic for every nonempty local algebra when the full field net is irreducible and weakly additive. The relevant original result is [Borchers, *On the vacuum state in quantum field theory II*, Lemma 5, pp. 62–63](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-1/issue-1/On-the-vacuum-state-in-quantum-field-theory-II/cmp/1103757615.pdf). Its cyclicity argument uses the positive-energy representation and global cyclicity; the neutral observable algebra must not replace the full charged field algebra.

Finite radial-energy eigenvectors are energy analytic in the ordinary positive-energy conformal representation. On the timelike conformal subgroup, write \(D=(H+H')/2\), with \(H,H'\ge0\). [Buchholz–D'Antoni–Longo, Theorem 3.3](https://arxiv.org/html/math-ph/0603083#S3.SS2) gives

\[
e^{-2sD}=e^{-aH}e^{-bH'}e^{-aH},
\qquad a=\tanh(s/2),\quad b=\sinh s.
\]

For \(D\psi=E\psi\), this writes \(\psi=e^{-aH}\chi\), where

\[
\chi=e^{2sE}e^{-bH'}e^{-aH}\psi,
\qquad \|\chi\|\le e^{2sE}\|\psi\|.
\]

Thus \(\psi\in\operatorname{Dom}e^{aH}\). Compact internal-charge Fourier projection of a local bounded operator,

\[
A_k=\frac1{2\pi}\int_0^{2\pi}d\theta\,
e^{-ik\theta}U(\theta)AU(\theta)^{-1},
\]

preserves localization and satisfies \(A_k|q\rangle=P_{q+k}A|q\rangle\). Local cyclicity then gives precisely the charged density premise above.

The bounded-net statement assumes the usual strongly local or graded-local field-net completion, including weak additivity. Bare weak commutation of unbounded Wightman fields does not by itself prove every affiliation and closure property needed for that passage. The exact moment optimization is therefore stated separately with its explicit density premise; no new graded reconstruction theorem is asserted here.

Even where the local-net argument applies, its quantitative estimate is exponential in \(E\). A common strip of analyticity is not a sublinear energy-transfer estimate; the estimate above already exhibits the external-energy dependence that cyclicity leaves uncontrolled.

### Optimal preparation has vanishing success probability

The local-net framework gives a stronger limitation than a missing estimate. [Borchers, Corollary 7, p. 64](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-1/issue-1/On-the-vacuum-state-in-quantum-field-theory-II/cmp/1103757615.pdf) excludes a nontrivial bounded strictly local operator taking an energy-analytic vector exactly to another energy-analytic vector. For the irreducible full field algebra, this means that a nonzero-charge local bounded \(A\) cannot satisfy

\[
0\ne A|q\rangle\in\operatorname{span}
\{\text{finitely many radial-energy eigenvectors}\}.
\]

For completeness, the cyclicity/analytic-continuation argument has the following graded adaptation. Take a parity-homogeneous \(A\) of parity \(r\), write \(\phi=A\psi\), and assume both vectors are energy analytic. For bounded homogeneous operators \(B\) in a spacelike separated region, graded locality gives \(AB\psi=\gamma^r(B)\phi\), where \(\gamma(B)=\Gamma B\Gamma\). Analytic continuation and weak additivity extend the identity to the global algebra. Multiplication by \(\Gamma^r\) gives

\[
(\Gamma^rA)B\psi=B\Gamma^r\phi.
\]

Irreducibility then forces \(\Gamma^rA\) to be scalar. For even \(A\), this makes \(A\) scalar; for odd \(A\), the putative scalar multiple of \(\Gamma\) has the wrong parity, so \(A=0\). Decomposition into parity components covers a general charged operator acting on a parity-eigenstate ground vector. This extension uses the same bounded graded-net assumptions stated above and remains pending external review.

Now take charge-\(k\) local contractions \(A_n\), \(\|A_n\|\le1\), whose normalized moments approach the supremum at fixed \(q,k,t\). The target ground eigenspace is finite-dimensional and isolated. If \(P_0\) is its projector, the spectral gap of \(e^{-tD}\) implies

\[
\left\|(1-P_0)\frac{A_n|q\rangle}{\|A_n|q\rangle\|}\right\|
\longrightarrow0.
\]

A subsequence of the normalized outputs therefore converges to a target ground vector. If the output norms stayed bounded away from zero, a further weak-operator-convergent subsequence in the local unit ball would produce a bounded local \(A\) with a nonzero exact ground-state output. The preceding obstruction rules this out. Hence

\[
\boxed{Z_{q,A_n}(t)\longrightarrow e^{-t[f(q+k)-f(q)]}
\quad\Longrightarrow\quad
\|A_n|q\rangle\|^2\longrightarrow0.}
\]

In particular, for any fixed \(p_0>0\), the supremum restricted to contractions with \(\|A|q\rangle\|^2\ge p_0\) is strictly below the unrestricted spectral supremum whenever this preparation set is nonempty. The proof supplies no rate in \(p_0\), external charge, or approximation error. It does not forbid less accurate moments adequate for a residue bridge, but it shows that uniformly successful exact ground-state preparation is unavailable even before invoking nuclearity.

## A restriction from an actual free CFT

A natural attempt to obtain a normalized bound is to find a finite set of charge-\(k\) operators whose action never becomes collectively small. This can be formulated precisely and has a restrictive consequence.

Assume that for every sufficiently large charge ground state, preparations \(A_1,\ldots,A_r\) satisfy the relevant form-domain conditions and

\[
\sum_i\|A_i|q\rangle\|^2\ge c>0,
\]

\[
\sum_i\langle A_iq|(D-f(q))|A_iq\rangle
\le C(1+f(q))^s,
\qquad 0\le s<1.
\]

Each prepared vector has charge \(q+k\), so the variational principle gives

\[
f(q+k)-f(q)\le\frac Cc(1+f(q))^s.
\]

Set \(g_n=1+f(q_*+nk)\), \(A=C/c\). Then \(g_{n+1}\le g_n+Ag_n^s\). Concavity of \(x^{1-s}\) proves

\[
g_n^{1-s}\le g_0^{1-s}+n(1-s)A,
\qquad
\boxed{f(q_*+nk)=O(n^{1/(1-s)})}.
\]

In particular, a finite bounded charge-raising family with bounded \([D,A_i]\) and the stated uniform norm coverage would give \(s=0\) and an at-most-linear charged spectrum. Such a family cannot exist uniformly across the admissible class.

The obstruction is already supplied by a free charged fermion CFT, which is included in the problem. In three dimensions, the positive-charge one-particle levels are \(j=1,2,\ldots\), with degeneracy \(2j\). Filling complete shells gives

\[
q_L=L(L+1),\qquad
f(q_L)=\frac{L(L+1)(2L+1)}3
\sim\frac23q_L^{3/2}.
\]

The shell-filling growth continues on every fixed charge lattice. The preparation estimate above can therefore hold for this theory only if \(s\ge1/3\). In dimension \(d\), the same counting gives \(q\asymp L^{d-1}\), \(f(q)\asymp L^d\), hence the necessary condition \(s\ge1/d\).

This does not rule out useful sublinear transfer estimates. It rules out an overly strong universal bounded-cost frame and fixes a minimum possible growth exponent for that approach. The free fermion itself satisfies charge superadditivity; it is a counterexample to the proposed preparation bound, not to the research target.

## What a charged thermal strip proves

Let \(Z_\pm=\operatorname{Tr}e^{-\beta D\pm\mu Q}<\infty\), with \(\beta,\mu>0\), where \(\mu\) denotes the dimensionless parameter in this exponent. Every summand is positive, so for every simultaneous energy-charge eigenstate,

\[
\boxed{
D\ge\frac\mu\beta|Q|
-\frac{\max(\log Z_+,\log Z_-)}\beta.}
\]

Conversely, a lower bound \(D\ge a|Q|-b\), with \(a>0\), implies

\[
\operatorname{Tr}e^{-\beta D+\mu Q}
\le e^{|\mu|b/a}
\operatorname{Tr}e^{-(\beta-|\mu|/a)D}
\]

whenever the trace on the right is finite. Thus a chemical-potential strip combines linear charge–energy coercivity with an entropy bound. It does not by itself compare neighboring charge minima or determine their superadditivity defect.

The stated finite-dimensionality below each radial cutoff is weaker, as a spectral condition, than a thermal trace bound. The conformal nuclearity results cited above start from a trace-class hypothesis. No derivation of the required charged thermal strip from finite \(C_T\) and the full problem assumptions has been supplied here. This is a missing theorem, not a demonstrated independence result within the class of complete local CFTs.

## A reflection-positive limitation model

The following construction shows that positivity, excellent thermal behavior, and even uniformly regular charged transitions still leave the sign undetermined. It is a quantum-mechanical operator model, not a \(d\ge3\) CFT.

Take \(\mathcal H=\ell^2(\mathbb Z)\), with orthonormal basis \(|q\rangle\), vacuum \(\Omega=|0\rangle\), and

\[
Q|q\rangle=q|q\rangle,\qquad
D|q\rangle=f(q)|q\rangle,
\]

\[
f(0)=0,\qquad
f(q)=a|q|+\frac b{|q|}\quad(q\ne0),
\qquad 0<b<a.
\]

Let the bounded charge-one shift be \(S|q\rangle=|q+1\rangle\), and use the bounded operator algebra \(B(\mathcal H)\). This model has all of the following properties:

* The vacuum is unique, the Hamiltonian is nonnegative with compact resolvent, and every charge sector is occupied.
* The circle \(e^{i\theta Q}\) is strongly continuous, faithful, and preserves the vacuum.
* \(\operatorname{Tr}e^{-\beta D}<\infty\) for every \(\beta>0\), and \(\operatorname{Tr}e^{-\beta D+\mu Q}<\infty\) for \(|\mu|<\beta a\).
* Euclidean time-ordered correlators defined with \(e^{-tD}\) are reflection positive: every reflected finite linear combination is the norm square of its prepared Hilbert vector. The positive spectral gap gives vacuum clustering in Euclidean time. Operator multiplication is associative.
* The shift has unit preparation norm on every charge state and \(\|[D,S]\|=a+b<\infty\).

For \(q,k>0\), its normalized charged moment is exactly

\[
Z_{q,S^k}(t)
=\exp\left[-t\left(ak-\frac{bk}{q(q+k)}\right)\right].
\]

Thus adjacent ratios tend to one, every fixed-charge increment is uniformly bounded, and the fixed-charge spectral measure can even be a single point. Nevertheless

\[
\boxed{
f(x+y)-f(x)-f(y)
=-b\frac{x^2+xy+y^2}{xy(x+y)}<0
\qquad(x,y>0).}
\]

Every proposed charge unit fails. The positive-charge interpolation is also strictly increasing and ordinarily convex, illustrating again that convexity away from the vacuum endpoint is not the required lattice superadditivity.

### Nuclear damping does not remove this example

For \(A\in B(\mathcal H)\), the damping map has an explicit nuclear expansion,

\[
\Theta_\beta(A)=e^{-\beta D}A\Omega
=\sum_q e^{-\beta f(q)}\langle q|A\Omega\rangle|q\rangle,
\qquad
\|\Theta_\beta\|_1\le\operatorname{Tr}e^{-\beta D}.
\]

Each coefficient functional has norm one. This is a strong operator-theoretic phase-space estimate, but is not a construction of a spacetime-local nuclear net.

More generally, compactness of a damping map cannot supply a bounded inverse on an infinite-dimensional target range: composition with such an inverse would make the identity compact. Normalized preparation sets can still be dense because their unnormalized vectors may become arbitrarily small. Phase-space upper bounds and Reeh–Schlieder density do not by themselves supply a lower success probability or a uniformly bounded preparation cost.

### Chemical thermodynamics loses the defect

In physical chemical-potential notation, define

\[
e(\mu)=\inf_{q\in\mathbb Z}\big[f(q)-\mu q\big].
\]

For this model,

\[
e(\mu)=\begin{cases}0,&|\mu|\le a,\\-\infty,&|\mu|>a.\end{cases}
\]

This is exactly the same function as for the additive spectrum \(f_0(q)=a|q|\). The zero-temperature grand potential determines only the lower closed convex envelope, here \(f^{**}(x)=a|x|\), and therefore misses the positive \(b/|q|\) correction that reverses every superadditivity inequality. Finite-temperature Fourier data contain the individual sectors, but convexity of the grand partition function alone holds for both examples.

Even unweighted trace class does not guarantee a chemical strip at the operator-theoretic level: replacing \(f(q)\) by \(\log^2(1+|q|)\) gives finite thermal trace at every positive \(\beta\), while \(\operatorname{Tr}e^{-\beta D+\mu Q}\) diverges for every nonzero real \(\mu\). This separates two often-conflated auxiliary hypotheses.

## Remaining CFT input

The limitation model lacks spacetime locality in \(d\ge3\), conformal Ward identities, and a local stress tensor and current implementing them. It is not a counterexample to the specified conjecture. Its role is precise: arguments using only the listed Hilbert-space positivity, moment regularity, thermal convexity, and nuclear damping properties cannot establish the conjectured sign.

The outstanding route must use additional information from the full local CFT, such as a genuinely uniform charged-crossing inequality controlling the optimized moments from above, or a theorem fixing the first nonadditive spectral correction. Cyclicity supplies access to low-energy support without a quantitative preparation estimate; thermal information supplies convex envelopes and coercivity without the required exact defect. None of these gaps is closed by the present deductions.
