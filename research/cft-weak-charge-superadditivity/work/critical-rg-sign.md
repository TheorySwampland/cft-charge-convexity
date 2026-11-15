# RG variation at fixed positive matching

There are explicit coupling directions that change the exact leading RG flow without changing the heavy spectrum, auxiliary saddle, or positive inverse-charge coefficient of the protected charged-flip model. Five bounded projected-Newton steps in this eleven-dimensional family reduce the full beta residual from \(14518.85\) to \(9319.14\) and improve the full RG Jacobian conditioning. This gives a principled alternative seed, not an RG zero.

A separate exact boundary removes unused odd-charge channels and restores an independent flavor rotation of the charge-two heavy species. It retains the positive matching result with 24 active mass coordinates and a closed seventeen-coordinate RG system. The analytic contraction route supplies an additional necessary fixed-point condition, recorded separately; none of these results fixes the sign at every admissible RG zero.

## Coupling direction preserving the branch

Use the protected model of [critical-flip.md](critical-flip.md), with charge-two flip \(C\). In its physical coordinates,

\[
a=\frac{\sigma_+-\sigma_-}{\sqrt2}\in\mathbb R^{21},
\qquad
b=\frac{\sigma_++\sigma_-}{\sqrt2}\in\ker C.
\]

The seed tree coupling is \(a^T\widehat Kb/(4\pi)\). More generally the even–odd tree block need not be symmetric. Write it as \(a^TSb/(4\pi)\), where an ambient \(21\times21\) extension of \(S\) is convenient and only its restriction to \(\ker C\) is physical.

Let \(y\) be the saved single-copy branch coordinate and \(F\) its matched mean auxiliary. A charge-equivariant deformation

\[
S=\widehat K+N,\qquad
\boxed{N^Ty=0,\qquad NF=0}
\tag{1}
\]

preserves both the flat gap equation and the leading cylinder shape equation. Indeed, the branch has \(a=\sqrt2y,b=0\), while the stationary auxiliary has \(F_a=0,F_b=\sqrt2F\). Equation (1) kills the two tree variations entering those equations.

The heavy matrix, rotation, \(T,G,\mu\), and the full quadratic determinant \(B(F)\) are consequently unchanged. Copying each charged block on both phase components makes the circle tangent conditions automatic as well. The conclusion holds while the physical normal Hessian retains rank 38 and the finite tree normal block is nonsingular. In particular,

\[
B_{\rm full}=0.008488802145622686\ldots
\]

remains positive throughout this regular family. The lack of symmetry of \(S\) is allowed: the full even–odd Hessian is symmetric after including its transpose. These directions include cross-block interactions missed by a mirrored single-copy ansatz.

## Eleven explicit parameters

The circle multiplicities are those listed in [critical-flip-running.md](critical-flip-running.md). In each unflipped charge sector, let \(y_q,F_q\) be the real branch and auxiliary coordinates. If both are nonzero, choose orthonormal matrices \(U_q,V_q\) spanning their respective orthogonal complements. Then

\[
N_q=U_qA_qV_q^T
\tag{2}
\]

obeys (1), for any real matrix \(A_q\). If both vectors vanish, the whole block is free. The resulting family is:

| Charge | Deformation | Dimension |
| ---: | --- | ---: |
| 0 | \(3\times3\) block with left kernel \(y_0\) and right kernel \(F_0\) | 4 |
| 1 | Arbitrary real \(2\times2\) block | 4 |
| 3 | One scalar block | 1 |
| 4 | \(2\times2\) block with left kernel \(y_4\) and right kernel \(F_4\) | 1 |
| 5 | One scalar block | 1 |

The charge-two flip block is held fixed. Its critical projector therefore remains fixed. The charge-six block has no nonzero deformation of this type. There are eleven parameters in total.

In the normalized RG convention \(\operatorname{Tr}(T_IT_J)=2\delta_{IJ}\), an unflipped block maps to the finite odd–even coupling

\[
G_q=-\pi S_q^{-T}.
\tag{3}
\]

This transpose matters for nonsymmetric \(S_q\). It follows by inverting the full tree block \(\left(\begin{smallmatrix}0&S_q\\S_q^T&0\end{smallmatrix}\right)\) and using the normalization already fixed in the flip RG note. The charge-two quotient block is unchanged.

## Directed residual reduction

[critical-rg-sign.py](critical-rg-sign.py) constructs (2), differentiates the exact dressed Jordan beta along those eleven parameters by complex step, and takes five bounded projected-Newton steps. The objective is the full matrix Frobenius residual: neutral local components have weight \(\sqrt2\), charged components and the projector angle have weight \(2\).

The step radius starts at \(0.5\), doubles up to \(4\), and a line search accepts only a smaller beta residual with an open normal gap and nonsingular finite tree block. There is no random start or full-chart root solve. The accepted residuals are

\[
14518.85
\longrightarrow13807.20
\longrightarrow12576.94
\longrightarrow10870.19
\longrightarrow9648.05
\longrightarrow9319.14.
\]

