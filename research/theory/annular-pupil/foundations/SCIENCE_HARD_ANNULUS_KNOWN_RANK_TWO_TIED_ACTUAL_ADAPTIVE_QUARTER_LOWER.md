# Known rank-two color model: actual adaptive lower from a tied-profile effective broadband submodel

**Archival status:** mathematical and physical scope independent PASS within the stated fixed model; no arbitrary rank, finite-dose upper extension, or instrument performance claim.

**New scoped transfer with explicit assumptions and proof, pending independent review.** The earlier known positive-OTF near-quarter theorem is independently audited. Its applicability is not automatic from calling the present experiment broadband or rank two. We identify the actual normalized effective optical transfer of the tied source submodel, verify the hypotheses and realize its hard pairs within the fixed calibrated mixture model. This gives a weaker algebraic-exponent lower for the unrestricted two-component class, not a match to its present subpower upper. No optical evaluation, data or numerical execution.

## 1. Actual tied source submodel and supplied effective OTF

Take the accepted known two-component fixture: ρ=1/2 hard annulus, s uniform q(ds)=ds/2 on [1,3], normalized unit admitted throughput, zero chromatic displacement, fixed registered unit square Q, actual untagged true-incident HIT/MISS only. The calibrated *emission* fractions h=s/4 define
\[
 \mu_s=(1-h(s))\mu_A+h(s)\mu_B.
\]
Both unknown nonnegative unit compact components have a common support reserve, may coincide and need not be individually radial. Fix a normalized nonnegative target τ with a positive selected covariance reserve, and its central covariance or normalized reduced tensor shear functional. Physical common shear requires the usual selected intrinsic aggregate isotropy and inverse-stretch support slack. To realize the lower, assume the same broad two-component prior contains the tied subfamily μ_A=μ_B=ν where ν may be a fixed smooth radial baseline with strict support/tensor slack plus the compact centered trace-free spin perturbations constructed below. If both components were required distinct or constrained to intrinsic per-component radiality, that inclusion would need a separate proof; it is explicitly allowed in this fixed fixture.

When the two source components are tied, μ_s=ν identically and every normalized selected weight τ has the *same* source moments and covariance. The known effective admitted incoherent intensity law is
\[
 \bar P(z)=\int_1^3 P_{\rho,s}(z)q(ds),\qquad
 \bar H(k)=\int_1^3 H_\rho(s|k|)q(ds).
\tag{1}
\]
This is the actual mixture of normalized physical intensity kernels of a true photon, with no observed wavelength and with the one common tied spatial probability ν. No averaged complex amplitude pupil is asserted, and no detector or second reference observation is introduced. For an actual square at p the conditional HIT probability equals the convolution of 1_Q, \bar P and ν evaluated at p (the centered square is symmetric), true MISS its complement. All future outcomes in this known model are fresh conditional true incidence H/M at the executed pose given history. This is exactly a stationary fixed known intensity operator on the tied submodel, not an unobserved frame-shared optical mixture.

Check the general known positive-OTF hypotheses carefully:
* Each normalized hard-annulus OTF is the normalized autocorrelation of the real nonnegative annulus indicator A_ρ, hence real even nonnegative at every real frequency, ≤1, support |s k|≤1 after scaling, and H_ρ(0)=1. It is continuous by translation continuity of the pupil in L². Thus (1) is real even nonnegative, ≤1, supported on the compact outer disk |k|≤1 and has \bar H(0)=1. There is a fixed positive lower bound on a central frequency square by continuity (one may choose the radius so all s|k|≤3|k| lie in the uniformly positive central neighborhood of the fixed pupil). This is an effective *broadband* known OTF, not the monochromatic clear Airy expression at one cutoff.
* \bar P is a probability intensity (integrating fixed normalized nonnegative intensities with q), with the Fourier transform in (1) by Fubini. Compact bounded Fourier support makes this actual effective intensity a bounded real-analytic function (take its continuous inverse Fourier representative). For any unit compact ν, \bar P*ν is likewise normalized nonnegative real analytic and not identically zero. Thus every actual translated-square interior and its open complement have strictly positive mass. At the fixed baseline ν=p_* the capture probability is continuous and has positive HIT and genuine MISS minima on the fixed compact allowed pose closure. This rules out a hidden conditional captured denominator in the lower KL and requires no optical spatial second moments.
* The centered unit square W(k)=sinc(k_1/2)sinc(k_2/2) has strictly positive floor on |k|≤1 (each argument within [−1/2,1/2]). Thus for this supplied aperture no fixed sign correction polynomial is required. The proof weight below will involve the **actual effective** \bar H and this known W, not an unknown optical fit or another wavelength.

