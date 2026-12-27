# Known efficiency: positive inverse-ratio endpoint scores strictly reduce actual coefficient variance; pose baseline limitation

**Archive v116 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

**Small author score corollary, independent review requested.** The previous unit-efficiency full-range affine endpoint result already gives the mark-level order; this is its precise finite-survival-measure/truncation and common actual iid coefficient ledger. For positive lower inverse-ratio reserve and nonconstant bounded decoded target, the full-range mark has an explicit strict uniform covariance-matrix gap over the proportional truncation mark, at unchanged true incident count. A separate known pose baseline reduces variance in the mean-zero coefficient subspace but not generally in all coefficient directions. Neither statement ranks nonlinear covariance/shear minimax risks, sharp rates, or arbitrary mask designs. No execution.

## 1. Same actual calibrated law and normalized target being compared

Retain the fixed known nonunit efficiency model from the accepted
optics_known_nonunit_spectral_efficiency_true_incidence_blind_mass_and_surviving_measure_uniform_integrability_target_family_acquisition_boundary_20261223.md
and actual finite truncation score certificate
optics_known_efficiency_inverse_weight_surviving_tail_oracle_truncation_degree_actual_true_count_covariance_certificate_and_p_moment_rate_20261224.md .
True incident spectrum ν=q ds on the same fixed positive compact band, known source-independent color-only prewindow survival eta∈[0,1], finite survival measure λ=eta ν, Z=λ(I)>0. Separately normalized known centered optical kernel conditional on survival, either accepted hard-annular or quadrature-core pupil, actual registered square with HIT probability J_s(p) from conditional compact source μ_s, no lost spatial observation. Use n true fresh admitted opportunities at the same recorded iid uniform poses on one fixed bounded actual real fitting square D, including every true MISS. No independent reference or altered spectrum.

For the chosen true-ν normalized blind-free target τ, its normalized inverse ratio a=τ/eta has ∫a dλ=1. Either a itself is bounded, or take the previously approved truncation a_M=min(a,M), A_M=∫a_M dλ>0, w=a_M/A_M. To compare **the same target raw field** fix one such normalized nonnegative bounded ratio w (take w=a for the exact bounded case). It obeys ∫w dλ=1, and corresponds to the true-ν weight eta w, with actual target mean field
    f(p)=∫ w(s) J_s(p)dλ(s).
Assume its essential endpoints relative to λ satisfy
    0<l=essinf w < u=esssup w <∞.
The strict inequality excludes a constant row; for a constant row w=1/Z ordinary HIT/true MISS with score w on HIT already suffices, and both constructions reduce to that score (the full-range formula with zero denominator is not used). For arbitrary truncation M, compare the actual truncated row w, not one design estimating τ exactly and the other estimating a different target. If comparing full covariance for original τ, the common truncation population debit is separately retained as in the accepted theorem.

There is a known strictly positive common **point-square capture floor** j_*>0 on this fixed fitting square for all source colors and support points. Indeed for actual fixed normalized surviving hard-annular/phase-core intensity PSF and fixed known wavelength scale on compact I, each point's capture integral over the nonempty open registered square is strictly positive: the continuous nonnegative PSF is real analytic and not identically zero (normalized total intensity), hence cannot vanish on that whole open square. Joint continuity in s,p,x on the compact color/pose/source ranges gives a positive minimum. Integrating any conditional spatial probability yields J_s(p)≥j_* for the same allowed pose domain (ν/λ null weights immaterial). This is a mathematical fixed model guard, not a claimed measured instrument margin. In particular the normalized target field f(p)≥j_* and f(p)≤1.

## 2. Actual strict endpoint improvement and joint PSD gap

The proportional same-HIT design is h_P=w/u, one score Y_P=u on tagged HIT and zero on residual HIT and MISS. Its actual T/O/M probabilities use λ and the same J_s. The actual full-range endpoint design instead uses
    h_E=(w−l)/(u−l),
