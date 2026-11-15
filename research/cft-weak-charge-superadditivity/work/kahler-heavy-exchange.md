# Heavy chiral exchange completes the curved derivative square

Status: a conditional tree-level matching result. A healthy massive chiral multiplet with the kinetic mixing specified below generates a nonpositive fixed-charge correction, even when its decomposition contains a Paneitz contribution with positive cylinder energy. The compensator and curvature terms are fixed by the same exchange and complete a positive square in the Lorentzian Lagrangian. This identifies a concrete cancellation mechanism; it does not classify loop matching or supply a conformal UV completion.

## Conformal model

Let $z^a$ denote light chiral coordinates on a Kähler cone with Kähler potential $K_0$. On a patch with a nonvanishing weight-one chiral coordinate $X$, write a weight-one holomorphic composite

\[
A(z)=Xf(Y),
\]

where $Y$ is a weight-zero ratio. Add a weight-one heavy chiral multiplet $H$ with

\[
K=K_0+\bar H H+\varepsilon(\bar H A+H\bar A),
\qquad
W=\frac g2 XH^2.
\tag{1}
\]

Take $\varepsilon$ real after a constant field redefinition. The Kähler potential has Weyl weight two and the superpotential has weight three, so (1) admits the usual coupling to conformal supergravity. This is a classically superconformal sigma-model interaction; no claim that an arbitrary choice of $K_0,f,g$ defines a quantum SCFT is needed for the matching calculation.

Use the ordinary unit cylinder with Lorentzian signature $(-+++)$, $R=6$, zero background R connection, and vanishing gravitino and supergravity auxiliary fields. The bosonic two-derivative action has the conformal potential $-RK/6$. In particular, the mixing in (1) includes both the kinetic cross term and its curvature completion.

The light metric is $g_{a\bar b}=\partial_a\partial_{\bar b}K_0$. The full Kähler metric is positive precisely when, in addition to $g>0$,

\[
\mathfrak s
=1-\varepsilon^2g^{a\bar b}A_a\bar A_{\bar b}>0.
\tag{2}
\]

This is its Schur complement. Small enough mixing gives a healthy patch whenever $dA$ is finite. Along the large-radius branch, $|gX|$ must be much larger than the cylinder frequencies. The locus $X=0$, where this multiplet becomes light, is outside this elimination regime.

## Component elimination including curvature and auxiliaries

Define the weight-one conformal wave operator

\[
\mathcal C=\Box-\frac R6.
\]

Integration by parts puts the bosonic mixing into the form

\[
\mathcal L_{\rm mix}
=\varepsilon(\bar H\mathcal C A+H\mathcal C\bar A).
\tag{3}
\]

Omitting the curvature piece of $K$ would incorrectly replace $\mathcal C$ by $\Box$.

Eliminate all chiral auxiliary fields before eliminating the heavy scalar. Since $W_H=gXH$ while $W_a=O(H^2)$, the scalar potential through quadratic order in $H$ is

\[
V=\frac{|gX|^2}{\mathfrak s}|H|^2+O(H^3).
\tag{4}
\]

Thus the heavy part of the Lagrangian relevant to four-derivative matching is

\[
\mathcal L_H
=\bar H\mathcal C H
-\frac{|gX|^2}{\mathfrak s}|H|^2
+\varepsilon(\bar H\mathcal C A+H\mathcal C\bar A)
+O(H^3).
\tag{5}
\]

The coefficient $|gX|^2/\mathfrak s$ is the quadratic potential coefficient at fixed light coordinates. It is not the canonically normalized heavy pole mass squared: at a constant vacuum the nonzero physical mass squared is $|gX|^2/\mathfrak s^2$ because of the kinetic mixing.

At leading derivative order,

\[
H=\frac{\varepsilon\mathfrak s}{|gX|^2}\mathcal C A+\cdots,
\]

and substitution into (5) yields

\[
\boxed{
\Delta\mathcal L_4
=\frac{\varepsilon^2\mathfrak s}{|g|^2|X|^2}
|\mathcal C[Xf(Y)]|^2\ge0.
}
\tag{6}
\]

