# Fixed polynomial radial apodizer: exact signed central even part, first odd term and literal outer-edge exponent

**Author forward-operator proof for independent review.** For integer m≥1 (in particular m=2), consider the fixed known dimensionless normalized compact radial amplitude A_m(xi)=(1−|xi|²)_+^m. Under the same calibrated reciprocal-cutoff scaling s∈[L,S]⊂(0,∞), actual monochromatic normalized incoherent OTF H_m(y), y=s|k|, is the normalized pupil autocorrelation at displacement 2y. This is an ideal pupil shape assumed exactly known and invariant under wavelength dilation. Physical squared-amplitude PSF is nonnegative unit admitted mass; no equal upstream throughput between pupils, hardware/material or empirical apodization assertion. Physical H_m is strictly positive for 0≤y<1 by open disk overlap, zero for y≥1. Distinguish the positive clipped real H_m from its mathematical signed near-zero analytic germ. No inversion, count or experiment.

## 1. Literal lens and signed central parity

Put E_m=∫A_m²=pi/(2m+1). For 0≤y<1 center the two unit disks at ±y along coordinate axis 1. On the right half of their lens, u=x_1+y∈[y,1], v=x_2, a=1−u² and |v|≤sqrt(a). The two nonnegative amplitude factors there have polynomial bases a−v² and a−v²+4y(u−y). By reflection, their product integral doubles the right half. Therefore exactly

H_m(y) = [2/E_m] Σ_{k=0}^m binom(m,k)(4y)^k B(1/2,2m−k+1)
                ∫_y^1 (u−y)^k (1−u²)^{2m−k+1/2} du.               (1)

Here B is the ordinary beta integral: integrate (a−v²)^{2m−k} over |v|≤sqrt(a) to get a^{2m−k+1/2} B(1/2,2m−k+1). Formula (1) uses equal disk energy and literal cutoff only in the specified real interval; it is analytic for signed y near zero by extending the chosen analytic branch from y>0. Expand (u−y)^k=Σ_{j=0}^k binom(k,j)u^j(−y)^{k−j}. Splitting the integral ∫_y^1 into ∫_0^1−∫_0^y, each lower integral around zero has parity (−1)^{j+1} as a function of signed y, since u^j times (1−u²)^{2m−k+1/2} has parity (−1)^j. Its prefactor y^{2k−j} thus makes it odd. The even part of the native signed germ comes exactly from the constants ∫_0^1 with j even. Those are one half the full disk moments for monomials even in u. Equivalently, define a=1−|x|² on the single unit disk D; then the exact even polynomial is

Q_m(y) := [H_m^nat(y)+H_m^nat(−y)]/2
         = (1/E_m)∫_D a^m (a+4yx_1−4y²)^m dx.                    (2)

The right side is an auxiliary polynomial integral: no clipping of its second factor, not an additional transmitted field. Its odd x_1 powers integrate to zero. The literal H_m on positive near-DC is Q_m plus an odd analytic germ. It is not justified to replace the whole normalized OTF by Q_m.

## 2. Closed-form even coefficients

For integers l,b≥0, polar disk integration gives
∫_D x_1^{2l} a^b dx = pi (2l)! b!/[4^l l!(b+l+1)!].
In (2) expand the second polynomial into a^{m−k}(4yx_1−4y²)^k and then its monomials. Put j=2l and r=k−l, giving y^{2r}; then k=r+l and 0≤l≤min(r,m−r). Let q_{m,r} denote the y^{2r} coefficient. Direct substitution yields

q_{m,r} = (−1)^r (2m+1) 4^r m!/(2m−r+1)!
          Σ_{l=0}^{min(r,m−r)} (−1)^l (2m−r−l)!/[l!(r−l)!(m−r−l)!].

Evaluate the sum by the r-fold backward difference of the falling factorial (2m−r−l)_(m). Its terms for m−r−l<0 vanish as falling factorials (since 0≤r≤m and 2m−r−l≥0), so extend to l≤r. The identity ∇^r (z)_m=(m)_r (z−r)_{m−r}, where ∇f(z)=f(z)−f(z−1), gives the sum binom(m,r)(2m−2r)!/(m−r)!. Hence

**q_{m,r} = (−1)^r (2m+1) 4^r (m!)² (2m−2r)! /
           [r! (m−r)!² (2m−r+1)!],    0≤r≤m.**                   (3)

All are nonzero, alternating, q_{m,0}=1. In particular q_{m,1}=−2m(2m+1)/(2m−1), which also agrees with the ordinary translation-gradient energy calculation. For m=1 this recovers 1−6y². For canonical m=2,
Q_2(y) = 1−(20/3)y²+(80/3)y⁴
       = 7/12+(80/3)(y²−1/8)².                                  (4)
This exact even polynomial is strictly positive on the real axis. Its positivity is a mathematical parity-row property; it does not mean physical H remains nonzero outside cutoff.

## 3. True first odd coefficient

