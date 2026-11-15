# Full-supermultiplet forward positivity

Status: derived at the leading local four-derivative order around a flat nonzero modulus; pending external review. This is not a UV-complete CFT construction.

Including fermionic and mixed boson–fermion forward scattering does not eliminate every adverse axio-dilaton coefficient vector. Two ingredients establish this statement: a three-dimensional \(\mathcal N=1\) Ward-identity argument fixes the entire local forward coefficient from its scalar block, and healthy massive supermultiplet exchanges provide a crossing-compatible positive spectral example with \(K=32c_1+c_5<0\).

The inputs are the locally free two-derivative light theory and the formal superconformal completion in [supersymmetry-constraint.md](supersymmetry-constraint.md). The scalar coefficient convention and its nonlinear conformal relation are those of [positivity-completion.md](positivity-completion.md):

\[
\mathcal L_4=\frac1{v^6}\left[
A(\partial\varphi)^4+B(\partial\pi)^4
+C(\partial\varphi)^2(\partial\pi)^2
+D(\partial\varphi\cdot\partial\pi)^2\right],
\]

\[
C=-A-\frac D4,
\qquad
K=5A+B+3C=2A+B-\frac{3D}{4}.
\]

## Forward Ward identity

Each real massless \(\mathcal N=1\) scalar multiplet contains one boson \(b_i\) and one Majorana-fermion state \(f_i\). On its two-dimensional statistics space, take fermion parity to be the Pauli matrix \(Z\) and the nonzero on-shell supercharge to be proportional to \(X\). The flavor label \(i\) is unchanged by the supercharge.

Choose opposite null momenta in the center-of-mass frame. Their real spinors can be aligned with the two coordinate axes. After removing a common positive normalization, the two total supercharges and parity on the ordered two-particle statistics basis \((bb,bf,fb,ff)\) are

\[
Q_1=X\otimes I,
\qquad Q_2=Z\otimes X,
\qquad P=Z\otimes Z.
\]

The \(Z\) in \(Q_2\) is the graded tensor-product sign. Flavor is an additional ordered-pair space \(V\otimes V\).

A Hermitian forward amplitude matrix commuting with both supercharges and parity has the form

\[
\mathsf M=I_4\otimes\mathsf F
+(X\otimes Y)\otimes\mathsf G,
\qquad
\mathsf F^\dagger=\mathsf F,
\quad\mathsf G^\dagger=\mathsf G.
\]

This follows by expanding its statistics part in the sixteen Pauli products and retaining the products commuting with \(Q_1,Q_2,P\). The only survivors are \(I_4\) and \(X\otimes Y\). Its even and odd blocks are respectively

\[
\mathsf M_{\mathrm{even}}
=\begin{pmatrix}\mathsf F&-i\mathsf G\\i\mathsf G&\mathsf F\end{pmatrix},
\qquad
\mathsf M_{\mathrm{odd}}
=\begin{pmatrix}\mathsf F&i\mathsf G\\-i\mathsf G&\mathsf F\end{pmatrix}.
\]

Thus Ward identities alone would allow an additional matrix \(\mathsf G\): full positive semidefiniteness would require \(\mathsf F+\mathsf G\ge0\) and \(\mathsf F-\mathsf G\ge0\), whereas the scalar block only tests \(\mathsf F\ge0\).

## Locality removes the extra matrix at four derivatives

The matrix \(\mathsf G\) is proportional to the forward conversion amplitude \(bb\to ff\). Consider a local four-derivative contact amplitude in all-outgoing three-dimensional spinor variables, with scalar legs 1,2 and fermion legs 3,4.

Writing \(p_{\alpha\beta}=\lambda_\alpha\lambda_\beta\), a Lorentz scalar polynomial is built from brackets \(\langle ij\rangle=\epsilon^{\alpha\beta}\lambda_{i\alpha}\lambda_{j\beta}\). The \(p^4\) amplitude is homogeneous of bracket degree four. Its spinor degree on each scalar leg is even and on each fermion leg is odd, because \(\lambda_i\mapsto-\lambda_i\) leaves a scalar state unchanged and changes the sign of a fermion state. These statements include the external fermion wavefunctions; an operator with two fermions at this order has three explicit spacetime derivatives.

