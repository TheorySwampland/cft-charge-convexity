# Polynomial mass mixing with a winding-three light heavy sector

Status: classical superpotential and Schur-complement construction; no fixed point, quantum matching, or counterexample is established. This is a possible way to investigate the cone-tip gap of the nonpolynomial local model in [massive-sector-matching.md](massive-sector-matching.md), while keeping a polynomial microscopic action.

## Charge assignment and superpotential

Let the light fields include a complex \(\Phi\) of internal charge two and neutral real fields \(A,Y\). Introduce heavy complex fields \(\Psi,\Chi\) of charges three and one. The following real cubic superpotential is invariant under the compact circle:

\[
W_h=
\frac a2Y|\Psi|^2+\frac b2Y|\Chi|^2
+\frac c2\operatorname{Re}(\overline\Phi\,\Chi^2)
+d\operatorname{Re}(\overline\Phi\,\Psi\overline\Chi).
\]

Real and imaginary parts have canonical real-superfield normalization, so the factors displayed fix the real Hessian used below. The charges obey \(-2+2(1)=0\) and \(-2+3-1=0\). Since charge one occurs in the heavy sector, the full circle is faithful.

Suppose a separate light-sector interaction supplies a smooth classical branch

\[
A=0,\quad \Psi=\Chi=0,\quad
\Phi=r e^{i\theta},\quad Y=\kappa r,
\qquad r>0,\ \kappa>0.
\]

For example, \(W_0=uA^3/6+A(v|\Phi|^2+wY^2)/2\), with \(v>0>w\), gives \(\kappa^2=-v/w\). This example is the same type of constraint as in the four-field candidate; the new heavy interactions change its RG problem.

## Exact quadratic reduction

At a fixed branch point, use the symmetry-adapted fields

\[
\Chi=e^{i\theta/2}(x+iy),\qquad
\Psi=e^{3i\theta/2}(s+it).
\]

The two real Hessian blocks, pairing \((s,x)\) and \((t,y)\), are

\[
H_+=\begin{pmatrix}aY&dr\\dr&bY+cr\end{pmatrix},
\qquad
H_-=\begin{pmatrix}aY&dr\\dr&bY-cr\end{pmatrix}.
\]

If \(b\kappa\pm c\ne0\), eliminating \(\Chi\) at the level of the quadratic superpotential gives the exact Schur-complement masses

\[
m_+=aY-\frac{d^2r^2}{bY+cr},\qquad
m_-=aY-\frac{d^2r^2}{bY-cr}.
\]

Their average and difference are

\[
M_0=aY-\frac{d^2r^2bY}{b^2Y^2-c^2r^2},
\qquad
M_1=\frac{d^2cr^3}{b^2Y^2-c^2r^2},
\qquad m_\pm=M_0\pm M_1.
\]

On the specified branch, choosing

\[
a=\frac{d^2b}{b^2\kappa^2-c^2}
\]

sets \(M_0=0\). The reduced pair then has masses

\[
m_\pm=\pm\frac{d^2c}{b^2\kappa^2-c^2}\,r.
\]

The signed eigenbasis rotates through \(3\theta/2\), exactly the angular winding that enters the adverse local model. This winding arose from polynomial cubic couplings and a massive-field inverse, rather than an explicitly inserted fractional radial expression.

For \(|d|\ll|b\kappa\pm c|\), the \(\Psi\) pair is parametrically lighter than \(\Chi\) at a fixed nonzero branch point, while remaining massive. The elimination also induces kinetic corrections of relative order \(d^2/(b\kappa\pm c)^2\), including connection terms when \(\theta\) varies. The Schur-complement masses are exact for the zero-derivative quadratic superpotential, not the exact canonically normalized propagator eigenvalues or its one-loop determinant.

## Local protection by a doubled sector

One copy of \(W_h\) does not automatically preserve the discrete symmetry used to protect the light branch. A symmetry-compatible classical enlargement is

\[
W=W_0+W_h(\Psi_+,\Chi_+)-W_h(\Psi_-,\Chi_-).
\]

Take time reversal to send \(A\mapsto-A\), \(Y\mapsto Y\), \(\Phi\mapsto\overline\Phi\), and to exchange the two heavy blocks while conjugating their complex fields. The real superpotential is odd. Independent sign reversals of both heavy fields in either block can forbid cross-block bilinears.

On a surviving two-modulus branch, a \(U(1)\)-invariant derivative-free effective superpotential depends only on the radial coordinate and the chosen neutral branch coordinate. These are time-reversal even, so the usual local selection rule forbids such a superpotential. This is a conditional protection argument after the heavy modes remain gapped, not a proof that the branch survives at a conformal origin.

The displayed coupling set is not claimed to be RG closed. For example, \(A(|\Psi_+|^2+|\Psi_-|^2)\) and \(A(|\Chi_+|^2+|\Chi_-|^2)\) respect these symmetries and can be generated. They vanish on the chosen \(A=0\) branch but affect both its transverse dynamics and the fixed-point equations. The full symmetry-allowed coupling space must be included before solving those equations.

## Why this does not complete the adverse model

With canonical microscopic kinetic terms, the light branch has metric

\[
ds^2=(1+\kappa^2)dr^2+r^2d\theta^2,
\qquad c_{\rm cone}=\frac1{1+\kappa^2}.
\]

Its classical cylinder helix has \(\dot\theta=1/(2\sqrt{c_{\rm cone}})\), so the reduced pair's rotation parameter would be \(\nu=3/(4\sqrt{c_{\rm cone}})\). In the simplified degenerate determinant, the positive interval requires \(c_{\rm cone}>3/4\), equivalently \(\kappa^2<1/3\). The original four-field one-loop fixed points do not have this cone angle. The additional interactions change the equations, but no suitable fixed point is known here.

More fundamentally, in three dimensions these microscopic cubic couplings are dimensionful. Their canonical large-charge limit is not the large-charge limit of a proposed infrared CFT. The Schur mass scales as \(r\) in the microscopic variables; the conformal compensator and its metric have to be derived at the IR fixed point before substituting it into the \(M\propto Q\) matching formula. The heavy \(\Chi\) modes, the light-field mixing, and the other normal modes also contribute to the coefficient.

Thus the construction only establishes that winding three is not itself an algebraic obstruction to a polynomial microscopic superpotential. The next useful calculation is the symmetry-closed RG system, or a controlled critical large-parameter version, followed by full cylinder matching. The coupling tuning, branch geometry, and mass hierarchy must be outcomes of that analysis rather than independent inputs chosen to keep a desired sign.
