# Leading color contraction for quartic running

Status: analytic derivation of the weak-coupling cubic beta function at leading \(1/N\), 2026-11-15; pending external review. It applies to local quartic vector superpotentials. It does not replace the resummed calculation with a critical charged Hubbard propagator.

The [quartic-channel note](quartic-channel.md) supplies the symmetry-complete ten-coupling subspace. The derivation here works in the complete bilinear matrix space before imposing those symmetries, and explains which additional charged channels can appear at the leading weak order. The general two-loop real-quartic formula is [Popov, arXiv:1907.02440, equation (4.3)](https://arxiv.org/html/1907.02440#S4), in the normalization also used in [matrix running](matrix-running.md#weak-coupling-tensor-contraction).

## Normalization

Let \(v_i\) be a real vector with a fixed finite number of species components and \(i=1,\ldots,N\). Choose a complete real symmetric matrix basis satisfying

\[
\operatorname{Tr}(T_AT_B)=2\delta_{AB},
\qquad J_A=\frac12\sum_i v_i^TT_Av_i,
\qquad W=\frac1N J^TgJ,
\quad g=g^T.
\]

For the parity-doubled model the basis is the direct sum of the symmetric \(4\times4\) matrices in the two blocks, of dimension twenty. It is block diagonal; matrices mixing a plus flavor index with a minus flavor index are not introduced. The two independent \(O(N)\) groups are therefore respected. The charge-four and off-diagonal charge-two matrices in the channel note must be divided by \(\sqrt2\) to have the displayed norm.

Define symmetric matrices \(F_I\) on the bilinear-index space by

\[
(F_I)_{AB}=\operatorname{Tr}(T_IT_AT_B).
\]

The trace of three real symmetric matrices is fully symmetric in the three factors. Completeness consequently gives

\[
\{T_A,T_B\}=\sum_I(F_I)_{AB}T_I.
\tag{1}
\]

All matrix products involving \(g,F_I\), and all traces in the following boxed formula, are in bilinear-index space. Set

\[
S=\sum_{A,B}(g^2)_{AB}F_AF_B,
\qquad
K_{IJ}=\operatorname{Tr}(gF_IgF_J),
\qquad
C_{IJ}=\operatorname{Tr}(g^2F_IgF_J).
\]

Then the leading weak-coupling result is

\[
\boxed{
\pi^2N\beta_g
=\frac18\{S+K,g\}+\frac14C
+O(g^5)+O(N^{-1}).
}
\tag{2}

The final remainder means order \(N^{-2}\) in \(\beta_g\). Formula (2) requires a complete Jordan-closed bilinear space, or a subspace already known to be closed under (1). Applying it only to the original four mediator matrices would discard generated channels.

## Quartic tensor and color count

Use a composite real-field index \((a,i)\), where \(a\) labels species and \(i\) is the vector index. Define

\[
\mathcal G_{ab;cd}=\sum_{A,B}g_{AB}(T_A)_{ab}(T_B)_{cd}.
\]

For \(W=Y_{IJKL}v_Iv_Jv_Kv_L/4!\), direct differentiation gives

\[
Y_{ai,bj,ck,dl}
=\frac2N\left[
\delta_{ij}\delta_{kl}\mathcal G_{ab;cd}
+\delta_{ik}\delta_{jl}\mathcal G_{ac;bd}
+\delta_{il}\delta_{jk}\mathcal G_{ad;bc}
\right].
\tag{3}
\]

The two-loop formula has the four external-leg anomalous-dimension terms and six permutations of

\[
V_{abcd}=Y_{anom}Y_{bfom}Y_{nfcd},
\qquad
\beta_Y^{\rm vertex}=\frac1{32\pi^2}\sum_{6}V,
\]

where the indices in this expression are composite field indices. Its anomalous dimension is \(\gamma_{ab}=Y_{ajkl}Y_{bjkl}/(192\pi^2)\).

At each vertex label the three pairings of its four vector indices by

\[
0=(12)(34),\qquad1=(13)(24),\qquad2=(14)(23).
\]

For vertices ordered as \((a,n,o,m)\), \((b,f,o,m)\), \((n,f,c,d)\), only five of the \(3^3\) pairing choices have one closed vector-index loop:

| Pairing choice | External pairing | Species contraction |
| --- | --- | --- |
| \((0,0,0)\) | \(ab\mid cd\) | \(\mathcal G_{an;om}\mathcal G_{bf;om}\mathcal G_{nf;cd}\) |
| \((0,0,1)\) | \(ac\mid bd\) | \(\mathcal G_{an;om}\mathcal G_{bf;om}\mathcal G_{nc;fd}\) |
| \((0,0,2)\) | \(ad\mid bc\) | \(\mathcal G_{an;om}\mathcal G_{bf;om}\mathcal G_{nd;fc}\) |
| \((1,1,0)\) | \(ab\mid cd\) | \(\mathcal G_{ao;nm}\mathcal G_{bo;fm}\mathcal G_{nf;cd}\) |
| \((2,2,0)\) | \(ab\mid cd\) | \(\mathcal G_{am;no}\mathcal G_{bm;fo}\mathcal G_{nf;cd}\) |

Each carries the common factor \((2/N)^3N=8/N^2\). The remaining twenty-two choices have no closed vector-index loop and contribute only at the next order to the rescaled quartic beta function. In the two-vertex anomalous dimension, the three equal-pairing choices supply the leading loop.

## Matrix maps from the contraction

Introduce the symmetric species matrix

\[
L=\sum_{A,B}(g^2)_{AB}T_AT_B
\]

and maps on symmetric species matrices,

\[
\begin{aligned}
\mathscr A(X)&=\sum_{A,C}(g^2)_{AC}T_AXT_C,\\
\mathscr B(X)&=\sum_{A,B,C,D}
g_{AB}g_{CD}\operatorname{Tr}(T_BT_DX)T_AT_C,\\
\mathscr R(X)&=\{L,X\}.
\end{aligned}
\]

The corresponding matrices in the normalized bilinear basis are denoted \(\mathsf A,\mathsf B,\mathsf R\), for example \(\mathsf A_{IJ}=\operatorname{Tr}[T_I\mathscr A(T_J)]/2\). They are symmetric.

The leading wave-function contraction is

\[
\gamma=\frac{L}{8\pi^2N}+O(N^{-2}),
\]

and therefore contributes

\[
\pi^2N\beta_g^{\rm leg}=\frac18\{\mathsf R,g\}.
\tag{4}
\]

For the first vertex pairing, contracting the \(o,m\) species indices gives \(\operatorname{Tr}(T_BT_D)=2\delta_{BD}\), leaving

\[
2\sum_{E,F}g_{EF}\mathscr A(T_E)_{ab}(T_F)_{cd}.
\]

Each of the last two pairings similarly leaves \(\sum_{E,F}g_{EF}\mathscr B(T_E)_{ab}(T_F)_{cd}\). The two crossed external pairings contain

\[
2\sum_{A,C,E,F}(g^2)_{AC}g_{EF}
(T_AT_E)_{ac}(T_CT_F)_{bd}
\]

and its exchanged form. After the six external permutations, their four orientations combine into anticommutators \(\{T_A,T_E\}\otimes\{T_C,T_F\}\). Inserting the common factor \(8/N^2\), the vertex coefficient \(1/(32\pi^2)\), and the conversion \(\beta_Y=2\beta_{\mathcal G}/N\), gives

\[
\pi^2N\beta_g^{\rm vertex}
=\frac14\{\mathsf A+\mathsf B,g\}+\frac14C.
\tag{5}
\]

This retains the closed color loop and its species trace, rather than replacing it with an open matrix chain.

## Jordan reduction

Equation (1) gives

\[
\mathsf B=\frac12K.
\]

For the sandwich map use the elementary identity

\[
TXT'+T'XT
=\frac12\left(
\{T,\{T',X\}\}+\{T',\{T,X\}\}-\{\{T,T'\},X\}
\right).
\]

Contracting with the symmetric matrix \((g^2)_{TT'}\) and applying (1) yields

\[
\mathsf A=\frac12S-\frac12\mathsf R.
\]

Equations (4)–(5) now cancel the \(\mathsf R\) terms and give (2). Although intermediate contractions contain ordered products of four species matrices, completeness and the leg contribution reduce the weak cubic result to Jordan structure constants. This simplification is not a proof of an analogous cancellation in the full resummed critical problem.

For the density projectors of rank two, \(F_i=2E_{ii}\). Hence \(S=4D\), \(K=4(g\circ g)\), and \(C=4g\circ g^2\), where \(D_{ii}=(g^2)_{ii}\). Equation (2) reduces to

\[
\pi^2N\beta_g
=\frac12\{D+g\circ g,g\}+g\circ g^2,
\]

the density-sector cubic result. A single normalized rank-one species matrix instead gives \(6g^3\), consistent with \(N\) real rather than \(N\) complex vectors and the corresponding quartic normalization.

## Charged channel consequence

Suppose the local quartic initially has support only on density and charge-two bilinears. Its charge-four and charge-six rows in \(g\) then vanish. Their diagonal beta functions receive no contribution from the anticommutator term of (2); any source is in \(C/4\).

For a charge-four matrix, \(F_W\) can connect two charge-two directions. Thus a leading cubic charge-four source is allowed and can be nonzero. Densities do not participate in this source when the charge-four coupling vanishes: their Jordan product with a supported charge-two matrix still has charge two.

For a charge-six matrix, \(F_U\) restricted to the density-plus-charge-two subspace vanishes by charge addition. Therefore there is **no leading cubic charge-six source** on that initial subspace. Charge-four couplings, once present, can change this conclusion because charge-two and charge-four matrices have a charge-six Jordan component. This is a weak-order statement, not an all-orders invariant-subspace theorem.

An explicit charge-four coefficient follows from the same-block local quartic

\[
W_4=\frac hN\left(|K_+|^2-|K_-|^2\right),
\qquad K=cV+dZ,
\]

using the channel note's \(V=\tfrac12\sum\Chi_i^2\), \(Z=\sum\Psi_i\overline\Chi_i\), and \(W=\sum\Psi_i\Chi_i\). In normalized charge-two coordinates the vector selecting \(K\) is \(u=(c,\sqrt2d)\), with \(|u|^2=c^2+2d^2\). The only nonzero charge-four Jordan matrix elements on its real and imaginary directions have magnitude \(2\sqrt2cd\). Substituting in \(C\) and converting back from normalized \(W\) matrices gives

\[
\boxed{
\pi^2N\beta_{g_4}
=2h^3c^2d^2(c^2+2d^2),
\qquad
\beta_{g_6}=0
\quad\text{at this initial weak cubic order}.
}
\]

Here \(g_4\) multiplies \((|W_+|^2-|W_-|^2)/N\), and \(g_6\) multiplies \((|U_+|^2-|U_-|^2)/N\). This local-quartic result is distinct from treating the nonlocal critical \(\Phi\) exchange as a freely adjustable finite \(|K|^2\) coupling. It supplies a weak-coupling calibration for the enlarged tensor space, while the critical-channel matching and resummation remain separate.
