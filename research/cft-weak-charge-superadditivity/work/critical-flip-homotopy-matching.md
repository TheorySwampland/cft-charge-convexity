# Homotopy from the matching-preserving seed

A second bounded homotopy, starting from the analytically matching-preserving deformation of the positive seed, reached the degenerate product corner. It did not find a nearby nonproduct fixed point supporting the original gapped positive branch. Unlike the first homotopy, this run reached \(s=0\); the nonlinear corner analysis is therefore needed to interpret its endpoint.

The source is [critical-rg-sign.json](critical-rg-sign.json), field `final.point`. That source has the same leading mass matrix, auxiliary solution, and positive coefficient as the original repaired seed. Its full beta norm is approximately \(9319.14\), its initial Jacobian condition number is approximately \(734\), and its least-norm Newton step is approximately \(43.86\), all improved relative to the original seed. These statements apply to the source; they do not transport its coefficient along a later path.

## Distinct bounded run

The implementation and predictor-corrector method are the same as in [the original homotopy](critical-flip-homotopy.md), but the input and output records are distinct. The command was

```sh
uv run research/cft-weak-charge-superadditivity/work/critical_flip_homotopy.py --seed-point-file critical-rg-sign.json --name critical-flip-homotopy-matching --max-steps 100 --max-seconds 300 --max-arclength 20
```

All intermediate states are in [critical-flip-homotopy-matching.json](critical-flip-homotopy-matching.json), and its [live record](critical-flip-homotopy-matching-live.json) is marked completed. The original homotopy and earlier failed searches remain unchanged.

The new initial tangent has \(ds/d\ell\simeq-0.2114\), compared with approximately \(-0.0453\) at the old seed. The continuation descended monotonically in \(s\) through twenty-five accepted steps. Its last two saved forcing parameters were \(1.6971\times10^{-6}\) and \(-1.1399\times10^{-4}\), with scaled arclength approximately \(5.38272\) at the crossing. A fixed-\(s=0\) corrector gave full matrix beta residual \(3.23\times10^{-9}\), so the numerical zero criterion was met.

## Endpoint identification

The accepted numerical point has almost every coordinate close to zero, with

\[
x_8\simeq x_{21}\simeq-\sqrt{48},\qquad\theta\simeq0.
\]

The largest remaining small coordinate is \(x_3\simeq0.00161847\). Four singular values of its beta Jacobian are of order \(10^{-6}\), while the remaining nineteen are nonzero at order one. Therefore numerical residual acceptance alone does not identify an isolated regular zero.

The exact limiting point is classified in [critical flip corner](critical-flip-corner.md). Its full beta vanishes exactly, and its Jacobian has four exact zero modes. The source field couples only to species one's square; species two is a free spectator, and species three is an independent finite-quartic fixed sector. The exact seven-coordinate subsystem containing the four zero modes has nonzero cubic beta functions. As shown in [critical flip center](critical-flip-center.md), a positive radial polynomial proves that all four center directions are marginally irrelevant and that the product corner is locally isolated as a beta zero. There is no nearby interacting branch or conformal manifold at this computed order.

This also explains the finite numerical offset: a cubic beta at a center coordinate of order \(10^{-3}\) is of order \(10^{-9}\). A residual-based solver can therefore stop before those coordinates have converged visibly to zero. The offset is not evidence for a second nearby fixed point.

## Gap obstruction

The independent result [critical-flip-phase-corner.json](critical-flip-phase-corner.json) records why the original gapped matching formula cannot be used here. At the exact corner, all source rows touching species two vanish identically, forcing its masses to zero on every uncondensed Hubbard solution. The isolated species-three sector is also at its zero-mass saddle: a nonzero mass would require its coupling magnitude to equal \(2\pi\), whereas the endpoint has \(\sqrt{48}\).

The exact corner has finite auxiliary rank six plus the two critical fields. The numerical near-corner point still has small extra finite couplings and a larger numerical rank, but its gap solution already has zero heavy masses. Neither description satisfies the hypotheses of the gapped twelve-heavy-field determinant. The positive inverse-charge coefficient of the matching-preserving source is consequently not a coefficient of this endpoint theory.

## Enhanced-flavor alternative

Setting the charge-one, charge-three, and charge-five cross-species bilinear sectors to zero is an exact symmetry enhancement, not a numerical rank truncation. It restores separate vector-flavor rotations on species two and on the pair of species one and three. The bilinear algebra reduces to

\[
(\operatorname{Sym}_4\oplus\operatorname{Sym}_2)_+
\oplus(\operatorname{Sym}_4\oplus\operatorname{Sym}_2)_-,
\]

with twenty-six real matrices. Its charged multiplicities are \(m_0=3,m_2=2,m_4=2,m_6=1\), giving eighteen finite quartics and seventeen physical coordinates after the critical quotient. In the full chart the identically zero coordinates are \(9,10,11,12,15,20\). The positive enhanced-flavor seed is recorded independently in [critical-rg-sign-boundary.json](critical-rg-sign-boundary.json). A separately bounded seventeen-coordinate continuation tests that distinct model; it does not restart or reinterpret the completed twenty-three-coordinate path.

That separate continuation and its one authorized terminal correction are now complete, as recorded in [critical-flip-homotopy-flavor.md](critical-flip-homotopy-flavor.md). The initial arclength-limited run reached \(s\simeq0.00714184\) with full matrix residual \(53.7335\), and all six omitted beta components remained exactly zero. The directed correction then reduced the residual to \(0.692288\) while the neutral pair \((x_3,x_4)\) grew through approximately \((63,-63)\), \((122,-122)\), \((239,-239)\), and \((479,-479)\), finally reaching the declared coordinate bound near \((500,-500)\). No finite zero was accepted.

The limiting pattern motivates a different critical chart with an additional even–odd neutral Hubbard pair. One algebraic evaluation of that rank-four critical boundary was completed before the batch stop and is preserved in [critical-flip-homotopy-flavor-limit.json](critical-flip-homotopy-flavor-limit.json), with reported full beta residual \(6.97\times10^{-14}\). This boundary evaluation is not a finite root of the original seventeen-coordinate chart. Its complete critical-chart linearization, physical branch, and inverse-charge matching remain uncomputed in this batch. All numerical processes are stopped; no further inverse-coupling calculation was launched after the stop instruction.
