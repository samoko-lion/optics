**Stage v141: independent mathematical and physical-scope static reviews PASS. Deterministic field inverse scope, no finite-count statistical claim or new execution.**

# Two known atoms under a fixed finite C^r spectral-weight envelope: quantitative deterministic joint-TV ill-conditioning

**Exact constructive stability bound, not finite-count/statistical or optimality result.** In the same calibrated known normalized hard annular actual registered-square model, a fixed finite smoothness cap on true color-dependent mixture weights does not yield any positive Hölder joint-TV inverse modulus, even for two fixed known distinct atom locations. Use globally C^r compact spectral perturbations orthogonal to low polynomials in the actual positive true q measure (no analytic q assumption). Actual monochromatic square-capture probabilities are holomorphic in complex inverse-cutoff s on a protected disk about a positive band by spatial PSF scaling, despite nonanalytic clipped Fourier cutoffs. Uniform Taylor tails yield exponentially small actual pose field changes; the regularized signed-joint TV contrast has explicit polynomial lower scale. This gives a lower bound of inverse-log power type for a deterministic TV modulus, not a matching upper or rate. No covariance instability, physical alias, dose, computation or new measurement.

## 1. Fixed true source/model and complex capture guard

Same known normalized exceptional hard annulus rho=√2−1, c=1/rho, B1=[1,c], B2=[c²,c³], U union. True positive continuous q on the fixed full spectral bracket, ν(ds)=q(s)ds, fixed per-color unit mass, zero chromatic shift, known registered finite square aperture Q, fixed common compact spatial disk K_R, R>0. Actual categorical union HIT T, complement HIT O, MISS exhaust one true incident record. Fix any bounded native pose region D with a nonempty open 2D subpatch, hence compact closure. Choose two distinct fixed known interior point locations x_A,x_B of K_R. True baseline conditional profile (δ_A+δ_B)/2, with all non-varied colors kept fixed.

Choose any fixed compact subinterval [a,b] with 1<a<b<c strictly in B1; L=b−a, s_0=(a+b)/2, d=L/2. Fix any finite nonnegative integer r (regularity order), e.g. r≥1 for smoothness. Constants below may depend on r,a,b,q,R,D, aperture and fixed pupil, but not n.

The physical normalized PSF for real positive s obeys
    π_s(x)=s^−2 π_1(x/s),                                        (1)
because its true OTF on the spatial Fourier plane is H_rho(s|k|). Under Fourier convention e^(-ik·x), the native normalized PSF π_1 extends to an entire function in spatial coordinates z∈C² via the inverse Fourier integral
    π_1(z)=(2π)^−2∫_{|k|≤1}H_rho(|k|) exp(i k·z) dk .
The physical normalized H is bounded, compactly supported in the stated normalized radius, so this integral defines a jointly entire function, with absolute bound C_H exp(|Im z|) and local differentiation by dominated compact integration. Fourier scaling gives (1) on real physical s. Holomorphic evaluation s↦s^−2 π_1(y/s) for fixed real y is defined for complex s≠0; this is continuation of the *spatial normalized PSF*, not replacement of the clipped optical transfer H_rho(st) by an unjustified complex branch integral.

The literal actual capture kernel for a centered square Q translated to p is
    K_p(s,x)=∫_Q s^−2 π_1((p+z−x)/s) dz                      (2)
on real positive s. It therefore admits the holomorphic continuation of this expression in s≠0: finite square integration and locally uniform entire PSF bounds justify differentiation/Morera. Choose the protected complex disk |s−s_0|≤b/2, containing [a,b] strictly inside because d<b/2, and satisfying |s|≥a/2>0 (s_0−b/2=a/2). With p∈closure D, x=x_A or x_B and z∈Q bounded uniformly in norm, the arguments |(p+z−x)/s| are uniformly bounded there. Thus K_p(s,x) uniformly holomorphic and bounded on this disk and an open neighborhood of it. No differentiability assumption on q enters this extension. In particular for the real difference F_p(s)=K_p(s,x_A)−K_p(s,x_B), Taylor polynomial L_{p,n-1}(s) at s_0 of degree ≤n−1, Cauchy coefficient estimate and geometric tail give
    sup_{p∈D, s∈[a,b]}|F_p(s)−L_{p,n-1}(s)| ≤ C_K Λ^−n,
    Λ=(b/2)/d=b/(b−a)>1,                                       (3)
