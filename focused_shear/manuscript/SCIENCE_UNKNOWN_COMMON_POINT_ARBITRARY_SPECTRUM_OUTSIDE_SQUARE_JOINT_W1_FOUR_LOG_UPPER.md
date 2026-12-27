# Full joint W1 deterministic upper for unknown common point and unknown spectrum, fixed outside-square margin

**Short quantitative corollary of the independently reviewed known-point spectral upper and strictly outside-square transverse-location upper.** For one true ordinary fixed axial native-square line mean over a bounded nonempty open segment, unknown arbitrary spectral probability and unknown single common point on the known side beyond the square half-side by a fixed margin, the actual joint probability law has a conservative deterministic W1 inverse modulus at most \(C/\log\log\log\log(1/\delta)\) for sufficiently small raw sup-mean discrepancy δ. This uses no extra spectral observation or point input; the known-point bound is applied by a mathematical comparison at one of the two actual locations after their locations are controlled. No matching/optimality, inside-square/touching offsets, broad/multipoint source comparison, finite-photon estimate or numerical result.

## 1. Held exact physical model and dependencies

Fixed known normalized unobscured clear-Airy or fixed known normalized real hard annulus, calibrated reciprocal cutoff \(s\in[L,S]\subset(0,\infty)\), \(0<L<S\), known centered square \(W=[-h,h]^2,\ h>0\), common finite compact disk \(K_R\), zero chromatic shift and unit admitted gain. Actual horizontal registered pose line p=(t,b0) of fixed b0, bounded nonempty open observed t interval I. Compare two true actual joint probabilities
\[
 P_i(ds,dx)=\nu_i(ds)\delta_{a_i}(dx),\quad
 a_i=(a_{i1},a_{i2})\in K_R,\quad
 d_i=b_0-a_{i2}\ge h+\tau,\quad \tau>0\text{ fixed},
\]
i=1,2. Both spectra arbitrary unknown positive true probabilities on [L,S], including atoms; both worlds one common point across all colors. The other known side is its reflected version. This strict outside-square margin is the prior; mere one-sided support without such margin not covered by this quantitative result. True ordinary HIT mean \(Y_{\nu,a}(t)=\int K(s,(t,b_0)-a)d\nu(s)\), pooled true MISS \(1-Y\), K literal known normalized monochromatic point-square capture. Define
\[
 \delta=\sup_{t\in I}|Y_{\nu_1,a_1}(t)-Y_{\nu_2,a_2}(t)|.
\]
This is the deterministic norm on complete bounded real mean segment, not a finite data estimate. Target joint W1 on \([L,S]\times K_R\) for product Euclidean distance, or additive cost \(|s-s'|+|x-x'|\) (both conclusions below, since Euclidean ≤sum); fixed calibrated coordinates.

