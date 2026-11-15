# Time reversal and local protection of the charged flip

The parity-doubled construction admits a genuine three-dimensional \(\mathcal N=1\) time-reversal action making its real superpotential odd. A charged two-real-component flip removes precisely the relative radial and angular moduli when its projection is nonzero on the seed branch. The resulting physical Hubbard space has 21 time-reversal-even and 19 time-reversal-odd real directions. Its two light scalar coordinates are both even, so a local superpotential for them is forbidden while the normal gap remains open.

This is a symmetry and kernel result. The stationary determinant and induced kinetic calculation are recorded separately in [critical-flip.py](critical-flip.py) and [critical-flip.json](critical-flip.json); no determinant is recomputed here. The construction still requires a quantum completion, a fixed point, and global charge-sector dominance.

## Doubled action

Let \(V=\operatorname{Sym}(6)\), with dimension \(n=21\), and let \(H:V\to\operatorname{Sym}(6)\) be the linear mass map of the [resonant seed](critical-sign.md). Write \(K=K^T\) for its circle-invariant Hubbard coupling. With two independent real heavy multiplets \(v_\pm\), consider

\[
\begin{aligned}
W={}&\frac12\sigma_+^TK\sigma_+
-\frac12\sigma_-^TK\sigma_-\\
&+\frac12v_+^TH(\sigma_+)v_+
+\frac12v_-^TH(\sigma_-)v_-\\
&+X^TL(\sigma_++\sigma_-).
\end{aligned}
\tag{1}
\]

The two real components of \(X\) transform in the same charge-\(q\) real rotation representation as the image of \(L\), so the real dot product is invariant. This is the convention \(\operatorname{Re}(\overline X\,L\sigma)\) in complex notation. The projection obeys

\[
L\mathcal J=qJ_2L,\qquad
J_2=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\tag{2}
\]

where \(\mathcal J\) generates the circle on \(V\). The branch is

\[
(\sigma_+,\sigma_-,v_+,v_-,X)
=(h,-h,0,0,0).
\tag{3}
\]

The flip in this construction is algebraic: varying \(X\) imposes

\[
L(\sigma_++\sigma_-)=0.
\tag{4}
\]

Consequently, the 44-variable stationary system including \(X\) must be distinguished from the 40 physical constrained Hubbard directions. An independent kinetic term for \(X\) would define a different completion and is not assumed here.

## Primary time reversal

On real scalar superfields, use

\[
\mathsf T_0:\quad
\sigma_+\longmapsto-\sigma_-,
\quad \sigma_-\longmapsto-\sigma_+,
\quad v_+\longleftrightarrow v_-,
\quad X\longmapsto X.
\tag{5}
\]

