# Exact Cartan-circle lattice in four-dimensional N4 Yang–Mills

Status: an exact interacting subclass application of the superconformal algebra and half-BPS ring. In four-dimensional \(\mathcal N=4\) \(SU(N)\) Yang–Mills, \(N\ge2\), every allowed closed internal circle in the R-symmetry group has an exactly additive occupied charge lattice. The argument includes all spins and fermion parities and needs no large-charge or large-\(N\) approximation. This is a standard superalgebra consequence worked out for the specified charge convention, not a resolution for general flavor circles or general CFTs.

## Full-spectrum bound

Choose the Cartan generators \(J_1,J_2,J_3\) of \(SO(6)_R\) so the three complex adjoint scalars \(Z_i\) have charge \(+1\) under \(J_i\) and zero under the others. Any closed R-circle is conjugate to

\[
Q=a_1J_1+a_2J_2+a_3J_3,
\qquad A=\max_i|a_i|>0.
\]

The coefficients must obey the actual global integrality convention on the full local algebra, including its fermions. Their individual integrality is not assumed here.

The four choices of \(\mathcal N=1\) subalgebra have exact R-generators

\[
R_s=\frac23(s_1J_1+s_2J_2+s_3J_3),
\]

where

\[
s\in\{(+,+,+),(+,-,-),(-,+,-),(-,-,+)\}.
\]

In each subalgebra, positivity of the spinor-traced radial supercharge anticommutators gives

\[
D\pm\frac32R_s\succeq0.
\]

Taking the spinor trace cancels the Lorentz generators, so this statement applies to every state, not only scalar superconformal primaries. The normalization and R-charge weights follow from the radial superconformal algebra in [Kinney–Maldacena–Minwalla–Raju, Appendix A.1 and Appendix C.1](https://arxiv.org/pdf/hep-th/0510251).

The four sign vectors and their negatives exhaust all eight combinations. Since the Cartan generators commute, their simultaneous eigenstates therefore obey

\[
\boxed{D\ge |J_1|+|J_2|+|J_3|.}
\]

In particular,

\[
|Q|\le A(|J_1|+|J_2|+|J_3|)\le AD,
\qquad
\boxed{D\ge\frac{|Q|}{A}.}
\tag{1}
\]

The bound covers unprotected operators, descendants, arbitrary spin, and all additional charges. It supplies the ingredient missing from a protected upper bound alone.

## Saturating tower and charge normalization

Choose \(i\) with \(|a_i|=A\), and use \(Z_i\) or its complex conjugate so that the quadratic Casimir operator has positive charge. Denote its half-BPS chiral-ring class by

\[
\mathcal O=\operatorname{Tr}Z_i^2
\quad\text{or}\quad
\operatorname{Tr}(\overline Z_i)^2.
\]

Define \(q_0\) to be its **actual charge in the specified integral circle normalization**. Then

\[
q_0=2A\in\mathbb Z_{>0},\qquad \Delta_{\mathcal O}=2.
\]

This definition avoids assigning a period using only the scalar charges while overlooking the fermions. The equality to \(2A\) follows from the chosen Cartan convention; its integrality follows from the problem's charge normalization on local operators.

The half-BPS classes built from one complex scalar have protected dimension equal to their polynomial degree. Their representation and protection are discussed in [Dolan–Osborn, introduction and section 5](https://arxiv.org/pdf/hep-th/0209056). At finite \(N\), the powers \(\mathcal O^n\) are nonzero: on the commuting Coulomb-branch configuration

\[
Z_i=\operatorname{diag}(v,-v,0,\ldots,0),
\]

they evaluate to \((2v^2)^n\ne0\) for \(v\ne0\). Trace identities can relate single-trace and multi-trace expressions, but cannot make this polynomial nilpotent. Thus for every \(n\ge1\), a nonnull protected local operator has

\[
Q=nq_0,
\qquad \Delta=2n.
\]

Combining this state with (1) gives

\[
\boxed{\Delta_{\min}(nq_0)=2n
\qquad(n\ge1).}
\tag{2}
\]

Every sector in this lattice is occupied, and every positive pair obeys exact equality in the conjectured superadditivity inequality. No onset scale, asymptotic remainder, or extrapolation in \(N\) occurs.

## Scope

Equation (2) applies to the usual finite-rank \(\mathcal N=4\) \(SU(N)\) CFT and every allowed closed R-circle, including arbitrary Cartan mixtures and either sign of their coefficients. The proof is unchanged across its conformal manifold. It is a concrete application of [the exact protected-tower criterion](protected-tower.md), with a global bound for the chosen mixed generator rather than only one preferred R-direction.

This result is logically separate from [the singular hyperkähler quotient theorem](hyperkahler-stratum.md). A circle that is a flavor symmetry in an \(\mathcal N=2\) description of \(\mathcal N=4\) Yang–Mills still belongs to the full \(\mathcal N=4\) R-symmetry algebra, so the larger algebra supplies the lower bound. A generic flavor circle in a theory with only \(\mathcal N=2\) supersymmetry does not have that property. Its aligned Higgs-orbit tower remains an upper bound unless further full-spectrum information is established.