Dependencies:
- dual-reviewed `the corresponding research theorem`: longitudinal difference ≤\(C e^{-cm}\) with \(m\asymp \log(1/\delta)/\log\log(1/\delta)\) via actual line extrapolation/symmetry; \(|d_1-d_2|\le C[\log\log(1/\delta)/\log\log\log(1/\delta)]^{-a_0}\) for some fixed \(a_0>0\), under exactly (known side) \(d_i\ge h+\tau\). All constants uniform for points in compact admitted set and arbitrary spectra.
- dual-reviewed `the corresponding research theorem`: for comparisons at a common fixed known point a, \(\mathrm{W1}(\nu_1,\nu_2)\le C/\log\log(1/\delta')\) for sufficiently small actual bounded line raw mean discrepancy δ′>0, exact spectral uniqueness if zero. We verify its constants can be fixed uniformly for the present compact point set below, rather than presupposing point independence.

## 2. Location first, then genuine common-point mean comparison

Write \(L_1=\log(1/\delta)\), \(L_2=\log L_1\), \(L_3=\log L_2\), \(L_4=\log L_3\) for sufficiently small δ so all positive and large. Since fixed known side makes \(|a_{12}-a_{22}|=|d_1-d_2|\), the held transverse/longitudinal bounds give
\[
 |a_1-a_2|\le C(L_2/L_3)^{-a_0}
\tag{1}
\]
for small δ, absorbing the exponentially smaller longitudinal error. At δ=0 accepted exact single-line uniqueness with known-side support yields both equal point and spectrum, trivial.

The actual normalized K(s,z) is uniformly globally spatial Lipschitz for s∈[L,S], by the literal compact-bandwidth square capture transform:
\[
 K(s,z)=(2\pi)^{-2}\int_{|k|\le1/L}
       H_\rho(s|k|)\widehat{\mathbf1_W}(k)e^{ik\cdot z}dk.
\]
Known square A_W finite area, normalized OTF magnitude ≤1, use
\(|e^{ik\cdot z}-e^{ik\cdot z'}|\le |k||z-z'|\) and integral over compact disk to obtain
\[
 |K(s,z)-K(s,z')|\le C_K |z-z'|,\quad
 C_K=(2\pi)^{-2} A_W\int_{|k|\le1/L}|k|\,dk<\infty.
\tag{2}
\]
Reflection of square factor irrelevant here and centered even anyway. This is bound on actual capture probabilities at the same real calibrated pose, not analytically inferred shifted poses.

Compare the two spectral laws at **one common point \(a_1\)** mathematically, i.e. form the candidate law \(\nu_2(ds)\delta_{a_1}(dx)\) with same true ν2 moved to this point (still within allowed compact disk and same known-side margin). This is only a proof comparison, not a new physical observation or algorithm requiring the true point be known. For each actual real pose in I,
\[
 |Y_{\nu_1,a_1}(t)-Y_{\nu_2,a_1}(t)|
 \le |Y_{\nu_1,a_1}(t)-Y_{\nu_2,a_2}(t)|+
        C_K |a_1-a_2|.
\]
Hence this actual shared-point mean discrepancy satisfies
\[
 \delta':=\sup_{t\in I}|Y_{\nu_1,a_1}(t)-Y_{\nu_2,a_1}(t)|
 \le\delta+C_K|a_1-a_2|
 \le C'(L_2/L_3)^{-a_0}.
\tag{3}
\]
No shifting the observed line segment or assuming values at unguarded poses; (2) at the same fixed real poses suffices.

## 3. Uniformity of known-point deterministic spectral bound across the compact allowed point set

The accepted known-point W1 upper was stated for fixed a. Here its proof constants may be chosen uniformly for all a∈K_R with allowed offsets; to check each stage:
- Axial trace L1 norm ≤square side w by nonnegative PSF Fubini, compact frequency [-1/L,1/L] independent of a. Actual line difference Taylor coefficient envelope, fixed seed subinterval of I, extrapolation constants use only w,L and that fixed seed; no a dependence.
- Physical clear/hard normalized PSF tail bound uniform across admitted positive s by known dilation and fixed disk amplitude. On actual line, relative point/square offsets uniformly bounded for a in compact K_R, so the true line L1 tails and Fourier estimate uniform. Longitudinal known point phase in Fourier has unit modulus on real frequency. No prior lower point flux varying with a.
- Longitudinal aperture sinc zeros depend only on w; compact cap 1/L fixed. Uniform Lipschitz of radial signed mixtures from bounded native physical overlaps and s∈[L,S], and actual transverse integral Lip estimate uses \(|\cos(dq)|\le1\), independent of d. Thus removal near simple sinc roots uniformly in all allowed a.
- Actual reversed weighted Abel kernel \(k_d(v)=v^{-1/2}A(\sqrt v)\cos(d\sqrt v)\). Its Abel-convolved analytic kernel \(U_d(t)\) has \(U_d(0)=w\pi\) independent of d, and derivatives through order2 bounded uniformly on fixed compact [0,L^-2] and bounded transverse d: entire even A and cos with uniformly bounded d, integrate fixed beta weight. Explicit uniform complex disk bound from \(|W_d(z)|\le w e^{(|d|+h)|z|}\) and Cauchy on radius1 neighborhoods. Half-Hölder g and derivative interpolation constants fixed; Gronwall exponents controlled by those uniform derivatives, not by vanishing aperture/offset factors.
- Native central analytic disk radius and odd optical coefficient lower depend only on known pupil and positive s bracket, not source location; same for Cauchy smallness propagation after radial recovery and Jackson polynomial approximation/bounded spectral dual tests. All constants uniform in a and arbitrary probability spectra.

Thus the known-point comparison bound in §1 supplies common constants \(C_{\rm sp},\delta_0'>0\) for all a in this compact allowed point set. Since upper (3) tends to zero, for sufficiently small original δ we have \(\delta'<\delta_0'\). If δ′=0, exact known-point spectral injectivity gives \(\nu_1=\nu_2\); otherwise
\[
 W_1(\nu_1,\nu_2)\le \frac{C_{\rm sp}}{\log\log(1/\delta')}.
\tag{4}
\]
We do not substitute a known-point *estimator* requiring knowledge of a; this is a mathematical inequality for the two actual hypothetical equal-location source laws, with uniform parameters.

## 4. Four-log conservative joint bound

For δ′>0, (3) gives
\[
 \log(1/\delta')\ge a_0(\log L_2-\log L_3)-\log C'
       =a_0(L_3-L_4)-O(1)\ge c L_3
\]
for small original δ, because \(L_4/L_3\to0\). Hence
\[
 \log\log(1/\delta')\ge \log(cL_3)=L_4+\log c\ge L_4/2
\]
eventually (thresholds depend fixed model). Then (4) bounds spectral W1≤\(C/L_4\); at δ′=0 also true. Location bound (1) is \(o(1/L_4)\) by \(L_2=e^{L_3}\) and \(L_4=\log L_3\), so combined order remains \(C/L_4\).

For any coupling of the two true spectra, pair their corresponding fixed point coordinates \(a_1,a_2\); this is an actual coupling of \(P_1,P_2\). For Euclidean or additive product cost, each transport distance ≤\(|s-s'|+|a_1-a_2|\). Minimizing spectral coupling yields
\[
 \boxed{\displaystyle W_1(P_1,P_2)
          \le W_1(\nu_1,\nu_2)+|a_1-a_2|
          \le \frac{C}{\log\log\log\log(1/\delta)}}
\]
for all sufficiently small positive δ, under the fixed strict outside-square known-side guard and same physical ordinary line norm. Additive cost actually gives equality in the first inequality, but no such equality needed. This bound is very conservative, not matched to known-point lower or any sharp unknown-location modulus. Not valid here for inside-square/touching offsets, broad spatial/spectral competitor classes, unknown sign when mirrors allowed, arbitrary optical state, measured finite pose list or finite incident counts. No practical accuracy or hardware inference. Independent review requested; no execution.
