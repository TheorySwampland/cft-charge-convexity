# Rotating massive fermion matching on the cylinder

Status: a Gaussian heavy-sector matching calculation, pending external review. A rotating signed mass matrix can give a positive inverse-mass contribution even though the simple neutral scalar loop in [positivity-completion.md](positivity-completion.md) gives the favorable sign. The complete supersymmetric sector can cancel it. This calculation supplies neither an admissible CFT nor its minimized charge spectrum.

## Heavy pair

Consider two real Majorana fields with mass eigenvalues \(+M,-M\), where \(M>0\) is their physical cylinder mass at a fixed nonzero modulus. Let their mass eigenbasis rotate along the internal circle. A homogeneous helix gives a constant connection of magnitude \(\nu\) after transformation to the rotating frame. The chemical generator anticommutes with the signed mass matrix.

In a flavor basis, the single-particle Hamiltonian has the form

\[
H=H_{S^2}\otimes I+\beta\otimes M\sigma_3-\nu I\otimes\sigma_2,
\qquad \{H_{S^2},\beta\}=0.
\]

Since \(\{\sigma_2,\sigma_3\}=0\), squaring this operator gives the positive frequencies

\[
E_\pm(p)=\sqrt{M^2+(p\pm\nu)^2},
\qquad p=\ell+1,\quad\ell=0,1,\ldots.
\]

The ordinary Dirac eigenvalues on the unit \(S^2\) are \(\pm p\) with multiplicity \(2p\). Accounting for the Majorana condition and the two fields, their one-loop grand potential is

\[
\Omega_F(M,\nu)=-\sum_{p=1}^{\infty}p\,[E_+(p)+E_-(p)].
\]

The frequencies here are those of the rotating generator, so this is a grand-potential correction. A fixed-charge correction is obtained by evaluating it at the leading stationary helix and matching the lower-derivative terms, not by holding the quantum charge correction artificially fixed. There is no level crossing for \(M>0\).

## Large-mass expansion

For fixed \(\nu\), set

\[
g(p)=p\,[\sqrt{M^2+(p+\nu)^2}+\sqrt{M^2+(p-\nu)^2}].
\]

Euler–Maclaurin summation, with polynomial UV divergences removed by analytic continuation, gives

\[
\Omega_F=-\int_0^\infty g(p)\,dp+\frac{g'(0)}{12}-\frac{g'''(0)}{720}+O(M^{-3}).
\]

The next boundary derivative starts at order \(M^{-3}\). The analytically continued integral is

\[
\int_0^\infty g(p)\,dp
=-\frac23(M^2+\nu^2)^{3/2}
+\nu^2\sqrt{M^2+\nu^2}
+\nu M^2\operatorname{arsinh}(\nu/M).
\]

Its expansion includes a term \(\nu^4/(12M)\). This term would be missed by expanding each summand first and applying zeta sums only to the resulting powers of \(p\).

Combining the integral and boundary terms yields

\[
\boxed{
\Omega_F(M,\nu)
=\frac23M^3+M\left(\frac16-\nu^2\right)
+\frac{-10\nu^4+10\nu^2-1}{120M}
+O(M^{-3}).}
\]

The inverse-mass coefficient is positive for

\[
\frac{1-\sqrt{3/5}}2<\nu^2<\frac{1+\sqrt{3/5}}2.
\]

In particular, at \(\nu=1/2\), it equals \(7/960\). The \(M^3\) term contributes to the dilaton potential, and the \(M\) terms match lower-derivative data. A complete moduli theory must cancel or consistently match those contributions. If \(M\propto r^2\propto Q\), the displayed \(M^{-1}\) term has the scaling of the target inverse-charge coefficient, but its sign alone is not the sign of the completed theory's coefficient.

## Scalar partner and exact cancellation

For two conformally coupled real scalar modes with common mass \(M\), the rotating frequencies are \(\sqrt{(\ell+1/2)^2+M^2}\pm\nu\). At fixed \(\nu\) and sufficiently large \(M\), their sum has no folding and is independent of \(\nu\). Their grand potential is

\[
\Omega_B(M)=-\frac23M^3+\frac{M}{12}-\frac7{960M}+O(M^{-3}).
\]

Thus the combined inverse-mass term is

\[
\boxed{
\Omega_{B+F}\big|_{M^{-1}}
=-\frac{(4\nu^2-1)(4\nu^2-3)}{192M}.}
\]

It is positive for \(1/4<\nu^2<3/4\), and vanishes at \(\nu=1/2\). At that value the displayed \(M^3\) and \(M\) terms cancel as well. This is compatible with the protected example in which a quartic holomorphic superpotential gives the heavy pair on a complex flat direction. Writing that same interaction in real \(\mathcal N=1\) fields does not remove its extra supersymmetry.

The interval of positive coefficients does not by itself realize a supersymmetric completion: the cone metric, helical frequency, mass rotation, scalar curvature couplings, and the rest of the spectrum must be matched together. For example, changing the cone angle while retaining the free scalar partner data is not an independent permissible operation without a microscopic or EFT derivation.

## Candidate continuation

A nonholomorphic heavy Hessian can contain both an identity part and a rotating traceless part. At the classical level it arises from a quartic real superpotential of the schematic form

\[
W\supset a|\Phi|^2|\Psi|^2+b\operatorname{Re}(\Phi^2\overline\Psi^{\,2}),
\]

on the branch \(\Psi=0\). Its signed eigenvalues are proportional to \((a+b)|\Phi|^2\) and \((a-b)|\Phi|^2\). The scalar masses then differ and their rotating connection must be included; the preceding degenerate formula cannot be used unchanged. A doubled heavy sector with opposite superpotentials and an exchange under time reversal is a possible way to protect the modulus locally. Fixed-point existence, the full symmetry-allowed coupling space and the complete determinant remain to be established.

The elementary quartic Wess–Zumino interaction is classically marginal in three dimensions, which does not establish an interacting fixed point. Adding Chern–Simons gauge interactions can alter beta functions, but can also break the time-reversal selection rule protecting a moduli branch. Neither a formal conformal Lagrangian nor a favorable one-loop coefficient resolves these competing requirements.

## Reproduction

Run `uv run work/rotating-fermion.py` from this unit. It derives the Euler–Maclaurin expansion and checks the factored combined coefficient symbolically. The spectrum and summation formula above define the calculation; no full CFT consistency test is encoded in the script.
