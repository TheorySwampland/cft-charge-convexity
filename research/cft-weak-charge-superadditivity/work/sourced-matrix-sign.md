# Algebraic coefficient and weak-mixing sign of the sourced chain

The stationary sourced matrix now has a finite algebraic expression for its complete one-loop inverse-mass coefficient. Three distinguished weak-mixing limits have strictly negative leading coefficients, including the transition where the mass hierarchy changes. This excludes the positive-source corner identified in [matrix-sign.md](matrix-sign.md) as an asymptotic route to a violation. A sign certificate throughout the finite-coupling interior has not been obtained.

## Family and stationary source

Use the parity-doubled critical family of [mass-chain-matching.md](mass-chain-matching.md), restricted to \(b=-1,c=1\):

\[
H_\pm=
\begin{pmatrix}
a\kappa&d\\
d&-\kappa\pm1
\end{pmatrix},
\qquad
H=H_+\oplus H_-,
\qquad
J=
\begin{pmatrix}0&-R_q\\R_q&0\end{pmatrix},
\quad
R_q=\operatorname{diag}(3/2,1/2).
\]

The physical signed masses are \(\Lambda H\). The condition \(0<a<4d^2\) makes each real block indefinite for every real \(\kappa\), so no heavy mass vanishes on a branch with \(d,\kappa>0\).

Let \(T=\operatorname{tr}|H|\), let \(G\) be the angular coefficient defined in the matching note, and retain the critical interaction \(N\tau AY\). The branch and stationary cylinder data are

