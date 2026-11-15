# Moderate hierarchy for the protected positive seed

A short directed hierarchy calculation reduces the positive protected construction from \(M=1000\) to moderate \(M\). Both the aligned charge-two flip and the simple self-pair flip are negative at \(M=20.79\) and positive at \(M=20.80\). A selected \(M=30\) seed has a substantial positive margin and a normal gap roughly 4,600 times larger than the original seed. Its Hubbard coupling norm does not improve; better moduli conditioning alone therefore does not establish better RG conditioning.

## Directed bracket

Keep all data of [critical-sign.md](critical-sign.md) fixed except

\[
a=(3M+1/2,1,M),\qquad t_i=a_i/10.
\]

For each \(M\), reconstruct the invariant coupling and stationary auxiliary using the existing inverse-design calculation. Then apply the full flip matching of [critical-flip.md](critical-flip.md), including the tangent auxiliary penalty for the simple flip.

The six new evaluations were made in the order \(100,30,20,21,20.8,20.79\), using the previously known \(M=10\) negative and \(M=1000\) positive results to direct the bracket. No random coupling scan was used.

| \(M\) | Aligned \(B_{\rm full}\) | Simple \(B_{\rm full}\) | Aligned normal gap |
| ---: | ---: | ---: | ---: |
| 100 | \(0.00685893854\) | \(0.00685887032\) | \(0.0003654064\) |
| 30 | \(0.00264797591\) | \(0.00264776151\) | \(0.0130107026\) |
| 20 | \(-0.000341689889\) | \(-0.000341985283\) | \(0.0159709208\) |
| 21 | \(0.0000842964361\) | \(0.0000840109819\) | \(0.0168581480\) |
| 20.80 | \(0.00000234570450\) | \(0.00000205829270\) | \(0.0166677510\) |
| 20.79 | \(-0.00000179284114\) | \(-0.00000208035124\) | \(0.0166584022\) |

The normal gap is the smallest nonzero absolute eigenvalue of the physical 40-dimensional flat Hessian in the common basis convention. Every displayed point retains the two-modulus rank. Continuity provides a zero between \(20.79\) and \(20.80\) for each flip. The finite bracket does not prove monotonicity on the entire allowed \(M\) range or exclude an earlier positive interval.

## Selected seed

The complete \(M=30\) data are in [critical-flip-seed-M30.json](critical-flip-seed-M30.json), with keys for the single-copy seed, aligned flip, simple flip, and comparison metrics. It includes the full \(\widehat K\), mass basis labels, branch coordinate, auxiliary, flip direction, and matched coefficient.

| Quantity | \(M=1000\) baseline | \(M=30\) |
| --- | ---: | ---: |
| Aligned physical normal gap | \(2.8060243\times10^{-6}\) | \(0.0130107026\) |
| Simple physical normal gap | \(2.8052969\times10^{-6}\) | \(0.0127155823\) |
| \(\|\widehat K\|_{\rm op}\) | \(5\) | \(5.2114433\) |
| \(\|\widehat K^{-1}\|_{\rm op}\) | \(26.3797263\) | \(27.0384461\) |
| \(\operatorname{cond}_2\widehat K\) | \(131.8986314\) | \(140.9093289\) |
| \(\|\widehat K\|_{\rm F}\) | \(7.5674561\) | \(9.4136160\) |

With \(N\) vector multiplets in each heavy copy, the local charge coefficient at \(M=30\) is

\[
\Delta_{\rm branch}(Q)
=\frac{Q}{\sqrt{12}}
+\frac{N^2}{Q}
\begin{cases}
1.114502204,&\text{aligned flip},\\
1.114411963,&\text{simple flip},
\end{cases}
+\cdots.
\]

The aligned row in the \((\mathrm{self1},\mathrm{diff13})\) multiplicity space is approximately \((0.9952256792,-0.0976004485)\); the simple row is \((1,0)\).

The normal gap improvement is useful for controlling the local branch and for numerical gap matching. It does not reduce the finite quartic coupling norm, and no RG fixed point is inferred. The exported data were supplied to the RG route for its separate beta-norm and Jacobian comparison before any additional solve.

That comparison did not improve. For the aligned flip, the RG residual norm increased from approximately \(14518.85\) at \(M=1000\) to \(22489.67\) at \(M=30\), while the smallest Jacobian singular value decreased from \(0.286109\) to \(0.0108928\). The corresponding Newton step norm grew from about \(349\) to \(8701\). The simple flip was slightly worse. The RG route therefore did not launch an additional solve; its diagnostics are in [critical-flip-moderate.json](critical-flip-moderate.json). These are distinct from the improved physical normal gap established above.

## Reproduction and scope

[critical-flip-seed.py](critical-flip-seed.py) calls the existing inverse-design and new flip functions while redirecting their output roots to this unit's temporary directory. It never overwrites the established \(M=1000\) artifact. Evaluate any one of the displayed points with, for example,

    uv run research/cft-weak-charge-superadditivity/work/critical-flip-seed.py --M 30

After that evaluation, export the stored result without repeating the matching:

    uv run research/cft-weak-charge-superadditivity/work/critical-flip-seed.py --M 30 --reuse --export

The six-point summary, execution order, and baseline comparison are retained in [critical-flip-bracket.json](critical-flip-bracket.json). The high-precision calculations carry the same local planar and non-interval-certified scope as their input construction. No finite-\(N\) CFT, global charge minimum, or successful RG solve is claimed.
