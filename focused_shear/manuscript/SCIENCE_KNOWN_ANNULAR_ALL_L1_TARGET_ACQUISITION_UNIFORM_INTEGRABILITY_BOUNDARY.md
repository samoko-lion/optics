**Archive status 2026-12-24: independent mathematics and physical-scope review PASS within the stated model.** Historical candidate wording retained. No real-instrument validation or evaluated practical exposure.

# Same true-incidence design for all positive L1 targets: matched bounded tags, truncation, and a uniform-integrability boundary

**Author acquisition theorem candidate for independent review.** This unifies the accepted exact ordinary integrable target row classifiers with the actual calibrated direct-score upper, and adds a statistical design boundary for an arbitrary known family of normalized nonnegative L1 target weights. Exact ordinary ambiguity and exact matched-tag recovery are distinct from consistency for unbounded weights by truncation. One added exclusive label is used, not an independent photon stream. No sharp finite-n risk, detector realization or new optical execution.

## 1. Same calibrated physical law, broad compact source reserve, actual count

Fix either the known normalized hard-annular pupil D_1−D_rho, 0<rho<1, or the known normalized quadrature-core pupil D_1+iβ D_rho, β>0 fixed. Their calibrated OTFs and physical normalization are exactly those of the separately accepted complete integrable target row classifiers. Fixed reciprocal wavelength/cutoff band I=[L,U]⊂(0,∞), known positive continuous normalized **true admitted incident photon density** q through I, fixed known unit gain in this declared incidence plane, zero known chromatic shift, known registered physical square. Let ν(ds)=q(s)ds, a probability measure. The true conditional spatial probabilities μ_s may vary arbitrarily measurably with s, supported in a common fixed compact set K⊂{|x|≤R}. For lower bounds use the same broad positive common smooth baseline density with a strict compact spatial perturbation reserve throughout the band, and the adopted closed-endpoint reserve for ordinary cubic/log threshold cases. No independently known per-color centroids, spectral smoothness, spatially tied templates or change of pupil are imposed.

Let τ:I→[0,∞) be a known measurable integrable selected weight with ∫τ dν=1 (normalize any nonnegative L1 weight of known positive mass first). Its true selected aggregate probability is ∫τ(s)μ_s dν(s). The target Σ_τ is the corresponding actual central covariance after raw first and second moments and one centering. We use Frobenius squared loss and covariance RMSE; interpretation as physical shear requires a separately uniform positive tensor and selected intrinsic-isotropy/support reserve, not assumed by the covariance result.

For each registered pose p let J_s(p)∈[0,1] be actual per-incident native-square HIT probability at color s, with its actual known calibrated optical kernel and conditional source profile. Ordinary output is HIT/MISS, mean J(p)=∫J_s dν. A legal known single source-independent spectral probability mask h:I→[0,1] gives exactly one exclusive category T (tagged HIT), O (residual HIT), or M (true MISS), with means
    T(p)=∫ h(s) J_s(p)dν(s),
    O(p)=∫ (1−h(s)) J_s(p)dν(s),
    M(p)=1−T(p)−O(p).
True n fresh incident opportunities are all charged, including MISS and rejected/other-labeled HIT. The latent incident color retains its fixed ν distribution on each fresh shot; a policy selecting a different incident color distribution without charging rejected opportunities is not this experiment. No independent point/reference count or source-dependent external information is acquired. For upper bounds use the held fixed iid registered poses uniform on a nonempty actual real fitting square inside the fixed allowed bounded pose domain; poses, including MISS poses, are recorded. Lower bounds allow any common predictable causal pose/known mark policy under the same true incident law (and its private randomization). In both cases comparison uses the same n true incidents.

## 2. Exact ordinary obstruction versus exact bounded matched tag at the same n

The separately audited full integrable raw-row classifiers are
optics_hard_annulus_full_integrable_target_row_space_distributional_DC_kernel_corollary_pending_equality_audit_20261223.md
and
optics_quadrature_core_full_integrable_target_moment_row_space_distributional_DC_kernel_corollary_candidate_20261223.md .
Both are now independently accepted, including the hard cross-touching log alias. In the indicated fixed broad source class, their ordinary exact identifiable target covariance weights are, modulo ν-null sets,
    V_hard=span{1,s}
         + 1_{rho U<L} span{s³}
         + 1_{ell U<u L} span{log(s/s_ref)},
       ell=(1−rho)/2, u=(1+rho)/2,
    V_quad=span{1,s} + 1_{rho U<L} span{s³}.