The physical normal gap remains approximately \(2.8060243\times10^{-6}\): its bottleneck lies in the unchanged charge-two sector. The finite coupling rank remains 38. The endpoint is fully specified in [critical-rg-sign.json](critical-rg-sign.json), including the tree deformation basis, five steps, final nonsymmetric tree extension, and full 23-coordinate RG point.

This endpoint has substantially better full-chart conditioning than the original seed:

| Quantity | Original seed | Constant-matching endpoint |
| --- | ---: | ---: |
| Full beta residual | \(14518.85\) | \(9319.14\) |
| Smallest full Jacobian singular value | \(0.286109\) | \(2.579755\) |
| Largest full Jacobian singular value | \(1709.51\) | \(1892.80\) |
| Jacobian condition number | approximately \(5975\) | \(733.715\) |
| Least-norm Newton step | \(349.41\) | \(43.8593\) |

The new diagnostics are in [critical-rg-sign-conditioning.json](critical-rg-sign-conditioning.json). This improves a concrete seed-selection criterion while preserving the positive matching result. It does not prove that a zero is nearby or that a further continuation remains in the same phase.

## Enhanced flavor boundary

The charge-one, charge-three, and charge-five mass coordinates and auxiliaries vanish at the branch. Setting their finite quartic blocks exactly to zero is therefore a natural boundary of the unused-coupling family. Equivalently, the corresponding unused tree couplings go to infinity and their Hubbard fields are removed.

This boundary has a symmetry interpretation. In each parity copy, the charge-two heavy species can be rotated by its own \(O(N)\), independently of the joint charge-one/charge-three sector. The deleted bilinears mix those independently rotated vectors and are absent. The retained charge-four interaction between the charge-two self-pair and the charge-one/charge-three sum is a product of separately invariant bilinears and remains allowed.

The zero blocks define an invariant subspace of the exact leading beta function. In the Jordan formula, the retained channel matrices have even circle charge. A Jordan triple with one odd and two even charges vanishes. Thus the mixed term generating a beta at a zero odd-charge coupling vanishes; the remaining anticommutator terms contain the zero coupling itself. The script also obtains exactly zero for every removed coordinate beta.

The deletion removes six real RG coordinates: four in charge one, and one each in charges three and five. The system has sixteen finite coordinates and one critical angle, seventeen in total. Its finite matrix has rank 22; with the two critical sources the physical mass space has dimension 24.

The complete heavy spectrum and stationary source remain unchanged. Restricting the flat Hessian to the remaining active space leaves exactly two null directions. Consequently the leading matching coefficient remains the same positive value. The removed finite number of Hubbard fluctuations concern lower orders in \(N\), not an additional order-\(N\) vector determinant.

[critical-rg-sign-boundary.py](critical-rg-sign-boundary.py) evaluates the boundary of both the original seed and the five-step endpoint:

| Boundary source | Full beta residual | Active dimension | Flat nullity |
| --- | ---: | ---: | ---: |
| Original positive seed | \(7523.76249\) | 24 | 2 |
| Five-step endpoint | \(8288.29266\) | 24 | 2 |

The original boundary is better by this residual criterion. Its seventeen-coordinate Jacobian has smallest and largest singular values approximately \(0.296426\) and \(1708.79\), with Newton step norm \(92.2651\). It has a lower residual but worse Jacobian conditioning than the full forty-source endpoint above. Both are principled alternatives; neither is an RG zero.

The complete boundary records are in [critical-rg-sign-boundary.json](critical-rg-sign-boundary.json). Its reported Hessian gap uses the normalized mass basis with \(\operatorname{Tr}(T_IT_J)=2\delta_{IJ}\), and is twice the native-basis gap used earlier. This normalization difference does not alter the rank or sign conclusion.

## Analytic constraint and remaining gap

The separate analytic contraction calculation is recorded in [critical-rg-contraction.md](critical-rg-contraction.md). For a charged critical projector orthogonal to the Jordan unit, it supplies a necessary lower bound \(\|G_0\|_{\rm op}>4\sqrt2\) at any nonzero finite-quartic RG zero, within the stated exact leading beta function. The source-free point remains allowed. Its assumptions and full proof belong to that note.

The obvious radial contraction does not furnish an additional sign condition on this protected branch: the branch vector is block odd, its absolute-mass tadpole is block even, the dressed leg kernel is even, and the mixed Jordan kernel is odd. The candidate scalar contraction is then zero by parity. A useful sign theorem must retain more of the vector equation or a mixed contraction. The independent identities are recorded in [critical-rg-sign-identity.md](critical-rg-sign-identity.md).

The new parameter family demonstrates that a matched positive coefficient does not determine even the size or conditioning of the beta function. The analytic norm bound constrains possible RG zeros, but the present positive seeds lie outside its small-coupling exclusion region. No relation proving \(B\leq0\) at every admissible zero has been obtained.

Reproduce the bounded adjustment and its exact zero-channel boundary with:

    uv run research/cft-weak-charge-superadditivity/work/critical-rg-sign.py --steps 5
    uv run research/cft-weak-charge-superadditivity/work/critical-rg-sign-boundary.py

Both calculations were executed successfully. Earlier mass-hierarchy brackets and prior RG solves were not repeated. The exported points were passed to the RG route without interrupting its ongoing homotopy.
