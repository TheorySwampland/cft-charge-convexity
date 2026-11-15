# Quartic channel of the critical vector model

Status: complete enumeration of symmetry-allowed local quartic vector superpotentials and exact flavor-matrix contractions, 2026-11-15. The generic model has ten real quartic couplings at this order. This is a symmetry-complete space preserved by symmetry-preserving renormalization; it is not a claim that all ten beta functions are nonzero at leading \(1/N\). The charged critical-channel loop calculation remains separate.

The calculation is reproduced by [quartic_channel.py](quartic_channel.py):

    uv run research/cft-weak-charge-superadditivity/work/quartic_channel.py

The script performs exact projection onto the invariant space, checks its dimension and the basis below, constructs the bilinear matrices, and verifies the displayed contraction and independence example. It does not integrate a loop.

## Actual symmetry

For generic nonzero real \(c,d\), the [critical action](critical-mass-matrix.md) has independent flavor groups

\[
O(N)_+\times O(N)_-.
\]

Within each block, \(\Psi_{\sigma,i}\) and \(\Chi_{\sigma,i}\) transform by the same real orthogonal matrix. The contraction \(\sum_i\Chi_{\sigma,i}^2\) restricts the group to real \(O(N)\); \(\sum_i\Psi_{\sigma,i}\overline\Chi_{\sigma,i}\) ties the two species within that block. There is no contraction of a plus flavor index with a minus flavor index in the action, so identifying the two groups would impose a smaller symmetry than the action actually has. The independent block sign reversals are already their central \(-I_N\) transformations.

The internal circle assigns charges

\[
q_\Psi=3,\qquad q_\Chi=1,\qquad q_\Phi=2.
\]

The generic real action also has an exact unitary charge-conjugation symmetry \(\mathsf C\), conjugating all three complex species and leaving \(A,Y\) fixed. The specified time reversal \(\mathsf T\) exchanges the conjugate vector blocks, with \(A\) odd and \(Y\) even. A real superpotential is \(\mathsf T\)-odd.

On a pure vector polynomial, therefore, imposing \(\mathsf C\)-evenness and \(\mathsf T\)-oddness is equivalent to imposing \(\mathsf C\)-evenness and oddness under plain block exchange \(\mathsf E:+\leftrightarrow-\). All transformations here are stated as their action on the real field components; complex notation does not supply an additional independent sign on the real superpotential.

The basis below uses this maximal generic symmetry of the real action. If charge conjugation is deliberately discarded, two additional imaginary couplings are allowed. An enhanced symmetry at special couplings can reduce the space further.

## Bilinear basis

For each block \(\sigma\in\{+,-\}\), define

\[
\begin{aligned}
P_\sigma&=\frac12\sum_i|\Psi_{\sigma,i}|^2,
&C_\sigma&=\frac12\sum_i|\Chi_{\sigma,i}|^2,\\
U_\sigma&=\frac12\sum_i\Psi_{\sigma,i}^2,
&V_\sigma&=\frac12\sum_i\Chi_{\sigma,i}^2,\\
W_\sigma&=\sum_i\Psi_{\sigma,i}\Chi_{\sigma,i},
&Z_\sigma&=\sum_i\Psi_{\sigma,i}\overline\Chi_{\sigma,i}.
\end{aligned}
\]

The two real bilinears \(P,C\) have charge zero; \(U,V,W,Z\) have charges \(6,2,4,2\), respectively. Their real and imaginary components form the ten-dimensional space of symmetric matrices acting on

\[
v_i=(s_i,t_i,x_i,y_i)^T,\qquad
\Psi_i=s_i+it_i,\quad\Chi_i=x_i+iy_i.
\]

Use \(J_T=\frac12\sum_i v_i^TTv_i\), and denote by \(S_{ij}=E_{ij}+E_{ji}\) a symmetric off-diagonal matrix, with indices \(1,2,3,4\). The matrices are

| Bilinear | Matrix |
| --- | --- |
| \(P\) | \(\operatorname{diag}(1,1,0,0)\) |
| \(C\) | \(\operatorname{diag}(0,0,1,1)\) |
| \(\operatorname{Re}U\) | \(\operatorname{diag}(1,-1,0,0)\) |
| \(\operatorname{Im}U\) | \(S_{12}\) |
| \(\operatorname{Re}V\) | \(\operatorname{diag}(0,0,1,-1)\) |
| \(\operatorname{Im}V\) | \(S_{34}\) |
| \(\operatorname{Re}W\) | \(S_{13}-S_{24}\) |
| \(\operatorname{Im}W\) | \(S_{14}+S_{23}\) |
| \(\operatorname{Re}Z\) | \(S_{13}+S_{24}\) |
| \(\operatorname{Im}Z\) | \(S_{23}-S_{14}\) |

