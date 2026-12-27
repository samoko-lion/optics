# Robust actual-count bridge: squared model discrepancy in likelihood and direct/fit risk alternatives

**Archival status:** independent mathematical and physical-scope PASS for the explicitly delimited actual observation and source model. No practical numerical effect, hardware or global minimax/optimal design claim.

**New analytic candidate for independent review.** This is a controlled model-approximation comparison for the known two-component color model, not an assertion of statistical identifiability under arbitrary misspecification. It separates (i) closeness of actual recorded H/M experiments with two-sided true probability floors; (ii) target error of the proxy; (iii) using a rank-two fitted estimator under misspecification; and (iv) the direct always-identified 1,s rows, which remain actual optical rows even off the exact rank-two source prior. No real optical calibration, device or numerical execution. In particular probability TV closeness alone cannot imply the squared KL transfer.

## 1. Actual and proxy normalized states, model and target error budgets

Fix the known hard-annulus fixture ρ=1/2, reciprocal cutoff s∈[1,3] with q(ds)=ds/2, unit throughput at the declared normalized admitted plane, zero chromatic displacement, registered fixed unit square Q. Use the *same* known state, spectrum, registration, conditional independent fresh incident law and pose protocol in each comparison. The actual unknown conditional sky probabilities are μ_s (arbitrary compact); a proxy in the known-fraction rank-two class is
\[
 \widetilde\mu_s=(1-h(s))\widetilde\mu_A+h(s)\widetilde\mu_B,
 \qquad h(s)=s/4.
\]
The supplied h is an emission fraction, not an observed spectral tag. Assume both actual and chosen proxy share the fixed common spatial support in a radius R ball and normalized conditional unit masses. They are allowed to be different; the proxy is one admitted model close to the actual one, not measured additional data. For the likelihood comparison assume the two models satisfy a uniform common positive genuine conditional HIT and MISS probability floor ζ on the whole allowed compact pose region. A sufficient source/optical admission is the common fixed nonzero fraction of one compact positive baseline p_* in all these conditional source laws, with the same normalized known positive analytic intensity kernel; compact pose and color ranges and true probability normalization give the baseline HIT and real outside-square complement floors. Do not infer floors from mere TV error. Actual and proxy selected tensor reserves, when shear is estimated, are common fixed positive as stipulated; physical common shear additionally requires the selected intrinsic-isotropy pullback premise, not arbitrary source morphology.

Use TV for probability measures equal to half of total variation norm. Let e(s)=TV(μ_s,\widetilde μ_s), and define separate actual model error budgets
\[
 \epsilon=\int e(s)q(ds),\qquad
 \xi_\tau=\int \tau(s)e(s)q(ds),\qquad
 \tau\ge0,\quad\int\tau q=1 .
\]
The selected target τ is a fixed known normalized row (or one member of a specified family of such rows), not estimated color data. For a supplied upper on sup_s e(s) both budgets are ≤that upper. For integrated ε and fixed bounded τ, ξ_τ≤||τ||∞ ε. For arbitrary nonnegative integrable normalized τ without a common bound, a small ε alone need not control ξ_τ: mass can concentrate its weighting on the colors where the proxy is wrong. We will state risk for explicitly controlled ξ_τ or stronger approximation. Likewise control per-pose raw mean error separately if one is given directly rather than through this source TV model.

Let Y(p) and \widetilde Y(p) be actual true square HIT fields. For each s,p the conditional square probability as a function of source position is between zero and one, so integrating the difference of probability sources gives
\[
 \sup_p|Y(p)-\widetilde Y(p)|≤\epsilon .
 \tag{1}
\]
This is an actual per-incident law debit; true MISS difference is its negative. It holds all real poses. For the normalized target mean m, raw second tensor T, and central covariance Σ, the same compact support gives
\[
 \|m_\tau-\widetilde m_\tau\|≤2R\xi_\tau,\qquad
 \|T_\tau-\widetilde T_\tau\|_F≤2R²\xi_\tau,\qquad
 \|\Sigma_\tau-\widetilde\Sigma_\tau\|_F≤6R²\xi_\tau .
 \tag{2}
\]
The first two use vector/tensor integrand norm bounds R^j and total variation norm 2e(s), the last uses the outer-mean difference ≤2R times mean error. On the common selected SPD reserve the normalized shear map is Lipschitz; its target debit is a fixed constant times ξ_τ. This is a sufficient deterministic allowance, not an assertion that a particular approximation necessarily biases the estimate or that every admissible source has a target ambiguity.

## 2. True H/M likelihood bridge with both floors

