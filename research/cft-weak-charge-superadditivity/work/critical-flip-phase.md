# Local phase continuation along the critical homotopy

Status: selected physical branch checks and an exact local continuation criterion, 2026-11-15. The original \(M=1000\) aligned seed has a positive matched inverse-charge coefficient. Along the supplied homotopy, that coefficient is already negative at a corrected point with \(s=0.99976318\), while the original definite mass chamber, active rank, and two-modulus Hessian remain present at that point. Poor RG conditioning and loss of the useful positive coefficient are therefore distinct issues.

The monitored path solves \(\widehat\beta(x)=s\,\widehat\beta(x_{\rm seed})\). It is the independently generated [critical-flip homotopy](critical-flip-homotopy.json), not an RG trajectory. [critical_flip_phase.py](critical_flip_phase.py) performs no beta solve: it predicts the mass coordinates, solves the gap at selected supplied charts, and invokes the complete active-source matching of [critical flip moduli](critical-flip-moduli.md).

## Distinct continuation questions

For a supplied chart \(x\), the reduced gap is

\[
F(h,x)=h-k(x)+\frac{C(x)a(h)}{4\pi},
\qquad
a_a(h)=\operatorname{Tr}(T_a|H(h)|).
\tag{1}
\]

The 12 real coordinates use \(\operatorname{Tr}T_aT_b=2\delta_{ab}\). The physical single-block mass is \(H(h)/\sqrt2\). Three different Jacobians or margins enter the continuation:

* The augmented beta Jacobian determines the numerical conditioning of the homotopy corrector.
* The gap Jacobian \(J=F_h\) determines the local response of the mass shape at fixed critical amplitude.
* The full active Hubbard Hessian determines whether precisely the radial and circle moduli remain, including source directions outside the 12-coordinate gap ansatz.

A well-conditioned gap Jacobian does not prevent a heavy mass from crossing zero, and neither gap nor Hessian conditioning guarantees a positive inverse-charge coefficient. The full matched \(B\), including its normal and tangent auxiliaries, must be monitored separately.

Differentiating (1) along any prescribed chart velocity gives

\[
\boxed{\dot h
=J^{-1}\left(\dot k-\frac{\dot C\,a(h)}{4\pi}\right).}
\tag{2}
\]

The implementation differentiates only the explicit finite-dimensional chart dependence by complex step; the spectral tadpole is held fixed in that parameter derivative. No derivative of the beta function is needed.

For a simple signed physical eigenmass \(\lambda_i\) with normalized eigenvector \(v_i\),

\[
\dot\lambda_i
=v_i^T\frac{H(\dot h)}{\sqrt2}v_i.
\tag{3}
\]

Positive values of \(-\lambda_i/\dot\lambda_i\) estimate approaching mass-zero distances. They are first-order estimates, not certified locations of nonlinear phase boundaries.

## Exact linearity of the original chamber

There is a stronger simplification for the supplied seed. All 12 real matrices commute with

\[
S=\operatorname{diag}(1,-1,1,-1,1,-1).
\]

After separating the three real and three imaginary heavy components, \(H=\operatorname{diag}(H_x,H_y)\). In the original definite chamber

\[
H_x>0,\qquad H_y<0,
\]

one has \(|H|=SH\) exactly. Therefore

\[
a(h)=Lh,\qquad
L_{ab}=\operatorname{Tr}(T_aST_b),
\]

and the gap equation reduces to

\[
\boxed{h_{\rm def}(x)
=\left[I+\frac{C(x)L}{4\pi}\right]^{-1}k(x).}
\tag{4}
\]

Whenever the displayed matrix is invertible, this is the only possible gap solution in that chamber. Testing the definiteness of its two \(3\times3\) mass blocks is therefore an exact chamber-membership test, subject only to the numerical precision of the supplied chart.

This statement concerns the specified real symmetry-preserving chamber. It neither excludes other signed-mass chambers nor branches breaking the ansatz symmetry.

