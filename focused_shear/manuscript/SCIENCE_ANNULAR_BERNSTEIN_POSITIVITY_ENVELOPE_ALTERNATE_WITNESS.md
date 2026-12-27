**New recovery-stage analytic proof, independently static mathematical PASS.** A priori new compact bump geometry, exact Bernstein balanced derivative bound improves sufficient positivity amplitude certificate by >0.5·10^476, still extremely conservative and not optimal physical signal. Frozen actual one-shot unchanged, no new numerical result or parameter selection.

# Why the tiny annular witness amplitude is so small, and a sharper a priori compact-source certificate

**Author analytic note; no execution, retuning or altered claim for the already executed illustration.** This proposes a separate possible physical witness/envelope using the same exact annular Green spectral polynomial, and improves its sufficient positivity bound by explicit analytic estimates. The executed pinned source and its observed results remain unchanged. There is no claim that the new sufficient amplitude is an optimal physical amplitude, a practically visible contrast, or a minimax lower for real optics. No numerical coefficient generation, source sweep, fit, or optical run.

## 1. Audit of the cost in the already executed witness

The locked hard-annular [1,2],ρ=1/2 touching generator math prereg was optics_annular_touching_half_1_2_actual_positive_witness_factorized_generator_math_prelock_20261223.md. It fixed the exact scalar Green polynomial F(s,z)=∑_{m≤J}z^m f_m(s), degree bound J≤276, exact cubic moment ∫_1^2 s³ f_0(s)ds=243, and W-based rational upper B_F on sup_s∑_m |f_m(s)|. The compact normalized 1D polynomial bump used half-width R_0=1/4 and N=556; its derivative estimate was the very conservative monomial-coefficient bound. After convolving the product with the fixed unit nonnegative radial mollifier of radius 1/8, the old common spatial derivative bound was

B_old = C_N(R_0)² 2^{2N+277}(8N)^554,
C_N(R_0)=2/I_N,   I_N=∏_{j=1}^N 2j/(2j+1).

Here 554=2·276+2 is the maximum spatial spin-Laplacian order. The factor 2^{277} is the sum of absolute derivative coefficients of (−Δ)^276 T, T=∂_1²−∂_2². The two 2^N factors reflect absolute monomial binomial coefficients of the two coordinate polynomial bumps; (8N)^554 comes from bounding falling factorials by unrestricted powers and working on a narrow radius. This is a certificate for sup absolute conditional density change, not its measured or exact actual supremum.

The amplitude used in the frozen source was exactly

ε_old = 1/[64(1+B_F B_old+B_old+(4/15)243)].

The extra B_old certified the same-amplitude constant-spin negative control; the last term guarded the actual selected covariance. The huge denominator in B_old is thus a real cost of this chosen conservative proof, not an optical intensity floor or a photon shot-noise estimate.

One can assess the magnitude without reading or tuning on the numerical transfer outcomes. Since 2j/(2j+1)≥j/(j+1), 1/(N+1)≤I_N≤1 and hence 2≤C_N≤1114. Therefore log10 B_old = 1389 log10 2 +554 log10 4448 +2log10 C_N, roughly 2440–2445 decimal orders (the 554 derivative powers supply about 2021, powers of two about 418). The root-reported actual frozen ε near 10^-2702 is consistent with an additional roughly 255–261 decimal orders from the factorized spectral coefficient norm B_F+1 and fixed amplitude denominator. This last estimate is descriptive after the already observed run, not a source selection rule or independently recomputed B_F. The selected covariance matrix contrast was likewise tiny. The dominant known certificate cost is the deliberately loose bound on very high spatial derivatives, not the accuracy of the tiny scalar optical integration; tightening π/series arithmetic would not improve positivity.

## 2. A new fixed analytic bump choice and a Bernstein rather than monomial derivative bound

Retain the *same exact spectral polynomial* F and the same N=556, but for a separate possible witness use half-width R=7/16, chosen solely from the fixed reserve geometry before any new output: sqrt(2)R+1/8<3/4 holds since 7sqrt(2)+2<12. Thus the square support of the product bump plus the same mollifier fits strictly inside the very same radial baseline plateau. There is no enlarged physical support prior, new optical operator, new probe, or output-dependent change. The original R=1/4 version can also use the sharper derivative argument below without changing its support (as a new analytical certificate, not as a retrospective change to the executed source).

For any such positive fixed half-width R define

p_N^R(v)=C_N(R)(1−(v/R)^2)^N 1_{|v|≤R},
C_N(R)=1/(2R I_N).

It is compact C^{N−1} and unit normalized. Convolve p_N^R⊗p_N^R with the very same fixed normalized nonnegative smooth radial mollifier ζ of radius1/8, giving a smooth compact centered even unit bump χ_R. Derivatives through order554<N of the product are legitimate ordinary compact derivatives and agree after convolution with the corresponding distribution derivatives. The mollifier contracts their sup norms by its unit L¹ norm, exactly as in the old source.

