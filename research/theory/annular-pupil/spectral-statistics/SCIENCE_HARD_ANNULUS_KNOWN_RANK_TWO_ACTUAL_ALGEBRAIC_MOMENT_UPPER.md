# Full known rank-two mixture: candidate algebraic actual-count covariance upper by localized ordinary spectral moment duality

**Archival status:** independent mathematical and physical-scope PASS for the fixed actual source model or explicitly delimited proof template. No arbitrary source, rate optimality or empirical performance claim.

**New analytic candidate requiring independent math/physical review.** This seeks a stronger sufficient upper for the *full known two-component class*, not the tied-profile submodel. The argument uses fixed-degree analytic conditioning on a pair of real signed central boxes, then an explicit polynomial dual of degree at most K m for Taylor-polynomial component differences of degree m, where K is one finite fixed constant from the guard/spill choices. Only actual H/M bounded-pose raw mean comparisons and their ordinary spectral moments are used. No measured Fourier node, observed component, tag, extra point stream, optical computation or claim of best exponent. If accepted it gives an algebraic upper with a conservative positive exponent, not a match to the tied-component quarter lower.

## 1. Fixed source model, known kernels and statement

Keep exactly the dual-audited source restriction
\[
 \rho=1/2,\quad q(ds)=ds/2\ (1\le s\le3),\quad h(s)=s/4,
 \qquad \mu_s=(1-h(s))\mu_A+h(s)\mu_B .
\]
Both compact unknown unit spatial component probabilities μ_A,μ_B are arbitrary within the fixed common radius-R support, may coincide, and may have different centers. This is the full stated rank-two *known fixed emission-fraction* prior, not unknown fractions or a latent spectral observation. The normalized hard annulus, unit efficiency at declared admitted plane, zero chromatic displacement and one physical registered unit square Q are known. At every true incident record only actual HIT or genuine complement MISS at the logged real pose. Fix iid uniform design on the same bounded nonempty open fitting square D. No extra source/point record or detected-only count denominator.

The actual spatial mean Fourier transform for the difference of two such admissible source pairs at the same supplied state is (negative forward Fourier sign, inverse factor (2π)^−2)
\[
 F(k)=\widehat{Y_1-Y_2}(k)=K_A(k)D_A(k)+K_B(k)D_B(k),\qquad
 K_i(k)=W(k)\int q(ds)w_i(s)H_\rho(s|k|),
\quad w_A=1-h,\quad w_B=h.
 \tag{1}
\]
Here W=hat(1_Q) is the known aperture multiplier, D_i=hat μ_{i,1}−hat μ_{i,2} are compact-source characteristic differences, entire with real bounded mass. Each K_i is a fixed known effective broadband transfer times W, not an independent observed field. K_i vanish outside the common disk Ω={|k|≤1}; inside, |K_i|≤1 from physical normalized OTF and aperture. This is the true raw square field, including clipped active/inactive annular terms globally. Any nonanalyticities at real zero or moving effective cutoff radii are allowed.

**Candidate statement.** There is one finite fixed positive integer K (determined by the box guards and hierarchy below; not claimed best) such that for every 0<β<1/(K+1), whenever the actual raw mean discrepancy on D of these two admitted models is δ sufficiently small, all their component first/raw-second moment differences have bound C_β δ^β. Thus all normalized nonnegative selected target covariance differences have the same order simultaneously, and selected normalized tensor shear under a common positive tensor floor likewise. On the actual fixed iid true H/M experiment this implies a measurable admitted-fit upper C_{β'} n^{-β'/2} for any 0<β'<1/(K+1), for large n after the harmless empirical logarithms and bounded failure loss. This positive fixed algebraic exponent would improve the separately proved subpower sufficient upper on the full two-component class. The prior tied-class quarter lower is not matched and no matching lower is claimed. Physical shear interpretation still requires selected intrinsic aggregate isotropy and inverse-stretch support reserve.

The key quantitative proposition is a polynomial **ordinary-moment** bound:
for arbitrary two complex polynomials P_A,P_B of total degree ≤m put
\[
 F_m=K_A P_A+K_B P_B,\qquad
 A_m=\|P_A\|_{coeff}+\|P_B\|_{coeff}
\]
where coefficient norm is the sum of absolute monomial coefficients. For some fixed C,K independent of m,
\[
 \boxed{\displaystyle
 A_m\le e^{Cm}\max_{|\alpha|\le K m}
          \left|\int_\Omega k^\alpha F_m(k)d^2 k\right|.}
 \tag{2}
\]
We prove (2) by local two-branch conditioning and fixed-degree polynomial duality, without assuming smoothness of K_i on all of Ω. This also handles complex polynomials more generally than the real-symmetric source Taylor jets. All fixed constants can be enlarged for finitely many small m with m≥2, which suffices for moments.

