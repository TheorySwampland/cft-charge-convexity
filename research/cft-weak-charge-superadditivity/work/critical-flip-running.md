# Charged-flip RG for the doubled six-vector model

The parity-doubled model with heavy circle charges \((1,2,3)\) and one charged flip has a symmetry-complete leading-\(1/N\) RG problem with twenty-three real physical coordinates. The positive planar source construction does not define a closed smaller coupling space: its beta function generates cross-block quartics absent from a mirrored single-block Hubbard matrix. The completed bounded solves and one directed continuation from each repaired seed did not find an RG zero. This finite search does not establish nonexistence of a zero in the positive matching neighborhood.

The implementation is [critical_flip_running.py](critical_flip_running.py), and the initial seed and solve records are in [critical-flip-running.json](critical-flip-running.json). These use the noncommuting dressed beta function derived in [noncommuting running](noncommuting-running.md); no new momentum integral is assumed. All hatted beta functions are multiplied by \(\pi^2N\). An RG zero would still require solving the gap and sphere matching problem at that same zero.

## Complete invariant space

Each parity block contains three complex \(O(N)\) vectors, of charges one, two, and three. Its real symmetric bilinears form \(\operatorname{Sym}_6\), of dimension twenty-one. The two blocks have independent \(O(N)\) flavor groups. Use all forty-two real matrices in \(\operatorname{Sym}_6\oplus\operatorname{Sym}_6\), normalized by \(\operatorname{Tr}(T_IT_J)=2\delta_{IJ}\).

The circle representation of one block decomposes as follows. A charged multiplicity denotes a complex representation and therefore twice as many real bilinears.

| Charge | Bilinear family | Multiplicity |
| --- | --- | --- |
| 0 | Three densities | 3 real |
| 1 | \(\bar z_1z_2,\bar z_2z_3\) | 2 complex |
| 2 | \(z_1^2,\bar z_1z_3\) | 2 complex |
| 3 | \(z_1z_2\) | 1 complex |
| 4 | \(z_2^2,z_1z_3\) | 2 complex |
| 5 | \(z_2z_3\) | 1 complex |
| 6 | \(z_3^2\) | 1 complex |

The seed and its real flip preserve ordinary charge conjugation. They also preserve the physical odd-superpotential involution exchanging the two vector blocks. In the bilinear block-even and block-odd basis, every allowed real quartic coupling matrix therefore has only even–odd entries. At each charge \(q\), its independent block is an arbitrary real matrix \(M_q\) of size \(m_q\times m_q\). For \(q>0\), the same matrix acts on both real and imaginary components. It need not be symmetric: its antisymmetric part is a cross-block interaction allowed by all stated symmetries.

Writing \(B_{o,q}\) and \(B_{e,q}\) for the isometric odd and even embeddings, the ambient matrix is

\[
G=\sum_{q,\,\text{real/imag}}
\left(B_{o,q}M_qB_{e,q}^T+B_{e,q}M_q^TB_{o,q}^T\right).
\]

The neutral sector appears once. The number of finite quartics is

\[
3^2+2^2+2^2+1^2+2^2+1^2+1^2=24.
\]

This count assumes the exact conjugation symmetry retained by the real seed. Dropping it allows additional imaginary invariant couplings and defines a larger problem. The present calculation does not drop that exact symmetry.

## Flip and normalization

The planar construction uses matrices \(E_I\) with \(\operatorname{Tr}(E_IE_J)=\delta_{IJ}\), and \(\widehat K=4\pi K\). Thus \(T_I=\sqrt2 E_I\). Let \(D=\operatorname{diag}(K,-K)\), let \(L=(\ell,\ell)^T\) in the selected charged multiplicity sector, and suppress the duplicated real and imaginary components. In native mass coordinates,

\[
\frac WN=\frac12\sigma^TD\sigma+\sigma^Tj+X^TL^T\sigma,
\qquad j_I=\frac1{2N}\sum_a v_a^TE_Iv_a.
\]

Eliminating \(\sigma\) gives

