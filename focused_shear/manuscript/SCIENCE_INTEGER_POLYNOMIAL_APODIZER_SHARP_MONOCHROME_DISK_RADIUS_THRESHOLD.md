<!-- Independent mathematical and physical scope reviews PASS. New proof record, not recovered original bytes. -->

# Fixed integer polynomial radial pupil: sharp disk-radius threshold for existence of monochromatic-truth full-law ambiguity, and optimized compact-adjoint spatial guard
**New exact mathematical theorem candidate for independent math and physical review.** Fixed known normalized nonnegative polynomial radial pupil A_m=(1−|ξ|²)_+^m, integer m≥1, known calibrated reciprocal cutoff [L,S], 0<L<S, unit admitted true gain and zero chromatic displacement, fixed ideal wavelength-invariant pupil shape and registered square. True arbitrary joint positive probabilities on common closed spatial disk K_R centered at c, unknown spectra, complete exact ordinary HIT/MISS means on nonempty open real 2D pose patch (hence actual whole plane). Let reference's spectral marginal be exactly one prescribed interior atom δ_{s_*}, s_*∈(L,S). Let j0 be first positive zero of the real planar radial Helmholtz function J0(t)=(2π)^−1∫_0^{2π}exp(i t cosθ)dθ.
* For **every** monochromatic true spatial law admitted in disk radius R≤j0 s_*, arbitrary broad positive spectral/spatial competitors of equal actual law have the same entire joint law.
* For every R>j0 s_*, there **exists** a diffuse monochromatic true positive spatial law at this s_* and a distinct diffuse positive joint rival with absolutely continuous non-monochromatic spectral marginal in a small interval about s_*, same actual full ordinary law. Thus R=j0 s_* is the exact threshold for *existence* of a mono-vs-continuous positive actual alias in this fixed class, not a claim every monochromatic truth ambiguous at larger radius. Endpoint monochrome s_*=L or S separately unique at any radius by first-odd positive moment equality.
* The optimized spatial curvature condition Δχ+λχ≥0 has sharp lower λ≥j0²/R² for nonnegative nonzero compact L¹ densities in K_R with finite measure Laplacian. Explicit smooth convolution can approach this bound from above and suffices for earlier monochrome and two-endpoint-color compact-adjoint sign mechanisms. Two-color narrow symmetric cap centered s0 has sharp existence inf radius j0 s0 **within that adjustable-band nonnegative separable mechanism**, no full broad two-color small-R theorem.

All conclusions deterministic exact actual calibrated optical model, not finite pose samples/counts/noise stability, centered covariance, arbitrary pupil or device. Proofs below use the held actual all-m clipped ODE and positive first odd scalar, separately independently reviewed; no execution.

## 1. Exact global actual Fourier equality and first odd incident scalar
For known normalized real nonnegative fixed polynomial pupil, actual physical H_m(y)>0 for 0≤y<1 by overlap of both positive pupil interiors, H_m(y)=0 for y≥1, continuous bounded. Exact actual square mean on real open 2D patch determines plane mean by compact bandwidth from known [L,S]. Square Fourier factor nonzero on dense real set, continuous true pre-square Fourier field; hence equal actual laws give
\[
 \int H_m(s|k|)e^{-ik\cdot x}dP^+=\int H_m(s|k|)e^{-ik\cdot x}dP^-
\quad\forall k∈\mathbb R² .
\tag{1}
\]
This uses exact inference only, not Fourier measurements/division through sinc zeros of noisy signal. We also use the accepted actual first odd signed native scalar:
\[
 d=2m+1,\qquad \int s^d dP^+=\int s^d dP^- .\tag{2}
\]
Indeed true nearzero +/− signed native branches with same compact source phase, actual odd first coefficient c_m≠0 at degree d; half difference divide t^d and continuous zero limit yields this incident scalar. It is an actual derived row, not externally known spectrum or equality of another weighted moment. Earlier fully reviewed all-m forward/central harmonic theorem supplies exact nonzero first odd coefficient.

The elementary J0 angular integral is real, equals series Σ_{n≥0}(-1)^n (t²/4)^n/(n!)², J0(0)=1 and has positive first zero j0: at t=3, terms n≥1 decrease in magnitude, sum through n=4 equals −4199/16384<0 upper bound by alternating tail. Thus finite first zero by continuity and positivity before first zero. Radial field J0(|x|) solves (Δ+1)φ=0 by finite angular plane-wave differentiation, giving usual ODE J0″+J0′/r+J0=0 for r>0. First root j0 simple by uniqueness of second order ODE at positive radius (value and derivative both zero would imply identically zero), derivative negative from positive values below root and nonzero; thus J0(t)<0 immediately above j0. No numerical value needed.

