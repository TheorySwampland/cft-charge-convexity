# Full massive determinant and critical matching for the polynomial chain

Including all massive fields and the induced critical helix removes the positive-sign evidence from the simpler polynomial mass-chain construction. The complete determinant is negative at the one-loop fixed-point ratio and at the other sampled ratios. Independently of that numerical sign, its exact induced cone angle makes the charge-two modulus branch more expensive than a competing charge-three branch at leading large \(N\). A repaired model with a nonzero critical auxiliary source also gives a negative coefficient at the explicitly matched sample below. These are conditional large-\(N\) critical calculations, not a construction of a finite-\(N\) CFT or a universal no-go theorem.

The calculation is implemented in [mass_chain_matching.py](mass_chain_matching.py). It retains the full signed mass matrix, angular connection, scalar auxiliary shifts, and curvature endpoint terms:

    uv run research/cft-weak-charge-superadditivity/work/mass_chain_matching.py --check --critical-scan

## From the Schur reduction to the complete matrix

For the original [polynomial mass chain](polynomial-mass-chain.md), use the real-field order \((s,x,t,y)\) and

\[
H=
\begin{pmatrix}H_+&0\\0&H_-\end{pmatrix},
\qquad
H_\pm=
\begin{pmatrix}a\kappa&d\\d&b\kappa\pm c\end{pmatrix}.
\]

The physical signed masses are \(\Lambda H\). The rotating-frame connection is \(\mu J\), with

\[
J=\begin{pmatrix}0&-R_q\\R_q&0\end{pmatrix},
\qquad
R_q=\operatorname{diag}\left(\frac32,\frac12\right).
\]

Neither \(H\) nor \(J\) can be replaced by the Schur masses alone in the determinant. Diagonalizing \(H\) also rotates the connection, generating transitions between the nominally heavy and light massive sectors.

The symmetry-allowed interactions \(A|\Psi|^2\) and \(A|\Chi|^2\) supply the additional scalar shift

\[
\mathcal F=F_A\operatorname{diag}(e,f,e,f).
\]

Other auxiliary directions can be included as an arbitrary real symmetric shift matrix. The scalar spectrum uses \(p=\ell+1/2\), so canonical conformal curvature coupling has already been included; \(\mathcal F\) denotes the remaining shift.

As a fixed-background illustration, take \(\kappa=0.3\), \(b\kappa=1\), \(c=2\), \(d=0.1\), tune \(a=d^2b/(b^2\kappa^2-c^2)\), and set \(e=f=0\). The bare light-cone helix has \(\mu=\sqrt{1+\kappa^2}/2\). The complete signed masses are approximately

\[
-1.00993442,\quad-0.00665928,\quad
0.00660109,\quad3.00332595
\]

in units of \(\Lambda\). The full inverse-mass coefficient is \(B=0.60735595845\), whereas the Schur-only expression gives \(0.62128417969\). Thus retaining the \(\Chi\) modes does not by itself eliminate the positive fixed-background effect.

However, this point has a nonzero leading radial coefficient \(C_1=0.35910704815\). It does not obey the source-free critical mass stationarity condition. Moreover, in the canonical cubic microscopic theory \(\Lambda\) is proportional to the elementary field radius rather than the squared conformal compensator. The calculation is therefore not a positive \(1/Q\) coefficient for a critically matched CFT.

## Matrix expansion method

Diagonalize \(H\), with signed eigenvalues \(h_i\), and rotate \(J,\mathcal F\) by the same orthogonal transformation. Set \(E_i(k)=\sqrt{k^2+h_i^2}\). The expansion parameter is \(\varepsilon=\Lambda^{-1}\).

For bosons define the first-order dynamical matrix

\[
D_B(\varepsilon)=
\begin{pmatrix}
-\varepsilon\mu J&I\\
-(k^2+H^2+\varepsilon^2\mathcal F)&-\varepsilon\mu J
\end{pmatrix},
\qquad K_B=-D_B^2.
\]

For fermions use

\[
H_F(\varepsilon)=k\sigma_3\otimes I+\sigma_1\otimes H
-i\varepsilon I\otimes(\mu J),
\qquad K_F=H_F^2.
\]

