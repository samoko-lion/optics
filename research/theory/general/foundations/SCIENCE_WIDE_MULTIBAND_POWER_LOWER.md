# Widely separated fixed multiband Airy: a band-count-dependent adaptive lower

**Reviewed scope:** for each fixed spectral ladder with the explicit separation and common strict optical-center overlap, the nonzero tensor target and exp(O(m))-only conditioning are certified. Constants depend on the fixed B-band list, weights and source reserves; no uniform fixed spectral range, arbitrary gaps or rate sharpness. Taylor cancellation is pre-aperture, the real square integrates its remainder. Independent reference factor/kernel qualification is required.

New static donor subsequently independently reviewed. It extends the two-band sign/localization mechanism to independently shaped bands. For an explicit fixed B-band cutoff ladder it gives an adaptive broad-source spin/shear RMSE lower of order \(n^{-1/(B+3)}\) up to subpower slack. This is not a matching upper, a general fixed-gap exponent, or a result uniform as B grows while the spectral dynamic range is kept fixed.

## 1. Model, normalized cutoffs and localization guard

Fix B≥2 exactly known positive distinct clear Airy cutoffs and optical shifts \(\xi_j\), fixed positive incident band masses \(w_j\) totaling one, and one centered physical square Q. The experiment observes raw true-incidence HIT/MISS at causally chosen poses in a fixed bounded X. A point record may be included only as an identical independent factor or identical conditional kernel in the complete record law. Let \(A_j=(\kappa_j/\kappa_B)^2\) so \(0<A_1<\cdots<A_B=1\), and \(t=|k|^2/\kappa_B^2\). The broad compact smooth source class must admit a baseline with strict support/shape margins and positive conditional density on a small disk around \(u_j=x_0-\xi_j\) for one common optical center \(x_0\). This allows each signed perturbation to be shifted to the same optical center without altering any band centroid. Common phase is sufficient, not necessary; no inference is made when the allowed shifted source supports cannot overlap.

For j≥2 choose constants
\[
 A_{j-1}<b_{j-1}<c_j<v_j<A_j,\qquad
 R_j=\frac{\sqrt{v_j}+\sqrt{c_j}}{\sqrt{v_j}-\sqrt{c_j}} .
\]
Put \(\lambda_1=0\), \(0<\lambda_j<1\) for j≥2, and \(S=\sum_{j=1}^B(1-\lambda_j)\). Assume the strict guards
\[
 \lambda_j\log(c_j/b_{j-1})>(S+1-\lambda_j)\log R_j,\qquad j\ge2. \tag{1}
\]
For a concrete ladder set all \(\lambda_j=1/2\) for j≥2 and
\[
 v_j=A_j/2,\quad c_j=v_j/(16B^2),\quad b_{j-1}=c_j/8,\qquad
 A_{j-1}/A_j=1/(512 B^2).
\]
Then \(S=(B+1)/2\), \(R_j=(1+1/(4B))/(1-1/(4B))\), and \(\log R_j\le3/(4B)\) by the elementary log inequalities. The right side of (1) is at most \(3(B+2)/(8B)\le3/4\), whereas the left is \(\tfrac12\log8>3/4\). These are exact inequalities, not a simulated design. This ladder has a dynamic range increasing with B; it is not asserted for a prescribed bounded ratio \(\kappa_B/\kappa_1\).

## 2. Quantitative target in an exact radial nullspace

Choose a small compact radial smooth unit bump \(\chi_m\) with \(\widehat\chi_m(k)\in[1/2,1]\) on \(|k|\le\kappa_B\); its radius fits every positive disk in §1. Its precise derivative realization is below. Set
\[
 \omega_j(t)=t^2\widehat\chi_m(\kappa_B\sqrt t)H_{\kappa_j}(\kappa_B\sqrt t),
\]
using radial transform arguments. It is supported on [0,A_j], bounded by one and has a uniform-in-m positive floor on [c_j,v_j] for j≥2 and on \([A_1/4,A_1/2]\) for j=1. For the degree parameter m let \(L_j=\lceil\lambda_j m\rceil\), \(m_j=m-L_j\), \(D=\sum_j m_j+B-2\). In particular \(L_1=0,m_1=m\) and \(D=S m+O_B(1)\). Choose polynomials \(p_j\) of degree ≤\(m_j\) satisfying
\[
 \int_0^1 t^r\sum_{j=1}^B\omega_j(t)(t/A_j)^{L_j}p_j(t)\,dt=0,
 \qquad r=0,\ldots,D. \tag{2}
\]
There are D+2 real coefficients and D+1 constraints, so a nonzero real solution exists regardless of moment-matrix rank. Normalize \(\max_j\|p_j\|_{\infty,[0,1]}=1\). We will prove
\[
 |p_1(0)|\ge e^{-C m} \tag{3}
\]
up to a positive fixed constant. It does not follow merely from nullity.