For real y≥0 small, take the first disk centered at zero and put d=2y. Equation (2) integrates over all of D; subtracting the region O_d={x∈D: |x−de_1|>1} gives the literal H_m. On O_d the two signed polynomial bases a and b=1−|x−de_1|² have a≥0, b<0. This difference equals −E_m^{-1}∫_{O_d} a^m b^m dx. The omitted strip lies in 1−d<|x|≤1, has area O(d), with |a|,|b|=O(d). Thus odd analytic remainder starts at order at least 2m+1. The first coefficient is in fact nonzero. Write x=(1−dz)(cosθ,sinθ), 0≤z≤1. Then a/d→2z, b/d→2(z+cosθ), dx=d(1−dz) dz dθ, and omitted condition converges a.e. to z+cosθ<0. Bounded dominated convergence gives, using the positive beta integrals in z and over the negative-cosine half-circle,

H_m^nat(y)−Q_m(y) = c_m y^{2m+1}+O(y^{2m+3}), where
c_m = (−1)^{m+1} 2^{4m+1} B(m+1,m+1) B(1/2,m+1)/E_m ≠0.       (5)

Indeed the inner integral over z∈[0,−cosθ] is (−1)^m(−cosθ)^{2m+1} B(m+1,m+1), with angular integral B(1/2,m+1). Analytic odd parity proved in §1 raises the next possible order to 2m+3. For m=2, c_2=−4096/(45pi). This is not a claim that *every* later odd coefficient remains nonzero, nor that pure odd spectrum recovery applies when Q_m is nonconstant.

## 4. Actual outer cutoff

Set δ=1−y≥0 in (1) and substitute u=1−δt, 0≤t≤1. Then u−y=δ(1−t), 1−u²=δ t(2−δt). Every term carries δ^{2m+3/2}. Remaining factors are analytic in δ near zero (uniform binomial expansion of (2−δt)^power) with strictly positive limit from the integrals. Thus actual physical H_m(y)=(1−y)_+^{2m+3/2} C_m(1−y) locally near y=1, with C_m analytic near zero and C_m(0)>0. One closed form for the positive leading coefficient follows by rescaling midpoint coordinates x_1=δu, x_2=sqrt(δ)v on the actual lens. At δ→0, the scaled domain converges a.e. to |v|≤sqrt(2), |u|≤A=1−v²/2; after factoring δ, the bases tend to 2(A−u) and 2(A+u). Domain uniformly bounded and scaled integrand bounded, so dominated convergence and two beta integrals yield

C_m(0) = 4^m sqrt(2) B(1/2,m+1) B(1/2,2m+2)/E_m.               (6)

m=2: actual edge vanishing order 11/2 and C_2(0)=131072 sqrt(2)/(2079 pi). This refers to the radial pupil autocorrelation, not raw detector capture or a measured line; the real kernel still clipped zero above y=1. No numerical evaluation.

## 5. Physical consequence limited to necessary exact differential row

For the same fixed m-pupil ordinary native-square model, compare actual positive unit joint measures with finite compact spatial support and arbitrary spectra on [L,S] as in preceding proofs. Complete open-real-2D pose equality implies actual pre-square Fourier equality by optical compact bandwidth, dense nonzero square factor and continuity. Along every direction the actual central signed mathematical continuation of H_m^nat(s t) times the same entire compact-source Fourier factors exists for |t|<1/S. More explicitly, for positive t, ∫ H_m^nat(s t)exp(−it e·x)dΔ=0 and analytically this holds for signed t near 0; using the opposite direction supplies ∫H_m^nat(−s t)exp(−it e·x)dΔ=0. Sum and use (2). Analyticity of the resulting entire directional polynomial-weighted source transform then yields the exact all-angle necessary distribution relation

Σ_{r=0}^m (−1)^r q_{m,r} Δ_x^r μ_{2r}=0,
μ_{2r}(E)=∫_{[L,S]×E} s^{2r} d(P^+−P^-).                      (7)

All actual weighted marginals finite by the fixed positive compact bracket. For m=2, (7) is μ0+(20/3)Δ_x μ2+(80/3)Δ_x² μ4=0. This is a fourth-order mixed-weight relation, not the parabolic m=1 direct Laplacian row; earlier inverse maximum principle/support confinement does not directly transfer. Algebraically (4) has a fixed positive lower bound and suggests a different possible support test with appropriate Helmholtz values, but this forward result neither establishes weighted absolute continuity/exterior induction nor a broad exact joint uniqueness, source-potential sign decomposition or full-law alias. Those need independent proofs. No extra frequency/derivative readout, recorded virtual channels, finite count, device realization or execution. Independent mathematical and physical reviews PASS; see accompanying receipt(s).

**Specific guarded parity-only support consequence (not a full inverse theorem).** In the m=2 model, take a real global Helmholtz test phi with Delta_x phi=−kappa² phi and phi≥0 on the whole actual admitted compact spatial support K, zero on the true world's spatial support. Testing (7) using a smooth cutoff equal to1 near K gives ∫Q_2(s kappa) phi(x) d(P+−P−)=0, as each even distribution derivative becomes its signed Helmholtz factor. Q_2≥7/12 at every real s kappa, so the positive competitor must be carried by the zero set of phi in K too. This uses only the actual parity row, even if all real frequencies at kappa are beyond the physical optical cutoff. The same value-test result can be passed through uniform Herglotz approximation on a qualifying known Dbar (both states admitted there) as in the reviewed parabolic proof. It is not an independently observed spectral/phase channel. Joint uniqueness against a broad competitor does **not** follow for m=2 until exact singular-signed-variation full-law uniqueness under this pupil has independently been established; neither arbitrary null-set support nor hole confinement is claimed here.
