# Deterministic spectral W1 ill-conditioning at a known common spatial point: exact binomial cancellation

**Independent exact modulus check.** In the held ordinary known normalized clear disk or fixed hard annulus with one known common point, arbitrary unknown spectral probabilities on a known positive compact reciprocal-cutoff bracket and exact actual native-square means over a fixed bounded pose interval/region, the inverse to the unknown spectrum in W1 cannot satisfy a common positive Hölder modulus. Even/odd binomial atomic spectra on the same fixed band have exactly W1=band width/N, cancel every polynomial spectral test of degree<N, and their actual registered square category mean difference is bounded above exponentially small by genuine spatial PSF holomorphic scaling in s. This gives an inverse-log-power lower (power 1) for the **uniform pairwise deterministic modulus**, not an upper/matching rate, pointwise fixed-baseline claim, covariance contrast or finite photon analysis. No execution.

## 1. Fixed actual source class and two normalized spectral probabilities

Same fixed calibrated normalized clear Airy or known uniform hard annulus, reciprocal outer cutoff s∈[L,S]⊂(0,∞), L<S, unit gain, zero shift, known registered finite square, one true ordinary HIT or pooled MISS per incident. Known common fixed spatial point x_0∈K_R, arbitrary unknown true positive spectral probability ν on bracket, actual joint P=ν(ds)δ_{x_0}(dx). This is a single fixed broad spectral probability prior independent of N (not a fixed bound on number of joint atoms). Choose once a fixed nondegenerate positive subinterval [a,b]⊂[L,S]. For N≥1 set h_N=(b−a)/N, s_j=a+j h_N (j=0,…,N). Define
    ν_N^+=Σ_{j even} 2^{1−N} binom(N,j) δ_{s_j},
    ν_N^−=Σ_{j odd}  2^{1−N} binom(N,j) δ_{s_j}.
Even and odd binomial sums each 2^{N−1}; both actual positive unit probability spectra on the same fixed compact calibrated bracket, distinct with disjoint support. No altered gain, normalization, point position or per-incidence spectrum observation.

Their signed difference Δ_N has total variation norm 2 (sup-event probability TV=1), signed atom coefficients 2^{1−N}(−1)^j binom(N,j). For every polynomial P of degree<N its Nth finite difference on arithmetic nodes is zero:
    ∫P(s)dΔ_N(s)=2^{1−N}Σ_{j=0}^N (−1)^j binom(N,j)P(a+jh_N)=0.
This includes constant, as required by actual true unit incidence; no moment matching of unknown aperture data alone.

## 2. Exact 1D spectral Wasserstein distance

For 0≤k≤N−1 the cumulative signed mass on [s_k,s_{k+1}) is
    C_k=2^{1−N}Σ_{j=0}^k(−1)^j binom(N,j)
       =2^{1−N}(−1)^k binom(N−1,k),
using Pascal cancellation. Total mass zero outside these N gaps. For any two probability measures on real line with finite first moments the ordinary W1 equals integral absolute difference of their cumulative functions (monotone transport). Equivalently here every coupling must transport net |C_k| mass across each adjacent gap and monotone coupling attains these costs; the dual piecewise linear Lipschitz test with derivative −sign(C_k) gives same bound. Thus exactly
    W1(ν_N^+,ν_N^−) = h_N Σ_{k=0}^{N−1}|C_k|
                      = h_N 2^{1−N} 2^{N−1}
                      = (b−a)/N .                            (1)
No factor two from probability TV conventions enters W1. Because the spatial point is fixed known and same, W1 in the joint law with ordinary product distance also equals this calibrated reciprocal-cutoff-coordinate distance; the statement here is specifically spectral W1, not wavelength in a different calibration. Both spatial marginals exactly δ_{x0}, covariance identical.

## 3. Actual bounded-pose square mean cancellation, exponential upper gap

Fix any bounded registered real pose set D with closure compact, in particular a fixed bounded nonempty open segment of a square-side-aligned line at any known transverse coordinate. At known point x_0 the actual ordinary HIT mean is
    Y_ν(p)=∫ K(s,p−x_0)dν(s),   MISS=1−Y_ν .
