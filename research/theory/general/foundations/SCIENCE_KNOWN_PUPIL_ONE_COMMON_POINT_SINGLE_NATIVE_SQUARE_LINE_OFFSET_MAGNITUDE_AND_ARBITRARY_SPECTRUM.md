# One actual axial native-square pose line scan identifies transverse offset magnitude and arbitrary true spectrum for a common spatial point

**Exact restricted-source theorem, independent math and red-team audits PASS.** In the same fixed known normalized clear-Airy or fixed hard-annular ordinary model, a single side-aligned true square-pose line scan determines the unknown point coordinate along the line, its absolute transverse offset, and its arbitrary unknown true incident spectral probability measure, for comparison within the class of one common spatial point across all colors. Its sole geometrical remaining ambiguity is reflection of that point across the scan line, when both reflected points are allowed. In particular a line on one known side of the compact admissible spatial support (or any constraint excluding the reflected competitor) gives full exact joint uniqueness within this class. Exact means on a nonempty open segment of that line suffice. Proof uses the literal transverse square factor, normalized radial DC parity and an exact Gaussian Laplace identity; no separate measured stripe/projection, unobserved spectrum, finite count or numerical execution.

## 1. Fixed actual model and reduction from one real line

Known normalized clear pupil or fixed calibrated normalized hard annulus 0<rho<1, H_rho(y) genuine clipped radial OTF with unit mass at y=0 and physical outer cutoff y=1, positive known reciprocal-cutoff bracket [L,S] with L>0, compact spatial disk K_R, unit gain, zero displacement, fixed registered square W=[−h,h]^2 in known side-aligned coordinates, w=2h>0. The actual unknown joint positive probability is M(ds,dx)=ν(ds)delta_a(dx), one common unknown point a=(a1,a2) in K_R with arbitrary unknown positive ν on [L,S], including spectral atoms. Same known actual operator and true incidence in both worlds. Actual HIT mean is Y_M(p)=int K_s(p−a)dν(s), where K_s is actual normalized monochromatic point-to-square capture; pooled true MISS 1−Y_M. One horizontal real pose line p=(p_1,b_0) with known b_0, exact continuous HIT/MISS means on any nonempty open segment.

Use the dual math-PASS prior two-line author proof [two-line author proof](SCIENCE_KNOWN_PUPIL_ONE_UNKNOWN_POINT_ARBITRARY_SPECTRUM_TWO_NATIVE_SQUARE_LINE_SCANS.md), §§1–3. Exact real-analytic line restriction gives equality on the entire line. Each actual line trace is separately even about along-line point coordinate a1 by radial PSF and symmetric square and is positive, integrable with integral ≤w by normalized PSF. Consequently a common nonzero integrable trace cannot have two centers of reflection (would have nonzero period); two equal-line worlds share a1. Write d_i=|b_0−a_{i,2}|≥0, i=1,2. We show d_1=d_2 without presuming the actual point lies on the line or that off-line reflections are permitted.

For each world let B_i(r)=int H_rho(sr)dν_i(s) with support 0≤r≤K=1/L, b_i(y)=B_i(sqrt(y)), 0≤y≤M_0=K², and g_i(t)=b_i(M_0−t). Every b_i continuous, b_i(0)=1 (unit true incident and normalized PSF), b_i(M_0)=0. It has finite variation on [0,M_0]: normalized clear P_clip and actual mixed C are nonincreasing continuous bounded overlap functions, their scaled radial-square arguments preserve bounded variation, a fixed finite linear combination does likewise, and probability mixing preserves the common finite variation bound. No monotonicity of the hard-annular total is assumed. At small positive y, every color lies on its genuine central active clear branch (both clears active and mixed saturated for annulus). The native normalized central expansion P(z)+P(−z)=2 implies

    b_i(y)=1+sqrt(y) H_i(y),                                   (1)

where H_i real analytic on a neighborhood of zero (use common compact positive s and positive central radius). This is the only physical DC spectral range condition needed in the unknown-offset step.

