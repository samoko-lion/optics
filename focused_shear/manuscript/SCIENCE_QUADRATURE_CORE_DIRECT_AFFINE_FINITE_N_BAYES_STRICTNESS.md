> Independent static mathematical PASS. Actual known two-hypothesis finite n direct-affine family only, no multi-shot factor or general minimax/device ranking.

> Reverse joint transcript construction uses common conditional preimage law given retained weak output Y and pose, not independently relabeling while retaining the original Y.

# Finite-n known-pair Bayes comparison of direct affine tags: exact strictness on real marked histories

**Analytic candidate, for independent review.** New strictness criterion and a finite-horizon optimal-policy corollary. No iteration of the previous one-shot MSE-gain contraction into an n-shot risk ratio. No numerical test, practical count, device or broad minimax ranking.

## 1. Actual normalized known-state record and decision problem

Use the same calibrated phase-core pupil, with known fixed β>0, known ρ∈(0,1), normalized single intensity OTF

H_{β,ρ}(y)=[H_c(y)+β²ρ²H_c(y/ρ)]/(1+β²ρ²).

Known reciprocal outer cutoff band [1,3], q(s)=1/2, true target τ(s)=s³/10, zero known chromatic displacement, same genuine registered square aperture and true unit-normalized admitted incidence. Passive entrance throughput, tag hardware, frame/read costs and other optical states are not the object of this comparison.

Fix two known conditional source hypotheses w∈{+,−}, actual positive normalized compact conditional probability laws f_s^w (same known q and pupil), distinct scalar selected target values g_w, and nondegenerate prior ξ=Pr(+)∈(0,1). Only the hypothesis as realized is hidden. Under selected aggregate intrinsic isotropy these targets can be the physical scalar aligned reduced shears. The Bayes criterion throughout is minimum prior-average squared loss (MSE), not its square root. Let Δ=|g_+−g_-|>0.

At a permitted pose p, let J_s^w(p) be the actual square capture probability conditional on s. The full-range direct cubic mask h_S(s)=(s³−1)/26 has full mark law X∈{T,O,M} with probabilities q_{w,T}(p)=∫ h_S J_s^w q ds, q_{w,O}(p)=J_w(p)−q_{w,T}(p), q_{w,M}(p)=1−J_w(p), where J_w=∫ J_s^w q ds. There is one real outcome and one true paid incidence each time; captures and true MISS have their ordinary probabilities. In particular there is no additional per-s observation. At every pose considered all these full categories are positive: actual normalized optical intensity and its square and complement integrals are positive, and h_S and 1−h_S have strictly positive spectral masses (9/26 and 17/26). On fixed compact pose, source and ρ ranges there is a common floor by compact continuity of actual point capture and complement, independent of the candidate source since its conditional probabilities are unit. A strictly positive full-category floor suffices for the arguments below, including where h_S=0 or 1 at spectral endpoints.

For any calibrated direct affine derivative mask h_{u,v}=u+(v−u)h_S, u,v∈[0,1], its actual law Y on T,O,M is the source-independent garbling K of the full mark:
- Given X=T, Y=T with probability v and Y=O otherwise.
- Given X=O, Y=T with probability u and Y=O otherwise.
- Given X=M, Y=M exactly.

This is equality of the physical categorical laws for every hypothesis and allowed pose since the same spatial kernel and source-color distribution determine both. No extra photons or re-routing lost photons are assumed: K only produces a simulated weak record from a genuine richer one. T and O are true HIT labels, both preserve the same total HIT. Opposite endpoint choices (u,v)=(0,1),(1,0) are permutations and invert trivially. Constant choices u=v are legal, preserve ordinary H/M and add no conditional source information. If such a choice makes a weak output absent, omit it from the weak likelihood, never divide by its probability. For any nonpermutation K there exists a weak HIT output y with K(y|T)>0 and K(y|O)>0, called an ambiguous output below.

## 2. Exact finite-history likelihood and strictness condition for any embedded weak policy