The sign of the last term is immaterial for the even coefficients used here. At \(\varepsilon=0\), both squared matrices have \(E_i^2\) repeated twice. Write

\[
\sqrt{K(\varepsilon)}=\sum_{n\geq0}\varepsilon^nS_n,\qquad
S_0=\operatorname{diag}(E_i,E_i).
\]

The Sylvester recursion through fourth order is

\[
(S_n)_{ij}
=\frac{(K_n)_{ij}
-\sum_{r=1}^{n-1}(S_rS_{n-r})_{ij}}
{(S_0)_{ii}+(S_0)_{jj}},
\qquad s_n=\frac12\operatorname{tr}S_n.
\]

This expands the full sum of positive frequencies, without selecting individual eigenvalue branches numerically. The inverse-mass coefficients are

\[
\begin{aligned}
B_B&=\int_0^\infty dk\,k\,s_{4B}(k)
+\frac{s_{2B}(0)}{24}
-\frac7{1920}\sum_i\frac1{|h_i|},\\
B_F&=-\int_0^\infty dk\,k\,s_{4F}(k)
+\frac{s_{2F}(0)}{12}
-\frac1{240}\sum_i\frac1{|h_i|}.
\end{aligned}
\]

The integrals are split at each absolute mass scale. Three nontrivial two-field cases reproduce the closed formulas in [massive-sector-matching.md](massive-sector-matching.md) with maximum observed absolute error \(1.91\times10^{-17}\). These comparisons check the matrix implementation and normalization; they do not establish the physical completion.

## Simpler critical polynomial model

Consider the proposed large-\(N\) critical interaction

\[
W=\sum_{i=1}^N
\left[\frac c2\operatorname{Re}(\overline\Phi\,\Chi_i^2)
+d\operatorname{Re}(\overline\Phi\,\Psi_i\overline\Chi_i)\right],
\]

with charges \(q_\Phi=2\), \(q_\Psi=3\), \(q_\Chi=1\). On the branch \(\Phi=\Lambda e^{i\theta}\), \(\Psi_i=\Chi_i=0\), the two blocks are

\[
H_+=\begin{pmatrix}0&d\\d&c\end{pmatrix},
\qquad
H_-=\begin{pmatrix}0&d\\d&-c\end{pmatrix}.
\]

The signed masses are \(\pm a,\pm b\), where

\[
s=\sqrt{c^2+4d^2},\qquad
a=\frac{s+c}{2},\qquad b=\frac{s-c}{2}.
\]

Here \(c,d>0\); the gap closes at \(d=0\), so that endpoint cannot be substituted into the four-heavy-field inverse-mass expansion. At the proposed critical large-\(N\) saddle, \(\Phi\) has leading dimension one and its bare kinetic term is irrelevant. Its radial and angular kinetic terms are induced by the same determinant being matched.

### Leading determinant and cone angle

For any signed mass matrix in this setting, the coefficient of \(\Lambda\) is

\[
C_1=
\frac18\sum_i|h_i|
-\frac{\mu^2}{2}
\sum_{i<j}
\frac{(h_i-h_j)^2J_{ij}^2}{|h_i|+|h_j|}
-\frac12\sum_i|h_i|\mathcal F_{ii}.
\]

The source term is the dimensionally regularized scalar tadpole. Its role must be retained when deciding whether a scale variation is source-free.

For the simpler paired chain, the relevant auxiliary shifts are

\[
\mathcal F=F_RH+F_I[J,H].
\]

Their linear contribution to \(C_1\) vanishes. The leading grand potential per copy is therefore

\[
\Omega=\Lambda(C_0-G_\theta\mu^2)+O(\Lambda^{-1}),
\qquad C_0=\frac s4.
\]

To compute \(G_\theta\), diagonalize \(H_+\) and use \(H_-=-S_0H_+S_0\), \(S_0=\operatorname{diag}(1,-1)\). In the resulting mass basis the connection between the two signed blocks has diagonal magnitudes \(1/2-c/s\), \(1/2+c/s\), and off-diagonal magnitude \(2d/s\). The spectral sum then gives

\[
G_\theta
=a\left(\frac12-\frac cs\right)^2
+b\left(\frac12+\frac cs\right)^2
+\frac{c^2}{s}\frac{4d^2}{s^2}
=s\left[\frac14+z(1-z)\right],
\qquad z=\frac{c^2}{s^2}.
\]

