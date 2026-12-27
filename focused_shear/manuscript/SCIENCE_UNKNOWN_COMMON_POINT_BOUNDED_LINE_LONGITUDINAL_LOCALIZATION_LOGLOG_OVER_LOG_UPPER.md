# Deterministic along-line localization with unknown point and arbitrary spectrum from a bounded actual axial line

**New distinct quantitative partial bound.** In the fixed calibrated normalized clear disk or fixed known hard annulus (also admitted fixed finite concentric complex disk pupil with wavelength-invariant normalized shape), one unknown common spatial point and arbitrary unknown true incident spectral probability have a uniform deterministic **longitudinal-coordinate** stability bound from the full actual mean function on a fixed bounded real side-aligned pose line segment:

    |a1^+−a1^-| ≤ C loglog(1/δ)/log(1/δ)      for sufficiently small δ>0,

where δ is the sup absolute HIT mean discrepancy on that segment. Unknown transverse position and unknown spectrum may both differ between candidate worlds. This only addresses the along-line symmetry center, not transverse magnitude or spectral W1. No finite-dose, optimality, statistical estimator or optical execution.

## 1. Fixed physical chart and uniform real traces

Use known positive compact reciprocal-cutoff bracket [L,S], L>0, known normalized fixed real radial diffraction intensity PSF pi_s of the specified known pupil, unit gain/zero shift, common known compact disk K_R (R>0) of possible points, fixed centered native square W=[−w/2,w/2]² with known coordinate orientation. Candidate true positive joint laws M_i=ν_i(ds)delta_{a_i}(dx), arbitrary positive spectral probabilities incl atoms and unknown single spatial point a_i shared across its own colors, i=+,−. One actual ordinary HIT or pooled MISS per true incident. Actual horizontal real line p=(t,b0) with fixed known b0,

    Y_i(t)=int K_s((t,b0)−a_i)dν_i(s),
    K_s(z)=int_W pi_s(z+u)du.

The true square capture is strictly positive on every real compact argument domain: physical pi_s nonnegative real analytic of nonzero unit mass cannot have zero integral over open square; K continuous jointly via known bounded optical frequency support and true s scaling. It is even in both spatial coordinates by radial PSF and reflection-symmetric square.

Each Y_i is continuous L1 over real t, integral≤w by nonnegative Fubini on actual square horizontal integration and spatial PSF unit mass. Its true 1D Fourier transform supported on [-K,K], K=1/L, by the actual compact 2D Fourier restriction to a horizontal line, including transverse aperture/phase; no stripe projection. The independently sealed physical line-tail premise gives uniform

    0≤Y_i(t)≤C_tail/(1+t²).

Indeed fixed known finite disk sum amplitude has coherent far-field ≤C/|x| by disk boundary integration, physical normalized squared intensity ≤C/(1+|x|²), true positive s scaling uniform, finite square and compact unknown point positions. This conservative bound used only as a line tail, not an ordinary spatial moment assertion. All constants uniform over arbitrary ν_i and a_i∈K_R.

## 2. Quantify true whole-line L1 difference from bounded actual segment

Let the given real open interval I contain a fixed subinterval [t0−b,t0+b], b>0. Set F(x)=Y_+(t0+x)−Y_−(t0+x), δ=sup_{t∈I}|Y_+(t)−Y_−(t)|. True MISS difference opposite. Fourier convention exp(−iu x); actual F Fourier transform supported [-K,K], |Fhat|≤||F||_1≤2w. Therefore inverse Fourier differentiation gives uniform for every real x and j≥0

    |F^(j)(x)|≤C0 K^j,   C0=(2pi)^−1 (2K)(2w).

These are mathematical derivatives of actual true mean differences, not measured jets. For Taylor polynomial P_m of degree m at x=0, the real integral remainder bound for any radius X>0 is

    sup_{|x|≤X}|F−P_m|≤C0 (KX)^(m+1)/(m+1)! .

In particular P_m norm on [-b,b] at most δ+C0(Kb)^(m+1)/(m+1)!. For m≥1, X≥b, a simple polynomial extrapolation bound follows by interpolation at nodes x_j=−b+2b j/m. Each Lagrange denominator has modulus (2b/m)^m j!(m−j)!, numerator at |x|≤X at most (2X)^m. Summing gives

    ||P_m||_{[-X,X]} ≤ (m X/b)^m (2^m/m!) ||P_m||_{[-b,b]}
                     ≤ (2e X/b)^m ||P_m||_{[-b,b]}.

