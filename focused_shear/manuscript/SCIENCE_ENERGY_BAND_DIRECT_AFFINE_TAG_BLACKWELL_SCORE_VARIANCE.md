# Energy and true band-selected covariance targets: full-range direct tags and exact one-incidence score variance

**Archival status:** independent mathematical and physical-scope PASS for the explicitly delimited actual observation and source model. No practical numerical effect, hardware or global minimax/optimal design claim.

**Short author analytic memo for independent review.** Same actual calibrated normalized pupil and true photon-incidence model as the accepted target corollary. This is the direct affine color-recovery family only; we compare actual true category laws and the specified per-incidence raw moment scores, not arbitrary full-field masks, general estimators, shear risk factors, practical dose, or hardware. No execution.

## 1. Actual exhaustive true-incidence law and normalization

Use fixed known calibrated normalized hard annulus or quadrature-core two-clear pupil, positive continuous known normalized true photon-number spectrum q on s∈[L,U], unit declared gain, zero known displacement, unknown unit compact conditional source profiles in the accepted broad prior, common real registered square pose p. Suppose known physical cutoff scale makes s proportional to physical wavelength for the energy interpretation. The normalized true target weights of interest are

τ_E(s)=1/(s Z_E),    Z_E=∫q(s)/s ds,
τ_B(s)=1_B(s)/m_B,   m_B=∫_B q(s)ds∈(0,1).

B is the true fixed proper selected spectral band (or measurable membership) with both actual prewindow spectral masses positive. These are true incident-selected source covariance weights; energy weighting presumes a genuine photon-number spectrum and known wavelength scale, not a universal observational shear choice. The normalized target raw mean has probability-scale value J_τ(p)=∫q τ J_s(p)ds∈[0,1] at the actual known registered square; combining pairwise raw source moments and centralizing is a separate exact optical step.

For any legal one-label calibrated probability h(s) conditional on HIT, the one true admitted incident category law is

T_h(p)=∫ q h J_s ds,  O_h(p)=∫ q(1−h)J_s ds,  M(p)=1−T_h−O_h.

Here J_s is the same actual color-dependent physical capture probability in both HIT categories. Put H=1_{T or O}. True MISS is one outcome with zero capture score, not a discarded sample. No per-band measured MISS, retained-count normalization, additional source/point exposure or re-routed lost photon is introduced. All statements use the true admitted plane and known q; a separately known upstream throughput changes the physical incidence convention and is not an unqualified equivalence.

## 2. Exact direct family and its ordinary mark garbling

For either τ=τ_E or τ_B, let τ_min,τ_max be its essential lower and upper values and Δτ=τ_max−τ_min>0. Define the full-range color probability

z(s)=(τ(s)−τ_min)/Δτ.

For energy this is z=h_E=(1/s−1/U)/(1/L−1/U); τ_min=1/(U Z_E), τ_max=1/(L Z_E). For the band z=h_B=1_B; τ_min=0 and τ_max=1/m_B. All these masses are true prewindow spectral quantities, not captured proportions.

The term **direct affine-routed tag** means the known color row τ is exactly a linear combination of the ordinary and tagged rows, τ=a+b h a.e. Since τ nonconstant, this is equivalent to

h(s)=u+(v−u) z(s),    u,v∈[0,1], u≠v.

Both endpoint coefficients are legal because z has essential infimum zero and supremum one under the admitted spectrum. In the band case this means exactly one calibrated probability u outside B and another v inside B. In the energy case it means an affine transform of inverse cutoff. This restricts the design family; it is not a necessary representation for arbitrary complete optical-field identifying masks. The kernel-independent direct recovery criterion is the one previously proved for cubic direct masks; no nonlinear optical continuation is implicitly part of this per-event score definition.