Write \(q_1=p_1-p_1(0)\). Construct a real polynomial V of leading coefficient ±1, all roots in [0,1], and degree ≤D, matching the sign of \(q_1\) on [0,A₁] and each p_j on its retained interval [\(b_{j-1},A_j\)] for j≥2. These intervals are disjoint. Use the interior sign-change roots inside each required interval and at most one bridge root between successive required intervals. If a polynomial vanishes identically, omit its sign requirement. The low \(q_1\), if nonzero, is divisible by t so it has at most \(m_1-1\) interior sign changes; the others at most \(m_j\) each. Adding at most B−1 bridge roots gives exactly the budget \(\sum m_j+B-2=D\). An overall sign sets the first required interval. In particular \(|V|\le1\) on [0,1] and \(|V(z)|\ge1\) on \(|z|=2\).

Test (2) with V. Let
\[
 I_1=\int_0^{A_1}|Vq_1|\omega_1,\qquad
 I_j=\int_{b_{j-1}}^{A_j}|Vp_j|\omega_j(t)(t/A_j)^{L_j}\,dt \quad (j\ge2).
\]
These are positive contributions; the physical high-band leaks on [0,\(b_{j-1}\)] have not been omitted. For each j≥2 apply the real Legendre coefficient bound on [\(c_j,v_j\)] to the polynomial \(Vp_j\), of degree \(q\le D+m_j=(S+1-\lambda_j)m+O_B(1)\):
\[
 \sup_{[0,b_{j-1}]} |V p_j|
 \le C_j(q+1)^2 R_j^q \int_{c_j}^{v_j}|V p_j| .
\]
Indeed on the affine real extrapolation coordinates the largest absolute coordinate is \((c_j+v_j)/(v_j-c_j)\); the real Legendre bound \(|L_k(x)|\le(|x|+\sqrt{x^2-1})^k\) for \(|x|\ge1\) gives R_j. Coefficients cost \(O(k+1)\) times the interval L¹ norm. The interior lower weight bound and \(t/A_j\ge c_j/A_j\) there now bound the absolute jth leakage by
\[
 C_j(m+1)^2(b_{j-1}/c_j)^{L_j}R_j^{D+m_j} I_j \le I_j/2
\]
for large m by strict (1). This analysis is per-band and absorbs each physical leak against its own positive retained integral, without a growing sum multiplying the low-mode error.

The V-tested moment now gives
\[
 |p_1(0)|\ge I_1+\tfrac12\sum_{j\ge2}I_j ,
\]
since \(|\int V\omega_1|\le1\). For any fixed interior interval J of positive length, the ordinary Legendre coefficient formula also gives \(\sup_{|z|=2}|P(z)|\le C_J^{\deg(P)+1}\int_J|P|\). This follows by affine rescaling, the binomial formula for the Legendre polynomials on the fixed complex circle, and summing the coefficient bounds. Apply the estimate to \(P=V U\). Because \(|V(z)|\ge1\) on that circle, maximum modulus for U yields \(\int_J|VU|\ge e^{-O(m)}\|U\|_{\infty,[0,1]}\) for the degrees here. For I₁ take \(U=q_1\) and \(J=[A_1/4,A_1/2]\). For I_j take \(U=p_j,J=[c_j,v_j]\) and include the factor \((c_j/A_j)^{L_j}=e^{-O(m)}\). Thus the right side is at least \(e^{-C m}\) times \(\max(\|q_1\|_\infty,\max_{j\ge2}\|p_j\|_\infty)\). If \(|p_1(0)|<1/2\) the latter max is ≥1/2 by normalization; otherwise (3) is immediate. This proves the target separation despite the true overlapping transfer supports.

## 3. True aperture response, source cost and adaptive rate

