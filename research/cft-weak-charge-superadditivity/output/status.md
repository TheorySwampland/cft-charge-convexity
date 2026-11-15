# Weak charge superadditivity research status

The [specified conjecture](../input/93-cft-weak-charge-superadditivity.md) remains unresolved. The exploration began on 2026-11-15, and [ENTRY.md](../ENTRY.md) was reread in full on continuation. The strongest adverse mechanism now comes from explicit supersymmetric heavy-field matching in a local model whose conformal tip is unresolved. Leading full-supermultiplet forward positivity does not exclude it, while several polynomial and critical large-\(N\) calculations favor the conjecture. Neither a full-scope proof nor an admissible CFT counterexample has been obtained. Derived results remain pending external review; no priority or novelty claim is made.

## Target

For each fixed admissible unitary local CFT in integer dimension \(d\ge3\), with its specified faithful compact internal circle, determine whether some integer \(q_0>0\) satisfies

\[
\Delta_{\min}((m+n)q_0)\ge\Delta_{\min}(mq_0)+\Delta_{\min}(nq_0)
\quad\text{for every }m,n\ge1.
\]

The charge unit is unrestricted and theory-dependent. A finite set of violations, a family with unbounded onset, a fixed multi-charge ray, and an EFT without a CFT completion do not refute this statement.

## Result

