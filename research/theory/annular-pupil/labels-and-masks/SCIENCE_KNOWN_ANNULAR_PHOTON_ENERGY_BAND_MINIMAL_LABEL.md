# Known calibrated broadband pupil: photon-number, energy and true band-selected covariance targets

**Archival status:** independent mathematical and physical-scope PASS within the fixed calibrated broad model. Physical energy interpretation requires known vacuum wavelength λvac proportional to s and true admitted photon-number q (not energy density); no existing filter, unknown throughput, or dose claim.

**Compact author-ready corollary for independent review.** Uses the accepted broad L1 ordinary row classifiers for the normalized hard annulus and the normalized quadrature-core two-clear pupil. Exactly one extra ideal same-kernel spectral HIT label recovers each of two specified targets that are ordinarily ambiguous, at the same one true incidence per mark. This is an exact covariance information theorem with a deterministic mask-calibration mismatch interpretation, not a real filter design, finite noisy estimator or standard-survey shear performance claim. No execution.

## 1. Physically distinguished target weights in a declared photon-number model

Let s∈[L,U] (0<L<U) be the reciprocal outer angular optical cutoff of a known fixed diffraction-scale model. Use q(s)>0 known normalized continuous **photon-number spectrum at the declared incident/admitted normalization plane**, before square capture. Conditional unknown source profiles f_s are unit probability laws on a common compact spatial support, independently variable with s and admitting the strict positive smooth baseline and bump reserve of the accepted broad prior. The normalized calibrated pupil is either

- the fixed clear hard annulus D_1−D_ρ, 0<ρ<1, or
- the fixed known quadrature-core amplitude D_1+iβD_ρ, β>0, 0<ρ<1, whose normalized intensity OTF is the actual sum of two clear-circle terms.

Keep unit declared normalized gain, known zero chromatic displacement, actual registered physical square and exact complete raw pose law on a nonempty open 2D patch. No unqualified absolute entrance throughput is assigned, especially for a phase/amplitude pupil.

The model's photon-number-weighted target is τ_P(s)=1. If the fixed calibrated optical scale makes reciprocal cutoff proportional to physical wavelength, λ_phys(s)=C s with known positive constant C (as in fixed-pupil diffraction scaling), one true photon of that wavelength carries energy hc/λ_phys ∝1/s. Therefore the normalized **energy-weighted shape** of the same declared true incident photon mixture is

Z_E=∫_L^U q(s)/s ds,    τ_E(s)=1/(s Z_E).

Here constants in energy units cancel in the normalized shape. This interpretation requires the known wavelength-to-cutoff map and a photon-number density q, not an energy spectral density or unknown spectral throughput. If dispersion or a different effective cutoff law changes the scale, 1/s is not automatically the physical photon-energy weight. Our exact statement concerns this calibrated mathematical target. It does not assert that a usual astronomical shear analysis uses energy rather than photon weighting, that either weighting is universally correct for a real survey, or that the two targets satisfy the same intrinsic-isotropy condition. A normalized selected physical shear interpretation requires the selected aggregate intrinsic-isotropy and support/tensor reserve for that target. When all conditional profiles happen to be identical the two normalized mixtures coincide, but per-color spatial separability is not the broad prior here.

A second physically distinct target is the incident image selected by membership in a **true fixed spectral band** B⊂[L,U] with known positive prewindow mass m_B=∫_B q(s)ds strictly less than one. For example B is a properly selected contiguous wavelength interval, with both band and complement of positive measure. Its target weight is

τ_B(s)=1_B(s)/m_B.

Its source profile is conditional on true wavelength-band membership at the declared photon plane, NOT on the observation being captured by a square or successfully detected in a noisy category. There is no denominator based on realized retained hits. We compare true selected normalized covariances: raw first/vector and second/tensor moment weighted by τ, then one centralization. For a band of full mass this reduces to τ_P; a zero-mass band has no such normalized target. Energy is meaningful even for full spectral band; the target is a different weighting of the same incidence, not an extra energy detector observable.

