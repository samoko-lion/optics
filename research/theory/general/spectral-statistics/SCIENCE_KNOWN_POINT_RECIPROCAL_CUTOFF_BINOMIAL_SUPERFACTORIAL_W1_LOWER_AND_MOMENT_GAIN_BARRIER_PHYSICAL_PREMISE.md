# Physical analytic premise: ordinary native-square capture is entire in calibrated outer cutoff kappa, with derivative superfactorial cancellation

**PASS on analytic/physical premise; deterministic bounded-pose application only.** Fixed known normalized clear disk, hard annulus or admitted fixed finite concentric complex radial disk pupil with wavelength-independent normalized shape under known dilation. Unit gain, zero shift, fixed registered finite square W, known fixed point a, fixed bounded real pose set D (line interval or compact pose rectangle). True reciprocal cutoff s∈[L,S], 0<L<S, unknown arbitrary positive spectral probability including atoms. Define actual calibrated cutoff kappa=1/s∈[1/S,1/L]; this is merely the known invertible wavelength/cutoff coordinate change for the same normalized operator, not changing the physical throughput or state.

For true real positive kappa, physical normalized PSF is pi_s(x)=kappa² pi_1(kappa x), exactly by two-dimensional Fourier scaling of physical OTF H(|k|/kappa). Thus the actual point-to-square capture equals

    K(kappa,p)=kappa²/(2pi)² int_W int_{|k|≤1}
                    H(k) exp(i kappa k·(p−a+y)) dk dy.

The fixed H is normalized bounded |H|≤1, compact support |k|≤1; possible complex-zone sign changes harmless. This finite integral is **entire in complex kappa** for each real p. For p in fixed bounded D, y in W, q=k·(p−a+y) real bounded by B, absolute integrand bound |kappa|² exp(B|Im kappa|), so uniform on compact complex kappa disks and even explicit exponential type times degree 2; no physically realized response at outside/negative/complex wavelengths, no continuation of clipped H(k/kappa) pointwise prescribed. At actual real positive kappa this is exactly normalized PSF probability capture, not entrance-area gain proportional to kappa²; the latter factor is the spatial normalization Jacobian, with full PSF mass always1. No separate observed frequency.

For integer n≥2, the entire integrand differentiated n times on the real true positive kappa bracket is

    exp(i kappa q)[kappa²(iq)^n + 2n kappa(iq)^(n−1) + n(n−1)(iq)^(n−2)].

Terms absent for n=0,1. With kappa bounded, D0=max(1,B), uniform bound C(n+1)² D0^n after finite W, bounded compact frequency integration. Derivatives are mathematical, not observed jets. In particular for positive even/odd binomial masses on N+1 equally spaced calibrated kappa nodes of step h=(1/L−1/S)/N, true signed difference has full variation2 and unit probabilities. The exact Nth finite-difference identity (iterate fundamental theorem of calculus) gives absolute capture discrepancy at each real p bounded by

    2^(1−N) h^N sup_{kappa}|∂_kappa^N K(kappa,p)|
       ≤ C (N+1)² [D0(1/L−1/S)/(2N)]^N
       ≤ C' (C0/N)^N,

uniform over D, absorbing polynomial factor into fixed exponential constant. Pooled true MISS opposite HIT. This is a lower-modulus construction using original normalized true incident probabilities on the cutoff nodes, not changing pupil or collecting new spectral data; mapping nodes back by s=1/kappa keeps true positive masses, not replacing them by a density Jacobian. For spectral transport, W1 in calibrated s obeys W1_s ≥ (1/L)^−2 W1_kappa because pairwise |1/kappa−1/kappa'|≥(1/L)^−2 |kappa−kappa'|; cost relation uses known positive bracket. Exact binomial kappa W1 is node spacing, separately established via signed cumulative edges. Thus superfactorial mean error premise is physically valid in bounded pose set, distinct from merely geometric Bernstein ellipse s-coordinate bound.

**Scope:** arbitrary unknown true spectrum in fixed calibrated positive bracket, known fixed point, actual bounded real pose mean difference, known fixed pupil and unit admitted gain. No uniform bound over unbounded pose line (B grows), unknown throughput/phase, practical source preparation, finite real sampled means, noise/statistical counts or hardware/practical dose. No optical execution.