Together with reversal of time and the usual Majorana action on the superspace coordinate, this is an admissible \(\mathcal N=1\) time reversal. Its bosonic internal map squares to one; in the standard Lorentzian convention the full action squares to \((-1)^F\) on fermions. The superspace measure requires a time-reversal-odd real superpotential. This is the convention and selection rule of [Gaiotto, Komargodski, and Wu, section 2](https://arxiv.org/html/1804.02018#S2).

Each term of (1) changes sign under (5). The two quadratic Hubbard terms exchange, linearity gives \(H(-\sigma)=-H(\sigma)\) in the heavy terms, and the sum \(\sigma_++\sigma_-\) is odd in the flip term. Positive ordinary kinetic terms can respect this transformation.

The map fixes every point of (3), including every phase on its circle orbit. It commutes with the real circle rotations. Because \(\mathsf T_0\) is antiunitary,

\[
\mathsf T_0U(\alpha)\mathsf T_0^{-1}=U(\alpha)
\quad\Longleftrightarrow\quad
\mathsf T_0Q\mathsf T_0^{-1}=-Q.
\tag{6}
\]

Thus this is a charge-reversing time reversal. There is no requirement that an internal \(U(1)\) charge be time-reversal even. In particular, complex conjugation of the real heavy coordinates is not required for (5) to be a physical time reversal.

## Kernel and parity count

Let \(M\) be the single-seed flat superpotential Hessian, with a common normalization absorbed into it, and suppose

\[
\ker M=Z=\operatorname{span}\{h,\mathcal Jh\},
\qquad \dim Z=2.
\tag{7}
\]

The opposite copy has Hessian \(-M\) at \(-h\): its flat superpotential is the negative of the seed superpotential evaluated at \(-\sigma_-\). Let \(C\) denote the correspondingly normalized flip matrix. In the normalization of the stationary calculation, \(C=4\pi L\).

The algebraic Hessian on \((\delta\sigma_+,\delta\sigma_-,\delta X)\) is

\[
\mathscr H=
\begin{pmatrix}
M&0&C^T\\
0&-M&C^T\\
C&C&0
\end{pmatrix}.
\tag{8}
\]

Assume \(C|_Z:Z\to\mathbb R^2\) is invertible. Then

\[
\ker\mathscr H
=\{(z,-z,0):z\in Z\}.
\tag{9}
\]

Indeed, in

\[
s=\frac{\delta\sigma_++\delta\sigma_-}{\sqrt2},
\qquad
d=\frac{\delta\sigma_+-\delta\sigma_-}{\sqrt2},
\]

the null equations are \(Ms=0\), \(Cs=0\), and
\(Md+\sqrt2C^TX=0\). The first two give \(s=0\). Projecting the last equation onto \(Z\) gives \(X=0\), and then \(d\in Z\).

Equivalently, the Hessian is off diagonal between \(s\in\mathbb R^{21}\) and \((d,X)\in\mathbb R^{23}\), with rectangular block

\[
\bigl(M\ \ \sqrt2C^T\bigr).
\tag{10}
\]

This block has rank 21. Hence the algebraic Hessian has 21 positive, 21 negative, and two zero eigenvalues. Under \(\mathsf T_0\), \(s\) is odd, while \(d\) and both components of \(X\) are even: the algebraic parity count is 23 even and 21 odd.

For the physical constrained Hubbard space, eliminate \(X\) and impose \(Cs=0\). Then \(s\in\ker C\) has dimension 19, while \(d\) has dimension 21. The quadratic superpotential is \(s^TMd\). Its \(19\times21\) rectangular block has rank 19, since a vector annihilated by its transpose would belong to \(Z\cap\ker C=\{0\}\). Thus the physical Hessian has 19 positive, 19 negative, and two zero eigenvalues, and its parity count is

\[
(n_{\rm even},n_{\rm odd})=(21,19).
\tag{11}
\]

The two physical null vectors are \(d\in Z\), both even. The heavy vectors add six even and six odd real superfields per vector multiplicity \(N\), so they do not change this parity difference.

For a single charged projection, the invertibility condition follows from the simple nonvanishing condition

\[
q\ne0,\qquad Lh\ne0.
\tag{12}
\]

Equation (2) gives \(L\mathcal Jh=qJ_2Lh\); the two images are nonzero perpendicular vectors. A neutral projection cannot supply this rank-two map.

## Local protection

After imposing the algebraic constraint, choose local odd coordinates \(s_a\), \(a=1,\ldots,19\), and even coordinates \(d_i\), \(i=1,\ldots,21\). A smooth time-reversal-odd effective superpotential has the form

\[
W_{\rm eff}(s,d)=\sum_{a=1}^{19}s_a f_a(d)
+O(s^3).
\tag{13}
\]

At \(s=0\), all derivatives with respect to \(d\) vanish. The remaining F-flat conditions are \(f_a(d)=0\). Their derivative has rank 19 at the seed, by the physical Hessian calculation. The implicit-function theorem therefore gives a smooth two-real-dimensional F-flat manifold near that point. Sufficiently small symmetry-preserving corrections deform this manifold without removing it or adding local moduli.

Equivalently, integrate out the normal multiplets in a local patch where their gap remains open. The two light superfields are both \(\mathsf T_0\)-even. Every derivative-free real function of them is even, whereas a superpotential must be odd, so the local light superpotential vanishes. This is the usual time-reversal protection mechanism, applied to the constrained doubled model. No circle selection rule is needed for this argument.

The conclusion is local. It presupposes that the symmetry and a supersymmetric local description survive in the quantum completion and that the normal gap remains open. It does not establish an RG fixed point, extend the branch through the apex, exclude distant branches, or determine the global charge-sector minimum.

## Charge-preserving alternative

The seed also has ordinary conjugation. Let

\[
C_{\rm v}=\operatorname{diag}(1,-1,1,-1,1,-1),
\qquad
H(\mathcal C\sigma)=C_{\rm v}H(\sigma)C_{\rm v}^T.
\tag{14}
\]

Assume \(K\mathcal C=\mathcal CK\) and \(L\mathcal C=C_qL\), with \(C_q=\operatorname{diag}(1,-1)\). These conditions hold when the same real multiplicity-space projection is used on both phase components. Then ordinary unitary conjugation \(\mathsf C_0\), acting by \(\mathcal C\), \(C_{\rm v}\), and \(C_q\) on \(\sigma\), \(v\), and \(X\), respectively, preserves (1). The second time reversal

\[
\mathsf T_c=\mathsf C_0\mathsf T_0
\tag{15}
\]

is therefore also valid. Explicitly,

\[
\sigma_+\mapsto-\mathcal C\sigma_-,
\quad \sigma_-\mapsto-\mathcal C\sigma_+,
\quad v_+\mapsto C_{\rm v}v_-,
\quad v_-\mapsto C_{\rm v}v_+,
\quad X\mapsto C_qX.
\tag{16}
\]

Now \(\mathsf T_cU(\alpha)\mathsf T_c^{-1}=U(-\alpha)\), and antiunitarity implies \(\mathsf T_cQ\mathsf T_c^{-1}=Q\). At a conjugation-real seed, it acts on the branch by \((r,\theta)\mapsto(r,-\theta)\). The radial light coordinate is even and the angular one is odd. Circle invariance restricts a local light superpotential to a function of \(r\), which is even, so the same protection follows.

On \(V=\operatorname{Sym}(6)\), \(\mathcal C\) has 12 even and nine odd directions. Nevertheless, the doubled \(\sigma\) system has 21 of each \(\mathsf T_c\) parity. The algebraic flip adds one of each, giving 22 and 22. Its constraint removes one of each from the physical Hubbard space, leaving 20 and 20, including the one-even/one-odd light pair.

## Anomaly scope

The real-superfield involution should not be called anomaly-free on the basis of the classical action. For time reversal squaring to \((-1)^F\), the elementary Majorana gravitational anomaly is valued modulo 16; a same-sign pair contributes two units, up to the overall convention. This is the standard anomaly described by [Tachikawa and Yonekura, section 1](https://arxiv.org/html/1610.07010#S1).

Thus the two light fermions have the usual \(\pm2\) gravitational contribution under \(\mathsf T_0\), whereas their opposite \(\mathsf T_c\) signs cancel that elementary contribution. The latter does not calculate mixed \(U(1)\)-time-reversal anomalies or specify a regulator. Hubbard and flip variables are not automatically independent ultraviolet fermions, so their algebraic counts are not a substitute for anomaly matching in a proposed ultraviolet completion.

A global anomaly concerns coupling to background fields and nonorientable manifolds; it is not, by itself, permission to generate a forbidden local potential in flat space. The appropriate bounded conclusion is that (5) and, under the stated conjugation assumptions, (16) are consistent local time-reversal actions, with the protected two-modulus kernel proved above. The full ultraviolet anomaly and fixed-point questions remain separate.