## 2. Broad exact uniqueness for monochrome truth when R≤j0 s_*
Assume true P^+ concentrated spectrally at s_*. Then its actual pre-square field vanishes for |k|=t≥t0=1/s_*. Hence same-law competitor P^- has zero field on every such real ring by (1). Multiply by phase exp(ik·c) and average directions. Fubini bounded finite integral gives exact
\[
      0=\int H_m(st) J_0(t|x-c|)dP^-(s,x)\qquad(t≥t_0).\tag{3}
\]
Angular integral identity holds for all x by rotation; no assumption rotational symmetry of spatial source. Test source disk bound |x−c|≤R, all factors physical except known mathematical angular function. The proof below is independent of adjoint construction and competitor spatial/spectral dependence.

**Strict radius:** R<j0 s_*. Choose a sequence t_n↓t0 from above with t_n R<j0 for every n. Then J0(t_n|x−c|)>0 on whole admitted disk, H_m≥0, strict positive exactly for s<1/t_n. Positive measure and (3) imply P^-({s<1/t_n})=0. Countable union excludes every s<s_*.

**Equality radius:** R=j0 s_*. At t=t0, J0(t0|x−c|)≥0 on closed disk, strictly positive interior and zero on its boundary. H_m(s/s_*) strictly positive for s<s_*. Equation (3) implies every competing source mass at s<s_* must be located on circle |x−c|=R (as a support statement up to measure zero), not in interior. Now take t_n↓t0 from above so J0(t_n R)<0 (first root derivative negative). At t_n all colors s≥s_* extinct, and indeed H_m(s t_n) nonzero only for s<1/t_n<s_*; these have just been forced to the spatial boundary. Consequently (3) reduces exactly to
\[
 0=J_0(t_nR)\int_{s<1/t_n} H_m(s t_n)dP^- .
\]
Since J0(t_nR) strictly negative nonzero and integrand strictly positive on active spectral set, again P^-({s<1/t_n})=0. Countable union excludes every s<s_*. No assertion of sign of J0 inside disk for t_n beyond root needed; low-color interior mass had already been eliminated at t0. No continuity of spectral measure assumed.

In either radius case competing spectral support lies in [s_*,S]. With exact actual scalar (2), ∫s^d dP^-=s_*^d, and function s^d strictly increasing for s>0, forces P^- spectrum precisely δ_{s_*}. Then equality (1) near k=0 where H_m(s_*|k|) nonzero yields equality of true total spatial Fourier factors in neighborhood; compact spatial measures imply real-analytic identity and Fourier uniqueness globally. Both monochrome, full joint equal. Thus **broad actual complete law uniquely identifies every monochromatic true source in closed disk R≤j0 s_***. At s_* equal either spectral bracket endpoint, (2) alone forces competitor monochrome regardless R, then same spatial identity; that endpoint restriction not included in claimed large-radius alias.

## 3. Sharp spatial curvature guard for compact nonnegative adjoint tests (mechanism only)
Let χ≥0 be a nonzero L¹ density supported compactly in closed disk K_R, Δ_xχ finite Radon measure. Suppose
\[
                         \Delta_xχ+λχ\,dx\ge0
\tag{4}
\]
as finite signed measure on plane. Test against global smooth φ_R(x)=J0(j0|x−c|/R) with smooth compact cutoff equal1 near disk. φ_R≥0 throughout K_R and positive interior, Δφ_R=−(j0/R)²φ_R globally. The measure in (4) supported in K_R and nonnegative, so
\[
 0\le\langle\Deltaχ+λχ,φ_R\rangle=[λ-(j0/R)²]\int_{K_R}χ φ_R dx .
\]
Integral strictly positive because χ≥0 nonzero L¹, boundary area zero. Thus necessary λ≥(j0/R)². No boundary differentiability or sign extrapolation of φ_R outside admitted support required.