\[
\frac{W_{\rm eff}}N=-\frac12j^TD^{-1}j
-X^TL^TD^{-1}j-\frac12X^TL^TD^{-1}LX.
\]

The last term vanishes identically because the two blocks cancel. In the normalized quartic convention \(W_4=J^TGJ/N\), the finite coupling before quotienting is

\[
\boxed{G_{\rm bare}=-\pi\operatorname{diag}(\widehat K^{-1},-\widehat K^{-1}).}
\]

The charged critical bilinear direction is block-odd and proportional to \(\widehat K_q^{-1}\ell\). Let \(P\) project onto its real and imaginary components and let \(Q=I-P\). The physical finite representative is

\[
\boxed{G_0=QG_{\rm bare}Q.}
\]

This conversion is important: inserting \(\widehat K\), or its inverse without the factor \(-\pi\), into the quartic beta function would describe a different point.

## Critical quotient and active field count

For a charged multiplicity \(m\), choose a real unit critical direction \(u\in\mathbb R^m\). The quotient removes the row along \(u\), so the corresponding finite block obeys \(u^TM_q=0\). Its dimension decreases from \(m^2\) to \(m(m-1)\). The critical direction itself lies in \(\mathbb{RP}^{m-1}\). Thus one complex flip leaves

\[
(24-m)+(m-1)=23
\]

physical real RG coordinates, independently of the selected charged multiplicity. For the charge-two or charge-four repair, \(m=2\), giving twenty-two finite coordinates and one angle.

The code uses

\[
u=(\cos\theta,\sin\theta),\qquad
t=(-\sin\theta,\cos\theta),\qquad M_{q_*}=t a^T,
\quad a\in\mathbb R^2.
\]

All other blocks are unrestricted real matrices. This orthonormal quotient chart is useful because \(\dot t=-\dot\theta u\) lies entirely in the removed direction. The projected finite beta therefore gives \(\dot a=t^TB_o^T\beta_{G_0}B_e\), without an additional coordinate derivative. The equivalent raw-coefficient quotient used for the earlier four-vector model did require such a derivative.

The repaired seed has rank \(G_0=38\); adding its rank-two critical projector gives forty active mass-source coordinates. The remaining two ambient bilinears are not auxiliary fields. Their block-even direction is exactly the original flip row \(\ell\), since

\[
t^T\widehat K^{-1}\ell=0.
\]

This matches integrating out the algebraic flip field, which imposes the two real constraints \(L^T\sigma=0\). Counting all forty-two ambient bilinears as active would introduce spurious normal equations and spurious modes.

## Matrix flow and symmetry constraint

Define the complete Jordan contraction

\[
\mathcal R(X,Y)_{IJ}=\operatorname{Tr}(d_I Xd_JY),\qquad
d_{IJK}=\frac12\operatorname{Tr}(T_IT_JT_K).
\]

For \(G_0=QG_0Q\), put

\[
\begin{aligned}
A&=32G_0(G_0^2+16I)^{-1},\\
B&=8G_0^2(G_0^2+16I)^{-1}+8P,\\
E&=\mathcal R(B,I),\qquad K=\mathcal R(A,B),\\
H&=\mathcal R(A,A)-\mathcal R(B,B),\qquad M=E+H/8.
\end{aligned}
\]

The finite and critical flows are

\[
\widehat\beta_{G_0}^{\perp}
=Q\left(\{M,G_0\}+K-\frac1{16}G_0KG_0\right)Q,
\]

\[
\widehat\beta_P
=Q\left(M-\frac1{16}G_0K\right)P+\text{transpose}.
\]

The potential inverse critical mass is \(PKP/16\). It vanishes identically in this invariant space: \(G_0,A,K\) are block-exchange odd, whereas the entire critical image is block-odd. A quadratic form restricted to that image cannot be block-exchange odd. The angle beta is

\[
\widehat\beta_\theta
=\frac14\operatorname{Tr}\left[(\partial_\theta P)\widehat\beta_P\right],
\qquad \|\partial_\theta P\|_F^2=4.
\]

