# Enhanced-flavor beta homotopy

This run follows one pseudo-arclength branch of \(\widehat\beta(x)=s\widehat\beta(x_{\rm seed})\) in the exact seventeen-coordinate enhanced-flavor model. Its source is the first record in [critical-rg-sign-boundary.json](critical-rg-sign-boundary.json), which retains the positive planar matching coefficient while setting the six mixed-flavor quartic coordinates to zero. It is a distinct invariant model, not a rank truncation of a nearby numerical point.

The implementation is [critical-flip-homotopy-flavor.py](critical-flip-homotopy-flavor.py). The authoritative accepted states and rejected step attempts are stored in [critical-flip-homotopy-flavor.json](critical-flip-homotopy-flavor.json), with process status and the tool session in [its live record](critical-flip-homotopy-flavor-live.json). Earlier full-chart continuations remain in their separate files.

## Exact reduction

The removed zero-based full-chart indices are

\[
\{9,10,11,12,15,20\}.
\]

They remove the charge-one multiplicity matrix and the charge-three and charge-five scalar blocks. Independent flavor rotations of the charge-two heavy species and the pair of charge-one and charge-three species then become exact. The retained real bilinear algebra is

\[
(\operatorname{Sym}_4\oplus\operatorname{Sym}_2)_+
\oplus(\operatorname{Sym}_4\oplus\operatorname{Sym}_2)_-,
\]

of dimension twenty-six. The remaining charge multiplicities are \(m_0=3\), \(m_2=2\), \(m_4=2\), and \(m_6=1\). They give eighteen finite invariant quartics before the charged quotient. Removing two redundant local couplings and adding one critical orientation leaves seventeen physical coordinates.

The numerical corrector has genuinely seventeen coupling variables and one continuation parameter. The six excluded coordinates are fixed identically to zero, rather than assigned a small numerical tolerance. Nevertheless every accepted state is evaluated by the full forty-two-bilinear matrix beta function; all six omitted coordinate beta components must remain zero. At the initial positive boundary seed the finite matrix has rank twenty-two and the charged critical projector adds two active fields, giving twenty-four active mass-source coordinates. The original forty-active-field gap analysis cannot be transferred without modification.

## Continuation rule

The algorithm uses the same predictor, tangent-nullspace construction, complex-step Jacobian, and augmented Newton corrector as [the full-chart homotopy](critical-flip-homotopy.md). Coordinate scales are \(\max(1,|x_{{\rm seed},i}|)\), with angle scale one. Residual weights match the invariant full-matrix Frobenius norm. The predictor begins with decreasing \(s\), but arclength continuation permits ordinary folds in \(s\).

The declared limits are one hundred accepted steps, three hundred seconds, and scaled arclength twenty. Each finite coordinate is bounded by magnitude five hundred, the angle may move by at most \(\pi\), and \(-0.1\le s\le1.5\). No random starts or additional seeds are used. Each accepted state records the full finite-matrix, critical-projector, and forbidden inverse-mass beta residuals, as well as the omitted-coordinate beta norm.

A crossing of \(s=0\) receives a separate fixed-\(s\) correction. A numerical zero is accepted only when the full matrix beta residual is below \(10^{-7}\). Its isolation diagnostic uses the complete twenty-three-coordinate Jacobian, including symmetry-breaking directions outside the reduced model; a reduced zero alone does not establish isolation in the original coupling space.

## Physical scope

The source has positive matched coefficient \(B\simeq0.00848880215\), two local moduli, and the enhanced flavor symmetry. A displaced continuation point inherits none of these physical conclusions automatically. Independent gap and phase checks are requested only at meaningful selected points or an accepted zero. The positive source coefficient is not transported across a mass boundary or an auxiliary singularity by assumption.

## Reproduction

The single bounded run is

```sh
uv run research/cft-weak-charge-superadditivity/work/critical-flip-homotopy-flavor.py --max-steps 100 --max-seconds 300 --max-arclength 20
```

Inspect the authoritative JSON and live handle before considering any restart.

## Completed outcome

The run completed normally in approximately 120.4 seconds, stopping at the declared arclength limit after seventy-four accepted continuation steps in addition to the source point. Its final accepted step crossed that limit, reaching arclength \(20.09792320\). The terminal values were

\[
s=0.007141840964,
\qquad \|\widehat\beta\|_{\rm full}=53.73351515.
\]

No crossing of \(s=0\) occurred and no numerical RG zero was accepted. Although \(s\) became small, the full beta residual remained far above the \(10^{-7}\) acceptance threshold. The final finite-matrix rank was twenty-two and its Frobenius norm was approximately \(127.67267\). The largest absolute finite coordinate was approximately \(63.31599\), so the run did not stop at a hard coordinate bound.

All six omitted beta components were identically zero at every one of the seventy-five saved states. The maximum accepted weighted homotopy residual was \(6.51\times10^{-8}\), and its terminal value was \(4.66\times10^{-11}\). There were no rejected step attempts. These checks establish continuation within the enhanced-flavor invariant model; they do not turn its nonzero terminal beta into a fixed point.

The arclength method passed two early folds in the projection onto \(s\). The tangent component changed sign between sequences 1 and 2, then again between sequences 4 and 5. The nearest saved turning values were approximately \(0.98572485\) and \(0.99661575\). After the second turn, \(s\) decreased throughout the saved path. Its terminal tangent component was only \(-0.000436317\), so the branch approached smaller \(s\) increasingly slowly in these coordinates. This bounded observation is not a proof that the branch fails to reach zero beyond the exploration limit.

The live record is marked `completed` with reason `arclength_limit`; no process remains live. No new solve or additional seed was launched. The path does not supply an isolated fixed point or justify importing the source's positive coefficient to its terminal point. Any continuation beyond the saved bounds would be a new exploration decision, and any accepted zero would still require its own full gap and matching analysis.
