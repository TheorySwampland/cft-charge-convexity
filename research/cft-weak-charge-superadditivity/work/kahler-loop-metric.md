# Heavy chiral pair: one-loop metric and conformal matching

Status: the one-loop two-derivative threshold and its scope are fixed below. The calculation is a local matching calculation, not a construction of a complete SCFT or a counterexample. The exact cylinder determinant and its finite constant are handled separately. No independent recheck of the existing cone or fluctuation calculation is included.

## Pair threshold

Consider canonical heavy chiral multiplets $H_\pm$ with

\[
K=K_{\rm light}+\bar H_+H_++\bar H_-H_- ,
\qquad W=M(z)H_+H_-.
\]

Here $M$ is holomorphic, nonzero on the matching patch, and treated as a background light superfield. The derivative expansion requires background momenta, curvature scales, and auxiliary-induced splittings to be small compared with $|M|$. The heavy-field superpotential Hessian is

\[
\mathcal M=\begin{pmatrix}0&M\\M&0\end{pmatrix},
\qquad \mathcal M^\dagger\mathcal M=|M|^2\mathbf1_2.
\]

The chiral contribution to the one-loop Kähler potential is

\[
K_1=-\frac1{32\pi^2}\operatorname{Tr}
\left[\mathcal M^\dagger\mathcal M
\left(\log\frac{\mathcal M^\dagger\mathcal M}{\mu_{\rm RG}^2}-1\right)\right]
+\text{finite local counterterm}.
\]

This follows from the chiral part of Grisaru–Roček–von Unge's equation (3.5); their factor $e$ inside the logarithm corresponds to the displayed $-1$, which they explicitly identify as removable by finite renormalization. [Effective Kähler Potentials](https://arxiv.org/html/hep-th/9605149#S3)

For the pair, writing $s=|M|^2$ gives

\[
K_1=-\frac{s}{16\pi^2}
\left(\log\frac{s}{\mu_{\rm RG}^2}-1\right)+\kappa_{\rm fin}s.
\tag{1}
\]

The multiplicity is two chiral multiplets, not one. Since $M$ is holomorphic,

\[
\boxed{\delta g_{a\bar b}
=-\frac{\partial_aM\,\partial_{\bar b}\bar M}{16\pi^2}
\left(\log\frac{|M|^2}{\mu_{\rm RG}^2}+1\right)
+\kappa_{\rm fin}\partial_aM\,\partial_{\bar b}\bar M.}
\tag{2}
\]

The constant in parentheses is scheme dependent; the logarithmic coefficient is fixed. Equation (2) follows by differentiating (1): for a function $f(s)$, the relevant coefficient is $f'(s)+sf''(s)$. In particular, simply copying the logarithm in $K_1$ into the metric misses this derivative.

For $M=gX$ with a locally canonical light coordinate, equation (2) becomes

\[
\delta g_{X\bar X}
=-\frac{|g|^2}{16\pi^2}
\left(\log\frac{|gX|^2}{\mu_{\rm RG}^2}+1\right)
+\kappa_{\rm fin}|g|^2.
\]

On a fixed-radius phase profile $M=m e^{i\omega t}$, the flat-space kinetic contribution is $\delta g_{M\bar M}m^2\omega^2$. This identifies the kinetic threshold to be included when interpreting a cylinder determinant. It does not specify all curved-background terms: those must be matched in the same regulator and background-supergravity convention as the determinant.

## Homogeneity obstruction

Suppose the local cone homothety gives $M$ weight one. At fixed renormalization scale, equation (1) obeys

\[
K_1(\lambda M,\lambda\bar M)
=\lambda^2K_1(M,\bar M)
-\frac{\lambda^2|M|^2}{8\pi^2}\log\lambda.
\tag{3}
\]

The last term is not a Kähler transformation: its mixed derivative is nonzero. A finite constant multiple of $|M|^2$ cannot remove it. Equivalently,

\[
\mu_{\rm RG}\frac{\partial K_1}{\partial\mu_{\rm RG}}
=\frac{|M|^2}{8\pi^2}.
\]

Thus a canonical light cone plus this single pair threshold is not already an exact fixed-point cone metric. Full matching must include the remaining thresholds, running or anomalous dimensions, and the physical cone coordinates. Choosing the subtraction scale proportional to the modulus moves the logarithm into running couplings; it does not by itself establish a conformal completion.

This matters for large charge. If $|M|$ grows with the cone radius, (1) contains a term of size $\rho^2\log\rho$. It belongs to leading two-derivative matching, before an order-$Q^0$ four-derivative term is interpreted. One cannot keep a favorable finite four-derivative contribution, discard this metric correction, and assume the original exactly saturated cone persists. At fixed nonzero weak coupling, arbitrarily large logarithms also exceed a fixed-order perturbative approximation unless a suitable fixed-point or renormalization-group treatment is supplied.