These properties satisfy the earlier independently reviewed known fixed positive OTF theorem optics_single_band_nonideal_positive_pupil_matched_quarter_exponent_20261223.md and its optics_single_band_nonideal_positive_pupil_matched_quarter_exponent_independent_audit_20261223.md. That theorem admits general normalized stationary positive real-even compact OTF and fixed central floor; a single pure pupil amplitude is a sufficient example, not a necessary condition. We now explicitly reconstruct its four-jet actual source lower for (1) so the shared assumption is transparent.

## 2. Fixed strict compact baseline and high-degree physical perturbation reserve

Let p_* be the admitted fixed smooth centered radial unit baseline, with positive covariance μ_0 I, strictly positive density on a smaller ball of radius r>0 inside the common spatial support. Choose r small enough so that 1·r≤π/3 and so sufficiently small perturbations preserve the stated selected reserve and inverse-pullback support if physical shear is required. Fix an even nonnegative smooth unit bump χ_0 supported inside the ball of radius r/2. For every integer M≥6 let χ_M be the convolution of χ_0 with M normalized even square probabilities of halfwidth r/(4M) each. Their total spatial support radius including χ_0 is <r, they are centered and nonnegative of unit mass, and χ_M is smooth. Thus its transform obeys 1/2≤\widehat χ_M(k)≤1 on the real support |k|≤1 by evenness and the uniform cosine bound. Define the real centrally even nonnegative spectral weight
\[
 W_M(k)=\bar H(k) W(k)\widehat\chi_M(k).
\]
Its support is the fixed disk, upper bound one, and there is a fixed positive lower bound on a small central square independent of M. This follows from the exact effective transfer and the aperture floor, not from a spectral analyticity assumption.

Put d=M−4, and use the real centrally even polynomials of total degree ≤d in the weighted norm \|P\|_{W_M}²=∫ P² W_M dk. Fixed local positive square floor gives for any polynomial of total degree m≤M a monomial coefficient norm bound C^{M+1}\|P\|_{W_M}: expand in normalized tensor Legendre on that square, estimate the coefficient norms by recurrence (exponential in degree), and sum the polynomial number of coefficients. Translation and rescaling cost another fixed exponential only. In particular this norm is genuinely nondegenerate on the polynomial spaces.

Let J(P)=(P(0),∂_{11}P(0),∂_{12}P(0),∂_{22}P(0)). For v∈R^4 define R_v as its weighted polynomial Riesz representative, \langle P,R_v\rangle=v·J(P). Degree d≥2 suffices. The test polynomial v_0+v_1 k_1²/2+v_2 k_1 k_2+v_3 k_2²/2 belongs to the space and has jet v, weighted norm ≤C|v|, so \|R_v\|_{W_M}≥c|v|. Let Q_4(k)=|k|^4. Choose a fixed rectangle strictly inside the positive central reserve at positive distance from 0. There Q_4 W_M has uniform positive floor. The same local polynomial coefficient estimate and bounded containing support imply
\[
 \|P\|_{W_M}\le C_1^M \|P\|_{Q_4 W_M}.
\]
No off-reserve lower bound and no exchange/reflection symmetry of the pupil beyond central evenness is needed. Consequently the four-coordinate Gram G_{ij}=\langle Q_4 R_i,R_j\rangle_{W_M} has v^\top Gv≥c C_1^(−2M)|v|², and is invertible.