Every τ in the corresponding V is represented by a bounded smooth function on the fixed positive compact band. The exact covariance failure outside V is an actual positive centered spin pair with equal complete raw ordinary fields at every pose and a nonzero true selected covariance contrast, not merely a formal failure of an inverse. For every fixed τ∉V, choose its admitted pair with gap
    Δ_τ=||Σ_τ^(+)−Σ_τ^(−)||_F>0.
The same fresh conditional ordinary HIT/MISS law holds at every history-selected permitted pose. Couple policy randomization and the two records inductively; their actual complete count transcript laws are identical for every n (even adaptive). For any estimator based on that count transcript, the pointwise midpoint inequality yields maximum squared loss expectation ≥Δ_τ²/4, hence
    minimax ordinary covariance RMSE ≥ Δ_τ/2, all n.      (1)
The constant can depend on the fixed target and source reserve; no uniform lower over targets approaching V, practical photon threshold, or sharp risk is asserted.

If τ is essentially bounded, choose A=ess sup τ≥1 and the legal known matched mask h=τ/A (modify only a ν-null set if needed). Then
    E[A 1_T |p]=∫τ(s)J_s(p)dν(s)=J_τ(p)
is exactly the normalized target raw weighted field of the true source. This is the same color-dependent calibrated kernel reweighted by the target; it is not average optics convolved with average morphology. The known true mass normalization is not a captured-photon ratio. The complete exact T field on an open actual square pose patch identifies the target aggregate: the two signed active central optical germs with the same compact source Fourier factor average to its preoptical characteristic (known pupil normalization), as in the direct calibrated tag proof. Thus for bounded nonnegative τ the exact minimum among freely designed legal category masks is zero added HIT labels if τ∈V and one if τ∉V. The latter combines actual ordinary necessity with this target-specific exact matching construction. Each true incidence still yields only one record.

The finite sample estimate uses the accepted actual normalized-field direct-score theorem, especially the uniform normalized spectral-law transfer in
optics_energy_band_actual_fixed_iid_weighted_endpoint_score_subpower_covariance_upper_20261223.md
and its accepted original direct Legendre proof and phase-core transfer. For clarity, the relevant uniformity is over **any known normalized positive probability law on the same fixed compact spectral band**, even varying/discontinuous weights; fixed optical/source support and actual fitting-square guards are the same. The deterministic score construction uses compact real optical bandwidth, fixed protected signed central analytic germs (not spectral smoothness of the weighting), real Legendre extrapolation and fixed moment linear functionals. Its degree-J population bias ≤C exp(−cJ) and coefficient norm ≤C exp[J log(J+1)+C′J] are uniform over such normalized selected laws. Constants are physical-geometry/support/pose proof constants, not claimed practical.

Here the actual one-mark score Y=A 1_T has E[Y|p]=J_τ(p), E[Y²|p]=A J_τ(p)≤A. The unbiased degree-J Legendre coefficient vector from n true iid poses and marks thus has joint covariance PSD≤(A/n) I. All moments use this one data vector; no independent observation of two categories. Applying the accepted moment linear functionals and bounded mean/raw tensor projections, followed by centering, yields
    RMSE(Σhat_τ) ≤ C exp(−cJ)+ C exp[J log(J+1)+C′J]/sqrt(n/A).  (2)
Take J a sufficiently small fixed fraction of log(n/A)/loglog(n/A) when n/A large, giving an actual same-true-n bound C exp[−c′ log(n/A)/loglog(n/A)]. For fixed bounded τ this tends to zero even though the ordinary same-n worst risk in (1) never vanishes when τ∉V. No global mask optimality, matching finite-n rate or fixed-dose improvement factor follows. The ratio n/A is a deterministic variance reserve, not a realized or independent tagged sample size.

## 3. New: any fixed normalized positive L1 target is consistently recoverable with one known truncation tag