As in prior §3, the actual 1D line Fourier representation is the transverse integral of the true 2D compact transfer with aperture product A(u)A(v), A(z)=int_{−h}^{h} exp(−iz u)du. Equality of the actual line traces, the common a1 and continuous bracketed transforms give equality of

    T_i(u)=int_R A(v) cos(d_i v) B_i(sqrt(u²+v²)) dv.

Isolated zeros of the longitudinal square factor A(u) are removed by continuity, not a noisy division. The transverse square factor and offset phase remain in T_i, so this is the actual line trace not a stripe-integral observation. Substitute x=u², y=u²+v² and reverse y support by t=M_0−x, giving exactly

    (k_1*g_1)(t)=(k_2*g_2)(t),          0≤t≤M_0,
    k_i(v)=v^−1/2 W_i(sqrt(v)),         v>0,
    W_i(z)=A(z)cos(d_i z)=int_{d_i−h}^{d_i+h} cos(u z)du.       (2)

Convolution here and subsequently is on the positive coordinate. W_i even entire, W_i(0)=w. Neither d_i nor spectrum assumed known. Unlike the earlier fixed-offset Abel inversion, k_1 and k_2 may differ. We now exploit (1), compact support and endpoint values to rule out distinct d.

## 2. Entire Volterra resolvent comparing possible offsets

Let l(v)=v^−1/2 and U_i=l*k_i. On the positive real interval,

    U_i(t)=int_0^1 (1−z)^−1/2 z^−1/2 W_i(sqrt(tz)) dz,
    U_i(0)=pi w.

Each U_i extends to an entire function of complex t by the even entire cosine expansion (so W_i(sqrt(tz)) single-valued entire in t), local domination of the beta integral, and fixed compact u interval. Define J_i(t)=U_i'(t)/(pi w), entire. These functions have exponential order on real t≥0: from |cos(u sqrt(tz))|≤exp(|u|sqrt(|t|)), on |t|≤r bound U_i by pi w exp((d_i+h)sqrt(r)); Cauchy's estimate on radius1 circles bounds J_i on real t≥0 by C exp(C sqrt(t+1)), in particular by C' exp(c' t). Constants fixed for compared offsets.

Convolving (2) with l and differentiating the resulting continuous convolution with U_i gives, by locally absolutely integrable kernels and continuous g_i,

    g_1+J_1*g_1=g_2+J_2*g_2,                 0≤t≤M_0.

There is an entire resolvent R solving

    R+J_2*R=J_1−J_2,

