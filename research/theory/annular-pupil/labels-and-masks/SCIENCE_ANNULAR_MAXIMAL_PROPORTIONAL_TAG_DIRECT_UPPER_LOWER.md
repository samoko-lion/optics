> Archived author-only theorem with independent static PASS; candidate wording preserved. No new run or device validation.

# Maximal proportional matching tag: direct normalized upper and actual pair lower transfer

**Author analytic follow-up.** Retain the same known normalized hard-annular pupil, same true unit-admitted incidence plane, fixed registered physical square, zero phase, uniform reciprocal cutoff s∈[1,3], compact source/tensor prior and bounded pose set. The chosen tag is the *maximal member of the ideal calibrated proportional family*, h_max(s)=s³/27. No general spectral-mask optimum, device or additional photon is asserted. The exact Blackwell ordering was sealed in SCIENCE_ANNULAR_PROPORTIONAL_CUBIC_TAG_BLACKWELL_ORDER.md. That ordering alone transfers an upper from the smaller tag to the larger, but **does not** transfer a smaller-experiment lower in the opposite direction. Here we check the direct upper constants at fixed true incidence and the actual per-action pair bound needed for a valid lower transfer. No experiment or numerical run.

## 1. Same actual categorical law and normalized target row

Write J(p)=∫J_s(p)dν and C_3(p)=∫s³J_s(p)dν, dν=ds/2. At λ=1/54 or maximal λ=1/27, the actual exhaustive raw categorical probabilities are

(T,O,M)=(λ C_3, J−λ C_3, 1−J).

The same physical capture precedes the calibrated tag, and one true incident supplies only one outcome including MISS. Its prewindow known tag mass β=∫h dν =10λ is respectively 5/27 or 10/27; h/β=τ=s³/10 in both. The observed Bernoulli tag score divided by this **known incident spectral mass**, not by random captured or tagged counts, is

Y_i=1{T_i}/β,
E[Y_i|p_i]=G(p_i):=∫τ(s)J_s(p_i)dν.

The expectation G is the *same normalized target-weighted raw mean field* for all proportional coefficients. This does not supply a new exact oracle or a different source-throughput experiment; Y is derived from the one actual mark at every true incident, with zero on both other HIT and MISS. Also 0≤p_T(p)≤β because J_s≤1. Thus

0≤Y≤1/β,    Var(Y|p)=p_T(1−p_T)/β²≤1/β.

A large tag coefficient does not worsen this simple uniform variance/range certificate. In particular β_max=2β_old.

## 2. A direct finite-count upper using the same qualified iid pose design

The independently audited matching-tag upper (optics_annular_calibrated_matching_cubic_HIT_tag_uniform_subpower_and_approx_row_20261223.md and corresponding independent Redteam audit) gives a deterministic target modulus from the actual tagged field difference on a fixed bounded real fitting square, via guarded central signed continuation. That same deterministic comparison applies to G with constants independent of λ in this proportional family: pair discrepancy δ in G means discrepancy β_old δ in the already reviewed old raw matching-tag row (because the two expected fields are algebraically proportional). Hence, for small δ,

‖Δg_τ‖≤C exp[−c log(1/δ)/loglog(1/δ)],

with fixed constants from the original same-model positive tensor reserve and compact pose/source class. A fixed proportional factor β_old only changes the smallness threshold/constants. All claims use the actual source's fitted τ tensor, not a captured-normalized mean or an extra fitted unknown routing row.

For the same fixed iid uniform real pose design of n fresh true incidents (known count, pose logged even on MISS), partition the fitting square into M² equal cells. The expected incident occupancy per cell is n/M². The event that every cell has at least n/(2M²) incidents fails with probability at most M² exp[−n/(8M²)] by multiplicative Chernoff plus a union bound. Conditional on the recorded positions on this event, the Y_i are independent bounded scores in the stipulated fresh iid experiment, with possibly unequal expectations G(p_i), each variance ≤1/β and centered absolute bound ≤1/β. If a cell has N_i assigned true incident photons, conditional Bernstein gives, simultaneously with another union tail, discrepancy of its cell average from the average of the actual G(p_j) ≤