Consider any actual causal weak-record policy of finite horizon n≥1 (or a common deterministic cap n with stopping based on its own recorded history). At each paid incident the fresh registered pose is chosen by a specified common action kernel measurable in the weak history: earlier recorded poses including misses, weak marks, and any recorded independent algorithmic randomization. Stopping when used is also on that history. True photons are fresh conditional on the actual pose and hypothesis, not repeated measurements of a photon or frame-shared hidden state. The richer protocol can simulate the weak policy exactly: choose the same conditional action, acquire the actual full-range mark X_i, use a fresh K coin to make Y_i, feed Y_i and the same recorded pose to the weak policy, and retain the actual X_i as additional information. Every actual paid occurrence produces one full mark, and the simulated weak label has exactly the law the weak acquisition would generate. All recorded choices including MISS poses coincide in distribution with the weak protocol. Any separate reference budget has to be the same actual paid kernel across the worlds to be ancillary here; none is needed in this known model.

Let ℑ_Y denote the complete weak transcript and ℑ_{XY} its augmentation by the full marks. We compare the two **optimal Bayes estimators for this same embedded acquisition policy**, not two arbitrary decisions. Their risks satisfy the exact conditional-variance identity

B_Y−B_{XY}= E Var(E[g_w | ℑ_{XY}] | ℑ_Y) ≥ 0.                 (1)

Equality is iff the richer posterior mean of the scalar g is measurable in the weak transcript. To characterize strictness, define positive full one-step likelihood ratios ℓ_c(p)=q_{+,c}(p)/q_{-,c}(p). The richer joint posterior odds (given all actual poses, full and garbled marks, and the recorded weak-policy randomization) are

prior odds × ∏_{i=1}^N ℓ_{X_i}(p_i).

Indeed the action and stopping kernels are common conditional on the **weak** history; the independent garbling kernels are identical across worlds. They cancel in the rich likelihood ratio, leaving the actual full-mark probabilities. This does not claim cancellation for a different policy using the ungarbled labels to choose its actions.

More exactly, for weak transcripts outside a null set, conditional on that realized weak history (poses p_i, marks y_i, common choices and stop), the compatible full histories have coordinatewise support

S(y_i)={c∈{T,O,M}:K(y_i|c)>0} .

Every combination in the finite product ∏_i S(y_i) has strictly positive conditional probability. To verify this even when poses are continuously randomized, expand the actual sequential conditional law: for each fixed full-mark sequence the conditional weight along a weak path is a product ∏_i q_{w,c_i}(p_i) K(y_i|c_i) times the same action/stopping path kernels. These path kernels depend only on the fixed observed weak history, not on any compatible hidden c_i. Sum over full histories and condition: within each world, the conditional probabilities on the coordinatewise finite sets are proportional to q_{w,c_i}(p_i)K(y_i|c_i), with positive normalizers and product structure. The prior mixture keeps every such combination positive. One can obtain this directly by conditional densities against the common weak action path kernels, or by regular conditional probabilities on the Borel pose space; absent weak outcomes are outside the realized support and never conditioned on. The argument applies to the stopped length N as the actual stopping rule is also on that path.

Since ξ is positive and g_+≠g_-, the scalar posterior mean is a strictly monotone function (possibly decreasing with target order) of positive finite likelihood product. That product is constant over ∏_i S(y_i) iff for every i the one-step likelihood ratio is constant on S(y_i): if it differed at one coordinate, fix all the other positive coordinates and the two products differ. Consequently the exact finite-history equality criterion is

B_Y=B_{XY} iff almost every weak transcript has, at every recorded i, ℓ_c(p_i) constant for c∈S(y_i).                  (2)

MISS has only one possible full preimage. A nonambiguous HIT output also has only one. For an ambiguous output, the only two possible preimages are T,O. Because actual q_{w,T},q_{w,O}>0, the condition ℓ_T(p)=ℓ_O(p) is equivalent, by cross multiplication, to

d(p):=q_{+,T}(p)/J_+(p)−q_{-,T}(p)/J_-(p)=0.                     (3)

