<!-- Independent mathematical and physical scope reviews PASS. New proof record, not recovered original bytes. -->

# Genuine single-color diffuse truth versus positive continuous-spectrum broad compact complete-law alias, every fixed integer polynomial pupil

**Author counterexample, conditional on accepted all-m actual clipped ODE.** For every fixed known integer m>=1 pupil A_m=(1-|xi|²)^m_+, known calibrated compact positive nondegenerate cutoff bracket [L,S], and any prescribed single true cutoff s_* strictly inside (L,S), construct a positive unit true source with spectral marginal exactly δ_(s_*) and diffuse compact spatial density, and a second positive unit joint source having absolutely continuous non-monochromatic spectral marginal and compact diffuse spatial density. They give precisely identical actual ordinary registered-square HIT/MISS law for every real pose under the same pupil/gain/registration. A sufficiently broad but explicitly finite common spatial support disk is used. This is neither a counterexample for all small prescribed radii nor for the singular-spatial-truth theorem; both source worlds diffuse. It disproves general one-monochromatic-truth identification against the broad arbitrary-spectrum positive compact competitor class under this pupil. Not the separate two-endpoint true-color construction. No numerical execution, counts or covariance claim.

## 1. Actual compact adjoint and a piecewise quadratic auxiliary in spectral variable

Use predecessor actual physical clipped ODE (with C² outer edge) and raw polynomial adjoint:
 SCIENCE_INTEGER_POLYNOMIAL_APODIZER_ACTUAL_CLIPPED_ODE_FULL_LAW_RAW_HARMONIC_IFF.md
 SCIENCE_INTEGER_POLYNOMIAL_APODIZER_FULL_LAW_JOINT_RAW_POLYNOMIAL_CLASSIFIER.md

Write d=2m+1, L0=∂_s²−(2m/s)∂_s, C=s²∂_s²−(6m+1)s∂_s+4m(2m+1), A=L0+CΔ_x. The literal physical H_m(y) vanishes identically beyond y=1 and satisfies exact active ODE

  (1-y²)H_m'' + [(6m+1)y-2m/y]H_m' -4m(2m+1)H_m=0.

The established cutoff exponent 2m+3/2>2 gives continuous zero first two derivatives at y=1. For every real t>0, h_t(s)=H_m(st) is C² on positive s and obeys (L0−t²C)h_t=0 everywhere (active/edge/extinct); h_0=1 does too with t=0. This is actual clipped identity, not native nonphysical values.

Choose any h>0 satisfying all strict inequalities

  h < min{s_*-L, S-s_*, L/(8m), L²/[2(6m+5)S]} .                    (1)

Let a0=s_*-h, b0=s_*+h. Define real compact auxiliary

  B(s) = (s-a0)²   for a0<=s<=s_*,
       = (b0-s)²   for s_*<=s<=b0,
       = 0         otherwise.

B is continuous, compact in (L,S), with B'=0 at both outer endpoints and jump B'(s_*+)-B'(s_*-)=-4h. Thus weak second derivative exactly

  B'' = 2 1_(a0,b0)(s) ds -4h δ_(s_*),

(no endpoint deltas; no delta-prime because B continuous). On interval away from s_*, |B'|<=2h, 0<=B<=h².

Adjoints with respect to ds have explicit finite-measure expressions

  L0*B = A_s(s) 1_(a0,b0) ds -4h δ_(s_*),
  C*B  = D_s(s) 1_(a0,b0) ds -4h s_*² δ_(s_*),                    (2)

where, a.e. on interval,

  A_s=2+(2m/s)B'-(2m/s²)B,
  D_s=2s²+(6m+5)s B'+(8m²+10m+3)B .                               (3)

Indeed L0*B=B''+[(2m/s)B]', C*B=(s²B)''+[(6m+1)sB]'+4m(2m+1)B. Expanding each away from center gives (3), delta coefficient only from second derivative jump, multiplied by s² for C*. Conditions (1) give

  A_s >= 2 -4mh/L -2m h²/L² > 1,
  D_s >= 2L² -2(6m+5)S h > L² > 0,
  D_s <= D_* := 2S²+2(6m+5)S h+(8m²+10m+3)h² .                   (4)

First strict sign follows h<L/(8m): 4mh/L<1/2, 2mh²/L²<1/(32m)<=1/32. All quantities finite fixed; no amplitude or spectral parameter optimization.

## 2. Spatial density with explicit Laplacian lower bound

Choose finite R satisfying

  R² >= 24 max{D_*, s_*²}.                                         (5)

Let χ(x)=(1-|x|²/R²)_+^3 on plane, compact C² nonnegative, strictly positive inside its disk. Put u=|x|²/R²; for u<1 direct radial differentiation gives

  Δ_x χ = (12/R²)(1-u)(3u-1),
  (Δ_x χ)/χ=(12/R²)(3u-1)/(1-u)² >= -12/R².

The inequality is exact for 0<=u<1 because (3u-1)+(1-u)²=u+u²>=0. At boundary both χ and Δχ vanish continuously, so bound holds everywhere with χ=0 outside. Put λ=12/R²; then λD_*<=1/2 and λs_*²<=1/2 by (5). Also ∫Δχ dx=0 by compact C² support (ordinary integration by parts; radial derivative zero at outer edge), and Mχ=∫χ dx=πR²/4>0.