The actual real monochromatic normalized spatial PSF obeys pi_s(y)=s^−2 pi_1(y/s) by exact Fourier scaling H(s|k|). Compact optical support of H makes pi_1 entire in the two complex spatial coordinates by bounded finite inverse Fourier integral. Consequently the literal fixed translated square capture
    K(s,p−x_0)=∫_W s^−2 pi_1((p+u−x_0)/s)du
extends holomorphically in complex s≠0, with locally uniform bounds for bounded p,u,x. This is spatial normalized PSF continuation, not assuming the physically clipped native H(s|k|) is holomorphic in s at moving real cutoffs. Known normalized fixed operator and square essential.

Choose s_0=(a+b)/2, d=(b−a)/2. Closed complex disk |s−s_0|≤b/2 contains [a,b] strictly and satisfies |s|≥a/2>0. All p∈closure D and u in fixed finite square give a common finite bound on the displayed holomorphic integrand. This also contains a fixed nondegenerate Bernstein ellipse of [a,b]; no N-dependent analyticity neighborhood required. Direct midpoint Taylor approximation suffices: by Cauchy on radius b/2, degree N−1 Taylor polynomial P_{p,N−1} has uniform error
    sup_{p∈D,s∈[a,b]} |K(s,p−x_0)−P_{p,N−1}(s)|
      ≤ C Λ^−N,   Λ=(b/2)/d=b/(b−a)>1,                       (2)
with C independent of N or pose in D, using common geometric tail bound. Works for known unit clear/annulus and arbitrary fixed aperture width. This is a bound on a true probability kernel's approximation, not an externally measured complex value or noisy extrapolation.

By exact finite-difference polynomial cancellation,
    Y_{ν_N^+}(p)−Y_{ν_N^−}(p)
      =∫[K(s,p−x_0)−P_{p,N−1}(s)]dΔ_N(s).
The total variation norm 2 gives
    sup_{p∈D}|Y_{ν_N^+}(p)−Y_{ν_N^−}(p)|≤ 2C Λ^−N.            (3)
True ordinary MISS difference is minus HIT, so same upper for complete two-category gap in maximum-component sup convention (L1 category norm factor2; record-probability TV is |HIT gap|). No separate Fourier samples, intensity normalization, or physical source smoothness needed. Uniform bound derived only for fixed bounded pose sets; do NOT assert this holomorphic uniform s-bound for an unbounded whole pose line.

If D contains a nonempty open segment of a real side-aligned registered line, accepted known-point one-line weighted Abel theorem gives exact spectrum uniqueness from complete means there. Thus these distinct spectral probabilities give distinct exact line traces (gap nonzero at every N), arbitrarily close in sup as (3); likewise a nonempty open 2D patch by singular truth theorem. This is not an exact full-law alias.

## 4. Deterministic lower modulus and scope

Let omega(delta) be supremum of W1(ν,ν′) over all pairs of true spectral probabilities on the fixed known bracket at this same known point whose actual complete mean-field gap on fixed bounded D is at most delta. For sufficiently small dimensionless probability gap delta>0, choose N=max(1,ceil(log(C_*/delta)/log Λ)) with fixed C_*≥2C. Equations (1),(3) give
    omega(delta) ≥ (b−a)/N ≥ c/[1+log(1/delta)]
for a fixed c>0 and sufficiently small delta. In particular no uniform positive-exponent Hölder bound omega(delta)≤C′delta^alpha, alpha>0, is possible on this arbitrary spectral probability prior. This is only a **lower bound** on the deterministic inverse modulus, no asserted optimality or upper/log matching. The compared spectra depend on delta and their site count grows, so does not show pointwise failure of a Hölder inverse relative to one fixed true spectrum, or failure of a fixed finite-parametric-class guarantee. Compact weak spectral topology on fixed bracket and exact line uniqueness are consistent with some common W1 modulus tending zero; our result constrains how fast any such uniform modulus can shrink.

Both sources same known spatial point, actual unit incident probability and calibrated cutoff. No covariance instability, unknown point offset, spectral density regularity premise, unknown calibration/nonunit survival extension, finite sampled or noisy photon estimation, statistical risk, dose threshold or numerical work. Independent review requested.
