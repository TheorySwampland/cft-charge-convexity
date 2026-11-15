# Charge-dependent tunneling in quantum mechanics

Status: exact quantum-mechanical construction and a finite-matrix spectral lemma, 2026-11-15; pending external review. One fixed local differential Hamiltonian has a faithful compact integer charge, a unique zero-energy vacuum, a discrete finite-low-energy spectrum, and charge-conjugate ground energies

\[
E_{\min}(q)=\omega|q|+\lambda_0(q),
\qquad 0<\lambda_0(q)\le C\sqrt{|q|}\,e^{-c|q|}
\quad(q\ne0).
\]

Every positive charge unit fails superadditivity, although the positive-charge spectrum agrees with \(\omega q\) to every algebraic order. The correction comes from a flat holonomy in a genuine differential spectral problem, rather than assigning an arbitrary sequence of energies.

**This is quantum mechanics, not an admissible CFT counterexample.** Its oscillator and charge-dependent transverse potential do not define a local \(d\ge3\) conformal field theory, its stress tensor, or its operator product expansion. In particular, the transverse terms are not the angular operator of the conformal moduli cone considered in the CFT notes.

The factorization uses the deformed-derivative construction underlying [Witten's supersymmetry and Morse theory](https://people.maths.ox.ac.uk/beem/papers/morse_theory_witten.pdf). The charge-dependent flat connection implements the holonomy mechanism of the [Aharonov–Bohm effect](https://journals.aps.org/pr/abstract/10.1103/PhysRev.115.485). The Hamiltonian and all spectral claims below are derived explicitly here.

## Why an off-diagonal cosine is insufficient

Two exactly degenerate states with Hermitian mixing have matrix

\[
\begin{pmatrix}E_0&t(q)\\\overline{t(q)}&E_0\end{pmatrix},
\]

whose lower eigenvalue is \(E_0-|t(q)|\). A phase multiplying one hopping amplitude cannot yield a signed correction \(t\cos(q\theta)\) to the ground energy. Rephasing the two basis states removes that phase. On a tree, the same operation removes every edge phase; on a graph with cycles, only the products of phases around cycles are invariant.

There is a stronger useful bound. Suppose a fixed-size Hermitian effective matrix has the form

\[
H(q)=\omega q I+e^{-Sq}T(q),\qquad S>0,
\]

where every diagonal entry of \(T\) vanishes, every entry has magnitude at most \(C\), and for every sufficiently large \(q\) some off-diagonal entry has magnitude at least \(c>0\). If the matrix size is \(d\), the variational principle on that two-dimensional subspace and the operator norm bound give

\[
c\le-\lambda_{\min}(T(q))\le dC.
\]

Writing the resulting ground energy as \(\omega q-e^{-Sq}a(q)\), with \(c\le a(q)\le dC\), gives, for large positive \(x,y\),

\[
E(x+y)-E(x)-E(y)
\ge e^{-Sx}\bigl[c-dC e^{-Sy}\bigr]\ge0.
\]

Arbitrary phases around cycles therefore do not defeat eventual superadditivity under these amplitude and zero-diagonal hypotheses. Interference that suppresses all relevant edge amplitudes, or nonperturbative diagonal terms, lies outside the lemma. The exact construction below includes the latter through a positive factorized operator; its local-well diagonal energies are not exactly equal to the all-orders baseline.

## One fixed local Hamiltonian

Take

\[
\mathcal H=L^2(\mathbb R^2_z\times S^1_x),
\qquad x\sim x+1,
\qquad \omega>0.
\]

The compact charge is the angular momentum in the two configuration coordinates \(z=(z_1,z_2)\):

\[
Q=-i(z_1\partial_{z_2}-z_2\partial_{z_1}),
\qquad e^{2\pi iQ}=1.
\]

Every integer charge occurs, so this circle acts faithfully. This is a configuration-space symmetry of quantum mechanics; it is not being identified with an allowed internal circle of a higher-dimensional CFT.

Let \(w(x)\) be a smooth periodic Morse function with finitely many minima. A concrete two-well choice is

\[
w(x)=1-\cos(4\pi x).
\]

Fix one real parameter \(\vartheta\) such that \(\vartheta/(2\pi)\) is irrational, and define

\[
H_{\rm osc}=-\frac12\Delta_z+\frac{\omega^2}2|z|^2-\omega,
\qquad
\mathcal A=\partial_x-i\vartheta Q+Qw'(x),
\]

\[
\boxed{\mathcal H_{\rm qm}=H_{\rm osc}+\mathcal A^\dagger\mathcal A.}
\tag{1}
\]

Use the positive Friedrichs realization, equivalently the separated self-adjoint direct sum described below. The expanded transverse operator is

\[
\mathcal A^\dagger\mathcal A
=-(\partial_x-i\vartheta Q)^2+Q^2w'(x)^2-Qw''(x).
\]

It is a second-order differential operator with smooth coefficients on the configuration space. The angular vector field defining \(Q\) is smooth at \(z=0\); no singular angular-coordinate operator is introduced there. The parameters and differential expression are fixed once and for all, before selecting a charge sector.

Since \(H_{\rm osc}\) commutes with \(Q\) and with the transverse operator, separation is exact. Its radial oscillator energies at fixed charge are

\[
\omega(2n+|q|),\qquad n=0,1,2,\ldots.
\]

The transverse operator in that sector is

\[
L_q=A_q^\dagger A_q,
\qquad A_q=\partial_x-i\vartheta q+qw'(x),
\]

on periodic functions. Denote its lowest eigenvalue by \(\lambda_0(q)\). Then

\[
E_{\min}(q)=\omega|q|+\lambda_0(q)
\tag{2}
\]

without any approximation.

## Exact holonomy obstruction

Positivity implies \(\lambda_0(q)\ge0\). Equality is equivalent to a nonzero periodic solution of \(A_q\psi=0\). Its general solution is

\[
\psi(x)=C\exp\bigl(i\vartheta qx-qw(x)\bigr).
\]

Periodicity of \(w\) gives

\[
\boxed{\lambda_0(q)=0\quad\Longleftrightarrow\quad e^{i\vartheta q}=1.}
\tag{3}
\]

The operator is elliptic on a compact circle, so its minimum is attained; absence of a kernel means a strictly positive minimum. The irrational choice of \(\vartheta/(2\pi)\) therefore gives \(\lambda_0(q)>0\) at every nonzero integer charge.

The flat connection can be removed on any contractible interval by a phase transformation. Globally this changes the boundary condition by \(e^{i\vartheta q}\). Integral charge does not force the holonomy \(e^{i\vartheta}\) to have finite order: \(\vartheta\) is any real coupling modulo \(2\pi\). If instead \(\vartheta/(2\pi)=p/s\) is rational, (3) gives the exactly additive charge-\(s\) lattice. This cleanly separates compactness of the charge group from arithmetic of a flat connection.

## Exponential upper bound

Take \(q>0\), and choose a coordinate interval containing one nondegenerate minimum, normalized to \(w=0\), but not wrapping around the circle. Choose a smooth cutoff \(\chi\) supported in that interval, equal to one near the minimum, and with

\[
w(x)\ge b>0\quad\text{on }\operatorname{supp}\chi'.
\]

The periodic trial function

\[
\psi_q(x)=e^{i\vartheta qx-qw(x)}\chi(x)
\]

is well-defined by extending it as zero outside the chosen interval. The connection and the local superpotential cancel exactly:

\[
A_q\psi_q=e^{i\vartheta qx-qw(x)}\chi'(x).
\]

Its Rayleigh quotient is therefore

\[
\frac{\langle\psi_q,L_q\psi_q\rangle}{\|\psi_q\|^2}
=\frac{\int e^{-2qw}|\chi'|^2\,dx}
{\int e^{-2qw}|\chi|^2\,dx}.
\]

The numerator is at most \(C_1e^{-2bq}\). Nondegeneracy of the minimum gives \(w(x)\le C_2x^2\) in a local coordinate, so integration over \(|x|\le c_1q^{-1/2}\) bounds the denominator below by \(c_2q^{-1/2}\). Consequently

\[
\boxed{0<\lambda_0(q)\le C\sqrt q\,e^{-2bq}.}
\tag{4}
\]

The estimate is uniform in the holonomy. In the two-well example, disjoint cutoffs give two independent trial states with the same exponential estimate; the min–max principle places the two lowest transverse levels below such a bound. Their local perturbative energies agree to every algebraic order. The global boundary condition still forbids an exact zero.

Equation (4) proves the needed all-orders flatness directly. No instanton prefactor, dilute-gas approximation, or claimed signed cosine formula is needed.

## Charge conjugation and discrete spectrum

For any real periodic \(w\),

\[
\overline{A_{-q}}=-A_q^\dagger,
\qquad
\overline{L_{-q}}=A_qA_q^\dagger.
\]

The positive spectra of \(A_q^\dagger A_q\) and \(A_qA_q^\dagger\) coincide, by applying \(A_q\) or \(A_q^\dagger\) to a positive-energy eigenfunction. Their zero kernels both have dimension one when \(e^{i\vartheta q}=1\), and zero otherwise, as follows by solving the two first-order equations. Hence their full spectra agree, giving

\[
\lambda_0(-q)=\lambda_0(q),\qquad E_{\min}(-q)=E_{\min}(q).
\]

This establishes charge-even spectral data without assuming a CFT CPT theorem. For the displayed cosine choice there is also an explicit antiunitary symmetry: complex conjugation combined with \(x\mapsto x+1/4\) preserves (1) and reverses \(Q\), because the shift sends \(w'\) and \(w''\) to their negatives.

At \(q=0\), \(L_0=-\partial_x^2\) has a unique constant zero mode. Together with the unique oscillator ground state, it gives one zero-energy state of (1). All nonzero charges cost at least \(\omega|q|\).

For any finite energy cutoff, this lower bound permits only finitely many charges. The oscillator bound then permits only finitely many radial quantum numbers. For each such pair, the elliptic circle operator \(L_q\) has finitely many eigenvalues below the remaining cutoff. Thus the full Hamiltonian has compact resolvent and finitely many states below every finite energy cutoff.

## Every charge unit fails

For irrational holonomy, (2)–(4) give

\[
E_{\min}(q)>\omega q\quad(q>0),
\qquad
\frac{E_{\min}(q)}q\longrightarrow\omega.
\]

If any charge unit \(q_0>0\) were superadditive for every positive pair, iteration would imply

\[
\frac{E_{\min}(nq_0)}{nq_0}
\ge\frac{E_{\min}(q_0)}{q_0}>\omega
\]

for every \(n\), contradicting the limit. Every charge unit therefore fails. This is an exact statement about the fixed Hamiltonian, not a limit in which the theory or its holonomy changes with charge.

There is no conflict with the finite-matrix lemma at the beginning. In a local-well basis, factorization produces nonperturbative diagonal contributions as well as hopping terms. The variational statement that the ground eigenvalue is below the lowest exact diagonal entry does not put it below the common all-orders value \(\omega q\). Holonomy frustrates the global first-order zero-mode equation, giving a positive energy that is invisible to every inverse-charge coefficient.

The model demonstrates that compact integral charge, finite wells, positivity, a unique vacuum, and all-orders linear asymptotics do not by themselves eliminate nonperturbative spectral obstructions. A CFT argument would need additional conformal and operator-algebra information. Transferring this oscillator's charge-dependent transverse terms to a conformal moduli EFT, or treating them as a completed \(d\ge3\) CFT, would be unjustified.
