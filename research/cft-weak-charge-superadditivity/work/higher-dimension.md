# Higher-dimensional moduli coefficients and the remaining CFT scope

Status: a conditional four-dimensional logarithmic sign theorem and a six-dimensional coefficient formula, 2026-11-15; pending external review. No admissible higher-dimensional counterexample or full-scope proof has been obtained.

The four-dimensional scalar logarithm is nonpositive even when gyroscopic mixing prevents diagonalizing the mass and rotation matrices together. This extends the directly relativistic-mode calculation to the general finite scalar quadratic system. In dimensions five and six, higher-derivative classical terms ordinarily precede the Casimir contribution, so the sign of the latter alone cannot decide weak superadditivity.

## Quadratic system

Use a canonically normalized real scalar fluctuation vector with antisymmetric matrix \(A\) and symmetric matrix \(M\), in the conventions of [the supplied projected-moduli analysis](../input/arxiv-2607.28726v1/source/draft.tex). For a spatial Laplacian eigenvalue \(\lambda\), its equations are

\[
\ddot X+2A\dot X+(\lambda I+M)X=0,
\]

and its Hamiltonian is

\[
H=\frac12(P-AX)^T(P-AX)+\frac12X^T(\lambda I+M)X.
\]

The projected saddle has \(M\ge0\) in the setting of that source. The large-frequency algebra below only needs a stable sufficiently high harmonic and real symmetric \(M\); it does not assume \([A,M]=0\).

For \(S^{d-1}\), define

\[
n=\ell+\frac{d-2}{2},\qquad
B=M-A^2-\frac{(d-2)^2}{4}I,
\]

so the canonical first-order dynamical matrix, after rescaling \(P\) by \(n\), is

\[
\frac{D_n}{n}=
\begin{pmatrix}-A/n&I\\-I-B/n^2&-A/n\end{pmatrix}.
\]

For a stable harmonic, its eigenvalues are \(\pm i\omega_j(n)\). Consequently

\[
\sum_j\omega_j(n)=\frac12\operatorname{Tr}\sqrt{-D_n^2},
\]

where the trace is over the doubled phase space and the positive square-root branch is understood. This identity permits a trace expansion without solving the individual dispersion relations.

## Noncommuting high-frequency expansion

Put \(\varepsilon=1/n\). The squared matrix is

\[
-\frac{D_n^2}{n^2}=I+\varepsilon K_1+\varepsilon^2K_2+\varepsilon^3K_3,
\]

with

\[
K_1=\begin{pmatrix}0&2A\\-2A&0\end{pmatrix},\quad
K_2=\begin{pmatrix}B-A^2&0\\0&B-A^2\end{pmatrix},\quad
K_3=\begin{pmatrix}0&0\\-(AB+BA)&0\end{pmatrix}.
\]

The ordinary binomial series in the single matrix \(\varepsilon K_1+\varepsilon^2K_2+\varepsilon^3K_3\) is valid near the identity. Its coefficients must retain all ordered products of the \(K_i\). Cyclicity of the trace then gives

\[
\boxed{
\sum_{j=1}^{r}\omega_j(n)
=rn+\frac{\operatorname{tr}B}{2n}
-\frac{\operatorname{tr}B^2}{8n^3}
+\frac{2\operatorname{tr}B^3-\operatorname{tr}[A,B]^2}{32n^5}
+O(n^{-7}).}
\]

For example, the order-\(\varepsilon^4\) trace combines

\[
-\frac18\operatorname{Tr}(2K_1K_3+K_2^2)
+\frac3{16}\operatorname{Tr}(K_1^2K_2)
-\frac5{128}\operatorname{Tr}K_1^4.
\]

The \(\operatorname{tr}A^4\) and \(\operatorname{tr}(A^2B)\) terms cancel, leaving \(-\operatorname{tr}B^2/4\) before the overall factor one half. At the next order, the additional cyclic invariant is

\[
\operatorname{tr}(A^2B^2-ABAB)
=-\frac12\operatorname{tr}[A,B]^2.
\]

Because \(A^T=-A\) and \(B^T=B\), the commutator \([A,B]\) is symmetric and \(\operatorname{tr}[A,B]^2\ge0\). The first mixing correction beyond the reference relativistic sum therefore has the nonpositive sign at order \(n^{-5}\).

The formal cyclic-trace identities, including their ordering, are reproduced by [higher_dimension_log.py](higher_dimension_log.py). The script works with noncommuting words and exact rational coefficients; it does not test only commuting matrices or a finite numerical sample.

## Four-dimensional logarithm

On \(S^3\), \(n=\ell+1\), the scalar multiplicity is exactly \(n^2\), and \(B=M-A^2-I\). The one-loop zero-point sum therefore has the large-harmonic terms

\[
\frac12\sum_n n^2\sum_j\omega_j(n)
=\sum_n\left[
\frac r2n^3+\frac{\operatorname{tr}B}{4}n
-\frac{\operatorname{tr}B^2}{16n}+O(n^{-3})\right].
\]

After the local power divergences are matched, the coefficient of \(\log\Lambda\) is \(-\operatorname{tr}B^2/16\). The moduli EFT cutoff scales as \(\Lambda\propto Q^{1/2}\), as in [Cuomo–Rastelli–Sharon, Section 2, equation `eq_EFT_Casimir_result`](../input/arxiv-2406.19441v2/source/draft.tex). Hence the scalar contribution to the coefficient of \(\log Q\) is

