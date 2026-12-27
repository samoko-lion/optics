# Known two-component color gradient: actual untagged direct moment scores for all normalized selected covariances

**Archival status:** independent mathematical and physical-scope PASS for stated observation law and source prior only. No empirical or universal recovery claim.

**New finite-count analytic candidate for independent review.** The fixed two-component exact identifiability model has dual independent PASS. This note supplies explicit actual iid linear moment scores and their statistical error/conditioning, not a noisy full-image recovery theorem. It invokes the earlier independently reviewed direct Legendre/adjoint moment construction only in its fixed central protected patch; new work extracts both calibrated aggregate rows and then applies the exact two-component moment inverse. No optical computation, photon simulation, calibrated unknown-fraction fit, external validation or minimax optimality assertion.

## 1. Fixed known mixture, actual true incidence and estimands

Keep precisely the independently accepted model:
\[
 \rho=1/2,\quad s\in[1,3],\quad q(ds)=ds/2,\quad
 \mu_s=(1-h(s))\mu_A+h(s)\mu_B,\quad h(s)=s/4.
\]
The pupil is the known normalized hard annulus; unit efficiency at its declared admitted plane, zero chromatic displacement, one fixed registered unit square. Fractions are independently calibrated **conditional emission fractions**, not routing probabilities or observed component/spectral labels. Both unknown nonnegative component probabilities μ_A,μ_B have unit mass and one common fixed radius-R spatial support. They may coincide, have differing centroids or be anisotropic, and are otherwise arbitrary. There is no unknown fraction/spectral map, prior of arbitrary independent per-color profiles, per-color radial assumption, inferred component rank or independently resolved color shape. The exact broad independent-color cubic and log aliases at this geometry do not contradict this restriction or give lower bounds on it.

For n independent fresh actual true incidents, use logged iid uniform real poses in the same fixed bounded nonempty 2D fitting square D=p_0+[-b,b]^2. Observe precisely untagged physical square HIT (Z_i=1) or actual MISS (Z_i=0), with conditional mean Y(p_i) of the fixed calibrated source/optics. All n true opportunities counted, no retained-only normalization, reference point charge, extra labels or measured Fourier ordinates. The calibration is supplied, not estimated.

For any target a≥0 integrable under q with independently known positive mass m_a=∫a dq, set τ=a/m_a. Define desired normalized selected mean and raw second tensor and central covariance by true pre-optical source moments. These are over a probability distribution, not optical Airy second moments. For signed real integrable a one can estimate the raw weighted first/second rows separately but no covariance interpretation is automatically positive. In the following uniform family consider **all nonnegative normalized τ** (equivalently a≥0 with known mass divided out). For the optional normalized tensor shear, restrict to targets having a fixed positive minimum-eigenvalue reserve, uniformly across the selected family. That functional represents physical common reduced shear only if the separately stipulated selected intrinsic aggregate isotropy and support/pullback reserve hold. The unknown component covariances themselves need not be positive definite if they are merely intermediate first and raw second moments.