## 2. Exact ordinary information and real physical nonidentifiability

The accepted ordinary complete integrable-target row classifiers are:
- hard annulus: span{1,s} plus s³ iff strict clear separation ρU<L and log(s/s_ref) iff strict cross collar lU<uL, l=(1−ρ)/2,u=(1+ρ)/2; corresponding equalities are on the nonidentified side under the unrestricted broad source prior;
- quadrature core: span{1,s} plus s³ iff strict ρU<L.

These are exact ordinary complete raw HIT/true MISS law row spaces for real L1(q ds) weights, with actual centered positive compact spin counterpairs when a nonnegative normalized target is outside the relevant space, not merely missing Taylor coefficients. Dependencies:
- optics_hard_annulus_full_integrable_target_row_space_distributional_DC_kernel_corollary_pending_equality_audit_20261223.md (subsequently dual PASS including equality); optics_hard_annulus_full_integrable_target_row_space_independent_physical_scope_audit_20261223.md;
- optics_quadrature_core_full_integrable_target_moment_row_space_distributional_DC_kernel_corollary_candidate_20261223.md (dual PASS reported); optics_quadrature_core_full_integrable_target_row_space_independent_physical_scope_audit_20261223.md.
Both use precisely calibrated unit admitted gain, zero displacement, q positive through the known closed band and broad independent compact conditional variation. All these ordinary row spaces are contained in V_4=span{1,s,s³,log(s/s_ref)}. A standalone known photon target τ_P belongs to every ordinary row space, so its complete-law ordinary minimum is zero added labels.

In contrast 1/s does not belong to V_4 on any nondegenerate positive interval. If a.e. 1/s=A+B s+C s³+D log(s/s_ref), analytic equality on the interior would follow. Four derivatives yield 24/s⁵=−6D/s⁴, impossible for constant D. Scaling by Z_E cannot repair the failure. Thus the accepted ordinary L1 classifier supplies an actual physical positive pair, centered at each color, with identical complete optical and registered HIT/MISS fields but distinct true selected energy covariance (since the coefficient of target spin is nonzero, and tensor remains positive by small amplitude). This failure is independent of which strict collar is present. No missing-flux side channel or unknown optical state is used.

Likewise the proper indicator target 1_B/m_B is outside V_4 as an L1 row. Elements of V_4 are real analytic on the connected positive interval. Such a function agreeing with zero almost everywhere on the positive-q-mass complement of B would have a zero set of positive Lebesgue measure in the interior and therefore vanish identically. It cannot equal 1/m_B on a set of positive mass. This includes a genuine contiguous selected sub-band and indeed any fixed measurable proper B with both masses positive. No smoothness of this target weight is required: the L1 necessity uses compact smooth spectral tests and true physical positive spin sources, not derivatives of the discontinuous target evaluated as ordinary functions. The broad source prior with independent variation allows these centered counterpairs. As above their equal complete ordinary laws and differing true selected covariance exclude zero extra labels in the ideal observation model. They need not have measurable practical contrast or hold in restricted separable-template priors.

## 3. One explicit legal same-kernel spectral HIT label recovers either target

In the actual ordinary acquisition the raw HIT probability at pose p is J(p)=∫ q(s)J_s(p)ds for the actual normalized color-dependent square-capture kernel; true MISS is 1−J. For any specified legal calibrated probability mask h(s)∈[0,1] conditional on HIT, the richer actual exhaustive outcome probabilities at the **same true incident** are

T(p)=∫ q h J_s,    O(p)=∫ q(1−h)J_s,    M(p)=1−T(p)−O(p).

Thus H=T or O is still the original HIT. The label marks an already captured event, changes no spatial kernel and creates no second photon or independent point/source record. Full fields mean the exact functions of p, not one finite histogram; all true misses, including losses outside the square, remain counted and no spectral label on MISS is supplied. The physical notions of gain/throughput and label calibration are specified ideal inputs.

