> Independent mathematical and physical static PASS within stated actual model/guard. No experiment, numerical run, hardware or all-weight inference.

# Independent physical scope audit: broad hard-annular log-row Mellin cofactor alias

**PASS, physical/model scope.** Reviewed *Positive exact log-weight alias for sufficiently broad hard-annular spectra* (SCIENCE_HARD_ANNULUS_BROAD_LOG_MELLIN_POSITIVE_ALIAS.md, 15,502 bytes at read). This receipt checks actual optical normalization, spectral support and Jacobians, physically positive compact source lifts and observation law. The separate mathematical review checks full transform algebra. No numerical integration, optical execution or data.

## 1. Actual normalized pupil and two algebraic nulls

One known concentric real amplitude annulus \(D_1-D_\rho\) has normalized incoherent transfer
\[
H_\rho(y)=\frac{A(y)-2C(y)}{1-\rho^2},\qquad
A(y)=H_c(y)+\rho^2H_c(y/\rho),\quad
C(y)=A_{1,\rho}(2y)/\pi.
\]
Here \(y=rs\) with real Fourier radius \(r\), and \(\rho\in(0,1)\) fixed. The numerator at zero is \(1-\rho^2\), so this is a unit-mass PSF at the declared admitted plane, not a pupil entrance throughput assertion. The clear inner and outer terms have their actual respective cutoffs \(\rho,1\); the actual cross area is \(\rho^2\) below \(l=(1-\rho)/2\), partial for \(l<y<u=(1+\rho)/2\), and zero beyond \(u\). Matching the actual summed-clear and actual cross integrals is sufficient for equality of the *one* hard-annular transfer. It does not assume that either component has its own observation channel.