sqrt[2t/(N_i β)] + 2t/(3N_i β),

with two-sided failure≤2e^-t per cell. The spatial raw mean G is uniformly Lipschitz (same normalized operator and compact optical support); comparing to any p in that cell adds at most C/M, with C independent of λ. Thus the uniform cell-fit radius satisfies

r_n ≤ C/M + sqrt[4 M² t/(n β)] + 4 M² t/(3n β).

Take t=log(8M²n²) and, for all sufficiently large n at fixed β>0, an integer M of order (nβ/log n)^(1/4). The occupancy failure is then ≤1/(2n²) eventually, and the additional Bernstein union tail ≤1/(4n²). One can use their sum ≤n^-2. Hence

r_n ≤ C' (log n/(nβ))^(1/4)

for fixed positive matching λ (including both specific rows), on probability at least 1−n^-2, with prior bounds fixed. This is just the audited histogram design applied to a normalized score with a sharper variance bound, not another instrument/pose acquisition.

At each finite bin-count/tag-count vector choose a measurable admitted approximate fit in supremum discrepancy to this G histogram, with fitting tolerance r_n, at the supplied actual known operator and matching row. The truth is an admitted competitor; fitted and true actual G fields differ by at most 3r_n on the event. Use their deterministic modulus above and output the fitted actual selected τ target. If x_n=nβ/log n→∞ at fixed β, then B_n=log(1/(3r_n))≥(1/4)log x_n−O(1), so the already audited modulus gives

R_tag,iid(n,ρ;λ) ≤ C'' exp[−c'' log x_n/loglog x_n]+D_g/n

for sufficiently large n in the same compact known-ratio range, with the bounded exceptional target loss. We only use this expression for fixed known proportional rows; it is not a separate vanishing-mask theorem.

For maximal β=10/27 instead of 5/27, the bound on variance/range is halved, and the balanced displayed *forward-radius certificate* has the factor (1/2)^(1/4) at identical n up to rounding and sufficient large-n constants. The normalized deterministic target map and its continuation difficulty are unchanged. The resulting subpower asymptotic order is the same. No particular factor in actual worst RMSE, exact finite-dose numerical improvement, or improved leading exponent is asserted. Independently of these constants, exact Blackwell thinning gives a genuine no-worse optimal-risk comparison: the maximal tag can reproduce the old tag experiment by T→O relabeling with probability 1/2.

## 3. Actual lower transfer: the other-HIT floor is still positive in the full recorded law

Use the source pair and per-action proof in SCIENCE_ANNULAR_MATCHING_CUBIC_TAG_ACTUAL_ADAPTIVE_SUBPOWER_LOWER.md (the smaller matching tag, λ_old=1/54). The source's common known spectral density is continuous positive on the full bracket; each color's conditional unit density in each world satisfies f^±_κ≥f_0/2 on the fixed compact source support, with normalized centered f_0 and no change to spectrum. Write κ=1/s∈[1/3,1] and actual known density q_κ=1/(2κ²). In that proof, for each m, the real bounded spectral variation b_m annihilates the positive powers κ,…,κ^m and has zeroth pairing ≥c exp(−C m). Its actual source differences come from the one fixed compact spin perturbation

f^±_κ(x)=f_0(x)±α κ³ b_m(κ)Tχ(x)/q_κ,

with α>0 fixed sufficiently small independently of m; normalized mass/centroid and target covariance/selected shear gap ≥c exp(−C m) remain the same when the ideal tag probability is changed, because target and sources are unchanged. We do not alter their spectral support or choose a new b_m.