At each true incident the full-range record z simulates this affine h by a source- and pose-independent random category transition: if full label T, output T with probability v and O otherwise; if full label O, output T with probability u and O otherwise; if full MISS, output MISS. The actual h probabilities are obtained exactly because T_h=uJ+(v−u)T_z, where J=T_z+O_z. This is only a garbling of the recorded logical marks. Thus the z experiment Blackwell-dominates every direct affine candidate at the same true one-shot incidence and pose. It also simulates any weak-policy n-shot sequence by feeding its garbled history to that policy, using the same selected actual poses and count, as previously proved in the direct-family setting. No extra shot or physical splitter arrangement is inferred, and no reverse arbitrary adaptive comparison across different pose policies is asserted.

Within the narrower class of **universal source-independent one-mark simulations** preserving the actual fixed-pose family, z is uniquely greatest up to swapping T/O. The earlier actual row-variation lemma is applicable to both these nonconstant z: on an admitted open spatial baseline reserve at every color the normalized square-capture function of source position is analytic, decays at infinity and is not affine; hence a zero-mass center-preserving compact test with nonzero response exists. With independent spectral variation and q positive, the attainable pair (J,T_h) contains a local open subset for a nonconstant h (in the band case choose distinct positive-measure in/out-band spectral subfamilies). More directly, the accepted general fixed-pose row lemma shows that if ∫w(s)J_s(p)q ds is source-independent under all these admissible independent variations, then w=0 a.e. This lemma uses the analytic nonaffine actual kernel, not an assumption that a particular spin direction has nonzero response at every pose.

If a single universal fixed-mark channel from h to z were to preserve HIT probability J on that open image, its HIT-output probabilities from T,O,M must respectively be 1,1,0 by affine coefficient matching. Thus it preserves MISS and can only relabel the two HIT marks. It would imply z=γ+(α−γ) h a.e. from the same row-variation lemma, with α,γ∈[0,1]. Substituting h=u+(v−u)z and using the nonconstant full range gives (α−γ)(v−u)=1, so |v−u|=1, i.e. identity/swap. No reverse universal fixed-mark channel exists for any other member of this direct affine family. This argument does not infer reverse impossibility of every more general adaptive or nonequivalent physical experiment.

## 3. Actual one-incidence raw score variance

For the full-range mark X_z, define the direct raw selected-mean score

Y_z=τ_min H+Δτ 1_T,

so its values on (T,O,M) are (τ_max,τ_min,0). Its mean under the actual source at p is J_τ=∫qτ J_s. In particular its second moment and true variance are

E Y_z²=τ_max² T_z+τ_min² O_z,
Var(Y_z)=τ_max² T_z+τ_min² O_z−J_τ².                             (1)

This is per **true incidence** with actual M probability included, not per success or conditioned on HIT. Since 0≤Y_z≤τ_max, the one-shot variance is at most J_τ(τ_max−J_τ). It depends on the actual source and pose, not solely on the color masses.

For known affine h=u+(v−u)z use its exact linear raw-mean score

Y_h=τ_min H + [Δτ/(v−u)](1_T−u H).

Here T is the actual h-tagged mark (or its identically distributed garbling). The score on MISS is zero. Its two HIT scores may be signed when the calibrated code mixes categories; this is legal unbiased linear processing, not a negative detection probability. Known expected T_h=uJ+(v−u)T_z gives E Y_h=J_τ as desired.

Now use the preceding actual one-shot mark garbling. Conditional on full record X_z, the mean of Y_h is Y_z (for full T, tag probability v; for full O, u; for MISS score zero). Its conditional variance is (Δτ/(v−u))² times respectively v(1−v), u(1−u),0. Thus exact conditional-variance decomposition gives

Var(Y_h)=Var(Y_z)
    + [Δτ/(v−u)]² [v(1−v)T_z + u(1−u)O_z].                   (2)

