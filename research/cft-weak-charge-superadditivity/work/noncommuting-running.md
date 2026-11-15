# Noncommuting bilinear running and the charged critical limit

The five dressed vector topologies admit a leading-\(1/N\) lift to a complete real symmetric bilinear basis. The result gives both finite quartic beta functions and a charged Hubbard limit with vanishing inverse coupling. In that limit it produces an explicit three-dimensional beta function for \(c/d\), and nonzero counterterms for physical charge-two quartics initially absent from the source ansatz. This is a research derivation pending external review; it does not establish a full finite-\(N\) CFT or a charge-superadditivity counterexample.

The implementation is [noncommuting_running.py](noncommuting_running.py), using the basis and invariant projection in [quartic_running.py](quartic_running.py). All hatted beta functions below mean \(\widehat\beta=\pi^2N\beta\).

## Bilinear algebra

Use real symmetric matrices \(T_I\), normalized by

\[
\frac12\operatorname{Tr}(T_IT_J)=\delta_{IJ},
\qquad J_I=\frac12\sum_{a=1}^{N}V_a^TT_IV_a,
\qquad W_4=\frac1N J^TGJ.
\]

For the parity-doubled model the complete algebra is \(\operatorname{Sym}_4\oplus\operatorname{Sym}_4\), of dimension twenty. The independent flavor groups are \(O(N)_+\times O(N)_-\); block-diagonal mass matrices do not identify their vector indices. The ten invariant quartics are described in [quartic channel](quartic-channel.md).

Define the symmetric Jordan structure tensor and its contraction

\[
d_{IJK}=\frac12\operatorname{Tr}(T_IT_JT_K),
\qquad
\mathcal R(X,Y)_{IJ}
=\sum_{KLMN}d_{IKL}d_{JMN}X_{KM}Y_{LN}.
\]

Equivalently, regarding \(d_I\) as a matrix,

\[
\mathcal R(X,Y)_{IJ}=\operatorname{Tr}(d_I Xd_JY).
\]

For symmetric \(X,Y\), the result is symmetric and \(\mathcal R(X,Y)=\mathcal R(Y,X)\). A complete Jordan-closed basis is needed: replacing it by only the original four mediator matrices would discard intermediate bilinear channels. In the commuting density basis, \(\mathcal R(X,Y)=X\circ Y\), recovering the entrywise products of [matrix running](matrix-running.md).

## Supergraph ordering

