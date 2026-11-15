# Weak charge superadditivity research status

The [specified conjecture](../input/93-cft-weak-charge-superadditivity.md) remains unresolved. The exploration began on 2026-11-15 after reading [ENTRY.md](../ENTRY.md) in full. The results below narrow several proof routes and identify a concrete adverse EFT coefficient choice, but neither a full-scope proof nor an admissible CFT counterexample has been obtained. Derived results remain pending external review; no priority or novelty claim is made.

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
| Formal minimal superconformal symmetry does not select the sign | A compensated \(3d\ \mathcal N=1\) superspace construction independently spans the three bosonic four-derivative coefficients. The adverse tuple has a formal completion, but fermionic and mixed-channel positivity and a CFT realization have not been established. | [Supersymmetry constraint](../work/supersymmetry-constraint.md) |
| A curved-cone oscillator realizes the adverse spectral mechanism exactly | For a specified quantum-mechanical Laplace–Beltrami Hamiltonian, comparison bounds prove \(f(q)>\omega q\) for \(q\ge2\) and \(f(q)=\omega q+O(q^{-1})\). This is a quantum-mechanical model, not a CFT spectrum calculation. | [Cone spectrum](../work/cone-spectrum.md) |
| A concrete four-field Wess–Zumino candidate isolates the saturated regime | The one-loop \(4-\epsilon\) beta equations have three real interacting roots with a charged two-real-dimensional classical branch; two roots are attractive within the cubic coupling space. Persistence to a complete \(d=3\) CFT and its inverse-charge coefficient remain unestablished. | [Wess–Zumino candidate](../work/wess-zumino-candidate.md) |

The exact free example with scalar charges 2 and 5 also shows that adjacent-charge dimensions can decrease arbitrarily far out, despite all current Ward identities and positivity. Its charge-five lattice is exactly additive. Consequently a general proof cannot require eventual monotonicity at unit charge.

## Main obstruction

The axioms have supplied existence of charged operators, but no quantitative control connecting the ground energies at different charges. Known phase expansions give useful conditional results; the present work does not establish that those phases exhaust admissible CFTs.

In the asymptotically linear three-dimensional moduli regime, a strictly negative constant term is sufficient uniformly for all large charge pairs. The unresolved saturation case requires the first nonzero subleading coefficient. The explicit EFT coefficient choices show that the leading scalar forward dispersive constraints, including crossing, do not by themselves supply the needed sign. Formal minimal superconformal invariance also permits the adverse coefficients. A full CFT constraint must add information about the completion, or a completed theory must realize the adverse sign. The elementary massive-completion calculations favor the conjecture in their stated tree-level and simple scalar-loop settings; fermionic positivity and more general quantum completions remain open.

The cone oscillator gives an additional warning about this gap. Its exact result cannot be promoted to a field-theory result by retaining only spatial zero modes; other modes and curvature-dependent terms matter at the same order.

## Next direction

1. Compute the fermionic and mixed boson–fermion dispersive constraints of the formal supersymmetric completion. Non-forward or higher-point constraints and nonlinear conformal matching remain alternative routes. Distinguish a healthy massive exchange around a moduli vacuum from a complete CFT at the cone tip. Leading scalar forward crossing positivity and formal minimal supersymmetry have already been tested and do not suffice separately.
2. Develop the four-field candidate \(W=\kappa[uA^3/6+vA(X_1^2+X_2^2)/2+wAY^2/2]\), whose unequal-coupling fixed points obey \(12(w/v)^3+41(w/v)^2+42(w/v)+12=0\). It avoids tuning a generic cone merely to reach quadratic saturation. Establishing a finite-field-number \(d=3\) fixed point, quantum survival and dominance of the branch, and the full inverse-charge coefficient remain necessary. Its classical heavy-mode relaxation lowers energy and supplies no counterexample.
3. Seek a quantitative relation between different charge residues from mixed charged correlators. A useful result must permit the exact free-theory oscillation and still yield control after choosing a suitable sublattice.

Literal infinite tensor products cannot assemble a counterexample: infinitely many independent dimension-\(d\) stress-tensor states violate the finite-spectrum assumption. Classical cone sigma-model actions and planar conformal manifolds likewise do not by themselves meet the complete fixed-theory requirement.

## Reproduction and continuation

The algebraic cone check is [cone-spectrum.py](../work/cone-spectrum.py). From this research unit, run `uv run --with sympy work/cone-spectrum.py`. It verifies the angular residual identity and exact first-order eigenvalue coefficient; the global sign follows from the comparison proof in the accompanying note. This command passed on 2026-11-15.

The candidate calculation is [wess_zumino_candidate.py](../work/wess_zumino_candidate.py), with dependencies declared in its script metadata. From this research unit, run `uv run work/wess_zumino_candidate.py`. It derives the beta contractions, fixed-point roots, linearized stability, anomalous dimensions, Hessian and classical relaxation formula. The script was executed successfully during the 2026-11-15 exploration; it does not establish continuation to three dimensions.

The supplied version-locked papers remain reference material under [input/README.md](../input/README.md). Additional literature used by individual routes is linked at the relevant claim. The initial web search did not identify a full-scope resolution, but it was not an exhaustive literature audit. Continuation should read the full entry again, use this status and the route notes, and advance the unresolved routes without rechecking unchanged calculations absent a concrete concern.