## 2. Guarded local rank two condition for polynomial profile pairs

The exact accepted signed DC algebra yields known analytic functions
\[
 B_i^\pm(t)=\int q(ds)w_i(s)\mathcal H_\pm(ts),
\]
where \mathcal H_± are the normalized central signed annular OTF germs (all clear terms active, cross saturated). They are uniformly holomorphic on a fixed complex disk |t|<1/12. For all real unit rays v,
\[
 F_{m,v}^\pm(t)=W(tv)\{B_A^\pm(t)P_A(tv)+B_B^\pm(t)P_B(tv)}
\]
are the signed analytic restrictions; on positive physical t and negative physical t respectively they agree with the actual F_m(tv). Both use the same polynomial factor at their common signed variable t. There is no global extension across physical cutoffs in this argument.

Their arithmetic average divided by W gives the row (w_A^0,w_B^0)=(1/2,1/2). Their half difference divided by W c_1 t, c_1=−8/π, gives the known analytic row
\[
 \widetilde B_i(t)=[B_i^+(t)-B_i^-(t)]/(2c_1t)
\]
with removable value ∫q s w_i at zero. The analytic inverse matrix is
\[
 M(t)=\begin{pmatrix}1/2&1/2\\ \widetilde B_A(t)&\widetilde B_B(t)\end{pmatrix},
 \quad M(0)=\begin{pmatrix}1/2&1/2\\11/12&13/12\end{pmatrix},
 \quad \det M(0)=1/12.
\]
Thus there is one fixed small disk about zero, with known determinant floor and nonzero W(tv) uniform in v, where M(t) is boundedly invertible. Choose a fixed radius r_c>0 strictly inside this disk. It can be further decreased below a small fixed signed interval's central-to-contour margins; no varying optical factor is involved.

We need a local L² inequality for F_m on two fixed central **real boxes**. Choose a fixed small positive t_0 so the complex discs centered ±t_0 of radius 4t_0 are inside |t|<1/12. Fix r_c≤t_0/2, inside the inverse disk. Let k_±=±t_0 e_1. Choose a fixed outer real box B_{out,±} centered k_±, each a small axis-aligned square with halfwidth a_o>0. It lies strictly inside the above physical positive/negative radial guarded neighborhood and the compact containing disk Ω. In fact we will choose a_o sufficiently small in §3 so each K_i admits a uniformly bounded holomorphic two-variable extension on a fixed larger complex polydisc there. The row matrix inverse and signed ray interpolation do not require the *inner* box to be as large as this outer box.

For any subsequently chosen inner box B_{in,±} of halfwidth a_i∈(0,a_o/2), choose a fixed angular sector Θ of real unit v around e_1 and a fixed interval I_+ centered t_0 of length ℓ>0, I_−=−I_+, so that all t v with v∈Θ,t∈I_± belong to B_{in,±}, and the positive polar patch {t v:t∈I_+,v∈Θ} contains a nonempty real rectangle. This is possible by continuity at (t_0,e_1) and the local nonsingularity of polar coordinates for t>0. Choose ℓ≤t_0/2. Its constants may depend on a_i but not m. Let
\[
 A(v)=\sum_{i=A,B}\sum_{j=0}^m|[t^j]P_i(tv)|,
 \quad E(v)=\left(\int_{I_+\cup I_-}|F_m(tv)|^2dt\right)^{1/2}.
\]
The analytic continuation of F_{m,v}^± on the indicated fixed radius-4t_0 discs has uniform upper bound C C_0^m A(v) by bounded known signed optics and the elementary polynomial bound on a fixed complex disk. This uses polynomial source approximants, so no unstable recovery of an arbitrary unknown entire characteristic is being assumed.

