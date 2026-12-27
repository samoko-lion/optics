# Fixed known rank-two algebraic bound: Chebyshev localization and an explicit conservative degree constant

**Archival status:** independent mathematical and physical-scope PASS for the explicitly delimited actual observation and source model. No practical numerical effect, hardware or global minimax/optimal design claim.

**New refinement candidate, pending independent mathematical/physical review.** The earlier full known-fraction algebraic upper using fixed real-box conditioning and polynomial ordinary-moment duality has dual PASS. Here improve the *localization-degree certificate* by replacing the power of a quadratic window (outside exponent proportional to squared outer box width) with a squared normalized Chebyshev polynomial (outside exponent proportional to box width). Also give one explicit, intentionally very conservative dyadic degree constant for the exact fixture; this is paper arithmetic/inequalities only, not a numerical optimization, executable check, measured signal, claim of best K, or approach to the tied quarter exponent. Constants are not selected from data.

## 1. Same fixed model and existing proof skeleton

Keep fixed known normalized hard annulus ρ=1/2, s uniform q(ds)=ds/2 on [1,3], unit admitted throughput and zero chromatic displacement, registered unit square Q, known emission fractions h=s/4 and 1−h. Unknown compact nonnegative unit spatial components μ_A,μ_B, common fixed support. Actual raw untagged H/M at recorded real poses; no additional sources, labels, point stream or Fourier measurements. For genuine source-pair differences and their degree-m total Taylor component polynomials P_i, set
\[
 F_m(k)=K_A(k)P_A(k)+K_B(k)P_B(k),\quad
 K_i(k)=W(k)\int q(ds) w_i(s)H_\rho(s|k|) ,
\]
with w_A=1−h,w_B=h, W the known unit square Fourier factor. On Ω={|k|≤1}, |K_i|≤1; off Ω both vanish. Define A_m=∑_i||P_i||_{coeff} (global monomial coefficient ℓ¹ norm; complex coefficients allowed). The accepted algebraic upper needs a fixed K such that
\[
 A_m\le e^{Cm}\max_{|\alpha|≤K m}
                 |\int_\Omega k^\alpha F_m(k)dk|.
 \tag{1}
\]
Then actual bounded-patch complex interpolation/Cauchy controls ordinary moments with the single degree-(Km) factorial charge, separately from the true source compact Taylor tail 1/(m+1)!, giving coefficient difference ≤δ^{β} for any β<1/(K+1) at raw fit discrepancy δ; actual iid Legendre near-fit yields n^(-β'/2) for any smaller positive β'. The known mixture's selected raw moment combinations and nonlinear centering/tensor reserve are unchanged. We now derive explicit fixed (1) for K=2^34 by a conservative hierarchy. Numerical usefulness of this very large K is **not** asserted. The accepted previous theorem with unspecified fixed constants remains distinct.

## 2. Explicit central analytic and inverse determinant guards

For the clear analytic primitive h_c(z)=1−(4/π)∫_0^z√(1−w²)dw, if |z|≤1/2 then
\[
 |h_c(z)|≤2,\qquad |h_c(z)-1+(4/\pi)z|≤|z|³.
 \tag{2}
\]
Indeed the principal square root has Re≥0 in that disk, and its difference from one is −w²/(1+√(1−w²)), of modulus at most |w|². Integrate on the straight segment; 4/(3π)<1. The first bound follows directly from the bounded derivative (π>3, √(1+1/4)<6/5). The normalized annular central germ at ρ=1/2 is [h_c(±ts)+(1/4)h_c(±2ts)−1/2]/(3/4). It therefore has magnitude ≤4 whenever |2ts|≤1/2. Its positive odd part has coefficient c_1=−8/π with |c_1|≥2, and remainder after linear term at color s bounded by 4|ts|³≤108 |t|³.

For each effective known signed row B_i^±(t)=∫q w_i(s)\mathcal H_±(ts), put \widetilde B_i(t)=[B_i^+−B_i^-]/(2c_1t), analytic through zero. The known moment matrix is
\[
 M(t)=\begin{pmatrix}1/2&1/2\\\widetilde B_A(t)&\widetilde B_B(t)\end{pmatrix},
 \quad M(0)=\begin{pmatrix}1/2&1/2\\11/12&13/12\end{pmatrix}.
\]
For |t|≤2^(−6), (2) gives each lower-row error from its zero value ≤54|t|². Hence |det M−1/12|≤54·2^(−12)<1/24. The lower row entries have magnitude <3, so every inverse row absolute sum <2^7 on this small disk. For any real unit v and |t|≤2^(−6) the entire calibrated square factor obeys |W(tv)−1|≤2|t| (write its integral over the centered square and use |e^z−1|≤|z|e^{|z|}); in particular |W(tv)|≥1/2. No real optical cutoff near this disk is used.

Take fixed t_0=2^(−8), and central Cauchy circle |t|=r_c=2^(−10)=t_0/4. Signed ray analytic combinations
\[
 F_{m,v}^\pm(t)=W(tv)(B_A^\pm(t)P_A(tv)+B_B^\pm(t)P_B(tv))
\]
agree with the physical F_m(tv) on the respective real signed central intervals. On |t|=r_c the arithmetic average and the half difference divided by c_1 t give the two known inverse rows. The preceding explicit denominator bounds imply, conservatively, max_i|P_i(tv)|≤2^20 max_σ|F_{m,v}^σ(t)| there. Cauchy extraction for the degree-m univariate ray polynomial coefficients then yields, for m≥2,
\[
 A(v):=\sum_{i,j}|[t^j]P_i(tv)|
       ≤2^{24m}\max_\sigma\sup_{|t|≤r_c}|F_{m,v}^\sigma(t)| .
 \tag{3}
\]
Indeed sum at most 2(m+1) inverse powers r_c^(−m), factor 2^20, and m+1≤2^m; these are covered by the displayed generous constant. The common signed t convention is essential: this is not conjugating the unknown source.

## 3. Concrete box choices and explicit local polynomial conditioning

Use centers k_±=±t_0 e_1. The known K_i extend holomorphically to the complex coordinate polydiscs centered there with radius a_a=2^(−12)=t_0/16. To check, write k=(±t_0+ζ_1,ζ_2), |ζ_i|≤a_a. Then |(k·k)/t_0²−1|≤2/16+2/16²<1/4. Choose the radial square root matching positive t_0; |r(k)|<2 t_0, all |2s r|<12/256<1/2, so the central annular formula is valid. Its magnitude bounded by 4 from (2); W complex magnitude ≤2 on this compact polydisc by its square integral. Thus each K_i has holomorphic sup bound ≤16. On these centers take outer real box halfwidth a_o=2^(−14)=a_a/4, and inner box halfwidth a_i=2^(−24).

For local rank conditioning, let I_+ be the signed-ray real interval about t_0 of length ℓ=2^(−26)=a_i/4, I_−=−I_+, and Θ the angular sector |arg v|≤2^(−19)=a_i/(8t_0). Every t v with t in respective I_± and v∈Θ lies inside the corresponding inner box (longitudinal and transverse coordinate deviations controlled by |t−t_0| and |v−e_1|≤|arg v|). The positive polar patch also contains the rectangle centered t_0 e_1 of halfwidth a_r=2^(−31)=a_i/128: for such points radial deviation ≤√2 a_r<ℓ/2, |arg|≤2 a_r/t_0<2^(−19). This is a fixed nonempty rectangle, though small.

Set E(v)²=∫_{I_+∪I_-}|F_m(tv)|²dt. Use Lagrange interpolation of each known signed combination with J_s+1 nodes chosen in nonoverlapping intervals of length ℓ/[2(J_s+1)] separated by gaps of that length. At one point in each interval |F_m|≤√[2(J_s+1)/ℓ] E(v) by the L² average. Node separation lower bound |i−j|ℓ/[2(J_s+1)] follows from construction. For evaluation on |t|≤r_c the numerator factors ≤2t_0 and denominator factorial separation bounds yield absolute Lagrange sum ≤
\[
 [2^{20}(J_s+1)]^{J_s}2^{J_s}/J_s!≤2^{24J_s}.
\]
Here 2t_0=2^(−7), ℓ=2^(−26), J_s!≥(J_s/e)^{J_s}, e<3, (J_s+1)/J_s≤2. The node-value multiplier √[2(J_s+1)/ℓ]≤2^14·2^{J_s}; hence the total L²-node term is ≤2^{26(J_s+1)}E(v).

Use the circle of radius 4t_0 centered at the relevant sign midpoint as interpolation contour. On it |t|≤5t_0<1/12 and |2s t|≤30/256<1/2. Known signed kernels bounded from (2), |W(tv)|≤2, and polynomial magnitudes bounded by A(v) since |t|<1. Therefore the analytic combination is bounded by 8A(v). In the Cauchy interpolation remainder at |t|≤t_0/4, numerator distances to any real interval node are ≤1.5t_0, denominator ≥3.75t_0, ratio <1/2; the evaluation-to-contour factor is <2. The uniform remainder is at most 2^4·2^(−J_s)A(v). Combining with (3),
\[
 A(v)≤2^{24m}\{2^{26(J_s+1)}E(v)+2^4 2^{-J_s} A(v)\}.
\]
Take integer J_s=32m+8 (≤36m for m≥2), absorb the second term (<A(v)/2), giving the conservative
\[
 A(v)≤2^{1000m} E(v).
\tag{4}
\]
This J_s is a mathematical interpolation order in the polynomial conditioning proof, not the degree of the final ordinary moment test or actual count. No Fourier samples on these nodes are observed; they are used only to prove (4) from the continuous real L² norm.

Polar integration on Θ gives ∫ E(v)²dθ≤2^9∫_{B_{in,+}∪B_{in,-}}|F_m(k)|²dk, since |t|≥t_0/2=2^(−9). On the positive polar patch |P_i(tv)|≤A(v), |t|<1, so each component L² norm on the contained rectangle is bounded by 2^{1000m+5} times the joint inner-box F_m L² norm.

Finally on the halfwidth-a_r rectangle the tensor orthonormal Lebesgue Legendre basis uses affine coordinate (x−center)/a_r of coefficient ℓ¹ norm ≤2^32. By recurrence the monomial coefficient norm of P_j((x−center)/a_r) is at most (2·2^32+1)^j≤2^{34j}. The orthonormal factor ≤(m+1)2^16 in each dimension. Even retaining all tensor basis terms i,j≤m, their coefficient norms and summation show
\[
 \|P_i\|_{coeff}≤(m+1)^4·2^{32+68m}\|P_i\|_{L²(\text{rectangle})}
                 ≤2^{90m}\|P_i\|_{L²(\text{rectangle})}\quad(m≥2).
\]
We used (m+1)^4≤2^{4m}, 32≤16m. Combining both components with the polar bound gives the deliberately relaxed explicit local energy bound
\[
 \int_{B_{in,+}\cup B_{in,-}}|F_m|²\ge 2^{-3000m} A_m².
 \tag{5}
\]
The inner box is small but fixed. All constants above are ordinary analytic inequalities, not numerical matrix conditioning or observed-field values.

## 4. Squared-Chebyshev polynomial localizer and its coefficient norm

Replace the earlier powered quadratic weight by a stronger polynomial outside suppressor at the same fixed center k_σ. Let ξ=|k−k_σ|² on real k, a_* = a_o²=2^(−28) and b_*=4. On Ω one has 0≤ξ≤b_*. Put
\[
 z(\xi)=\frac{2\xi-(b_*+a_*)}{b_*-a_*},\quad
 x_0=-z(0)=\frac{b_*+a_*}{b_*-a_*}>1,\qquad
 \omega_{\sigma,r}(k)=
       \left(\frac{T_r(z(\xi))}{T_r(z(0))}\right)^2 ,
\tag{6}
\]
where T_r is the ordinary real Chebyshev polynomial of the first kind. This is nonnegative real polynomial of total degree 4r in k (not a rational test or unknown optical filter). It is ≤1 on Ω: for ξ∈[a_*,4], |T_r(z)|≤1, and for 0≤ξ<a_* the magnitude equals cosh(r arcosh(−z(ξ)))≤cosh(r arcosh x_0). Denominator magnitude at least one, known.

Outside the outer box ξ≥a_*; with γ_0=arcosh x_0≥a_o/2 the denominator magnitude is cosh(rγ_0)≥e^{rγ_0}/2. The stated lower on γ_0 follows from x_0−1=2a_o²/(4−a_o²)>a_o²/2 and cosh(a_o/2)−1≤(a_o/2)² for 0<a_o<1, using the elementary cosh series. Consequently
\[
 \omega_{\sigma,r}(k)≤4e^{-a_o r}≤4\,2^{-2^{-14}r}
 \quad(k\notin B_{out,\sigma}).
 \tag{7}
\]
This is the improvement over the earlier quadratic-window power with outside exponent of order a_o² r.

On the inner box ξ≤2 a_i²≪a_o²/2. Write x(ξ)=−z(ξ). Then x(ξ)−1≥a_o²/4, so derivative of arcosh on [x(ξ),x_0] is ≤2/a_o. Also x_0−x(ξ)=2ξ/(4−a_o²)≤ξ. Thus γ_0−arcosh x(ξ)≤2ξ/a_o. The corresponding ratio of cosh values is at least e^(−2r ξ/a_o)/2, hence
\[
 \omega_{\sigma,r}(k)\ge\tfrac14 e^{-8r a_i²/a_o}
             ≥\tfrac14 2^{-16 r a_i²/a_o}
             =\tfrac14 2^{-2^{-30}r}
 \quad(k\in B_{in,\sigma}).
 \tag{8}
\]
The conversion uses log 2>1/2. This retains the necessary small inner-radius penalty independent of m, and does not approximate unknown optical fields.

Coefficient control is also exponential: z(ξ(k)) is a fixed quadratic with bounded coefficients, e.g. ℓ¹ norm <16 from |k_σ|≤1 and b_*=4; Chebyshev recurrence T_{r+1}=2z T_r−T_{r−1} then bounds composed coefficient norm by (2||z||+1)^(r+1)≤33^(r+1). Squaring that and dividing by the fixed-per-r denominator of modulus ≥1 gives ||ω_{σ,r}||_{coeff}≤2^{12(r+1)}. No measured or ill-conditioned optimization of the localizer is used.

## 5. Explicit fixed degree hierarchy and ordinary moment dual

Use degree-D Taylor polynomials \widetilde K_{i,\sigma,D} of known K_i at k_σ, in centered coordinates. From the radius-a_a polydisc sup16, at a_o=a_a/4, Cauchy gives tail sum ≤16∑_{j>D}(j+1)4^(−j)≤2^6 2^(−D) for D≥1. In global monomial coefficient norm the shifted degree-j terms cost at most 16(j+1)2^{12j}·2^j, since 1+|k_σ|≤2; summing j≤D gives ≤16(D+1)^2 2^{13D}≤2^{20D} for D≥1. Thus
\[
 \sup_{B_{out,\sigma}}|K_i-\widetilde K_i|≤2^6 2^{-D},
 \qquad \|\widetilde K_i\|_{coeff}≤2^{20D}.
 \tag{9}
\]
This is approximation only on the outer guarded box; outside no smoothness of the actual effective transfer is used.

For m≥2 choose **fixed multiples**
\[
 D=2^{12}m,\qquad r=2^{19}D=2^{31}m .
\tag{10}
\]
Define T_{σ,m}=\widetilde K_{A,σ,D}P_A+\widetilde K_{B,σ,D}P_B. On Ω, |F_m|≤A_m, |T|+|F_m|≤2^{21D}A_m by (9). On B_out |T−F_m|≤2^6 2^(−D)A_m. Define nonnegative energy E=∑_σ∫_Ω ω_{σ,r}|F_m|². Equations (5) and (8) imply
\[
 E\ge \tfrac14 2^{-2^{-30}r-3000m} A_m²
      =\tfrac14 2^{-3002m} A_m².
\]
The genuine global ordinary-moment dual integrals are
\[
 I_\sigma=\int_\Omega F_m(k)\,\omega_{\sigma,r}(k)
                                  \overline{T_{\sigma,m}(k)}d^2k .
\]
Conjugating T on real k is conjugating its polynomial coefficients for this mathematical dual, not conjugating an unknown optical signed germ. Split each error integral E−∑I into B_out and its complement. With |Ω|≤4, two signs, and the bounds (7),(9), one obtains conservatively
\[
 |E-I_+-I_-|\le 2^{10} A_m²\{2^{-D}+2^{21D-2^{-14}r}\}.
\]
Indeed on the interior weight ≤1; outside it is ≤4·2^(−2^−14 r). Since 2^(−14)r=32D, the latter exponent is −11D. Relative to the energy lower this error is <E/2 for every m≥2: D=4096m, first relative exponent ≤12−(4096−3002)m, second ≤12−(11·4096−3002)m. This is an explicit noncircular verification of both Taylor error and global spill despite clipped support. In particular no approximate optical tail behavior is used.

Thus |I_+|+|I_-|≥E/2. The dual polynomial ω_{σ,r} \overline{T_{σ,m}} has total degree ≤4r+D+m=(2^33+2^12+1)m <2^34 m and coefficient norm ≤A_m 2^{12(r+1)+20D}, by submultiplicativity and (9). Every one of its integrals against F_m is an ordinary spectral moment of degree ≤2^34 m with those coefficients, not a weighted measured OTF channel. Combining energy and coefficient norms and cancelling A_m if nonzero proves (1) with the concrete
\[
 \boxed{K=2^{34}}
\]
and some fixed exponential-in-m coefficient constant (large, but independent of m). If A_m=0 the statement is trivial. This numeric K is an exact deliberately conservative dyadic upper on the proof degree, not computed from any optical data or optimized over geometry. The Chebyshev suppressor trades a fourfold polynomial degree per r for outside damping proportional to a_o rather than a_o², reducing the certified localization requirement in this hierarchy.

## 6. Actual H/M covariance rate consequence, only if accepted

The rest is exactly the independently reviewed full-rank ordinary moment proof. Two admitted actual raw square means differing ≤δ on their fixed real fitting square have ordinary frequency moment differences through degree K m bounded by C δ exp[C'log(1/δ)/loglog(1/δ)] C_0^(K m)(K m)! from fixed-patch complex interpolation and Cauchy derivative identity. This uses compact actual Fourier support, not observed Fourier ordinates. For the source-difference Taylor polynomials the compact omitted remainder contributes C^m/(m+1)! to all such moments *separately* since |k_i|≤1. Thus (1) with this K implies coefficient discrepancy at most
\[
 e^{Cm}\big[\delta e^{C'\log(1/\delta)/\log\log(1/\delta)}(K m)!
                       +C^m/(m+1)!\big].
\]
Take m=floor[log(1/δ)/((K+1)loglog(1/δ))] asymptotically, not a proposed finite computation degree. Exact low component jets then have pair bound C_β δ^β for any fixed β<1/(2^34+1). In the actual true-n iid H/M design, the reviewed local Legendre raw estimator plus measurable admitted near-fit gives r_n=n^(−1/2)polylog n forward error with bounded exceptional loss. Therefore selected raw means/second tensors and (once-centered) covariance family have sufficient RMSE O(n^(−β'/2)) for every β'<1/(2^34+1). Optional normalized shear requires uniform positive selected covariance reserve. This is conditional on independent acceptance of the explicit-degree refinement itself; the previous accepted existence of some fixed exponent holds separately.

This exponent is intentionally extremely small and supplies *no practical numerical accuracy/dose*. It does not improve the unknown actual optimum, leading quarter-exponent tied-submodel lower, or assert exact endpoint. Its merit is a fully spelled-out finite degree budget from fixed known geometric guards and a better localization hierarchy, with exponential coefficient growth rather than hidden factorial spill. No unknown fractions, arbitrary spectral rank, additional data stream, source calibration uncertainty, physical detector or entrance-efficiency equivalence is included.

**Review gates.** Explicit DC germ/inverse denominator bounds, L² radial nodes and local coefficient constants to (5), valid real nonnegative Chebyshev weights on the containing disk with correct inside/outside exponents and coefficient norm, guarded known kernel Taylor bounds and explicit degree hierarchy to avoid spill, and ordinary-moment actual-square comparison under existing finite-count proof. No numerical or test execution.