Thus a.e. on spectral interval and all real x,

  A_s χ + D_s Δχ >= (1-D_*λ)χ >= χ/2,
  χ+s_*²Δχ >= (1-s_*² λ)χ >= χ/2.                                 (6)

The first uses both D_s>=0 and A_s>=1. This proves nonnegative densities including near their spatial support edges, not a formal sign at DC. Both densities vanish outside compact disk, diffuse relative to planar Lebesgue; each positive on disk interior.

## 3. Genuine signed full-law null as finite distribution adjoint, exact positivity and incident normalization

Use separable auxiliary Φ(s,x)=B(s)χ(x). Surface regularity in s is only continuous piecewise quadratic, intentionally creates a spectral atom. The distribution adjoint of A gives the literal finite signed joint measure

  v = (L0*B)χ dx + (C*B)Δχ dx
    = [A_s χ+D_s Δχ] 1_(a0,b0) ds dx
          -4h δ_(s_*) (χ+s_*²Δχ) dx.                              (7)

By (6) its positive part is diffuse in s and x, and its negative part carried on the single interior spectral atom, diffuse in x. The two parts' spectral supports disjoint as measures (Lebesgue atom mass zero). No signed derivative of a point mass remains. We check actual full Fourier null directly, beyond the earlier compact C∞ adjoint template. For fixed real k let t=|k|, h_t(s)=H_m(st). Its actual C² dependence in s includes every possible moving optical edge. By piecewise integration by parts against B, whose support endpoints have zero values/slopes but center slope jumps, the measure formulas (2) satisfy

  ∫ h_t d(L0*B)=∫ B(s) L0 h_t(s) ds,
  ∫ h_t d(C*B)=∫ B(s) C h_t(s) ds.

No boundary terms beyond the center deltas already included in (2); this holds for C² h_t (smooth cutoff equal1 around supp B if desired). Spatial χ compact C², so ∫exp(-ik dot x)Δχ dx= -t² χhat(k). Therefore exact actual signed pre-square Fourier coefficient of v equals

  ∫ H_m(s|k|) exp(-ik dot x) dv
      = χhat(k) ∫ B(s) [L0 h_t(s)-t² C h_t(s)] ds = 0               (8)

for all real k, including k=0 by H_m(0)=1, L0(1)=0. This proof never evaluates extinct nonphysical native branch as observed transfer and does not require φ globally C∞. Multiplying by same actual square Fourier factor or comparing corresponding compact-bandlimited intensity means gives identical square HIT/MISS for every pose.

Both signed parts have total mass 4h Mχ: negative absolute mass follows ∫Δχ=0, positive mass equals Mχ∫_(a0,b0) A_s ds. The integral is exactly 4h because A_s=2+[(2m/s)B]' a.e., derivative term integrates zero by B continuous and endpoint values0. In particular define actual true positive unit joint probabilities

  P_mono(ds,dx) = δ_(s_*)(ds) [χ(x)+s_*² Δχ(x)] dx / Mχ,
  P_cont(ds,dx) = 1_(a0,b0)(s) [A_s(s)χ(x)+D_s(s)Δχ(x)] ds dx
                     / (4h Mχ).                                  (9)

They meet known fixed pupil's broad compact prior, shared true unit admitted gain and zero shift, common spatial disk of finite radius R, known spectral bracket [L,S]. Equation (6) gives positivity, (9) gives completeness/normalization, (7)–(8) give P_cont−P_mono actual full-law null after dividing by mass. P_mono has exactly one spectral atom at s_* and diffuse spatial density positive on disk interior, so not any singular-spatial hypothesis. P_cont has spectral density A_s(s)/(4h) on (a0,b0) with strict positive lower bound there, no atoms, and diffuse compact joint density. Distinct spectral laws, not merely reparameterized named components.

## 4. Checks against previously identified spectral rows and careful scope

The automatic known first odd true incidence moment E[s^d] is exactly matched, consistent with accepted theorem: L0(s^d)=0, so integration by parts in s gives

  0=∫ s^d d(L0*B)=∫_(a0,b0) s^d A_s(s)ds -4h s_*^d.

Thus P_cont and P_mono share E[s^d]=s_*^d. This does not force monochromatic competitor absent spatial singularity or independent known extremizing spectral moment. Indeed for any beta∈(0,d), the strict concavity of Y^(beta/d) at positive Y=s^d gives E_cont[s^beta] < s_*^beta = E_mono[s^beta], since P_cont has nondegenerate positive spectral density. This is a genuine different pure spectral raw test, not a centered covariance contrast. In particular beta=d-1 and beta=2 supported by this observation for m>=1. No conflict with earlier high-weighted-marginal AC equality on null support: the spatial truth here is diffuse, and those AC restricted-support hypotheses do not apply.

This separate single interior-color construction disproves unrestricted one-finite-spectral-truth joint uniqueness against broad arbitrary spectral/spatial positive competitors in each fixed known integer polynomial pupil model. It does **not** refute uniqueness when both marginal spectra finite, when true spectral moment boundary constraints force both finite, when true spatial truth is singular and spectral moment envelope applies, or for a coordinate with prior independently fixed full spectral marginal. Here no such restrictions. Also no claim for prescribed s_*=L or S (first odd scalar itself then forces rival onto same endpoint, special case), any arbitrarily tight fixed spatial radius, or other pupils lacking this exact clipped ODE. Common finite R may be broad relative to optical scale, explicitly sufficient analytic reserve (5), not practical imaging claim. No execution, noise, counts or covariance bridge. Request independent math and physical scope review.