**Local interpolation with L² real data.** For J+1 nodes choose one real point in each of J+1 intervals of length ℓ/[2(J+1)] inside I_σ, separated by gaps of the same length. The squared integral bound E(v)^2 ensures a node with |F_m(tv)|≤[2(J+1)/ℓ]^(1/2) E(v) in each interval. Pair spacings are at least |i−j|ℓ/[2(J+1)]. On |t|≤r_c the node distances are at most 2t_0, so the Lagrange absolute-basis sum is bounded by C_ℓ^J using factorial denominators and J!≥(J/e)^J. Absorb √(J+1) in C_ℓ^J. The Cauchy interpolation remainder on the radius-4t_0 contour around ±t_0 has denominator node distances at least 4t_0−ℓ/2, target-node numerator distances at most 1.5t_0+ℓ/2, and a fixed contour-to-target margin. Thus for some absolute fixed γ<1,
\[
 \sup_{|t|\le r_c}|F_{m,v}^\sigma(t)|
 \le C_ℓ^{J+1}E(v)+C C_0^m A(v)\gamma^{J+1}.
\tag{3}
\]
For example ℓ≤t_0/2 makes the distance ratio at most (7/4)/(15/4)<1/2. This is polynomial interpolation of the true known analytic signed combinations, not hypothetical complex frequency data.

At |t|=r_c use W(tv) floor and the known inverse M(t) on this fixed complex circle; division by c_1t bounded. It yields |P_A(tv)|+|P_B(tv)|≤C max_σ|F_{m,v}^σ(t)| there. By Cauchy coefficient extraction, A(v) is bounded by e^{C_1 m} max_σ sup_{|t|≤r_c}|F_{m,v}^σ(t)| (sum of m+1 inverse radius powers, fixed r_c). Plug (3) with J fixed proportional to m plus a fixed offset, large enough to make e^{C_1m} C C_0^m γ^{J+1}≤1/2. Thus this remainder absorbs into left side, and for each v∈Θ
\[
 A(v)≤e^{C_2 m}E(v).
\]
Constants may depend on the chosen inner geometry, including ℓ, but not m or v.

For real t∈I_+, |t|≤1, |P_i(tv)|≤A(v). Integrate over the polar patch using Jacobian t bounded above and below; the radial-angle integral of E(v)^2 is bounded by a fixed multiple of \|F_m\|²_{L²(B_{in,+}\cup B_{in,-})}. Hence the L² norm of each P_i on the fixed real rectangle inside the polar patch is bounded by e^{Cm} times this local F_m norm. A polynomial of total degree m has global monomial coefficient sum bounded by e^{Cm} times its L² norm on that fixed rectangle: expand in the local affine-coordinate orthonormal tensor Legendre basis through degree m in each variable, coefficient sums grow at most geometrically by recurrence and the fixed coordinate translation/scales (they add exponential factors), and the finite polynomial dimension factor is polynomial in m. This works for complex coefficients with the usual complex L² norm. Consequently
\[
 \|F_m\|^2_{L^2(B_{in,+}\cup B_{in,-})}
 \ge e^{-C_{cond} m} A_m^2 .
 \tag{4}
\]
All constants fixed after selecting the inner box geometry. This is the required local rank-two polynomial conditioning with **exponential**, not factorial, loss. Its use of both signed physical regions and the known nonzero determinant is essential; merely estimating an effective scalar positive OTF would not bound two distinct polynomials.

## 3. Fixed polynomial localization hierarchy: local energy from ordinary global moments

Now construct the dual polynomials used to test the actual raw moments. This is the new step that avoids pretending (4)'s local Fourier L² norm is observed.

For the fixed centers k_± sufficiently near nonzero real ±t_0 e_1, the known radial positive root is holomorphic on a fixed complex polydisc about each center, matching the physical positive radial radius on the corresponding real box; choose polydisc radius a_a≪t_0 so all scaled radial values stay strictly central (both clear primitives active, mixed cross saturated). Thus both known K_i are bounded holomorphic there, including entire W. On the outer real boxes B_{out,±} of halfwidth a_o≪a_a choose Taylor polynomials K_{i,±,D} of total degree D in the centered coordinates. They obey fixed constants c_a,C_a>0:
\[
 \sup_{B_{out,\pm}}|K_i-K_{i,\pm,D}|≤C e^{-c_a D},\qquad
 \|K_{i,\pm,D}\|_{coeff}≤C e^{C_a D}.
\tag{5}
\]
Indeed Cauchy in that polydisc gives coefficient bounds C a_a^{−|α|}; tail on a_o≤a_a/4 sums (j+1)(1/4)^j, which is exponentially small in D; expanding shifted powers into global monomials costs only fixed exponential factors. The second bound holds globally as a polynomial coefficient estimate; it does not claim accurate approximation outside the outer box. Thus clipped/mixed nonanalyticities on the remainder of Ω are allowed and will be treated solely by boundedness and spill.

