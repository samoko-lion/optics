> Archived author-only source with independent static review; candidate wording retained. No experimental or instrument validation.

# Full-range affine cubic tag retains the actual subpower order: direct score and pair transfer

**Narrow author analytic follow-up for independent audit.** Use the same known normalized hard-annular optics, known ratio, fixed [1,3] uniform reciprocal cutoff, unit true-admitted incidence, zero phase, compact conditional-source/support and selected tensor reserve, bounded registered physical-square poses, and exactly one ideal same-kernel spectral HIT category. No other mask geometry, hardware, optical run, or numerical rate constant. The argument needs only the affine mark identity of the full-range candidate, not its separate strict one-step/causal nonreverse theorem.

## 1. Actual full-range row and matching normalized score

Let a=1/27, h_*(s)=s³/27 (maximal proportional row), and h_span(s)=(s³−1)/26. Then h_* = a+(1−a)h_span. All these probabilities are legal on the admitted positive band. The full-range row is zero at s=1 and one at s=3. On true raw probabilities, with J(p)=∫J_s(p)dν and C_3(p)=∫s³J_s(p)dν, its one-incident record is

p_T=(C_3−J)/26,   p_O=(27J−C_3)/26,   p_M=1−J.

Each mark uses the same actual physical square capture and true incidence; both HIT categories sum to J. The integrated prewindow spectral masses of T and O are respectively 9/26 and 17/26. These are not measured tag fractions among captured events.

For each actual full-range record use the direct score

Z=1_T+a·1_O,      Y=Z/β_*,       β_*:=∫h_*dν=10/27.

Its conditional mean is exactly

E[Y|p]=(p_T+a p_O)/β_*
       = C_3(p)/(27 β_*)
       =∫τ(s)J_s(p)dν=:G(p),       τ=s³/10.

Thus the known normalization is prewindow, and the expected raw pose field is precisely that of the normalized maximal proportional matching tag. The ordinary HIT label is not a separately recorded second photon; it contributes a nonzero weight only when the one observed full-range mark is O. MISS contributes zero.

A virtual maximal proportional tag V is obtained by source-independent one-step relabeling: full-range T stays T, O is converted to T with probability a and otherwise stays O, M stays M. This identity gives E[V|full-range mark]=Z, where V is the virtual binary 1{T_*}. The actual conditional variance relation at every admitted source/pose is therefore

Var(Y|p)
= [Var(V|p)−a(1−a)p_O(p)]/β_*²
= G(p)/β_*−G(p)²−a(1−a)p_O(p)/β_*².

This follows directly from the conditional-variance identity (only O introduces extra Bernoulli randomness in V). It is no larger than the actual normalized proportional-score variance, and is strictly smaller when actual O probability is positive. The score Y is in [0,1/β_*], still with per-incidence variance ≤1/β_*. This is a direct score-noise identity, not a proved selected-shear risk-factor advantage or separate physical count.

## 2. Direct finite upper on exactly the same fixed true incidence design

The independently reviewed matching proportional upper (optics_annular_calibrated_matching_cubic_HIT_tag_uniform_subpower_and_approx_row_20261223.md plus independent audit) gives the deterministic selected-target modulus from the normalized appropriate row on a fixed bounded real fitting square, at known calibrated annulus. It applies to the **same actual expected field G** above: multiplying G by the known β_* reproduces the actual proportional-tag mean exactly, and G itself uses the unchanged normalized target. This does not require reconstructing an unknown row or making a new optical-transfer continuation proof.

On n true fresh logged iid poses uniformly on that same fitting square, the actual score Y is computable for every incident from T/O/M, including zero on M. The independently reviewed normalized-proportional upper (optics_annular_maximal_proportional_tag_direct_normalized_upper_and_actual_pair_lower_transfer_20261223.md plus corresponding independent Redteam audit) used a true-incident bin occupancy guard, conditional bounded-score Bernstein with variance ≤1/β_*, and the uniform Lipschitz bound for G. The exact same proof applies to Y: its support [0,1/β_*] and conditional variance bound satisfy those inequalities, independence is only across fresh true incidents given recorded poses, and conditional expectations in a bin are still the actual G(p_i). No tag-only sample size is introduced. Balancing bin number as before yields r_n≤C(log n/(nβ_*))^(1/4) for sufficiently large n, with failure≤n^-2. Fit an admitted source's actual G to this estimator at the known supplied optics/row, use the same measurable near-minimum tolerance, and report the fitted true τ-target. The earlier modulus yields the same form

R_span,iid(n,ρ) ≤ C exp[−c log n/loglog n]+D_g/n