At a fixed pose the two actual Bernoulli laws are P=(Y,1−Y) and Q=(\widetilde Y,1−\widetilde Y), all entries at least ζ. The log x≤x−1 inequality gives
\[
 D_{KL}(P\|Q)≤\sum_{c=H,M}\frac{(P_c-Q_c)^2}{Q_c}
       ≤2\epsilon^2/\zeta .
\tag{3}
\]
This also holds in reverse by the common floor. One takes the two genuinely modeled probabilities, not a normalization after conditioning on observed hits.

Under any common causal policy on fixed compact allowed poses, the next action kernel given each common recorded history is equal in actual and proxy worlds, with their next fresh conditional true H/M laws evaluated at that action. The action laws need not agree marginally, and one should not assert independence given an entire realized adaptive pose sequence. By chain rule for n true incidences,
\[
 D_{KL}(\mathbb P_n\|\widetilde\mathbb P_n)
       ≤2n\epsilon^2/\zeta. \tag{4}
\]
A fixed shared independent seed or identical independently calibrated reference makes no additional discrepancy. Unmatched reference law or a new observed source label would be a different experiment. The chosen proxy is fixed for the two compared world laws, not selected adaptively after observing the actual data for use as if it were the comparison distribution.

Let H_2²(P,Q)=∫(√p−√q)²=2(1−A(P,Q)) be squared Hellinger in this convention, with affinity A. Jensen gives A≥exp(−KL(P||Q)/2), hence H_2²≤KL and Pinsker yields TV≤√(KL/2). Thus
\[
 H_2²(\mathbb P_n,\widetilde\mathbb P_n)≤
       \min\{2,2n\epsilon²/\zeta\},
 \qquad
 \operatorname{TV}(\mathbb P_n,\widetilde\mathbb P_n)
       ≤\min\{1,\sqrt{n/\zeta}\epsilon\}. \tag{5}
\]
This is a squared-in-local-error likelihood/Hellinger budget and O(√n ε) TV, replacing the elementary coupling O(nε) for these guarded binary laws. A sharp improvement from mere per-shot TV cannot be presumed without floors or another explicit likelihood regularity condition: for Bernoulli P_H=ε and Q_H=0, TV=ε but KL(P||Q) infinite and squared H_2 is of order ε as ε→0. The floor premise here excludes such degeneracies. The same caution applies to changing the actual observation alphabet or to models with unobserved shared frames.

A useful direct risk transfer in this guarded experiment is at **root mean square** scale, not the square root of a TV estimate. Suppose an estimator of the selected target, on the exact model proxy transcript law, has RMSE≤r_ex(n) and bounded output/true target such that its pointwise loss norm relative to \widetilde g_τ is at most D. This is achieved by bounded target projection or admitted fit. Then for any dominating measure on recorded transcripts, L² triangle applied to loss times sqrt density gives
\[
 \|\hat g-\widetilde g_\tau\|_{L²(\mathbb P_n)}
 ≤\|\hat g-\widetilde g_\tau\|_{L²(\widetilde\mathbb P_n)}
        +D\,H_2(\mathbb P_n,\widetilde\mathbb P_n).
\]
Combine (2),(5):
\[
 \boxed{\displaystyle
 \operatorname{RMSE}_{actual}(\hat g,g_\tau)
 \le r_{ex}(n)+D\min\{\sqrt2,\sqrt{2n/\zeta}\,\epsilon\}
                     +C_{SPD,R}\xi_\tau .}
 \tag{6}
\]
The analogous covariance statement uses 6R² for the last constant and bounded Frobenius outputs. This compares the same estimator on the same protocol; for example apply an exact-known-rank-two iid fit to these two iid laws. A common-model *uniform* upper r_ex transfers if every actual allowed source has a proxy obeying these same reserves and discrepancy budgets. Equation (6) does not imply useful consistency of that transfer when ε is fixed or decays more slowly than n^−1/2; it is not a necessary error or risk floor. Other deterministic comparisons can avoid this transcript accumulation.

## 3. Robust known-rank-two admitted fit by actual raw forward error, rather than accumulated KL

Keep exactly the fixed iid real pose fitting square of the accepted full known rank-two ordinary-moment polynomial localization theorem. On its compact source/known-fraction prior the accepted deterministic modulus gives, for some fixed positive β (specifically any β<1/(K+1) for the accepted finite degree budget),
\[
 \|\Sigma_{\tau,1}-\Sigma_{\tau,2}\|
    ≤C_\beta\{\sup_D|Y_1-Y_2|\}^\beta
\tag{7}
\]
for two genuinely admitted rank-two models with the same supplied h. Optional selected shear bound holds under their common SPD reserve. This is **not** a modulus for arbitrary actual off-span profiles.