with finite uniform C_K (compact PSF bound times 1/(1−Λ^-1)). This is a genuine deterministic protected-band holomorphic guard of the actual translated fixed square capture, not an assumption of native Fourier-response analyticity at real s-moving edges.

## 2. Actual q-weighted smooth cancellation polynomial

For s∈[a,b] put
    χ(s)=[4(s−a)(b−s)/L²]^{r+1},
and put χ=0 outside. It is nonnegative, ≤1, strictly positive in the interior, has zero derivatives through order r at both endpoints, and its zero extension is globally C^r on the spectral bracket. For each integer n≥1, let p_n be a real polynomial of degree n orthonormal to degrees less than n for the strictly positive interior finite measure q(s)χ(s)ds:
    ∫_a^b qχ p_n² ds=1,
    ∫_a^b qχ p_n P ds=0  for every polynomial P of degree <n. (4)
Real Gram–Schmidt exists because the weight is positive on the open interval so no nonzero polynomial has zero squared norm; actual q only continuous positive, does NOT need analytic extension. Define g_n=χ p_n by zero extension. Then g_n is genuine C^r on full bracket with fixed compact perturbation support inside B1, and the true weighted moments ∫ q g_n P vanish through degree n−1, including constant.

We need uniform derivative and nonvanishing TV bounds after scaling. Set S_n=||p_n||∞,[a,b]>0. Markov polynomial inequality on an interval gives ||p_n'||∞≤(2n²/L) S_n. Choose δ_n=L/[8(n+1)^2]. There is an interval of length δ_n within [a,b] adjoining a maximizer of |p_n|, since δ_n<L/2. On this interval |p_n|≥3S_n/4 by the derivative bound. On its middle half both distances s−a and b−s at least δ_n/4, and at least one is ≥L/2. Hence χ≥(δ_n/(2L))^{r+1} on that middle half. Since q floor positive on [a,b], normalization (4) implies
    1 ≥ (3S_n/4)^2 (min q) (δ_n/2) (δ_n/(2L))^{r+1}.
Thus for a finite C_A
    S_n≤C_A (n+1)^{r+2}.                                        (5)
Repeated Markov bounds ||p_n^{(j)}||∞≤(2n²/L)^j S_n for all fixed 0≤j≤r (derivatives beyond degree zero), and fixed finite χ derivatives imply for C_B≥1
    ||g_n||_{C^r([full bracket])}≤C_B (n+1)^{3r+2}.              (6)
Here norm is max over function and derivative sup norms through order r, globally matched at a,b by χ vanishing to order r+1. All constants independent n. From (4),
    ∫ q|g_n| ds =∫ qχ|p_n| ds≥1/S_n ≥ C_A^−1(n+1)^−(r+2),    (7)
because ∫qχ p_n² ≤ S_n ∫qχ |p_n|. Also ∫q|g_n|≤(∫qχ)^{1/2} by Cauchy–Schwarz. No root placement, spectral variational computation, or polynomial evaluation required.

## 3. Positive truth families with deterministic joint-TV gap and true field near-equality

Fix ε_0∈(0,1/4], α_n=ε_0 C_B^−1 (n+1)^−(3r+2). Let
    μ_{n,s}^+=(1/2+α_n g_n(s)) δ_A+(1/2−α_n g_n(s)) δ_B,
    μ_{n,s}^-=(1/2−α_n g_n(s)) δ_A+(1/2+α_n g_n(s)) δ_B.
These are actual normalized probabilities at every admitted color, weights within [1/4,3/4] by (6), with common fixed C^r envelope on their deviations from 1/2 of at most ε_0; outside [a,b] identical baseline. Locations are unchanged and known. For r≥1 the derivatives through order r of the actual weights are uniformly bounded as part of this explicit smooth prior. No unknown calibration, varied true q or spectral observation assumption.

