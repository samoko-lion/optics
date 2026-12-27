# Uncertain actual single-band optics: a matched point can retain the leading quarter upper

**Reviewed scope (controls the proof):** Actual stationary within-world pupil and phase shared across separately charged science/point arms, compact signed corrections and admissible fixed-pupil lower submodel. Leading exponent only, no instrument validation or endpoint.


*Proposed analytic supplement, subsequently independently reviewed. The exact-known experiment, a nominal-only error allowance, and a matched paid-point experiment are distinct.*

## Actual admissible optical class and two mean fields

Fix one registered centered square \(Q\) and two fixed bounded open 2D pose patches, one for the extended science source and one for a point. All normalizations are per true admitted incident photon. In each admitted world the actual stationary normalized PSF is nonnegative, with OTF \(e^{-ik\cdot d}H(k)\) in the radian \(e^{-ik\cdot x}\) convention. The bounded translation \(d\) is allowed to vary between worlds but is common to that world's science and point arms. The centered \(H\) is known to lie in an admitted class of real even nonnegative OTFs, supported on a common fixed frequency disk and with a common positive central floor. Its exact value is not supplied to the estimator. A class of normalized flat-phase nonnegative compact pupils with a common support and uniform central reserve is a sufficient physical example. One may also allow a fixed known polynomial sign correction making the centered OTF nonnegative on that disk and positive near zero; the same correction must work throughout the comparison. No arbitrary complex aberration or shared unobserved frame is assumed.

Let \(B(k)=\widehat{\mathbf1_Q}(k)/|Q|\). For a compact pre-optical sheared science probability \(\nu_i\), write \(G_i=\widehat\nu_i\). The point in each world is the calibrated unit point at the registered origin, with the exact same optical state and normalization as its science arm. The normalized raw Fourier fields are
\[
 F_{p,i}(k)=B(k)e^{-ik\cdot d_i}H_i(k),\qquad
 F_{s,i}(k)=F_{p,i}(k)G_i(k).
\]
The point need not be measured noiselessly in the eventual experiment; this is its exact forward model. No point surrogate with an unknown source profile or mismatched PSF state suffices here. Compact absolute source/support and phase bounds, and the positive aggregate intrinsic central tensor isotropy and fixed compact SPD shear prior, are retained from the single-band benchmark.

## Comparison: a compact convolution avoids a double factorial charge

Let \(\delta\) upper-bound the two world discrepancies of continuous raw means on their respective fixed patches, and put \(D=\log(1/\delta)\). Let \(C\) be the fixed real polynomial correcting the signs of the square sinc factors on the containing frequency disk, including the common known optical sign correction when stipulated. It satisfies \(C(0)=1\) and \(\Lambda_1=C B H_1\ge0\), with a uniform positive central reserve. For instance the square correction is the product of the factors \(1-(pk_i/(2\pi j))^2\) at nonzero sinc roots in the containing disk. The correction is fixed and has degree \(d_C\).

The key identity is
\[
 \Lambda_1(G_1-G_2)=
 C e^{ik\cdot d_1}
 \big[(F_{s,1}-F_{s,2})-(F_{p,1}-F_{p,2})G_2\big].
\]
This uses \(\Lambda_1\) as a comparison weight, not as a known numerical weight needed by the estimator. In particular no phase ratio or division through a square/OTF zero is taken.

The existing fixed-complex-neighborhood spatial continuation extends to **any one prescribed bounded complex polydisc**. For each raw difference, take real interpolation nodes on a fixed inner square of its own observed patch. Endpoint-inclusive \(q\) nodes per coordinate cost \(A^q\) at a fixed target radius, while the contour taken \(q/K\) beyond that radius gives remainder \(C_1(C_2/q)^q\) by the common optical bandwidth \(K\) and normalized Fourier \(L^1\) envelope. Two-coordinate interpolation and \(q=\lceil 2D/\log D\rceil\) give a sup bound \(C_3\delta\exp(C_4D/\log D)\) on the target complex polydisc. All target radii, observed squares, and constants are fixed; they need not coincide between arms. This compares admitted mean fields, not arbitrary observed noise.

