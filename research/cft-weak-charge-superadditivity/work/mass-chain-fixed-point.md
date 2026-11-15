# Fixed point of the polynomial mass chain

The [doubled twelve-real-field mass chain](polynomial-mass-chain.md) has a numerically isolated one-loop fixed point with a classical cone parameter \(\kappa^2\simeq0.128107<1/3\) and an exactly signed heavy mass pair. At that root, the intended \(\Phi,Y\) branch also maximizes the classical charge-to-energy ratio over all charged flat directions. The heavy mass separation is moderate, so its full fluctuation matrix must be retained. These results remove a one-loop algebraic and a classical competing-branch obstruction; they do not establish a three-dimensional counterexample.

The symmetry analysis gives eleven real cubic invariants. Two phases are removable by orthogonal field redefinitions, leaving a nine-real-coupling representative whose beta function closes. The simpler rank-\(N\) model without \(A,Y\) has an exact two-coupling one-loop solution, but also has a competing \(\Psi\) moduli branch; its \(\Phi\)-branch calculation alone does not determine the projected minimum.

## Reproduction

[mass_chain_fixed_point.py](mass_chain_fixed_point.py) derives the beta tensor from the polynomial superpotential and contracts the one-loop formula of [Liendo–Rong, arXiv:2107.14515v1, equation 2.1](https://arxiv.org/html/2107.14515v1#S2). All couplings below are normalized by \(h_{ijk}=4\pi\sqrt\epsilon\,\widehat h_{ijk}\), and \(\beta_i=\epsilon B_i\).

```sh
uv run research/cft-weak-charge-superadditivity/work/mass_chain_fixed_point.py --trials 5000 --seed 614 --output research/cft-weak-charge-superadditivity/work/mass-chain-root.json
uv run research/cft-weak-charge-superadditivity/work/mass_chain_fixed_point.py --analyze-json research/cft-weak-charge-superadditivity/work/mass-chain-root.json
uv run research/cft-weak-charge-superadditivity/work/mass_chain_fixed_point.py --simple
```

[mass-chain-root.json](mass-chain-root.json) records the exploratory numerical roots. The seeded run converged on 3747 of 5000 starts and retained 342 numerically distinct representatives under the script's elementary sign conventions. Of these, 46 had nonzero \(c,d\), ten also had \(v>0>w\), and three met the cone-angle inequality. These are search observations, not a complete classification of roots or inequivalent theories. Full-tensor contraction gave zero residual for all 364 symmetric cubic components in the real nine-coupling subspace.

## Symmetry closure

Keep the charges \(q_\Phi=2\), \(q_\Psi=3\), \(q_\Chi=1\), and neutral \(A,Y\). In addition to the compact circle, use the two independent heavy-block sign reversals and the time reversal specified in the construction:

\[
A\mapsto-A,\qquad Y\mapsto Y,\qquad \Phi\mapsto\overline\Phi,
\qquad(\Psi_+,\Chi_+)\leftrightarrow(\overline\Psi_-,\overline\Chi_-).
\]

The real superpotential is odd. Charge neutrality and the heavy-block sign reversals require every heavy cubic to contain two heavy fields from one block and one light field. The resulting invariant basis consists of:

* \(A^3,A|\Phi|^2,AY^2\).
* \(A(|\Psi_+|^2+|\Psi_-|^2)\), \(A(|\Chi_+|^2+|\Chi_-|^2)\), \(Y(|\Psi_+|^2-|\Psi_-|^2)\), and \(Y(|\Chi_+|^2-|\Chi_-|^2)\).
* The real difference and imaginary sum of \(C_\pm=\overline\Phi\Chi_\pm^2\).
* The real difference and imaginary sum of \(D_\pm=\overline\Phi\Psi_\pm\overline\Chi_\pm\).

Thus there are eleven real coefficients before field redefinitions. The transformations

\[
\Chi_\pm\mapsto e^{\pm i\alpha}\Chi_\pm,
\qquad
\Psi_\pm\mapsto e^{\pm i\beta}\Psi_\pm
\]

preserve the stated time-reversal form and canonical kinetic terms. Their two independent phases remove the two mixing-coupling phases. One can consequently use the real representative

\[
\begin{aligned}
W={}&\frac u6A^3+\frac v2A|\Phi|^2+\frac w2AY^2\\
&+\frac e2A\bigl(|\Psi_+|^2+|\Psi_-|^2\bigr)
+\frac f2A\bigl(|\Chi_+|^2+|\Chi_-|^2\bigr)\\
&+\frac a2Y\bigl(|\Psi_+|^2-|\Psi_-|^2\bigr)
+\frac b2Y\bigl(|\Chi_+|^2-|\Chi_-|^2\bigr)\\
&+\frac c2\operatorname{Re}(C_+-C_-)
+d\operatorname{Re}(D_+-D_-).
\end{aligned}
\]

This representative has an additional simultaneous complex-conjugation symmetry, so its imaginary couplings remain zero under RG. The phase directions in the unreduced description are redundant field-basis directions, not evidence for a physical conformal manifold. The \(e,f\) couplings cannot be discarded: they are genuine additional interactions allowed by the original symmetry.

## Closed beta function

Define the diagonal wave-function contractions

\[
S_A=u^2+2v^2+w^2+4e^2+4f^2,
\qquad S_Y=2w^2+4a^2+4b^2.
\]

The nine beta functions are

\[
\begin{aligned}
B_u={}&-\frac u2+\frac32uS_A+2(u^3+2v^3+w^3+4e^3+4f^3),\\
B_v={}&\frac v2(S_A+8v^2+8c^2+16d^2+4uv-1)
+8fc^2+8(e+f)d^2,\\
B_w={}&\frac w2(S_A+8w^2+8a^2+8b^2+4uw-1)
+8ea^2+8fb^2,\\
B_e={}&\frac e2(S_A+8e^2+8a^2+8d^2+4ue-1)
+2wa^2+4(v+f)d^2,\\
B_f={}&\frac f2(S_A+8f^2+8b^2+16c^2+8d^2+4uf-1)
+2wb^2+4vc^2+4(v+e)d^2,\\
B_a={}&\frac a2(S_Y+8e^2+8a^2+8d^2+8ew-1)+4bd^2,\\
B_b={}&\frac b2(S_Y+8f^2+8b^2+16c^2+8d^2+8fw-1)+4ad^2,\\
B_c={}&c\left[-\frac12+(v+2f)^2+4b^2+6c^2+16d^2\right],\\
B_d={}&d\left[-\frac12+(v+e+f)^2+(a+b)^2+8c^2+8d^2\right].
\end{aligned}
\]

The subspace \(a=b=0\) is closed; it has the additional reflection \(Y\mapsto-Y\). It is especially useful because its full heavy mass spectrum on \(A=0\) is signed without a Schur-average tuning.

## Candidate root

The following numerical root lies in the \(a=b=0\) subspace:

| Coupling | Value |
| --- | --- |
| \(u\) | \(-0.365379971105102\) |
| \(v\) | \(0.0198812342240963\) |
| \(w\) | \(-0.155191821979426\) |
| \(e\) | \(0.313139611293240\) |
| \(f\) | \(-0.0864650751996526\) |
| \(a,b\) | \(0,0\) |
| \(c\) | \(0.200460588392961\) |
| \(d\) | \(0.121312958980201\) |

The maximum beta-function residual is \(8.3\times10^{-15}\) at the displayed machine-precision solution. The nine beta-Jacobian eigenvalues, in units of \(\epsilon\), are approximately

\[
-0.3261115,\ -0.2347650,\ -0.1259117,\ 0.0035626,
\ 0.2763597,\ 0.6527782,\ 0.8502425,\ 1,\ 1.7149332.
\]

The negative directions require tuning; they do not exclude a fixed point. These numerical data have not been turned into an interval-certified root statement.

On the branch \(Y=\kappa|\Phi|\),

\[
\kappa^2=-\frac vw=0.128107486403066,
\qquad c_{\rm cone}=\frac1{1+\kappa^2}=0.886440354357073.
\]

For either heavy block, with \(|\Phi|=R\), the exact Hessian eigenvalues are

\[
\frac{m}{R}=\pm0.0571321723933803,\qquad
\frac{m}{R}=\pm0.257592760786341.
\]

The normal multiplets of the light constraint have mass \(\sqrt{v(v-w)}R\simeq0.0589971901R\), comparable to the lighter heavy pair. The nominal elimination parameter \(d/c\simeq0.605171\) is not parametrically small. The favorable cone angle and signed spectrum therefore do not justify replacing the full system by one isolated Schur pair.

## Global classical branch test

The existence of a favorable branch is insufficient for the projected minimum. At this root its leading classical dominance can be established using the full charged flat locus.

### The locus with A equal to zero

Let

\[
P_\Phi=|\Phi|^2,\qquad
P_\Psi=|\Psi_+|^2+|\Psi_-|^2,\qquad
P_\Chi=|\Chi_+|^2+|\Chi_-|^2.
\]

The \(A\) equation on \(A=0\) is

\[
vP_\Phi+wY^2+eP_\Psi+fP_\Chi=0.
\]

For the canonical metric, the squared norm of the internal Killing vector divided by the total squared radius is

\[
\mathcal R=
\frac{4P_\Phi+9P_\Psi+P_\Chi}{P_\Phi+Y^2+P_\Psi+P_\Chi}.
\]

Here the positive charges are fixed to \(2,3,1\), so the normalization is that of the faithful circle in the problem. Normalize the denominator to one. Maximizing \(\mathcal R\) over nonnegative variables satisfying just the displayed linear constraint is a linear program. Every vertex pairs one positive coefficient, \(v\) or \(e\), with one negative coefficient, \(w\) or \(f\). The four possible upper-bound values are

| Pair | \(\mathcal R\) |
| --- | --- |
| \(\Phi,Y\) | \(4/(1-v/w)=3.54576141742829\) |
| \(\Psi,Y\) | \(9/(1-e/w)=2.98234604509591\) |
| \(\Phi,\Chi\) | \((4-v/f)/(1-v/f)=3.43915587672505\) |
| \(\Psi,\Chi\) | \((9-e/f)/(1-e/f)=2.73101223528699\) |

The \(\Phi,Y\) vertex is an actual solution of all F-term equations. Imposing the other equations can only shrink the feasible set, so this is the global maximum on the \(A=0\) flat locus. In particular, adding \(\Chi\) to offset the \(A\)-equation cost of a \(\Psi\) condensate does not produce a better direction.

### Exclusion of a nonzero A branch

Since \(a=b=0\), the \(Y\) equation is \(wAY=0\). A nonzero \(A\) would require \(Y=0\). Use the internal circle to make \(\Phi\) real and write \(z=|\Phi|/A\). A nonzero heavy field must lie in a kernel of one of the real blocks, so

\[
ef\pm ec z-d^2z^2=0.
\]

The two kernel blocks cannot vanish simultaneously for \(A\ne0\), \(\Phi\ne0\), and \(c,e\ne0\). For the relevant sign choice, write \(t\ge0\) for the sum of active \(\Chi\) amplitudes squared divided by \(A^2\). The kernel relation gives \(\Psi=\mp(dz/e)\Chi\). The remaining \(A\) and real \(\Phi\) equations become

\[
u+vz^2+(2f+cz)t=0,
\qquad
vz-\frac{cz+2f}{2z}t=0,
\]

after choosing the sign of \(z\) consistently with the active block. Eliminating \(t\) forces

\[
u+3vz^2=0.
\]

At the candidate root, the latter requires \(z^2=6.12604440594\), whereas the heavy-kernel equation allows only \(z^2=14.27640332287\) or \(0.237088162716\). The values are well separated. If \(\Phi=0\), the nonzero \(e,f,u\) directly exclude a nonzero \(A\) flat point. Thus this root has no \(A\ne0\) flat branch.

### Meaning of the dominance result

For a canonical homogeneous flat-cone direction, the leading fixed-charge energy is \(m_d|Q|/\sqrt{\mathcal R}\), with \(m_d=(d-2)/2\). The intended \(\Phi,Y\) direction therefore wins the leading classical minimization over the entire flat locus. The pointwise inequality \(|K|^2\le\mathcal R_{\max}|\varphi|^2\), together with positivity of spatial gradients and the charge Cauchy–Schwarz inequality, also prevents a spatial mixture of flat directions from improving this leading bound.

This conclusion concerns the canonical classical cone relevant to the weak-coupling construction. It is not a proof of the exact projected spectrum at an interacting three-dimensional fixed point. Quantum changes to the metric, fixed-point existence, and the full normal-mode matching remain essential.

## Simpler rank N model

There is a useful smaller closed cubic system,

\[
W=\sum_{i=1}^{N}\left[
\frac c2\operatorname{Re}(\overline\Phi\Chi_i^2)
+d\operatorname{Re}(\overline\Phi\Psi_i\overline\Chi_i)
\right].
\]

Use the same charges \(2,3,1\), diagonal \(O(N)\), and time reversal \(\Phi\mapsto-\overline\Phi\), \(\Psi_i\mapsto\overline\Psi_i\), \(\Chi_i\mapsto\overline\Chi_i\). Charge neutrality allows only the two displayed complex monomials and their conjugates; time reversal selects their real parts. The one-loop system is

\[
\begin{aligned}
B_c&=c\left[-\frac12+(N+4)c^2+(2N+12)d^2\right],\\
B_d&=d\left[-\frac12+(N+6)c^2+(2N+4)d^2\right].
\end{aligned}
\]

The mixed solution is exact at this order:

\[
c^2=\frac1{3N+14},\qquad
d^2=\frac1{4(3N+14)},\qquad \frac cd=2
\]

after fixing positive coupling signs. The beta-Jacobian eigenvalues are

\[
\epsilon\left\{1,-\frac4{3N+14}\right\}.
\]

Thus the mixed fixed point is a separatrix with one relevant coupling-ratio direction. The anomalous dimensions are

\[
\frac{\gamma_\Phi}{\epsilon}=N(c^2+2d^2)
=\frac{3N}{2(3N+14)},\quad
\frac{\gamma_\Psi}{\epsilon}=2d^2=\frac1{2(3N+14)},\quad
\frac{\gamma_\Chi}{\epsilon}=2(c^2+d^2)=\frac5{2(3N+14)}.
\]

On the \(\Phi\) branch, the positive heavy masses are \(c(\sqrt2\pm1)|\Phi|/2\), with exact ratio \(3-2\sqrt2\). In the formal large-\(N\), \(\epsilon=1\) limit, \(\Phi\) has dimension one, whereas \(\Psi,\Chi\) approach dimension \(1/2\). A direct three-dimensional \(1/N\) beta function is still needed to determine the mixed ratio independently of epsilon continuation.

This smaller model has an immediate global caveat: \(\Phi=\Chi_i=0\) with arbitrary \(\Psi_i\) is also classically F-flat. It carries charge three. Its leading critical behavior can compete with, and potentially undercut, the \(\Phi\) branch. The existence or sign of a correction computed only on the latter branch therefore does not decide weak superadditivity of the projected minimum. The \(A\)-dependent couplings of the twelve-field model are consequential precisely because they constrain this competing charged direction.

## Next calculation

The twelve-field root provides a concrete input for full quadratic and curvature matching: all nine couplings are specified, its heavy spectrum is signed, and its intended branch passes the global classical test. Its moderate mass separation rules out relying on the reduced two-mode determinant alone. For the smaller model, the two-coupling algebra is solved at one loop, but three-dimensional ratio running and competing-branch minimization remain the relevant obstacles.