For an unbounded integrable τ, no nonzero proportional legal mask h=const·τ exists, and a fixed finite affine combination of bounded mark probabilities cannot give the unbounded target row directly. This says nothing about arbitrary exact full-field extraction with some other masks; no exact minimum for unbounded τ is inferred from this direct-score obstruction.

For M≥1 chosen deterministically before the counts using the known target, define
    a_M(s)=min(τ(s),M),
    A_M=∫ a_M dν =1−b_M,   b_M=∫(τ−M)_+ dν,
    τ_M=a_M/A_M,     h_M=a_M/M∈[0,1].
Since ∫τ=1, A_M>0 and A_M→1 as M→∞ by monotone convergence. The complete exact T law identifies the **truncated, correctly normalized** target τ_M, not necessarily the original τ. Its actual iid score
    Y_M=(M/A_M)1_T
has expectation J_{τ_M}, second moment ≤M/A_M, so the degree-J upper (2) applies uniformly with deterministic
    N_M=n A_M/M.
The stable known incident spectral mass A_M is not an observed label count. There is no claim that replacing τ by its truncation is exact for unbounded weights.

Explicit truncation debit: by triangle inequality,
    ∫|τ−τ_M|dν ≤ ∫(τ−a_M)dν + ∫|a_M−a_M/A_M|dν
                =2b_M.
Because every conditional spatial source lies in |x|≤R, the norm of true aggregate mean change ≤2R b_M and of raw second tensor change (Frobenius) ≤2R² b_M. Both means have norm≤R, so their outer product change≤4R² b_M. Therefore for every admitted source,
    ||Σ_τ−Σ_{τ_M}||_F ≤ 6R² b_M.                         (3)
No spectral differentiability, shape regularity or hidden prewindow renormalization is used.

Estimate Σ_{τ_M} using the actual score theorem and report it as an approximation to Σ_τ. Combining population debit (3) with (2) gives the explicit certified tradeoff, for N_M sufficiently large,
    RMSE(Σhat for τ) ≤ 6R² b_M
           + C exp[−c′ log(N_M)/loglog(N_M)].               (4)
The constants in the statistical term are independent of M and τ because of the verified normalized spectral probability uniformity. Choosing any deterministic M_n→∞ with M_n=o(n) (e.g. M_n=√n) gives N_M→∞ and b_M→0 for every fixed L1_+ normalized τ, hence consistency. This is a single known target-dependent tag per true incident, redesigned if needed with n; no added count. The bias term may go to zero arbitrarily slowly for integrable τ and is not hidden in a uniform polynomial/subpower rate without a tail envelope. In particular every fixed τ outside the exact ordinary row space, bounded or unbounded, admits same-true-n asymptotic tagged recovery while the ordinary true count floor (1) persists. For bounded τ the direct fixed exact tag suffices without truncation.

## 4. New acquisition boundary: uniform target-family consistency iff uniform integrability

Consider any fixed known family Tcal of nonnegative ν-integrable normalized targets, ∫τ dν=1 for each. For each true n and supplied τ∈Tcal a design/estimator may depend on that known τ and n, but use the same fixed calibrated pupil and true incident ν law. Define uniform consistency as worst covariance RMSE over τ∈Tcal and the same broad compact source prior tending to zero. This does not mean a single universal static mask must estimate all targets simultaneously.

**Sufficient with one known T/O/M tag.** Suppose Tcal is uniformly integrable with respect to ν:
    lim_{M→∞} sup_{τ∈Tcal} ∫_{τ>M} τ dν=0 .
Equivalently for these nonnegative weights, sup b_M→0 (use (τ−M)_+≤τ 1_{τ>M}, and τ 1_{τ>2M}≤2(τ−M)_+). Take M_n=√n for each known target and its individual mask h_M above. Then A_M≥1−sup b_M≥1/2 for all sufficiently large n uniformly, so N_M≥√n/2. Using the accepted uniform statistical bound with degree chosen from this common lower reserve (or the known exact N_M for each τ), (4) tends to zero uniformly. Thus one legal target-dependent category family suffices at true n. A quantitative tail envelope, if known, can be inserted in (4), but none is assumed or optimized here.