At homotopy sequence 1, the unique candidate (4) has minimum physical \(H_x\) eigenvalue \(-0.00097062\), while the fixed-chamber gap Jacobian has minimum singular value \(0.4903\). Thus no gap root remains in the original definite chamber at that supplied endpoint. The failure is not an ill-conditioned linear solve. The unrestricted local gap solver instead finds a mass block with four negative and two positive eigenvalues.

## A sufficient local gap criterion

The following bound can limit proposed coupling steps without interpreting numerical solver failure as physical nonexistence. Fix a target chart \(x\), a predicted center \(\bar h\), and any invertible preconditioner \(Y\), for example the inverse gap Jacobian at the center. Let

\[
m=\min|\operatorname{eig}(H(\bar h)/\sqrt2)|,
\qquad
\eta=\|YF(\bar h,x)\|,
\]

\[
\varepsilon=\|I-YJ(\bar h,x)\|,
\qquad
\nu=\|YC(x)\|.
\]

For \(0<r<m\), set

\[
\boxed{\kappa(r)
=\varepsilon+\frac{\nu r}{\pi(m-r)}.}
\tag{5}
\]

If

\[
\kappa(r)<1,\qquad
\eta+\kappa(r)r\le r,
\tag{6}
\]

then \(h\mapsto h-YF(h,x)\) maps the closed radius-\(r\) ball around \(\bar h\) into itself and contracts it. There is one gap root in that ball, with

\[
\|h_*-\bar h\|\le\frac{\eta}{1-\kappa(r)},
\qquad
\min|\operatorname{eig}(H(h_*)/\sqrt2)|\ge m-r.
\tag{7}
\]

A convenient trial is \(r=2\eta\), requiring \(\kappa(2\eta)\le1/2\). The implementation uses a small numerical floor on \(r\) when the residual is already at roundoff.

For completeness, the constants follow from the Frobenius-norm matrix derivative. Write \(A=|H|\), and let \(X_E=D|H|[E]\). The first derivative has \(\|X_E\|_F\le\|E\|_F\). Differentiating \(A^2=H^2\) twice gives the Sylvester equation

\[
AY+YA=EF+FE-X_EX_F-X_FX_E.
\]

If the minimum absolute eigenvalue of \(H\) is at least \(g>0\), its inverse has norm at most \(1/(2g)\), yielding

\[
\|D^2|H|[E,F]\|_F
\le\frac{2}{g}\|E\|_F\|F\|_F.
\]

Using \(\|H(\delta h)\|_F=\sqrt2\|\delta h\|\), the trace projection onto the normalized basis, and \(g\ge\sqrt2(m-r)\) throughout the ball gives

\[
\|Da\|\le2,\qquad
\|D^2a\|\le\frac4{m-r}.
\]

Substitution in \(YF_h\) proves (5). Equal absolute masses of opposite sign do not invalidate this derivative argument; a zero mass is the relevant singular boundary.

The criterion is sufficient, not necessary. The numerical JSON evaluates its ingredients in floating point and explicitly labels the result as an estimate, not an interval-certified existence proof. Failure of (6) does not prove a branch is absent.

## Full normal-Hessian comparison

At each accepted gap root, the solver retains the 38 finite source directions and both critical directions. The active Hessian has the two expected null modes. Its geometrically known radial and circle tangent vectors define a complementary 38-dimensional normal space.

Between two nearby charts, first align their ambient normal frames by orthogonal Procrustes transport. Write their compressed Hessians in the transported frame as \(\mathcal M_0\) and \(\mathcal M_1\). The ordinary Weyl bound uses \(\|\mathcal M_1-\mathcal M_0\|\), but is extremely conservative when some normal eigenvalues are much smaller than the stiff ones.

A more informative sufficient endpoint inertia test is

\[
\boxed{
\left\|
|\mathcal M_0|^{-1/2}
(\mathcal M_1-\mathcal M_0)
|\mathcal M_0|^{-1/2}
\right\|<1.}
\tag{8}
\]

