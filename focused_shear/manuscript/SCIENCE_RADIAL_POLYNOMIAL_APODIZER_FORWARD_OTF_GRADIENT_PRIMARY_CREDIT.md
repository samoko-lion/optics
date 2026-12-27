# Classical exact forward ingredients for an edge-vanishing radial polynomial pupil

2026-12-24. Targeted primary-source check of forward diffraction and second moments only. No inverse uniqueness theorem, hardware applicability, numerical optics or priority claim.

## Exact polynomial pupil transform and OTF

A. J. E. M. Janssen, *New analytic results for the Zernike circle polynomials from a basic result in the Nijboer-Zernike diffraction theory*, Journal of the European Optical Society – Rapid Publications **6**, 11028 (2011), [primary published article](https://jeos.edpsciences.org/articles/jeos/pdf/2011/01/jeos20110611028.pdf). Eq. (5) gives the transform of a circle polynomial as an angular factor times J_{n+1} of the scaled frequency divided by that frequency; §4 Eqs. (58)–(60) and Theorem 4.1 give the exact complex-pupil OTF via basis autocorrelation and Bessel-product integrals. A fixed polynomial in squared radius on a disk belongs to a finite m=0 Zernike expansion, so the forward formula applies without an infinite expansion or numerical approximation. This is an established exact analytic calculation, not an inverse theorem.

As an elementary specialization using Janssen, let the real **amplitude** pupil A(x)=(1−|x|²)_+ on the unit disk, zero outside. In their circle-polynomial convention A=(Z₀⁰−Z₂⁰)/2 on the disk. With Fourier convention Â(k)=∫ exp(−i k·x)A(x)dx and k=|k|, Eq. (5), a Bessel recurrence, and symmetry give Â(k)=4π J₂(k)/k², with its continuous value at zero. Writing E=∫|A|²=π/3 and d for pupil displacement, normalized scalar incoherent OTF is the ordinary correlation divided by E, equivalently the exact radial integral
H(d)=24∫₀^∞ J₂(k)² J₀(kd) k^{-3} dk.
This expression is the elementary specialization of the primary formula, not a claim the paper prints this particular normal form. It is also not a numerical evaluation. Unit DC normalization describes the conditional transmitted-plane PSF; under incident reference to the entire uniform outer disk the amplitude apodizer's transmitted power fraction would be 1/3, a separate gain convention. An intensity transmittance (1−r²) would correspond instead to amplitude sqrt(1−r²) and has different edge regularity.

## Direct primary gradient-energy credit and central coefficient

T. Asakura and T. Ueno, *Apodization for minimizing the second moment of the intensity distribution in the Fraunhofer diffraction pattern (III)*, J. Optics (Paris) **8**(2) (1977), 89–98, [DOI 10.1088/0150-536X/8/2/002](https://doi.org/10.1088/0150-536X/8/2/002), [primary PDF p. 90](https://iopscience.iop.org/article/10.1088/0150-536X/8/2/002/pdf#page=3). In the real radial pupil problem without aberrations, Eqs. (1), (3)–(4) give the order-zero Hankel transform and its energy identity; Eq. (5) gives ∫|h(α)|² α³ dα = ∫₀¹[T'(r)]² r dr, and Eq. (6) imposes T(1)=0 for finite moment. This is direct classical gradient-energy credit, with the stated radial convention.

L. Magiera and M. Pluta, Optica Applicata **11**(2) (1981), beginning at p. 231, [primary paper, pp. 232 and 235](https://opticaapplicata.pwr.edu.pl/files/pdf/1981/no2/optappl_1102p231.pdf): §2 Eqs. (2)–(4) explicitly model polynomial-in-r² radial amplitude f₀ and phase exp(i k W); §3.1 Eqs. (16)–(17) express the second moment via pupil amplitude and phase gradients. Their aberration-section truncated exponential expansions are not invoked as an exact arbitrary-phase OTF theorem. N. Bareket, *Second moment of the diffraction point spread function as an image quality criterion*, JOSA **69** (1979), 1311–1312, [publisher abstract](https://opg.optica.org/josa/abstract.cfm?uri=josa-69-9-1311), relates the PSF second moment to the second derivative of the OTF at zero and notes the aperture-amplitude contribution can be infinite; full article was not accessible in the checked result.

The elementary exact Sobolev translation formulation for a real H¹ pupil is
H(de)=1−||A(·+de)−A||₂²/(2E).
The L² difference quotient tends to ∂_e A, and the Fourier second-moment identity gives H''(0)=−||∂_e A||₂²/E. For the unit-disk parabolic amplitude the zero trace yields a weak derivative ∂_e A=−2(x·e)1_{|x|<1}, with no boundary delta. Its directional gradient energy is π and E=π/3, so
H(d)=1−(3/2)d²+o(d²)
in unit-radius displacement units, or H(2t)=1−6t²+o(t²) in cutoff-normalized t=d/2. The scale and amplitude convention are essential. A is continuous and H¹ but not globally C¹ across its edge; do not infer a fully analytic central germ or all-orders smoothness from the quadratic coefficient.

## Inverse-method boundary

The ordinary hard-edge first cusp and its weighted odd-jet mechanism do not simply carry over to a pupil vanishing continuously at the edge. The nonzero even quadratic term is established classical forward physics and must be included in any weighted moment identity. A prior proof template becoming degenerate under this apodizer is only an obstruction to that method; it does not itself prove nonidentifiability of the full law or any target. No claim of arbitrary apodized pupils, unknown throughput, broadband instrument validation or practical finite-count performance is supported by these sources.
