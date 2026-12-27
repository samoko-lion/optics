# Physical tail and regularity premises for deterministic bounded-line spectral inverse continuation

**PASS for the listed actual kernel bounds, no noisy upper or optical execution.** Same fixed known normalized clear disk or hard annulus, and admitted finite concentric complex disk-sum pupil A(ξ)=sum_j c_j 1_{D_{r_j}} with fixed wavelength-invariant normalized shape, actual outer radius1, calibrated reciprocal-cutoff bracket [L,S] strictly positive, unit gain, zero shift, registered finite centered square W side w. Real unknown spectral positive probability, one common spatial point (known/fixed or compact bound as needed). True ordinary HIT or pooled MISS. Bounds below deterministic, constants may depend on fixed pupil, bracket, square and fixed spatial/line geometry.

## 1. Literal normalized PSF far-field bound

Let E=int |A(ξ)|²dξ>0 and use actual normalized OTF H(k)=E^-1 int A(ξ)conjugate(A(ξ+2k))dξ in dimensionless frequency convention, supported |k|≤1. The actual normalized spatial intensity at s=1 under exp(−ik·x) transform is

    pi_1(x)=|Ahat(x/2)|²/[4(2pi)² E],

up to irrelevant sign x/2 (radial A), from autocorrelation Fourier/inverse scaling v=2k; Plancherel gives mass1. Here Ahat(z)=int A(ξ)exp(−iz·ξ)dξ for real spatial frequency z. This is the physical squared-amplitude intensity, not an arbitrary analytic transfer.

For a single real disk radius r>0, |1_Dhat(z)|≤pi r² trivially. For z≠0, divergence theorem on the disk applied to exp(−iz·ξ) z/|z| gives

    |1_Dhat(z)| ≤ (1/|z|) int_{∂D} |(z/|z|)·n| dσ
                   ≤ 2pi r/|z|.

Finite complex coefficients obey triangle bound C min(1,1/|z|) for Ahat, with finite constants from sum_j |c_j|r_j and sum_j |c_j|r_j². It follows that **actual real intensity** pi_1(x)≤C/(1+|x|²). This conservative disk boundary bound is sufficient; no large-argument Bessel asymptotic or spurious finite ordinary spatial moment needed. The 2D inverse-square bound alone is not an integrability certificate in dimension 2; actual mass normalization follows above. A fixed known hard annulus is difference of two disks, clear one disk; all bounds include finite complex zone steps. Noncentral OTF sign changes do not affect physical nonnegative intensity or these estimates.

For actual positive calibrated s, pi_s(y)=s^-2 pi_1(y/s), so uniformly for s∈[L,S],

    0≤pi_s(y)≤C/(s²+|y|²)≤C'/(1+|y|²).

Actual real point-to-square capture K_s(p−x)=int_W pi_s(p+u−x)du obeys the corresponding finite-square tail. On actual side-aligned horizontal line p=(t,b_0) (fixed b_0) and common x in K_R, |p+u−x|≥|t|−R−w/2. Thus for large |t|≥2(R+w/2)+1 this norm≥|t|/2, and using K_s≤1 on bounded t,

    0≤K_s((t,b_0)−x)≤C_line/(1+t²)

uniform in allowed true colors and compact point positions. Positive spectral probability mixture preserves same bound; a signed difference of two such mixtures has absolute line tail ≤2C_line/(1+t²), integral outside |t|>T ≤4C_line/T for T≥1. This is an actual real-line tail, not a complex pose estimate or a finite-count measured tail. No guarantee of finite first absolute moment in t from this conservative bound alone.

## 2. Actual bounded spatial derivatives and radial OTF Lipschitz

The true real monochromatic transfer H(s|k|) is bounded in modulus≤1 by normalized autocorrelation and supported |k|≤1/L uniformly in s. For actual PSF Fourier integral, differentiation in real spatial position under compact support gives each spatial first derivative bounded by (2pi)^-2 int_{|k|≤1/L}|k| dk, finite. Actual square capture gradient in real p (or source x) then bounded by this constant times known finite area |W|; same uniform first derivative bound for spectral mixture and twice for differences. This does not claim s derivatives uniform over unbounded p or spatial PSF variance. Bandwidth gives entire pose analytic functions and analogous fixed-order spatial derivative bounds if needed.

The physical OTF of the finite disk-sum pupil is globally Lipschitz, even with complex phases. To see this directly, disk translation in L1 satisfies

    ||1_D(·+v)−1_D(·+v')||_1 ≤ 4 r |v−v'|

for disk radius r: rotate translation difference along a coordinate axis, slice by the other coordinate to intervals translated by |v−v'|, each symmetric-difference length≤2|v−v'|, integrate cross-section coordinates over length 2r. Thus

    ||A(·+v)−A(·+v')||_1 ≤ 4(sum_j |c_j| r_j)|v−v'|.

Difference of actual autocorrelations bounded by ||A||_∞ times that L1 quantity, and physical displacement is 2k. Hence known normalized H(k) globally Lipschitz with finite constant 8||A||_∞(sum |c_j|r_j)/E. This applies across true clipping edges, no branch derivatives needed. Restrict radial r≥0 to get |H(r)−H(r')|≤C_Hlip |r−r'|; radial even shape follows concentric pupil. Consequently true spectral radial aggregate B_ν(r)=int H(s r)dν(s) has global Lip ≤ S C_Hlip, magnitude≤1, support r≤K=1/L. For signed differences of true probability spectra multiply by TV≤2. No assumed nonnegative H away DC; modulus and Lipschitz sufficient.

## 3. Transverse actual line Fourier inner function is Lipschitz

For centered known square side w, longitudinal/transverse factor A_w(v)=int_{−w/2}^{w/2}e^(−ivz)dz, |A_w(v)|≤w. From actual line trace inverse Fourier slice (not a stripe projection), for known or fixed true transverse offset d,

    T(u)=int_R A_w(v) cos(d v) B_ν(sqrt(u²+v²)) dv,

or use true signed spectral difference B. Compact support implies only |v|≤K contributes for all real u; ||B||∞ finite and Lip as above. Since Euclidean norm is 1-Lipschitz in u,

    |T(u)−T(u')|≤2K w Lip(B)|u−u'|,

globally on real axis, with |T|≤2K w ||B||∞ and support |u|≤K. Fixed d real, no assumption about sign of cos weight. For comparison of same known point this applies directly to B difference; for differing points/offsets one may bound each T separately, not pretend same d. Longitudinal sinc zeros can be handled in a later deterministic modulus using this real continuity/Lipschitz, not a claim of stable division at zero.

**Scope:** Known normalized fixed pupil/scale, true unit-gain ordinary point source and native-square means, fixed real line and positive compact color bracket. These far-field tails, real pose derivative bounds, radial OTF and actual transverse inner Lipschitz statements are independent of spectral regularity/atoms. They are premises only, not a bound on final spectral inverse, unknown optical calibration, underflow/edge positivity, experiment, noise, finite photon risk or hardware. No optical computation.