Indeed, congruence by \(|\mathcal M_0|^{-1/2}\) transforms the old matrix to its sign matrix, with eigenvalues \(\pm1\). A perturbation of norm below one cannot change its inertia. This is an endpoint comparison in the chosen transported frames; without a uniform bound, it is not a certificate for every intermediate point of an unknown path.

For the seed-to-quarter probe, the absolute Hessian change is about \(0.324\), far above the smallest normal eigenvalue \(5.61\times10^{-6}\). The relative norm in (8) is only \(0.07335\). For the quarter-to-half probe it is \(0.07006\). The normal phase remains well separated at these endpoints despite failure of the crude absolute-norm bound.

The script combines the mass-gap response, inverse-preconditioned gap-Jacobian change, finite-coupling rank margin, and relative normal-Hessian change into a quarter-margin step estimate. This is a predictor heuristic for selecting a smaller supplied chart step, not a rule that rejects a numerically established endpoint.

## Selected homotopy result

The source is the original \(M=1000\) aligned charge-two seed, not the later \(M=30\) example. Its unit-source physical spectrum begins with three positive and three negative masses. Complete matching reproduces the exported coefficient

\[
b_*=\frac{Q}{N^2}\bigl(\Delta_{\rm branch}(Q)-\mu Q\bigr)
=117.6684020029.
\]

The smallest positive physical mass is \(0.000259406533\). Equation (2), applied to the saved initial homotopy tangent, gives its velocity \(-0.02503353\) per scaled arclength. The first mass-zero predictor is

\[
\ell_{\rm zero}^{\rm lin}=0.0103623627254.
\]

The RG route supplied one corrected point at a quarter of that tangent-plane displacement and one at half. These were not new beta scans or restarts of the main path.