Physical forward conversion identifies the incoming and outgoing momenta leg by leg. After crossing the incoming legs to all-outgoing conventions,

\[
\lambda_1\parallel\lambda_3,
\qquad
\lambda_2\parallel\lambda_4,
\]

with harmless complex crossing phases. Any surviving bracket must join \(\{1,3\}\) to \(\{2,4\}\). A surviving degree-four monomial would therefore contain exactly four spinors from each group. But the first group contains one scalar and one fermion, so its spinor degree must be odd. This contradiction forces every monomial to vanish.

No parity-invariance assumption is used: contractions with the three-dimensional epsilon tensor also reduce to bracket polynomials. The argument applies to every flavor assignment. Consequently

\[
\boxed{\mathsf G_{p^4}=0,
\qquad \mathsf M_{p^4}=I_4\otimes\mathsf F_{p^4}.}
\]

It also shows that a supersymmetric local four-point interaction invisible in the scalar amplitude cannot change any forward partner coefficient at this order. This removes the ambiguity from additional purely fermionic completion terms for the present forward test.

The result concerns the local coefficient after any massless exchange has been removed. Here the two-derivative theory is free in local Cartesian field coordinates, so no two-derivative cubic vertex combines with a four-derivative vertex to produce an exchange contribution at \(p^4\). Two four-derivative cubic vertices start at higher order. The argument does not set the full absorptive conversion amplitude to zero, and it does not apply at odd derivative order.

## Matrix consequence

The scalar coefficient in the ordered flavor-pair basis \((11,22,12,21)\) is

\[
\mathsf F=
\begin{pmatrix}
4A&C+D/2&0&0\\
C+D/2&4B&0&0\\
0&0&D&C+D/2\\
0&0&C+D/2&D
\end{pmatrix}.
\]

Each eigenvalue of this matrix occurs four times in the complete sixteen-state forward coefficient. In particular, the first adverse tuple \((A,B,C,D)=(1,1,-3,8)\) still has only positive eigenvalues, namely \(3,5,7,9\), each with multiplicity four.

Matrix positivity alone is not the complete crossing-compatible dispersive condition, as explained in the scalar note. The following construction supplies the additional spectral evidence for a different adverse vector.

## Positive massive-supermultiplet exchange

Introduce two massless real multiplets \(\Phi_1,\Phi_2\) and heavy real multiplets \(H_{a,+},H_{a,-}\) with canonical heavy kinetic terms and real superpotential

\[
W=\frac M2\sum_a(H_{a,+}^2-H_{a,-}^2),
\qquad M>0.
\]

Every heavy scalar has mass squared \(M^2\). The Majorana mass signs are opposite within each pair; neither sign changes the norm of a one-particle state.

Choose the light sigma-model metric

\[
G_{\mathrm{light}}(H)=
\exp\left[2g\sum_a(H_{a,+}+H_{a,-})T_a\right],
\]

where the \(T_a\) are real symmetric two-by-two matrices. Its eigenvalues are positive. Together with the canonical heavy block, this gives a positive target metric and a standard local \(\mathcal N=1\) sigma-model action. At the vacuum \(H=0\), the light metric is the identity. The scalar potential has its classical branch at \(H=0\).

Let

\[
S_a=(T_a)_{ij}\partial\phi_i\cdot\partial\phi_j.
\]

Expanding the kinetic term gives the heavy-scalar source \(-g(H_{a,+}+H_{a,-})S_a\). Eliminating the two healthy heavy scalars at leading order yields

\[
\delta\mathcal L_{4,\mathrm{bos}}
=\frac{g^2}{M^2}\sum_a S_a^2.
\]

The higher powers of \(H\) in the exponential do not contribute to the tree four-light-particle amplitude. They avoid an artificial negative-metric region that would result from treating only the linearized metric as exact.

