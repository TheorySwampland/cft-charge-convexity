# Product corner of the charged-flip flow

The improved-seed homotopy approaches a simple product-sector zero of the derived leading-\(1/N\) beta function. In the twenty-three-coordinate chart of [critical flip running](critical-flip-running.md), it is

\[
\boxed{x_8=x_{21}=-\sqrt{48},\qquad x_i=0\quad(i\ne8,21).}
\]

Here \(x_{22}=\theta=0\): the critical charged channel is the self-pairing of the charge-one species. The full matrix beta function vanishes exactly at this point. Its Jacobian has rank nineteen, with four zero eigenvalues. The exact cubic calculation in [critical flip center](critical-flip-center.md) shows that the four linear marginal directions are marginally irrelevant and that this leading-order beta zero is locally isolated. It is not a fixed manifold. The decoupled charge-two free sector prevents interpreting the corner as the original fully massive positive branch.

The exact calculation is [critical_flip_corner.py](critical_flip_corner.py), with the full Jacobian and kernel in [critical-flip-corner.json](critical-flip-corner.json). The script constructs integer raw matrix traces and exact square-root normalizations, differentiates the resummed matrix formula algebraically, and never recovers exact coefficients by fitting floating-point eigenvalues. All beta functions and Jacobian eigenvalues below are hatted, meaning multiplication by \(\pi^2N\). Their exactness is within the derived leading-\(1/N\) system, not a claim that the same coordinates are exact finite-\(N\) fixed points.

## Product decomposition

Let the three complex heavy species have circle charges one, two, and three. At the corner their interactions separate into:

* The critical charged self-pairing channel of species one, with no finite quartic coupling.
* A completely free species-two sector in each parity block.
* A finite species-three quartic sector in each parity block, with opposite overall coupling signs.

The critical interaction can be written as the real part of a holomorphic superpotential \(Y\sum_a z_{1,a}^2\), after setting \(Y=\bar X\) and absorbing the parity-minus sign into a phase of the corresponding vector fields. It is the familiar \(\mathcal N=2\) critical self-pairing form, rather than a generic unprotected charged mass chain. There are \(2N\) complex charge-one vectors in this factor when both parity blocks are included.

The free species-two fields have physical charge two. Their powers give a charged free tower with dimension-to-charge ratio \(1/4\). In particular, the whole corner cannot inherit a heavy-spectrum matching calculation that integrated out all three species: species two remains massless along the charged \(X\) branch. Any projected charge minimum must account for its free tower. This is independent of the higher-order continuation of the interacting factors.

## Exact beta zero

The species-three matrix algebra is \(\operatorname{Sym}_2\), comprising its density and the real and imaginary self-pairing channels. The finite quartic matrix on this algebra is \(gI\) in one parity block and \(-gI\) in the other, with \(g=-\sqrt{48}\). For either block, set

\[
a=\frac{32g}{g^2+16},\qquad b=\frac{8g^2}{g^2+16}.
\]

The resummed matrix flow reduces to

\[
\begin{aligned}
\widehat\beta_G
&=\left[2gb+ab+\frac g4(a^2-b^2)-\frac{g^2ab}{16}\right]\mathcal R(I,I)\\
&=-\frac{16g^3(g^2-48)}{(g^2+16)^2}\,\mathcal R(I,I).
\end{aligned}
\]

Thus it vanishes at \(g^2=48\), regardless of the fact that \(\mathcal R(I,I)\) need not be proportional to the identity in a complete symmetric-matrix algebra. The critical species-one projector has no allowed mixing with the independently decoupled species-three factor at this point. Its finite beta is zero, and its projector beta is zero. The free sector contributes neither. The exact script also checks the complete forty-two-channel inverse-critical-mass component, which vanishes.

## Exact linearization

The characteristic polynomial of the full twenty-three-dimensional chart Jacobian is

\[
\boxed{
\det(tI-J)=\frac1{64}
t^4(t-26)(t-18)(t-8)^3(t-6)^2(t+10)(t+18)^3
(2t-21)(2t-13)^5(t^2+72t+1188).
}
\]

The nonzero eigenvalues are therefore

\[
\begin{gathered}
26,\quad18,\quad8\ \text{(three times)},\quad6\ \text{(twice)},
\quad\frac{21}{2},\quad\frac{13}{2}\ \text{(five times)},\\
-10,\quad-18\ \text{(three times)},\quad-36\pm6\sqrt3.
\end{gathered}
\]

In terms of standard chart coordinate vectors, the exact kernel is

\[
\boxed{\ker J=\operatorname{span}\{e_3,e_4,e_{16},e_9-e_{15}\}.}
\]

This is a four-dimensional kernel with no hidden Jordan multiplicity at zero: the algebraic and geometric multiplicities both equal four. The numerically corrected homotopy point has small nonzero components in these directions, so its tiny but nonzero numerical singular values cannot establish a nondegenerate nearby fixed point.

## Invariant seven-coordinate sector

