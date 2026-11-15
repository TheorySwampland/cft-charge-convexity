# Protected residue tower and exponentially small corrections

Status: an exact superconformal descendant construction and a constraint on one proposed realization of the [product-tail obstruction](product-tail-obstruction.md). Negative residue offsets and a cancellation against a finite impurity can occur in an admissible free CFT. In the simplest supersymmetric realization those offsets come from exact short-multiplet towers, so they cannot acquire the oscillating correction used in the abstract counterexample. This does not exclude another unprotected realization or settle the full charge minimum.

## Exact descendant tower

Consider a three-dimensional \(\mathcal N=2\) SCFT with a nonnilpotent scalar chiral-ring element \(\mathcal O\), of dimension \(\delta>0\). Its nonzero powers are chiral primaries of dimension \(n\delta\). Let the specified faithful compact circle have integer charge \(a>0\) on \(\mathcal O\), and integer charge \(b\) on the two components of the nonannihilating Poincaré supercharge \(\mathscr Q_\alpha\). This allows a closed combination of flavor and R-symmetry generators; it does not assume that every exact R-direction is closed.

The superconformal algebra gives

\[
[D,\mathscr Q_\alpha]=\frac12\mathscr Q_\alpha,
\qquad [Q,\mathscr Q_\alpha]=b\mathscr Q_\alpha.
\]

Consequently, the nonnull components at levels \(j=0,1,2\) have exact data

\[
q_{n,j}=na+jb,\qquad
E_{n,j}=n\delta+\frac j2.
\]

For sufficiently large \(n\), all three levels are present in the ordinary chiral multiplet. The extra top-component null at the free-chiral bound can affect a first power, but not arbitrarily high nonzero powers. The charge and shortening convention is the standard one with \(R(\mathscr Q)=-1\), \(\Delta(\mathscr Q)=1/2\). [Córdova–Dumitrescu–Intriligator, sections 2.1.2, 4.2, and 5.4.2](https://arxiv.org/html/1612.00809#S2.SS1.SSS2)

Writing \(s=\delta/a\) yields exact affine towers on the corresponding residue classes:

\[
\boxed{E_{n,j}=s q_{n,j}+j\left(\frac12-sb\right).}
\]

Thus a negative residue intercept is compatible with a protected scalar carrier whenever \(sb>1/2\). It arises from changing the chosen internal charge by a supercharge, not from an anomalous dimension of the carrier. The two components at level one have spin one half; the top component has spin zero. Minimization in the problem includes both parities and all spins.

These are exact operator energies, not an assertion that these operators minimize their charge sectors. Other primaries can lie below them. Whenever they do provide the relevant impurity branches, however, a term such as \(e^{-q}\cos(\theta q)\) cannot shift their energies while preserving the same short multiplets and nonzero ring powers. The commutators fix the dimensions at finite charge, independently of an asymptotic expansion.

The same construction applies in four-dimensional \(\mathcal N=1\) theories with their two nonannihilating chiral supercharges, assuming nonzero chiral powers. Only the relation between the superconformal R-charge and \(\delta\), and the free-chiral threshold, changes. The conclusion follows from the displayed commutators rather than an extrapolation between dimensions.

## Free balanced threshold

The free example in [product tail](product-tail.md) admits this supersymmetric interpretation. A free three-dimensional chiral multiplet has scalar \(\phi\) of \((F,R)=(1,1/2)\) and fermion \(\psi\) of \((F,R)=(1,-1/2)\). Choose the compact internal generator

\[
Q=5F-4R.
\]

Its charges on \(\phi,\psi\) are \(3,7\), respectively, and on the nonannihilating supercharge are \(4\). The local component charges are integers with gcd one. Here \(a=3\), \(b=4\), \(\delta=1/2\), so the exact towers are

\[
E_{n,j}=\frac{q_{n,j}}6-\frac j6,
\qquad j=0,1,2.
\]

For sufficiently large charge they are also the exact residue minima. In oscillator language, the two lowest positive-charge fermion modes each have grand energy \(1-7/6=-1/6\) relative to the scalar line. Every higher positive-charge fermion mode has grand energy at least \(5/6\); every antiparticle has positive grand energy. Filling zero, one, or two lowest modes supplies the three residues modulo three. Thus

\[
f_1(q)=\frac q6-\frac r6,
\qquad q\equiv r\pmod3,\quad r=0,1,2,
\]

once the remaining scalar occupation is nonnegative. The charge-three lattice itself is exactly additive at every positive multiple.

Now add an independent free complex scalar \(\chi\) of charge two and dimension \(1/2\). Relative to slope \(1/6\), each \(\chi\) quantum costs \(1/6\). At charges divisible by three, a lowest fermion together with one \(\chi\) has total charge nine and energy \(3/2\), exactly on that line. Two such impurities also have zero offset. The residue condition forces the number of \(\chi\) quanta to equal the number of negative-grand-energy fermions modulo three; any extra modes have positive cost. Consequently the complete free product still has

\[
f_{\rm product}(3n)=\frac n2
\]

for every positive \(n\). This is a physical instance of exact cancellation of a negative residue offset by a steeper factor. It is not the oscillating example.

At this free point the descendant protection is stronger than vanishing of all inverse-charge coefficients. In addition, a scalar saturating the three-dimensional unitarity bound is free, so preserving that scalar dimension while introducing a charge-dependent interaction with an impurity does not give a deformation of this example. A possible interacting realization would need a different carrier or a different, unprotected branch.

## What known exponential corrections establish

Exponentially small large-charge corrections are not intrinsically incompatible with CFT. For example, the large-\(N\), large-charge \(O(2N)\) calculation relates corrections to worldline propagation around sphere geodesics. That controlled limit does not construct the required fixed-theory, asymptotically linear oscillating residue spectrum. [Dondi–Kalogerakis–Orlando–Reffert, sections 2–3](https://arxiv.org/html/2102.12488#S2)

There is also a distinct observable issue. The exponentially small terms computed for four-dimensional \(\mathcal N=2\) SQCD chiral operators correct their correlation-function normalization. The operator dimensions remain fixed by the chiral charge. Those results cannot be inserted as corrections to \(\Delta_{\min}(q)\) or to the protected descendant energies above. [Hellerman, sections 2–3](https://arxiv.org/html/2103.09312#S2)

The product obstruction therefore identifies a precise open construction problem: obtain an unprotected charge-residue energy with an exactly balanced constant, no earlier nonzero inverse-power defect that fixes the sign, and suitable exponentially small variations in one fixed admissible CFT. Existing protected towers and known chiral correlator exponentials do not provide that construction.

The later [beta-deformed CFT analogue](product-nonperturbative-cft.md) does exhibit oscillating wrapping effects in unprotected energies, including descendants of unprotected impurity multiplets. Its planar limit and finite-rank mass and operator-mixing problems prevent importing it as the required fixed-CFT residue minimum. The distinction from the exactly protected towers above is essential.