The momentum and superspace coefficients are taken from [Aharony–Sharon, arXiv:1905.07146, Appendix B, figures 21–25](https://arxiv.org/pdf/1905.07146). The noncommuting flavor order must be retained before combining diagrams.

For a symmetric channel matrix \(B\), put \(S_B=\sum_{KL}B_{KL}T_KT_L\), and define two operators on bilinears:

\[
\begin{aligned}
\mathcal P_B{}_{IJ}&=\frac12\operatorname{Tr}(T_IT_JS_B),\\
\mathcal Q_B{}_{IJ}&=\frac12\sum_{KL}B_{KL}
\operatorname{Tr}(T_IT_KT_JT_L).
\end{aligned}
\]

Figure 21(a) has alternating external and internal vertices around its four-vertex vector loop and gives \(\mathcal Q_B\). Figure 21(b) has adjacent external vertices and gives \(\mathcal P_B\). Their divergent coefficients are equal. In figure 25(a), the vertex insertion is a sandwich \(T_KT_IT_L\); figure 25(b) instead supplies the external self-energy. Including the external-leg term of the Callan–Symanzik equation leaves the same average

\[
E_B=\frac12(\mathcal P_B+\mathcal Q_B).
\]

Completeness of the symmetric bilinear basis gives the useful identity

\[
\boxed{E_B=\mathcal R(B,I).}
\]

For example, insert a complete basis between the two Jordan products \(\tfrac12\{T_I,T_K\}\) and \(\tfrac12\{T_J,T_L\}\). The resulting trace is one quarter of the sum of the adjacent and alternating four-matrix traces, precisely the average above. Thus using the leg matrix alone would miss a noncommuting contraction even though it works in the density case.

The two triangular closed loops in topology (b) contribute one \(d\) tensor each. The triangle/open-line combination in topology (c), and the two open lines in topology (d), give the same bilinear operation \(\mathcal R\). Symmetric external vector pairs project ordered products onto their Jordan product; antisymmetric flavor matrices do not define scalar bilinears here.

## Finite quartic beta function

Define the bubble-chain matrix functions

\[
A=32G(G^2+16I)^{-1},\qquad
B=8G^2(G^2+16I)^{-1},
\]

and

\[
E=\mathcal R(B,I),\qquad
K=\mathcal R(A,B),\qquad
H=\mathcal R(A,A)-\mathcal R(B,B).
\]

The leading-\(1/N\), all-orders-in-finite-\(G\) result is

\[
\boxed{
\widehat\beta_G=EG+GE+K+\frac18(GH+HG)-\frac1{16}GKG.
}
\]

Terms of order \(N^{-2}\) in \(\beta_G\) are omitted. No large-charge limit enters this RG calculation.

To see the cancellation of nonlocal superspace structures, write \(z=D^2/|p|\), \(z^2=-1\), and \(C=A+zB=2G(I-zG/4)^{-1}\). After including external-leg renormalization, the five logarithmic structures are

\[
\begin{aligned}
L={}&-\frac z4 CEC
-\frac z{32}C\mathcal R(C,C)C
-\frac18\{C,\mathcal R(C,C)\}\\
&-2\mathcal R(A,B)-\{E,C\}.
\end{aligned}
\]

The coupling derivative of the chain yields

\[
\widehat\beta_G=-\frac12(I-zG/4)L(I-zG/4).
\]

Using \(\mathcal R(C,C)=H+2zK\), all \(z\) terms cancel exactly, giving the boxed local real expression. This also fixes the relative contribution of the adjacent and alternating type-(a) loops.

### Weak-coupling calibration

Expansion gives

\[
\boxed{
\widehat\beta_G^{(3)}=
\frac12\left[
\{\mathcal R(G^2,I),G\}
+\{G,\mathcal R(G,G)\}
+2\mathcal R(G,G^2)
\right].
}
\]

This agrees with a direct leading-color contraction of the full real-quartic tensor beta function in [Popov, arXiv:1907.02440, equation 4.3](https://arxiv.org/html/1907.02440#S4). The comparison uses the full noncommuting twenty-channel basis, not only diagonal densities. At the generic ten-coupling test point \((-2,1,1,-3,1,-1,2,1,-1,1)\), the implementation agrees with the exact finite-rank tensor extraction to approximately \(1.4\times10^{-14}\). The independent color-pairing derivation and complete cubic polynomial are retained in [quartic-running.json](quartic-running.json).

## Charged critical boundary

Let \(P\) project onto the normalized real and imaginary components of

\[
K_a=c(V_+-V_-)+d(Z_+-Z_-).
\]

Its rank is two. With the normalized bilinear basis, the local charge-two vector is proportional to \((c,\sqrt2d)\), and the block combination is odd. Put \(Q=I-P\) and choose the representative \(G_0=QG_0Q\) for finite local quartics.

The charged Hubbard theory is obtained as the inverse-coupling boundary

\[
G_{\rm total}=G_0+\Lambda P,\qquad \Lambda\to\infty.
\]

The finite-\(\Lambda\) regulator need not preserve the time-reversal assignment. The boundary must: a local \(|\Phi|^2\) superpotential term is forbidden, so its generated inverse coupling must be checked rather than added as a parameter.

For the finite matrix \(G_0\), form \(A_0,B_0\) from the preceding chain functions and set

\[
B_\infty=B_0+8P,\quad
E=\mathcal R(B_\infty,I),\quad
K=\mathcal R(A_0,B_\infty),\quad
H=\mathcal R(A_0,A_0)-\mathcal R(B_\infty,B_\infty).
\]

The physical finite-quartic and projector flows are

\[
\boxed{
\widehat\beta_{G_0}^{\perp}
=Q\left[\{E,G_0\}+K+\frac18\{G_0,H\}
-\frac1{16}G_0KG_0\right]Q,
}
\]

\[
\boxed{
\widehat\beta_P
=Q\left(E+\frac H8-\frac{G_0K}{16}\right)P
+P\left(E+\frac H8-\frac{KG_0}{16}\right)Q.
}
\]

The potentially generated inverse mass is

\[
\widehat\beta_{\Lambda^{-1}}\big|_P=\frac1{16}PKP.
\]

For the invariant family this vanishes by symmetry. Under block exchange, \(G_0\) and \(A_0\) are odd, while \(B_\infty\) is even, so \(K\) is odd. The entire image of \(P\) is block-odd; a quadratic form restricted to that image is block-even. Hence \(PKP=0\). This realizes the prohibition on a local \(|\Phi|^2\) term in the RG calculation.

The first formula is the beta in the physical quotient, not the derivative of an arbitrarily fixed ambient matrix. As \(P\) moves, the representative also has a connection term \(-\dot P G_0-G_0\dot P\). These terms are redundant Hubbard shifts and vanish under the quotient projection, but the coordinates on the quotient themselves depend on \(c/d\).

## Critical coordinate chart

Write \(R=c/d\ne0\). In the ten-coupling convention \((p,q,s,x,u,v,w,z,h,k)\) of the channel note, physical local coordinates can be chosen as

\[
(p,q,s,x,u,w,\mathcal H,\mathcal K),
\qquad
\mathcal H=h-\frac vR-Rz,
\qquad
\mathcal K=k+\frac vR-Rz.
\]

There are eight rather than ten local directions because a shift of \(\Phi\) by a charge-two block-even bilinear removes the two quartics containing \(K_a\). Choosing \(v=z=0\) is a convenient coordinate representative, followed by projection with \(Q\).

The script's nine-coordinate flow includes the derivative of this quotient map. In particular, if \(\widehat\beta_{G_0}^{\perp}\) is first converted to ten ambient coefficients, the derivatives of \(\mathcal H,\mathcal K\) also contain

\[
\left(\frac v{R^2}-z\right)\widehat\beta_R,
\qquad
\left(-\frac v{R^2}-z\right)\widehat\beta_R,
\]

respectively. At a fixed point \(\beta_R=0\), but retaining these terms is necessary for interpreting the flow away from a zero.

## A direct three-dimensional ratio beta function

At \(G_0=0\), no finite local quartic is generated at this leading order. The projector flow nevertheless selects the relative charged coupling. For \(N\) copies of each parity block,

\[
\boxed{
\beta_R=-\frac{2R(R^2-4)}{\pi^2N(R^2+2)}+O(N^{-2}).
}
\]

This is a strictly three-dimensional critical calculation, not the substitution \(\epsilon=1\) into the earlier cubic beta functions. The mixed ratio is \(R=2\), with linear eigenvalue \(-8/(3\pi^2N)\). A single block with \(N\) copies has twice this coefficient, because it has half as many vector multiplets coupled to the same charged singlet.

One derivation uses a normalized charge-two vector \(u=(\cos\theta,\sin\theta)\), with \(R=\sqrt2\cot\theta\). The operation \(\mathcal R(P,P)\) carries charges zero or four and annihilates the charge-two projector. The remaining rotation is \(8Q\mathcal R(P,I)P\). Its explicit trace evaluates to the displayed rational beta function.

The source-free model still has the competing charged \(\Psi\) branch described in [critical mass matrix](critical-mass-matrix.md). Selecting its critical ratio does not make its \(\Phi\) branch the projected minimum.

## An explicit charged-channel counterterm

At \(R=2\), take the finite density source

\[
(p,q,s,x)=(-2g,g,g,-3g),\qquad
u=w=\mathcal H=\mathcal K=0.
\]

This is on the two-neutral-mediator rank surface. The charged critical flow generates physical charge-two quartics:

\[
\boxed{
\widehat\beta_{\mathcal H}
=\frac{32g}{3(5g^2+8)},\qquad
\widehat\beta_{\mathcal K}
=-\frac{32g}{3(5g^2+8)},
}
\]

and shifts the charged ratio,

\[
\boxed{\widehat\beta_R=\frac{58g^2}{3(5g^2+8)}.}
\]

These are nonzero for every \(g\ne0\), already at leading \(1/N\). Thus the absence of these physical quartics in the source ansatz is dynamically violated in the charged-critical theory, not merely in a finite local-quartic approximation. The exact trace coefficients underlying the three expressions are \(1/12,-1/12,29/6\), evaluated by the script with rational and square-root arithmetic.

The previously studied repaired sample \(a=1/3,b=-1,c=1,d=1/2\), \(\tau=(\sqrt{10}+\sqrt{34})/(6\pi)\), has common neutral \(A\) couplings. Its initial physical parameters are

\[
(p,q,s,x,u,w,\mathcal H,\mathcal K,R)
=\left(-\frac1{3\tau},\frac1\tau,\frac2{3\tau},-\frac4{3\tau},0,0,0,0,2\right).
\]

The hatted beta vector is approximately

\[
(-0.736146181,\ 25.968655223,\ 16.813935247,\ -22.495514507,
\ 0,\ 0,\ 0,\ 0,\ 2.425221202).
\]

This sample is therefore not a zero of the leading finite-\(N\) RG flow. Its vanishing physical charge-two beta at this initial point is special to the common-\(A\) restriction; the density and ratio beta functions already move it away. Its forbidden inverse-mass and out-of-symmetry projector residuals vanish numerically at roundoff level.

## Exact source-free linearization

At \(G_0=0,R=2\), the ratio direction has eigenvalue \(-8/3\), while the local-quartic derivative follows directly by linearizing the matrix formula:

\[
\widehat\beta^{\rm lin}_{G_0}
=8Q\left[\{\mathcal R(P,I)-\mathcal R(P,P),G_0\}
+2\mathcal R(G_0,P)\right]Q.
\]

In the order \((p,q,s,x,u,w,\mathcal H,\mathcal K)\), its exact Jacobian is

\[
J_8=\frac19
\begin{pmatrix}
10&0&1&-5&0&0&-4&-4\\
0&58&1&5&0&0&-12&20\\
2&2&34&-24&0&0&16&-16\\
-10&10&-24&34&0&0&-8&24\\
0&0&0&0&12&24&0&0\\
0&0&0&0&6&32&0&-4\\
-6&-6&6&0&0&-12&12&0\\
-6&18&-6&12&0&-36&-12&48
\end{pmatrix}.
\]

The exact trace calculation in [noncommuting_origin_spectrum.py](noncommuting_origin_spectrum.py) constructs this matrix from the integer raw bilinear matrices and their exact square-root normalizations. It does not recover rational coefficients by fitting a floating-point Jacobian. Its characteristic polynomial is

\[
\det(tI-J_8)=\frac{(3t-8)(9t^2-60t+32)}{177147}\,f_5(t),
\]

\[
f_5(t)=6561t^5-113724t^4+594864t^3-1101888t^2+672768t-114688.
\]

All eight eigenvalues are strictly positive. The linear and quadratic factors contribute \(8/3\) and \((10\pm2\sqrt{17})/3\). A positively rescaled Sturm chain for the remaining factor is

\[
\begin{aligned}
&f_5(t),\\
&3645t^4-50544t^3+198288t^2-244864t+74752,\\
&60507t^3-450144t^2+773232t-274816,\\
&1312335t^2-4130922t+1839704,\\
&1228914567t-849903884,\qquad 1.
\end{aligned}
\]

At zero its signs are \(-,+,-,+,-,+\), and at positive infinity every sign is positive. Sturm's theorem gives five distinct positive roots. Together with the ratio eigenvalue \(-8/3\), the full nine-dimensional leading RG Jacobian is nonsingular. There is one relevant direction and eight irrelevant directions in the convention \(\beta=\mu\,d/d\mu\). This removes a leading-order marginal obstruction to a formal higher-order continuation, conditional on a smooth \(1/N\) expansion; it is not a proof that such a finite-\(N\) CFT exists.

## Flat-branch criterion at a critical RG zero

The beta-function zero fixes \((G_0,P)\); it does not set the expectation values of all Hubbard fields. Let \(G_0^+\) denote the Moore–Penrose inverse on \(\operatorname{Im}G_0\), let \(\sigma_Q\in\operatorname{Im}G_0\), and let \(\sigma_P\in\operatorname{Im}P\) be unrestricted. The Hubbard representation of the local quartics and the critical charged channel is

\[
W=\sigma^TJ-\frac N4\sigma_Q^TG_0^+\sigma_Q,
\qquad \sigma=\sigma_P+\sigma_Q,
\qquad M(\sigma)=\sum_I\sigma_IT_I.
\]

Eliminating \(\sigma_Q\) gives \(N^{-1}J^TG_0J\), fixing the factor of four and the sign. At zero vector expectation value and with every eigenmass of \(M\) nonzero, the leading large-\(N\) superpotential is

\[
\boxed{\frac{W_{\rm eff}}N
=-\frac14\sigma_Q^TG_0^+\sigma_Q
-\frac1{16\pi}\operatorname{Tr}\big(M|M|\big).}
\]

This includes the full Gaussian vector determinant at fixed Hubbard background. Hubbard fluctuations enter at lower order in \(N\). Define \(w_I(M)=\operatorname{Tr}(T_I|M|)\). Stationarity in the active Hubbard space \(\operatorname{Im}G_0\oplus\operatorname{Im}P\) is equivalent to

\[
\boxed{\sigma_Q=-\frac1{4\pi}G_0w(M),\qquad Pw(M)=0.}
\]

There is no independent equation in a kernel direction of \(G_0\) outside \(P\), because that auxiliary field was not introduced. Using a full inverse in a singular chart would add spurious equations. These equations are homogeneous of degree one in \(\sigma\). A nonzero stationary solution therefore generates a radial family, and a nonzero charged critical projection generates its \(U(1)\) orbit. Euler's identity also gives \(W_{\rm eff}=0\) on the stationary family. The existence of this branch is a separate calculation from the RG zero.

### Time-reversal reduction

Choose the charged critical expectation value real and preserve charge conjugation. The six local real matrices are ordered as \((P,C,U_r,V_r,W_r,Z_r)\), with the normalization \(\operatorname{Tr}(T_iT_j)=2\delta_{ij}\). Write \(B_o,B_e\) for the isometric embeddings into block-odd and block-even twenty-channel vectors. Put

\[
\sigma=B_oh,\qquad M=\frac1{\sqrt2}\operatorname{diag}(H,-H),
\quad H=\sum_{i=1}^{6}h_iT_i,
\quad C=B_o^TG_0B_e,
\]

\[
k=\frac1{\sqrt{R^2+2}}(0,0,0,R,0,\sqrt2)^T.
\]

Here (C) is a six-by-six real matrix, not the bubble-chain kernel used earlier. With unit real critical amplitude, the complete gap equation in this symmetry sector is

\[
\boxed{h=k-\frac1{4\pi}Cw(H),\qquad w_i(H)=\operatorname{Tr}(T_i|H|).}
\]

The normalization has no extra factor of \(\sqrt2\): \(w(M)=B_ew(H)\). Since \(k^TC=0\), every solution satisfies \(k^Th=1\). The critical tadpole \(Pw(M)\) vanishes by block parity. The tree superpotential and the signed determinant each vanish identically on this time-reversal fixed subspace; their gradients normal to it give the six nontrivial equations above. Charge-conjugation-odd equations vanish by symmetry. A bare charged mass \(h=k\) solves the equation only if \(Cw(H(k))=0\); generic finite quartics induce additional neutral and charged mass components.

### Analytic existence neighborhood

The matrix absolute-value map is globally one-Lipschitz in the Frobenius norm on real symmetric matrices. To see this directly, diagonalize two matrices and express the squared norm of their difference in the two eigenbases; the scalar bound \(\big||a|-|b|\big|\le|a-b|\) applies term by term with nonnegative squared overlap weights. The six-dimensional real symmetry sector is closed under the absolute-value map. Thus

\[
\|w(H(h))-w(H(\widetilde h))\|_2\le2\|h-\widetilde h\|_2.
\]

Consequently \(\|C\|_2<2\pi\) makes the gap map a strict contraction. It then has a unique solution in this entire six-dimensional symmetry sector, without choosing a mass-sign chamber. Set \(a=\|C\|_2/(2\pi)<1\). The solution obeys

\[
\|h-k\|_2\le\frac{a}{1-a}.
\]

For the charged source, the smallest absolute eigenvalue of \(H(k)\) is

\[
m_0(R)=\frac{\sqrt{R^2+4}-|R|}{2\sqrt{R^2+2}}>0.
\]

The sufficient bound \(\sqrt2\,a/(1-a)<m_0(R)\) therefore preserves the vector mass gap. This gives an explicit open neighborhood with a gapped charged branch. It is a sufficient small-coupling criterion, not a restriction imposed on the numerical fixed points, whose local quartics can be large.

### Additional light-field test

At a gapped mass matrix with eigenvalues \(m_a\), the derivative of its absolute value is obtained in its eigenbasis from

\[
\big(D|M|[\delta M]\big)_{ab}
=\ell_{ab}(\delta M)_{ab},\qquad
\ell_{ab}=\frac{|m_a|-|m_b|}{m_a-m_b},
\]

with the continuous same-eigenvalue value \(\ell_{aa}=\operatorname{sgn}(m_a)\). The full superpotential Hessian, restricted to the active Hubbard space, is

\[
\boxed{\frac1N\frac{\partial^2W_{\rm eff}}{\partial\sigma_I\partial\sigma_J}
=-\frac12(G_0^+)_{IJ}
-\frac1{8\pi}\operatorname{Tr}\big(T_I D|M|[T_J]\big).}
\]

Radial homogeneity and the charged orbit provide two null vectors. Exactly two null vectors, together with a gapped vector spectrum, is the required leading-order local test for a branch with only two light real supermultiplets. In particular, invertibility of the six-variable gap Jacobian at fixed critical amplitude does not check the charge-conjugation-odd transverse sector. A healthy induced kinetic form and the charged sphere fluctuation problem remain separate tests. If an eigenmass reaches zero, the determinant is not differentiable in the required way and vector condensation must be included; this uncondensed gap equation does not classify those competing branches.

The bounded fixed-point search has already found fourteen numerical zeros in ten sign classes, as recorded in [critical fixed point](critical-fixed-point.md) and [its data](critical-fixed-point.json). Applying the foregoing equations, [critical moduli](critical-moduli.md) finds the source-free branch and a gapped two-modulus branch at one nonzero sign class. The corresponding full auxiliary-Hessian test is included there. Failure to find a branch at other roots in a bounded search is not a nonexistence proof.

## Reproduction and remaining work

Run

```sh
uv run research/cft-weak-charge-superadditivity/work/noncommuting_running.py
```

The module exports:

* `resummed_beta(G)` for the full finite-quartic matrix flow.
* `critical_flow(G0, P)` for the quotient matrix beta, projector beta, and inverse-mass diagnostic.
* `critical_chart_beta(parameters, diagnostics=True)` for the nine physical coordinates, with full matrix residuals as well as projected coordinates.
* `critical_chart_matrix(coordinates, R)` and `critical_frame(R)` for chart construction.

All return hatted beta functions. The implementation retains complete matrix diagnostics so that a vanishing nine-coordinate projection cannot silently conceal a generated forbidden mass or a component outside the invariant space.

The coupled leading RG zero search and the first gap solves are now recorded in the linked notes. The remaining task is to control higher orders in \(1/N\), determine competing branches and the sphere spectrum at the same fixed point, and establish the corresponding admissible finite-\(N\) CFT. The leading beta function and a local supersymmetric flat branch do not identify the exact projected sphere minimum.