The implementation checks the full finite matrix, projector rotation, and inverse-mass residual, in addition to its twenty-three coordinates. At both repaired seeds, the out-of-invariant and projector-tangent residuals are at roundoff level.

## Generated cross-block coupling

The mirrored source starts with symmetric finite blocks outside the flipped sector. At the charge-two repaired seed, the antisymmetric neutral beta block is approximately

\[
\frac12(\widehat\beta_{M_0}-\widehat\beta_{M_0}^T)=
\begin{pmatrix}
0&-16.87080121&88.10784211\\
16.87080121&0&0.14968479\\
-88.10784211&-0.14968479&0
\end{pmatrix}.
\]

The charge-four multiplicity block also acquires antisymmetric entry \((1,2)=0.27003442\). These are actual generated beta components, not just symmetry-allowed operators. A search restricted to the original twenty-one-dimensional single-block tree matrix would miss them. The repair therefore needs the full twenty-three-coordinate critical quotient even when its matching seed was constructed from a single \(\widehat K\).

## Source-free boundary

The exact orientation flows and competing branches are derived in [critical flip axis](critical-flip-axis.md). With normalized-channel ratio \(r=u_{\rm self}/u_{\rm cross}\),

\[
\widehat\beta_r^{(q=2)}=-\frac{2r(r^2-2)}{1+r^2},\qquad
\widehat\beta_r^{(q=4)}=\frac{2r(2r^2-1)}{1+r^2}.
\]

The mixed roots are \(r=\sqrt2\) and \(r=1/\sqrt2\), respectively. The charge-two source-free theory leaves the charge-two heavy species decoupled. The charge-four source-free model has an \(\mathcal N=2\) superpotential formulation and a competing charge-three chiral axis. These endpoints do not preserve the intended unprotected projected-minimum construction. A useful continuation must find a nonzero finite-quartic root and recompute its branch and coefficient.

## Directed numerical result

The initial points use the charge-two and charge-four rows perpendicular to the saved auxiliary vector in [critical-sign-resonance.json](critical-sign-resonance.json). Their critical directions are

\[
u_{q=2}\simeq(0.9992809634,0.0379151188),\qquad
u_{q=4}\simeq(-0.1721039351,-0.9850787966).
\]

The charge-two and charge-four repairs are fully matched in [critical-flip.json](critical-flip.json) and [critical-flip-q4.json](critical-flip-q4.json). Both aligned flips retain the positive planar coefficient. Their smallest nonzero normal Hessian eigenvalues are only about \(2.8\times10^{-6}\) and \(2.6\times10^{-6}\), respectively, so their local regularity does not justify transporting the branch across a large coupling displacement. The RG mapping reconstructs each projected seed to better than \(10^{-13}\). Their initial full hatted beta norms are approximately \(14518.85\) and \(12029.57\), respectively. Thus positivity of the planar matching coefficient does not already put these seeds close to an RG zero.

The first directed pass used bounded least squares with a complex-step Jacobian, starting at each repaired seed, with at most 160 function evaluations. Neither point reached the coordinate bound. The terminal full matrix residuals were \(4.08988\) for charge two and \(50.9750\) for charge four. The finite coupling norms remained large, approximately \(256.26\) and \(265.30\).

The authoritative completed continuation record is [critical-flip-continuation.json](critical-flip-continuation.json), produced by [critical_flip_continuation.py](critical_flip_continuation.py). Each saved terminal point received one further bounded solve with at most 300 function evaluations. Residual weights matched the complete matrix Frobenius norm, and parameter scaling was fixed. No random starts were used. Both continuations stopped at the evaluation limit, with `accepted_finite_root=false`.

| Flip charge | Final full beta residual | \(\|G_0\|_F\) | Largest local coordinate | Smallest Jacobian singular value | Numerical rank of \(G_0\) |
| --- | --- | --- | --- | --- | --- |
| 2 | 3.41426418 | 329.09444 | 143.81802 | 0.00359160 | 18 |
| 4 | 11.31303009 | 289.50709 | 111.88240 | 0.00168683 | 38 |

