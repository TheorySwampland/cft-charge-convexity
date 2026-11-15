# Coupled critical RG zero

Status: bounded numerical exploration of the derived three-dimensional, leading-\(1/N\) beta function, 2026-11-15. Fourteen numerical zeros were found, representing ten classes under reversal of all eight finite quartic couplings. These are candidate critical theories, not established finite-\(N\) CFTs or charge-spectrum counterexamples. The resummed calculation and this interpretation remain pending external review.

## Equation and search

The [noncommuting calculation](noncommuting-running.md) supplies the full beta function in the chart

\[
\mathbf x=(p,q,s,x,u,w,H,K,R),\qquad R=c/d>0.
\]

The first eight coordinates are finite quartic couplings modulo shifts of the critical charged Hubbard field. Their normalization and moving quotient are implemented in [noncommuting_running.py](noncommuting_running.py). All reported beta functions and linearization eigenvalues are multiplied by \(\pi^2N\); the convention is \(\beta=\mu\,d/d\mu\).

The reproducible search is [critical_fixed_point.py](critical_fixed_point.py), with its complete starts, terminal points, residuals and eigenvalues in [critical-fixed-point.json](critical-fixed-point.json). From the research unit:

    uv run work/critical_fixed_point.py --trials 80 --workers 3 --seed 620 --max-nfev 200

The solver uses \(\log R\) as its ninth variable and solves the correspondingly transformed vector field. Each finite coordinate is bounded by \([-80,80]\), and \(0.05\le R\le20\). The first two starts are the source-free mixed point and the previously matched source example; the remaining starts use a specified mixture of five scales. No claim of exhaustive root enumeration follows from this finite search.

Acceptance requires the norm of the **full matrix** finite beta, critical-projector beta, and inverse critical-mass beta together to be below \(10^{-7}\). This excludes roots created solely by projection onto the nine chart coordinates. Invariant-subspace and projector-tangent residuals are recorded separately. Forty-eight of eighty trials reached accepted zeros. Distinct roots use Euclidean coordinate separation \(2\times10^{-4}\).

## Candidate

The full formula has the symmetry

\[
(G_0,R)\longmapsto(-G_0,R),\qquad
(\widehat\beta_{G_0},\widehat\beta_R)
\longmapsto(-\widehat\beta_{G_0},\widehat\beta_R).
\]

Indeed the resummed \(A\) kernel and the mixed Jordan contraction are odd in \(G_0\), while \(B,E,H\) and the projector rotation are even. Thus reflected zeros have conjugate linearizations. The search recorded both signs of four nonzero classes. The table lists one representative of each class, identified by its saved trial number; it does not infer that other apparent relationships are field-redefinition equivalences.

| Trial | \(R\) | \(\|G_0\|_F\) | Negative Jacobian eigenvalues | Smallest absolute eigenvalue | Full beta residual |
| --- | --- | --- | --- | --- | --- |
| 0 | 2 | 0 | 1 | 0.281788 | \(4.6\times10^{-15}\) |
| 5 | 1.568746820 | 42.7361 | 4 | 3.54318 | \(1.1\times10^{-12}\) |
| 6 | 2.365697166 | 36.1720 | 6 | 3.15857 | \(2.1\times10^{-13}\) |
| 17 | 1.756613323 | 113.713 | 3 | 2.62422 | \(7.3\times10^{-13}\) |
| 31 | 0.602244256 | 18.7504 | 5 | 1.97884 | \(1.7\times10^{-13}\) |
| 37 | 12.182108386 | 16.0965 | 4 | 0.0539796 | \(6.4\times10^{-14}\) |
| 47 | 1.820232562 | 16.1068 | 2 | 3.33285 | \(7.3\times10^{-14}\) |
| 62 | 1.589050420 | 137.144 | 6 | 1.52624 | \(9.4\times10^{-12}\) |
| 67 | 0.909128530 | 96.3353 | 5 | 1.95475 | \(6.4\times10^{-12}\) |
| 76 | 2.028501853 | 12.5090 | 3 | 2.55725 | \(2.2\times10^{-14}\) |

The nine eigenvalues at each recorded root are numerically real and nonzero. Positive eigenvalues are irrelevant toward the infrared in the stated beta convention; negative ones require tuning. These numerical linearizations have not been interval-certified. Nondegeneracy supports a formal higher-order continuation if a smooth \(1/N\) expansion of the same critical theory exists; it does not establish that expansion, unitarity of an endpoint, or a convergent finite-\(N\) construction.

The smallest-norm nonzero representative is trial 76:

\[
\mathbf x\simeq
(8.065288661,\ 0.275066754,\ -4.364273757,\ 2.540594840,
\ -0.000607700,\ 0.005762453,\ 0.617885950,\ 0.052194133,
\ 2.028501853).
\]

No physical preference is implied by a small chart norm. In particular, finite charged quartics modify the self-consistent heavy mass matrix; one cannot simply insert this \(R\) into the source-free spectrum.

## Source-free point

At \(G_0=0\), the exact ratio flow is

\[
\widehat\beta_R=-\frac{2R(R^2-4)}{R^2+2}.
\]

The mixed root \(R=2\) has ratio eigenvalue \(-8/3\). The eight local quartic eigenvalues are

\[
0.2817882945,\ 0.5845962497,\ 0.6570408768,\ 2.0879085776,
\ 2.6666666667,\ 4.7139020766,\ 6.0820704171,\ 9.5926935080.
\]

They were also obtained directly by linearizing the matrix formula, as recorded in the noncommuting note. Hence no local quartic marginal direction remains at this order. The least-squares solve started at the previous sourced matching point converged to this zero; a root-finder trajectory is not an RG trajectory and gives no basin-of-attraction statement.

The source-free point still has the competing charge-three vector branch explained in [critical mass matrix](critical-mass-matrix.md#competing-branch). Its locally two-dimensional \(\Phi\) branch therefore does not provide the projected large-charge minimum.

## Spectral requirement

The new nonzero roots make the remaining completion problem more concrete. At each candidate one must solve the full homogeneous Hubbard gap equation, determine every competing flat or condensed branch, and match the resulting metric and curvature terms at that same coupling. A two-modulus branch cannot be assumed from the critical charged field alone. The scalar and fermion fluctuation spectra include induced singlet modes as well as the massive vectors.

The subsequent [critical-moduli calculation](critical-moduli.md) has found such a self-consistent gapped two-modulus branch at trial 5 and its sign partner, trial 25. Its eighteen-dimensional active auxiliary Hessian has exactly two numerical null directions. The bounded search did not find a branch in the same symmetry ansatz at the other nonzero roots; that result does not establish their phase structure or nonexistence.

Even a negative or positive first coefficient at leading large \(N\) would still require control of its persistence at fixed finite \(N\), and a uniform charge expansion of the exact projected minimum. These requirements distinguish the numerical zeros above from a resolution of the stated CFT conjecture.
