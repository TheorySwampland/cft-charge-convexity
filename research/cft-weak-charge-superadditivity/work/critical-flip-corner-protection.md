# Finite-rank current-product protection at the product corner

Status: stopped when Owner ended the batch's compute budget. The representation-theory implication and the field-level identities below were obtained. The precise identification of the finite-\(N\) scaling operators completing both mixed center directions is unfinished. This note does not remove the higher-order caveat in [critical flip center](critical-flip-center.md), and no further calculation was run after the stop instruction.

## Completed representation-theory implication

A three-dimensional \(\mathcal N=2\) flavor-current multiplet has a real scalar superconformal primary of exact dimension one. For two decoupled factors, the product of nonzero current bottoms is a scalar primary of exact dimension two under their diagonal \(\mathcal N=1\) algebra. Factorized radial quantization proves additivity of its dimension and annihilation by the diagonal special supercharges. Its \(\mathcal N=1\) multiplet is long, so its scalar \(Q_1^2\) top is a genuine dimension-three supersymmetric deformation. Its linear beta function consequently vanishes exactly, without implying exact marginality. The relevant multiplet and deformation classifications are in [Córdova–Dumitrescu–Intriligator, arXiv:1602.01217, sections 2.2 and 3.1.1–3.1.2](https://arxiv.org/pdf/1602.01217).

The \(\mathcal N=2\) linear-multiplet constraints do not make this \(\mathcal N=1\) top vanish. A real \(\mathcal N=1\) supercharge is a combination of the complex \(\mathcal N=2\) charges; its square includes mixed terms. The current multiplet contains a nonzero scalar at dimension two in addition to its conserved vector. Thus current-product identification, if established, would give protected linear marginality rather than a redundant deformation.

## Model and candidate completion

Write the interacting species-one vectors as \(z_\pm\), the free species-two vectors as \(w_\pm\), and the critical chiral field as \(Y\). The interacting factor has the \(\mathcal N=2\) presentation

\[
\mathcal W=Y\left(z_+\cdot z_+-z_-\cdot z_-\right).
\]

The independent species-three factor does not affect products whose insertion there is the identity. The statements below remain conditional on the required finite-\(N\) critical factor existing.

The center coordinates \(b,c\) are quartic operators entirely in the free \(w\) factor. Their normal-ordered scalar bottoms have exact dimension two. They therefore have exactly vanishing linear beta functions at the product CFT. At small ranks some quartic identities reduce the number of independent operators; the four-direction large-\(N\) discussion should not be extrapolated to \(N=1\).

The large-\(N\) direction \(a\) is proportional to

\[
\left(|w_+|^2-|w_-|^2\right)
\left(|z_+|^2+|z_-|^2\right).
\]

The critical factor has an axial flavor symmetry with charges \(q(z_\pm)=1\) and \(q(Y)=-2\). In a canonical ultraviolet description its Noether current multiplet is represented by

\[
\mathcal J_A^{\rm UV}=|z_+|^2+|z_-|^2-2|Y|^2.
\]

The conserved infrared current multiplet supplies a candidate exact completion

\[
\mathcal O_a=\mathcal J_A^{\rm IR}
\left(|w_+|^2-|w_-|^2\right).
\]

Its bottom has exact dimension two. However, the ultraviolet formula must not be interpreted as adding independent infrared primaries of different dimensions. The density and \(|Y|^2\) composite operators require renormalization and mixing; a precise infrared projection relating this protected operator to the finite-(N) continuation of the chart coordinate (a) was not completed. In particular, the current completion is not automatically represented by leaving the original vector-quartic chart unchanged.

## Antisymmetric flavor-current identity

For two complex vectors define

\[
A^{ij}(z)=i\left(z_i\bar z_j-z_j\bar z_i\right),\qquad i<j.
\]

There is an exact polynomial identity

\[
\boxed{\left|\bar z\cdot w\right|^2-\left|z\cdot w\right|^2
=\sum_{i<j}A^{ij}(z)A^{ij}(w).}
\]

The center combination \(d=x_9=-x_{15}\) is proportional to this difference in the plus block minus the same difference in the minus block. The antisymmetric bilinears are the ultraviolet representatives of the \(O(N)_\pm\) flavor-current bottoms in the critical and free factors. The corresponding product of exact conserved current multiplets is therefore a candidate protected completion of \(d\). It breaks the independent flavor groups to their diagonal subgroup, as the original mixed quartic does.

This identity is stronger than matching quantum numbers alone. Nonetheless, the full finite-(N) scaling-operator projection, mixing with other allowed deformations, and its relation to the chosen finite-coupling coordinates were not finished before the stop. The completed result is the field identity and the protection theorem for the exact current products, not a finalized all-orders identification of the chart's four-dimensional center subspace.

## Coupling-reflection symmetry

At the product point, simultaneously exchanging \(z_+\leftrightarrow z_-\), \(w_+\leftrightarrow w_-\), and sending \(Y\mapsto-Y\) preserves the critical superpotential and free kinetic terms. The species-three factor can be left unchanged. The seven finite operators in the species-one/species-two subsystem, including the four center candidates, are odd under this unitary exchange.

If the finite-(N) renormalized deformation space is completed in a symmetry-covariant way, this exchange maps its odd couplings to their negatives and enforces odd beta functions for them. This excludes a quadratic self-flow within that odd sector. Establishing which additional even or irrelevant couplings must be retained or eliminated is part of the unfinished finite-(N) completion; oddness alone does not determine the corrected cubic coefficients.

## Open condition

The remaining step is to construct the exact renormalized current-product representatives of \(a,d\), prove that their leading vector-quartic projections span the corresponding center directions, and account for any slaved operators outside the leading chart. Only then could one replace the possible order-\(N^{-2}\) linear lifting caveat by a protected-zero statement for all four physical directions. No finite-(N) cubic coefficient, global conformal manifold claim, or finite-(N) CFT existence theorem follows from this stopped calculation.

No numerical process or tool session was started for this subtask. The supporting representation-theory agent has also stopped and reported no live process.