**Energy label.** Set

h_E(s)=(1/s−1/U)/(1/L−1/U) ∈[0,1],
τ_E,min=1/(U Z_E),    τ_E,max=1/(L Z_E).

The high energy endpoint s=L has h_E=1 and the low energy endpoint U has h_E=0. Then τ_E=τ_E,min+(τ_E,max−τ_E,min)h_E. The legal category probabilities remain T,O,M. The linear score on one actual mark is

Y_E=τ_E,max on T,   τ_E,min on O,   0 on MISS.

Its expectation is exactly J_E(p)=∫q τ_E J_s(p)ds, the true energy-weighted raw mean under the known same **color-dependent optical kernel family**. It is not convolution of an averaged source by an averaged PSF, nor does Y_E have to be a probability of another physical detector. Alternatively the smooth proportional mask L/s with known prewindow mass L Z_E supplies a matching normalized tagged mean, but the full endpoint-range mask above makes the two category scores manifest. No optical synthesis or real efficiency for this mask follows.

**Band-selected label.** Set h_B=1_B. This is the deterministic ideal color-membership label, one possible extra HIT category. The score

Y_B=1_T/m_B    (zero on O and MISS)

has exactly J_B(p)=∫_B q J_s(p)ds/m_B as expectation, the normalized true incident band-conditional raw mean. The exact prewindow mass m_B is known from q and B, not tagged capture fraction. There is no group label on a missed photon; its contribution is zero and it remains a paid true outcome. Equivalently the ordinary and marked exact fields identify that normalized restricted mean without needing a measured group-specific MISS.

For either selected raw score field, the known normalized annular or phase-core pupil has both signed exact central analytic germs with 1 plus odd coefficients in the common signed Fourier-ray variable. For the annulus the small cross contribution is the known saturated constant, and for the phase core the two clear terms already have no mixed contribution. On each fixed central guarded interval the arithmetic average of the corresponding selected signed branches is therefore G_τ(t)=∫q τ(s)Φ_s(t)ds. Complete actual square-field equality on the nonempty open patch implies equality of the full compact-frequency raw field by spatial analyticity; the known square multiplier is removable near DC. The common source factor in the signed average is the characteristic function in the same signed direction coordinate, not its real part. This gives the exact selected raw first/second moments (axes and diagonal, standard e^−itx signs) using the known mass G_τ(0)=1. Center exactly once at the true selected mean. There is no unknown spectral branch, higher conditional spatial-moment requirement, independently measured point, nonzero-frequency collar or finite-noise stability claim in this direct sufficient route.

Combining this actual one-label sufficiency with the ordinary physical aliases in §2 proves **exactly one extra spectral HIT label is minimal for either individual energy target or true proper band-selected target**, under these accepted ordinary L1 source models and freely chosen legal ideal tags. This is a minimum of added logical labels (T plus residual O and MISS versus ordinary HIT/MISS), at the same single true admitted incidence per outcome. It is not a minimum number of exposures, detector reads, optical ports or photons required to meet an error bar. Simultaneous recovery of the two targets with one fixed mask is a different joint information question, not proved here.

## 4. Calibration mismatch has a precise selected-row interpretation

For these direct affine-score designs there is a useful static deterministic error ledger. Suppose the actual legal calibrated probability is g(s) instead of nominal h(s), with the same actual spatial kernel and unit declared gain, same source q and known true target normalization. An uncorrected nominal affine score τ(s)=a+b h(s) now recovers the **actual** color row

tilde τ(s)=a+b g(s),     ξ=∫ q |tilde τ−τ| = |b|∫ q |g−h|.

For h_E, a=τ_E,min and b=τ_E,max−τ_E,min. For h_B, a=0,b=1/m_B, hence

ξ_B= [ ∫_B q(1−g) + ∫_{B^c}q g ]/m_B.

