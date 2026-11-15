# Matrix beta function for the density sector

A bubble-resummed leading-\(1/N\) beta function can be derived for the closed density-only sector of three-dimensional \(\mathcal N=1\) vector models. It gives an explicit generated coupling outside the two-singlet source restriction: the source rank relation is not RG invariant, even when no charged Hubbard channel is present. The result below is a research derivation pending external review. It does not yet include the critical charged \(\Phi\) channel of the noncommuting mass chain.

## Convention and scope

Take a fixed number \(r\) of vector species. Each species contains \(N\) complex, equivalently \(2N\) real, scalar superfields. Let

\[
J_i=\overline q_i\cdot q_i=\frac12\sum_{a=1}^{2N}\varphi_{ia}^2,
\qquad
W=\frac1N J^T GJ,
\qquad G=G^T\in\mathbb R^{r\times r}.
\]

The independent \(O(2N)^r\) rotations make this density sector closed. The computation is at fixed finite \(G\), resummed in \(G\) but only to leading order in \(1/N\). All beta functions below use \(\beta=\mu\,d/d\mu\).

This normalization matters. In a model written instead as \(g(\sum_{a=1}^{n}\varphi_a^2)^2\), the two-loop coefficient is \(24(n+4)g^3/\pi^2\). Taking \(n=2N\) and \(g=G/(4N)\) gives the single-density coefficient \(3G^3/(\pi^2N)\) at leading \(N\). There is no disagreement with the factor \(24\) in a convention using \(N\) real fields and \(W=g(\varphi^2)^2/N\).

## Resummed formula

Define ordinary matrix functions

\[
\mathsf A=32G(G^2+16I)^{-1},\qquad
\mathsf B=8G^2(G^2+16I)^{-1},\qquad
D_{\mathsf B}=\operatorname{diag}(\mathsf B_{11},\ldots,\mathsf B_{rr}).
\]

Let \(\circ\) denote the entrywise product, and set

\[
K=\mathsf A\circ\mathsf B,
\qquad H=\mathsf A\circ\mathsf A-\mathsf B\circ\mathsf B.
\]

The resulting real symmetric beta function is

\[
\boxed{
\pi^2N\beta_G
=D_{\mathsf B}G+GD_{\mathsf B}
+K+\frac18(GH+HG)-\frac1{16}GKG
+O(N^{-1}).
}
\]

The remainder notation means that \(\beta_G\) itself has omitted order-\(N^{-2}\) contributions. Ordinary matrix multiplication and entrywise multiplication are distinct and both essential.

## Dressed topology derivation