Prescribe target low jets b_0=(0,−1/2,0,1/2), put v=−G^−1 b_0, and take
\[
 L_M=(I-\Pi_d)(Q_4 R_v),
\]
where Π_d is weighted projection onto the fixed even degree-d polynomial space. Multiplication by Q_4 kills all four jets at zero. Riesz duality gives J(L_M)=−Gv=b_0. The polynomial L_M is real centrally even of total degree≤M and orthogonal to all polynomials of total degree≤M−4: the even ones by projection, odd ones by central evenness of the weight and L_M. Finally
\[
 \|L_M\|_{W_M}\le\|Q_4 R_v\|_{W_M}
     ≤ (v^\top Gv)^{1/2}=(b_0^\top G^{-1}b_0)^{1/2}≤C_2^M .
\]
Here Q_4≤1 on this particular fixed support. This is a controlled exponential coefficient/norm cost; an exact endpoint or sharper conditioning is not claimed.

Realize a genuine compact signed perturbation f_M by its Fourier transform
\[
 \widehat f_M(k)=L_M(k)\widehat\chi_M(k).
\]
It is the corresponding finite constant-coefficient derivatives of χ_M (forward sign negative, derivative multiplier i k_i). Because all monomials in L_M have even total degree, the required coefficients i^(−|α|) are real, so f_M is real and centrally even, supported inside the same positive baseline reserve. Each of up to M derivative factors of a monomial can be applied to a distinct small-square convolution factor: its single coordinate derivative as signed measure has total variation at most 4M/r. Allocate a monomial's derivatives to distinct factors and keep the initial fixed smooth bump to obtain \|\partial^α χ_M\|_∞≤\|χ_0\|_∞(4M/r)^|α|. The earlier exponential coefficient bound for L_M therefore yields \|f_M\|_∞≤C(C_3 M)^M. It is smooth (the initial smooth bump is convolved with compact finite signed derivative measures). No arbitrary-order amplitude bound on a fixed unscaled derivative is assumed. Its mass and centroid vanish, and because L_M(0)=0, its first derivatives vanish, and \widehat χ_M(0)=1, its actual signed spatial second tensor is exactly diag(1/2,−1/2) with zero off-diagonal (second moment equals minus the second Fourier derivative in this convention).

## 3. Actual positivity, target gap and full bounded-pose raw closeness

Choose t_M=exp[−M log M−C_4 M] with C_4 fixed sufficiently large for the derivative cost and response estimates below. For all sufficiently large M the two source probabilities ν_±=p_*±t_M f_M are positive and dominate p_*/2 by the fixed baseline positive-density support and the preceding derivative bound. Their masses remain one, centroids unchanged, true covariance tensors μ_0 I±(t_M/2)diag(1,−1). Trace unchanged; strict support and tensor floor hold by amplitude choice. True normalized shear gap ≥c t_M, and the stipulated selected intrinsic isotropic pullbacks are admitted with strict support slack. These are the two tied worlds with both μ_A and μ_B set to ν_+ or both set to ν_−, with fixed known h(s)=s/4, same calibrated q/ρ. All target normalized covariances coincide per world with this tied source covariance; the construction is valid in the full rank-two class because equality of components is allowed. Any target of interest, not only the cubic/log rows, has this same pair gap.

For the actual square HIT response difference, its Fourier transform in the real pose coordinate is exactly
\[
 2t_M W_M(k)L_M(k)
\]
with W_M as the true effective operator times normalized square and source perturbation factor. Inverse Fourier and bounded pose closure permit cancellation of the exponential Taylor polynomial through total degree M−4 by L_M's weighted orthogonality. The real exponential remainder is at most C_P^(M−3)/(M−3)! uniformly on the compact frequency disk and all allowed real poses. Weighted L¹ of L_M≤(∫ W_M)^(1/2)\|L_M\|_{W_M}≤C_5^M. Thus before factor t_M the actual square response of f_M is bounded by exp[−M log M+C_6 M] (constant factorial index shift absorbed). Taking C_4 large enough gives
\[
 \sup_p |Y_+(p)-Y_-(p)|≤C\exp[-2M\log M].
\tag{2}
\]
True MISS difference is its negative. This is not a Fourier sampling lower or a shape-profile regularity assertion: the compact inverse integral proves a bound at every real allowed actual pose. The tied effective OTF appears in the weight throughout; no monochromatic Airy special-function formula was used.

