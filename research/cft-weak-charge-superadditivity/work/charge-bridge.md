# Quantitative charge bridge

Status: exact spectral identities and conditional deductions, 2026-11-15; no general CFT bound sufficient to settle the target has been derived. Independent review is pending.

The [charge-support argument](charge-support.md) proves occupancy without bounding energy. This note isolates the missing quantitative statement and records why several nearby bootstrap results cannot simply supply it.

## Spectral estimate

Let \(D|q\rangle=f(q)|q\rangle\), with \(\langle q|q\rangle=1\), and let \(A\) have internal charge \(k\). Suppose \(\psi_q=A|q\rangle\) is nonzero and normalizable. A smeared or Euclidean-regulated insertion can be used; the following argument only needs the stated vector to exist. Define, for \(t>0\),

\[
Z_q(t)=
\frac{\langle\psi_q,e^{-t(D-f(q))}\psi_q\rangle}
{\|\psi_q\|^2}.
\]

Its positive spectral measure is supported at energy transfers

\[
\omega\ge f(q+k)-f(q).
\]

Consequently,

\[
Z_q(t)\le e^{-t[f(q+k)-f(q)]},
\qquad
\boxed{\ f(q+k)-f(q)\le-\frac1t\log Z_q(t)\ }.
\]

This is an exact inequality for every admissible preparation, including spinning states and fermionic insertions. If \(\psi_q\) is in the form domain of \(D\), the variational principle also gives

\[
f(q+k)-f(q)
\le
\frac{\langle\psi_q,D\psi_q\rangle}{\|\psi_q\|^2}-f(q).
\]

When the products and commutator are defined on a common appropriate domain, this becomes

\[
f(q+k)-f(q)
\le
\frac{\langle q|A^\dagger[D,A]|q\rangle}
{\langle q|A^\dagger A|q\rangle}.
\]

Thus an upper estimate on an unnormalized matrix element alone is insufficient: the denominator can be small, and \(A|q\rangle\) can even vanish. Nor does a fixed-field energy estimate by itself bound the normalized energy transfer. The nonzero-product argument from clustering may choose a suitable insertion separately for each \(q\); it provides no uniform lower estimate for these norms.

### Uniform criterion

Suppose one can prepare charge-\(+1\) and charge-\(-1\) states from every sufficiently large charge ground state with normalized moments satisfying, at some positive times \(t_q\),

\[
Z_q^{\pm}(t_q)\ge
\exp[-t_q\varepsilon_q f(q)],
\qquad \varepsilon_q\longrightarrow0.
\]

Then

\[
f(q\pm1)\le(1+\varepsilon_q)f(q).
\]

Applying the minus estimate at \(q+1\) gives

\[
\frac1{1+\varepsilon_{q+1}}
\le\frac{f(q+1)}{f(q)}
\le1+\varepsilon_q,
\]

so \(f(q+1)/f(q)\to1\). The same conclusion holds for every fixed finite charge shift by iteration. Here \(f(q)\to\infty\) follows directly from finite-dimensionality below each energy cutoff: distinct charges require distinct states.