The local-coordinate bounds were \(\pm300\), and neither solve reached a coordinate or angle bound. Their twenty-three-dimensional Jacobians remained numerically full rank, but their largest singular values grew to approximately \(7561.85\) and \(6983.03\). The corresponding least-norm Newton steps had norms approximately \(524.70\) and \(2192.08\). These are poorly conditioned nonzero-residual terminal points, not isolated fixed points. In particular their angle betas remain approximately \(-1.40970607\) and \(3.59486244\), so the failure to solve the equations is not a roundoff issue or a missed forbidden-mass component.

The charge-two finite-matrix rank in the table uses the implementation's absolute \(10^{-8}\) singular-value threshold. Several finite couplings became very small during this continuation. This observation alone does not identify an additional critical boundary or certify an RG trajectory: the calculation was a root finder, and its terminal beta remains nonzero. The original forty-active-field gap analysis must not be transferred to that lower-rank terminal matrix. No new gap or inverse-charge matching calculation was performed at either terminal point, because neither is an RG zero.

## Reproduction and remaining condition

The initial directed pass is reproduced with

```sh
uv run research/cft-weak-charge-superadditivity/work/critical_flip_running.py --solve --max-nfev 160
```

Without `--solve`, the script only constructs the two seeds and records their matrix beta functions. The optional `--nearby` flag adds two specified nearby starts per seed, but those starts were not used in the initial pass above.

### Moderate-hierarchy comparison

A separate positive protected seed at \(M=30\) was subsequently constructed in [critical-flip-seed-M30.json](critical-flip-seed-M30.json). Its aligned charge-two flip has \(B\simeq0.0026479759>0\) and normal Hessian gap approximately \(0.0130107\), improving the original \(M=1000\) normal gap by roughly \(4600\). The simple rational flip \(\ell=(1,0)\) also remains positive. This improves the local matching neighborhood, but does not by itself improve the RG equations.

The one proposed additional solve was conditional on materially improved RG conditioning. The comparison used the exact same symmetry-complete chart and complex-step Jacobian, without rerunning either old search. Initial conditioning is saved in [critical-flip-seed-conditioning.json](critical-flip-seed-conditioning.json) for the old seeds and [critical-flip-moderate.json](critical-flip-moderate.json) for the new ones.

| Charge-two seed | Full beta residual | Smallest Jacobian singular value | Largest Jacobian singular value | Least-norm Newton step |
| --- | --- | --- | --- | --- |
| \(M=1000\), aligned | 14518.85 | 0.286109 | 1709.51 | 349.41 |
| \(M=30\), aligned | 22489.67 | 0.0108928 | 1770.58 | 8701.05 |
| \(M=30\), simple | 22529.91 | 0.00917487 | 1768.38 | 10346.80 |

The aligned moderate seed's Jacobian condition number is about twenty-seven times worse than the old aligned seed's; the simple flip is worse still. The full beta residual also increases. Therefore the condition for the additional bounded solve was not met, and no solve was launched from either \(M=30\) point. This is an initial conditioning result, not a proof that no useful root lies near that seed. It demonstrates that improving the physical normal gap and improving the RG search are distinct requirements.

The moderate-seed diagnostics can be reproduced without a search by

```sh
uv run research/cft-weak-charge-superadditivity/work/critical_flip_moderate.py
```

The analytic reduction, generated-channel calculation, two bounded directed continuations, and moderate-seed conditioning comparison are complete. No simultaneous isolated RG zero was found in the searches that were performed. Whether a zero exists inside a positive matching neighborhood remains unresolved; these finite calculations supply no structural obstruction. A successful zero must pass the full matrix equations and then undergo its own gap, normal-mode, and inverse-charge matching calculation; the planar seed's positive coefficient cannot be transported to it without that calculation. The finite-integer-\(N\) CFT completion and the exact projected spectrum remain further requirements.