**Claim.** There exist real finite explicit score weight vectors for the 1,s aggregate first/raw-second moment rows, using the *one* true-incidence H/M record, with fixed-order bias B_J≤C exp(−cJ) and RMSE E_J bounded by
\[
 E_J\le C e^{-cJ}
   +\frac{C\exp[J\log(J+1)+C'J]}{\sqrt n}.
 \tag{1}
\]
All constants fixed by the supplied optics, support and pose geometry, not by unknown profile or target. The actual target covariance estimates obtained from the same finite row scores have **uniform simultaneous** RMSE envelope
\[
 \left(E\sup_{\tau\ge0,\int\tau q=1}
             \|\hat\Sigma_\tau-\Sigma_\tau\|_F^2\right)^{1/2}
 \le C_R E_J .
 \tag{2}
\]
Under a uniform selected SPD floor, the corresponding normalized shear family obeys the same order with its floor-dependent constant. Choosing any fixed 0<ζ<1/2 and J=floor[ζ log n/loglog n] for large n gives a sufficient subpower rate exp(−c_ζ log n/loglog n). This is a constructive upper; no matching minimax lower or exclusion of a better true statistical rate is claimed for this restricted class.

## 2. Actual bounded-pose Legendre coefficient record

The true raw square mean in centered pose coordinates x=p−p_0 is f(x)=Y(p_0+x), known to be nonnegative, ≤1, normalizes to integral one in pitch-one-square units, compact optical bandwidth |k|≤1 and |hat f(k)|≤1. These are exactly the normalized no-tag specialization of the earlier direct moment-score proof. The real Fourier translation phase is known. Let λ be the uniform probability measure on [-b,b]^2, and set
\[
 \psi_{ij}(x)=\sqrt{(2i+1)(2j+1)}
                 P_i(x_1/b)P_j(x_2/b),\qquad i+j≤J.
\]
P_i is ordinary Legendre. These real basis functions are orthonormal for λ and span total-degree polynomials ≤J. Let c_α=∫fψ_α dλ with α=(i,j). The actual independent-incidence coefficient estimates are
\[
 \widehat c_\alpha=\frac1n\sum_{r=1}^n Z_r\psi_\alpha(p_r-p_0).
\]
They are unbiased, with real covariance matrix bounded by I/n in PSD order: for every coefficient vector w (or complex vector using squared magnitude),
\[
 E|w^*(\widehat c-c)|^2
 \le n^{-1}\int Y(p_0+x)|w^*\psi(x)|^2d\lambda(x)
 \le \|w\|_2^2/n .
\tag{3}
\]
This conditions only on the supplied poses through the genuine H/M mark. No fitted denominator, tag-mass division, component-specific score event, paid reference or independent moment measurements are included. All subsequent rows reuse this one coefficient vector and may be correlated.

## 3. Direct fixed guarded signed-germ adjoints

We restate the inherited deterministic component of optics_annular_matching_tag_explicit_actual_iid_direct_legendre_adjoint_moment_score_upper_20261223.md, which was independently reviewed for the normalized source row, replacing the tagged raw field by f above and leaving every guarded step in a fixed central neighborhood. Both unknown component probabilities have compact support and their known nonnegative convex spectral mixture is likewise compact, so its required optical Fourier bound, derivative and analytic-tube hypotheses hold with unit admitted mass.

First write Π_J f=∑c_αψ_α for population total-degree projection. On real ball |x|≤R_J with fixed R_J=J/(64e) (outer cutoff κ_+=1), real Fourier inversion/Taylor gives uniform error C(eR_J/(J+1))^(J+1) for the degree-J Taylor polynomial. On the actual fitting square its Taylor error ε_J≤C(e√2 b/(J+1))^(J+1). Orthogonality bounds the coefficient projection remainder vector by ε_J. The elementary Legendre recurrence gives |P_i(t)|≤(1+2|t|)^i, hence (∑_{i+j≤J}|ψ_{ij}(x)|²)^(1/2)≤C(J+1)^2(1+2R_J/b)^J on the real ball. Because Π_J preserves the Taylor polynomial, multiplication by ε_J then gives
\[
 \sup_{|x|≤R_J}|\Pi_J f-f|≤C e^{-cJ}.
\]
The limiting base in that product is 2e√2/(64e)=√2/32<1. This is a population approximation proof, not more observed poses.

Take the known compact tensor flat-top window w_{M,R_J}(x) of the reviewed direct-score proof: each 1D factor is the indicator of [−A,A] convolved with M normalized boxes of halfwidth b_w/M, A>b_w>0 fixed with √2(A+b_w)<1, then scale spatial coordinates by R_J. It is one near zero and supported in the above real ball, and its Fourier transform is known from the product 2A sinc(Ak) sinc(b_w k/M)^M with scaling. The signed Fourier kernel has unit mass, vanishing lower moments through m−1 when M=m+3, and absolute mth moment ≤C M²(C'M/R_J)^m. Local analytic Taylor remainder together with global real Fourier bound controls the window-frequency error: for guarded k, Taylor remainder after order m−1 ≤C(C''|q|/r_*)^m for all real displacements q, by splitting the local tube and its complement. Choose m= floor[c_w r_* R_J] with fixed sufficiently small c_w. Thus the true windowed Fourier field agrees with the guarded normalized true Fourier value to C e^(−cJ), as in the reviewed proof. The population polynomial window approximation contributes at most C R_J² e^(−cJ), absorbed in the exponential.

The guarded real frequencies used here are fixed signed intervals ±[a,2a] on each of three rays v=e_1,e_2,(e_1+e_2)/√2, with a fixed sufficiently small that 9a<1/12 (the smallest first positive optical edge is at least 1/12) and square multiplier nonzero. The radial root is analytic locally away from zero there, all clear branches active, mixed overlap saturated, entire compact source/known shift factors uniformly bounded on local complex tubes. Thus there is a fixed directional analytic radius r_*>0 throughout these intervals; this does not require the actual field to be analytic at moving clear/cross edges. No hidden collar propagation, no band peeling, no inverse full images and no source spectral regularity is needed.

The known polynomial basis Fourier-window vectors are
\[
 V_{\alpha,J}(k)=\int w_{M,R_J}(x)\psi_\alpha(x)e^{-ik\cdot x}dx .
\]
If ψ_α=∑_β d_{αβ} x^β, then equivalently V_{α,J}=∑ d_{αβ}i^{|β|}∂_k^β \widehat w(k), fixed known functions, no optical integrals needed to specify the weights. Their vector norm is ≤C R_J²(J+1)^2(1+2R_J/b)^J. The linear combination ∑ c_α V_{α,J} has uniform population error C e^(−cJ) at the guarded nodes. Remove the known phase exp(−ik·p_0) and divide the aperture multiplier W(k) only at these nodes, with fixed positive absolute floor. Thus the known vector A^{node}_{α,J}(k)=e^(−ik·p_0)V_{α,J}(k)/W(k) evaluates the *normalized* pre-aperture true field to C e^(−cJ) population error. This is a comparison to an actual true raw field, not an observed Fourier sample.

Take j_J=floor[θJ] with fixed small θ>0, sufficiently large J so j_J≥3. Choose j_J+1 equally spaced real nodes t_{σ,l} on both sign intervals, σ=+,−. Let L_{σ,l}(t) be their ordinary Lagrange basis. Form the two signed polynomial germ estimators on each ray
\[
 \widehat F^\sigma_v(t)=
 \sum_{l=0}^{j_J} L_{\sigma,l}(t)
        \sum_\alpha A^{node}_{\alpha,J}(t_{\sigma,l}v)\widehat c_\alpha .
\]
Population error on the fixed central disk |t|≤a/2 is ≤C{exp(−cJ)(5e)^{j_J}+(5/13)^{j_J+1}}≤C e^(−c'J), taking θ small. This is the reviewed complex segment interpolation with fixed outer radius 7a about interval midpoint ±3a/2, output radius2a, wholly inside the uniform central analytic domain. Coefficient error at real nodes and Cauchy integral remainder are exactly the two displayed terms. A fixed Cauchy radius inside this disk bounds deterministic biases in derivative orders 1,2,3 by C e^(−c'J). The required interpolation basis derivative absolute sums satisfy ∑_l|L_{σ,l}^{(k)}(0)|≤C_k(5e)^{j_J}, k≤3, by Cauchy on that fixed radius. This yields fixed linear scalar score weight norms at most C exp[J log(J+1)+C'J] for each of these derivatives, combining the node norm and fixed aperture/phase. The additional order three is a fixed Cauchy factor, not a new leading J exponent. No actual sign/complex source value is assumed observed.

## 4. Actual unweighted and s-row affine scores, exact constants

Use the normalized central clear primitive and mixed constant. With the common signed source factor Φ_s(t)=(1-h)Φ_A(t)+hΦ_B(t), the true normalized signed optical germs F^± satisfy
\[
 G_0=(F^++F^-)/2,\qquad J_o=(F^+-F^-)/2
     =c_1 tG_1(t)+c_3t^3G_3(t)+O(t^5),
\quad G_j(t)=\int s^j\Phi_s(t)q(ds),
\]
where actual c_1=−8/π and c_3=8/(3π) at the supplied annulus ρ=1/2. The source characteristic has mass one at each s, so G_3(0)=10 known. The normalized F here is unscaled pre-aperture; the prior direct-score donor used a scaled convention, and we have omitted and canceled its known 1−ρ² factor consistently at the nodes and in the average. The positive and negative signed optical germs use the *same* source factor at their common signed variable; their arithmetic combinations are not conjugating unknown components.

On each ray define \widehat G_0=(\widehat F^++\widehat F^-)/2 and \widehat J_o=(\widehat F^+-\widehat F^-)/2. For true mean rows (superscript (1)) and raw second rows (superscript (2)), the scalar directional score formulas are
\[
\begin{array}{ll}
 \widehat R_{0,v}^{(1)}=\operatorname{Re}[i\widehat G_0'(0)],&
 \widehat R_{0,v}^{(2)}=\operatorname{Re}[-\widehat G_0''(0)],\\
 \widehat R_{1,v}^{(1)}
   =\operatorname{Re}[i\widehat J_o''(0)/(2c_1)],&
 \widehat R_{1,v}^{(2)}
   =\operatorname{Re}[-\widehat J_o'''(0)/(3c_1)+2c_3G_3(0)/c_1] .
\end{array}
\tag{4}
\]
These follow by reading the first/second derivatives of G_1 from the half difference, since J_o''(0)=2c_1 G_1'(0), J_o'''(0)=3c_1 G_1''(0)+6c_3 G_3(0). The last known affine correction is essential and has no shot variance. For forward Fourier sign negative, the real physical first and raw second moments are i times the first derivative and minus the second, respectively. Re on these final scalars extracts the real physical moment, not an optical lip. All scores are real linear combinations of the same coefficient vector plus the single known second-row constant. The fixed denominators c_1,3c_1 and known G_3(0) introduce no additional ill-conditioned varying parameter.

Equivalently for each needed component of R_j^{(k)}, formula (4) is one affine estimator \hat R=constant+n^−1∑Z_r\sum_α ℓ_{J,α}ψ_α(p_r−p_0), with weights given explicitly by the Fourier-window vector and indicated Lagrange derivatives. Its population bias is ≤C e^(−cJ), coefficient vector norm ≤C exp[Jlog(J+1)+C'J]. Applying the actual PSD variance (3) gives (1) for every directional row. Axes and unit diagonal recover symmetric raw 2×2 tensor by polarization; axes recover mean vector. There are finitely many components, so their joint L² errors have same order up to fixed constants without any assumption of independence between rows. This is an unconditional RMSE bound for the raw moment scores, not a high-confidence field oracle.

## 5. Exact 2×2 conditioning and one direct formula for all selected targets

For either mean vector or raw second tensor write M_A,M_B for the two component raw moments. In this precisely calibrated model w_A=1−h,w_B=h,
\[
 \binom{R_0}{R_1}=
 \begin{pmatrix}1/2&1/2\\11/12&13/12\end{pmatrix}
 \binom{M_A}{M_B},\qquad
 M_A=13R_0-6R_1,\quad M_B=-11R_0+6R_1 .
\]
The determinant is known exactly 1/12; inverse rows have known Euclidean norms √205 and √157 and absolute row sums 19 and 17. Thus the component raw moment estimates from (4) have explicit component error envelopes 13||e_0||+6||e_1|| and 11||e_0||+6||e_1||. No fitting/inverting an estimated mixing matrix or color gradient is done. These negative inverse coefficients are decoder weights, not actual photon-routing probabilities.

For each normalized selected τ≥0 with ∫τ q=1, let β_τ=∫τ h q∈[1/4,3/4]. The true selected raw moment is (1−β)M_A+β M_B. Directly from the recovered aggregate rows,
\[
 M_\tau=(13-24\beta_\tau)R_0+(-6+12\beta_\tau)R_1 .
\tag{5}
\]
This formula includes the targets τ=s³/10 and any fixed positive normalized log-affine row, as well as arbitrary integrable nonnegative normalized τ. A single pair of row estimators supplies *the entire family*; no new labels/records per target. The joint score depends on τ only through its known scalar β. The two coefficients in (5) obey
\[
 |13-24\beta|+|-6+12\beta|≤10,
 \quad
 (13-24\beta)^2+(-6+12\beta)^2≤58
 \quad(1/4≤\beta≤3/4).
\]
Both maxima are checked at the interval endpoints by convexity. This is a sharper uniform decoder envelope than summing both component inverse norms; no assumed independent errors of R_0,R_1. In particular for either vector or tensor,
\[
 \sup_\tau \|\hat M_\tau-M_\tau\|
 ≤10\max(\|\hat R_0-R_0\|,\|\hat R_1-R_1\|).
\]
For signed real integrable a before normalization, its coefficients are \int a(1-h)dq and \int a h dq, and this same linear estimation works with absolute bound depending on ||a||_{L¹(q)}; no uniform normalized covariance or true positive tensor statement is made for signed rows.

## 6. Uniform covariance and optional selected shear risk

For each normalized positive target, project its estimated mean onto the radius-R Euclidean ball and its estimated symmetric raw second tensor onto the radius-R² Frobenius ball (the actual ones lie there by spatial support). These convex projections are nonexpansive relative to the true contained vector/tensor, uniformly in target. Since (5) depends continuously on β in a compact interval, the resulting family is measurable and sup errors can equivalently be taken over that interval. Center once: Σ_τ=R_τ−m_τ m_τ^top. Both component centers may differ; (5) must be applied to raw means and second moments before this nonlinear step. The clipped-mean identity \|xx^top−yy^top\|_F≤2R\|x−y\|₂ gives
\[
 \|\hat\Sigma_\tau-\Sigma_\tau\|_F
 ≤\|\hat R_\tau-R_\tau\|_F+2R\|\hat m_\tau-m_\tau\|₂ .
\]
Thus (5) and the finite row joint L² bounds prove (2) for all normalized nonnegative targets simultaneously. If a symmetric PSD reported covariance is desired, one more nonexpansive projection onto the closed bounded PSD cone intersection containing all true covariances preserves the bound. If shear is desired for a family with a **uniform selected** positive eigenvalue floor σ_*>0, project each central tensor into the known bounded SPD reserve set (eigenvalues at least σ_*, Frobenius bound from support) containing the corresponding true tensor, and use
\[
 g(\Sigma)=\frac{(\Sigma_{11}-\Sigma_{22},2\Sigma_{12})}
                   {\operatorname{tr}\Sigma+2\sqrt{\det \Sigma}} .
\]
It is uniformly Lipschitz on that compact positive reserve, yielding same family upper with its floor-dependent constant. No SPD condition is imposed on the broad unselected component intermediates, and no uniform shear bound is claimed across normalized targets whose covariance eigenvalue floor fails.

Finally for any fixed 0<ζ<1/2, choose J=floor[ζ log n/loglog n] for sufficiently large n. Then Jlog(J+1)=(ζ+o(1))log n, and the stochastic term in (1) vanishes at a fixed negative power of n while the deterministic bias order is C exp(−c log n/loglog n). The simultaneous covariance and selected shear RMSE bounds inherit that rate. The score weights are explicit known functions of fixed optics/pose geometry and chosen J, potentially very large; no claim of practical stable floating evaluation, optimized dose or sharper algebraic rate. All n impulses are charged exactly once.

## 7. Limits, no blind minimax transfer

This theorem confirms a concrete actual finite-statistical upper in the same fixed prior that excludes the old broad color aliases. It does not prove that the subpower order is optimal on the known mixture prior. The earlier always-row subpower lower used independently adjustable per-color perturbations; those families are not automatically in this shared two-spatial-factor class. Even the separable subfamily μ_A=μ_B has a *known effective broadband annular transfer*, not a single clear monochromatic transfer; a monochromatic lower cannot be cited without a separate proof that its source/operator/count assumptions cover the effective kernel. No new lower is claimed here. Similarly the exact full component characteristic-function identification of the dual-reviewed donor is not a finite-image recovery stability theorem. The finite moment result uses only known central signed jets and the exact constant moment matrix.

Calibration is fixed: if h(s), spectrum, shift, gain or normalized optics differ in actual data, a new quantified residual/conditioning treatment is needed. The theorem does not establish robustness to unknown mixture fractions, generic low-rank spectral factorization, physical galaxy surveys, additional hardware, side observations or equal read costs. Equal incident budget means at the declared normalized admitted plane, not upstream throughput. No optical or numerical execution.

**Dependencies and independent review.** Exact fixed model/math: optics_hard_annulus_known_two_component_color_gradient_affine_spectral_fractions_exact_component_and_all_target_moments_candidate_20261223.md and optics_hard_annulus_known_two_component_color_gradient_affine_spectral_fractions_exact_component_and_all_target_moments_independent_redteam_audit_20261223.md; physical optics_hard_annulus_known_two_component_affine_spectral_fractions_exact_component_moments_independent_physical_scope_audit_20261223.md (reported PASS). Inherited explicit fixed-guard direct moment score: optics_annular_matching_tag_explicit_actual_iid_direct_legendre_adjoint_moment_score_upper_20261223.md (previously independent math/physical PASS), specialized here to the untagged unit-mass row and order-three signed derivative. Independent review of new score formulas, exact affine correction, true H/M covariance, simultaneous target decoder bounds and bounded nonlinear centering is required before acceptance.
