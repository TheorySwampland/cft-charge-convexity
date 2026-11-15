# Marginal flow at the charged-flip product corner

The four zero eigenvalues at the charged-flip product corner do not give a conformal manifold. Their first nonzero reduced beta function is cubic and has a strictly positive radial Lyapunov polynomial. All four center directions are marginally irrelevant toward the infrared. The corner is therefore locally isolated as a zero of the leading-\(1/N\) beta function, despite its singular linearization; no nearby interacting branch emanates from it at this order.

The corner and its exact twenty-three-dimensional linearization are documented in [critical flip corner](critical-flip-corner.md). This note gives the nonlinear reduction, including the response of the nonzero-eigenvalue coordinates. The exact trace certificate is [critical_flip_center.py](critical_flip_center.py), with [its saved result](critical-flip-center.json). It constructs the cubic matrix expression from integer raw traces and exact square-root normalizations, and checks all four center coefficients, three fast coefficients, and the positive quartic identity symbolically. The initial numerical polynomial exploration is preserved in `tmp/center_cubic_explore.py` and is not the exact certificate.

## Invariant seven-coordinate sector

Use zero-based indices in the complete twenty-three-coordinate chart. The exact product corner is

\[
x_8=x_{21}=-\sqrt{48},\qquad x_i=0\quad(i\ne8,21).
\]

Species three is an independent finite-quartic sector, while the critical charged field couples only to the square of species one. Species two is free at the corner. The seven coordinates

\[
(x_0,x_1,x_3,x_4,x_9,x_{15},x_{16})
\]

form an exact invariant subsystem describing species one and two with that critical field. The spectator species-three couplings stay at their displayed fixed point. This closure follows from the Jordan-closed decomposition \(\operatorname{Sym}_4\oplus\operatorname{Sym}_2\), applied in each parity block. It is not an assumption based on small numerically observed couplings.

Define center coordinates and fast coordinates by

\[
a=x_3,\quad b=x_4,\quad c=x_{16},\quad
d=\frac{x_9-x_{15}}2,
\qquad p=x_0,\quad q=x_1,\quad e=\frac{x_9+x_{15}}2.
\]

The linear flow is zero on \((a,b,c,d)\) and is \(8(p,q,e)\) on the three fast coordinates, in hatted units \(\widehat\beta=\pi^2N\beta\). The other sixteen directions of the full chart also have nonzero linear eigenvalues. The exact characteristic polynomial is given in the corner note.

## Cubic matrix expansion

Within the seven-coordinate subsystem the finite matrix \(G\) vanishes at the corner; the spectator matrix is decoupled. The critical projector \(P\) is fixed, because the species-one square is the unique charged bilinear of its charge in this subsystem. The beta function is odd under \(G\mapsto-G\), so there is no quadratic term.

Expanding the resummed kernels gives

\[
A=2G-\frac18G^3+O(G^5),\qquad
B=8P+\frac12G^2+O(G^4).
\]

Put \(Q=I-P\) and

\[
M_2=\frac12\mathcal R(G^2,I)+\frac12\mathcal R(G,G)-\mathcal R(P,G^2).
\]

The cubic finite beta is

\[
\boxed{\widehat\beta_G^{(3)}
=Q\left[\{M_2,G\}+\mathcal R(G,G^2)
-\mathcal R(G^3,P)-G\mathcal R(G,P)G\right]Q.}
\]

This formula expands the dressed critical expression itself; it is not the weak finite-quartic beta with the critical channel omitted.

## Fast-coordinate response

On the linear center subspace \(p=q=e=0\), the cubic fast forcing is

\[
\widehat\beta_p^{(3)}=ad^2,\qquad
\widehat\beta_q^{(3)}=bd^2,\qquad
\widehat\beta_e^{(3)}=\frac14d^2(3a+3b-2c).
\]

For a local center manifold \((p,q,e)=h(a,b,c,d)\), its derivative times the center beta starts at fifth order. Hence the cubic invariance equation is \(8h_3+\widehat\beta_{\rm fast}^{(3)}=0\), giving