They are orthogonal under \(\operatorname{Tr}(T_IT_J)\). Their squared norms in the table's order are

\[
(2,2,2,2,2,2,4,4,4,4).
\]

For canonical real-vector propagators, the bilinear Wick bubble has flavor factor \(N\operatorname{Tr}(T_IT_J)/2\). This fixes the normalization before comparing with beta functions written for canonically normalized complex fields.

## Complete quartic space

For \(N\ge2\), every quartic \(O(N)_+\times O(N)_-\) invariant is a linear combination of products of the preceding bilinears. At degree four, orthogonal flavor indices can only be paired with Kronecker deltas. Independent flavor groups require each block's indices to be contracted within that block. Their three possible pairings are independent already for \(N=2\); Gram-rank relations do not occur at this degree. Thus no additional invariant obtained by a different flavor contraction is missing.

There are 34 neutral bilinear-product monomials before charge conjugation and time reversal. Projection onto the \(\mathsf C\)-even, \(\mathsf E\)-odd space has dimension ten. An explicit real basis consists of the eight same-block differences

\[
\begin{gathered}
P_+^2-P_-^2,\qquad C_+^2-C_-^2,\qquad
P_+C_+-P_-C_-,\\
|U_+|^2-|U_-|^2,\qquad
|V_+|^2-|V_-|^2,\qquad
|W_+|^2-|W_-|^2,\qquad
|Z_+|^2-|Z_-|^2,\\
\operatorname{Re}(\overline V_+Z_+-\overline V_-Z_-),
\end{gathered}
\]

and the two cross-block structures

\[
P_+C_--C_+P_-,
\qquad
\operatorname{Re}(\overline V_+Z_--\overline Z_+V_-).
\]

In particular, cross-block \(\operatorname{Re}(\overline U_+U_-)\) and \(\operatorname{Re}(\overline W_+W_-)\) are even under block exchange and are forbidden. A contraction such as \(\Psi_+\cdot\Psi_-\) is not an invariant of the independent flavor groups.

If only \(\mathsf T\) is imposed and the additional exact \(\mathsf C\) symmetry is omitted, the dimension becomes twelve. One may add

\[
\operatorname{Im}(\overline V_+Z_++\overline V_-Z_-),
\qquad
\operatorname{Im}(\overline V_+Z_--\overline Z_+V_-).
\]

At \(N=1\), there are additional identities, such as \(|U|^2=P^2\), \(|V|^2=C^2\), and \(|W|^2=|Z|^2=4PC\). The ten-dimensional statement is intended for \(N\ge2\), including the large-\(N\) continuation.

### Coupling matrix

Let \(u_\sigma=(P_\sigma,C_\sigma)^T\) and \(z_\sigma=(V_\sigma,Z_\sigma)^T\). The general local quartic can be written as

\[
\begin{aligned}
W_4=\frac1N\big[&
u_+^TG_0u_+-u_-^TG_0u_-+2u_+^TA_0u_-\\
&+z_+^\dagger G_2z_+-z_-^\dagger G_2z_-
+2\operatorname{Re}(z_+^\dagger A_2z_-)\\
&+g_4(|W_+|^2-|W_-|^2)
+g_6(|U_+|^2-|U_-|^2)\big],
\end{aligned}
\]

where \(G_0,G_2\) are real symmetric \(2\times2\) matrices, \(A_0,A_2\) are real antisymmetric \(2\times2\) matrices, and \(g_4,g_6\) are real. The count is \(4+4+1+1=10\). This is a finite symmetry-complete target for the local quartic part of the RG problem.

## Original mediator restriction

Write the two neutral currents coupled to \(A,Y\) as

\[
J_0=v^T(u_++u_-),\quad J_Y=w^T(u_+-u_-),
\qquad v=(e,f)^T,\quad w=(a,b)^T.
\]

Eliminating \(N\tau AY+A J_0+YJ_Y\) gives

\[
G_0=-\frac{vw^T+wv^T}{2\tau},
\qquad
A_0=\frac{vw^T-wv^T}{2\tau},
\]

with all other finite local quartics initially zero. In coefficient notation

\[
g_P=(G_0)_{11},\quad g_C=(G_0)_{22},\quad
g_s=2(G_0)_{12},\quad g_x=2(A_0)_{12},
\]

the restriction is

\[
g_s^2-g_x^2=4g_Pg_C.
\]

The common \(AI_4\) case imposes the additional \(e=f\) specialization. Neither is a relation required by the full invariant basis.

The charged singlet remains coupled to

\[
\operatorname{Re}\left[
\overline\Phi\,\big(c(V_+-V_-)+d(Z_+-Z_-)\big)
\right].
\]

