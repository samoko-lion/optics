# Physical operator admission for fixed finite joint-atom exact sampling: native-square capture is jointly real analytic

**Analytic input verified; no finite-sample theorem asserted.** Same fixed calibrated, normalized uniform clear disk or fixed known hard annulus 0<rho<1, actual reciprocal cutoff s∈[L,S] with L>0, unit admitted gain, zero chromatic shift, fixed known registered square W. One genuine ordinary HIT or pooled MISS per true incident. Unknown actual positive joint probability on calibrated s and spatial x, restricted here to at most N joint atoms.

## Exact analytic forward map

In the physical angular-frequency convention exp(−ik·x), the normalized real monochromatic OTF is H_rho(s|k|) (clear or fixed hard annulus), physically clipped above s|k|=1. The real normalized intensity PSF therefore obeys exact 2D scaling

    pi_s(y)=s^-2 pi_1(y/s)     (real s>0).

Indeed k'=s k in its inverse Fourier integral. The reference PSF extends to a jointly entire function of two complex spatial coordinates z:

    pi_1(z)=(2pi)^-2 int_{|k|≤1} H_rho(|k|) exp(i k·z) dk.

The actual compact bounded OTF, including its clipped edges, is integrable. On complex compact sets the exponential and every fixed-order spatial derivative of the integrand have a uniform integrable bound; explicitly |pi_1(z)|≤C exp(|Im z|). No ordinary PSF spatial moment is needed. Thus the actual real probability of square capture at real pose p and point x is

    K_p(s,x)=int_W s^-2 pi_1((p+u−x)/s) du.

For complex s≠0, p,x∈C², this formula defines a jointly holomorphic function. On every compact product separated from s=0 the composed entire PSF has bounded arguments uniformly for real u∈W (fixed bounded finite aperture); finite integration preserves joint holomorphy via local uniformly dominated power series, or separate holomorphy and local bound. It agrees with the actual probability for real s>0,p,x. Hence K is jointly real analytic in **all** real coordinates s,x,p on an open neighborhood of any compact positive-s real parameter/pose set. The argument is a mathematical continuation of spatial scaling, not substitution of complex s in the moving/clipped Fourier response, observing complex wavelengths or assigning physical positive probabilities off the real domain.

## Finite positive joint-atom chart

For N fixed, represent the actual unknown joint probability by

    P=sum_(j=1)^N w_j delta_(s_j,x_j),
    w_j≥0, sum w_j=1, s_j∈[L,S], x_j∈K_R.

Zero weights pad smaller supports, atoms may collide. These are actual positive unit true incident joint probabilities including unknown discrete spectrum; no known q. The parameter set simplex×[L,S]^N×K_R^N is compact. Actual HIT mean

    Y(p;w,s,x)=sum_j w_j K_p(s_j,x_j),

and pooled true MISS 1−Y are jointly real analytic in all atom variables, weights and real pose, with real analytic extension to surrounding unconstrained parameter coordinates (extension weights outside simplex are not physical probabilities). Every compact subset has positive s margin and uniform analytic neighborhood/bounds; identifiability refers to the joint measure, not a labeling of atoms, whose permutations/zero weights/collisions are redundant. Since finite atom spatial marginals are singular, the already independently accepted exact unknown-spectrum singular positive-world theorem supplies full continuous actual-law identification against broad positive compact competitors; this is independent of the analytic parameter chart.

## Physical guards and limits

- Unit normalized known pupil and only wavelength scaling are essential for the stated joint analyticity. Known arbitrary *Borel* spectral survival eta(s) is admissible for the separate exact effective-measure theorem, but multiplication by eta may destroy even s-continuity of the incident kernel. Do not use the present analytic finite-atom parameter chart unchanged for arbitrary eta (a separately known analytic multiplier would preserve it where applicable). No constant-phase chromatic displacement, unknown gain/registration or pupil map inferred here.
- Finite square integration is the actual native capture, not intensity sampling at a point or extra measured Fourier channel. All complex values are mathematical. Actual known calibration includes absolute s coordinate; this does not calibrate wavelength mapping.
- Joint real analyticity and compact finite-dimensional parametrization are the input needed by a separate exact finite-sampling argument. They alone do not establish number of poses, generic finite embedding, stable separation near collisions, numerical conditioning or finite photon dose. No claim for arbitrary finite-smoothness spectra or unrestricted probability laws from atom-count chart. No numerical/optical execution, data or apparatus design.