Let nonnegative real localization polynomial on Ω
\[
 w_\pm(k)=1-\lambda|k-k_\pm|^2,\qquad \lambda=1/16 .
\]
On Ω, |k-k_±|≤2 so 3/4≤w≤1. Outside B_{out,±} one coordinate distance≥a_o, so w≤1−λ a_o²=e^{−c_o} with fixed c_o>0. On B_{in,±} halfwidth a_i≪a_o, w≥1−2λ a_i²=e^{−c_i}; c_i>0 can be made arbitrarily small by choosing a_i sufficiently small. Its polynomial coefficient norm is fixed; the rth power costs only exp(C r) in coefficient norm.

Choose the constants in this order to avoid a circular leakage balance.

1. Fix the outer analytic boxes, hence c_a,C_a,c_o of (5) and the outside decay; enlarge C_a so coefficient bounds for sums/products of known approximants are covered.
2. Choose a fixed S≥1 with S≥4 C_a/c_o (take S larger if C_a=0). Pick a_i>0 so small that c_i≤c_o/4 and S c_i≤c_a/4. Then fix the inner ray geometry of §2; its possibly large C_cond in (4) is now fixed.
3. Choose D=ceil(C_D m) and r=ceil(S D) with C_D fixed sufficiently large after knowing C_cond, so both exponential errors below can absorb the desired local energy. Every degree is still at most a fixed multiple of m.

To see the explicit inequalities let
\[
 T_{\pm,m}(k)=K_{A,\pm,D}(k)P_A(k)+K_{B,\pm,D}(k)P_B(k).
\]
On Ω the true |F_m|≤C A_m since |k_j|≤1 and |K_i|≤1. On B_{out,±}, |T_{±,m}−F_m|≤C A_m e^(−c_a D) by (5); on the rest, |T|+|F_m|≤C A_m e^(C_a D). All constants independent of polynomial pair. Define E=∑_±∫_Ω w_±^r |F_m|². Equation (4) and inner weight lower give
\[
 E≥e^{-c_i r-C_{cond}m}A_m^2 .
\]
The difference between E and the two complex dual integrals I_±=∫_Ω F_m w_±^r \overline{T_{±,m}} is bounded in absolute value by
\[
 |E-I_+-I_-|≤C A_m^2
       \{e^{-c_a D}+e^{-c_o r+C_aD}\}. \tag{6}
\]
This follows by splitting each true integral into its B_out and complement, using the positive weight ≤1 inside and exp(−c_o r) outside. No approximability of K_i outside its box or sign/cancellation of the clipped raw field is asserted.

The first relative exponent in (6) after dividing by E is −c_a D+c_i r+C_cond m≤−(3/4)c_a D+C_cond m+C. The second is −(c_o−c_i)r+C_aD+C_cond m≤−(1/2)c_o S D+C_cond m+C using S≥4C_a/c_o, c_i≤c_o/4; ceilings change only a fixed additive constant. Therefore one sufficiently large fixed C_D makes each term ≤1/4 of E for all sufficiently large m (and C_D or additive offsets may be enlarged to cover m≥2). This is possible even if shrinking the inner boxes makes C_cond large; it is chosen *after* the inner geometry and does not change c_i,c_o, c_a,C_a. The localization–approximation–conditioning hierarchy is explicit and avoids choosing a degree based on unknown pair values.

It follows ∑|I_±|≥E/2≥(1/2)e^{−C_7m}A_m² since r≤fixed multiple of m. For real k the conjugate of T_{±,m}(k) is the polynomial with conjugated coefficients. The corresponding test polynomial w_±^r \overline T has total degree ≤2r+D+m≤K m for some one fixed integer K (e.g. choose K larger than 1+(2S+1)(C_D+2)+4). Its coefficient norm is ≤C A_m exp[C(r+D)]≤A_m e^{C_8m} by submultiplicativity of coefficient ℓ¹ norm, (5), and the fixed polynomial w's norm. Thus each |I_±| is at most A_m e^{C_8m} times max ordinary moment |∫_Ω k^α F_m| for |α|≤K m. Cancel A_m if nonzero, otherwise the conclusion is trivial. This proves (2) with a fixed finite K. No claim that this K is numerically small or optimal, and no simulated Gram/determinant threshold is used. Test polynomials may depend on the perturbed pair via P_i for this deterministic dual proof; they are not a selected physical measurement or an implemented estimator.