The critical scale variation imposes \(C_0-G_\theta\mu^2=0\), rather than keeping the bare elementary-field helix. Thus

\[
\boxed{\mu_*^2=\frac1{1+4z(1-z)},\qquad
c_{\mathrm{cone}}=\frac14+z(1-z)\in\left[\frac14,\frac12\right].}
\]

The cone metric is \(d\rho^2+c_{\mathrm{cone}}\rho^2d\theta^2\). This relation follows from the induced radial kinetic term and curvature coupling, not an independently chosen cone angle.

### Auxiliary stationarity

The full inverse-mass coefficient is quadratic in \(\mathcal F\). Its universal quadratic part is

\[
B\big|_{\mathcal F^2}
=-\frac14\sum_{i,j}
\frac{\mathcal F_{ij}^2}{|h_i|+|h_j|}.
\]

The paired-chain symmetries eliminate the linear terms. Explicitly, \(U=\operatorname{diag}(I_2,-I_2)\) leaves \(H\) unchanged and reverses \(J\), while

\[
T=\begin{pmatrix}0&S_0\\S_0&0\end{pmatrix}
\]

reverses both \(H\) and \(J\). Together with invariance of the scalar frequency sum under reversal of the rotation, these transformations make the determinant separately even in \(F_R\) and \(F_I\). The mixed quadratic term vanishes because \(H\) is diagonal and \([J,H]\) has zero diagonal in its eigenbasis. Consequently

\[
\boxed{B(F_R,F_I)=B(0,0)-C_0F_R^2-G_\theta F_I^2.}
\]

Both auxiliary variables are stationary at zero. The auxiliary saddle is a maximum in these real coordinates; this is stationarity of an off-shell functional, not minimization over physical states.

### Complete inverse-mass coefficient

The full matrix calculation, evaluated at the induced critical helix and the stationary auxiliaries, gives the following numerical values for \(c=1\):

| \(d\) | \(\mu_*\) | \(B_B+B_F\) |
| --- | --- | --- |
| \(0.1\) | \(0.9333456062\) | \(-16.3284642619\) |
| \(0.3\) | \(0.7498378554\) | \(-0.2996384143\) |
| \(0.5\) | \(0.7071067812\) | \(-0.0589255651\) |
| \(1\) | \(0.7808688094\) | \(-0.0371347795\) |
| \(3\) | \(0.9512228189\) | \(-0.0057706100\) |

At the mixed one-loop \(4-\epsilon\) fixed-point ratio \(c/d=2\), the exact leading quantities are

\[
C_0=\frac{\sqrt2}{4},\qquad
G_\theta=\frac1{\sqrt2},\qquad
\mu_*=\frac1{\sqrt2}.
\]

The computed coefficient \(B=-0.05892556509887886=-\sqrt2/24\) has subsequently been proved exactly in [matrix-sign.md](matrix-sign.md), which also proves nonpositivity for every ratio in this source-free family. The scalar and fermion pieces are approximately \(-0.12816310409\) and \(+0.06923753899\). The numerical leading-coefficient integral agrees with the exact spectral formula within \(1.05\times10^{-13}\). The sign theorem uses an exact determinant reduction and a sum-of-squares identity; it does not infer the family-wide result from the displayed scan.

For \(N\) copies, the physical charge is \(Q=4N\Lambda G_\theta\mu_*\). Evaluating the correction on the leading stationary saddle gives

\[
\Delta_\Phi(Q)=\frac{\mu_*Q}{2}
+\frac{4N^2G_\theta\mu_*B}{Q}+\cdots.
\]

At \(c/d=2\), this coefficient is numerically \(-0.1178511302\,N^2\). Finite-\(N\) existence, the strictly three-dimensional coupling ratio, and uniform remainder control are not established by the \(4-\epsilon\) root or this determinant calculation.

## Projected-branch obstruction

The induced cone gives an exact leading-order comparison:

\[
\frac{\Delta_\Phi(Q)}{Q}\longrightarrow
\frac{\mu_*}{2}
=\frac1{4\sqrt{c_{\mathrm{cone}}}}
\geq\frac1{2\sqrt2}>\frac16.
\]