| Point | \(s\) | Scaled displacement or arclength | Minimum physical absolute mass | Minimum normal Hessian magnitude | Full \(b_*\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Seed | \(1\) | \(0\) | \(0.000212242\) | \(5.61205\times10^{-6}\) | \(117.6684020\) |
| Quarter probe | \(0.9998821017\) | \(0.0025905941\) | \(0.000194610\) | \(5.71721\times10^{-6}\) | \(48.5234937\) |
| Half probe | \(0.9997631817\) | \(0.0051812087\) | \(0.000129926\) | \(5.82024\times10^{-6}\) | \(-284.1399068\) |
| Sequence 1 | \(0.9975477185\) | \(0.0500257037\) | \(0.000799597\) | \(7.40257\times10^{-6}\) | \(-117.6831855\) |
| Sequence 4 | \(0.9804792395\) | \(0.3100476662\) | \(0.005530527\) | \(2.01738\times10^{-5}\) | \(-19.1543223\) |

The seed and both corrected probes are inside the original definite chamber. They retain active dimension 40 and exactly two Hessian null directions. Their gap Jacobian minimum singular values remain close to \(1/2\). Sequences 1 and 4 instead have four negative and two positive masses, and their unique original-chamber candidates fail the definiteness test (4).

The quarter-to-half coefficient reversal thus occurs between supplied endpoints in the original mass chamber, without an endpoint mass-zero or extra Hessian null mode. This demonstrates that positivity is a separate condition from the existence of the local gapped two-modulus branch. It does not locate an exact zero of \(B\), or certify every point between the two numerical probes.

The physical change is visible in the complete determinant decomposition. At unit critical amplitude:

| Point | Zero-source \(B_0\) | Auxiliary linear term | Auxiliary quadratic term | Full \(B\) |
| --- | ---: | ---: | ---: | ---: |
| Seed | \(19.5889\) | \(34.1011\) | \(-17.6936\) | \(35.9963\) |
| Quarter | \(1.02112\) | \(28.8124\) | \(-14.9898\) | \(14.8437\) |
| Half | \(-124.5720\) | \(52.9613\) | \(-15.3083\) | \(-86.9190\) |

The beta norm barely decreases over the positive interval tested: \(14518.85\) at the seed, \(14517.14\) at the quarter point, and \(14515.42\) at the half point. These are not approximate fixed points. The independent main homotopy later reaches its arclength bound without a zero; that global numerical outcome is recorded by its own route.

## Degenerate corner from the second homotopy

A separate homotopy starting from the matching-preserving coupling continuation supplied a numerical beta zero with full residual \(3.23\times10^{-9}\). It approaches the exact chart corner

\[
x_8=x_{21}=-\sqrt{48},\qquad \theta=0,
\qquad x_j=0\quad(j\ne8,21),
\tag{9}
\]

where indices are zero-based finite chart coordinates. This is a different homotopy from the original-seed path above. Its source and terminal data are in [critical-flip-homotopy-matching.json](critical-flip-homotopy-matching.json).

The critical source at \(\theta=0\) couples only to the species-one self-pairing channel. At the exact corner every coupling involving species two vanishes, so its mass source is identically zero. Species three is also forced massless by its isolated gap equation, not merely by choosing a particular numerical root.

Indeed, its neutral and two self-pairing matrices form a complete normalized basis of \(\operatorname{Sym}(2)\), and its finite coupling is \(G_+=-gI\), \(G_-=gI\), with \(g=\sqrt{48}\). There is no critical or cross-species source for this block. Completeness of the basis turns the uncondensed gap into

\[
M_+=\frac{g}{2\pi}|M_+|,
\qquad
M_-=-\frac{g}{2\pi}|M_-|.
\tag{10}
\]

Since \(g\ne2\pi\), comparison of each signed eigenvalue forces \(M_+=M_-=0\). The four real species-three fields in the two parity copies are necessarily massless.

The supplied numerical zero has the same isolated species-three structure, with neutral and self-pairing magnitudes \(g_n,g_s\) differing only at roundoff. The conclusion does not depend on setting them exactly equal. After a circle rotation, a putative block has eigenvalues \(t\pm r\). A definite nonzero solution would require \(g_n=2\pi\); an indefinite one requires \(g_ng_s=(2\pi)^2\). Here \(g_n,g_s\simeq\sqrt{48}\), so both conditions fail by a finite margin.

The actual supplied point gives the physical single-block masses

\[
(-0.70710678,\,-0.00018214057,\,-0.00018214057,\,
0,\,0,\,0.70710678)
\]

with gap residual \(5.4\times10^{-20}\). Its finite coupling rank is 20, hence only 22 active source directions. At the exact corner the finite rank is six, hence eight active directions, and both species two and species three are massless. These results are stored in [critical-flip-phase-corner.json](critical-flip-phase-corner.json).

No gapped inverse-mass coefficient or smooth full-source Hessian is assigned at these points. The determinant expansion used in this route does not apply to zero heavy masses, and the earlier positive coefficient cannot be carried through this rank-changing endpoint. A different treatment including the massless sector or a condensed branch would be a new physical problem.

## Artifact and scope

* [critical-flip-phase.json](critical-flip-phase.json) stores the calibrated seed, sequences 1 and 4, the initial mass derivative, and continuation diagnostics.
* [critical-flip-phase-probe.json](critical-flip-phase-probe.json) stores complete quarter-probe matching.
* [critical-flip-phase-probe-half.json](critical-flip-phase-probe-half.json) stores complete half-probe matching.
* [critical-flip-phase-corner.json](critical-flip-phase-corner.json) stores the massless-block diagnostic at the second homotopy's supplied zero and its exact corner.
* The supplied corrected charts are [the quarter probe](critical-flip-homotopy-probe.json) and [the half probe](critical-flip-homotopy-probe-half.json).

The original seed and selected main-path points can be reproduced with

    uv run research/cft-weak-charge-superadditivity/work/critical_flip_phase.py --sequence 1 4

Existing saved records are reused rather than recomputed. The functions for parameter response, the frozen-inverse bound, exact definite-chamber membership, and full normal-space comparison can be reused on future supplied charts.

The branch calculations inherit the double-precision gap/auxiliary and higher-precision determinant scope of [critical flip moduli](critical-flip-moduli.md). The large coefficient signs in this batch are separated from numerical residuals, but no interval certification, finite-\(N\) fixed point, global charge-minimum comparison, or CFT counterexample is asserted.
