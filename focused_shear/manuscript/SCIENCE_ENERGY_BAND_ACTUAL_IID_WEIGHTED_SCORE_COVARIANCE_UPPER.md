# Actual finite true-incidence sufficiency for energy and incident-band covariance via calibrated endpoint scores

**Archival status:** independent mathematical and physical-scope PASS for the explicitly delimited actual observation and source model. No practical numerical effect, hardware or global minimax/optimal design claim.

**Analytic transfer candidate for independent review.** Fixed known normalized calibrated pupil, fixed actual real pose square, energy or true band-selected nonnegative target, and one known legal direct HIT mask. We give an unconditional finite-count upper using the reviewed explicit real-pose Legendre/adjoint raw-moment construction. No finite-noisy lower, numerical evaluation, practical dose, physical filter, or sharp rate is claimed.

## 1. Actual same-pupil categorical experiment and normalized score

Use either the normalized hard annulus or normalized quadrature-core two-clear pupil, with supplied known ratio in a fixed compact positive subinterval of (0,1), and fixed known nonzero beta>0 in the latter. Fix reciprocal cutoff band [L,U], 0<L<U<∞, known normalized positive continuous photon-number q(s), unit declared admitted gain, zero known chromatic displacement, known origin and pitch-one physical square Q (a different fixed known unit scale can be separately rescaled). Source conditional probabilities mu_s may vary arbitrarily measurably with color on common compact spatial support within a fixed radius R_src ball. We estimate true selected covariance of this normalized preoptical source class. A uniform positive selected covariance eigenvalue reserve and the corresponding selected aggregate intrinsic-isotropy/support premise are additionally needed only for reading the normalized covariance as physical reduced shear. No common per-color radial template, spectral analyticity, unknown pupil or point reference is imposed.

Fix either true normalized weight

tau_E(s)=(1/s)/Z_E, Z_E=∫q(s)/s ds,
tau_B(s)=1_B(s)/m_B, m_B=∫_B q(s)ds∈(0,1).

For energy interpretation, the known calibrated wavelength scale must make s proportional to physical wavelength and q the true declared incident photon-number spectrum. B is a fixed selected proper true spectral band, not a condition on captured photons; it can be a measurable band with strictly positive known mass. Both weights are nonnegative, bounded and normalized by ∫q tau=1. The band-selected target may be discontinuous. These are separate target covariance functions; neither is asserted a standard survey shear estimator.

Use the already reviewed direct full-range probabilities:
- energy h_E=(1/s−1/U)/(1/L−1/U), endpoints score tau_E(L) on T and tau_E(U) on O;
- true band h_B=1_B, score 1/m_B on T and zero on O.
True MISS has score zero in both. Writing Y for this one actual mark score, for each registered physical pose p the ideal same-kernel category probabilities are T=∫ h q J_s, O=∫(1−h)q J_s, M=1−T−O, where J_s is the actual per-incident native-square capture. Therefore

E[Y|p]=J_tau(p)=∫ tau(s)q(s)J_s(p)ds.

In either case 0≤Y≤B_tau:=max ess tau, 0≤J_tau≤1, E[Y²|p]≤B_tau J_tau(p)≤B_tau. For energy B_E=1/(L Z_E)∈[1,U/L]; for band B_B=1/m_B. These bounds concern the actual endpoint score including all real MISS events. The normalized target raw field J_tau is the same color-dependent calibrated kernel family integrated with q tau, not a convolution of averaged optics and averaged morphology. True n independent admitted shots are all charged, with one actual T/O/M label per incidence. We never divide by an observed accepted count, nor infer source-wavelength observations from the mark.

Take n independent fresh true incidents with iid uniform registered poses p_r on one fixed nonempty bounded real fitting square D=p_0+[−b,b]^2, b>0, recorded including MISS poses. Poses are chosen independently of source/incident marks; all subsequent mathematical proof windows or frequency nodes are not additional measured poses.

## 2. Actual coefficient estimator and proper effective variance scale

Let lambda denote the uniform **probability** measure on [−b,b]^2 (only in this paragraph, not wavelength). For total-degree≤J choose the orthonormal tensor Legendre basis

psi_(i,j)(x)=sqrt((2i+1)(2j+1)) P_i(x_1/b) P_j(x_2/b), i+j≤J,

and f(x)=J_tau(p_0+x). Its coefficients c_alpha=∫f psi_alpha d lambda. Observe actual scores on every incident, including zeros from other HIT and MISS where appropriate, and use

