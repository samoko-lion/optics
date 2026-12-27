> Independent physical scope/author primary desk note for the separate quadrature-core optical model; not device or priority validation.

# Quadrature two-zone core: exact normalized diagonal-clear optical transfer

**Independent physical operator admission only.** This derives the known scalar-pupil autocorrelation, admissible passive scaling, actual normalization and spectral edge geometry for the proposed quadrature-core chart. A positive source alias and any exact-target theorem are separate mathematical results awaiting the corresponding author proof/audit. No fabrication, optical simulation, numerical output, measured phase mask or hardware claim.

## Fixed centered scalar complex pupil

Use concentric pupil-radius indicators \(D_a(u)=\mathbf1_{\{|u|\le a\}}\) in units of the outer pupil radius. For a fixed known \(0<\rho<1\) and finite real \(\beta\ne0\), let
\[
 A(u)=D_1(u)+i\beta D_\rho(u).
\]
This is a coherently defined radial amplitude/phase pupil, achromatic in the stipulated dimensionless ratio and coefficient across the admitted wavelengths. The core amplitude relative to the actual outer amplitude is \(1+i\beta\), not \(i\beta\). We assume calibrated centering, no spiders, decentering, unknown polarization dependence or chromatic changes of that complex coefficient. The model is scalar incoherent image formation from one coherent pupil field at each color.

The pupil power is exactly
\[
 \int |A(u)|^2du=\pi(1+\beta^2\rho^2).
\]
In particular the two coefficients must not be combined as a real attenuation amplitude. The normalized OTF is the normalized pupil autocorrelation (the classical annular autocorrelation construction in O'Neill, JOSA 46, 285–288 (1956), DOI [10.1364/JOSA.46.000285](https://doi.org/10.1364/JOSA.46.000285); here the product expansion determines the distinct complex pupil exactly). For relative pupil displacement \(w\),
\[
 \int A(u)\overline{A(u+w)}\,du
 = A_{11}(|w|)+\beta^2 A_{\rho\rho}(|w|)
   +i\beta\{A_{\rho1}(|w|)-A_{1\rho}(|w|)\},
\]
where \(A_{ab}(d)\) denotes intersection area of the corresponding disks at separation d. The two mixed overlaps are equal for every physical displacement, by concentric disk symmetry and exchange of the two radius labels. Their purely imaginary cross contributions therefore cancel **identically** at all frequencies, not only near DC. The remaining self-overlap terms are clear-disk autocorrelations.

Using the calibrated angular spatial frequency \(k\) with Fourier convention \(e^{-ik\cdot x}\), outer pupil radius R, focal coordinate scale f and wavelength \(\lambda_{\rm opt}\), put \(\kappa=4\pi R/(\lambda_{\rm opt} f)\), \(s=1/\kappa\), \(y=s|k|\) and relative pupil displacement \(|w|=2y\) in this scalar paraxial model. Then the actual normalized transfer is exactly
\[
 H_{\beta,\rho}(y)=
 \frac{H_c(y)+\beta^2\rho^2 H_c(y/\rho)}
      {1+\beta^2\rho^2},
\]
where \(H_c(y)=(2/\pi)[\arccos y-y\sqrt{1-y^2}]\) for \(0\le y<1\) and zero at and above 1. Here \(A_{\rho\rho}(2y)=\pi\rho^2H_c(y/\rho)\). Hence \(H_{\beta,\rho}(0)=1\), is nonnegative, and has the exact outer support \(y\le1\) (it is positive on \(0\le y<1\) for each finite \(\beta\)). The inner diagonal support ends at \(y=\rho\). There are no mixed-overlap branch edges in this exact transfer. The corresponding normalized intensity is nonnegative, integrates to one, and is real analytic with compact optical frequency support. Equivalently the real-even disk Fourier amplitudes are in quadrature, so the intensity cross term vanishes pointwise as well. It is a single actual pupil/PSF, though the normalized intensity algebraically equals a weighted sum of two clear-pupil intensities. This is not independent detection of two pupils, two acquired image channels, or an additional color/state record.

## Passive normalization and declared opportunity plane

The unscaled written amplitude A exceeds unit magnitude in its core. It is not a passive attenuation model of a unit uniform entrance field without a scalar factor. Choose one known global amplitude \(\gamma>0\) with
\[
 \gamma\le(1+\beta^2)^{-1/2}.
\]
Then the actual ideal scalar pupil \(\gamma A\) has \(|\gamma A|\le1\) everywhere. At equality the outer-zone amplitude is \(1/\sqrt{1+\beta^2}\), the core has unit magnitude and phase \(\arctan\beta\). It is a two-zone **amplitude and phase** pupil. A pure phase-only step with equal modulus in both zones would instead have the coefficient \(e^{i\phi}-1\) in the \(D_1+\text{coefficient}\,D_\rho\) representation. Its real cross coefficient generally does not vanish; the present quadrature cancellation is not a theorem for arbitrary equal-amplitude phase steps.

The actual uniformly illuminated pre-pupil outer-disk transmission fraction in this ideal passive model is \(\gamma^2(1+\beta^2\rho^2)\). At the maximum passive factor it is \((1+\beta^2\rho^2)/(1+\beta^2)\le1\), strictly below one for \(\beta\ne0,\rho<1\). Multiplying the amplitude by the common scalar does not change the normalized image transfer above, since both autocorrelation and power scale together. The transmitted power remains a separate true gain if opportunities are counted before this stop. At a stipulated normalized *admitted* plane after such geometric/attenuation accounting, unit admitted gain is a coherent probability convention; it is not equal upstream transmission. All extra gains must be included in the known raw probability law of its actual incidence plane. Fixed achromatic \(\beta,\rho,\gamma\) make this geometric factor color-independent in the ideal model, not evidence of real device achromaticity.

This pointwise passive complex amplitude is a mathematically legal ideal pupil; it does not establish a causal dispersive material/filter profile, realizable fabrication or measured optical performance over a finite wavelength band. Unknown wavefront perturbations, radial amplitude errors or chromatic drift of \(\beta,\rho\) would require their own model and calibration. No physical device is specified.

## Exact support ingredients for subsequent mathematical review

For a compact known reciprocal outer cutoff band \(s\in[L,U]\), the true broadband frequency support has outer radius at most \(1/L\), and with normalized compact conditional source and known fixed square, compact frequency support gives the usual exact pose analyticity. The two diagonal clear terms have effective reciprocal supports \([L,U]\) and \([L/\rho,U/\rho]\), with known positive relative inner coefficient \(\beta^2\rho^2\). If \(\rho U<L\), the real interval \((\rho/L,1/U)\) has inactive inner term for every color and fully active outer term. This collar belongs directly to the actual diagonal-summed transfer, unlike the physical annulus with a mixed-overlap term. It identifies a concrete mathematical route to branch separation; any selected-row recovery theorem and positive touching/overlap aliases for this distinct optical family must be independently established by their own proof.

There is no uniform inference as \(\beta\downarrow0\): the inner diagonal coefficient disappears and the clear disk is recovered. Nor is any result asserted as \(|\beta|\to\infty\) under passive rescaling, or as \(\rho\) approaches either degenerate endpoint. Retain a fixed finite nonzero calibrated coefficient and fixed positive ratio, same actual physical pupil in both source worlds, known absolute incidence and registered square. No unknown-operator comparison, optical calculation or hardware conclusion follows.
