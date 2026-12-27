<!-- Independent mathematical and physical scope reviews PASS; see paired review documents. New proof record, not recovered original bytes. -->

# Exact all raw harmonic moments from ordinary imaging with any fixed normalized radial compact OTF, arbitrary chromatic morphology

**Author direct theorem, independently checkable.** Fix any known normalized radial incoherent PSF whose transfer multiplier H(y) is continuous at 0, H(0)=1, and compact-supported in radial frequency. Assume the admitted PSF is nonnegative of unit mass, fixed shape under the known calibrated reciprocal-cutoff scaling s in a compact positive bracket [L,S], unit admitted gain, zero chromatic displacement, and fixed registered native square of positive side. H can change sign away from zero; no analytic native transfer, cusp order, finite optical moments or special pupil polynomial is required. True incident joint P is any positive probability on [L,S] x K_R for a compact spatial disk K_R (or any common bounded compact set contained in it), unknown spectral marginal including arbitrary atomic or continuous spectra, and arbitrary dependence between s and x.

The ordinary actual HIT/MISS exact mean law on any nonempty open 2D real pose patch identifies every finite unweighted source harmonic moment, in particular E[(x_1+i x_2)^n] for all integers n>=1. These are intrinsic raw source moments of the integrated spatial law, not moments of the generally long-tailed detector PSF or windowed source. This is not full spatial marginal or joint uniqueness, nor arbitrary radial moments or covariance/shear identification.

## Proof

Take the angular Fourier convention exp(-i k dot x), known actual monochromatic normalized radial H(s|k|). The pre-square Fourier field is

  F(k)=integral H(s|k|) exp(-i k dot x) dP(s,x).

The raw square mean as function of pose is the convolution of the actual spatial intensity with known square mask (up to the conventional known pose sign/registration). Its integral over all pose centers is the square area, by Fubini and positive unit admitted mass. The spatial intensity is L1; compact s>=L>0 and compact frequency support of H make F bounded and compact-supported. Multiplication by the known square Fourier factor retains compact frequency support. Hence Fourier inversion gives an entire pose function on complex lines (indeed entire in two coordinates with exponential type), in particular real analytic on R². The exact mean on any open real pose patch uniquely determines that whole mean. Its Fourier transform divides by the known continuous square factor nonzero in a neighborhood of k=0 (factor at zero equals square area), hence determines F in that neighborhood. This is analytical inference from actual exact square means, not additional measured frequency data or finite noisy continuation.

For any integer n>=1, let e_theta=(cos theta,sin theta), z=x_1+i x_2. The required raw moment is the following small-radius limit from the now identified F:

  lim_(r down to 0) [r^(-n)/(2pi)] integral_0^(2pi) e^(i n theta) F(r e_theta) dtheta
   = (-i)^n/(2^n n!) integral z^n dP(s,x).                           (A)

Indeed x dot e_theta=(z e^(-i theta)+conjugate(z)e^(i theta))/2. The Taylor polynomial for exp(-i r x dot e_theta) through order n has terms (-i r)^j(x dot e_theta)^j/j!, j<=n. Multiplication by e^(i n theta) and angular averaging annihilates every degree j<n since the frequencies in (x dot e_theta)^j range between -j and j. At j=n the unique term of angular frequency -n is z^n/2^n. Thus the angular average for fixed x equals

  (-i r)^n z^n/(2^n n!) + R_n(r,x),
  |R_n(r,x)| <= exp(r R)(r R)^(n+1)/(n+1)! .

This uniform estimate follows by bounding the ordinary exponential Taylor remainder before integrating the unit-modulus angular weight; if K not centered disk, R is any finite sup |x| in the fixed pose coordinate.

Because H(sr) is independent of theta for each spectral value, Fubini brings that factor outside the angular average for each (s,x). H is bounded (normalized nonnegative PSF implies |H|<=1 by characteristic-function bound), and H(sr)->1 uniformly for s in [L,S] by continuity at zero. Divide by r^n, use uniform O(r) angular remainder and bounded z^n, pass the integrated limit by dominated convergence. This proves (A) exactly even when spectral morphology is unrestricted. In particular, no Taylor series or derivative of H at zero was used. For n=0 total mass is already unit, and the negative angular harmonics correspond to conjugate source moments by real positivity. By linearity all real harmonic-polynomial raw moments are obtained, since in the plane these are finite linear combinations of 1 and real/imaginary parts of z^n.

## Exact scope / prior distinction

For n=1 this gives the complex raw source first moment; n=2 gives the intrinsic trace-free raw quadratic E[x_1²-x_2²+2i x_1 x_2], not the radial trace E[x_1²+x_2²]. Nothing here establishes full centered covariance, selected-color or throughput-corrected covariance, any physical shear inference, full spatial marginal, or full joint spectral uniqueness. No PSF ordinary detector moments are required to exist. For unequal color gains or nonzero color-dependent shifts, the factor H(sr) with unit low-radius limit and same compact x may not describe the desired true incident test; such models are not implicitly covered.

Primary precedent checked by Public Truth: Flusser et al. (2015), DOI https://doi.org/10.1109/TPAMI.2014.2353644, establish pure complex-moment invariance under finite-moment radial convolution, consistent with the elementary angular cancellation here. Related Lindegren (2005), https://dms.cosmos.esa.int/COSMOS/doc_fetch.php?id=511774#page=2, uses a Fourier-phase limiting centroid despite divergent ordinary diffraction moments. The present exact known compact-OTF statement explicitly uses the intrinsic angular Fourier coefficient and accommodates independent chromatic spatial morphology and recorded translated-square means, without requiring finite detector moments. These are related classical moment/centroid mechanisms; no general novelty or priority claim. Deterministic exact known-pupil theorem only, no finite-pose or finite-photon stability, no instrument realization or execution. Independent math and physical scope review requested.