## Global operator obstruction

If a weight-one coordinate $X$ is a globally defined gauge-invariant scalar chiral primary of a unitary four-dimensional SCFT, then $\Delta_X=1$ saturates the scalar unitarity bound. Its Laplacian descendant is null, and supersymmetry places it in a free chiral multiplet. The scalar statement is reviewed explicitly in Córdova–Dumitrescu–Intriligator, equation (5.26). [Multiplets of Superconformal Symmetry in Diverse Dimensions](https://arxiv.org/html/1612.00809#S5.SS2)

A genuine coupling $gXH_+H_-$ is incompatible with this free decoupled multiplet at a fixed point. In a superspace Lagrangian the interacting equation would identify the free null descendant of $\bar X$ with $gH_+H_-$. A nonzero physical interaction therefore requires leaving the free-multiplet shortening condition; a formally nonzero but redundant coupling is not an interacting counterexample. In the all-singlet cubic model, marginality and the individual scalar bounds are even more restrictive: $\Delta_X+\Delta_{H_+}+\Delta_{H_-}=3$ with each dimension at least one forces all three multiplets to the free bound.

This obstruction applies to genuine local gauge-invariant primaries. It does not apply directly to a gauge-covariant Higgs coordinate, a local branch of a mass eigenvalue, or a local holomorphic coordinate such as a root of a higher-dimensional gauge-invariant modulus. Such objects can have local cone weight one without defining dimension-one local operators of the full CFT. A gauge-theory realization remains possible in principle, but its complete spectrum and matching contributions must then be included. The isolated pair determinant is not that realization.

## Anomaly convention

For two free chiral multiplets, in the standard normalization

\[
\langle T^\mu{}_{\mu}\rangle
=\frac{c_{\rm std}W^2-a_{\rm std}E_4}{16\pi^2}+\cdots,
\qquad
\Delta a_{\rm std}=\frac1{24},\quad
\Delta c_{\rm std}=\frac1{12}.
\]

The free-multiplet coefficients follow from the field-counting formulas in Gubser's equations (5)–(7). [Einstein Manifolds and Conformal Field Theories](https://arxiv.org/html/hep-th/9807164)

Bobev–Elvang–Olson absorb $16\pi^2$ into their anomaly coefficients, so the corresponding values are $\Delta a_{\rm BEO}=1/(384\pi^2)$ and $\Delta c_{\rm BEO}=1/(192\pi^2)$. Their anomaly-action representative, evaluated on the unit ordinary cylinder with constant dilaton, phase $\beta=-\omega t$, and background R connection zero, gives

\[
\mathcal L_{4,\rm anom}
=-4\Delta a_{\rm BEO}\left(\omega^2+\frac{\omega^4}{2}\right),
\qquad
\int_{S^3}\mathcal L_{4,\rm anom}
=-\frac{2\omega^2+\omega^4}{96}.
\tag{4}
\]

The evaluation uses their curvature–axion completion, not only the flat quartic term. [Equations (1.2) and (4.2)](https://arxiv.org/html/1312.2925#S4)

Equation (4) is not the entire off-shell determinant prediction. For example, with $\mathscr P$ the conformal chiral projector, the independently superconformal invariant

\[
b\left[\left|\frac{\mathscr P\bar M}{M}\right|^2\right]_D
\]

has, at zero matter auxiliary,

\[
\mathcal L_b
=b\frac{|(\Box-R/6)M|^2}{|M|^2}
=b(\omega^2-1)^2.
\tag{5}
\]

The projected field $\mathscr P\bar M/M$ is chiral of weight one, so its norm has an ordinary superconformal D-density. Equation (5) is also the type of completion obtained in the preceding healthy heavy-field tree calculation. It vanishes for the Reeb frequency $|\omega|=1$ and for an on-shell flat compensator, yet changes the off-shell cylinder polynomial. Its one-loop coefficient is not determined here.

At $\omega=1$, minus the integrated value in (4) is $1/32=3\Delta a_{\rm std}/4$, equal to the ordinary vacuum-Casimir difference in the scheme with vanishing $\Box R$ anomaly. Ordinary vacuum energies and supersymmetric-index Casimir energies must not be interchanged; the former obey $E_0=3(a-b_{\Box R}/2)/4$ on the unit cylinder. [Assel et al., equation (1.6)](https://arxiv.org/html/1503.05537#S1)

The remaining task is to match the full determinant, including its two-derivative threshold and independent four-derivative coefficient, within an actual fixed-point theory. None of the formulas above determines the sign of the complete vacuum-subtracted large-charge constant by itself.