It is the conditional-HIT tag contrast, not merely the raw tagged probability difference. Hence for any nonpermutation direct affine code, (1) is strict exactly if a positive-probability weak history contains an ambiguous output at a pose with d(p)≠0. Equivalently it is strict iff the embedded weak policy uses at least one pose with d(p)≠0 with positive probability under the prior. For the equivalence, the latter event is a finite union of possible paid steps; conditional on the prior weak history where such an informative pose is actually selected before stopping, the designated ambiguous output has strictly positive conditional probability (a positive combination of the full T and O probabilities). Conversely if informative poses are a.s. never used, (2) holds. This does not require a lower bound on the contrast, just strict positivity and a finite number of actual trials.

In particular at **a single fixed repeated actual pose p** and exactly any finite n≥1:
- Every nonpermutation h_{u,v} has strictly larger optimal pair Bayes MSE than the full-range mark iff d(p)≠0.
- If d(p)=0, the two observed full HIT-label probabilities conditional on HIT are the same known probability across both worlds. Therefore weak and full are equivalent for this two-hypothesis fixed-pose problem: drop weak label to ordinary H/M, then independently regenerate the actual full label on HIT with that one common conditional probability, preserving MISS. Product repetition gives exact two-way Blackwell equivalence in that pair experiment at any n. More generally a history-controlled experiment using exclusively such uninformative poses can perform the required common re-labeling separately at each pose; this is not equivalence for arbitrary unknown sources, other poses or masks.

If d(p)≠0, strict Bayes risk inequality for this one nondegenerate prior and scalar squared loss alone rules out a reverse source-independent simulation of the full repeated-pose record by the weak repeated-pose record. It is not necessary to make asymptotic likelihood or KL claims. Nor does the result compare repeated-pose to a different adaptive experiment with more exposures or a changed physical action constraint.

## 3. Strict optimum over actual adaptive policies for a known contact pair, under compact allowed menu

For a stronger finite-horizon conclusion impose a **fixed compact actual permitted pose set** X containing a nonempty open patch. It must be compact as an allowed set, not only have a compact closure with forbidden boundary poses. For fixed actual pupil state and the two known hypotheses, the category probabilities are continuous in p by normalized intensity and bounded square convolution; on this compact set full categories have a common positive floor. Under any fixed affine K each nonempty weak category is also continuous and uniformly positive: it is a nonzero nonnegative combination of the positive full categories. Drop only categories identically absent due to the common K. All posterior denominators for remaining marks stay positive for all priors in [0,1].

For either experiment and finite n, the optimal causal Bayes MSE is attained. In fact for the current prior ξ, final risk with zero remaining shots is V_0(ξ)=Δ²ξ(1−ξ). If q_{w,c} denotes the actual category probabilities of that experiment, define

V_{k+1}(ξ)=min_{p∈X} ∑_c [ξ q_{+,c}(p)+(1−ξ)q_{-,c}(p)]
 · V_k( ξ q_{+,c}(p)/[ξ q_{+,c}(p)+(1−ξ)q_{-,c}(p)] ).

Induction gives continuous integrands and continuous V_k on the compact prior domain; minimum is attained on the actual compact X and is continuous (uniform continuity on the compact product suffices). Conditioning at each step proves this recursion lower-bounds all causal randomized policies, since conditional randomization cannot beat the displayed minimum. For any fixed initial prior and horizon there is an optimal deterministic finite mark tree by choosing one minimizer for each reachable history, so no unproved measurable-selection assertion is needed. Earlier stopping cannot improve the optimum versus exactly n opportunities; subsequent actual marks can always be ignored. This is a pure finite known-pair decision construction, not a computed policy.

Now specialize to the known contact ρ_c=1/3 and any fixed admitted two-source exact ordinary alias with different selected scalar spin/shear as in the accepted phase-core touching theorem on [1,3]. All actual ordinary J_w(p) agree. By the matching tag signed central average and true open-patch spatial analyticity, the actual matching tag must differ somewhere in every permitted nonempty open patch; otherwise the selected covariance would agree (see the independent exact tagged-germ proof). With the affine relation s³/54=(1/54)+(26/54)h_S, this yields at least one actual allowed pose with d(p)≠0 for the full-range mask. No [1,2] R40 numerical contrast is imported.