A substantially better global envelope follows from expressing the polynomial in the Bernstein basis, not taking absolute monomial coefficients. Put t=(v/R+1)/2∈[0,1], and B_{i,n}(t)=binom(n,i)t^i(1−t)^{n−i}. Since 1−(v/R)^2=4t(1−t),

(1−(v/R)^2)^N = C_B B_{N,2N}(t),      C_B=4^N/binom(2N,N).

The central binomial coefficient is the largest of the 2N+1 coefficients summing to 4^N, hence 1≤C_B≤2N+1=1113. The derivative formula

D_t^k B_{N,2N}
  = (2N)_k ∑_{j=0}^k (−1)^{k−j} binom(k,j) B_{N−j,2N−k}

follows by iterating D_tB_{i,n}=n(B_{i−1,n−1}−B_{i,n−1}); (a)_k=a(a−1)…(a−k+1) here denotes a falling factorial. For 0≤k≤554<N all the basis indices N−j are valid and distinct. Their basis functions are nonnegative and their sum over any subset is at most one. Hence the absolute value of the sum is no more than max_j binom(k,j)≤2^k. Converting derivative back to v,

∥(p_N^R)^(k)∥∞
≤ C_N(R) C_B (2R)^(-k)(2N)_k binom(k,floor(k/2))
≤ C_N(R) C_B R^(-k)(2N)_k.                       (1)

This is an analytic absolute bound even near the bump's compact endpoints. Extension by zero matches derivatives through needed orders because the polynomial vanishes to order N at each endpoint; convolution preserves this bound. Unlike the old monomial norm bound, (1) avoids a factor 2^N for each coordinate and uses falling rather than unrestricted factorial powers.

For any mixed derivative of total order K=k_1+k_2≤554, the product bound after the same mollifier is

∥∂_1^k1∂_2^k2 χ_R∥∞≤C_N(R)² C_B² R^(-K)(2N)_{k_1}(2N)_{k_2}.

The product of falling factorials at fixed K is maximized by the two orders differing by at most one: if k_1≥k_2+2, moving one decrement from k_1 to k_2 multiplies it by (2N−k_2)/(2N−k_1+1)>1. All remaining factors increase with K up to 554, since 2N−k>1 and R<1. In particular, for a spin-Laplacian term with 0≤m≤276 an explicit order-dependent bound is

D_m(R)=C_N(R)² C_B² 2^{m+1} R^{−2m−2}[(2N)_{m+1}]².    (2)

The factor 2^{m+1} is the same safe binomial bound on the differential operator coefficients; no cancellation between its partial derivatives is assumed. It is increasing in m. A new common spatial bound is therefore

B_new(R)=D_276(R)=C_N(R)² C_B²·2^277·R^-554·[(1112)_277]².

All these quantities have exact rational definitions and require no optical calculations or source samples. The bump remains unit and centered, so its exact spin second moment is still 2diag(1,−1); the selected cubic covariance contrast of the new physical pair is unchanged per unit amplitude. No exact optical-law null is lost by replacing the common compact bump.

## 3. An explicit conservative bound on the improvement, not just a conjectured smaller norm

The old bound used R_0=1/4, C_N(R_0)=2/I_N. The ratio of new to old certificate is

B_new(R)/B_old
 = (R_0/R)^(554+2) (C_B/2^N)^2 [ (1112)_277 / 1112^277 ]².

Indeed C_N(R)/C_N(R_0)=R_0/R; old derivative scale (8N)^554 equals (2N/R_0)^554. The two exact binomial denominators and falling factorials all have the stated powers. Applying log(1−u)≤−u yields

[(1112)_277/1112^277]²
=∏_{j=0}^{276}(1−j/1112)^2
≤exp[−276·277/1112].

For R=7/16, R_0/R=4/7 and C_B≤1113, so

B_new/B_old ≤ (4/7)^556 (1113)^2 2^-1112 exp[−276·277/1112]
< 10^-476.

Here is an entirely elementary safe decimal exponent fence: 2^-1112<10^-333 from 2^10>10^3; (1113)^2<10^7; (4/7)^9<10^-2 and 556≥9·61, hence the width factor<10^-122; 276·277/1112>68 and 28 log 10<67.2 so the last factor<10^-28. Summing the safe exponents gives −333+7−122−28=−476. Using the old half-width R=1/4 alone drops the width factor but still certifies B_new(R_0)/B_old<10^-354. These are conservative guaranteed improvements to the specified envelope, not fitted estimates of exact derivative suprema.

Use the same fixed spectral coefficient bound B_F and define the **new proposed pair's own** sufficient rational amplitude

ε_new=1/[64(1+(B_F+1)B_new(R)+(4/15)243)].

The unchanged fixed baseline has floor >1/4 throughout the new bump's support, so ε_new B_F B_new<1/64 ensures positivity and preserves flux and centroid. The same ε_new certifies the constant-spin physical negative since ε_new B_new<1/64. The covariance guard is identical to the old rule. Hence it builds a valid positive compact touching alias in the same class, using the exact Green spectral polynomial, not an image closeness argument. Let Y=1+(4/15)243<66; since B_new>2^277>Y, (B_F+1)B_new>Y. Consequently

