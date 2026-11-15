# Finite product and linear tail

Status: sequence-level structure theorem and conditional CFT application, 2026-11-15; pending external review. These results go beyond closure for fully superadditive factor spectra. They do not derive the required asymptotics from the CFT axioms and do not furnish an admissible CFT counterexample.

The complementary results are [equal-slope closure](product-tail-equal-slope.md) and an [analytic exponentially small obstruction](product-tail-obstruction.md).

## Assumption

Let \(f_i:\mathbb Z\to[0,\infty)\), \(i=1,\ldots,r\), be finite and even, with \(f_i(0)=0\). Suppose each factor admits a working positive charge unit \(k_i\), and has a finite residue period \(p_i\) with

\[
f_i(n)=\alpha_i n+\beta_{i,r}+o(1),
\qquad n\to+\infty,\quad n\equiv r\pmod{p_i},
\qquad \alpha_i>0.
\]

The slope \(\alpha_i\) is the same in all residues of a given factor; the offsets may have either sign. Different factors may have different slopes. This uniform-slope condition is an explicit assumption, not a consequence of charge occupancy or of the CFT axioms.

For positive integer diagonal weights \(a_i\), define

\[
F(Q)=\min_{\sum_i a_in_i=Q}\sum_i f_i(n_i),
\qquad
\lambda=\min_i\frac{\alpha_i}{a_i},
\qquad
I=\left\{i:\frac{\alpha_i}{a_i}=\lambda\right\}.
\]

Set

\[
H=\operatorname{lcm}_i(a_ip_i,a_ik_i),\qquad
g_i(n)=f_i(n)-\lambda a_i n.
\]

All subsequent product charges lie in \(H\mathbb Z_{>0}\). There is no difficulty with occupied sectors on this lattice.

Weak superadditivity of factor \(i\), iterated along \(k_i\mathbb Z\), implies

\[
f_i(mk_i)\le\alpha_i mk_i
\qquad(m\ge1).
\]

Indeed, \(f_i(nmk_i)\ge n f_i(mk_i)\), and the large-charge ratio tends to \(\alpha_i\). Assigning all product charge to any \(j\in I\) therefore proves the useful exact upper bound

\[
F(Q)\le\lambda Q,\qquad Q\in H\mathbb Z_{>0}.
\]

## Constant term after minimization

For \(j\in I\), freeze integer charges \(n_i\) for \(i\ne j\), subject to

\[
s:=\sum_{i\ne j}a_in_i\equiv0\pmod{a_j},
\qquad
r_j\equiv-\frac{s}{a_j}\pmod{p_j}.
\]

Define

\[
B=\min_{j\in I}\ \inf_{\substack{n_i\in\mathbb Z,\ i\ne j\\
\sum_{i\ne j}a_in_i\equiv0\ ({\rm mod}\ a_j)}}
\left[
\beta_{j,r_j}+\sum_{i\ne j}g_i(n_i)
\right].
\]

**Proposition.** The number \(B\) is finite, \(B\le0\), and

\[
F(Q)=\lambda Q+B+o(1)
\qquad(Q\to\infty,\ Q\in H\mathbb Z).
\]

**Proof.** Every \(g_i\) is bounded below. For \(i\notin I\), it tends to \(+\infty\) in both charge directions. For \(i\in I\), it tends to finite offsets at positive infinity and to \(+\infty\) at negative infinity. This proves finiteness of the displayed infimum.

The exact upper bound \(F(Q)-\lambda Q\le0\) and the lower bounds on the other residual energies uniformly bound every nonminimal-slope charge in a minimizing allocation. They also bound all negative charges. At least one index \(j\in I\) must consequently carry positive charge of order \(Q\). Replacing its residual energy by its residue limit gives

\[
F(Q)-\lambda Q\ge B-o(1).
\]

The estimate is uniform because there are finitely many factors and residues, and the selected carrier grows at least linearly with \(Q\). Conversely, for any \(\epsilon>0\), choose a carrier and finite frozen allocation whose displayed cost is less than \(B+\epsilon\). For every sufficiently large \(Q\in H\mathbb Z\), assign the remaining charge \((Q-s)/a_j\) to that carrier. Its residue is \(r_j\), giving

\[
F(Q)-\lambda Q\le B+\epsilon+o(1).
\]

Taking the limits proves the claim and \(B\le0\). ∎

If \(B<0\), the product obeys weak superadditivity: the defect is \(-B+o(1)\), uniformly once both charges exceed a sufficiently large threshold. One may then choose a sufficiently large multiple of \(H\) as the charge unit.

## Zero-offset reduction

The case \(B=0\) has a stronger structural description. Write, for \(j\in I\),

\[
\delta_j(n)=g_j(n)-\beta_{j,n\bmod p_j}.
\]

**Proposition.** If \(B=0\), there is a finite family of frozen allocations such that, for all sufficiently large \(Q\in H\mathbb Z\),

\[
\boxed{
F(Q)=\lambda Q+
\min\left(
0,\
\delta_{j_1}\!\left(\frac{Q-s_1}{a_{j_1}}\right),\
\ldots,\
\delta_{j_M}\!\left(\frac{Q-s_M}{a_{j_M}}\right)
\right).
}
\]

Every listed carrier lies in \(I\). Its frozen allocation obeys the charge congruence and has exactly balanced constant cost

\[
\beta_{j,r_j}+\sum_{i\ne j}g_i(n_i)=0.
\]

The family can be empty, in which case the product is eventually exactly additive.

**Proof.** Consider a minimizing allocation at a charge where \(F(Q)<\lambda Q\). For every \(j\in I\), replacing that factor by its positive-infinity residue limit while freezing the others is an admissible candidate in the definition of \(B\). Hence