\[
\boxed{
p=-\frac18ad^2+O(\|u\|^5),\quad
q=-\frac18bd^2+O(\|u\|^5),\quad
e=-\frac1{32}d^2(3a+3b-2c)+O(\|u\|^5),}
\]

where \(u=(a,b,c,d)\). Thus setting the fast coordinates to zero is not an invariant truncation beyond linear order. Their backreaction is included by this graph, but changes the center beta only at fifth order. The same cubic graph follows from eliminating the fast stationary equations for a local fixed-point analysis.

## Reduced beta function

The first nonzero center flow is

\[
\begin{aligned}
\widehat\beta_a&=\frac14\left(2a^3+3a^2b+4ab^2+8ac^2+8ad^2+4bd^2\right)+O(\|u\|^5),\\
\widehat\beta_b&=\frac14\left(a^3+4a^2b+4ad^2+12b^3+16bc^2+8bd^2+8c^3\right)+O(\|u\|^5),\\
\widehat\beta_c&=c\left(a^2+2b^2+3bc+c^2\right)+O(\|u\|^5),\\
\widehat\beta_d&=\frac12d\left(a^2+ab+b^2+3d^2\right)+O(\|u\|^5).
\end{aligned}
\]

For example, the free-species density direction \(b\) alone has \(\widehat\beta_b=3b^3+O(b^5)\), consistent with the exact one-channel formula. Small coordinates of order \(10^{-3}\) can consequently have beta residuals of order \(10^{-9}\), explaining why a tolerance-based root corrector stopped slightly away from the exact product corner.

## Positive radial polynomial

Let

\[
V=a^2+b^2+2c^2+4d^2.
\]

For the cubic terms above,

\[
\begin{aligned}
\mathcal P_4
&=a\widehat\beta_a^{(3)}+b\widehat\beta_b^{(3)}
+2c\widehat\beta_c^{(3)}+4d\widehat\beta_d^{(3)}\\
&=\frac12a^2(a+b)^2+\frac32a^2b^2+4a^2c^2
+4d^2(a^2+ab+b^2)\\
&\hspace{1em}+3b^4+2c^2(2b+c)^2+6d^4.
\end{aligned}
\]

Every term is nonnegative for real couplings, since \(a^2+ab+b^2=(a+b/2)^2+3b^2/4\). Simultaneous vanishing forces \(d=b=c=a=0\). By compactness on \(V=1\), there is a constant \(c_0>0\) such that \(\mathcal P_4\ge c_0V^2\). Higher terms give

\[
\mu\frac{dV}{d\mu}=\frac1{\pi^2N}\left[2\mathcal P_4+O(V^3)\right]>0
\]

in a sufficiently small punctured neighborhood. Thus \(V\) decreases toward the infrared. The four modes are marginally irrelevant, with logarithmic rather than linear decay.

The same strict inequality excludes every nonzero sufficiently small solution of the reduced fixed-point equations. The nineteen noncenter equations can be eliminated locally by the implicit-function theorem because their linearization is invertible. Exact invariance of the seven-coordinate subsystem means the remaining sixteen transverse coordinates stay at zero on this local stationary graph. Therefore the exclusion applies to the full twenty-three-dimensional fixed-point problem near the corner, not merely to a chosen four-dimensional slice.

## Physical consequence and scope

The corner is a locally isolated but degenerate product fixed point of the derived leading-\(1/N\) flow. Its massless spectator sectors prevent transfer of the repaired seed's gapped twelve-heavy-field determinant and positive inverse-charge coefficient. The numerical near-corner endpoint is not evidence for a nearby interacting conformal manifold.

This nonlinear classification concerns the resummed leading-\(1/N\) equations. Higher orders can modify the marginal coefficients or linearize directions at order \(N^{-2}\), and a finite-integer-\(N\) construction still requires separate control. The present result removes the proposed nearby interacting branch at the order actually computed; it does not classify distant zeros or nonperturbative fixed points.

## Reproduction

Run

```sh
uv run research/cft-weak-charge-superadditivity/work/critical_flip_center.py
```

The symbolic calculation has completed successfully. It does not repeat any beta-zero or gap search.
