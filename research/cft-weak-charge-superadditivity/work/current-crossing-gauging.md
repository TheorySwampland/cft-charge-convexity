# Finite projection of a fermionic charge spectrum

Status: derived result pending external review. This is a solvable-class result obtained from a free parent, not a proof for a genuinely interacting CFT. A finite projection changes exact charge ground states and can remove all elementary charged fields. No protected scalar tower is used.

## Statement

Take finitely many complex free fermions in \(d\ge3\), with all particles of charge \(+1\) and all antiparticles of charge \(-1\). Let a finite group \(G\) act faithfully by a common unitary flavor representation \(\rho:G\to U(V)\), commuting with conformal symmetry and charge. The local fixed-point theory, whose fields and vacuum Hilbert space are the \(G\)-invariants, obeys weak charge superadditivity after faithful charge normalization. Indeed, superadditivity holds whenever both occupied positive charges exceed a fixed threshold.

This fixed-point construction inherits graded locality, the convergent OPE, positive radial energy, a unique vacuum, and finite dimension below each cutoff. The invariant free stress tensor and charge current retain their Ward identities and finite positive normalizations. Averaging approximating local states over \(G\) proves vacuum cyclicity on the invariant subspace. Thus this is an admissible local vacuum theory without needing a path-integral gauging prescription. A finite gauging with additional local sectors would require a separate analysis. The fixed-point theory retains invariant higher-spin currents.

## Uniform neutral compensation

Define
\[
H=\{g\in G:\rho(g)\text{ is scalar}\},\qquad h=|H|,\qquad \Gamma=G/H.
\]
Faithfulness makes \(H\) central and cyclic. It acts on net charge \(q\) by the scalar character to power \(q\), so invariant states require \(q\in h\mathbb Z\).

The neutral pair representation \(W=V\otimes\overline V\) is faithful on \(\Gamma\) and contains the trivial representation. There is a fixed \(K\le|\Gamma|-1\) such that \(W^{\otimes K}\) contains every irreducible representation of \(\Gamma\). To see this, write
\[
\chi_W(g)=|\chi_V(g)|^2\le(\dim V)^2.
\]
Equality holds only at the identity of \(\Gamma\). A polynomial \(P\) of degree at most \(|\Gamma|-1\) interpolates the identity indicator using the finitely many distinct values of \(\chi_W\). Thus, for any irreducible \(R\),
\[
\langle\chi_R,P(\chi_W)\rangle_\Gamma=\frac{\dim R}{|\Gamma|}>0.
\]
Some power \(W^{\otimes k}\), \(k\le K\), must contain \(R\). Since \(1\subset W\), it also occurs in \(W^{\otimes K}\). Take \(K=0\) if \(\Gamma\) is trivial.

Let \(F(q)\) be the parent charge ground energy. If \(q\in h\mathbb Z\), every irreducible component \(R\) of its ground eigenspace descends to \(\Gamma\), and \(R^*\subset W^{\otimes K}\). Add \(K\) particle–antiparticle pairs, using distinct particle modes above the entire partially occupied Fermi level and distinct fixed low antiparticle modes. The positive-charge parent ground state has no antiparticles. Every chosen spatial mode supports its full flavor representation; all added modes are previously empty. The creation map from the ground eigenspace tensored with \(W^{\otimes K}\) is therefore injective and equivariant. The singlet in \(R\otimes R^*\) gives a nonzero invariant state at the same charge.

Free sphere energies increase in integer steps. The added particle modes can lie within \(K\) levels of the Fermi level, and the antiparticle cost is constant. Consequently, with \(r=1/(d-1)\) and a fixed \(C\),
\[
0\le f_G(q)-F(q)\le Cq^r,\qquad q\in h\mathbb Z_{>0}.
\tag{1}
\]
Increase \(C\) to cover finitely many small charges. This also proves that every multiple of \(h\) is occupied, so the faithful physical charge is \(q/h\).

## Uniform positive defect

List particle energies with spin and flavor multiplicity as \(\varepsilon_1\le\varepsilon_2\le\cdots\). Free Dirac sphere levels are \(n+(d-1)/2\), with degeneracy of order \(n^{d-2}\). Hence
\[
\varepsilon_n\sim cn^r,\qquad
F(q)=\sum_{j=1}^q\varepsilon_j\sim\frac{c}{r+1}q^{r+1},\qquad c>0.
\]
The formula for \(F\) is the unrestricted charge minimum: removing any particle–antiparticle pair strictly lowers positive free energy.

For \(y\ge x>0\),
\[
F(x+y)-F(x)-F(y)
=\sum_{i=1}^x(\varepsilon_{y+i}-\varepsilon_i)
\ge x\varepsilon_y-F(x).
\]
Choose \(0<\epsilon<r/(r+2)\). The asymptotic limits supply a uniform \(N\) such that
\[
F(x+y)-F(x)-F(y)\ge\kappa xy^r,\qquad y\ge x\ge N,
\]
where
\[
\kappa=c\left((1-\epsilon)-\frac{1+\epsilon}{r+1}\right)>0.
\]
Equation (1), dropping the nonnegative projection correction at \(x+y\), now gives
\[
f_G(x+y)-f_G(x)-f_G(y)
\ge\kappa xy^r-C(x^r+y^r)
\ge(\kappa x-2C)y^r.
\]
This is nonnegative for occupied \(x,y\) with \(\min(x,y)\ge\max(N,2C/\kappa)\). Choose a raw \(q_*\in h\mathbb Z_{>0}\) above that threshold; the physical generator is \(q_0=q_*/h\). The estimate is uniform in arbitrarily unequal pairs, establishing the exact weak property.

## Scope

A finite flavor projection costs a bounded number of particles near the Fermi surface. The parent defect grows by an additional factor of the smaller charge, which dominates that cost. This proves a finite-projection closure theorem for the specified free-fermion class.

The argument does not extend as written to continuous gauge groups, interacting charged particles, or differently charged parent species. It therefore does not provide the requested genuinely interacting solvable example or resolve the full conjecture. It is kept separate from the crossing-functional obstruction to preserve this distinction.
