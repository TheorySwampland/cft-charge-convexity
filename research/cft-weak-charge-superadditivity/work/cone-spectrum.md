# Curved cone quantum mechanics above its asymptotic charge line

Status: derived quantum-mechanical example, pending external review. This is not a counterexample to the CFT problem. It isolates a mechanism that survives the free quadratic spectrum of a charged orbit, and shows why a zero-mode calculation cannot by itself close the saturated moduli-space case.

## Construction

Let the three-dimensional target cone have metric

\[
ds_C^2=d\rho^2+\rho^2\bigl(dx^2+F_\varepsilon(x)d\theta^2\bigr),\qquad
F_\varepsilon(x)=\cos^2x\bigl(1+\varepsilon\sin^4x\cos^2x\bigr),
\]

where \(-\pi/2\le x\le\pi/2\), \(\theta\sim\theta+2\pi\), and \(-1<\varepsilon<0\). The base is a smooth compact sphere: near either pole the metric has the standard polar behavior. Its circle inertia has its unique maximum at \(x=0\), with \(F_\varepsilon(0)=1\) and \(F_\varepsilon''(0)=-2\), independent of \(\varepsilon\). The deformation first appears at order \(x^4\). The cone is flat when \(\varepsilon=0\), and curved otherwise.

Define the quantum-mechanical Hamiltonian explicitly by Friedrichs quantization,

\[
H_\varepsilon=-\tfrac12\Delta_C+\tfrac12\omega^2\rho^2,\qquad \omega>0.
\]

No additional target-curvature potential is included. The compact internal circle acts by translation of \(\theta\), and every integer charge occurs. This Hamiltonian is a specific quantum-mechanical model; it is not asserted to be the exact Hamiltonian obtained by reducing a quantum field theory.

Let \(\lambda_q\) be the lowest eigenvalue of the positive base Laplacian in charge \(q\ge1\). Separation of the radial oscillator gives

\[
E_q=\omega\left(1+\sqrt{\lambda_q+\tfrac14}\right),\qquad
E_0=\tfrac32\omega,
\]

and therefore the charged excitation energy is

\[
f(q)=E_q-E_0=\omega\left(\sqrt{\lambda_q+\tfrac14}-\tfrac12\right).
\]

For the round base, \(\lambda_q=q(q+1)\) and \(f(q)=\omega q\).

## Exact comparison

The charge-\(q\) angular operator and a useful positive trial function are

\[
L_{\varepsilon,q}=-\frac1{\sqrt{F_\varepsilon}}\partial_x\sqrt{F_\varepsilon}\partial_x+\frac{q^2}{F_\varepsilon},
\qquad u_0(x)=\cos^q x.
\]

Writing \(t=\sin x\), direct differentiation gives

\[
\frac{(L_{\varepsilon,q}-q(q+1))u_0}{u_0}
=V_q(x)
=\frac{\varepsilon q t^4(2-q-3t^2)}{1+\varepsilon t^4(1-t^2)}.
\]

For \(q\ge2\) and \(-1<\varepsilon<0\), this is nonnegative and positive on an open set. The ground-state transform, with \(u=u_0v\), gives

\[
\langle u,(L_{\varepsilon,q}-q(q+1))u\rangle
=\int dx\,\sqrt{F_\varepsilon}\,u_0^2\left(|v'|^2+V_q|v|^2\right).
\]

Boundary terms vanish for regular charge-\(q\) sections at the poles. Positivity and attainment of the principal eigenvalue imply the strict bound

\[
\lambda_q>q(q+1),\qquad q\ge2.
\]

The same trial function also supplies a uniform upper bound. Set \(\delta=|\varepsilon|<1\). Since

\[
V_q\le\frac{\delta q(q+1)t^4}{1-\delta},\qquad
\frac{\int_{-1}^1t^4(1-t^2)^qdt}{\int_{-1}^1(1-t^2)^qdt}
=\frac{3}{4(q+3/2)(q+5/2)},
\]

comparison of the deformed and round measures gives

\[
0<\lambda_q-q(q+1)
\le\frac{3\delta q(q+1)}{4(1-\delta)^{3/2}(q+3/2)(q+5/2)}
\le\frac{3\delta}{4(1-\delta)^{3/2}}.
\]

Consequently

\[
f(q)>\omega q\quad(q\ge2),\qquad f(q)=\omega q+O(q^{-1}).
\]

The [finite-slope obstruction](charge-support.md) now excludes every superadditive charge sublattice in this quantum mechanics. For any proposed unit \(q_0\), choose a multiple \(kq_0\ge2\). Superadditivity on that lattice would imply \(f(kq_0)/(kq_0)\le\omega\), contradicting the strict inequality above. This conclusion is exact at fixed negative \(\varepsilon\); it does not depend on exchanging small-deformation and large-charge limits.

## Perturbative coefficient

The derivative of the angular eigenvalue at the round metric can also be evaluated exactly. The Rayleigh quotient, including its changing measure, yields

\[
\lambda_q'(0)
=-\frac{q(2q+1)}2\left\langle\sin^4x\cos^2x\right\rangle_0
=-\frac{3q(2q+1)(q+1)}{8(q+3/2)(q+5/2)(q+7/2)},
\]

where the round probability measure is proportional to \(\cos^{2q+1}x\,dx\). Hence

\[
\left.\partial_\varepsilon f(q)\right|_0
=-\frac{3\omega q(q+1)}{8(q+3/2)(q+5/2)(q+7/2)}
=-\frac{3\omega}{8q}+O(q^{-2}).
\]

The algebra and large-charge limits are checked by [cone-spectrum.py](cone-spectrum.py), run from the unit with `uv run --with sympy work/cone-spectrum.py`. The sign at finite negative deformation follows from the preceding comparison proof, not this perturbative check.

## CFT limitation and next direction

The metric was suggested by the saturated quadratic analysis in [moduli-saturation.md](moduli-saturation.md). It obeys the geometric requirements of a classical bosonic conformal cone sigma model and preserves the quadratic fluctuation data of the round example. Those facts do not construct an admissible CFT. Spatial field modes, fermions, higher-derivative Wilson coefficients, curvature-dependent quantization terms, and UV consistency can all affect the field-theory charge energy at the order relevant here.

In particular, the oscillator's finite constant is removed by its own vacuum subtraction; the full field-theory one-loop coefficient is a regulated sum over all spatial modes. The coefficient calculated above must not be substituted for the CFT coefficient of \(1/q\). A productive continuation would either realize such a saturated but interacting cone in a complete finite-rank CFT and compute its full correction, or identify a UV constraint that excludes the dangerous correction despite the unchanged quadratic spectrum.