hat c_alpha=(1/n) Σ_{r=1}^n Y_r psi_alpha(p_r−p_0).

These are exactly unbiased coefficients of the normalized target raw mean, not conditional tag-count statistics. For any real coefficient vector v, independence of true incidents and the same real pose probability measure give

E|v^T(hat c−c)|²
≤ (1/n)∫ E[Y²|p_0+x] |v^T psi(x)|² d lambda(x)
≤ B_tau ||v||²/n.

Consequently the full coefficient covariance satisfies PSD ≤(B_tau/n) I. All components of the estimator share the same n incidences and may be correlated. This bound also follows directly from the known one-incidence raw score law; it does not assume independence across modes, across target moments, or between categories of one trial.

Define N_eff=n/B_tau as a **variance reserve**. For energy this is n L Z_E, between n L/U and n. For the band it is n m_B. It is deterministic given the true declared spectrum/target, not a realized number of tagged or captured photons and not a claim that such a reduced independent sample exists. No true-incidence budget is reduced by this notation. This is a safe raw score second-moment envelope; exact per-pose score variance may be smaller. Comparing full-range and other affine raw mark scores does not by itself rank moment or shear minimax risks.

## 3. Verify the deterministic weighted-field assumptions, including the discontinuous band row

We use the previously proved explicit real-pose direct raw-moment score lemma, optics_annular_matching_tag_explicit_actual_iid_direct_legendre_adjoint_moment_score_upper_20261223.md, §§2–7, and its accepted quadrature-core transfer optics_phase_core_two_clear_sum_actual_matching_tag_fixed_iid_adaptive_subpower_transfer_20261223.md, §2. The population part of that construction only depends on the normalized positive unit-mass selected joint law, actual optical bandwidth/guarded holomorphic kernels and compact spatial/pose support. To make the transfer precise, verify each premise for J_tau here.

(a) Since ∫q tau=1, the raw mean field has spatial integral |Q|=1 in the chosen pitch-one units. Its angular Fourier transform is the known square factor W(k) times ∫q(s)tau(s) H(s|k|)Phi_s(k)ds. Its translated-coordinate version f only acquires the known real-frequency phase from p_0. Every source transform |Phi_s(k)|≤1 for real k and |H|≤1; fixed compact bandwidth |k|≤1/L and |W|≤1 give |\hat f(k)|≤1 and a common Fourier L1 bound. Thus the raw field has the same uniform real spatial derivative/Lipschitz and factorial Taylor bounds as the normalized matching-tag field. No target normalization or aperture is changed.

(b) Choose fixed small guarded signed real intervals ±[a_0,2a_0] on the two coordinate rays and the unit diagonal, entirely below the first physical optical edge in every admitted color. For hard annulus a fixed sufficient central radius is min(ρ_−,(1−ρ_+)/2)/U; for phase core it is ρ_−/U with ρ_- >0. Pick a_0 smaller than a fixed fraction (e.g. require 9a_0 below these guards) and ensure the known square Fourier factor is nonzero there with a fixed reserve. On a fixed local complex frequency tube about the guarded nonzero real nodes the radial square-root branch is analytic, the actual clear branches are active, the hard-annulus mixed overlap is saturated (phase core has no mixed term), and the compact-source transforms are uniformly bounded entire, |Phi_s(k_complex)|≤exp(R_src ||Im k||). Square factor and known phase also have uniform local holomorphic bounds. All of these hold uniformly in s and in the fixed compact ratio range.

(c) Integration against the **known normalized positive probability measure tau(s)q(s)ds on the same compact band** preserves those uniform complex bounds and holomorphy by dominated integration on compact tubes. In particular no derivative, continuity or spectral analyticity of tau or of the conditional source law in s is used. The band indicator is allowed exactly as a fixed normalized finite submeasure (with its known m_B>0); density zero or jumps in selected spectral weights do not invalidate this deterministic upper. The guarded optical branch constants depend on the fixed compact L,U,ρ range, not the selected subset or its width. There is no use of the broad-prior ordinary L1 *necessity* assumptions on a selected density that vanishes on colors. The upper needs only this positive normalized measure on the known compact band.