But the polynomial superpotential also has the classical branch \(\Phi=\Chi_i=0\), with \(\Psi_i\) arbitrary. At leading large \(N\), these charge-three vector fields have dimension \(1/2\); the corresponding free leading branch has slope \(1/6\). Subject to the existence and dominance assumptions of that critical limit, it is therefore cheaper than the \(\Phi\) branch by an order-one amount. The \(\Phi\)-branch inverse-charge coefficient cannot determine the projected minimum in this regime, regardless of its sign.

This comparison does not prove superadditivity of the complete theory: it identifies which proposed branch cannot supply a counterexample. A completion that lifts the competing branch or changes the critical field content would require a new matching calculation.

## Repaired critical model with an auxiliary source

A critical auxiliary source can change the scale equation, so the source-free calculation does not settle all polynomial constructions. Take \(N\) parity-paired heavy sectors with signed Hessians

\[
K_\pm=A I_4\pm H(\Phi,Y),
\]

where \(H\) is the original four-by-four chain matrix, and add

\[
W_{\mathrm{tree}}=N\tau AY.
\]

Equivalently the \(A\) superfield couples with the same sign to the norms of all heavy fields, while the two copies of the other heavy superpotential have opposite signs. The singlets \(A,Y,\Phi\) have induced dimension one at the proposed critical saddle. The \(AY\) term is retained as a marginal critical interaction, rather than discarded as an irrelevant cubic coupling.

On \(A=0\), \(\Phi=\Lambda e^{i\theta}\), \(Y=\kappa\Lambda\), define

\[
T(\kappa)=\operatorname{tr}|H(\kappa)|,\qquad
G(\kappa)=\frac12\sum_{i<j}
\frac{(h_i-h_j)^2J_{ij}^2}{|h_i|+|h_j|}.
\]

The flat-space branch constraint is \(4\pi\tau\kappa=T(\kappa)\). The scalar shift common to both parity copies is \(F_A I_4\). The other auxiliary shifts enter with opposite signs in the two copies, so they are stationary at zero on the symmetric branch.

Including the tree source, the leading stationary grand potential is

\[
\frac{\Omega_{\mathrm{lead}}}{N\Lambda}
=\frac T4-2G\mu^2+F_A(4\pi\tau\kappa-T).
\]

The three leading equations fix the branch, the helix, and its normal auxiliary source:

