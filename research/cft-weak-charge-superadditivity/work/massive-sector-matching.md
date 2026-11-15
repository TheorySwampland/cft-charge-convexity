# Rotating massive multiplet matching at one loop

A canonical two-multiplet block with a polynomial quartic coupling to a free complex modulus gives a nonpositive inverse-charge correction. A different homogeneous but nonpolynomial superpotential gives a positive correction through an explicit heavy supersymmetric determinant. The latter supplies a local, weak-coupling mechanism on a smooth moduli patch, rather than arbitrary four-derivative coefficients. Its original two-field continuous extension has a cheaper competing classical branch; the [three-field repair](nonpolynomial-completion.md#three-field-repair) removes that branch and retains the positive loop coefficient. Neither construction has a demonstrated conformal completion and neither is a counterexample to the specified CFT conjecture.

The algebraic calculation is reproduced by [massive_sector_matching.py](massive_sector_matching.py):

    uv run research/cft-weak-charge-superadditivity/work/massive_sector_matching.py

## Scope and normalization

Work on the unit cylinder \(\mathbb R\times S^2\), with two real heavy bosons and two Majorana fermions. The background modulus has fixed large radius, and its phase follows a uniform helix. In a rotating heavy-field frame, the flavor connection is \(\nu J\), where

\[
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]

Write the absolute heavy masses as \(\Lambda a,\Lambda b\), with \(a,b>0\) fixed and \(\Lambda\to\infty\). In a three-dimensional conformal moduli EFT, \(\Lambda\) is proportional to the squared canonical modulus and hence to charge on the leading helix. This calculation concerns the parity-even one-loop grand potential \(\Omega=E-\mu Q\). Its first-order contribution to the fixed-charge energy is obtained by evaluating it on the leading fixed-charge saddle.

Terms proportional to \(\Lambda^3\) and \(\Lambda\) respectively match the potential and two-derivative action. After those are matched, the coefficient of \(\Lambda^{-1}\) supplies the four-derivative fixed-charge correction. Matching the cone angle changes the leading saddle; a one-loop change of that angle affects a one-loop inverse-charge coefficient only at higher loop order when no tree-level four-derivative term is present.

## Rotating scalar pair

Let \(p=\ell+1/2\), so the scalar degeneracy is \(2p\). Include arbitrary real diagonal shifts \(\delta_1,\delta_2\) of order one, and define

\[
A_p^2=p^2+\Lambda^2a^2+\delta_1,\qquad
B_p^2=p^2+\Lambda^2b^2+\delta_2.
\]

For canonical conformal scalars, \(\xi\mathcal R=1/4\) cancels the \(-1/4\) in \(\ell(\ell+1)\), giving \(\delta_1=\delta_2=0\). The rotating quadratic Hamiltonian has positive frequencies for sufficiently large \(\Lambda\), with sum

\[
\omega_+(p)+\omega_-(p)
=\sqrt{A_p^2+B_p^2+2\nu^2
+2\sqrt{(A_p^2-\nu^2)(B_p^2-\nu^2)}}.
\]

The scalar contribution is

\[
\Omega_B=\sum_{\ell=0}^{\infty}p\,[\omega_+(p)+\omega_-(p)].
\]

To obtain its inverse-mass coefficient, expand the frequency sum in \(\nu^2\). With \(A=\sqrt{p^2+m_1^2}\), \(B=\sqrt{p^2+m_2^2}\),

\[
\begin{aligned}
c_{2B}(p)&=-\frac{(A-B)^2}{2AB(A+B)},\\
c_{4B}(p)&=-\frac{(A-B)^2(A+B)}{8A^3B^3}
-\frac{(A-B)^4}{8A^2B^2(A+B)^3}.
\end{aligned}
\]

The convergent continuum integrals are

\[
\begin{aligned}
I_{2B}&=\int_0^\infty dp\,p\,c_{2B}(p)
=-\frac{(m_1-m_2)^2}{6(m_1+m_2)},\\
I_{4B}&=\int_0^\infty dp\,p\,c_{4B}(p)
=-\frac{(m_1-m_2)^2[4(m_1+m_2)^2+(m_1-m_2)^2]}
{40m_1m_2(m_1+m_2)^3}.
\end{aligned}
\]

For example, substitute \(x=A+B\) and \(k=(m_1^2-m_2^2)^2\). The fourth-order integrand becomes

\[
-\frac{2kx^2}{(x^4-k)^2}
-\frac{k^2}{2x^6(x^4-k)},
\]

with primitive \(k(4x^4+k)/[10x^5(x^4-k)]\). The lower endpoint is \(m_1+m_2\), and the primitive vanishes at infinity.

The half-integer Euler–Maclaurin formula contributes

\[
\sum_{\ell\geq0}F(\ell+\tfrac12)
\sim\int_0^\infty F(p)\,dp
+\frac1{24}F'(0)-\frac7{5760}F'''(0)+\cdots.
\]

Define \(S=a+b\), \(D=a-b\), and \(t_i=\delta_i-1/12\). Combining the integral, the shifts of \(I_{2B}\), and the endpoint terms gives

\[
\boxed{\begin{aligned}
\Omega_B\big|_{\Lambda^{-1}}=\frac{B_B}{\Lambda},\qquad
B_B={}&-\frac1{8a}
\left[t_1+\frac{\nu^2D(a+3b)}{3S^2}\right]^2\\
&-\frac1{8b}
\left[t_2-\frac{\nu^2D(3a+b)}{3S^2}\right]^2
-\frac{S}{360ab}
-\frac{8\nu^4D^2}{45S^3}<0.
\end{aligned}}
\]

Thus noncommutation of the scalar mass matrix and rotation connection does not produce the adverse sign in this two-field determinant, even with arbitrary diagonal curvature shifts. This is not a statement about an unrestricted many-field matrix or off-diagonal order-one mass corrections.

For equal canonical conformal masses, \(a=b\), the connection drops out of the frequency sum. The result reduces to \(B_B=-7/(960a)\).

## Rotating Majorana pair

Let the signed masses be \(m_1,m_2\), and set

\[
m_0=\frac{m_1+m_2}{2},\qquad m_3=\frac{m_1-m_2}{2}.
\]

For each positive spinor level \(p=\ell+1\), a useful four-component one-particle Hamiltonian is

\[
H=p\,\sigma_3\otimes I+\sigma_1\otimes
\operatorname{diag}(m_1,m_2)-\nu I\otimes\sigma_2.
\]

Its squared positive frequencies are

\[
E_\pm^2(p)=p^2+m_0^2+m_3^2+\nu^2
\pm2\sqrt{m_0^2m_3^2+\nu^2(p^2+m_0^2)}.
\]

The degeneracy and Majorana vacuum factor give

\[
\Omega_F=-\sum_{p=1}^{\infty}p\,[E_+(p)+E_-(p)].
\]

At \(m_1=-m_2=M\), these frequencies become \(\sqrt{M^2+(p\pm\nu)^2}\). Treating the \(\nu\)-dependence as a harmless chemical shift would therefore be incorrect.

The degenerate fermion calculation and its continuum contribution are also recorded in [rotating-fermion.md](rotating-fermion.md). The calculation here extends that determinant to unequal masses and combines it with the scalar partners.

For the continuum fourth-order term, put \(A=\sqrt{p^2+m_1^2}\), \(B=\sqrt{p^2+m_2^2}\). The two frequency coefficients are

\[
\begin{aligned}
c_{2F}(p)&=\frac{AB-p^2-m_1m_2}{AB(A+B)},\\
c_{4F}(p)&=\frac{p^2(m_1-m_2)^2}{2A^3B^3(A+B)}
-\frac{(AB-p^2-m_1m_2)^2}{2A^2B^2(A+B)^3}.
\end{aligned}
\]

After \(x=A+B\), write \(u=m_1-m_2\) and \(v=m_1+m_2\). A primitive of \(p\,c_{4F}(p)\,dp\) is

\[
\frac{
3u^4v^4-10u^4v^2x^2-20u^2x^6
+x^4(15u^4+12u^2v^2)}
{30x^5(x^4-u^2v^2)}.
\]

Evaluating the endpoints yields

\[
\begin{aligned}
\int_0^\infty dp\,p\,c_{4F}(p)
&=\frac{2(2a^2+ab+2b^2)}{15\Lambda(a+b)^3},
&&m_1=\Lambda a,\ m_2=-\Lambda b,\\
&=\frac{4(a-b)^2}{15\Lambda(a+b)^3},
&&m_1=\Lambda a,\ m_2=\Lambda b.
\end{aligned}
\]

The integer Euler–Maclaurin formula has endpoint terms \(-F'(0)/12+F'''(0)/720\). Including the minus sign of the fermion determinant gives

\[
\boxed{\begin{aligned}
B_F^{\mathrm{opposite}}
&=-\frac{S}{240ab}+\frac{\nu^2}{6S}
-\frac{2\nu^4(2a^2+ab+2b^2)}{15S^3},\\
B_F^{\mathrm{same}}
&=-\frac{S}{240ab}-\frac{4\nu^4D^2}{15S^3}.
\end{aligned}}
\]

The continuum \(\nu^4\) term is indispensable. Keeping only endpoint sums, or termwise zeta sums without the continuum contribution, gives the wrong coefficient.

## Polynomial two-multiplet block

For canonical scalars, set \(t_1=t_2=-1/12\). A polynomial quartic coupling with a rotating quadratic mass proportional to \(\Phi^2\), where the free complex modulus is \(\Phi=r e^{i\theta}\), has rotating-frame frequency \(\nu=\dot\theta=1/2\) on its leading helix.

Adding the two determinants gives the exact simplifications

\[
\boxed{\begin{aligned}
B_{\mathrm{block}}^{\mathrm{opposite}}
&=-\frac{(a-b)^2}{48ab(a+b)},\\
B_{\mathrm{block}}^{\mathrm{same}}
&=-\frac{a^4+2a^3b+2ab^3+b^4}
{48ab(a+b)^3}.
\end{aligned}}
\]

The opposite-sign block is strictly favorable unless the mass magnitudes coincide; the same-sign block is always favorable. For example a real superpotential containing

\[
W\supset \alpha|\Phi|^2|\Psi|^2
+\beta\,\operatorname{Re}(\Phi^2\overline\Psi^{\,2})
\]

has just this nonholomorphic heavy block on \(\Psi=0\). A second block with opposite superpotential can implement a time-reversal exchange symmetry that forbids a \(\Phi\)-only effective superpotential locally. Doubling also doubles the displayed one-loop coefficient. These observations do not establish an interacting three-dimensional fixed point for the quartic model.

At equal opposite masses, the scalar value \(-7/(960M)\) cancels the fermion value \(+7/(960M)\). The holomorphic model obtained after conjugating one complex field has the expected extended-supersymmetry cancellation. Changing the cone angle by hand while retaining this canonical mass rotation is not a calculation in the same microscopic model: the angle, charge action, mass matrix, and their matching corrections must be changed together.

## Homogeneous nonpolynomial local model

For equal opposite fermion masses, but arbitrary rotating-frame frequency, the complete supersymmetric block has

\[
\boxed{\Omega_{\mathrm{block}}\big|_{M^{-1}}
=-\frac{(4\nu^2-1)(4\nu^2-3)}{192M}.}
\]

It is positive when \(1/4<\nu^2<3/4\). This range can be realized without varying a cone angle independently, by changing the angular winding of a nonpolynomial mass function.

Take two canonically normalized complex scalar superfields \(\Phi=\phi_1+i\phi_2\) and \(\Psi=\psi_1+i\psi_2\), interpreted as four real \(\mathcal N=1\) superfields. Give them compact internal charges

\[
q_\Phi=2,\qquad q_\Psi=3,
\]

and, in the patch \(\Phi\ne0\), take

\[
\boxed{W=g\,\operatorname{Im}
\left[\frac{\Phi^3}{|\Phi|}\,\overline\Psi^{\,2}\right],\qquad g>0.}
\]

This real superpotential is homogeneous of degree four, invariant under the stated compact circle, and smooth on the patch. With canonical kinetic terms it has the usual classical three-dimensional \(\mathcal N=1\) conformal scaling. The charges have greatest common divisor one. The nonpolynomial factor is crucial and is singular as a smooth function at the conformal tip \(\Phi=0\).

The branch \(\Psi=0\) has vanishing superpotential gradient and two real massless moduli. On \(\Phi=r e^{i\theta}\), the heavy fermion Hessian is

\[
W_{\psi_i\psi_j}
=2gr^2
\begin{pmatrix}
\sin3\theta&-\cos3\theta\\
-\cos3\theta&-\sin3\theta
\end{pmatrix}.
\]

Its signed eigenvalues are \(\pm M\), \(M=2gr^2\). The eigenframe rotates by \(3\theta/2\). The heavy boson mass-squared matrix is \(M^2I\), so its spectrum is independent of that rotation. There is no heavy–light quadratic mixing on \(\Psi=0\).

The free modulus helix has \(\dot\theta=1/2\); hence the heavy rotating-frame frequency is

\[
\nu=\frac32\dot\theta=\frac34.
\]

Both determinants are therefore fixed by the formulas above, and their sum gives

\[
\boxed{\Omega_{\mathrm{block}}\big|_{M^{-1}}
=\frac5{1024M}>0.}
\]

The background circle charge is \(Q=2V r^2\dot\theta=Vr^2\), where \(V=4\pi\). In the normalization of the displayed superpotential, the leading one-loop fixed-charge correction is thus

\[
\delta\Delta(Q)\big|_{Q^{-1}}
=\frac{5V}{2048gQ}
=\frac{5\pi}{512gQ}>0.
\]

The leading tree slope is \(Q/4\). Since the modulus carries charge two, its unexcited local tower naturally runs over even \(Q\); odd charges require the residual charge-parity sector or a heavy excitation to be treated separately. Any completed spectral application must fix the discrete vacuum sector and establish branch dominance on the even-charge sublattice. The coefficient here is one-loop matching data; it is not an exact formula for the minimized spectrum of an established CFT.

### Local protection and matching limit

The transformation conjugating both complex fields makes \(W\) odd and can be used as the discrete R/time-reversal transformation of this local \(\mathcal N=1\) model. The internal circle forces any effective superpotential depending only on \(\Phi\) to be radial, whereas the discrete transformation requires it to be odd. Under a symmetry-preserving local integration of the gapped heavy pair, this forbids such a potential. This is the same type of local selection rule discussed in [the Wess–Zumino candidate](wess-zumino-candidate.md); it is not a nonperturbative construction at the tip.

At weak \(g\), the heavy mass is \(2gr^2\). The one-loop two-derivative matching correction scales as \(g\), while the displayed four-derivative coefficient scales as \(1/g\). Thus an order-\(g\) shift of the cone metric cannot change the leading positive sign at this loop order. The large-charge expansion also requires \(gr^2\gg1\). In a Wilsonian version with a cutoff well above the heavy mass, a bare four-derivative coefficient of order one is parametrically smaller than this \(1/g\) contribution; arbitrary coefficients enhanced by \(1/g\) would instead have to be included in the matching.

Only the two-real-dimensional modulus multiplet remains light on the patch. Its two-derivative cone Casimir contribution vanishes as in [the saturation analysis](moduli-saturation.md), subject to the same projected-branch assumptions. The heavy determinant has powers \(M^3,M,M^{-1},\ldots\) rather than a constant term. Lower-order potential and kinetic matching, global charge quantization, contact terms, and the choice of vacuum sector must be retained in any completion analysis.

### Remaining gap

This local model has a nonnegative classical scalar potential \(\frac12\sum_iW_i^2\), canonical kinetic terms, a heavy gap on the branch, and explicit supersymmetric one-loop matching with the adverse sign. It is stronger evidence for an allowed local mechanism than specifying free Wilson coefficients. It does not establish a quantum CFT: the nonanalyticity at \(\Phi=0\), the absence of a demonstrated UV fixed point, and the lack of an exact operator-spectrum identification remain decisive.

There is also a concrete obstruction to the original two-field projected minimum. Its continuously extended bosonic theory has a \(\Psi\) axis with classical slope \(Q/6\), below the studied \(\Phi\)-axis slope \(Q/4\). The two-field symmetry class makes both axes F-flat for any continuously differentiable superpotential. [Nonpolynomial completion](nonpolynomial-completion.md) proves this statement and supplies a three-field repair with charges \((2,3,-3)\), opposite signs for the two winding couplings, and a quartic heavy self-interaction. That repair has only the \(\Phi\) classical flat branch and gives the sum of two positive matching coefficients. It still lacks a quantum fixed point and a regular definition on its singular locus.

The same note establishes that the winding terms are not marginal Gaussian local operators and that the unchanged homogeneous ansatz is not closed under a canonical local-potential RG truncation. These are constraints on possible completions, not a theorem excluding an isolated strongly coupled fixed functional with a different inner region.

In particular, no beta-function calculation has shown that \(g\), or the full functional set of couplings generated by the nonpolynomial action, is at a fixed point. The displayed matching treats the renormalized coupling as weak at the massive threshold. Running and logarithmic corrections can obstruct extrapolation to arbitrarily large charge in one fixed theory. The local time-reversal selection rule protects a potential on the branch under its stated assumptions; it does not set every beta function to zero or resolve the apex.

Replacing the nonpolynomial function by a polynomial quartic interaction removes this particular winding mechanism. A homogeneous quadratic polynomial in a complex modulus has angular harmonics \(0,\pm2\), whereas \(r^2e^{3i\theta}\) is not such a polynomial. Resolving the tip with additional fields could change the light spectrum, the metric, or the massive matching coefficient. These effects must be computed rather than assumed harmless.

The next concrete target is a completion or obstruction for the winding-three mass function, or a matrix theorem extending the favorable polynomial-block result to an arbitrary canonical heavy \(\mathcal N=1\) sector. Neither has been obtained here.