## 4. Ordinary moments controlled by actual bounded-patch square data; separate Taylor tail

Take the actual ΔY mean discrepancy sup_D|ΔY|≤δ, B=log(1/δ). Compact optical support Ω and |F|≤2 supply entire spatial extension bound C e^{|Im z_1|+|Im z_2|} for ΔY(z), by direct inverse Fourier integration. The already audited fixed-real-patch complex-polydisc interpolation gives
\[
 \sup_{|z_i|≤r_z}|\Delta Y(z)|≤C\delta\exp[C' B/\log B]
\]
for one fixed positive complex radius r_z about the registered origin (not necessarily the fitting square center). For completeness choose J_s=ceil[2B/log B] equally spaced real nodes along each coordinate of a fixed fitting inner square. The fixed target complex radius has absolute Lagrange amplifier C_0^{J_s}; contour radius proportional to J_s in that coordinate has entire numerator bound e^{C J_s} and remainder ≤exp[−J_s log J_s+C J_s]=exp[−2B+o(B)]. Interpolate first with other coordinate real, then the second with the first target coordinate complex fixed; the first error is amplified only e^{O(J_s)}, the second has the same fixed-complex-coordinate bound. This yields the displayed estimate. It compares two admitted compact-Fourier actual fields; it is not a continuation of a noisy empirical polynomial treated as data.

Spatial Cauchy derivative identity then controls the actual ordinary spectral moments:
\[
 \left|\int_\Omega k^\alpha F(k)dk\right|
   =(2\pi)^2|\partial^\alpha \Delta Y(0)|
   ≤ C\delta e^{C' B/\log B} C_9^{K m}(K m)!,
   \quad |\alpha|≤K m. \tag{7}
\]
The equality is in magnitude, with the known powers of i removed; product factorial α!≤|α|!≤(K m)!. No frequency ordinates are observed. Absolute square calibration is fixed and folded into K_i.

Now let P_i be the actual degree-m total Taylor polynomial of D_i(k) at zero. Each D_i is Fourier transform of a compact signed measure TV≤2. On the real unit disk the Taylor exponential integral remainder has size ≤2 R^{m+1}/(m+1)! (no e^{R} growth needed for real phases), so
\[
 \sup_\Omega |F-F_m|≤C C_{10}^{m+1}/(m+1)! .
\]
Since |k_j|≤1 on Ω, the same tail bounds *all* moments ∫_Ω k^α(F−F_m), even for |α|≤K m, with the fixed area factor. This is the critical separate tail: it does not pay the data moment derivative factorial (K m)!. Substituting (7) into (2), and absorbing fixed C^m and K into constants, gives
\[
 A_m≤ e^{Cm}
 \left[\delta e^{C' B/\log B}(K m)!
             +\frac{C''^{m+1}}{(m+1)!}\right]. \tag{8}
\]
For m≥2 the first/second coefficient jets of P_i are exactly those of D_i, so (8) bounds the genuine pre-optical component mean/raw-second moment differences, not optical moments of an intensity with possible infinite second moment.

Choose m=floor[B/((K+1)log B)] for sufficiently large B. Elementary factorial bounds give log((K m)!)≤[K/(K+1)]B+O(B loglog B/log B), and log((m+1)!)≥B/(K+1)−O(B loglog B/log B). The coefficient factors exp(Cm) and data continuation factor exp(C'B/log B) are subexponential in B. Thus (8) gives exp[−B/(K+1)+O(B loglog B/log B)]. In particular each component raw first/second moment discrepancy is ≤C_β δ^β for any fixed β<1/(K+1). At δ=0 exact identification or comparison with arbitrary positive envelopes gives zero. No optimal choice of degrees or numerical exponent is inferred; fixed K may be conservative.

## 5. All selected covariances and actual iid fit, finite-count upper

For target τ≥0 normalized ∫τ q=1, known β_τ=∫τ h q∈[1/4,3/4], actual mean and raw second tensor are the same known convex mixture (1−β_τ)M_A+β_τ M_B. Hence the component pair difference bounds yield the uniform family raw mean/second tensor discrepancy directly; no cancellation from signed target weights or assumed common centroid. Center once after aggregation. Both actual target means are bounded by R, so covariance differences obey same δ^β order by the usual product outer-mean bound. For a target family with common fixed positive minimum covariance eigenvalue, normalized shear Lipschitz on that bounded reserve gives the same order.

For statistical conversion on the fixed actual fitting square D, use ordinary empirical Legendre forward projection. This is a fit of actual raw H/M, not the spectral polynomial test as a new acquired datum. On normalized pose-square probability, tensor orthonormal Legendre ψ_{ij} through degree m_s in each coordinate, actual coefficient estimates n^−1∑Z_iψ_{ij}(p_i) are unbiased. Bound |ψ_{ij}|≤C(m_s+1), since |P_j|≤1 on [−1,1]. Choose m_s=ceil[2 log n/loglog n]. The real compact-bandwidth Taylor polynomial of total degree m_s has factorial approximation error C^m_s/(m_s+1)! on D and is contained in the tensor projection. Orthogonal L² projection contraction and diagonal tensor kernel bound give uniform population projection bias at most C(m_s+1)^2 C^{m_s}/(m_s+1)!+Taylor tail, ≤n^−1 for large n. Union Hoeffding on the (m_s+1)^2 bounded actual coefficient scores with failure n^−2 gives max coefficient error ≤C(m_s+1)√(log n/n). Summing basis sup norms (≤C(m_s+1)^3) yields conservative empirical raw mean sup radius r_n≤C(m_s+1)^4√(log n/n)+n^−1=O(n^−1/2 polylog n). This proof keeps all n true incidents including zero on MISS, not retained counts. A sharper Bernstein bound is optional and not needed for the exponent.

Fix a countable dense family of actual admitted raw mean curves on D, each with an associated genuine admitted source pair, at the same known state and fractions. This exists by separability of continuous functions on the compact fitting square (raw curves are even equicontinuous by bandwidth). For the observed empirical polynomial choose first family member within r_n of the sup-distance infimum; this finite positive tolerance makes the selection measurable. Truth is an admissible competitor (or approached by the dense family). On the good event truth and selected actual admitted raw field differ by at most 3r_n, so (8) applies to these two actual models, not to unqualified analytic continuation of the noisy polynomial. Output its admissible target covariances for every normalized τ; bounded support and common tensor floor where shear requested give bounded diameters and failure RMSE ≤D/n, also uniformly over the target family. Thus for any fixed β<1/(K+1)
\[
 \mathcal R^*_{iid}(n;\tau)\le C_\beta[n^{-1/2}\operatorname{polylog}(n)]^\beta+D/n.
\]
Equivalently for every β'<1/(K+1), use β slightly larger than β' to absorb the polylog into C_{β'} and obtain C_{β'} n^{-β'/2} for large n, simultaneously over selected covariance family and allowed SPD-floor shear family. This gives a fixed positive algebraic exponent if the proof is accepted; no exact endpoint at 1/(2(K+1)) is asserted.

## 6. Scope, limitation and independent gates

The exact two-source signed row inverse (det1/12) makes (4) possible, but direct noisy signed germ reconstruction by itself only yielded a subpower full-class upper. The new step is controlled conversion of local conditioning into global **ordinary polynomial moment** duality using the actual known effective broadband row kernels. It uses their fixed guarded analytic boxes and their bounded compact global support, not global analyticity of their clipped annular response. The explicit inner/outer hierarchy prevents polynomial approximation spill/conditioning from silently losing the exponential coefficient bound. It does not assume the known effective transfers are finite spectral lines or separable with a common scalar OTF. No additional observations, latent component labels, deconvolved data or paid point record are introduced.

The known tied-component submodel has the independently separately derived actual lower at leading quarter exponent; its inherited general positive-OTF upper is only tied-profile. This new full-rank upper does not match that lower, prove a sharp geometric degree K, or establish the full-model minimax exponent. The broad independent-color subpower lower cannot transfer by source inclusion and is not used. Unknown fractions, general analytic spectral factor rank, arbitrary nonradial optics, known chromatic shifts or unknown calibrated states require separate proofs.

**Audit gates.** Check the dual-approved exact fixed mixture/signed matrix; L² node selection and exponential coefficient conditioning in §2; fixed outer-to-inner box parameter hierarchy, globally bounded true F_m outside boxes and polynomial coefficient dual in §3; separation of actual raw ordinary moment factorial from compact source Taylor tail in §4; and true iid measurable admitted fit with actual incidence accounting in §5. The accepted fixed-patch complex interpolation and local empirical raw forward results are the same as in the earlier single-band positive-OTF proof but applied only to the common raw compact bandwidth here; no single-band inverse projection is imported. No numerical/optical execution or public calibration claim.