\[
\boxed{\begin{aligned}
4\pi\tau\kappa&=T,\\
\mu^2&=\frac{T}{8G},\\
F_A&=\frac{2G'\mu^2-T'/4}{4\pi\tau-T'}.
\end{aligned}}
\]

The primes mean differentiation with respect to \(\kappa\) at fixed microscopic coupling ratios \(a,b,c,d\). In particular, a Schur-mass tuning must not be reapplied as a function of \(\kappa\) inside that derivative.

### Fully matched sample

Choose

\[
a=\frac13,\qquad b=-1,\qquad c=1,\qquad d=\frac12,\qquad
\kappa=\frac12,\qquad
\tau=\frac{\sqrt{10}+\sqrt{34}}{6\pi}.
\]

The eigenvalues of \(H_+\) are \((2\pm\sqrt{10})/6\), and those of \(H_-\) are \((-4\pm\sqrt{34})/6\). Each block is indefinite and all four masses are nonzero. Two-by-two spectral projectors give

\[
\begin{aligned}
T&=\frac{\sqrt{10}+\sqrt{34}}3,&
T'&=-\frac{2\sqrt{10}}{15}+\frac{10\sqrt{34}}{51},\\
G&=-\frac{\sqrt{10}}8+\frac{123\sqrt{34}}{680},&
G'&=\frac{11\sqrt{10}}{100}-\frac{2803\sqrt{34}}{28900}.
\end{aligned}
\]

For clarity, if \(P_{+,i}\) and \(P_{-,j}\) are the two spectral projectors in each real block, the expression differentiated here is

\[
G=\frac12\sum_{i,j}
\frac{(\lambda_{+,i}-\lambda_{-,j})^2}
{|\lambda_{+,i}|+|\lambda_{-,j}|}
\operatorname{tr}(P_{+,i}R_qP_{-,j}R_q).
\]

This produces

\[
\mu=0.7538194592779575,\qquad
F_A=-0.0811227523800478,\qquad
c_{\mathrm{cone}}=\frac{2G}{T}=0.4399520241787349.
\]

The matrix determinant is then evaluated with the scalar shift \(F_A I_4\), not with zero shift:

| Contribution | One parity copy |
| --- | --- |
| Scalar inverse-mass coefficient | \(-0.20976591305043693\) |
| Fermion inverse-mass coefficient | \(+0.03484403962076096\) |
| Sum | \(-0.17492187342967597\) |

The complete parity pair therefore has

\[
\boxed{B_{\mathrm{double}}=-0.34984374685935193.}
\]

The doubled leading determinant coefficient \(+0.24318517809610074\) cancels the tree auxiliary contribution \(-0.24318517809610074\). The numerical branch and normal-stationarity residuals are below \(5\times10^{-16}\). These cancellations check the source matching; neither follows if \(F_A\) is arbitrarily held at zero.

Run this sample with

    uv run research/cft-weak-charge-superadditivity/work/mass_chain_matching.py --critical-source

With \(N\) parity pairs, \(Q=8N\Lambda G\mu\), and the first correction to the fixed-charge energy is

\[
\delta\Delta_\Phi(Q)
=\frac{8N^2G\mu B_{\mathrm{double}}}{Q}.
\]

It is strictly negative at the displayed sample. This conclusion includes all heavy \(\Psi,\Chi\) modes, the auxiliary source, the induced angular normalization, and the first-order Legendre transform. It remains conditional on the proposed critical theory and on use of this branch as the projected minimum. The source repair is a different theory from the earlier source-free model, so the competing-branch conclusion for that model must not be transferred without a new branch analysis.

### Bounded source-family scan

A 27-point exploratory scan retained \(b=-1\), \(c=1\), and used

\[
d\in\{0.3,0.5,1\},\qquad
a=4d^2f,\quad f\in\{0.2,0.6,0.9\},\qquad
\kappa\in\{0.2,0.5,1\}.
\]

The condition \(0<a<4d^2\) makes both real Hessian blocks indefinite for every real \(\kappa\): their determinants are \(-a\kappa^2\pm a\kappa-d^2<0\). At each point, \(\tau=T/(4\pi\kappa)\), \(\mu\), and \(F_A\) were recomputed from the stationary equations. The derivative \(G'\) used the analytic two-by-two projector expression with complex step \(10^{-20}\); signs of the two eigenvalues are fixed throughout this family.

All 27 complete parity-doubled coefficients were negative. The largest was \(-0.08787382257\), at \(d=1\), \(a=0.8\), \(\kappa=0.2\). The smallest was \(-22.25964687\), at \(d=0.3\), \(a=0.324\), \(\kappa=0.5\). The largest summed quadrature error estimate was \(5.90\times10^{-10}\). These are numerical integration estimates rather than rigorous interval bounds.

The sampled induced cone coefficients ranged from \(0.08653930\) to \(0.49287947\), and all the matched \(F_A\) values were negative. These trends do not prove bounds outside the sample.

Every parameter, source, determinant contribution, and leading cancellation residual is saved in [mass-chain-source-scan.json](mass-chain-source-scan.json). Reproduce the bounded scan with

    uv run research/cft-weak-charge-superadditivity/work/mass_chain_matching.py --source-scan

The scan gives no positive example and no universal sign theorem. In particular, it does not replace the finite-\(N\) beta function, global branch analysis, or exact spectral requirements.

## Remaining scope

The original neutral-field chain and the simpler critical chain are distinct problems. The positive fixed-background coefficient of the former is not corrected or disproved by the negative critical result of the latter. Its generated \(A\)-couplings, normal-mode relaxation, induced metric, auxiliary sources, and full critical field content remain necessary inputs. In particular, simply inserting a Schur mass and a desired cone angle into the winding-three pair formula is insufficient.

The useful new result is the complete matrix matching method, the exact induced cone and auxiliary relations for the simpler chain, and its leading projected-branch obstruction. No admissible counterexample or general sign theorem for every polynomial microscopic model follows.