The latter is the known/qualified missed selected-band routing mass plus leaked other-band routing mass at the **prewindow** spectral plane, divided by the selected true mass. It is not estimated from captured label fraction without a source-dependent correction. If only |g−h|≤ε is independently certified, ξ_E≤(τ_E,max−τ_E,min) ε and ξ_B≤ε/m_B. Narrow selected bands therefore demand an appropriately small relative true spectral-row error for this nominal score, but no practical tolerance or counting comparison is inferred.

For exact recovered nominal-score raw moments the deterministic differences from true normalized target raw moments satisfy

||tilde m_1−m_1||_2 ≤ R ξ,    ||tilde M_2−M_2||_op ≤ R² ξ

if the common true preoptical source support is in a radius-R registered ball, because the conditional moment norms have these bounds. The actual row mass tilde m_0=∫q tilde τ may not equal one. For these two nominal-score designs and legal g the tilde τ is nonnegative; if tilde m_0>0 (automatic for energy; for a band guaranteed e.g. by ξ<1), the actual re-normalized shape row is tilde τ/tilde m_0. The elementary identity ||tilde τ/tilde m_0−tilde τ||_{L1(q)}=|1−tilde m_0|≤ξ implies

||tilde τ/tilde m_0−τ||_{L1(q)}≤2ξ.

On two actual normalized nonnegative rows the usual centered covariance difference is at most 3R² times their L1 distance: the raw second-moment difference is ≤R²L1 and the two means are bounded by R with mean difference ≤R L1, giving an additional ≤2R²L1 for their outer-product difference. Therefore exact recovery of the actual normalized row yields covariance mismatch metric ≤6R² ξ relative to the intended true target. This is a conservative deterministic upper for spectral-weight mismatch only, not a finite-shot confidence bound, no lower on unavoidable error and no assertion of comparable physical RMSE across target designs. If actual band tag mass is zero it supplies no normalized band row: do not divide by zero. Actual true count noise and any uncertainty in measuring g are separate.

A better exact correction can sometimes avoid this error. If the actual mask g=u+v h with known real coefficients, v≠0 and legal probabilities, then the same complete T_g and ordinary fields recover the nominal h-weighted mean by (T_g−u J)/v; use the intended target affine row with that expression instead. In particular for an actual two-level band label with known true in-band selection probability p_in and out-of-band leakage p_out≠p_in, choose

J_B(p)=[T_g(p)−p_out J(p)]/[m_B(p_in−p_out)].

This is exact mean correction (known scalar coefficients; possibly signed actual scores), not a claim of variance-free decontamination. Arbitrary wavelength-dependent errors not reducible to such a calibrated affine relation may change the selected effective row; the envelope above does not guarantee exact re-decoding by some other optical full-field strategy, nor prove that such re-decoding is impossible. If the real tag changes throughput, phase, spatial point response, source dependence or unknown incidence instead of merely the actual same-kernel conditional probability, this one-function weight-mismatch analysis is not sufficient and the actual operator/row must be separately qualified. A nominal tag design or observed label fraction is not a calibration receipt.

## 5. Publication scope

These physically motivated examples use the exact integrable target-row theorem, including genuinely discontinuous true selection weights, without asking a reader to identify energy weighting with conventional photon-number shear or an in-window image. They provide direct one-label ideal sufficient/minimal designs with the actual same true incident H/T/O/M transcript, true prewindow spectral normalization and a known calibrated scalar pupil. If intrinsic shape is known separable or otherwise restricted, if the wavelength-to-cutoff/throughput state is unknown, or if the tag probabilities are not actual calibrated same-kernel probabilities, the ordinary aliases and one-label sufficiency need their corresponding model check. No passive causal exact filter realization, astronomical validation, device comparison, finite sample risk, actual detector read count or practical energy/dose advice. This corollary requires independent review of the named model/normalization and mismatch algebra; no simulation, data or run.
