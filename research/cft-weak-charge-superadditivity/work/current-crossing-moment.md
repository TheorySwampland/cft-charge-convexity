# A charged-channel crossing moment

Status: derived conditional statement pending external review. This note records the completed analytic portion of the mixed-correlator exploration; the abandoned finite-grid search is not a proof. The assumptions are stronger than the input problem: the external charged operator is a bosonic scalar in a real \(O(2)\) vector multiplet. No reduction of a general \(U(1)\) theory or a spinning charge ground state to this case is asserted.

## Exact moment identity

Let the external scalar dimension be \(\delta>0\). Restrict its four-point function to a Euclidean line, and decompose into unitary one-dimensional conformal blocks
\[
g_\Delta(z)=z^\Delta\,{}_2F_1(\Delta,\Delta;2\Delta;z),\qquad g_0=1.
\]
Restriction to the line can be understood as decomposing the radial Hilbert space under its \(SL(2,\mathbb R)\) subgroup; positive squared OPE coefficients remain positive. Its lowest weight in any internal channel cannot be below the unrestricted radial energy in that channel. The claim below can also be read directly as a statement for positive one-dimensional \(O(2)\) crossing data, avoiding any reliance on a higher-dimensional branching formula.

Use
\[
F_\Delta=(1-z)^{2\delta}g_\Delta(z)-z^{2\delta}g_\Delta(1-z),
\qquad
H_\Delta=(1-z)^{2\delta}g_\Delta(z)+z^{2\delta}g_\Delta(1-z).
\]
The singlet \(S\), symmetric-traceless \(T\), and antisymmetric \(A\) crossing vectors are
\[
V_S=(0,F,H),\qquad V_T=(F,0,-2H),\qquad V_A=(-F,F,-H).
\]
These are the \(N=2\) specialization of the standard vector sum rule; see [Rattazzi–Rychkov–Vichi, 1009.5985](https://arxiv.org/abs/1009.5985). The representation-theoretic equation is independent of spacetime dimension. The charged \(T\) representation consists of charges \(+2q\) and \(-2q\) if the external complex scalar has charge \(q\).

At \(z=1/2\), define the positive channel weights and weighted logarithmic derivatives
\[
P_X=\sum_{\Delta\in X}p_\Delta H_\Delta(1/2),\qquad
\bar r_X=\frac{1}{P_X}\sum_{\Delta\in X}p_\Delta H_\Delta(1/2)\frac{g'_\Delta(1/2)}{g_\Delta(1/2)}.
\]
Include the identity in \(S\), with logarithmic derivative zero. Assume \(P_T>0\). Radial convergence inside the Euclidean domain permits these derivatives and sums. The third crossing component gives
\[
P_S-2P_T-P_A=0.
\tag{1}
\]
Since \(F'_\Delta(1/2)=H_\Delta(1/2)(r_\Delta-4\delta)\), the first and second components together give
\[
P_S(\bar r_S-4\delta)+P_T(\bar r_T-4\delta)=0.
\tag{2}
\]

The radial variable \(\rho=z/(1+\sqrt{1-z})^2\) gives the identity
\[
g_\Delta(z)=(4\rho)^\Delta\,
{}_2F_1\!\left(\frac12,\Delta;\Delta+\frac12;\rho^2\right).
\]
Its power-series coefficients are nonnegative for \(\Delta>0\), and
\[
\left.\frac{d\log\rho}{dz}\right|_{z=1/2}=2\sqrt2.
\]
Thus \(r_\Delta\ge2\sqrt2\,\Delta\), while \(r_0=0\). With \(\eta=P_T/P_S\), (2) implies
\[
\Delta_{T,\min}
\le\sqrt2\,\delta(1+\eta^{-1}).
\tag{3}
\]
Any higher-dimensional theory admitting this restriction therefore obeys the same upper bound on its charge-\(2q\) minimum, since the \(T\)-channel exchanged states belong to that charge sector.

Equation (1) implies
\[
0<\eta=\frac12\left(1-\frac{P_A}{P_S}\right)\le\frac12.
\]
A charge-uniform version of (3) would require a positive lower bound on the charged weight fraction \(\eta\). A Ward identity gives a known positive current contribution to \(P_A\), but no upper bound on \(P_A/P_S\). It does not supply the missing lower bound. Even if such a lower bound were obtained, (3) would be an upper bound on a charge-doubling energy, not the lower increment estimate required by weak superadditivity.

## Limitation of the first derivative functional

Consider a functional using \(F'\) in the first two components, with coefficients \(a,b\), and \(H\) in the third, with coefficient \(c\). Divide its action by the positive \(H_\Delta(1/2)\), and set \(v_\Delta=r_\Delta-4\delta\). Its three actions are
\[
S:\ bv_\Delta+c,\qquad
T:\ av_\Delta-2c,\qquad
A:\ (b-a)v_\Delta-c.
\]
Positivity on all sufficiently large dimensions forces \(0\le a\le b\). A strictly positive action on the singlet identity requires \(c>4\delta b\), hence \(c>0\). If a permitted antisymmetric block, in particular the conserved current, has \(r_\Delta\le4\delta\), its action is negative. Therefore this functional class cannot exclude any charged \(T\)-channel gap at sufficiently heavy external dimension while requiring nonnegative action on the current.

This is only a first-derivative obstruction. Exempting a known current coefficient, adding higher derivatives, adding spinning correlators, or using further crossing equations changes the problem. The all-derivative obstruction for the neutral subsystem and its stress-tensor exception are recorded separately in [current-crossing-functional.md](current-crossing-functional.md).

## Remaining gap

The exact equations identify a specific absent estimate: control of the ratio of charged and neutral OPE spectral weights at a fixed separated configuration, uniformly along a sequence of heavy charged operators. Neither a finite current normalization nor the fixed stress normalization immediately controls that ratio. No uniform weight bound, lower charge increment, or full-scope CFT theorem was obtained in this pass.