explicitly R=sum_(n≥0)(−1)^n J_2^{*n}*(J_1−J_2) with n=0 interpreted as J_1−J_2. For entire factors the convolution at complex t is the straight-segment integral t int_0^1 f(tu)g(t(1−u))du; it is entire by local power series. On disk |t|≤r, nth term norm ≤C_0 C_1^n r^n/n! from length-simplex bound, so series locally uniformly converges. The exponential-order bounds for J_i similarly give |R(t)|≤C exp(C't) for real t≥0 by multiplying the convolution polynomials by common exponential and summing. On the real finite interval, associativity and uniqueness of continuous second-kind Volterra equation (difference controlled by integral of its magnitude and Gronwall) therefore give exactly

    g_2=g_1+R*g_1,
    b_2(y)−b_1(y)=int_y^{M_0} R(z−y)b_1(z) dz.                (3)

No smallness, sign of R or spectral smoothness is assumed.

## 3. Genuine DC parity forces an analytic obstruction on the resolvent

By (1), b_2(y)−b_1(y) has only half-odd-power germ sqrt(y)(H_2−H_1)(y) at zero, with no integer-power terms. Rewrite the right side of (3), for small positive y, as

    A_0(y) − int_0^y R(z−y)sqrt(z)H_1(z) dz,

where

    A_0(y)=int_0^{M_0}R(z−y)b_1(z)dz − int_0^y R(z−y)dz.

The first integral is entire in y (compact z, bounded b_1, entire R), the second equals int_{−y}^0 R(u)du and is entire by primitive. The remaining sqrt(z) integral equals y^(3/2) times a holomorphic germ in y by z=y v, fixed v∈[0,1] integral of R(y(v−1))sqrt(v)H_1(yv). Hence A_0 has to equal sqrt(y) times an analytic germ at0 along small positive y. But A_0 itself is analytic: substituting y=t² yields an even analytic function equaling an odd analytic function near t=0 (identity from t>0), forcing both zero. Therefore A_0≡0 entire.

Set t=−y. We have for all complex t

    int_0^{M_0}R(t+z)b_1(z)dz=int_t^0 R(u)du.

Differentiate t. Integrate by parts in z against continuous bounded-variation b_1, using b_1(0)=1 and b_1(M_0)=0:

    int_0^{M_0}R'(t+z)b_1(z)dz=−R(t),
    left = −R(t)−int_0^{M_0}R(t+z) db_1(z).

Thus with finite signed Stieltjes measure τ=−db_1 on [0,M_0] (no extra endpoint atoms; total τ=1),

    int_0^{M_0} R(t+z) dτ(z)=0       for all complex t.         (4)

Positivity of τ not required. Unit normalized true incident flux is what supplied its nonzero total. This is an actual range constraint of the optical DC mixture, not independent unknown phase/spectral observations.

Let Rhat(λ)=int_0^infinity exp(−λ t)R(t)dt for Re λ sufficiently large (exponential-order bound above). Laplace transform (4) for real t≥0 and Fubini with compact τ gives

    H(λ) Rhat(λ)=J(λ),
    H(λ)=int exp(λ z)dτ(z),
    J(λ)=int exp(λ z) [int_0^z exp(−λ u) R(u)du] dτ(z).

Both H,J entire by compact integration, H(0)=1. In particular any exact expression for Rhat agreeing on a sufficiently large positive real λ interval must coincide after analytic continuation with J/H, a function holomorphic near λ=0. We explicitly compute this expression next.

## 4. Exact transverse Gaussian transform and contradiction for distinct offsets

For positive real λ, literal k_i in (2) has transform

    khat_d(λ)=int_0^infinity exp(−λ t)t^−1/2 W_d(sqrt(t))dt
              =int_R exp(−λ v²) W_d(v)dv
              =sqrt(pi/λ) D_d(λ),
    D_d(λ)=int_{d−h}^{d+h} exp(−u²/(4λ))du.                  (5)

The equality uses v=sqrt(t), even W_d and the elementary real Gaussian cosine transform int_R e^(−λ v²) cos(u v)dv=sqrt(pi/λ)e^(−u²/(4λ)); integrate the literal known finite square interval as in (2). Not a Gaussian replacement of the actual optical PSF. Also lhat=sqrt(pi/λ). Therefore Laplace of the normalized derivative J_i of U_i gives

    1+Jhat_i(λ)=λ Uhat_i(λ)/(pi w)=D_{d_i}(λ)/w.

Laplace of R+J_2*R=J_1−J_2, initially for λ sufficiently large real, then gives

    1+Rhat(λ)=D_{d_1}(λ)/D_{d_2}(λ).                          (6)

Each D_d defined by the finite integral in (5) is holomorphic on complex λ≠0 (exp of reciprocal times fixed bounded u). Combining (6) with (4)'s transform and multiplying denominators shows H(λ)(D_{d_1}−D_{d_2})=J(λ)D_{d_2} on a large positive interval and hence on the entire punctured plane by holomorphic identity. Since H(0)=1 and D_{d_2}(λ)>0 for real λ>0, the ratio in (6) along sufficiently small positive λ must be restriction of a function holomorphic at0, namely 1+J/H. This step does not assume analytic continuation of the Laplace integral itself to small λ.

Suppose d_1≠d_2. Swap world labels if needed so 0≤d_1<d_2. We show this Gaussian-interval ratio cannot be holomorphic at zero.

(a) **d_2>h.** Put a=d_2−h>0, the smallest absolute u in second interval. The first interval [d_1−h,d_1+h] has smallest absolute value max(d_1−h,0)<a; choose a positive length closed subinterval I of it on which |u|≤a−epsilon for some 0<epsilon<a. Therefore D_{d_1}≥|I| exp(−(a−epsilon)²/(4λ)), whereas D_{d_2}≤w exp(−a²/(4λ)). Ratio tends infinity as λ↓0, contradicting holomorphic boundedness near0. This includes in particular line sufficiently far outside the support so every possible point is beyond the transverse half-side.

(b) **d_2<h.** Both intervals strictly contain zero. For a>0 let Z_a(λ)=int_a^infinity exp(−u²/(4λ))du, bounded by (2λ/a)exp(−a²/(4λ)). Then

    D_d(λ)=2sqrt(pi λ) −Z_{h−d}(λ)−Z_{h+d}(λ),     d<h.

Consequently ratio D_{d_1}/D_{d_2}=1+O(exp(−c/λ)) for some c>0 as λ↓0 (polynomial factors harmless). A holomorphic function at zero whose difference from 1 is exponentially flat on the positive ray must be identically 1 near0 by Taylor coefficient uniqueness. But D_d(λ) strictly decreases with d>0, since d-derivative exp(−(d+h)²/(4λ))−exp(−(d−h)²/(4λ)) is strictly negative for d>0. Thus D_{d_1}>D_{d_2} for every λ>0, contradiction.

(c) **d_2=h, d_1<h.** Now D_h(λ)=sqrt(pi λ)−Z_{2h}(λ), while D_{d_1} has the formula in (b). Ratio =2+O(exp(−c/λ)), so holomorphic extension would be identically 2 locally. Yet h−d_1 and h+d_1 are both strictly below 2h and positive, so each tail Z_{h±d_1}>Z_{2h}. Therefore D_{d_1}<2D_h for every λ>0. Contradiction.

These cases exhaust d_1<d_2. Hence d_1=d_2. This excludes any compensating arbitrary positive incident spectrum at a different magnitude of transverse displacement, within the one-common-spatial-point model. The auxiliary Gaussian transform concerns the exact analytic Volterra kernel, not the actual diffraction model or any additional data.

## 5. Complete one-line identification statement and limits

Once d_1=d_2, physical line kernels in (2) coincide. The previously dual-reviewed weighted Abel argument (or convolve l and differentiate to same second-kind Volterra equation with leading pi w) implies g_1=g_2, hence B_1=B_2. All nonzero normalized native optical odd coefficients on a common central active/saturated interval give equal ∫s^(2n+1)dν for every n≥0. Odd powers are dense in C([L,S]) (positive s and polynomial approximation in s² of f(s)/s), so actual spectral probabilities identical. This remains true even if mirror ambiguity in a2 allowed. Thus one exact axial line determines along-line spatial coordinate a1, transverse magnitude |a2−b_0| and arbitrary spectrum ν. Its only residual ambiguity is a2 reflected across b_0, which indeed preserves the line due square transverse parity. If known compact K_R entirely on one side of line, the sign is fixed; one line then gives exact full joint law within common-point model. More generally reflection eliminated by any known support constraint with only one admissible reflected point. No assumption a mirror competitor exists when support excludes it.

The line scans are actual registered native-square means, exact continuum on any open real segment by analytic identity, not extra transversely integrated pixels, known spectrum, independently measured Laplace transform or optical frequencies. The theorem compares one common spatial point with another such point; no result against broad diffuse/multiple-point candidates from a single line, no extension to arbitrary orientations, varying color offsets, unknown calibration/throughput or nonunit spectral survival. No finite scalar samples, uniform stability, finite photon count or hardware. Independent mathematical audits PASS, including entire resolvent and Laplace extension; see accompanying review documents. No execution.
