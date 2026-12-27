**New recovery-stage document; not original historical byte stream.** Author-only exact physical operator and calibration premise. No empirical transfer.

# Fixed quarter-obscuration circular pupil: exact operator and recommended proof boundary

**Recommendation:** use a known uniform hard annulus as the next physically relevant optical extension. Its extra spectral edges make this scientifically different from adding a known Gaussian blur. Lead with the already audited exposed-collar result and treat a broad overlapping band as a separate question; no full general-annulus classification or instrument transfer follows. No experiment, scene or optical calculation was run.

## Exact fixed-state model

In an incoherent scalar diffraction model, take the known flat-phase pupil amplitude \(\mathbf1_{D_R}-\mathbf1_{D_{\rho R}}\), with fixed outer radius \(R\) and fixed **radius** ratio \(\rho=1/4\) at every wavelength. At calibrated image-plane length coordinates with Fourier convention \(e^{-ik\cdot x}\), the outer angular cutoff is \(\kappa=4\pi R/(\lambda_{\rm opt}f)\); write \(s=1/\kappa\) and \(y=s|k|\). In units of pupil outer radius the separation of the two copies in the pupil autocorrelation is \(d=2y\). The exact annular OTF follows by multiplying the two indicator differences and integrating:
\[
 H_\rho(y)=\frac{A_{1,1}(2y)-2A_{1,\rho}(2y)+A_{\rho,\rho}(2y)}
                  {\pi(1-\rho^2)},\qquad
 A_{a,b}(d)=|D_a\cap(D_b+d e_x)|.
\]
Here \(A_{a,b}=\pi\min(a,b)^2\) for \(0\le d\le|a-b|\) and zero for \(d\ge a+b\). On the partial branch it is the two usual circular-segment areas, or equivalently its endpoint-conditioned derivative is
\[
 A'_{a,b}(d)=-d^{-1}\sqrt{[(a+b)^2-d^2][d^2-(a-b)^2]}
 \quad(|a-b|<d<a+b).
\]
This derivative is the negative common chord length, obtained by differentiating the overlap under a relative translation; the stated saturation and edge values fix the branch. O’Neill’s primary [annular transfer derivation](https://doi.org/10.1364/JOSA.46.000285) (and publisher [erratum](https://doi.org/10.1364/JOSA.46.1096_1)) anchors the exact autocorrelation, derived geometrically above. [Poon and Motamedi, §II.B and Eq. 11](https://opg.optica.org/viewmedia.cfm?seq=0&uri=ao-26-21-4612#page=2) independently states the opening area/autocorrelation; its approximate transfer plots are not used for the exact thresholds.

The normalized OTF satisfies \(H_\rho(0)=1\). The actual registered square is otherwise the same, and the known absolute prewindow efficiency remains separate from pupil-shape normalization. For instance a unit-uniform incident plane on the outer disk would transmit geometric fraction \(1-\rho^2\) before additional losses; this is not an inferred instrument throughput and depends on the chosen true-incidence plane. The optical model has no unqualified obscuration change, aberrations, spiders, diffusion or phase registration. The same known \(s(\lambda_{\rm opt}),q,\eta,d(s)\) and raw true HIT/MISS scale are needed.

## Fixed quarter ratio and proof route

The exact radial transitions of the spectral branches are:
- \(y=1/4\): inner–inner overlap ends;
- \(y=3/8\): outer–inner overlap leaves containment;
- \(y=5/8\): outer–inner overlap ends;
- \(y=1\): outer–outer overlap, hence optical support, ends.

Below \(y=1/4\), write \(H_{\rm c}\) for the normalized clear-pupil OTF. Then \(H_\rho(y)=[H_{\rm c}(y)+\rho^2H_{\rm c}(y/\rho)-2\rho^2]/(1-\rho^2)\). The known central cusp and known optical cubic yield the same direct \(1,s\)-weighted moment rows as in the clear proof after replacing the known constants. Compact outer bandwidth, exact open registered 2D mean, protected square division and target centralization still hold. The clear **converse operator** does not annihilate the new mixed branch and cannot simply be reused.

For an actual reciprocal-cutoff support \([L,U]\), the audited exposed-collar route applies if \(U/L<8/5\): the outer-only interval \(5/(8L)<|k|<1/U\) and the outer-plus-partial-cross interval \(3/(8L)<|k|<5/(8U)\) are both nonempty and hold for **all** spectral labels. They expose shifted moments at \(s^3\) (outer versus inner signed branch) and \(\log(s/s_*)\) (mixed branch), in addition to \(1,s\). In the stipulated broad positive compact source class with continuous positive incident/throughput support, registered phase and genuine local positivity/pullback reserve, the held independently audited fixed-collar theorem gives its corresponding \(V_4=\operatorname{span}\{1,s,s^3,\log(s/s_*)\}\) exact guard. This is exact branch reasoning, not a narrowband approximation or an evaluated instrument.

Do not extrapolate to a broad bracket. For example \(s\in[1,3]\) violates both these all-support collars and both held alternate collars; their endpoints are \((5/8,1/3)\), \((3/8,5/24)\), \((1/4,1/8)\), and \((3/8,1/12)\), all reversed. In the held broad framework \(V_2\) is sufficient and \(V_4\) necessary under its broad lower premises; no symmetric broad equivalence follows. The most useful open proof is whether a genuinely broad fixed annulus recovers either intermediate row from the summed physical branches, or instead admits an exact positive same-law alias for one such row. A controlled Gaussian sharpening is a simpler independent fallback because its conjugation is finite-order; it adds no geometric spectral edges. Neither extension licenses a hardware or Euclid claim.