It selects one vector \((c,d)\) in the two-dimensional charge-two bilinear space. It must be retained as a critical Hubbard field. A finite \(|\Phi|^2\) superpotential term is forbidden by the time-reversal assignment, so simply integrating it out as though it had a freely adjustable quadratic superpotential would change the model. The ten local quartic coefficients and the critical charged interaction are distinct parts of the coupled RG problem.

The symmetry does close the possible marginal \(\Phi\)-vector Yukawa structures: only the two displayed real couplings are allowed. Their relative running, vector wave-function renormalization, and the generated local quartics must still be included.

## Exact matrix contraction into a missing channel

Let

\[
T=T_R+iT_I
=c(T_{\operatorname{Re}V}+iT_{\operatorname{Im}V})
+d(T_{\operatorname{Re}Z}+iT_{\operatorname{Im}Z}),
\qquad D=aT_P+bT_C.
\]

Thus \(J_T=cV+dZ\). Matrix multiplication gives

\[
T^2=2cd\,T_W,\qquad
T^3=4cd^2\,T_U,\qquad
TDT=2bcd\,T_W,
\]

where \(T_W=T_{\operatorname{Re}W}+iT_{\operatorname{Im}W}\), and likewise for \(T_U\). Also

\[
\{D,T\}
=2bc\,T_V+(a+b)d\,T_Z.
\]

For generic \(a\ne b\) and \(cd\ne0\), the last equation and \(T=cT_V+dT_Z\) separate the two charge-two matrix directions. Powers of the same original matrix reach the charge-four and charge-six bilinears. Thus the original four real mass matrices do not form a closed matrix algebra.

There is an explicit quartic contraction with the correct parity. On the doubled block space set

\[
\widehat T=\operatorname{diag}(T,-T),\qquad
\widehat D=\operatorname{diag}(D,-D),\qquad
\widehat I=\operatorname{diag}(I_4,I_4).
\]

Then

\[
\boxed{
\operatorname{Re}\left[
J_{\widehat T\widehat D\widehat T}
J_{\overline{\widehat T}\widehat I\overline{\widehat T}}
\right]
=4bc^2d^2\left(|W_+|^2-|W_-|^2\right).
}
\]

It is a crossed-chain flavor contraction built from one neutral density matrix pair and two charged matrix pairs. The coefficient is nonzero at the repaired critical sample. This is an algebraic witness, not a completed beta-function coefficient. If interpreted as three local quartic vertices with two open flavor chains of length three and no closed vector-index loop, its \(N\) counting gives a correction to a rescaled quartic coupling at order \(1/N^2\), rather than \(1/N\). The actual critical nonlocal propagators and the complete set of diagrams must determine whether this channel appears earlier or cancels.

The invariant itself is independent of every density and charge-two quartic. For \(N=2\), set the minus block to zero and

\[
\Chi_+=(2,i),\qquad
\Psi_+=(3,14i)\ \text{or}\ (13,-6i).
\]

Both choices give

\[
(P_+,C_+,V_+,Z_+)=\left(\frac{205}{2},\frac52,\frac32,20\right),
\]

but \(|W_+|^2\) is \(64\) in the first case and \(1024\) in the second. This verifies independence without identifying a Schur mass or a trace contraction with a physical counterterm.

## Dynamic closure already fails in a density subfamily

The separate [matrix-running calculation](matrix-running.md) supplies an actual weak-quartic beta-function test, as opposed to the preceding matrix-algebra witness. In its density normalization \(W=J^TGJ/N\), the rank surface can have a nonzero leading-\(1/N\) beta derivative. At

\[
(g_P,g_C,g_s,g_x)=(-2g,g,g,-3g),
\]

one has \(g_s^2-g_x^2-4g_Pg_C=0\), but the calculated derivative is

\[
\pi^2N\,\beta_{\,g_s^2-g_x^2-4g_Pg_C}=-2g^4.
\]

The same calculation finds that the common-\(A\) specialization is not generally preserved. These statements establish a concrete failure of the mediator restriction in the specified density calculation. They do not evaluate the beta functions of the fully interacting critical charged model; extra charged diagrams must be included there.

## Consequence

The resulting tensor space contains four density couplings, four charge-two bilinear couplings, one charge-four coupling, and one charge-six coupling, together with the critical \(\Phi\) interaction. Symmetry-preserving renormalization cannot leave this local quartic space, but a smaller leading-\(1/N\) invariant subspace is a dynamical question. The subsequent [quartic-running calculation](quartic-running.md) supplies the exact cubic map and color count, while [noncommuting running](noncommuting-running.md) supplies the resummed finite and critical beta functions. These actual loop calculations supersede an inference based only on the open-chain algebra witness above.