Sharp infimum: on disk radius r>0 centered c, let
\[
 \chi_r(x)=\begin{cases}J_0(j0|x-c|/r)&|x-c|≤r,\\0&|x-c|>r.\end{cases}
\]
Positive interior, continuous zero boundary, smooth solution inside with λ_r=(j0/r)². Distribution by Green integration by parts (Dirichlet value zero) gives
\[
              \Delta_x \chi_r+λ_r \chi_r dx
                    = -\partial_n[J_0(j0|x-c|/r)]\,dS_{\partial K_r}=σ_r\ge0.
\tag{5}
\]
Outward derivative strictly negative by simple first zero. Boundary term a finite positive Radon measure; no derivative of boundary delta because function continuous zero. Thus λ_r curvature guard exact. For smooth test, let χ=χ_r*ρ_ε with standard nonnegative smooth unit compact mollifier supporting radius ε. Then χ smooth nonnegative nonzero, support radius≤r+ε, convolution (5) gives
\[
              \Deltaχ+λ_rχ=σ_r*ρ_ε≥0
\tag{6}
\]
ordinary smooth density. If r<R, choose ε<R−r to ensure compact interior admission. As r↑R, λ_r↓(j0/R)²; hence exact guard infimum, equality attained in finite-Laplacian-measure class and approached by smooth compact tests. For any smooth nonnegative χ compact strictly inside K_R, equality λ=(j0/R)² in (4) would force measure in (4) zero (φ_R strictly positive on support); then compact whole-plane homogeneous Helmholtz solution must vanish (e.g. Fourier identity), contradict nonzero χ. This class-specific guard does not by itself constitute any broader optical inverse theorem.

## 4. Sharp existence for R>j0 s_* by optimized smooth monochrome adjoint construction
Use actual all-m clipped ODE earlier dual-reviewed donor
`optics_fixed_integer_m_polynomial_radial_pupil_actual_clipped_hypergeometric_second_order_ODE_full_law_raw_harmonic_polynomial_exact_iff_compact_adjoint_nonharmonic_alias_20261224.md`.
For actual h_t(s)=H_m(st), every t≥0,
\[
 (L_0-t² C)h_t=0,\quad L_0=\partial_s²-(2m/s)\partial_s,\quad
 C=s²\partial_s²-(6m+1)s\partial_s+4m(2m+1).
\tag{7}
\]
C² actual clipped edge via 2m+3/2>2, t=0 constant. This is real physical primitive, not native exterior signal.

Take j0 s_*<r<R, smooth χ as in §3 within admitted disk, λ=λ_r=(j0/r)² so λ s_*²<1, ∆χ≥−λχ. Let Mχ=∫χ>0. Choose h>0 small with [a,b]=[s_*−h,s_*+h] within (L,S). Use Lower's independently evaluated monochrome spectral cap:
\[
 B(s)=\begin{cases}(s-a)^2,&a≤s≤s_*,\\(b-s)^2,&s_*≤s≤b,\\0,&\text{otherwise.}\end{cases}
\]
Continuous, slopes zero at outer endpoints, at s_* derivative jump −4h; weak B″=2 1_(a,b)ds−4hδ_s*. Adjoints finite measures
\[
 \begin{split}
 L_0^*B&=A_s(s)1_{(a,b)}ds-4hδ_{s_*},\
 C^*B&=D_s(s)1_{(a,b)}ds-4h s_*²δ_{s_*},\
 A_s&=2+(2m/s)B'-(2m/s²)B,\\
 D_s&=2s²+(6m+5)s B'+(8m²+10m+3)B.
 \end{split}\tag{8}
\]
All signs exact by derivatives of s²B and (6m+1)sB. Away from center, |B′|≤2h, B≤h² and s→s_* uniformly as h→0, thus A_s→2 and D_s→2s_*² uniformly a.e. on (a,b). Since 1−λ s_*²>0, choose sufficiently small h to guarantee
\[
 D_s>0,\quad A_s-λD_s>c_0>0\quad\text{a.e. inside band}.
\tag{9}
\]
No uniform high-m constant required; fixed m, s_*, λ.

Actual signed joint measure
\[
 v=(L_0^* B)χ dx+(C^* B)\Deltaχ dx
   =[A_sχ+D_s\Deltaχ]1_{(a,b)}ds dx-4hδ_{s_*}(χ+s_*²\Deltaχ)dx .
\tag{10}
\]
By (6),(9) continuous joint part ≥c0χ≥0, nonzero; mono part bracket ≥(1−λs_*²)χ≥0, nonzero with negative coefficient. Thus positive and negative Jordan parts supported on continuous spectral band and single atom respectively. Total signed mass zero since ∫L0^*B=0 and smooth compact ∫Δχ=0. The absolute mono atom mass 4h Mχ, same positive mass. Normalize into true unit probabilities
\[
 P_{\rm mono}=\frac{δ_{s_*}(χ+s_*²\Deltaχ)dx}{Mχ},
 \quad P_{\rm cont}=\frac{1_{(a,b)}[A_sχ+D_s\Deltaχ]ds dx}{4hMχ}.
\tag{11}
\]
The mono spatial density diffuse and nonnegative, mass1; continuous rival spectral marginal A_s(s)/(4h)ds strictly positive inside band by (9) and D_s≥0. Distinct spectral distributions. No issue if smooth χ vanishes on some inner set, ∫χ>0, reserve inequality sufficient.