\[
\tau=\frac{T}{4\pi\kappa},\qquad
\mu^2=\frac{T}{8G},\qquad
F_A=\frac{2G'\mu^2-T'/4}{T/\kappa-T'}.
\]

The shift \(F_A I\) enters both scalar parity blocks. The other auxiliary variables are stationary at zero by the parity exchange. The quantity discussed below is \(B_{\mathrm{double}}\), defined by \(\Omega|_{\Lambda^{-1}}=N B_{\mathrm{double}}/\Lambda\). Its conversion to the first fixed-charge correction multiplies it by a positive factor.

## Finite algebraic coefficient

The continuum integrals can be removed in favor of confluent divided differences. For positive nodes \(x_i\), define

\[
\mathcal K_N^{(r)}(x_1,\ldots,x_N)
=\frac{(-1)^{r+N}}2
[x^{r+1/2}]_{x_1,\ldots,x_N}.
\]

The bracket denotes the ordinary divided difference, with repeated nodes defined by derivatives. Partial fractions give

\[
\mathcal K_N^{(r)}
=\frac1\pi\int_0^\infty
\frac{dq\,q^{2r+2}}{\prod_{\ell=1}^N(q^2+x_\ell)}
\]

for the convergent combinations used below. For example, \(\mathcal K_2^{(0)}(m_i^2,m_j^2)=1/[2(m_i+m_j)]\). Coincident-mass limits are therefore regular.

Diagonalize \(H\), with signed eigenvalues \(h_i\), absolute masses \(m_i=|h_i|\), and nodes \(x_i=m_i^2\). Let \(A=\mu J\) in the same basis. Define

\[
\begin{aligned}
W_{2,ij}&=(A^2)_{ij}(A^2)_{ji},\\
W_{3,ijk}&=A_{ij}A_{jk}(A^2)_{ki},\\
W_{4,ijkl}&=A_{ij}A_{jk}A_{kl}A_{li}.
\end{aligned}
\]

The signed fourth-order continuum coefficient is the finite sum

\[
\begin{aligned}
\mathcal C_4={}&
-\frac12\sum_{ij}W_{2,ij}\mathcal K_2^{(0)}(x_i,x_j)
+\frac43\sum_{ijk}W_{3,ijk}\mathcal K_3^{(1)}(x_i,x_j,x_k)\\
&+\sum_{ijkl}W_{4,ijkl}\bigg[
-\frac56\mathcal K_4^{(2)}
+\left(\frac23h_ih_j-h_ih_k\right)\mathcal K_4^{(1)}
+\frac12h_ih_jh_kh_l\mathcal K_4^{(0)}
\bigg](x_i,x_j,x_k,x_l).
\end{aligned}
\]

This is the spectral expansion of the angular-averaged log-determinant traces in the source-free sign note; it does not assume the source-free mass pattern.

The curvature endpoints give

\[
\mathcal E_2=\sum_{i<j}A_{ij}^2
\left[
-\frac{(m_i-m_j)^2}{48m_im_j(m_i+m_j)}
+\frac{1-\operatorname{sgn}(h_ih_j)}{12(m_i+m_j)}
\right],
\qquad
\mathcal S=\sum_i\frac1{m_i}.
\]

For one parity copy with zero scalar shift,

\[
B_0=\mathcal C_4+\mathcal E_2-\frac{\mathcal S}{128}.
\]

The common source dependence is

\[
B(F)=B_0+F\left[
\frac{\mathcal S}{48}
+\sum_{i<j}
\frac{A_{ij}^2(m_i-m_j)^2}
{4m_im_j(m_i+m_j)}
\right]
-\frac{F^2\mathcal S}{8}.
\]

Thus the complete stationary coefficient is \(B_{\mathrm{double}}=2B(F_A)\), with \(\mu,F_A\) fixed above. This is a closed finite algebraic expression: the four eigenvalues are elementary square roots, all divided differences reduce to rational expressions in their positive square roots and derivatives, and no momentum integral remains. Its present form is not manifestly of one sign.

The evaluator [sourced_matrix_algebraic.py](sourced_matrix_algebraic.py) implements this expression with analytic projector derivatives and 80-digit arithmetic:

    uv run research/cft-weak-charge-superadditivity/work/sourced_matrix_algebraic.py --compare-reference

For the previously matched sample \((a,b,c,d,\kappa)=(1/3,-1,1,1/2,1/2)\), it gives \(B_{\mathrm{double}}=-0.3498437468593519115725696581\ldots\), agreeing with the recorded quadrature normalization within \(1.85\times10^{-17}\). No quadrature or new scan is performed by this evaluator. Its current implementation requires distinct absolute eigenmasses; repeated indices inside an integral kernel are handled by confluent divided differences. The mathematical formula itself extends continuously to coincident nonzero masses.

## An isolated light eigenvalue

The algebraic representation gives a more general boundary sign result. Suppose exactly one absolute eigenmass \(m=|h_l|\) tends to zero, while the other masses stay bounded away from zero. Assume the connection and common source approach finite limits, and define

\[
q_{\mathrm{eff}}^2=-(A^2)_{ll}=\sum_j A_{lj}^2,\qquad
\delta_{\mathrm{eff}}=F-q_{\mathrm{eff}}^2.
\]

Then

\[
\boxed{
B_{\mathrm{single}}
=-\frac{(\delta_{\mathrm{eff}}-1/12)^2/8+1/144}{m}
+O(1)<0.
}
\]

The only singular scalar continuum term is the diagonal contribution with two light resolvents; its integral is \(-\delta_{\mathrm{eff}}^2/(8m)\). The second endpoint adds \(\delta_{\mathrm{eff}}/(48m)\), and the two fourth endpoints add \(-1/(128m)\). All mixed continuum paths are finite in this limit: \(A_{ll}=0\) forces a transition to a massive level, and the explicit signed-mass factors in the fermion terms remove any remaining apparent singularity. Completing the square gives the displayed formula. The parity-doubled result has twice this coefficient.

For example, at fixed \(d>0\), approaching the boundary \(a\uparrow4d^2\), \(\kappa=1/2\), creates precisely one light negative eigenvalue in \(H_+\):

\[
m=\frac{4d^2-a}{2(1+4d^2)}
+O((4d^2-a)^2).
\]

The other three masses remain nonzero. The stationary \(\mu,F_A\) remain finite at that boundary for fixed \(d>0\), so the general formula rules out an adverse singular coefficient there. This is an ordered matching limit with \(\Lambda m\gg1\), not a calculation at the massless endpoint.

## Weak mixing below the mass crossover

Set

\[
d=\varepsilon,\qquad a=\alpha\varepsilon^2,
\qquad 0<\alpha<4,\qquad \varepsilon\to0.
\]

First fix \(0<\kappa<1\). The stationary invariants expand as

\[
\begin{aligned}
T&=2+\frac{4\varepsilon^2}{1-\kappa^2}+O(\varepsilon^4),\\
G&=\frac14+\frac{9\varepsilon^2}{2(1-\kappa^2)}+O(\varepsilon^4),\\
\mu^2&=1-\frac{16\varepsilon^2}{1-\kappa^2}+O(\varepsilon^4),\\
F_A&=\frac{8\varepsilon^2\kappa^2}{(1-\kappa^2)^2}
+O(\varepsilon^4).
\end{aligned}
\]

In particular, the stationary source is positive here. The leading signed light masses are \(\varepsilon^2u\) and \(-\varepsilon^2v\), where

\[
u=\alpha\kappa+\frac1{1+\kappa},\qquad
v=\frac1{1-\kappa}-\alpha\kappa.
\]

Both are positive: \(\alpha\kappa(1-\kappa)<1\) follows from \(0<\alpha<4\). The other masses remain of order one. In the exact mass basis the light-pair rotation tends to \(3/2\), while light–heavy connection entries are \(O(\varepsilon)\).

Substitution into the full opposite-sign pair coefficient yields

\[
\boxed{
B_{\mathrm{double}}
=-\frac{11(u-v)^2+8uv}
{8\varepsilon^2uv(u+v)}+O(1)<0.
}
\]

This use of the light pair is controlled by the full matrix expansion, rather than an arbitrary Schur truncation. Corrections to its masses and diagonal connection are relative \(O(\varepsilon^2)\). Every mixed closed path has at least two \(O(\varepsilon)\) light–heavy transitions; the divided-difference kernels can supply at most the inverse light mass, so these terms are \(O(1)\). The source \(F_A=O(\varepsilon^2)\) also changes \(B\) only at \(O(1)\), through the common-source formula. The order-one heavy modes cannot cancel the displayed negative \(\varepsilon^{-2}\) coefficient.

These estimates are uniform on compact subsets of \(0<\alpha<4\), \(0<\kappa<1\). They do not assume that the positive source is negligible in every parameter regime.

## Weak mixing above the mass crossover

For fixed \(\kappa>1\), the two light masses have the same positive sign:

\[
m_{\mathrm{light},1}=\varepsilon^2u+O(\varepsilon^4),\qquad
m_{\mathrm{light},2}=\varepsilon^2v+O(\varepsilon^4),
\]

\[
u=\alpha\kappa+\frac1{\kappa-1},\qquad
v=\alpha\kappa+\frac1{\kappa+1}.
\]

Writing \(D=\kappa^2-1\), the leading invariants give

\[
T=2\kappa+\varepsilon^2
\left(2\alpha\kappa+\frac{4\kappa}{D}\right)+O(\varepsilon^4),
\qquad G=\frac1{4\kappa}+O(\varepsilon^2),
\]

\[
\frac{T}{\kappa}-T'
=\frac{8\varepsilon^2\kappa^2}{D^2}+O(\varepsilon^4),
\qquad
\mu^2=\kappa^2+O(\varepsilon^2),
\qquad
F_A=-\frac{D^2}{8\kappa^2\varepsilon^2}+O(1).
\]

The source is now large and negative as mixing tends to zero. The common-source quadratic term dominates:

\[
\boxed{
B_{\mathrm{double}}
=-\frac{D^4}{256\kappa^4\varepsilon^6}
\left(\frac1u+\frac1v\right)
+O(\varepsilon^{-4})<0.
}
\]

The critical large-mass limit must be taken first. Since the light physical masses scale as \(\Lambda\varepsilon^2\) while \(|F_A|^{1/2}\sim\varepsilon^{-1}\), scalar stability and derivative control require \(\Lambda\gg\varepsilon^{-3}\). Holding \(\Lambda\) fixed while taking this coupling limit would invalidate the expansion.

The two fixed-\(\kappa\) derivations are reproduced in [sourced_matrix_sign.py](sourced_matrix_sign.py).

## Transition layer

The nonuniform region between the preceding limits is

\[
\kappa=1+s\varepsilon,\qquad s\in\mathbb R\ \text{fixed},
\qquad L=\sqrt{s^2+4}.
\]

The four signed masses consist of two intermediate masses of order \(\varepsilon\), one mass of order one, and one isolated positive mass

\[
m_{\mathrm{ultralight}}
=\left(\alpha+\frac12\right)\varepsilon^2+O(\varepsilon^3).
\]

The intermediate coefficients are \(p=(L-s)/2\) and \(-q=-(L+s)/2\), with \(pq=1\). The critical data are

\[
\begin{aligned}
T&=2+\varepsilon(s+L)+O(\varepsilon^2),\\
G&=\frac14+\varepsilon
\left(\frac{16-s^2}{8L}-\frac s8\right)+O(\varepsilon^2),\\
\mu^2&=1+\varepsilon
\left(s+\frac{s^2-6}{L}\right)+O(\varepsilon^2),
\end{aligned}
\]

\[
F_A=f(s)+O(\varepsilon),\qquad
f(s)=
-\frac{1+s(s^2+14)/L^3}{2(1-s/L)}.
\]

The stationary source can again have either sign. Nevertheless, the entire leading singular coefficient is fixed by the single ultralight real mode.

In its mass basis, \((A^2)_{ll}\to-9/4\). Among the scalar continuum traces, only the diagonal term with two ultralight resolvents,

\[
-\frac12\operatorname{tr}
\left[R(F_A+A^2)R(F_A+A^2)\right],
\]

has a contribution proportional to \(1/m_{\mathrm{ultralight}}\). It gives \(-(f-9/4)^2/(8m_{\mathrm{ultralight}})\). The scalar second endpoint gives \((f-9/4)/(48m_{\mathrm{ultralight}})\), and the combined fourth endpoints give \(-1/(128m_{\mathrm{ultralight}})\). All other scalar terms involve an intermediate-mass resolvent. Fermionic paths also involve at least two mass levels because \(A_{ll}=0\). They are at most \(O(\varepsilon^{-1})\).

Adding both parity copies completes a negative square:

\[
\boxed{
B_{\mathrm{double}}
=-\frac{(f(s)-7/3)^2/4+1/72}
{(\alpha+1/2)\varepsilon^2}
+O(\varepsilon^{-1})<0.
}
\]

This is strict for every fixed real \(s\) and \(\alpha>0\). At \(s=0\), \(f=-1/2\) and the leading coefficient is \(-97/[48(\alpha+1/2)\varepsilon^2]\). The expansion requires \(\Lambda\varepsilon^2\gg1\) before the weak-mixing limit. The projector weights, stationarity identities and negative-square reduction are reproduced by [sourced_matrix_boundary.py](sourced_matrix_boundary.py).

The overlap limits are consistent: \(f(s)\sim2/s^2\) as \(s\to-\infty\), recovering the coefficient \(-11/[8(\alpha+1/2)\varepsilon^2]\) as the lower fixed-\(\kappa\) region approaches the crossover. For \(s\to+\infty\), \(f(s)\sim-s^2/2\), agreeing with the large negative source above the crossover. These comparisons do not by themselves supply uniform error bounds for every possible coupling-dependent path.

## Remaining problem

The weak-mixing hierarchy, including its transition layer, does not yield an adverse stationary coefficient in these controlled limits. The result is conditional on the critical matching assumptions of this sourced family. It neither constructs its finite-\(N\) fixed point nor proves that the corresponding charged cylinder saddle is the complete projected minimum.

The finite algebraic formula supplies a route to an exact global certificate, but its sign in the finite-coupling interior remains unresolved. The source shape equation and the linear-mass identity \([J,[J,H]]=-H+YT_Y\) have not yet been converted into a manifestly negative general expression. The previously established source-free chain theorem is unchanged and was not rechecked in this continuation.