**Necessary even allowing arbitrary known spectral readout of the same true incident opportunities.** If uniform integrability fails, some fixed δ>0 and each sufficiently large threshold M allow a target whose weighted mass on {τ>M} exceeds δ (by taking a near supremum if not attained). For each n≥2 choose an admitted known τ_n with
    B_n={s:τ_n(s)>n²},    b_n=∫_{B_n}τ_n dν≥δ,
    m_n=ν(B_n)≤1/n²
by positivity and ∫τ_n=1. Here b_n is a fixed-positive **target** mass while m_n is a vanishing **true incident** mass; these are different. The arbitrary measurable selected B_n are allowed by the broad conditional source prior.

Use one centered radial smooth compact baseline p_* and fixed real signed spin W=(∂_1²−∂_2²)χ from a fixed smooth centered unit bump inside the strict common positive baseline reserve. It has conditional mass and centroid zero and raw second tensor 2 diag(1,−1). Choose a fixed small ε>0 so p_*±ε W are nonnegative unit densities throughout this same compact reserve, independent of n. Make the physical two worlds
    μ_s^±=p_*±ε W for s∈B_n,   μ_s^±=p_* otherwise.
These are actual conditional source laws with fixed support and every conditional centroid unchanged. Their true target covariance gap is
    Δ_n=||Σ_{τ_n}^+−Σ_{τ_n}^-||_F
        =4√2 ε b_n ≥4√2 ε δ>0 .                           (5)
In particular this pair does not rely on an ordinary exact full-field null for this varying target, nor on hidden tiny signal normalization. It is a direct rare-incident acquisition lower.

For ANY common causal registered pose and known marking policy with at most these n fresh true incident opportunities, couple the two worlds using the same latent iid colors with law ν, common policy randomization, and same conditional raw outcome randomization whenever histories agree and current color lies outside B_n. On such colors the actual conditional source and calibrated optical response coincide, so this coupling is valid even if the protocol hypothetically resolves the true wavelength/extra outcome information on each single opportunity. On the event that no latent color enters B_n, every observation and hence the same-history policy choices agree inductively. Its probability is
    (1−m_n)^n ≥1−n m_n ≥1−1/n.
This is true incidence, not counted tagged-HIT retention. Adding more known category labels to one opportunity cannot change that event. It excludes changing incident spectral distribution without charging trials, extra independently paid source opportunities, or external independently supplied target answers.

Couple a randomized estimator as well. On equal transcript histories it reports the same estimate under both worlds, and the squared midpoint inequality gives sum of the two Frobenius squared errors ≥Δ_n²/2. Averaging and taking the worse world yields RMSE lower ≥(Δ_n/2) sqrt(1−1/n), bounded below by a fixed constant by (5). Thus uniform consistency over the target family is impossible at true n, even with a target-dependent arbitrary known spectral readout of each incident (or every wavelength directly revealed), because the rare true incident target mass has not been sampled. No asymptotic assumption about a realized HIT count is used. The result holds for the fixed broad compact source prior and fixed spectrum; stronger tied morphology priors can invalidate the independent rare-color perturbation and are outside the claim.

Together sufficiency and necessity prove the uniform-integrability acquisition boundary. This is a consistency iff over target families with target-specific known design on a fixed incident spectrum, not an exact fixed-tag observability iff, not minimax rate sharpness, and not a claim about hardware tunability. It includes the previously studied shrinking proper selected-band targets as a special intuition: normalized indicator weights can fail uniform integrability through arbitrarily tiny incident mass. The theorem does not prescribe an arbitrary varying-target exact dose boundary for a particular sequence or optimize counts between different channels.

## Scope and review request

The theorem's two optical exact ordinary classifiers are separate accepted fixed-pupil results; this note adds the common actual matched-score comparison, controlled L1 truncation, and a source-only information-theoretic uniform target-family boundary. Exact one added label minimum only for bounded nonnegative fixed targets (freely designed mask), not arbitrary unbounded exact weights or universal arbitrary mask optimization. Same true incident n; independent iid fitting-square upper and all common causal count lower under the stated broad prior. No paying by tagged hits, unknown calibration, finite practical exposure, external-data inference or real filter claim. No execution.

Independent review requested: exact ordinary L1 covariance lower and count coupling; uniform deterministic normalized spectral law score premise for n-dependent clipping; TV/covariance truncation constants; uniform integrability iff and rare-color positive compact actual pair; true count and target-specific design limitations.