The cancellation of a possible lower-order supersymmetric contact is explicit. With \(J_a\) proportional to \((T_a)_{ij}D\Phi_iD\Phi_j\) and with \(\mathcal D\) denoting the conventional quadratic superspace kinetic operator, the pair gives schematically

\[
-\frac12J_a\left[(\mathcal D+M)^{-1}
+(\mathcal D-M)^{-1}\right]J_a
=\frac{J_a\mathcal D}{M^2-\mathcal D^2}J_a
=\frac1{M^2}J_a\mathcal D J_a+O(p^6).
\]

The terms proportional to \(J_a^2/M\) cancel. At vanishing light fermions and auxiliaries, \(J_a\) has only a top Grassmann component proportional to \(S_a\), producing the scalar square above. The heavy-fermion exchange and auxiliary contact terms are included by this superspace elimination.

All scalar and fermion poles have positive-norm residues. Their crossed exchanges therefore give a positive, supersymmetric, crossing-compatible pole representation of the leading forward coefficient. The microscopic action in this construction has only two-derivative sigma-model kinetic terms and a superpotential; it has no independent \(p^4\) four-light contact. Its tree four-point amplitudes grow at most as \(s\), so no twice-subtracted \(s^2\) coefficient is hidden in a large-circle term. This is a leading-order pole model, not a claim of an ultraviolet completion of the sigma model. The regime \(g^2M\ll1\) permits the heavy threshold to lie below the sigma-model strong-coupling scale.

### Adverse example

Set \(X=(\partial\varphi)^2\), \(Y=(\partial\pi)^2\), and \(Z=\partial\varphi\cdot\partial\pi\), and choose

\[
T_1=\begin{pmatrix}1&0\\0&-2\end{pmatrix},
\qquad
T_2=\begin{pmatrix}0&\sqrt3\\\sqrt3&0\end{pmatrix}.
\]

Taking \(g/M=v^{-3}\) gives

\[
\delta\mathcal L_4=\frac1{v^6}
\big[(X-2Y)^2+12Z^2\big],
\]

and therefore

\[
(A,B,C,D)=(1,4,-4,12),
\qquad
(c_1,c_3,c_5)=\left(\frac14,-3,-11\right),
\qquad K=-3.
\]

The nonlinear conformal coefficient relation is satisfied. The full forward eigenvalues are \(10-2\sqrt{10},10+2\sqrt{10},10,14\), each repeated four times. The Ward/locality result proves that the formal superconformal completion with these scalar coefficients has precisely this same local full-supermultiplet forward coefficient, regardless of otherwise invisible completion terms.

The construction need not sit on a scalar-exchange boundary. An interior alternative is

\[
(A,B,C,D)=\left(1,4,-\frac72,10\right),
\qquad K=-\frac32,
\]

realized by three heavy pairs through

\[
\left(X-\frac74Y\right)^2
+\frac{15}{16}Y^2+10Z^2.
\]

It obeys the strict scalar leading dispersive inequalities, has the same formal superconformal interpretation, and has an explicitly supersymmetric positive-pole witness.

## Remaining gap

This settles the proposed leading forward test: adding the fermionic and mixed channels does not force \(K\ge0\). The conclusion uses a constructed crossing-compatible example, not an inference from matrix positive semidefiniteness alone.

The pole model contains a fixed mass scale and matches scattering around one vacuum. It does not implement the nonlinear conformal symmetry at arbitrary modulus or identify its light-field shifts with the full compact internal-circle action of the axio-dilaton theory. Equality of its forward \(p^4\) coefficients with those of a formal superconformal action does not establish equality of their non-forward amplitudes, higher-point soft relations, or quantum effective actions. It also does not protect the moduli branch quantum mechanically or construct the conformal vacuum at the cone tip.

The most direct next target is therefore a constraint connecting nonlinear conformal soft identities to the massive spectral data, or actual matching in a complete model. Repeating leading full-supermultiplet forward positivity without additional information cannot resolve the saturated sign.