with one score Y_E=u on T, l on O, and zero on true MISS. Both masks are legal on λ-support modulo null values (set allowed representatives everywhere). Both have the identical conditional mean f(p) with known true target normalization. Endpoint score is equivalently l times total actual ordinary HIT indicator plus (u−l) times its marked subset indicator on that same incidence, not an additional ordinary photon field measured independently.

As in the accepted full-range affine family result, the proportional mark can be simulated from the endpoint mark by relabeling O to T with known probability l/u, retaining T and true MISS. Check h_P=l/u+(1−l/u)h_E. This known source-independent garbling preserves the actual kernel/one-count law; conditional expectation of the proportional score after such relabeling is exactly the endpoint score given the endpoint mark. The result here is an explicit nonunit/truncated same-row variance ledger, not a new general Blackwell optimum.

Per pose compute exactly
    E[Y_P²|p]=u f(p),
    E[Y_E²|p]=∫[(l+u)w−lu]J_s(p)dλ(s)
              =(l+u)f(p)−lu J_λ(p),
    J_λ(p)=∫J_s(p)dλ(s).
The second line follows because l²+(u²−l²)h_E=(l+u)w−lu pointwise on actual HIT routing. Thus
    E[Y_P²−Y_E²|p]=l∫(u−w)J_s(p)dλ(s)
                  ≥ δ:=l j_* (u Z−1)>0.                   (1)
Here uZ>1 since ∫w=1 and w≤u with strict deficit on a set of positive λ when nonconstant. Both scores have the same conditional mean, so this is an exact uniform strict conditional variance improvement on the fixed real fitting pose square. No phantom independent counts, estimated subtraction of another field, or conditional-on-capture rescaling.

Let ψ(p) be the real orthonormal degree-J Legendre basis on the fitting-square probability measure π; same population coefficient vector c=∫ f ψ dπ for the two experiments. For each design independently collect n true iid opportunities at the same fixed pose distribution, and form the accepted unbiased coefficient vector hat c=(1/n)Σ Y ψ. Their covariance matrices, calculated from their respective actual laws (not assuming observed independence within an incident), satisfy exactly
    Cov(hat c_P)−Cov(hat c_E)
       =(1/n)∫ [E(Y_P²|p)−E(Y_E²|p)] ψψ^T dπ.
The common cc^T cancels because their conditional mean f and pose law coincide. By (1) and actual basis orthonormality,
    Cov(hat c_P)−Cov(hat c_E) ⪰ (δ/n) I.                  (2)
This applies to all coefficient directions, and strictly lowers variance for every nonzero fixed real linear raw-moment score using those same coefficient adjoints. Population approximation bias is identical, since the normalized field f is identical. The coefficient second-moment envelope can therefore be tightened to
    Cov(hat c_E) ⪯ (u−δ) I/n
from E[Y_P²]≤u pointwise and (1) (one can also insert a tighter independently qualified physical upper capture bound). The improved reserve n/(u−δ) is just an upper-bound variance ledger, not an independent sample. Because lZ≤1 and j_*≤1, δ/u=l j_*(Z−1/u)<1. Thus its denominator is positive. Projection/centering of estimated raw moments remains nonlinear; no PSD covariance statement for that transformed statistic or minimax covariance/shear improvement factor is claimed.

For the truncation family with a positive known lower inverse-ratio floor a≥a_->0 λ-a.e., whenever the cap produces a nonconstant row with M≥a_-, its normalized lower l≥a_- (since A_M≤1). If additionally u≥2/Z, then
    δ/u = l j_*(Z−1/u) ≥ a_- j_* Z/2 >0.                (3)