For n true independent iid logged poses with actual bounded H/M marks Y, the accepted local raw Legendre forward estimator has uniform high-probability sup error r_n=O(n^−1/2 polylog n) on the same fitting square D with failure ≤n^−2. Its proof uses compact optical bandwidth of the actual Y and bounded true Bernoulli marks, not exact rank-two structure, and so still holds for the off-span actual compact conditional laws. Fit a genuinely admitted rank-two candidate to this empirical raw mean, within r_n of its infimum sup discrepancy, using a countable dense admissible mean family with attached actual components to ensure measurability. The fixed supplied state/h are unchanged. The allowed proxy from §1 is a competitor and its field differs from actual Y by ≤ε. On the good event, fit F_hat and that chosen proxy—not the unknown off-span actual profile—differ in their true raw means by
\[
 \sup_D|Y_{fit}-\widetilde Y|
 ≤(\epsilon+2r_n)+(\epsilon+r_n)=2\epsilon+3r_n .
\]
Here first term bounds fit distance to empirical mean by proxy competitor plus r_n excess; second term is empirical-to-proxy distance. Apply (7) to these two actual admitted exact-model fields, with no continuation of noisy empirical polynomial treated as data or direct invocation of the modulus between an off-span source and rank-two fit. Then apply (2) to transfer the proxy target to the true target. Bounded outputs on failure contribute at most D/n; obtain for normalized covariance
\[
 \boxed{\displaystyle
 \operatorname{RMSE}_{actual}(\widehat\Sigma_\tau,\Sigma_\tau)
 ≤C_\beta(2\epsilon+3r_n)^\beta+6R²\xi_\tau+D/n .}
 \tag{8}
\]
The local δ range of (7) is respected when 2ε+3r_n small enough; otherwise use the trivial bounded risk or enlarge a fixed constant under bounded geometry. Optional selected shear uses analogous common-SPD Lipschitz constant, possibly projecting into that bounded reserve. The exact-known-fraction rate is recovered when ε=0. If ε→0, (8) implies consistency with ξ_τ→0, without requiring √n ε→0. For positive fixed approximation error it gives a sufficient weakened allowance ε^β (plus target debit), not an inevitable error plateau. This fit argument itself uses bounded true iid marks and actual raw error; floors are needed for the preceding KL/Hellinger transfer, not a new condition hidden in the deterministic near-fit triangle. The whole comparison here assumes the stronger common admitted floors from §1.

Unknown h or a proxy that is not a genuinely positive unit known-rank-two pair is outside (7)–(8). A close Fourier/mean law is not evidence that its target tensor is close; the explicit source/target budget ξ_τ is indispensable. Conversely a source-TV proxy does not entitle fitting the full rank-two forward map with independently estimated uncharged optical calibration or additional source labels.

## 4. Direct actual 1,s rows with affine-proxy target debit (no rank-two forward fit)