The exact invariant subspace containing these four directions has coordinates

\[
(x_0,x_1,x_3,x_4,x_9,x_{15},x_{16}).
\]

It is the complete parity-, conjugation-, and circle-invariant critical self-pairing theory for species one and two, tensor-product with the fixed species-three factor. Its neutral multiplicity-two matrix supplies \(x_0,x_1,x_3,x_4\); its charged difference, sum, and species-two self-pairing channels supply \(x_9,x_{15},x_{16}\). The species-one self-pairing direction is critical and has no independent local inverse coupling.

This invariance is structural. The mass matrices lie in the block algebra \(\operatorname{Sym}_4\oplus\operatorname{Sym}_2\), which is closed under the Jordan product. The contractions \(\mathcal R(A,B)\) do not create an off-block scalar bilinear from two supported input matrices. The leg contraction \(\mathcal R(B,I_{\rm full})\) can have off-block diagonal entries, but its mixed columns vanish; these diagonal entries multiply zero columns of \(G\) and \(P\). Therefore the full beta function factorizes and cannot generate the omitted species-three cross-couplings. This is a symmetry-defined sector, not a numerical rank truncation.

In the seven-coordinate order above, its Jacobian is

\[
J_7=\begin{pmatrix}
8&0&0&0&0&0&0\\
0&8&0&0&0&0&0\\
0&0&0&0&0&0&0\\
0&0&0&0&0&0&0\\
0&0&0&0&4&4&0\\
0&0&0&0&4&4&0\\
0&0&0&0&0&0&0
\end{pmatrix}.
\]

The three fast directions \(e_0,e_1,e_9+e_{15}\) each have eigenvalue eight. The remaining four are the kernel above. At fixed critical projector, the finite beta is odd under reversal of these seven finite couplings. There is no quadratic term. Consequently the normal variables in a local center reduction first respond at cubic order, and this response does not change the first projected cubic beta on the center directions. It must still be included when constructing the full center manifold or continuing to higher order.

## Nonlinear isolation

An explicit kernel direction already illustrates the distinction between a small residual and a fixed manifold. Set \(x_4=p\) and all other seven-sector couplings to zero. This is the density quartic of the otherwise free species-two vectors. Its enhanced unitary flavor symmetry forbids generating a self-pairing quartic, and its exact one-channel beta is

\[
\boxed{\widehat\beta_p=-\frac{16p^3(p^2-48)}{(p^2+16)^2}
=3p^3+O(p^5).}
\]

The direction is therefore marginal only at linear order. A coupling of size \(10^{-3}\) produces a residual of order \(10^{-9}\), despite being away from a zero. The same slow cubic behavior explains why the finite-residual homotopy corrector retains small nonzero center coordinates near the product corner.

The complete calculation is certified by [critical_flip_center.py](critical_flip_center.py) and [critical-flip-center.json](critical-flip-center.json), using direct integer traces in the twenty-dimensional \(\operatorname{Sym}_4\oplus\operatorname{Sym}_4\) channel basis. Write the center coordinates as

\[
a=x_3,\qquad b=x_4,\qquad c=x_{16},\qquad d=x_9=-x_{15}.
\]

The three fast coordinates are \(x_0,x_1,e=(x_9+x_{15})/2\). Their cubic slaving terms are

\[
x_0=-\frac18ad^2+O(5),\qquad
x_1=-\frac18bd^2+O(5),\qquad
e=-\frac1{32}d^2(3a+3b-2c)+O(5).
\]

The exact symbolic center beta satisfies the positive quartic identity

\[
\begin{aligned}
a\widehat\beta_a+b\widehat\beta_b+2c\widehat\beta_c+4d\widehat\beta_d
={}&\frac12a^2(a+b)^2+\frac32a^2b^2+4a^2c^2\\
&+4d^2(a^2+ab+b^2)+3b^4\\
&+2c^2(2b+c)^2+6d^4+O(6).
\end{aligned}
\]

The displayed quartic is strictly positive away from the origin: its zero would force \(b=d=0\), then \(a=c=0\). Compactness of the unit sphere gives a uniform positive quartic lower bound. The nineteen nonzero full-Jacobian directions can be eliminated by the implicit-function theorem, and the exact invariant seven-dimensional sector contains their resulting local solution. Higher-order terms cannot cancel this positive quartic sufficiently close to the origin. Thus the product corner is the only leading-order beta zero in some neighborhood, even though its Jacobian is singular.

This local isolation result applies to the leading-\(1/N\) flow. It does not exclude subleading finite-\(N\) bifurcations along directions with vanishing leading linear coefficient. Such a claim would require additional anomalous-dimension and higher-order control.

## Reproduction

Run

```sh
uv run research/cft-weak-charge-superadditivity/work/critical_flip_corner.py
```

The script verifies the exact full beta zero and writes the twenty-three-by-twenty-three Jacobian, characteristic polynomial, and kernel. It performs no numerical search and leaves the main RG and homotopy APIs unchanged.
