# Charged-flip beta homotopy

This calculation follows one solution branch of

\[
\widehat\beta(x)=s\,\widehat\beta(x_{\rm seed})
\]

from the saved aligned charge-two \(M=1000\) seed at \(s=1\), aiming for \(s=0\). It is a continuation problem in the complete twenty-three-coordinate critical chart, not an RG trajectory and not a repeated least-squares search for a zero. The seed was chosen because its initial RG conditioning was better than that of the moderate-hierarchy alternatives. Earlier unsuccessful searches are preserved in their separate records.

The implementation is [critical_flip_homotopy.py](critical_flip_homotopy.py). Accepted corrected states and failed step attempts are written atomically to [critical-flip-homotopy.json](critical-flip-homotopy.json). The separate [live record](critical-flip-homotopy-live.json) gives the process identifier, tool session, last accepted sequence, and completion status. The saved data, rather than an interrupted conversational update, determine the authoritative outcome.

## Coordinate and equation

The source is `critical-flip-running.json`, charge-two record, field `seed`. Write

\[
x=x_{\rm seed}+D y,\qquad
D_{ii}=\max(1,|x_{{\rm seed},i}|),
\]

with the angle scale fixed to one. Let \(W\) be the fixed diagonal residual weight that converts the chart norm into the full invariant-matrix Frobenius norm: \(\sqrt2\) for neutral finite entries, \(2\) for charged finite entries and for the projector angle. The continued equations are

\[
F(y,s)=\frac{W[\widehat\beta(x_{\rm seed}+Dy)-s\widehat\beta(x_{\rm seed})]}{\|W\widehat\beta(x_{\rm seed})\|}=0.
\]

At an accepted point, the tangent is a unit vector in the nullspace of

\[
\left[W J_\beta D\;,-W\widehat\beta(x_{\rm seed})\right].
\]

The initial orientation has decreasing \(s\). Subsequent tangent signs are chosen by positive overlap with the preceding tangent. The Jacobian uses complex-step differentiation of the full chart formula.

The prescribed forcing vector is constant in this explicit chart. Because the critical projector and quotient basis move, it is not a constant ambient forty-two-channel counterterm matrix. The saved field `homotopy_full_residual` denotes the weighted chart residual above; its weights reproduce the norm of the corresponding tangent represented in the current matrix basis. The separate `full_residual` is always the actual finite-matrix, projector, and inverse-mass beta norm at the current point. Only the latter can accept an RG zero.

## Predictor and corrector

The predictor advances by a small tangent step in \((y,s)\). A square Newton system corrects all twenty-three homotopy equations together with the hyperplane condition that the correction be perpendicular to the preceding tangent. A backtracking line search reduces the augmented residual. This permits ordinary folds of the projection onto \(s\): a zero tangent component \(ds/d\ell\) is not itself a stopping condition.

The initial arclength step is \(0.05\), and accepted steps may grow to \(0.3\). Difficult corrections reduce the step. Each attempt has at most ten Newton iterations and seven step-size retries. The run is bounded by one hundred accepted steps, three hundred seconds, and scaled arclength twenty. Additional bounds are \(|x_i|\le500\) for finite coordinates, an angle displacement at most \(\pi\), and \(-0.1\le s\le1.5\). These are explicit exploration limits, not physical constraints.

Each corrected point must have absolute weighted homotopy residual below \(10^{-7}\) and arclength-plane residual below \(10^{-10}\). The saved state also evaluates the full finite matrix beta, critical projector beta, and forbidden inverse-mass component. A crossing of \(s=0\) triggers a separate fixed-\(s\) Newton correction, accepted as an RG zero only if the full matrix beta residual is below \(10^{-7}\). Isolation of any accepted zero requires a further check of the twenty-three-dimensional beta Jacobian.

## Independent phase check

The branch analysis uses the same \(M=1000\) matching data as the homotopy source. Selected accepted continuation points are handed to the independent gap and phase calculation. Its relevant quantities are the heavy mass gap, the gap Jacobian, the finite-source rank margin, the full auxiliary normal Hessian, and the matched inverse-charge coefficient. RG Jacobian conditioning alone cannot certify a physical phase boundary.

The original seed's small normal gap makes even early phase checks significant. The positive seed coefficient is never assigned to a displaced homotopy point without its own matching calculation. A regular homotopy branch can continue after the original physical moduli branch changes or disappears; those are separate observations.

## Reproduction

The bounded run is

```sh
uv run research/cft-weak-charge-superadditivity/work/critical_flip_homotopy.py --max-steps 100 --max-seconds 300 --max-arclength 20
```

This command starts the one recorded branch from its original seed. It should not be rerun to infer progress after an interruption: inspect the saved state and live handle first.

## Completed continuation