(d) For a signed ray t e in the central domain, with common source factor Phi_s(t e), the actual two signed analytic normalized transfer germs have arithmetic average one at each color (clear primitive P(t s)+P(−t s)=2, hard-annulus saturated cross term removed with its known normalization, phase core normalized two-clear sum). Thus their weighted pre-aperture average is G_tau(t)=∫q tau Phi_s(t e)ds, with true G_tau(0)=1. This yields selected moments i G_tau′(0), −G_tau″(0), using the e^−itx convention. It is the same deterministic signed-germ identity as the matching-tag construction, with the known true selected weight tau in place of h/hbar. No cross collar, separate point calibration, hidden log continuation or directly measured complex/spectral data are needed. Actual guarded Fourier values below are linear reconstruction functionals of the real raw pose coefficients, not observations.

These checks permit the deterministic moment-score construction to be reused for **any fixed or varying known positive normalized spectral law on this common compact band**, conditional on the same spatial support and known pupil, including the proper band and energy target. They do not require uniform spectral derivatives of the source. The variance scale B_tau separately records the known score normalization.

## 4. Explicit bias/noise transfer of the reviewed direct Legendre/adjoint score

For clarity, the population construction used from the reviewed proof is independent of the conditional mark distribution once E[Y|p]=f(p−p_0). Its ingredients:
- The total-degree-J population Legendre projection of the actual raw field onto the fixed fitting square equals its total-degree Taylor polynomial plus a projected tiny Taylor remainder. Compact real bandwidth bounds the degree-J Taylor remainder on a radius-R ball by C[(e R)/(L(J+1))]^(J+1). On the fixed fitting square it is of order (C/J)^J. The Legendre basis Euclidean norm on radius R≤C_0 J grows at most C(J+1)^2(1+2R/b)^J. Choose a fixed small C_0 so the factorial fitting-square error times this extrapolation norm and the Taylor remainder on the expanding proof ball are ≤C exp(−cJ). This is the exact population polynomial extrapolation estimate proved in the direct-score donor.
- On that expanding *mathematical* ball, the compact tensor flat-top window (indicator convolved with finitely many normalized boxes per axis) has Fourier kernel of unit integral, killed lower signed moments and controlled absolute m-th moments with m proportional to ball radius and the fixed guarded analytic tube width. The reviewed local Taylor plus global Fourier bound argument yields exp(−cJ) bias for the true uniform guarded Fourier nodes. The windowed Fourier functionals of the real Legendre polynomials are fixed explicit integrals of known basis times the known window. They need no numerical optical field values. Their coefficient Euclidean norms are bounded by C J² times the Legendre extrapolation norm. The known aperture inverse and translation phase are used only at the protected real nodes.
- For each signed central germ take ordinary Lagrange interpolation of degree j_J∼theta J on the fixed signed real intervals, for sufficiently small fixed theta. The reviewed basis-sum growth (5e)^j_J and analytic remainder C(5/13)^j_J transfer the exponentially small population node errors to a fixed central disk. Arithmetic average of the two same-source signed germs and fixed-order Cauchy derivatives give exponentially small bias for directional first/raw second moments; linear polarization gives the finite tensor components. Cauchy derivative factors are fixed because the output disk is fixed. All these are known linear functionals of c_alpha; no unknown source fit or finite-noise Fourier oracle enters.

Accordingly for each needed scalar directional raw moment M_k the exact previously specified real coefficient vector ell_{J,k} on the total-degree basis has bounds

|ell_{J,k}^T c − M_k|≤C exp(−cJ),
||ell_{J,k}||_2≤C exp[J log(J+1)+C′ J]                         (1)

uniform over the stated fixed geometry and compact normalized-source class. The coefficients are those same optical/Legendre/window/signed-interpolation adjoints of the prior proof; only the normalized target field feeding them has changed. In particular their construction depends on known optical geometry and fixed pose square, cutoff bounds and chosen degree, not the form of tau(s), and not the unobserved actual source. We have not evaluated weights numerically, claimed practical magnitudes or replaced the fixed actual tags with linear Fourier detectors.

Define the actual moment estimator from the same n true marks

hat M_k=ell_{J,k}^T hat c=(1/n) Σ_r Y_r Σ_alpha ell_{J,k,alpha} psi_alpha(p_r−p_0).

It is an explicit fixed signed linear raw-moment score of actual finite data (ell may be signed even though Y≥0). Its population bias is (1), and actual noise by §2 has variance ≤(B_tau/n)||ell_{J,k}||². Thus finite-n unconditional RMSE satisfies

RMSE(hat M_k)≤C e^(−cJ) + C exp[J log(J+1)+C′J]/sqrt(N_eff).       (2)