Equation (6) includes the exact mixing dependence of the four-derivative bosonic term in this model. At the requested weak-mixing order, $\mathfrak s=1+O(\varepsilon^2)$. On a large-radius helix, $X,A\sim\rho$, $H\sim\rho^{-1}$, and (6) is order $\rho^0$. The heavy kinetic term evaluated on this solution and the cubic terms in (5) start at order $\rho^{-2}$.

The first-order fixed-charge envelope relation gives

\[
\boxed{
\delta E_Q^{\rm tree}
=-\int_{S^3}\Delta\mathcal L_4\le0.
}
\tag{7}
\]

It includes the induced heavy-field charge through the adjustment of the angular velocity; one must not hold the light-field charge fixed separately. A zero of $\mathcal C A$ saturates (7).

For an equivariant helix $A(t)=A_0e^{i\nu_A t}$ with constant $|X|$ and $\mathfrak s$, equation (5) can also be eliminated before expanding its quadratic kernel. It gives

\[
\Delta\mathcal L_H^{\rm quad}
=\frac{\varepsilon^2|A_0|^2(\nu_A^2-1)^2}
{|gX|^2/\mathfrak s+1-\nu_A^2}.
\tag{8}
\]

The denominator is positive in the gapped stable regime. This provides the same sign directly; its large-$|X|$ expansion starts with (6).

## Superspace matching

The auxiliary calculation can be organized manifestly supersymmetrically. Let $\mathscr P$ be the conformal chiral projection, normalized by $[H\bar A]_D=[H\mathscr P\bar A]_F$, with flat limit $\mathscr P=-\bar D^2/4$. Set

\[
M=gX,\qquad J=\varepsilon\mathscr P\bar A.
\]

The exact heavy superfield equation and its derivative expansion are

\[
MH+J+\mathscr P\bar H=0,
\qquad
H=-\frac JM+\frac1M\mathscr P\left(\frac{\bar J}{\bar M}\right)+\cdots.
\]

Completing the holomorphic square gives

\[
\Delta S_{\rm eff}
=-\frac12\left[\frac{J^2}{M}\right]_F+\mathrm{h.c.}
+\left[\frac{J\bar J}{M\bar M}\right]_D+\cdots.
\tag{9}
\]