Use the real signed pre-phase conditional perturbation components
\[
 \widehat f_j(k)=e^{-ik\cdot u_j}(k_2^2-k_1^2)
    (t/A_j)^{L_j}p_j(t)\widehat\chi_m(k),
 \qquad t=|k|^2/\kappa_B^2.
\]
These are derivatives of one small compact radial bump translated to u_j. The degree in k is at most \(M=2m+2\) in every band, because \(L_j+m_j=m\). They have exact zero mass, first moments, mixed moment and trace; nonzero center translation does not alter any of these signed equalities. Only the low member has spin, \(4p_1(0)\), because \(L_j\ge1\) for j≥2. Physically add \(s_M f_j/w_j\) to each conditional baseline. The weights stay fixed and the actual weighted spin gap is \(4s_M|p_1(0)|\). For a fixed list each w_j>0 is enough for sufficiently small s_M; no uniformity in vanishing active masses is claimed for this improved lower.

For the source realization choose \(\chi_m\) as a fixed smooth radial unit bump convolved with M tiny centered uniform disks of radii proportional to 1/M, keeping all supports in the prechosen disks and making the Fourier floor hold by making the total radius suitably small. The first coordinate derivative of a uniform disk is a signed boundary measure of TV \(4/(\pi h)\) for radius h. Allocate each derivative to a different small disk and any fixed extra derivatives to the original smooth bump. Coefficients of the normalized p_j are bounded at exponential cost in m by polynomial norm propagation on [0,1]; the fixed powers \(A_j^{-L_j}\) and frequency rescaling cost only another exponential. Thus \(\|f_j\|_{C^s}\le D_s(CM)^M\) for each fixed s. Taking \(s_M=\exp[-M\log M-C_2 M]\) for sufficiently large fixed C₂ keeps all conditional profiles positive with their fixed support, flux, centroid, trace and strict reserves.

The phase shifts align all optical perturbations at x₀. In their summed **pre-aperture** intensity, the constant angular moment is zero by the spin factor, odd pre-aperture Taylor coefficients vanish, and an even Taylor coefficient of order \(2q\ge2\) is an angular constant times the radial moment \(r=q-1\) in (2). Indeed the radial integral is proportional to \(r_{\mathrm{rad}}^{2q+3}dr_{\mathrm{rad}}\), which gives \(t^{q+1}dt\) in normalized squared radius. Thus the physical pre-aperture spatial Taylor expansion has all coefficients through \(2D+3\) equal to zero. Real Fourier Taylor remainder applies on the bounded enlarged pose region X+Q. Integrating over the **actual square** gives the raw native mean difference, with
\[
 \|Y_1-Y_0\|_{\infty,X}
 \le C s_M K^{\,2D+4}/(2D+4)!
 \le \exp[-(1+S)M\log M]
\]
for all large M and a suitable C₂; here \(2D+4=S M+O_B(1)\) and K is fixed by the enlarged pose region. The pre-aperture Fourier L¹ norm before the s_M factor is bounded independently of m because on the real physical support \(|p_j|\le1\), \((t/A_j)^{L_j}\le1\), and all cutoff disks are fixed. No radial approximation to the square is invoked.

On fixed X the baseline true hit and MISS both have positive floors, inherited by the alternatives for sufficiently large M. The exact causal Bernoulli KL chain bound is \(C n e^{-2(1+S)M\log M}\) for any common randomized pose policy with n paid science incidents; an identical independent point factor or an identical conditional reference kernel adds zero KL. Choose even M minimally so \(2(1+S)M\log M\ge \log n+\text{constant}\) for TV<1/4. Its rounding costs \(O(\log M)\) in M log M. By (3) and the equal-prior harmonic-overlap squared risk,
\[
 R_n(\mathrm{weighted\ spin})
 \ \ge\ c\,n^{-1/[2(1+S)]}
       \exp[-C\log n/\log\log n].
\]
The explicit ladder above gives \(1/[2(1+S)]=1/(B+3)\). For fixed B one may choose much wider cutoffs and smaller fixed \(\lambda_j>0\), moving the certified exponent toward \(1/[2(B+1)]\), not claiming that endpoint at one fixed geometry. Under the same strict aggregate-isotropic prior and aligned interior baseline the fixed-trace positive covariance pullback converts the spin gap to an actual shear gap up to a fixed factor, leaving all support margins intact. This is not a full-radial or fixed-exact-size result.

No independent optimum bound, arbitrary-gap extension, empirical instrument interpretation, root-n upper, or passive full-plane claim follows. The geometric guard is a sufficient design condition for this construction, not a necessary boundary for multiband cancellation. Static persistent proof only; no data, numerical or optical runs, or repository edits.