ε_new/ε_old
≥ B_old/(2 B_new) > (1/2)·10^476

for R=7/16, and analogously >(1/2)·10^354 for old R_0 with the sharper bound. This substantial multiplicative gain is for these sufficient analytical positivity amplitudes, not a claim that either is the largest physically valid amplitude. The executed witness had a different frozen envelope and recorded ε; do not alter that record or repeat its test. Even hundreds of orders of improvement would leave the basic certificate extremely conservative; no practical sensitivity claim follows. The use of high polynomial order in the source and the fixed compact support remains the governing cost.

## 4. A sharper local coupled coefficient-norm option, with a rigorous no-worse comparison but no asserted numerical gain

A separate purely exact norm improvement can avoid treating the worst spatial derivative order as the cost of *every* spectral coefficient. It does not require any source-dependent trial output or optical evaluation.

Let F(s,z)=∑_{m≤J} z^m f_m(s) be the frozen exact polynomial, deg_s≤d=67. On the actual admitted interval put t=s−1∈[0,1]. Express each f_m in the same degree-d Bernstein basis,

f_m(1+t)=∑_{i=0}^d β_{i,m}B_{i,d}(t).

These β are rational and can be defined exactly before any prospective generator run. The conversion is elementary: for 0≤k≤d the monomial t^k has degree-d Bernstein coefficients binom(i,k)/binom(d,k) for i≥k and zero otherwise (derive from the binomial identity for B_{i,d} times binom(i,k)). They all lie in [0,1]. For s^a=(1+t)^a its Bernstein coefficients are therefore nonnegative and ≤2^a. If f_m(s)=∑_a v_{a,m}s^a, it follows

max_i |β_{i,m}| ≤∑_a |v_{a,m}|2^a.

Since nonnegative Bernstein basis values sum to one, for every s in [1,2] the actual signed lift is bounded in spatial sup norm by the **derivative-weighted local bank**

B_local(R)=max_{0≤i≤d} ∑_{m=0}^J |β_{i,m}| D_m(R),

where D_m(R) is (2), rather than ∑_m|f_m(s)| times the worst order276 envelope. Indeed by triangle inequality in the local Bernstein representation,

∑_m |f_m(s)| D_m ≤∑_i B_{i,d}(s−1)∑_m |β_{i,m}| D_m ≤B_local.

Therefore the full lifted sum is bounded by B_local, and

B_local(R) ≤∑_{a,m}|v_{a,m}|2^a D_m(R)
≤W(F) B_new(R) ≤ B_F B_new(R).

The last inequality is precisely the frozen factorized derivative/weight bound, not an estimate of an observed array. Since D_0≤B_new, the positive amplitude 1/[64(1+B_local+D_0+(4/15)243)] is at least ε_new and is another strictly predefinable new certificate. It covers the constant-spin physical negative using D_0 and preserves all exact source moments. It does not assert a better numerical constant beyond the no-worse inequality until actual exact coefficient conversion is independently authorized and verified. If the exact F is high degree or suffers cancellation, this local bank may materially help; it need not help by any fixed further factor across all admissible coefficients. Evaluating it for the pinned prior source would be a new exact algebraic result, not an optical test or a rerun of the consumed illustration. No such computation is performed here.

## 5. Why a low-order envelope alone cannot erase the charge

The high derivative cost arises because each exact z^m factor is realized as (−Δ)^m Tχ on compact physical sources. A uniform low-order spatial derivative bound alone does not control derivatives at order 554. This is not merely a poor choice of polynomial coordinates. For example any one-dimensional nonnegative C^k unit bump supported in [−R,R], with derivatives through k−1 zero at the support boundary, obeys the elementary necessary sup derivative bound

∥p^(k)∥∞ ≥ (k+1)!/(2R)^{k+1},

because Taylor's integral formula from −R gives p(v)≤∥p^(k)∥∞ (v+R)^k/k!, and integration over the support gives one. Thus trying to bound every high derivative separately for a fixed compact unit bump necessarily incurs large order-dependent costs. This scalar observation is not a lower bound on the full coupled spin-Laplacian sum or on any maximum admissible source amplitude. It merely explains why no fixed low-order source envelope suffices to certify the explicit high-order lift without additional structure. A different true optical null of lower polynomial z order, or an exact cancellation bound on the coupled spatial sum, could change the construction materially; neither has been established here.

The new explicit positive amplitude gain above is a safe, analytic improvement within the same compact support geometry. The separate large-support candidate from Lower uses a different support reserve and answers a different question. No claim about reducing the actual scalar annihilator degree or a globally optimized source follows. This note does not use the prior tiny diagnostic normal/negative outputs to choose an amplitude or retune a consumed run; the bump half-width, derivative bound and local coefficient recipe follow solely from the fixed baseline geometry and exact polynomial representation. Independent audit is required before any new witness or numeric comparison is produced.
