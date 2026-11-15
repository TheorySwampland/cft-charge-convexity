# Directed correction of the flavor terminal

The saved seventeen-coordinate homotopy terminal received one bounded direct Newton correction, without restarting its path. The calculation stopped at the imposed coordinate bound and did not find a finite RG zero. Its limiting pattern instead identifies a rank-four critical boundary with numerical full beta residual \(6.97\times10^{-14}\). That enlarged boundary has not received a new-chart Jacobian, gap, or inverse-charge matching calculation. The original arclength-twenty record remains unchanged.

The authoritative record is [critical-flip-homotopy-flavor-continuation.json](critical-flip-homotopy-flavor-continuation.json), produced by [the correction script](critical-flip-homotopy-flavor-continuation.py). It identifies the parent file, its SHA-256 hash, sequence 74, and the saved continuation parameter. The separate [live record](critical-flip-homotopy-flavor-continuation-live.json) is marked `completed`; process 82373 and tool session 34224 have exited. No further computation is running.

## Method selection

The preliminary [terminal diagnostic](critical-flip-homotopy-flavor-terminal.json) found full-Jacobian singular values ranging from approximately \(0.02581694\) to \(50.43041\), and a Newton-step norm of \(83.37998\). The dominant proposed change increased the two neutral coordinates \((x_3,x_4)\simeq(63.06193,-63.31599)\) by approximately \((59.06060,-58.84602)\), while the isolated species-three couplings approached \(-\sqrt{48}\) and the charged orientation approached zero.

The selected method was a square seventeen-variable Newton correction with backtracking, preserving the six exactly excluded coordinates. Its declared limits were forty Newton steps, 180 seconds, and local-coordinate magnitude at most 500. Every accepted state retained the full forty-two-channel beta check. This was one directed correction from the saved terminal, with no random starts or additional seed.

## Completed result

The correction completed in approximately 5.45 seconds after nine accepted steps. Its first full steps reduced the beta norm and increased the dominant neutral coordinate as follows:

| Accepted step | Full beta residual | Largest local-coordinate magnitude |
| --- | --- | --- |
| 0 | 53.73351515 | 63.31598872 |
| 1 | 5.72080107 | 122.16201251 |
| 2 | 1.25855316 | 239.33762387 |
| 3 | 0.72297482 | 478.77474463 |
| 9 | 0.69228807 | 499.99999967 |

Subsequent step fractions were restricted by the coordinate bound. The run stopped with reason `coordinate_bound_approach`, not convergence. All six excluded beta components remained exactly zero. The terminal finite matrix had numerical rank eighteen and Frobenius norm approximately \(1000.14399\); no gap or inverse-charge coefficient was assigned to this nonroot.

## Limiting pattern

The terminal point approaches the pattern

\[
x_3=a,\qquad x_4=-a,\qquad
x_8=x_{21}=-\sqrt{48},\qquad \theta=0,
\]

with all other coordinates small and \(a\) growing. At the recorded endpoint, \(x_3+x_4\simeq3.16\times10^{-6}\), and both species-three coupling deviations from \(-\sqrt{48}\) are below \(2.4\times10^{-8}\). The remaining dominant beta components are approximately \(\widehat\beta_3=0.09602858\) and \(\widehat\beta_4=-0.48001031\). The full beta is therefore nonzero despite the increasingly accurate coupling pattern.

A single algebraic inverse-coupling boundary evaluation was completed before the compute budget ended and is preserved in [critical-flip-homotopy-flavor-limit.json](critical-flip-homotopy-flavor-limit.json). It replaces the growing neutral pair by two additional critical directions,

\[
v_o=B_{o,0}e_2,\qquad
v_e=B_{e,0}\frac{e_1-e_2}{\sqrt2},
\]

added to the original rank-two charged projector. More explicitly, let \(u_R,u_I\) be the normalized block-odd real and imaginary \(z_1^2\) bilinear directions, and let \(\Pi_{3,+},\Pi_{3,-}\) project onto the three real species-three bilinears \((n_3,\operatorname{Re}z_3^2,\operatorname{Im}z_3^2)\) in each parity block. The exact algebraic inputs to the saved evaluation are

\[
\boxed{P_*=u_Ru_R^T+u_Iu_I^T+v_ov_o^T+v_ev_e^T,\qquad
G_*=-\sqrt{48}\,(\Pi_{3,+}-\Pi_{3,-}).}
\]

Thus \(P_*\) has rank four, \(G_*\) has rank six, and \(P_*G_*=0\). The saved general-matrix calculation separately measures

\[
\|\widehat\beta_{G_*}^{\perp}\|_F\simeq6.96187\times10^{-14},\qquad
\|\widehat\beta_{P_*}\|_F\simeq2.19076\times10^{-15},\qquad
\|\widehat\beta_{\rm inverse\ mass}\|_F=0.
\]

Their combined residual is approximately \(6.96531\times10^{-14}\). This is a numerical zero of the derived matrix flow at an explicit boundary of the enlarged critical theory, not a finite point in the original seventeen- or twenty-three-coordinate chart. It has not received an exact algebraic certificate, a new-chart Jacobian or isolation analysis, or a physical gap and inverse-charge coefficient calculation. Those questions remain open; no further inverse-coupling calculation was started after the budget stop.

The bounded correction thus supplies a precise limiting direction but no finite isolated fixed point and no charge-spectrum conclusion.