For ordinary moments of the right side of the identity, the first term is the translated science difference with a fixed differential polynomial. The second term is the translated **spatial convolution of the raw point difference with the compact source \(\nu_2\)**, followed by the same fixed differential polynomial. Before taking derivatives its value at spatial coordinate \(x\) is the integral of the point difference at \(x+d_1-y\) against \(d\nu_2(y)\). All these arguments, including a fixed Cauchy neighborhood, lie in a prescribed bounded complex polydisc. Thus this convolution has the same continuation envelope, by unit mass of \(\nu_2\). Alternatively, its derivatives can be bounded inside the integral by the uniform Cauchy estimates there. Ordinary spectral moments through degree \(m\) of \(\Lambda_1(G_1-G_2)\) consequently cost at most
\[
 C_5\delta e^{C_6D/\log D}\,C_7^{m+1}(m+d_C)! .
\]
This is one derivative order \(m+d_C\), **not** the \((2m+d_C)!\) cost of multiplying a degree-\(m\) point approximation by a high-degree science test.

Project \(G_1-G_2\) onto degree-\(m\) polynomials in \(L^2(\Lambda_1\,dk)\). Its norm is controlled by the preceding ordinary moments and the exponential-in-\(m\) coefficient bound from the common positive central square. Its exact Taylor polynomial has remainder \(C_8^{m+1}/(m+1)!\) on the fixed real disk; charge this remainder after projection by contraction, without a factorial measurement amplifier. The Taylor polynomial preserves the low jets, and coefficient extraction costs only another exponential factor. With the largest integer \(\log(m!)\le D/2\), the additional fixed degree \(d_C\) is a polynomial loss, and the resulting central-tensor comparison is
\[
 \|T_1-T_2\|_{\rm op}\le C_9\delta^{1/2}e^{C_{10}D/\log D}.
\]
The tensor-to-shear map has the same order under the common positive tensor reserve. This identifies shear at \(\delta=0\) as well, by arbitrarily small positive error envelopes. It does not infer that the pupil itself is uniquely recovered.

## Paid experiments, a nominal-only allowance, and the lower comparison

Separate iid uniform known-pose science and matched point records use \(n_s\) and \(n_p\) fixed true incidents, respectively, both recording raw HIT/MISS; every trial is charged. Uniform local polynomial mean estimation uses only the common Fourier support/envelope and the bounded marks, and gives a patch radius \(n_j^{-1/2}\operatorname{polylog}(n_j)\) for arm \(j\) at polynomially small failure probability. A measurable admitted joint near-fit uses the same actual optical state in the two fitted records, not a separately optimized pupil for each arm. On the simultaneous event compare it to the true world at the two fitted-patch discrepancies. For comparable positive allocations of total \(N=n_s+n_p\), bounded output on failure gives worst-case RMSE \(N^{-1/4+o(1)}\) as a sufficient upper. This is no numerical count requirement or sensor validation. If the admitted class contains an actual pupil and the strict broad source submodel of the known-\(H\) lower, hold that pupil fixed in the lower pair. Every independent matched point then has the same law in both worlds and carries no shear information; the known-state lower applies even to adaptive allocation with at most \(N\) charged science incidents. The match is in leading exponent only, conditional on those shared-class hypotheses.

For comparison, a **nominal-only** fit with no matched reference may have an irreducible-in-the-bound model debit. For two compact unit-norm pupil amplitudes in a common removed phase gauge, an \(L^2\) difference \(\eta\) yields normalized PSF probability TV at most \(\eta\), by Plancherel and
\(\||u|^2-|v|^2\|_1\le(\|u\|_2+\|v\|_2)\|u-v\|_2\).
Thus the same source's raw capture means differ uniformly by at most \(\eta\). Feeding that deterministic debit alongside science sampling error into the exact-nominal comparison gives an **upper allowance** that need not vanish at fixed calibration radius. This does not establish an actual ambiguity or lower floor. The known-actual-optics theorem corresponds to no such uncertainty and requires no paid point.

The matched comparison above depends on the common per-world optical state across the two records, bounded relative registration, a true calibrated point, and the positive (or fixed polynomial sign-corrected) centered transfer class. It does not authorize unstructured complex OTF error, point/profile mismatch, spectral mixtures, hidden correlated states, or real-instrument transfer. No data or runs are involved.