\[
0\le F(Q)-\lambda Q-\delta_j(n_j),
\]

so every \(\delta_j(n_j)\) is strictly negative.

There cannot be a sequence of such negative-defect minimizers in which two distinct minimal-slope factors both tend to positive infinity. If there were, pass to a subsequence on which all residues are fixed, every bounded charge is fixed, and each remaining charge tends to positive infinity. Let \(U\subset I\) be the set of diverging factors; it contains at least two indices. Since \(F(Q)-\lambda Q\to0\), the constant part is exactly

\[
\sum_{i\in U}\beta_{i,r_i}+\sum_{i\notin U}g_i(n_i)=0.
\]

For any \(j\in U\), the preceding lower bound would now read

\[
0\le \sum_{i\in U\setminus\{j\}}\delta_i(n_i)<0,
\]

a contradiction.

It follows, by a subsequence argument, that all negative-defect minimizing allocations have one large carrier and uniformly bounded charges in every other factor. There are therefore only finitely many frozen allocations to consider. Their constant costs cannot be negative, since \(B=0\). Positive costs are eventually irrelevant because each carrier remainder tends to zero. The remaining zero-cost allocations give the displayed formula. Adding the zero entry is legitimate because \(F(Q)\le\lambda Q\), and accounts for charges where equality holds. ∎

This result does not require an inverse-power expansion. It identifies the precise unresolved part of product minimization: at zero total offset, only finitely many translated residue remainders can matter. Distribution among several simultaneously large charges cannot create a new negative-defect tail in this case.

## Controlled algebraic tail

**Corollary.** In addition to the first assumptions, suppose every residue of every minimal-slope factor is eventually exactly affine, or has a first nonzero inverse-power correction

\[
f_j(n)=\alpha_j n+\beta_{j,r}
+c_{j,r}n^{-\gamma_{j,r}}
+O(n^{-\gamma_{j,r}-\eta_{j,r}}),
\]

with \(c_{j,r}\ne0\), \(\gamma_{j,r}>0\), and \(\eta_{j,r}>0\). Then the weighted finite product satisfies weak superadditivity.

**Proof.** The \(B<0\) case is already settled. For \(B=0\), use the finite-family formula. A positive first coefficient makes that candidate irrelevant compared with the zero entry. An exactly affine tail also causes no problem. A negative first coefficient gives, after its fixed affine charge shift,

\[
\lambda Q-CQ^{-\gamma}
+O(Q^{-\gamma-\eta'}),
\qquad C>0,\quad
\eta'=\min(\eta,1)>0.
\]

For \(x\le y\), the inverse-power defect obeys

\[
x^{-\gamma}+y^{-\gamma}-(x+y)^{-\gamma}\ge x^{-\gamma}.
\]

The three remainder errors are \(O(x^{-\gamma-\eta'})\), so every such candidate is superadditive on a sufficiently large tail, uniformly in \(y/x\). The pointwise minimum of finitely many functions superadditive on a common tail is superadditive there. This proves the claim. ∎

The same reduction also permits some beyond-all-orders tails: a candidate remainder that is eventually nonpositive and nondecreasing already gives a superadditive translated affine tail. An arbitrary exponentially small oscillation does not meet that condition.

The [analytic obstruction](product-tail-obstruction.md) shows why an asymptotic series with all inverse-power coefficients zero cannot be substituted for eventual exact affinity. A finite impurity cancels a residue offset, and the remaining exponentially small sign oscillation can violate every possible product charge unit.

## Free realization of balanced offsets

The cancellation mechanism itself has an admissible free-CFT realization, without its dangerous oscillating remainder. In three dimensions, take a free complex scalar of charge three and a free Dirac fermion of charge seven. Their lowest one-particle dimensions are \(1/2\) and \(1\). The cheapest extensive slope is \(\lambda=1/6\), from the scalar.

The two fermion modes in the lowest sphere shell each have residual energy

\[
1-\frac76=-\frac16.
\]

All higher positive-charge fermion modes have positive residual energy, and antiparticles also cost positive residual energy. At sufficiently large positive charge, the minimum therefore has residue offsets

\[
\beta_0=0,\qquad \beta_1=-\frac16,\qquad
\beta_2=-\frac13
\qquad(\bmod\ 3).
\]

Now tensor with a free complex scalar of charge two and dimension \(1/2\). Its positive-charge-one-particle residual relative to \(\lambda\) is

\[
\frac12-\frac26=\frac16.
\]

For total charge divisible by three, one charge-seven fermion plus one charge-two scalar has exactly zero residual cost. Two lowest-shell fermions plus two charge-two scalars do as well. The pure charge-three scalar tower supplies the same energy. Thus the product remains exactly additive on its charge-three lattice; there is no exponentially small correction in this free example.

This example shows that finite spin multiplicity and local free-field structure do not forbid balanced negative offsets. It does not provide an interacting deformation with the required oscillation. A free charged scalar is a decoupled sector, so preserving an exact extensive carrier while creating a new interacting impurity correction is itself a nontrivial CFT-construction problem. A protected composite carrier would be a more appropriate candidate, but its global spectral bounds and other charged branches must also be checked.

## Scope

The results isolate three different situations. Common effective slope with nonpositive offsets has the broader closure theorem in [the companion note](product-tail-equal-slope.md), even without inverse-power control. Unequal slopes with a controlled nonzero algebraic correction are covered by the corollary above. A zero-offset impurity balance can instead expose oscillations smaller than every algebraic order, as the abstract analytic construction demonstrates.

None of occupancy, CPT symmetry, a positive unitarity gap, or finite state count alone excludes that sequence-level construction. No complete CFT realizing the adverse oscillation has been identified. The new product theorem is therefore a conditional affirmative class and a reduction of the remaining product obstruction, not a full resolution of the research target.