The Mellin identities use physical nonnegative bounded compact-support overlap functions. In particular the physical chord derivative is \(-C'(y)=4(\pi y)^{-1}\sqrt{u^2-y^2}\sqrt{y^2-l^2}\) on the partial interval and zero elsewhere. Since \(l>0\), this is a bounded nonnegative integrable density; the zero values at the actual two edges and continuity of \(C\) forbid any extra edge atoms. Its integral is \(\rho^2\). The supplied moment integrals at arguments 2 and 4 correspond to disk area products and the centered difference of uniform disk points under displacement \(2y\), with polar measure factors \(8\pi^2\) and \(32\pi^2\). In particular these are overlap-area integrals of the transfer, not finite spatial-plane Airy intensity moments. The fixed positive normalization never invokes such intensity moments. No continued nonphysical extinction branch is used.

## 2. Log support, true spectral density and exact fields

For the bilateral Laplace variable \(p\) with kernel \(e^{-p x}\), the actual normalized inner-clear cutoff scale contributes \(\rho^{p+2j+2}\) to the Mellin transform factor. Its exponential part is the real shift \(x=-\log\rho>0\), not \(+\log\rho\). The cross derivative measure in the transform rows is the pushforward of \((-C'(y))y^{2j}dy\) by \(x=-\log y\), with support \([-\log u,-\log l]\). This pushforward already includes the appropriate change of variables as a measure. Cofactor convolution therefore has common support within \(J=[-\log u,-\log l-\log\rho]\). Polynomial-in-\(p\) factors are finite distribution derivatives in \(x\), not physical signed photon populations.

The transform coefficients have zero distribution mass at \(p=0\); a distribution primitive consequently has no constant tail outside this hull. Convolution with one ordinary smooth compact unit real bump yields **ordinary bounded signed smooth functions** supported in a translate of this hull thickened by the bump's support. Strict
\[
\log(U/L)>\log(u/(\rho l))
\]
provides genuine slack for that compact translate inside \((\log L,\log U)\). The compact support admission is strict, and no atoms or signed physical measure enter the final source. At equality or below this width the construction does not establish anything.

Returning to \(s=e^x\), the author uses \(f_j(s)=s^{2j-1}g_j(\log s)\). This is the correct actual Lebesgue coefficient: \(s^{-p-2j}f_j(s)ds=e^{-p x}g_j(x)dx\). The factor \(s^{-2j}\) is necessary because the optical radial multiplier is \(r^{2j}\) and the Mellin substitution is \(y=rs\). Subsequent division by the actual known positive \(q(s)\) in the conditional source perturbation converts a Lebesgue coefficient to a perturbation of *unit conditional distributions*, without changing the incident probability spectrum \(q(s)ds\).

The signed optical responses \(Y_A(r),Y_C(r)\) are genuine continuous real-radius integrals of physical clipped branches with compact upper support and bounded near zero. The Mellin transform along a line \(\Re p>0\) is the ordinary Fourier transform of an integrable log-radius-weighted response. Thus exact Mellin cancellation implies equality for every real optical radius by continuity; complex Mellin arguments do not represent measured complex-frequency intensities. Taking \(Y_A-2Y_C\) with the common actual normalization then gives equality for the actual single-pupil field.

## 3. Positive compact conditional sources and actual target

The physical perturbation uses only \(j=0,1,2\) and \(T=\partial_1^2-\partial_2^2\), hence spatial derivatives of order at most six in one fixed smooth compact real radial bump. All spatial derivatives are supported inside an existing strictly positive radial density reserve. The spectral coefficients are bounded on their compact interior support and \(q\) has a positive floor there. For sufficiently small fixed positive amplitude, both actual conditional densities are nonnegative, each has unit mass and zero center, and each lies in the same compact spatial support. All of these facts follow by compact integration by parts and the stated strict reserve. The potentially high spectral distribution orders in the intermediate argument are already smoothed and do not increase spatial support or derivative order in this lift. No assumption of per-color radiality is appropriate.

In Fourier convention \(e^{-ik\cdot x}\), the actual difference factors as
\[
2\epsilon\widehat{T\chi}(k)
 \int H_\rho(|k|s)\sum_{j=0}^{2}|k|^{2j} f_j(s)ds=0 .
\]
The q-normalization is exact. This gives identical whole optical intensities and therefore identical actual per-incident registered square HIT and true MISS probabilities at every pose, including within any common allowed square-pose acquisition policy. An independently supplied identical source-independent point law cannot distinguish the pair; an additional source spectral mark is not covered.

For the zeroth spectral coefficient, differentiating its \(p\)-transform at zero reads minus the log moment, and zero DC mass makes the reference unit \(s_{\rm ref}\) immaterial. The certified nonzero pair contraction in the donor is \(72\rho^2(1-\rho^2)(1-\rho^4)\). Compact integration by parts leaves only \(j=0\) against quadratic tests, and the spin difference is \(4\epsilon\int \log(s/s_{\rm ref}) f_0(s)ds\,\operatorname{diag}(1,-1)\). Both conditional and selected centers remain zero, so adding a constant and normalizing a nonnegative selected weight of known positive mass really gives distinct selected covariance tensors, not a difference due to changing spectral normalization or center. Adequate strict positive tensor and support reserve permits determinant-one inverse stretch into an intrinsically isotropic selected aggregate if that is the shear model. It is not a universal per-color intrinsic-isotropy theorem. The separate dipole version varies conditional centers, preserves the unweighted incident aggregate center by \(\int f_0=0\), and identifies the corresponding first-vector counterexample only within that variable-centroid prior.

## 4. Limits

The physical conclusion is the new **sufficient** broad ambiguity guard \(U/L>u/(\rho l)\) under the broad known-pupil, unit-efficiency, zero-displacement, known incident spectrum and common compact positivity assumptions. It includes clear overlap automatically, without implying that the strict cross-collar recovery guard is necessary. At \(\rho=1/2\) the previous log sufficiency below band ratio 3 and this ambiguity above ratio 6 leave the whole interval between them, including its endpoints, unresolved by these proofs. Within the specific four-row span the additional cited cubic cofactor gives the stated remaining rows under the broad guard. This is not a complete nonpolynomial target classifier, a contact-limit statement, a finite-count stability/required-dose result, an external instrument validation or a new practical source model.