This exhibits an explicit constant-factor improvement of this coefficient second-moment **certificate** uniformly across such large bounded truncated ratios under common physical guard. If a is unbounded above and positive below, sufficiently large truncation M has u=M/A_M→∞, so the guard eventually holds. If the lower ratio floor is zero, (1) gives no strict positive gap (e.g. a proper indicator). If w is essentially constant, no extra information/rate comparison is being made. The exact bias from replacing a by its clipped normalized row is unchanged by switching these two masks. Thus the known-tail oracle certificate can replace its conservative proportional u=M/A_M by u−δ where applicable; no better leading asymptotic order follows solely from a fixed factor.

## 3. A separate known pose baseline: strict improvement on mean-zero directions only

This uses the same actual mark experiment (either decoded score above, or another nonnegative valid score Y with E[Y|p]=f(p)≥j_*) and no mark redesign. A recorded pose, including a MISS pose, is part of every true incident. For any fixed real g with 0<g<2j_*, estimate the same coefficient vector by
    hat c_g = g∫ψ dπ + (1/n)Σ (Y_r−g) ψ(p_r) .
The known constant contribution is added back exactly. This is unbiased since the original population coefficient is ∫f ψ dπ. The mathematical residual score may be signed; on MISS Y−g=−g and the pose is still a paid observation, not a fictitious spatial readout. No extra source/kernel field is known.

For any fixed real linear combination φ=v^Tψ with ∫φ dπ=0, the two estimators of ∫f φ have the same mean (the add-back is zero for this direction). Their variance difference is exactly
    Var(hat c·v)−Var(hat c_g·v)
       =(1/n)∫ (2g f(p)−g²) φ(p)² dπ
       ≥ (2g j_*−g²)||v||²/n>0                          (4)
for v≠0, by orthonormality. Choose the known g=j_* for a guaranteed j_*²/n gain on the mean-zero subspace. This is a genuine same mark/pose/count control variate, distinct from the endpoint/proportional garbling. It can sharpen a known score direction if it lies in that subspace; it does not assume the raw first/second moment adjoints all do.

**Barrier to whole-vector PSD dominance from this baseline.** Use the usual basis ψ_0=1 and ∫ψ_j=0 for j>0. The intercept estimator hat c_{g,0} is exactly hat c_0 for every record (subtract/add the same constant). For covariance matrix difference D=Cov(hat c)−Cov(hat c_g), therefore D_00=0. But its intercept/nonconstant entry is
    D_(0,j)=(g/n) Cov(Y,ψ_j(p))=(g/n)∫ f ψ_j dπ .
Whenever any such nonconstant population coefficient is nonzero, D cannot be PSD: a real symmetric PSD matrix with zero diagonal at index 0 must have zero row/column there (two-by-two principal minor). This is a literal obstruction, not a negative covariance variance claim for the mean-zero block. A nonzero compact-bandwidth physical capture field is real analytic and integrable over real pose space, so it is not constant on a nonempty open square: a constant there would be a global constant by real-analytic uniqueness, which is incompatible with actual positive finite full spatial integral. Consequently by polynomial basis completeness some nonconstant coefficient is nonzero for sufficiently high degrees for each such field. There is no unconditional whole-vector PSD guarantee from simply subtracting a known constant baseline across all degrees. The cross-terms for arbitrary moment adjoints containing intercept components may have either effect. A pilot-estimated unknown field or independently measured baseline would need its own true count and error budget; it is not assumed here.

## Scope

Incremental fixed known efficiency/truncated-row coefficient variance result, not a new direct-family optimum. Exact same normalized target and actual fitting distribution for each comparison; strict j_* physical floor and positive lower inverse ratio and nonconstant row where claimed; one true incidence, true pooled MISS and known eta unchanged. The actual full coefficient PSD gap (2) belongs to endpoint vs proportional MARK designs, whereas the separate constant pose baseline (4) improves only the stated subspace and can fail PSD globally. No general nonlinear covariance/shear risk ordering, no change in ordinary information or exact mask minimum, no practical photon factor or apparatus. Independent math/physical scope review requested. No execution.