uniformly in the compact known ρ range of that upper. The direct score uses the full-range record without tossing O into T, rather than generating the proportional record by extra randomization. The conditional variance identity above explains a noise improvement relative to that virtual proportional score but is not a proof of improved leading constants in the final shear modulus, fixed-n optimal-risk factor, or a new rate. The exact affine garbling separately ensures no-worse decision risk relative to the proportional experiment under the same qualified logged policy/design.

## 3. Actual fixed-band adaptive lower transfers through both endpoint zeros

Use the independently admitted actual matching-tag adaptive lower (optics_annular_matching_cubic_HIT_tag_actual_adaptive_subpower_obstruction_20261223.md, independent math and physical acceptance confirmed by root in archived v63), and its independently audited exact maximal-proportional transfer. At a fixed known annulus, in κ=1/s∈[1/3,1], the ancestral positive conditional pair is

f^±_κ=f_0±α κ³ b_m(κ)Tχ/q_κ,

with fixed α>0, f^±_κ≥f_0/2, compact spin perturbation, fixed spectral density q_κ=1/(2κ²), real bounded b_m annihilating κ,…,κ^m and ∫b_m≥c exp(−C m). Their true selected target difference ≥c exp(−C m) is unchanged by which ideal mark is assigned to an actual HIT.

The already audited true square spin response K(κ,p) has series ∑_{j≥0} A_j(p)κ^{j+4} with |A_j(p)|≤C M^j/j! uniformly over the bounded pose domain. Denote all-HIT pair difference ΔJ=2α∫κ³ b_m K. At the full-range row h_span(κ)=(κ^-3−1)/26, the actual tagged pair difference is

ΔT_span = (2α/26)∫(1−κ³)b_m(κ)K(κ,p)dκ.

Both terms are exactly the two ancestral factorial spectral-annihilation types (positive powers κ^{j+4} or κ^{j+7}); all powers through m cancel and the remaining uniform factorial tails are bounded by the same form C(C'/m)^m. No new spectral moment construction or support taper is needed. The other-HIT difference is ΔJ−ΔT_span and MISS difference is −ΔJ. Equivalently, δT_span=(δT_*−a δJ)/(1−a) with δJ=δT_*+δO_*, which is a fixed bounded linear map of the actual pairwise per-action differences. This rather than a reversed Blackwell argument is the legitimate lower-bound transfer.

True category floors hold even though h_span vanishes at the low spectral endpoint and 1−h_span at the high endpoint. In the actual compact pose/band range the normalized nonnegative analytic intensity convolved with the fixed baseline has strictly positive raw capture and complement, by the ancestor's compactness proof. Write its uniform per-color floors j_*>0, m_*>0. Since the known uniform admitted spectrum is the full fixed band,

p_{T,0}≥j_*·9/26,   p_{O,0}≥j_*·17/26,   p_{M,0}≥m_*.

For both physical perturbed worlds, conditional density domination by f_0/2 gives at least half those actual integrated category floors. This includes all true MISS. No positive per-color lower bound on h_span or 1−h_span is presumed, and no restricted support is substituted for the actual full-band pair. If the admitted spectral mass could instead concentrate arbitrarily at an endpoint, this uniform category-floor argument would need requalification.

Consequently KL of the actual three-category law per allowed real pose is at most C(C'/m)^{2m} by the usual positive-floor χ² upper. For any fresh bounded causal policy with n true incidents, the identical conditional action kernels given the same history add no KL; chain KL≤C n(C'/m)^{2m}. An identical conditional reference kernel, if included, contributes zero and its actual photons remain separately charged. Choose the same ancestor integer m=ceil(log n/loglog n); this makes KL→0 uniformly over those permitted policies while the true selected target gap remains ≥c exp(−C m). The existing two-world squared-loss testing inequality therefore gives

R_span,causal(n,ρ) ≥ c' exp[−C'' log n/loglog n]

for sufficiently large n at each fixed known ρ of that ancestor. This is the same actual per-pair factorial/target construction under a different legal observed spectral row, not an extrapolation to all tags or a new lower exponent. It excludes a uniformly fixed algebraic rate for this full-range ideal chart in the stated broad source class. Constants remain unoptimized and no claim of joint shrinking-gap or endpoint-mass robustness is made.

## 4. Scope

The direct normalized score and actual raw lower transfer are independent of any proposed physical realization of the two masks. One actual incident still yields one tag/other/MISS mark. The full-range row can attain the same selected target and the already established subpower order at the same count, with a local direct score variance reduction relative to the proportional row. This does not establish strict selected-shear RMSE improvement at a specific n, asymptotically better leading constant, global optimum over masks or adaptive experiments, true read or hardware throughput savings, or a practical exposure threshold. All same-state kernel, spectral mass and broad compact-source qualifications are unchanged.