The accepted direct untagged H/M moment score proof estimates the true aggregate first and raw second rows R_0,R_1 weighted by 1,s from the two actual central signed analytic germs. Its identity and known cubic unit-mass correction G_3(0)=10 hold for every normalized compact conditional source profile at each s, without assuming rank two. The actual iid Legendre/window/central-adjoint scores therefore have valid joint row error
\[
 E_J≤C e^{-cJ}+C\exp[J\log(J+1)+C'J]/\sqrt n
\]
also under the off-span actual source model, with coefficient normalization from true H/M. There is no need to estimate the unknown fractions to recover these two rows; fixed known optical state and target weights suffice.

For known normalized τ the exact affine proxy to its target weighting is
\[
 \beta_\tau=\int q\tau h\in[1/4,3/4],\quad
 \pi_\tau(s)=(13-24\beta_\tau)+(-6+12\beta_\tau)s
           =1+b_\tau(s-2),\quad b_\tau=12\beta_\tau-6\in[-3,3].
\]
This is a deterministic decoder row, not a routing probability. Indeed \int q\pi_τ=1=∫qτ and \int q s\pi_τ=4β_τ=\int q sτ for q uniform [1,3]. Thus its difference from τ annihilates every affine conditional raw moment function of s. For the exact proxy model in §1 all conditional first and raw second moment functions are affine in s, hence
\[
 M_\tau^{act}-M_{\pi_\tau}^{act}
   =\int q(ds)(\tau-\pi_\tau)(M_s^{act}-\widetilde M_s).
\]
Define the more targeted residual budget
\[
 \xi_{\tau,\pi}=\int |\tau(s)-\pi_\tau(s)| e(s)q(ds).
\]
It controls the exact deterministic moment-row difference by 2R^j ξ_{τ,π} in vector/Frobenius norm for order j=1,2. The score estimates *actual* M_{π}^{act} directly as (13−24β)\widehat R_0+(−6+12β)\widehat R_1; this coefficient row has absolute sum ≤10. Unlike (8) there is no potentially misfit complete rank-two forward law and no use of its algebraic modulus for this actual off-span target.

Project each estimated mean and raw second tensor onto support-bounded balls containing the *actual* target moments (even if the proxy row π changes sign); this is nonexpansive relative to the true actual target. Center once, using radius-R mean bound, and optionally project to the actual common positive SPD reserve for shear. Combining stochastic score error plus the deterministic target moment difference gives
\[
 \boxed{\displaystyle
 \operatorname{RMSE}_{actual}(\widehat\Sigma_\tau,\Sigma_\tau)
 ≤C_R E_J+6R²\xi_{\tau,\pi}, }
 \tag{9}
\]
with target-reserve constant analogue for g. These are actual untagged row scores reusing the same n true incidences, not independently estimated component image moments. Choose J= floor(ζ_0 log n/loglog n), 0<ζ_0<1/2, for sufficient subpower decay of E_J. Neither statistical term has accumulated per-incidence misspecification error, because the optical row identities are true for the actual source. The only off-span target cost here is the explicit last term.

Useful deterministic bounds: |π(s)|≤4 on [1,3], so for fixed bounded τ, ξ_{τ,π}≤(||τ||∞+4)ε, while for arbitrary normalized τ an integrated ε alone still cannot give a uniform ξ_{τ,π}. With sup_s e(s)≤ε_* use ∫q|τ−π|≤1+∫q|π|≤8/3. To verify the last sharper bound, s−2 is uniform on [−1,1]; for |b|≤1 the affine row is nonnegative of mean one, and for 1<|b|≤3 its mean absolute value is (b²+1)/(2|b|)≤5/3. Hence ξ_{τ,π}≤(8/3)ε_* uniformly over every normalized nonnegative target. Equation (9) then gives ≤C_R E_J+16R² ε_* for selected covariance, with a corresponding uniform shear debit only on the stipulated floor family. This linear target allowance is not a proof of sharpness/necessary risk. It is a deterministic residual in actual conditional raw moment span rather than a transcript-TV approximation.

The affine projection equality itself does not require the intercept/slope of a genuinely affine conditional raw-moment function to be known: if the *actual* raw conditional first and second moment functions lie exactly in span(1,s), direct score recovery of selected τ moments via π is exact even without naming its two spatial components. This is a restricted target-span statement, not an unknown-h component reconstruction or claim that the stronger fixed-known-fraction rank-two algebraic fit (7) applies to arbitrary unknown affine emission fractions. The present robustness comparison uses an admitted known-h proxy, or a separate valid bound on the actual affine raw-moment residual.

## 5. Distinct statistical and calibration consequences

At the same actual finite iid count n, (8) and (9) are two sufficient estimator bounds if their assumptions hold; the user/study can preselect either from a known certified discrepancy budget. The exact-model algebraic fit can have a faster nominal statistical term but ε^β approximation allowance; the direct always-row scores have a slower subpower term with linear targeted moment allowance. Equation (6) is a separate experiment-change bound under true floors, useful locally in ε√n but not needed for (8) or (9). None is a lower on unavoidable error, proof that one finite estimator uniformly dominates the other, or a calibration tolerance without independent evidence of actual ξ/ε. No assertion is made for arbitrary optical-state error, gain, wavelength-dependent shifts, selection, hidden selectors, or uncharged extra observations. Known normalized admitted count is not upstream throughput equality.

**Dependencies and review gates.** Exact fixed two-component moment inverse, actual direct iid 1,s score theorem, and full known-fraction actual algebraic modulus: optics_hard_annulus_known_two_component_color_gradient_affine_spectral_fractions_exact_component_and_all_target_moments_candidate_20261223.md, optics_hard_annulus_known_two_component_fixed_fraction_actual_iid_direct_moment_score_upper_20261223.md, optics_hard_annulus_known_rank_two_polynomial_box_localized_ordinary_moment_algebraic_upper_candidate_20261223.md (reported accepted mathematical/physical proofs as used; new robust transfer conditional on their fixed guards). Independent review items: shared true probability floors and per-incident square law bound, adaptive chain KL/Hellinger and L² transfer, explicit target weighted TV distinctions, rank-two proxy/fit comparison rather than off-span use of its inverse modulus, actual 1,s direct row/π residual identity and uniform target debit after clipping. No computation.
