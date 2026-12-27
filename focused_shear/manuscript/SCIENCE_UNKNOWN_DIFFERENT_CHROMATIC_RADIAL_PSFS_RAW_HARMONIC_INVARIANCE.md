<!-- Independent mathematical and physical scope reviews PASS; see paired review documents. New proof record, not recovered original bytes. -->

# Raw harmonic source moments remain exact invariants with unknown, arbitrarily chromatic, radial normalized compact-bandwidth PSFs

**Author extension of the fixed known radial theorem.** The pupil or normalized monochromatic incoherent PSF need not be known to the observer, and it may differ between the two compared worlds, with arbitrary measurable dependence on color. The conditional optical PSF must nevertheless be radial about the registered origin, nonnegative, exactly unit admitted mass, with a finite common bandwidth within each world. In this model ordinary exact mean equality on a nonempty open 2D real square-pose patch implies equality of **all unweighted intrinsic raw harmonic source moments**, regardless of unknown spectral dependence, pupil variation, or spectral marginals. No calibrated color scale, analytic optical DC germ, or finite detector PSF moments are required.

## Actual model

In world j in {+,-}, true incident joint P_j(ds,dx) is an arbitrary positive probability on a measurable color space times a common compact bounded spatial K subset R²; assume K contained in a disk of some finite radius R about the common registered coordinate. It is immaterial if the two color labels/distributions differ; no matching colors or known correspondence is used. At color s, the optical intensity displacement distribution pi_j,s is a measurable probability kernel from colors to R², radial about zero. It may be represented by an ordinary nonnegative normalized incoherent PSF density (or its displacement probability measure). Its true Fourier multiplier is radial:

  integral exp(-i k dot u) d pi_j,s(u) = H_j,s(|k|).

Normalization gives H_j,s(0)=1, |H_j,s(r)|<=1 and continuity at r=0 for each color. The proof only needs these pointwise facts P_j-spectral-almost everywhere. Assume there is a finite number K_j such that the multiplier vanishes for |k|>K_j for every admitted color (or P_j-spectral-almost every color). Neither K_j nor H_j,s needs to be known for exact identifiability. The two worlds' PSF families and bandwidth bounds need not coincide. This finite common frequency support within a world is important for the open-pose analyticity step; it is not a requirement that PSF has compact spatial support.

The actual measurement in both worlds is the same known registered translated finite square HIT probability, or MISS complementary to 1. Each true opportunity has unit incident normalization, no unknown color survival gain, no optical center displacement. The pupil radiality is of each conditional normalized point-response about the same known coordinate origin, not merely an angular average of a nonradial PSF.

## 1. Equal actual means determine the common pre-square field near DC without knowing the optical kernels

The broadband displaced intensity measure I_j is the positive unit mixture of translations by x of pi_j,s under P_j. Its Fourier transform is

  F_j(k)=integral H_j,s(|k|) exp(-i k dot x) dP_j(s,x).                (1)

This follows by measurable probability kernel integration and Fubini; F_j continuous as Fourier transform of a finite probability measure, bounded by 1, supported in |k|<=K_j. Let W be the same known finite square indicator (registered pose sign/orientation fixed); the actual mean as a function of pose is I_j * W, with the standard convolution reflection of W if needed. For a centered square W even. The mean is integrable over all centers and its integrated flux equals square area, by positivity and unit admitted mixture. The Fourier transform is F_j times the known square multiplier. Compact frequency support makes this product integrable, so inverse Fourier yields a real analytic pose function, indeed entire in complex pose with exponential type. For ordinary PSF densities this is the literal pointwise continuous mean: convolution of finite absolutely continuous measure with bounded compact square has continuous translations by L1 translation continuity. If allowing probability measures at the PSF level, bounded compact-frequency F_j itself yields a continuous broadband intensity density by Fourier inversion, so again the same conclusion, not merely a.e. identification.

Thus exact equality of actual square means on the given real open 2D pose patch extends to all real poses. Subtract and transform; same known square factor is nonzero in a neighborhood of k=0, since at zero it is the square area. Hence F_+=F_- near DC. This argument does not model H_j,s as known, or compare pupil coefficients; it only needs each world to have finite compact bandwidth and the actual same square transfer. No virtual Fourier observations are introduced.