This would rule out the alternating linear/quadratic growth used in the abstract [weak-factor convolution obstruction](product-spectrum.md#weak-factor-obstruction), while allowing the exact free-scalar adjacent-charge oscillation in [charge support](charge-support.md#exact-limitation-from-a-free-theory).

It would still not prove weak superadditivity. For example, \(f(q)=a|q|+b/|q|\) for \(q\ne0\), \(a,b>0\), has \(f(q+1)/f(q)\to1\) and bounded positive-charge increments, but

\[
f(2q)-2f(q)=-\frac{3b}{2q}<0
\]

for every positive integer \(q\). Residue regularity and the sign of the first nonadditive correction are different questions.

## Large-spin route

Consider the restricted situation where scalar operators \(O_q,O_k\) of the desired charges are available. If their charged OPE contains a large-spin family with

\[
\Delta_{\ell,q}
=\Delta(O_q)+\Delta(O_k)+\ell+\gamma_{\ell,q},
\qquad
\gamma_{\ell,q}\longrightarrow0
\quad(\ell\to\infty,\ q\text{ fixed}),
\]

then each such operator gives

\[
f(q+k)\le
\Delta(O_q)+\Delta(O_k)+\ell+\gamma_{\ell,q}.
\]

Even if \(O_q\) is a sector ground state, this becomes useful at leading order only after finding an actual spin \(\ell_q\) for which

\[
\ell_q+|\gamma_{\ell_q,q}|=o(f(q)).
\]

The quantifiers in fixed-external-operator lightcone asymptotics do not furnish this: for each \(q\), the spin required to reach a specified error can depend on the entire heavy-operator correlator. Existence of infinitely many operators with bounded twist also does not bound their dimensions, since \(\Delta=\tau+\ell\). Finally, the target permits charged ground states of arbitrary spin, so a scalar-only theorem needs an additional extension or reduction.

The rigorous result of [van Rees, *Theorems for the Lightcone Bootstrap*, 2412.06907](https://arxiv.org/abs/2412.06907) treats an identical-scalar four-point function with a discrete spectrum and twist gap. Its fixed-correlator, large-spin conclusion does not state the mixed heavy-charge estimate above. The displayed family is therefore a conditional input here, not an assertion that this theorem proves it for every charged pair.

[Kundu, *A generalized Nachtmann theorem in CFT*, 2002.12390, equations 1.5–1.6](https://arxiv.org/abs/2002.12390) supplies lower bounds on mixed-OPE minimal twists in terms of reflection-symmetric OPE twists. Such bounds constrain a different side of the spectrum from the upper dimension estimate needed here. The reflection-symmetric theorem cannot be relabeled as a superadditivity theorem in internal charge.

## Crossing limitation

The positive spectral measure above is directly accessible through mixed charged correlators. Crossing remains a promising source of a lower bound on \(Z_q(t)\), but the following shortcuts are not justified.

* Radial Hilbert-norm convergence holds separately for each choice of external operators. It does not, on its own, control a family in which a ground-state operator and its dimension change with \(q\). The exponential convergence result of [Pappadopulo–Rychkov–Espin–Rattazzi, 1208.6449v3](https://arxiv.org/abs/1208.6449v3) provides fixed-correlator tail control; turning it into the required normalized uniform lower bound is an additional problem.
* The large-charge mixed-correlator analysis of [Jafferis–Mukhametzhanov–Zhiboedov, 1710.11161](https://arxiv.org/abs/1710.11161) assumes a large-charge expansion and a macroscopic limit, then studies a finite-trajectory truncation. Those hypotheses are not consequences established for the full class in this task.
* [Ghosh–Kaviraj–Paulos, 2107.00041v2, Section 3.3](https://arxiv.org/html/2107.00041v2#S3.SS3) exhibit relaxed one-dimensional charged crossing solutions with no operators in a selected nonsinglet channel. Their construction permits extra dimension-zero nonsinglets; Section 6.1 explicitly discusses removing these. The construction therefore cannot be used as a counterexample to a charged-gap bound under this task's unique-vacuum assumption. Conversely, the paper does not establish the needed unique-vacuum, heavy-charge bound.

The last point is a constraint on how that result is used, not evidence that a useful bound is impossible. In \(d\ge3\), the positive unitarity gap above the unique vacuum offers information absent from the relaxed crossing cone. Exploiting it while keeping uniform control of the external dimension is a concrete remaining bootstrap problem.

## Next question

A useful quantitative target is a lower bound on the normalized charged spectral moment \(Z_q(t)\), or a bound on the first appreciable charged spectral weight, that is uniform in the external ground-state charge. Polynomial upper bounds on OPE coefficients, existence of arbitrarily high-spin towers, and support alone each leave a normalization or onset gap. Even a successful residue bridge must subsequently be supplemented by information controlling the exact superadditivity defect.

The subsequent [moment-limit analysis](charge-moment-limit.md) computes the optimized moment under a local-cyclicity premise and proves a sharper obstruction in the stated bounded graded-net framework: preparations approaching its exact spectral optimum have success probability tending to zero. It also separates a lower-moment residue bridge from an upper-moment superadditivity estimate. Neither cyclicity nor thermal nuclearity supplies the missing quantitative sign information.