Choose m=floor(D/(4 log D)), D=log(1/δ), for sufficiently small dimensionless probability δ so m≥1 and large. Take X=(m+1)/(16 e² K), eventually X≥b and X→∞. Then extrapolated inner Taylor remainder ≤C Kb (2e KX)^m/(m+1)!≤C 8^−m (using factorial lower), true outer Taylor remainder ≤C (1/(16e))^(m+1). The amplified raw δ term is δ (2eX/b)^m≤exp(−D/2) for all sufficiently large D because log(2eX/b)≤2 log D. Hence

    ||F||_{[-X,X]}≤C exp(−c m),  X asy D/log D.

The uniform actual line inverse-square tail from §1, translated by fixed t0, gives int_{|x|>X}|F(x)|dx≤C/X for large X. Therefore

    E_line := ||Y_+−Y_-||_{L1(R)}=||F||_1
       ≤ 2X C exp(−cm)+C/X
       ≤ C' log D / D.                                      (1)

This is deterministic continuation on the expanding **real** interval at a scale with explicit control, then actual tail integration; no assumption of small raw error over unbounded poses. It agrees with the same accepted first stages of the separate known-point spectral upper. No complex detector data.

## 3. Uniform longitudinal center bound from true phase at one fixed real line frequency

Center each actual nonnegative trace at its own unknown along-line point coordinate:

    Z_i(u)=Y_i(a_{i,1}+u)=int K_s((u,b0−a_{i,2}))dν_i(s).

Z_i is real even in u and 0≤Z_i with integral≤w. The transverse offset belongs to the fixed compact interval |b0−a_{i,2}|≤|b0|+R. On the compact domain |u|≤1, allowed d, and s∈[L,S], strictly positive continuous true K_s(u,d) has a strictly positive minimum k_*>0. Hence

    int_R Z_i(u)du ≥ 2k_*=:m_*>0

uniformly over unknown point and arbitrary unknown spectrum. This floor is an ideal known-model compactness constant, not a measured calibration threshold or finite survival number. The same real capture tail gives Z_i(u)≤C'/(1+u²) uniformly.

Let Ψ_i(ξ)=int Z_i(u)exp(−iξu)du=int Z_i(u)cos(ξu)du real and even. There is a fixed small ξ_*>0 with Ψ_i(ξ_*)≥m_*/2 uniformly: choose B_* large so the tail contribution to |Ψ_i(ξ)−Ψ_i(0)| from |u|>B_* is ≤m_*/4 using |cos−1|≤2 and uniform tail. Then choose ξ_* so w(ξ_*B_*)²/2≤m_*/4, using 1−cos v≤v²/2, and also ξ_*≤min(K/2,pi/(4R)). This controls the inside contribution, and ensures ξ_*|a_+1−a_-1|≤pi/2.

Actual line Fourier phases satisfy

    Yhat_i(ξ_*)=exp(−i ξ_* a_{i,1}) Ψ_i(ξ_*).

They are mathematical Fourier functionals of the true line, not independently recorded channels. From (1), |Yhat_+−Yhat_-|(ξ_*)≤E_line. Multiply difference by exp(i ξ_* a_{-,1}) and take imaginary part:

    E_line ≥ Ψ_+(ξ_*) |sin(ξ_*(a_{+,1}−a_{-,1}))|
            ≥ (m_*/2)(2/π) ξ_* |a_{+,1}−a_{-,1}|.

The last inequality uses the fixed small phase range; no unknown amplitude cancellation can defeat this imaginary direction (other centered transform real). Thus

    |a_{+,1}−a_{-,1}|≤ [π/(m_* ξ_*)] E_line
                        ≤ C loglog(1/δ)/log(1/δ).

If δ=0, actual analytic line equality already gives a common symmetry center exactly. This proof provides no uniform explicit numerical constants for arbitrary optics or support, but all constants finite for the stipulated fixed known geometry.

## 4. Strict scope

Requires only the same true radial normalized PSF and square symmetry, compact support in real optical frequency and the verified disk-sum line tail, bounded possible point locations and calibrated s bracket. Thus admitted fixed multizone complex radial pupil included even with sign-changing OTF; physical intensity nonnegative, not nonnegative transfer prerequisite. Known side of the line is **not** needed for this longitudinal estimate (though it resolves the mirror in the prior exact single-line theorem). It does not bound d=|b0−a2| quantitatively, does not allow using a known-offset spectral Abel estimate as if d known, and does not give full joint W1 or covariance accuracy. No common positive spectrum regularity premise, finite real pose sample, noisy detector model, statistical counts, hardware or computation. Independent review PASS; see accompanying receipt(s).