## 2. Angular Fourier cancellation determines source harmonic moments independently of H_j,s

Let e_theta=(cos theta,sin theta), z=x_1+i x_2, n>=1 a fixed integer, r>0 real. Because

  x dot e_theta=(z e^(-i theta)+conjugate(z)e^(i theta))/2,

angular averaging of the order-n Taylor expansion of exp(-ir x dot e_theta) gives exactly

  (1/(2pi)) integral_0^(2pi) e^(in theta) exp(-ir x dot e_theta) dtheta
    = ((-i)^n/(2^n n!)) r^n z^n + R_n(r,x),
  |R_n(r,x)| <= exp(rR)(rR)^(n+1)/(n+1)! .                         (2)

Indeed every Taylor factor of degree ell<n has angular frequencies between -ell and ell, so vanishes in this angular coefficient. At ell=n the unique frequency -n contribution arises from z^n/2^n; the stated uniform exponential remainder may be integrated since the angular weight has modulus one.

For each fixed color the factor H_j,s(r) is independent of theta by the conditional radiality guard. Apply (2) separately in each world by Fubini to (1), divide by r^n; the remainder contributes O(r) uniformly by |H_j,s|<=1, finite unit P_j and compact x. For the leading coefficient, no uniform-in-color continuity or calibrated scaling is required: H_j,s(r)->1 for each color, |H_j,s(r) z^n|<=R^n. Dominated convergence for the fixed joint P_j therefore gives

  lim_(r down to 0) [r^(-n)/(2pi)] integral_0^(2pi) e^(in theta) F_j(r e_theta) dtheta
    = ((-i)^n/(2^n n!)) integral z^n dP_j(s,x).                    (3)

The left limits in the two worlds coincide by the exact common near-DC field from section 1, whose inferred angular coefficients require no knowledge of either PSF family. Nonzero constant on right yields exact E_+[z^n]=E_-[z^n] for every n>=1. Complex conjugates give negative angular harmonic tests and total mass one gives n=0. Hence all finite real harmonic-polynomial raw moments of the intrinsic integrated spatial law are exact observable invariants for this whole model even across unknown pupil families. Equivalently each moment has expression (3) from any actual mean field's exact DC angular limit, not dependent on fitting pupils.

## Scope and prior comparison

This genuinely drops the known fixed radial transfer and compact calibrated color-scaling assumptions of the preceding theorem:

 SCIENCE_FIXED_NORMALIZED_RADIAL_COMPACT_OTF_RAW_HARMONIC_MOMENT_INVARIANCE.md

The weaker pointwise radial normalization and compact-bandwidth guard suffice. No ordinary PSF moment integrability was used. Related primary precedents retained: Flusser–Suk–Boldyš–Zitová, *Projection Operators and Moment Invariants to Image Blurring*, IEEE TPAMI 37(4) (2015) 786–802, DOI https://doi.org/10.1109/TPAMI.2014.2353644, §2.1 and p791 equation (13) circular specialization for pure complex moments under finite-moment radial convolution (primary https://library.utia.cas.cz/separaty/2014/ZOI/flusser-0434521.pdf); Lindegren (2005) https://dms.cosmos.esa.int/COSMOS/doc_fetch.php?id=511774#page=2 for Fourier-phase limiting centroid despite divergent ordinary diffraction moments. Public Truth exact source memo optics_primary_Flusser_Lindegren_complex_harmonic_moment_radial_blur_divergent_diffraction_Fourier_scope_20261224.md. The present proof uses exact translated-square analytic inference and per-color conditional radiality under arbitrary dependence (not measured color labels), rather than a known achromatic convolution. No generic novelty/priority assertion.

Unknown or changed color-throughput gains eta_j(s), center shifts, nonradial PSFs, arbitrary unknown square geometry or registration are *not* included; in particular normalizing the overall surviving field would not restore the same true incident targeting convention under color-dependent gain, nor can angular low-order cancellation discard nonradial transfer terms. Common per-world finite bandwidth assumption needed for open patch inference does not follow merely from PSF normalization; arbitrary unbandlimited radial kernels not established in this local-pose theorem. This gives source raw harmonic tests, not pupil/spectrum recovery, radial trace/full centered covariance, physical shear, finite-image or finite-count stability, noise rate, or general apparatus claim. No execution. Independent math and physical review requested.