The baseline squared-square capture and outside-square probabilities have uniform positive floor by §1. The positive perturbed probabilities each preserve half those baseline masses (conditional source mass is one). Thus actual per-pose Bernoulli KL ≤C exp(−4M log M) using log x≤x−1 and (2). Under each common bounded causal pose policy, the conditional control law given the same history is equal for these worlds. The actual true n-incident transcript chain KL is at most C n exp(−4M log M), including true MISS and logged real poses. No separately charged color label is present; an identical independent point record would contribute no pair information. This is exactly the adaptive count floor required by the general theorem.

Let M_n be the least sufficiently large integer with 4M log M≥log(C'n), choosing fixed C' large for bounded small KL. Integer rounding gives M log M=(log n)/4+O(loglog n), M=O(log n/loglog n), because consecutive values differ by O(log M). Pinsker and the equal-prior two-point decision bound then show any estimator's worst pair RMSE is at least a fixed fraction of its true target gap, hence
\[
 \boxed{\displaystyle
 \mathcal R^*_{\rm rank2,causal}(n;\tau)
 \ge c n^{-1/4}\exp[-C\log n/\log\log n].}
 \tag{3}
\]
It applies to minimax over the full known two-component prior with this tied subfamily and every normalized selected τ; for a joint target family risk sup over τ the same lower holds using any one target. It is a *weaker* lower than a subpower exp[-C log n/loglog n] lower. The equality-source broad independent-color spectral perturbations cannot be substituted in this rank-two tied proof.

## 4. Tied-only upper transfer versus full known rank-two upper

For the class in which μ_A=μ_B is stipulated, the independently audited general known positive stationary OTF upper also applies to precisely (1): actual mean Fourier transform equals \bar H A with A=W hat ν (compact source convolved with the known normalized square); \bar H real nonnegative compact with fixed central reserve, and actual iid raw Bernoulli pose design has compact bandwidth. The positive weighted polynomial projection proof uses \bar H as the weight (not a monochromatic H readout), ordinary raw spectral moments from bounded patch complex interpolation with coefficient error ≤C δ exp(C'D/log D) C_0^m m! where D=log(1/δ), and separate compact-source-square Taylor tail C^m/m!. Local polynomial coefficient inequality from central positive reserve is exponential in m. Balance largest integer log(m!)≤D/2 to obtain pairwise source-moment error C δ^{1/2} exp(C'D/log D). Recover true compact pre-optical moments by calibrated square jets at DC; center and apply selected tensor floor. The accepted fixed actual iid Legendre-fit input δ=O(n^−1/2 polylog n) yields tied-only iid RMSE at most C n^−1/4 exp(C log n/loglog n)+D/n. All these assumptions have been checked for the effective mixture, not merely postulated from its name.

Thus the known tied-profile submodel has matching leading quarter exponent under the same broad tied prior (unequal subpower constants, not exact endpoint). For the full unknown two-component model, the direct moment-score estimator separately proposed/held in optics_hard_annulus_known_two_component_fixed_fraction_actual_iid_direct_moment_score_upper_20261223.md gives a subpower upper; (3) is an adaptive lower inherited by class inclusion. The inequality appropriate to the full model is then
\[
 c n^{-1/4}e^{-C\log n/\log\log n}
 \le \mathcal R^*_{\rm rank2,causal}(n)
 \le \mathcal R^*_{\rm rank2,iid}(n)
 \le C'e^{-c'\log n/\log\log n}
\]
if the separate full-class upper is accepted. There is no leading-exponent match or subpower lower established for model (1) with distinct unknown components; the tied-only upper is *not* a valid way to upper bound the larger class. Ordinary positivity projection acts on one common component characteristic and does not directly solve two effective overlapping transfer columns. The earlier broad continuum subpower lower source families vary independently with spectrum and are not contained automatically in this two-fixed-emission-fraction prior. Sharpening either end for the full rank-two class requires new work, with no automatic consequence from its exact determinant 1/12 or exact full component identifiability.

**Audit target.** Effective known normalized incoherent OTF (1), fixed square sign/central-floor, tied compact positive spin family, explicit four-jet norm bounds and actual H/M adaptation, target/class inclusion, and separate tied-only/full-rank risk statements. General known nonideal positive transfer theorem and its independent audit as above; exact rank-two fixed affine fractions theorem and mathematical/physical audits as in the parent donor. No unknown spectrum/fractions, independent phase calibration, detector, label or throughput claim; no numerical execution.