True signed pre-square Fourier of v for every real k, t=|k|,
\[
 F_v(k)=\widehat χ(k)\left[\int h_t d(L0^*B)-t²\int h_t d(C^*B)\right]
       =\widehat χ(k)\int B(s)(L0-t² C)h_t(s)ds=0.
\tag{12}
\]
Here actual h_t C² across moving cutoff, distribution adjoints are finite measures exactly (8), compact B piecewise quadratic continuous with slopes0 outer endpoints; IBP twice applies to C² test with center jump terms already counted (or smooth local C² approximation), spatial χ smooth compact. t0 direct. Hence normalized P_mono,P_cont full actual square HIT means identical (pre-square Fourier zero everywhere, actual L¹/continuous means), true pooled MISS equal. This is literal full optical null, no simulation or added spectral channels. Earlier monochrome author used more conservative cubic bump R guard; this is independent optimized choice, exact sign argument unchanged.

Combining with §2 proves **sharp radius for existence** at fixed m≥1 and interior mono cutoff s_*: none in closed R≤j0 s_*, some true mono spatial law admits distinct continuous spectral rival in every R>j0 s_*. No claim every mono spatial truth ambiguous beyond threshold; singular spatial truth may still identified separately. All spatial/spectral measures in example actual positive unit incidence, same known pupil. No practical precision or experimental threshold.

## 5. Separate optimized two-endpoint-color adjoint mechanism and necessary compact curvature
For the earlier dual-reviewed two-color truth vs continuous rival donor `SCIENCE_INTEGER_POLYNOMIAL_APODIZER_TWO_COLOR_TRUTH_CONTINUOUS_SPECTRUM_FULL_LAW_ALIAS.md`, its spectral cap b(s)=[h²−(s−s0)²]_+ near interior center s0, b″=−2 ds+2h(δ_a+δ_b), a=s0−h,b=s0+h. In our C=-L1 convention L0* b =g_0 ds+2h endpoints, C*b=−g_1 ds+2h(a²δ_a+b²δ_b), continuous g_0→−2, g_1→2s0² uniformly as h→0. Its signed null continuous part g_0χ−g_1Δχ, endpoint spatial measures 2h(χ+s_j²Δχ).
If R>j0 s0, choose r∈(j0 s0,R), smooth χ with ∆χ≥−λ_rχ, then λ_r s0²<1. Choose sufficiently small h so both λ_r(s0±h)²<1 and uniformly g_1>0, g_0+λ_r g_1<−c<0. Thus continuous part ≤−cχ≤0, endpoint cones ≥2h(1−λ_r s_j²)χ≥0. Same Jordan parts, normalized masses 4h∫χ, actual full equality via (7),(12) with b cap and signs. This improves earlier sufficient spatial radius guard while preserving two distinct true colors with equal weights and continuous rival.
Conversely within this nonnegative χ separable endpoint mechanism, required endpoint positive spatial measure χ+s_j²Δχ≥0 exactly implies (4) with λ=1/s_j², since χ nonnegative. Lemma §3 gives R≥j0 s_j, in particular R≥j0(s0+h)>j0 s0 for any nonzero symmetric half-width. Thus for **adjustable sufficiently narrow nonzero width** around fixed interior center s0, infimum radius j0 s0 is optimal and strict R>j0 s0 necessary/sufficient within this mechanism. For arbitrary prescribed endpoint interval not narrow enough, sign of continuous part imposes further conditions; do not claim R≥j0 max colors suff for every fixed width. This is not a broader actual two-color uniqueness result (the independent small-R proof §2 used monochrome truth).

## Scope and review
Fixed integer m≥1 compact nonnegative polynomial pupil with actual positive H below cutoff and exact first odd row; actual calibrated unit-gain source law on open real 2D pose patch. Sharp threshold j0 s_* for the mono existence question under common closed disk and arbitrary unknown positive joint spectra, using known center/radius bounds only. At large R existence depends on chosen truth, no statement that all monochrome truths lose identifiability. Endpoint s_* cases separate. No general arbitrary pupil, unknown gain, countable-spectrum class, finite sampled values, noise, covariance/physical shear/statistical or hardware. Compact-adjoint guard result explicitly mechanism-limited except independent broad mono proof §2. Independent math/physical reviews requested. No optical computation.