The optical response K(κ,p)=∫_{p+Q}∫P_{ρ,κ}(y−x)Tχ(x)dxdy of that fixed spin bump has the actual compact-frequency inverse formula after scaling k=κξ. Integration by parts gives the κ^4 prefactor and the exponential Taylor series K=∑_{j≥0} A_j(p) κ^{j+4}, |A_j(p)|≤C M^j/j! on the bounded pose set. Thus the all-HIT source difference is proportional to ∫κ³ b_m K, and for a proportional tag h=λκ^-3 the actual tagged difference is proportional to λ∫b_m K. Their low positive powers are annihilated exactly; the remaining factorial tail bound is C(C'/m)^m uniformly at every actual allowed pose. This is the ancestor's actual per-action pair argument; it is unchanged at λ_max except the factor two in the tagged row. The other and MISS differences are the partition complements. Equivalently, if the three coordinate differences for λ_old are (δ_T,δ_O,δ_M), the maximal row gives

(δ'_T,δ'_O,δ'_M)=(2δ_T,δ_O−δ_T,δ_M)

by the actual same-kernel probability identities, so its squared sum is bounded by nine times the squared maximum old-category difference. This is an actual pairwise response comparison, **not** an attempted reverse Blackwell lower transfer.

The earlier convenient pointwise floor on 1−h_old (at least 1/2) does not hold for h_max, which equals one at s=3. However the required floor is a floor of the *recorded integrated O category*, not of an unobserved per-color route. For the fixed supplied ρ in the lower model, normalized nonnegative annular intensity convolved with the fixed baseline is nonzero real analytic. Its integral on every physical square and complement is positive. Continuity and compact ranges of actual pose/κ give strict common baseline HIT and MISS floors j_*>0 and m_*>0 for all admitted cutoffs and poses. Then at maximal tag,

p_{T,0}≥j_*∫h_max dν = j_*·10/27,
p_{O,0}≥j_*∫(1−h_max)dν = j_*·17/27,
p_{M,0}≥m_*.

The endpoint s=3 where other-route probability vanishes contributes no obstacle; the known full incident spectrum has fixed positive other-route mass. The same actual f^±≥f_0/2 ensures each actual category in either perturbed world is at least half the corresponding baseline floor, including the true MISS. This is valid uniformly in perturbation order m. It does not assume post-capture conditional color independence or a uniform positive per-color 1−h_max. A different prior with spectral mass allowed to concentrate entirely at s=U would require a separate integrated residual floor and would not inherit this argument.

Therefore under maximal matching tag the actual three-category conditional KL at any bounded real pose has the same order C_max(C'/m)^{2m} by KL≤χ² using the positive integrated category floors. For every common bounded fresh predictable/causal policy, chain KL on the actual logged n true-incident transcript is ≤C_max n(C'/m)^{2m}. This uses the actual conditional action law at every common history; the pairwise response bound is uniform over the permitted pose set, not just a single iid policy. Any included same conditional reference law adds zero information and remains separately charged.

Choosing the same m=ceil(log n/loglog n) as in the ancestor makes chain KL tend to zero; its actual target gap≥c exp(−C m) is unchanged. The common-submeasure squared-loss bound therefore gives the same adaptive subpower obstruction

R_tag,causal(n,ρ;λ_max) ≥ c' exp[−C'' log n/loglog n]

at each fixed supplied known ρ in the ancestor's scope, for sufficiently large n. This verifies the transfer by rechecking the actual per-action perturbation and category floors. It is valid when the ancestor's stated spectral-polynomial pair, compact reserves and factorial series bounds are independently admitted; no new spectral construction, support restriction or stronger exponent is claimed here. In particular it does not assume the smaller-tag risk lower transfers because more labels were observed.

## 4. What is and is not optimized

Under the fixed known ideal equal-kernel proportional mask family, the maximal row is Blackwell strongest, and this direct upper keeps the same subpower form with a more favorable explicit normalized-score variance certificate. The same actual adaptive lower pair works at the maximal row, so the order cannot be improved to a uniform fixed algebraic exponent merely by maximizing the proportional tagging probability in that broad class (once the lower ancestor is independently accepted). Neither claim proves sharp constants or a universal optimum among other spectral masks, unknown states, arbitrary pupil transfer, priors restricting spectral morphology, resolved wavelength observations, or actual devices. No read count, physical pre-pupil efficiency, hardware throughput tradeoff, or practical n is established.