This accounts for true n incidence variance, the exact unweighted/categorically decoded raw field, and correlations between coefficient scores; no independence between modes assumed. Constants fixed by declared geometry/source support and known pupil range; no derivative envelope in wavelength, no narrow-band mass hidden in the population error.

## 5. Resulting covariance upper and its count interpretation

For N_eff sufficiently large (symbolic proof regime only), choose fixed 0<zeta<1/2 and degree

J=floor[zeta log(N_eff)/log log(N_eff)].

Then J log(J+1)=(zeta+o(1)) log(N_eff) and C′J=o(log N_eff), so the variance term in (2) decays at least as a fixed algebraic negative power of N_eff for all sufficiently large N_eff, while bias decays subpower. Consequently

RMSE(hat M_k)≤C exp[−c log(N_eff)/log log(N_eff)]                 (3)

for every needed raw moment and fixed model constants. There is no optimized leading coefficient, no assertion of necessity or sharpness of this rate. N_eff must be interpreted through B_tau and true n, not as actual independent accepted draws. A conservative bound for smaller N_eff can always be obtained by outputting a fixed bounded target, without claiming useful finite accuracy.

Reconstruct mean and symmetric raw second tensor from the two axes and diagonal components. Their combined Euclidean/Frobenius RMSE has the same order by the finite number of scores and fixed polarization constants; no independence between them is assumed. Project mean onto the known ball of radius R_src and raw symmetric second tensor onto a known bounded convex set containing its possible true values (e.g. Frobenius ball of radius R_src²). Such Euclidean projections are nonexpansive relative to the true target. Then center once: hat Sigma=hat R−hat m hat m^T, using the clipped estimates. The covariance error is bounded by raw tensor error plus 2R_src times mean error since both means lie in the ball. Thus the unconditional covariance RMSE has the same bound (3). If the declared target has a uniform positive central covariance margin, project onto the corresponding known compact convex SPD bracket before calculating its normalized physical shear; the normalization map is uniformly Lipschitz there, so this inherits the same order under its specific selected intrinsic-isotropy assumption. Both true normalization and postprocessing are distinct from recovering the image intensity via a finite optics inversion.

For energy N_eff = n L Z_E. For a true proper selected band N_eff = n m_B. In particular even if a sequence of known bands is allowed, the same variance proof gives consistency whenever n m_B→∞ with all common optical and spatial support bounds fixed (and a uniform selected tensor floor if shear is claimed). This is a sufficient variance condition, not a necessary boundary, nor a claim of practical exposure or of a correctly normalized sample of n m_B observed labeled photons. A very small band mass cannot be silently omitted: it enters the actual coefficient covariance through B_tau. The bounded raw score envelope may not achieve the best attainable finite count or variance; this proof does not compare worst-risk or optimum number of labels beyond the stated exact identification results.

## 6. Review and limitations

Population proof inputs: optics_annular_matching_tag_explicit_actual_iid_direct_legendre_adjoint_moment_score_upper_20261223.md §§2–7 (explicit mathematical score adjoints); optics_phase_core_two_clear_sum_actual_matching_tag_fixed_iid_adaptive_subpower_transfer_20261223.md §2 (accepted fixed central direct-score transfer). The earlier matching generic bounded-weight upper optics_annular_calibrated_matching_cubic_HIT_tag_uniform_subpower_and_approx_row_20261223.md and endpoint-score proof optics_annular_actual_matching_log_affine_HIT_tag_endpoint_scores_uniform_subpower_20261223.md explicitly affirm that the normalized weighted spectral measure and compact-source holomorphic hypotheses do not require spectral-polynomial or analytic weights. Their independently reviewed guarded raw-field/flat-top/central-segment components provide exactly the deterministic ingredients checked in §3. Author and independent audit pins are provided by parent/Response; the present energy/band source-weight and PSD variance transfer requires its own static review. No new lower is imported from matching cubic/log models.

The labels are ideal known calibrated same-actual-kernel probabilities. Unknown h, changes in color-dependent spatial kernel, unknown phase/pupil/cutoff or throughput, and selected target row errors would require separately qualified calibration/robustness bounds. The deterministic mismatch envelopes in the separate energy/band exact-one-label theorem are not assumed zero automatically. The present upper is for the stipulated exactly calibrated true score row Y. It neither measures a real filter's spectral leakage nor claims real survey energy shape, standard photon estimator, actual detector read advantage, practical dose, optimal rate or finite-photon lower. No computation, data or execution.