\[
\boxed{\alpha_{\log}^{\rm scalar}
=-\frac1{32}\operatorname{tr}(M-A^2-I)^2\le0.}
\]

This conclusion does not require commuting mass and rotation matrices. It agrees with the source's relativistic special case and its example of one massless transverse scalar, for which \(A=0,M=0\) and the coefficient is \(-1/32\).

Within the source's derivatively coupled light-field EFT, fermion frequencies occur as \(\ell+3/2\pm\widetilde\mu\). Their chemical shifts cancel at high harmonic, so they do not add a charge-dependent logarithm; finitely many folded levels can instead change the constant term. The four-dimensional Abelian vector action is already Weyl invariant, so it likewise adds no charge-dependent logarithm. These are assumptions about this massless EFT content. An additional interacting IR sector or a different phase requires separate treatment.

### Saturation

The scalar logarithm vanishes if and only if

\[
M-A^2=I.
\]

This implies \([A,M]=0\) automatically. Under \(M\ge0\), each antisymmetric two-by-two block has rotation magnitude \(|\nu|\le1\) and frequencies \(n\pm\nu\); their sum is exactly \(2n\). Unpaired modes have frequency \(n\). Thus saturation fixes free-shift quadratic spectra, without implying absence of interactions or fixing the finite four-derivative Wilson coefficients.

### Exact uniform consequence of a controlled expansion

Suppose the exact projected minimum on an occupied sublattice obeys

\[
f(q)=a q-c\log q+r(q),\qquad c>0,\qquad |r(q)|\le C
\]

for every sufficiently large charge on that sublattice. For \(x\le y\),

\[
f(x+y)-f(x)-f(y)
\ge c\log\frac{xy}{x+y}-3C
\ge c\log\frac x2-3C.
\]

Consequently choosing a multiple of the sublattice generator above the expansion onset and above \(2\exp(3C/c)\) gives the exact inequality for every positive pair of its multiples. This controls arbitrarily unequal pairs. It converts a uniformly controlled negative logarithm into the target conclusion for that phase; no finite-charge enumeration is necessary.

The missing general step is establishing the displayed asymptotic for the exact minimized spectrum in every admissible theory. When the logarithm vanishes, an \(O(1)\) remainder does not determine the sign. In four dimensions a classical four-derivative term contributes precisely at order \(Q^0\), so the saturated case still requires matching information beyond the quadratic calculation.

## Six-dimensional logarithm

For \(S^5\), put \(n=\ell+2\). The scalar multiplicity is

\[
n_B(\ell)=\frac{n^2(n^2-1)}{12},\qquad B=M-A^2-4I.
\]

The coefficient of \(1/n\) in its zero-point sum follows from the same noncommuting expansion. Since \(\Lambda\propto Q^{1/4}\), the scalar logarithmic coefficient is

\[
\boxed{
\alpha_{\log}^{\rm scalar}
=\frac{2\operatorname{tr}B^3+4\operatorname{tr}B^2
-\operatorname{tr}[A,B]^2}{3072}.}
\]

Its sign is not fixed by \(M\ge0\). Already one relativistic scalar of mass squared \(m^2\) gives

\[
\alpha_{\log}^{\rm scalar}
=\frac{(m^2-4)^2(m^2-2)}{1536},
\]

which has either sign in the stable range. Gyroscopic noncommutation adds a nonpositive term but cannot remove all positive cases. This is a coefficient formula for a hypothetical admissible moduli EFT, not a CFT construction.

## Why a higher-dimensional Casimir sign is insufficient

For the standard homogeneous moduli saddle, a classical four-derivative correction scales as

\[
\delta\Delta_{4\partial}\sim Q^{1-2/(d-2)}.
\]

It is \(Q^0\) in four dimensions, \(Q^{1/3}\) in five dimensions and \(Q^{1/2}\) in six dimensions. In the latter two cases it precedes the one-loop constant or logarithm. Its sign, or its protected vanishing, must be established before interpreting a Casimir sign as the first nonadditive term of the exact spectrum.

For \(f(q)=a q+bq^\gamma+o(q^\gamma)\), \(0<\gamma<1\), a positive \(b\) violates every candidate charge unit through large equal pairs, whereas a negative \(b\) gives a favorable leading defect; uniform control is needed for the all-pair implication. The supplied paper's higher-dimensional bottom-up examples do not furnish a UV-complete theory fixing these earlier coefficients. No new complete higher-dimensional counterexample has been found in this route.

## Protected geometry and scope

Protected towers can establish exact additivity when a global superconformal lower bound for the chosen charge is saturated, as in [protected-tower.md](protected-tower.md). A generic flavor circle is not the exact superconformal R-generator. Holomorphic or hyperkähler coordinates alone therefore do not supply the needed lower bound on every local operator. The separate [Kähler flavor projection](kahler-flavor-projection.md) calculation examines this distinction geometrically.

The four-dimensional logarithmic theorem removes one possible obstruction in a controlled phase, and the six-dimensional formula identifies why its sign proof does not extend mechanically. Neither result classifies large-charge phases or covers all admissible CFTs in the problem.