If u≠v and K is nonpermutation, some such informative pose is also informative in the weaker experiment because its conditional HIT contrast is (v−u)d(p). Acquiring one trial there (and ignoring any later trials) gives a strict Bayes variance reduction relative to Δ²ξ(1−ξ). Thus the attained n-shot **weak optimum** for every finite n≥1 has strictly less than this prior MSE. A weak policy at contact that almost surely never chooses a pose with d(p)≠0 cannot achieve any reduction: all its actual HIT, MISS and conditional tag probabilities agree between the worlds along those histories, so the posterior remains the prior by the same sequential likelihood chain. The weak optimum must therefore use an informative pose with positive probability. Embed that optimal weak policy in the full-range experiment as in §2. Its retained full marks produce strictly smaller Bayes MSE by (2). The true optimal full-range causal Bayes risk can only be smaller than or equal to this embedded full-policy risk.

If u=v the weak experiment is ordinary plus independent HIT labeling and has exactly the prior Bayes MSE at contact; one informative full-range trial gives strict decrease, again for any finite n≥1.

It follows that at the fixed true normalized pupil and contact pair with actual compact allowed X as declared, every fixed finite n≥1 and positive known-pair prior obey

B^*_{S,n}(ξ,ρ_c) < B^*_{u,v,n}(ξ,ρ_c)

for each direct affine K other than the identity/swap; all actual caps n including misses are equal. This **strict optimum** conclusion uses weak-policy attainment and the existence of an informative weak pose at contact (constant-mask case separated), not just fixed-pose strictness. For a mere bounded noncompact allowed menu we have the fixed-pose and embedded-policy strictness criteria above, but strict separation of the two infima is not asserted without attainment or another uniform-gap argument.

Keep the *same fixed two physical sources* and their targets as the known ρ approaches contact from below in a compact neighborhood of ρ_c. All actual category probabilities are jointly continuous in p,ρ by the true normalized compact-support transfer, including the moving clipped inner edge. On these compact sets the same positive category floors apply (remove only globally absent weak outcomes). The Bellman continuity proof above now applies jointly in ξ,ρ. Therefore for each fixed finite n, fixed pair/prior and fixed K the strict optimal contact Bayes inequality persists for all sufficiently small positive e=ρ_c−ρ known, in a neighborhood whose size may depend on n, the prior, K and the pair. No numerical width is supplied. At arbitrary subcritical states the general policy equality criterion (2) remains valid, but strictness of optimal causal policies is not inferred merely from existence of a tag-informative pose, since the best weak policy could exploit ordinary capture differences elsewhere.

## 4. Limits and status

This result is a finite-n yes/no strictness and equivalence statement for a fixed known two-hypothesis decision problem. Equation (1) compares actual optimal Bayes posterior means for the same embedded policy, including the actual garbled history, not a raw score and not a hypothetical sequence with new independent tag photons. The earlier exact one-incidence conditional-HIT MSE-gain contraction k(u,v) does **not** iterate as a multiplicative n-shot Bayes risk/MSE gain factor; posterior distributions, selected poses and ordinary-vs-tag effects differ once distinct optimal policies run. No uniform positive risk gap over n, source pairs, priors, mask parameters or near-contact e, and no global dominance relative to arbitrary nondirect masks, arbitrary physical settings, point-dependent phase, source ensemble estimation or real hardware is claimed. At equal admitted n the full record is richer by category only. No practical read, throughput or cost inference; no execution.

Proof inputs and context: optics_quadrature_core_direct_full_range_tag_one_incidence_incremental_Bayes_information_contraction_20261223.md (separate single-event calculation, independently reviewed); optics_fixed_quadrature_core_exact_cubic_support_threshold_simple_vector_and_touching_alias_20261223.md and accepted independent reviews (actual contact pair existence); optics_phase_core_two_clear_sum_actual_matching_tag_fixed_iid_adaptive_subpower_transfer_20261223.md and math/physical independent reviews (exact matching signed germ on same [1,3] model). This finite-history criterion and compact-menu optimal-pair corollary require their own independent review. No previous finite broad-prior rate or numerical risk constants are used.