The first term in (9) must be retained off shell. It is a derivative-dependent chiral interaction, not an induced ordinary superpotential: using the chiral projector, it can be rewritten as a D-term. The general heavy-superfield equation and this distinction are discussed in [Brizi–Gómez-Reino–Scrucca, equation (2.2) and footnote 1](https://arxiv.org/html/0904.0370#S2).

On the leading bosonic zero-auxiliary branch, $J|=0$ and its highest component is $\varepsilon\mathcal C\bar A$. The derivative F-term therefore has zero bosonic value at order $\varepsilon^2$. The light auxiliary shift that it induces first affects the energy at order $\varepsilon^4/|g|^2$; the component calculation incorporates that effect through $\mathfrak s$. The surviving order-$\varepsilon^2/|g|^2$ D-term in (9) gives exactly (6) with $\mathfrak s$ replaced by one.

## Paneitz decomposition and cancellation

At order $\varepsilon^2$, write $c=\varepsilon^2/|g|^2$ and

\[
a_\mu=\partial_\mu\log X,\qquad
b=\frac{\mathcal C X}{X},\qquad
B=2a_\mu\partial^\mu f+bf.
\]

The full matched interaction is

\[
\Delta\mathcal L_4
=c|\Box f+B|^2.
\tag{10}
\]

The first term in this square has the same coefficient as the weight-zero Paneitz invariant. With $S^{\mu\nu}=R^{\mu\nu}-Rg^{\mu\nu}/3$, a precise decomposition is

\[
\begin{aligned}
\Delta\mathcal L_4
={}&c\left[|\Box f|^2
-2S^{\mu\nu}\partial_\mu f\partial_\nu\bar f\right]\\
&+c\left[|B|^2+2\operatorname{Re}(\Box f\,\bar B)
+2S^{\mu\nu}\partial_\mu f\partial_\nu\bar f\right].
\end{aligned}
\tag{11}
\]

The second line is the required mixed-compensator and curvature contribution. Its coefficient cannot be varied independently in this exchange model. Both the full interaction and the Paneitz invariant have supersymmetric curved completions, so their difference in (11) also has one; equation (9) supplies the full completion rather than assuming a flat D-term covariantization.

For a homogeneous helix $X=X_0e^{i\nu t}$ and $f=f_0e^{i\omega t}$,

\[
\begin{aligned}
\Delta\mathcal L_4
&=c|f_0|^2\big[(\nu+\omega)^2-1\big]^2,\\
\mathcal L_P[f]
&=c|f_0|^2\omega^2(\omega^2-4).
\end{aligned}
\tag{12}
\]

The isolated Paneitz term gives positive fixed-charge energy when $0<\omega^2<4$. Equation (12) shows explicitly why the full exchange does not: its complete Lagrangian is nevertheless nonnegative.

For example, on a local branch of the explicit saturation cone take $X=z_1^{2/3}$ and $f(Y)=Y^{1/2}$. The coordinate weights $\Delta_{z_1}=\Delta_{z_2}=3/2$ give $X$ weight one. At the balanced orbit, $\nu=2/\sqrt5$ and $\omega=-3/\sqrt5$, with $|f_0|=1$. These frequencies obey the single-heavy-field flavor relation discussed below. The three Lagrangian coefficients are

\[
\mathcal L_P=-\frac{99}{25}c,
\qquad
\mathcal L_{\rm mixed}=\frac{115}{25}c,
\qquad
\Delta\mathcal L_4=\frac{16}{25}c.
\]

Hence the isolated Paneitz energy $+198\pi^2c/25$ is overcompensated by the mixed contribution $-230\pi^2c/25$, leaving

\[
\delta E_Q^{\rm tree}=-\frac{32\pi^2}{25}c.
\]

This frequency example is a local matching example, not a claim that fractional holomorphic compensator coordinates extend to a global UV model.

## Flavor condition and scope

The single-heavy-field model must actually preserve the projected flavor circle. For a linear flavor action with charges $q_X,q_H$, invariance of (1) requires

\[
q_X+2q_H=0,\qquad
q_A=q_H,\qquad
q_f=-\frac32q_X.
\tag{13}
\]

Thus $\omega=-3\nu/2$ on an equivariant helix. In particular, if $X$ is flavor neutral, $H$ must be neutral and a holomorphic nonconstant function of one rotating ratio generally cannot be used in (1). Substituting $f=\log Y$ without modifying the transformation law would break the compact flavor symmetry and would not be a valid UV test of that invariant.

A vectorlike pair avoids this restriction: take $W=gXH_+H_-$ with neutral $X$, opposite heavy charges, and a mixing source of the matching charge for either heavy field. More generally, a positive heavy quadratic potential matrix $V_H$ and source vector $\mathcal J$ give

\[
\Delta\mathcal L_4=\mathcal J^\dagger V_H^{-1}\mathcal J\ge0.
\]

This is the same tree-level mechanism for several massive chirals. It requires a gap along the helix and a healthy heavy quadratic form; it is not a statement about loop determinants.

On a unit-speed Reeb helix every weight-one holomorphic $A$ obeys $\mathcal C A=0$, so this tree interaction vanishes. It therefore does not create a common BPS reference-energy shift that could reverse (7) upon ordinary vacuum subtraction. Heavy-multiplet anomaly matching and loop Casimir terms are separate contributions and have not been computed here.

The consequence for [the Paneitz obstruction](kahler-matching-paneitz.md) is precise: an allowed positive Paneitz contribution need not occur alone in healthy matching. This concrete heavy-chiral exchange fixes additional superconformal coefficients that turn its full tree contribution nonpositive. The subsequent [heavy-pair loop](kahler-loop-determinant.md) also has a nonpositive complete finite threshold for a globally regular scalar holomorphic mass, after metric matching and vacuum subtraction. More general mass bundles, matrices, and a full conformal UV realization remain open.

## Reproduction

Run `uv run work/kahler-heavy-exchange.py` from the research unit to reproduce the polynomial decomposition and the numerical coefficient match in (12).