The run completed after approximately 134 seconds, with seventy-seven accepted continuation steps in addition to the source record. It stopped at the predeclared arclength limit, crossed by its last accepted step. The final scaled arclength was \(20.14288944\), and

\[
s_{\rm final}=0.3602925656,\qquad
\|\widehat\beta\|_{\rm full}=5231.03546.
\]

No crossing of \(s=0\) occurred and no finite RG zero was accepted. The final finite-matrix rank was thirty-eight and its Frobenius norm was approximately \(115.67866\). The largest accepted weighted homotopy residual was \(9.06\times10^{-8}\); the final value was \(2.27\times10^{-12}\). There was one rejected step attempt. The live record is marked `completed` with reason `arclength_limit`; no continuation process remains live.

The arclength method passed two ordinary folds of the projection onto \(s\). The tangent component \(ds/d\ell\) changed from negative to positive between sequences 19 and 20, then from positive to negative between sequences 30 and 31. The nearest saved turning values were approximately \(s=0.739164\) and \(s=0.895084\). It subsequently followed a second descending segment to the final value above. These observed turns explain why monotone stepping in \(s\) alone would have stopped early. They do not establish that the same branch eventually reaches zero or that it cannot do so beyond the declared exploration bounds.

## Early mass-chamber exit

The independent phase calculation found a stronger limitation than the absence of an RG zero. The seed has three negative and three positive reduced heavy masses and positive matched coefficient \(b/N^2\simeq117.6684\). Sequence 1, already at \(s=0.9975477185\) and arclength \(0.0500257\), has four negative and two positive reduced masses. Its matched coefficient is approximately \(-117.6832\); sequence 4 remains in that changed inertia sector and has coefficient approximately \(-19.1543\). These points still have two local moduli and a nonsingular reduced gap Jacobian. The gap Jacobian alone therefore misses the loss of the original massive chamber.

This chamber exit can be tested without relying on a nonlinear gap solver choosing the same root. All twelve conjugation-even real mass matrices commute with

\[
S=\operatorname{diag}(1,-1,1,-1,1,-1).
\]

Inside the original chamber, the real-component block of \(H\) is positive definite and the imaginary-component block is negative definite, hence \(|H|=SH\). Its tadpole is exactly linear:

\[
w_i(H)=L_{ij}h_j,\qquad L_{ij}=\operatorname{Tr}(T_iST_j).
\]

The reduced gap equation in that chamber is consequently

\[
\left(I+\frac1{4\pi}CL\right)h=k.
\]

At sequence 1 its unique linear candidate has a negative eigenvalue, approximately \(-0.00097062\), in the block required to be positive. Thus no solution remains in the original definite chamber there, even though the reduced gap Jacobian has smallest singular value near \(0.49\). A continuous connection from the original source must cross a zero heavy mass before that point, where the gapped matching expansion ceases to apply.

The independent baseline derivative gives physical smallest positive mass \(0.000259406533\) and its arclength derivative approximately \(-0.02503353\), predicting the first zero near arclength \(0.01036236\). One additional corrected local probe was therefore selected at one quarter of that predicted distance. This is an interpolation probe of the same local branch, not a restart or extension of the completed main continuation. Its state is [critical-flip-homotopy-probe.json](critical-flip-homotopy-probe.json), produced by [critical_flip_homotopy_probe.py](critical_flip_homotopy_probe.py):

\[
\ell_{\rm plane}=0.00259059068135,\qquad
s=0.9998821017254.
\]

Its corrected weighted homotopy residual is \(4.50\times10^{-9}\). The independent matching calculation finds that it remains in the original chamber, with smallest positive mass approximately \(0.0001946103\), normal auxiliary gap \(5.72\times10^{-6}\), and \(b/N^2\simeq48.52349>0\).

One final corrected probe at half the predicted mass-zero distance is saved separately in [critical-flip-homotopy-probe-half.json](critical-flip-homotopy-probe-half.json). It has tangent-plane offset \(0.0051811813627\), \(s=0.9997631817393\), and homotopy residual \(2.13\times10^{-11}\). Its matching result, [critical-flip-phase-probe-half.json](critical-flip-phase-probe-half.json), is

\[
\frac b{N^2}\simeq-284.1399068,
\qquad m_{\min,+}\simeq0.0001299256>0.
\]

The original mass inertia, forty-active-field count, and exactly two local moduli still hold there; the normal auxiliary gap is approximately \(5.82\times10^{-6}\). Thus the matched coefficient has already changed sign between these two small probes before the observed heavy-mass chamber exit. The positive-coefficient region is more restrictive than the massive regular-moduli region along this homotopy. These two explicitly selected local probes exhaust this phase check; the main continuation was not restarted.

The bounded continuation establishes an actual connected beta-forcing branch through two folds. It finds no RG zero, and its original positive massive chamber is already lost near the start. Any later zero would require a fresh physical branch and matching analysis rather than continuation of the original positive coefficient by assumption.