The superspace momentum integrals and five topology classes are those of [Aharony–Sharon, arXiv:1905.07146, Section 3.2 and Appendix B](https://arxiv.org/html/1905.07146#S3.SS2). The additional step here is following the species label along each vector index line. No vector propagator changes its species.

Use the formal operator \(z=D^2/|p|\), with \(z^2=-1\). The chain joining species \(i,j\) is the \(ij\) entry of

\[
\mathcal C=\mathsf A+z\mathsf B
=2G\left(I-\frac z4G\right)^{-1}.
\]

The leading four-point function is \(\mathcal C/N\). The logarithmic correction at the next order has overall normalization \(1/(\pi^2N^2)\). Its matrix structures are:

| Topology | Logarithmic structure |
| --- | --- |
| One four-vertex index loop | \(-z\mathcal C D_{\mathsf B}\mathcal C/4\) |
| Two three-vertex index loops | \(-z\mathcal C(\mathcal C\circ\mathcal C)\mathcal C/32\) |
| One three-vertex loop and unequal external chains | \(-[\mathcal C(\mathcal C\circ\mathcal C)+(\mathcal C\circ\mathcal C)\mathcal C]/8\) |
| Two vertices on each external index line | \(-2(\mathsf A\circ\mathsf B)\) |
| Three vertices on one external index line | \(-3[D_{\mathsf B}\mathcal C+\mathcal C D_{\mathsf B}]/2\) |

For the first row, the internal index loop has one species \(k\), producing \(\mathsf B_{kk}\) between chains \(\mathcal C_{ik}\) and \(\mathcal C_{kj}\). In the second row, the two internal loops have species \(k,l\); their two connecting chains both have entry \(\mathcal C_{kl}\), producing an entrywise square. In the third row, exchanging the two external lines produces the two matrix products shown. In the fourth row both chains connect the same external species. In the last row the extra self-chain belongs to one external species; the two orientations give the anticommutator. These species assignments fix the matrix lift of the scalar diagrams.

The vector anomalous dimensions are

\[
\gamma_i=\frac{\mathsf B_{ii}}{4\pi^2N}+O(N^{-2}).
\]

The four external legs contribute \(\tfrac12\{D_{\mathsf B},\mathcal C\}\) in the same normalization. Adding this to the last row leaves \(-\{D_{\mathsf B},\mathcal C\}\). Denote the complete sum, including this leg term, by \(\mathcal L\).

Put \(R=I-zG/4\). Since

\[
d\mathcal C[\delta G]=2R^{-1}\delta G R^{-1},
\]

the Callan–Symanzik equation gives

\[
\pi^2N\beta_G=-\frac12R\mathcal L R.
\]

### Cancellation of the formal operator

The beta function must be a real local coupling, so its \(z\) component must cancel. This cancellation can be shown algebraically, without numerical fitting.

Use \(R\mathcal C=\mathcal C R=2G\). The first topology and the anomalous-dimension-adjusted last topology combine to \(\{D_{\mathsf B},G\}\). The second and third topologies combine to \(\{G,\mathcal C\circ\mathcal C\}/8\). The fourth gives \(RKR\). Finally,

\[
\mathcal C\circ\mathcal C=H+2zK,
\qquad
RKR=K-\frac z4\{G,K\}-\frac1{16}GKG.
\]

The two remaining \(z\) terms cancel, leaving exactly the real boxed formula.

For one species it reduces to

\[
\beta_G=-\frac{16G^3(G^2-48)}{\pi^2N(G^2+16)^2}+O(N^{-2}),
\]

the published single-channel expression. Diagonal matrices factorize into independent single-species flows. A uniform rank-one matrix \(G=(g/r)\mathbf1\mathbf1^T\) reproduces a single density containing \(rN\) complex fields.

## Weak-coupling tensor contraction

At cubic order in the coupling matrix, define

\[
Q=G\circ G,\qquad D=\operatorname{diag}((G^2)_{11},\ldots,(G^2)_{rr}).
\]

The resummed formula expands to

\[
\boxed{
\pi^2N\beta_G
=\frac12\left[GQ+QG+2G\circ G^2+DG+GD\right]
+O(G^5)+O(N^{-1}).
}
\]

This coefficient can also be obtained directly from the general real-quartic two-loop tensor beta function in [Popov, arXiv:1907.02440, equation 4.3](https://arxiv.org/html/1907.02440#S4). For \(W=Y_{abcd}\varphi_a\varphi_b\varphi_c\varphi_d/4!\), the density tensor is

\[
Y_{abcd}=\frac2N\left[
G_{s(a)s(c)}\delta_{ab}\delta_{cd}
+G_{s(a)s(b)}\delta_{ac}\delta_{bd}
+G_{s(a)s(b)}\delta_{ad}\delta_{bc}\right],
\]

where \(s(a)\) labels the species of a real component. The wave-function contraction gives

\[
\gamma_i=\frac{(G^2)_{ii}}{8\pi^2N}
+\frac{G_{ii}^2}{8\pi^2N^2}.
\]

For external real components \(a\in i,b\in j\), extracting \(\beta_{G_{ij}}=N\beta_{Y_{aabb}}/2\) from the six vertex contractions and these leg terms yields the boxed cubic matrix expression. The script also performs the full tensor contraction at two finite ranks and extracts the leading coefficient; it agrees with the matrix result in the displayed nontrivial example.

## Parity-doubled density subspace

Order the densities as \((P_+,C_+,P_-,C_-)\). The most general density matrix odd under block exchange is

\[
G=\begin{pmatrix}
p&s/2&0&x/2\\
s/2&q&-x/2&0\\
0&-x/2&-p&-s/2\\
x/2&0&-s/2&-q
\end{pmatrix}.
\]

Thus the superpotential contains

\[
\frac1N\left[p(P_+^2-P_-^2)+q(C_+^2-C_-^2)
+s(P_+C_+-P_-C_-)+x(P_+C_--P_-C_+)\right].
\]

Writing \(\widehat\beta=\pi^2N\beta\), its leading weak-coupling flow is

\[
\begin{aligned}
\widehat\beta_p&=3p^3+\frac p2(s^2+x^2)+\frac{s^3+x^3}{8},\\
\widehat\beta_q&=3q^3+\frac q2(s^2+x^2)+\frac{s^3-x^3}{8},\\
\widehat\beta_s&=\frac s4\left[4(p^2+q^2)+3s(p+q)+s^2+x^2\right],\\
\widehat\beta_x&=\frac x4\left[4(p^2+q^2)+3x(p-q)+s^2+x^2\right].
\end{aligned}
\]

The full resummed flow is obtained by substituting this matrix into the real formula above. It preserves the parity form.

## An explicitly generated missing coupling

The two-singlet source in [critical running](critical-running.md) produces the restricted surface

\[
\mathcal R=s^2-x^2-4pq=0.
\]

Consider its one-parameter set

\[
(p,q,s,x)=(-2g,g,g,-3g),\qquad g\ne0.
\]

It is obtained, for example, from mediator coefficients \((e,f,a,b)=(2,1,1,-1)\) with \(1/\tau=g\). The resummed beta function gives

\[
\boxed{
\pi^2N\,\beta_{\mathcal R}
=-\frac{128g^4}{(5g^2+8)^2}+O(N^{-1})<0.
}
\]

Its small-coupling limit is \(-2g^4\), also obtained from the independent quartic-tensor calculation. This proves actual generation of a coupling normal to the restricted source surface in the density sector; it is stronger than observing that an extra term is symmetry-allowed.

For the original common-\(A\) assumption \(e=f\), the surface relations are \(s=p+q\), \(x=p-q\). At weak coupling,

\[
\begin{aligned}
\widehat\beta_s-\widehat\beta_p-\widehat\beta_q
&=-2(p-q)^2(p+q),\\
\widehat\beta_x-\widehat\beta_p+\widehat\beta_q
&=-2(p-q)(p+q)^2.
\end{aligned}
\]

They are generally nonzero. Although the rank condition happens to be tangent to the leading weak flow at \(e=f\), equality of the two \(A\)-density couplings is not generally retained. The exceptional enhanced-symmetry lines do not imply closure at generic mass ratios.

## What remains outside this calculation

The density beta function is a concrete finite-\(N\) RG result, but not the complete RG system of the critical mass chain. Turning on its charged Hubbard channel reduces the independent vector symmetries and adds other invariant bilinear channels. Their noncommuting matrix contractions cannot be recovered by inserting the mass-matrix Gram matrix into the density formula.

The accompanying channel classification is maintained separately in [quartic channel](quartic-channel.md). Ordered contractions that are algebraically nonzero need their own large-\(N\) graph count before being called leading beta contributions. In particular, an open three-vertex contraction with no closed vector index loop can first appear at order \(N^{-2}\) in a beta function rather than order \(N^{-1}\).

The subsequent [noncommuting calculation](noncommuting-running.md) performs that extension using the complete Jordan bilinear algebra and the charged critical limit. Its weak-coupling contraction is independently calibrated by [quartic running](quartic-running.md). The density formula here remains its commuting restriction; its rank-normal result alone is not a no-go theorem for the larger coupled model.

The present result establishes failure of the restricted mediator ansatz as a generally closed density theory. It does not exclude special fixed points after adding the charged channel and all required couplings. Such a fixed point requires a simultaneous zero of the enlarged system.

## Reproduction

Run

```sh
uv run research/cft-weak-charge-superadditivity/work/matrix_running.py
```

The script implements both the five topology expression with the formal operator represented by \(i\), and the explicitly real formula. It also contracts the general real-quartic tensor, checks the single-channel normalization, and derives the rational rank-surface witness symbolically. The resummed formula is exposed as `resummed_beta(G)` returning \(\pi^2N\beta_G\) for use in a bounded fixed-point search.