Let M_n^± be the true selected joint measure ν(ds) μ_{n,s}^±(dx), m=ν(U)>0. Distinct atoms give exact total variation norm of signed measure Δ_n=M_n^+−M_n^-:
    ||Δ_n||_var=4α_n ∫ q|g_n|ds
       ≥ C_T (n+1)^−(4r+4),                                   (8)
where C_T=4ε_0/(C_B C_A)>0. For the normalized selected joint probabilities M_n^±/m, sup-event TV is half this divided by m. Distance in either convention from fixed baseline M^0 is exactly half of the pair distance. If considering full true incident probability across additional unchanged colors, same signed measure variation contribution holds without renormalizing selected mass. No use of TV symbol for photon mean difference. Each contrast nonzero by orthonormality; each itself tends to baseline even in joint TV by α_n→0 and the above L1 upper bound. Unlike unrestricted oscillatory-weight discontinuity, this proves deterioration of the deterministic inverse modulus under fixed finite smoothness cap, not failure of pointwise joint-TV convergence in this capped class.

The actual union HIT mean difference is
    T_n^+(p)−T_n^-(p)=2α_n∫_a^b qχ p_n(s) F_p(s) ds
                    =2α_n∫_a^b qχ p_n(s)[F_p(s)−L_{p,n-1}(s)]ds .
The second equality is exact by true q-weighted cancellation (4); only Taylor residual from actual capture enters. Equations (3),(7) upper L1 bound yield
    sup_{p∈D}|T_n^+(p)−T_n^-(p)|
      ≤ 2 C_K (∫_a^b qχds)^(1/2) α_n Λ^−n .                   (9)
The complement HIT O is exactly unchanged because support perturbation only interior selected B1; true MISS difference minus T by known exhaustive record normalization. Hence full actual category field gap in sup norm (maximum category component) satisfies (9). Field gap from baseline half. All comparisons use the original q and fixed true positions, capture and labels. No additional Fourier observations; no Poisson/binomial or risk model involved.

Every source here has an integrated spatial marginal supported on two fixed points, so actual exact one-singular-positive-world uniqueness against broad compact class implies distinct true source joint laws cannot have equal complete actual mean fields on the open native pose patch. Thus gap is strictly positive for each n, tending exponentially small in this upper estimate, not exact alias.

## 4. Deterministic ill-conditioning consequence and limits

For a pointwise inverse modulus in joint TV at the baseline within this fixed C^r weight envelope, (8),(9) (half distances for baseline) preclude every positive Hölder exponent: for any constants C,β>0, a bound TV(M,M^0)≤C||F(M)−F(M^0)||^β would give polynomial lower in n versus exponentially decaying upper, impossible. In TV here use either fixed-mass signed variation or normalized probability convention specified above. More explicitly writing ω(δ)=sup of joint-TV baseline distances over such truth competitors with actual field gap ≤δ, for sufficiently small δ>0 choose n=max(1,ceil(log(C_*/δ)/log Λ)) with C_* fixed dominating upper constants in (9) including α_n≤ε_0. Then the baseline field gap≤δ and (8) gives
    ω(δ) ≥ C'_r (1+log(1/δ))^−(4r+4)
for an appropriate fixed positive constant and small dimensionless probability gap δ. This is a constructive lower bound only, no matching upper, no optimal exponent and no finite count interpretation. Fixed analytic (all-order) weight envelopes or joint spectral regularity different from the finite C^r prior are not asserted to obey this lower. The case r=0 gives a continuous bounded family with this same ill-conditioning, not a universal instability conclusion for stronger spectral analytic priors.

The integrated color perturbation is exactly zero on [a,b] by (4) for n≥1. Consequently group spatial aggregates, their raw moments and centered covariance are **unchanged** between these worlds and baseline; the example demonstrates instability specifically of full conditional joint-TV inversion, not covariance estimation, shear or spatial atom localization. It is consistent with preceding weak joint inverse continuity on bounded unknown atom class and pointwise uniqueness. No finite-dose lower or upper threshold, statistical risk, apparatus transfer, numerical optimization, original music or execution. Independent mathematical and physical-scope review requested.