No observation of both physical label channels is required in use of (2); they are related by the exact ideal garbling coupling. All moments in (1),(2) refer to real raw per-incidence Bernoulli/categorical marks under a fixed actual source and pose. Both full-range HIT categories have positive probabilities at a genuine finite registered nonempty square for the stated broad positive spectrum and target: the true normalized compact-pupil intensity is nonnegative real analytic, square capture and complement positive; integrate positive group spectral masses against the conditional unit source response. Thus (2) is strictly larger for any nonpermutation nonconstant h (at least one of u,v is then strictly between 0 and 1) and equal only for identity/swap. This proves particular full-range **direct score-variance** optimality, not a scalar risk ratio for covariance or shear. On n independent shots at the same pose these empirical raw-score variances divide by n; with iid known random poses, conditional variance comparison holds at each pose and the common mean-field variation contributes the same total-variance term. Estimation of the moment rows from actual finite raw poses and subsequent tensor nonlinearities have not been solved by this algebra.

## 4. Concrete energy and band consequences

For energy, define τ_max,τ_min above. A simpler known legal proportional mask h_prop=L/s=τ_E/τ_max has endpoints v=1, u=L/U. It corresponds to tagging the full-range T always and relabeling the full-range O as T independently with probability u. The exact raw score is just Y_prop=τ_max 1_T (zero on other HIT and MISS). Substituting Δτ=τ_max(1−u) into (2) gives

Var(Y_prop)−Var(Y_E,full)=τ_max² u(1−u) O_z(p) >0.

Thus the direct nonnegative full-range score keeps the correct nonzero lower energy contribution on other HIT, instead of using extra conditional label randomness to supply it in expectation. This is an actual per-event raw-score variance comparison at the same true incidence, true MISS and pupil, not an optimality claim relative to h(s) with nonaffine full-law recovery or different actual kernels. No numerical value of the source-dependent O_z is supplied.

For true band membership, τ_min=0, τ_max=1/m_B and T_z=m_B J_B, where J_B=∫_B qJ_s/m_B. Exact indication gives

Y_B=1_T/m_B  (zero on both O and M),
Var(Y_B)= J_B/m_B−J_B².

The prewindow mass m_B, not the accepted label count, enters the formula. The indicated true band can be narrow (m_B small), but this algebra alone is not a required exposure estimate. A known imperfect constant in/out-band tag has u=p_out, v=p_in, v≠u, so the exact direct score (1_T−u H)/(m_B(v−u)) recovers the same mean. Formula (2) gives

Var(Y_{u,v})=J_B/m_B−J_B²
 + [v(1−v)m_B J_B + u(1−u) O_z]/[m_B²(v−u)²],

where O_z=∫_{B^c}q J_s is the actual full-indication complement HIT probability, NOT true MISS. In the special same-kernel thinning h=η 1_B with η∈(0,1], u=0,v=η, the variance is J_B/(η m_B)−J_B², i.e. extra (η^−1−1)J_B/m_B. This is calibrated randomized marking of actual HITs, not discarding physically rejected photons from the incidence denominator. Identity indication (or label swap) is the full-range endpoint and removes that added label-noise term.

## 5. Boundaries

The accepted broad integrable-target ordinary classifier gives the separate exact one added ideal spectral HIT label minimum for these two *individual* nonconstant positive targets. The present variance/Blackwell result selects the strongest direct affine endpoint representation for each, given a known actual scalar mask and fixed physical color-dependent kernel family. It is not an optimal energy-vs-band target comparison (their source weights differ), nor a global one-mask design optimum, nor a statement that any real filter can realize the required probabilities. Unknown h perturbations, unknown gains, different per-port spatial kernels, detector noise and actual finite-noisy shear recovery require additional qualification. Known affine changes can be exactly redecoded as above but their score variance carries the displayed calibrated penalty. All true missed incidences remain counted. No real read, throughput, required dose or asymptotic risk factor inferred; no execution.

Inputs: optics_known_annular_models_photon_energy_and_true_band_selected_covariance_exact_single_label_minimum_and_calibration_20261223.md and its separate review; optics_annular_direct_affine_cubic_HIT_family_unique_full_range_Blackwell_and_score_20261223.md and optics_annular_single_HIT_full_range_affine_mask_Blackwell_and_causal_nonreverse_20261223.md for the already established general direct-row mark simulation and actual non-affine capture-kernel row-variation lemma, now applied to these target weights. This energy/band exact score variance specialization needs independent review; no run.