| Result | Evidence and scope | Record |
| --- | --- | --- |
| Every integer charge sector is occupied | Graded locality and vacuum clustering make the product of separated charged insertions nonzero; the OPE and state–operator correspondence transfer it to the radial sector. Adjoints and faithful gcd-one normalization complete the subgroup argument. | [Charge support](../work/charge-support.md) |
| A valid lattice cannot lie above a finite asymptotic slope | Iterating superadditivity gives \(f(kq_0)\le Lkq_0\) whenever \(f(q)/q\to L\). A positive correction above that line on every lattice defeats every proposed unit. | [Finite-slope obstruction](../work/charge-support.md#finite-slope-obstruction) |
| Uniform asymptotic criteria settle all charge ratios conditionally | A leading power \(Aq^p\), \(p>1\), plus a finite expansion with remainder \(O(q^{p-1})\) suffices. Leading scaling alone does not: strictly increasing, even smoothly interpolated abstract sequences can violate every unit through unequal-charge pairs. | [Asymptotic criterion](../work/asymptotic-criterion.md) |
| Finite free scalar and spinor mixtures satisfy the conjecture | An arithmetic splitting proof establishes closure for fully superadditive factor spectra. For weights \(a_i\), a sufficient unit is \(\max(1,r-1)\operatorname{lcm}_i|a_i|\). Weak factor superadditivity alone has an abstract convolution obstruction. | [Product spectrum](../work/product-spectrum.md) |
| The zero constant term does not force a free moduli EFT | Within the cited three-dimensional projected calculation, scalar saturation is equivalent to \(M-A^2=I/4\). A curved cone can have precisely these quadratic data while retaining interactions. | [Moduli saturation](../work/moduli-saturation.md) |
| Leading forward scattering positivity does not settle the saturated sign | A four-derivative axio-dilaton EFT has forward matrix eigenvalues \(3,5,7,9\), while its helical energy is \(Q/2+3\pi^2/(2Q)+o(Q^{-1})\). A completed CFT with that exact minimized asymptotic would refute every unit; no such completion is established. | [Forward positivity obstruction](../work/moduli-saturation.md#four-derivative-axio-dilaton-example) |
| The adverse sign also passes the leading crossing-compatible dispersive test | Explicit positive spectral decompositions exist. A second adverse coefficient choice admits a scalar-source sum of squares in one vacuum. However, conformally covariant heavy-scalar tree exchange and a simple neutral-scalar loop generate the favorable sign after matching, while minimal heavy-vector exchange contributes no four-derivative term. | [Completion constraint](../work/positivity-completion.md) |
| Formal minimal superconformal symmetry and leading full-supermultiplet forward positivity do not select the sign | The compensated superspace construction spans the bosonic coefficients. Ward identities and locality fix the local forward partner matrix from its scalar block; explicit healthy supersymmetric pole exchanges realize adverse coefficients, including an interior example. This matches one-vacuum coefficients and does not supply nonlinear conformal or CFT completion. | [Supersymmetry constraint](../work/supersymmetry-constraint.md), [full forward test](../work/superamplitude-positivity.md) |
| Explicit local heavy-loop matching can produce the adverse sign | The nonpolynomial real superpotential \(W=g\operatorname{Im}[(\Phi^3/|\Phi|)\overline\Psi^{\,2}]\), with compact charges \((2,3)\), gives \(+5\pi/(512gQ)\) at one loop on the even-charge branch. Its apex, beta functions, exact branch dominance, and CFT spectrum remain unestablished. | [Massive-sector matching](../work/massive-sector-matching.md), [fermion determinant](../work/rotating-fermion.md) |
| Canonical polynomial blocks and a conditional critical extension favor superadditivity | Rotating scalar pairs have a negative-square inverse-mass formula. The canonical polynomial supersymmetric block has a nonpositive combined coefficient. A direct three-dimensional large-\(N\) saddle of the Wess–Zumino extension gives \(b=-N^2\sqrt{1+r}/(48r)<0\), conditional on a finite-\(N\) critical theory with fixed \(r>0\). | [Massive-sector matching](../work/massive-sector-matching.md), [critical continuation](../work/wess-zumino-continuation.md) |
| A curved-cone oscillator realizes the adverse spectral mechanism exactly | For a specified quantum-mechanical Laplace–Beltrami Hamiltonian, comparison bounds prove \(f(q)>\omega q\) for \(q\ge2\) and \(f(q)=\omega q+O(q^{-1})\). This is a quantum-mechanical model, not a CFT spectrum calculation. | [Cone spectrum](../work/cone-spectrum.md) |
| A concrete four-field Wess–Zumino candidate isolates the saturated regime | Three real interacting one-loop \(4-\epsilon\) roots have a two-modulus branch. A symmetry-preserving relevant deformation of a supported \(d=3\), \(\mathcal N=2\) parent reaches the same four-field symmetry class. Its infrared endpoint and inverse-charge coefficient remain unestablished. | [Wess–Zumino candidate](../work/wess-zumino-candidate.md), [continuation](../work/wess-zumino-continuation.md) |
| Saturation permits irrational charge allocation | A smooth deformed \(S^3\) cone has a unique irrational projected allocation and saturated scalar quadratic data. Its integer-constrained classical energy is strictly above its linear asymptote by at most \(O(Q^{-3})\). This is not a quantum spectrum. A general smooth classical lemma suppresses quadratic rounding, and saturation requires cone dimension \(n\ge2r\) for \(r\) broken commuting circles. | [Irrational allocation](../work/irrational-allocation.md) |
| Further exact criteria identify missing full-spectrum information | A normalized charged spectral moment bounds the ground-energy increment, but no needed uniform moment bound is derived. A reduced finitely generated protected ring has an additive sublattice of its own; a global spectral lower bound is still needed to identify it with the complete minimum. | [Charge bridge](../work/charge-bridge.md), [protected tower](../work/protected-tower.md) |

The exact free example with scalar charges 2 and 5 also shows that adjacent-charge dimensions can decrease arbitrarily far out, despite all current Ward identities and positivity. Its charge-five lattice is exactly additive. Consequently a general proof cannot require eventual monotonicity at unit charge.

## Main obstruction

The axioms have supplied existence of charged operators, but no quantitative control connecting the ground energies at different charges. Known phase expansions give useful conditional results; the present work does not establish that those phases exhaust admissible CFTs.

In the asymptotically linear three-dimensional moduli regime, a strictly negative constant term is sufficient uniformly for all large charge pairs. The unresolved saturation case requires the first nonzero subleading coefficient. Leading forward dispersive constraints, now including the fermionic and mixed channels, and formal minimal superconformal symmetry do not exclude adverse coefficients. The positive nonpolynomial loop example moves the issue beyond arbitrary Wilson coefficients, but it still does not define the conformal vacuum or an exact minimized spectrum. Running cannot be ignored when extrapolating a weak-coupling matching calculation to arbitrarily large charge in one fixed theory.

The favorable polynomial-block and critical large-\(N\) results suggest looking for additional constraints from nonlinear conformal matching or global operator realization. They do not prove that every completion has the same sign. Irrational charge allocation remains possible at scalar saturation, but its classical rounding cost can be subleading to quantum terms and cannot be substituted for them.

The cone oscillator gives an additional warning about this gap. Its exact result cannot be promoted to a field-theory result by retaining only spatial zero modes; other modes and curvature-dependent terms matter at the same order.

## Next direction

1. Establish a completion or obstruction for the winding-three massive sector. The [polynomial mass-mixing proposal](../work/polynomial-mass-chain.md) produces the same winding by a classical Schur complement, but requires a symmetry-closed RG calculation, a suitable cone angle, and full kinetic and determinant matching. Its cubic microscopic couplings are dimensionful in \(d=3\); substituting their UV large-charge limit for an IR CFT would be invalid.
2. Extend the favorable canonical massive-pair result to a general symmetry-compatible matrix sector, or find where that extension fails. Non-forward and higher-point constraints may add information; repeating the completed leading forward supermultiplet test will not.
3. The original four-field endpoint remains interesting as a possible non-BPS saturated example, but its natural critical large-\(N\) extension currently favors the conjecture. Computing the strictly three-dimensional \(1/N\) beta function that selects \(r\) would turn the conditional saddle into stronger evidence about actual fixed theories.
4. Seek a uniform lower bound on the normalized charged spectral moment in [charge-bridge.md](../work/charge-bridge.md). Even a successful leading-order relation between charge residues would still need a sign argument for the subleading superadditivity defect.

Literal infinite tensor products cannot assemble a counterexample: infinitely many independent dimension-\(d\) stress-tensor states violate the finite-spectrum assumption. Classical cone sigma-model actions and planar conformal manifolds likewise do not by themselves meet the complete fixed-theory requirement.

## Reproduction and continuation

The algebraic cone check is [cone-spectrum.py](../work/cone-spectrum.py). From this research unit, run `uv run --with sympy work/cone-spectrum.py`. It verifies the angular residual identity and exact first-order eigenvalue coefficient; the global sign follows from the comparison proof in the accompanying note. This command passed on 2026-11-15.

The candidate calculation is [wess_zumino_candidate.py](../work/wess_zumino_candidate.py), with dependencies declared in its script metadata. From this research unit, run `uv run work/wess_zumino_candidate.py`. It derives the beta contractions, fixed-point roots, linearized stability, anomalous dimensions, Hessian and classical relaxation formula. The script was executed successfully during the 2026-11-15 exploration; it does not establish continuation to three dimensions.

The continuation added three successfully executed symbolic calculations: `uv run work/rotating-fermion.py`, `uv run work/massive_sector_matching.py`, and `uv run work/wess_zumino_extension.py`. They reproduce the displayed asymptotic coefficients, integral primitives, factorizations, and closed beta contractions. Their scope is the corresponding calculations, not a full CFT consistency test.

The supplied version-locked papers remain reference material under [input/README.md](../input/README.md). Additional literature used by individual routes is linked at the relevant claim. The initial web search did not identify a full-scope resolution, but it was not an exhaustive literature audit. Continuation should read the full entry again, use this status and the route notes, and advance the unresolved routes without rechecking unchanged calculations absent a concrete concern.
