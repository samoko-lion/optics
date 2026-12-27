> Independent mathematical PASS for known two-hypothesis prior and one actual true incidence only; not multishot RMSE factor or device ranking.

# Full-range direct cubic tag in the phase-core model: exact one-incidence Bayes value beyond ordinary HIT/MISS

**New narrow analytical statement for independent review.** This compares the optimal squared-loss decision for a *known two-hypothesis* problem, not a frozen raw linear score, a universal shear estimator, sample complexity, practical error budget or instrument. No computation or optical test.

## 1. Same actual physical and categorical model

Use the calibrated normalized quadrature-core amplitude D_1+iβ D_ρ, fixed known β>0 and ρ∈(0,1), exact two-clear-sum transfer

H_{β,ρ}(y)=[H_c(y)+β²ρ² H_c(y/ρ)]/(1+β²ρ²).

Known band s∈[1,3], q(s)=1/2, zero displacement, same actual square, same true admitted plane and source target τ=s³/10 as the broad matched-incidence comparison. At each permitted registered pose p, J_s^w(p) is the actual capture probability of candidate source w∈{+,−}, known in this two-hypothesis decision problem. Both have unit conditional source normalization, common compact support and the common calibrated normalized pupil. For each world define J_w=∫ J_s^w q ds. The ordinary mark H is true HIT or MISS, with law Ber(J_w). A legal one-label color-only calibrated conditional-HIT mask h gives actual exhaustive probabilities

T_w(h)=∫h(s)J_s^w q ds,   O_w(h)=J_w−T_w(h),   M_w=1−J_w.

One actual trial gives just one mark; known spectral tag does not change the spatial kernel or create another measurement. The estimator sees the chosen pose, known mask and outcome, including true MISS. No unknown gain, source-dependent optics, spectral labels on MISS or conditional-on-capture count is introduced.

The full-range direct cubic mask is h_S(s)=(s³−1)/26. Other masks in the legal direct affine recovery family are h_{u,v}=u+(v−u)h_S for u,v∈[0,1]; if u=v that constant tag gives no conditional source information. With u≠v, τ=1/10+(26/10)h_S is an exact affine combination of the ordinary and tagged rows using the known inverse affine mask transform. This is the same direct family as the independently reviewed hard-annulus direct-row claim, but the actual normalized optical operator here is the quadrature-core sum; no equality of real optical fields between different pupils is asserted.

The earlier matching (half-maximal proportional) mask h=s³/54 has (u,v)=(1/54,1/2). The maximal proportional mask h_*=s³/27 has (u,v)=(1/27,1). Full-range h_S has known prewindow mass 9/26 on this spectrum; the preceding two proportional tags have masses 5/27 and 10/27. The words 'full-range' refer to the full legal probability span, not spectral or spatial resolving hardware. At any known pose the law of h_{u,v} can be obtained from the full-range mark by keeping a tagged HIT tagged with probability v and marking another HIT tagged with probability u, preserving MISS exactly. This source-independent garbling works at every actual pose and thus the same-n Blackwell implication remains valid under ordinary common adaptive selections. Our new quantitative claim below is strictly one-incidence decision value, not another Blackwell-order classification.

## 2. Exact conditional squared-loss Bayes gain of a single new tag, including different ordinary HIT rates

Fix any nondegenerate current prior Pr(w=+)=ξ∈(0,1) on the two known sources, and a real scalar selected target g_w with gap Δ_g=|g_+−g_-|>0. Under selected intrinsic-isotropy these can be the scalar aligned physical reduced shears (or any fixed component with distinct values). All optics and pair laws are assumed known; only w is hidden. Squared-loss Bayes risks are **MSE**, not their square roots. Let B_H be the minimum prior average MSE after just the ordinary binary mark. Let B_h be the minimum MSE after the actual richer categorical mark h, at the same one predeclared actual pose and same one incidence.

The richer mark includes H, so conditional variance decomposition gives

D_h := B_H−B_h = E[ Var(E[g_w | richer mark] | H) ].

This measures only the additional value of the tag beyond the ordinary observation. In particular it does not count information conveyed by overall capture or ordinary MISS as a benefit of tagging. Conditional on MISS the additional variance is zero. Write j=ξ J_+ +(1−ξ)J_- for the unconditional HIT probability under the prior, and ω=ξ J_+/j for its two-source posterior Pr(+|HIT). For the full-range code define

p_w=T_w(h_S)/J_w,    a=ω p_+ +(1−ω)p_- .

All these quantities have their actual conditional-HIT meaning in this proof; the acquisition still counts all true trials, including MISS. In the stated compact physical model J_±>0, true MISS also positive; nontrivial full-spectrum q and positive per-color square capture give 0<p_w<1. Specifically the actual square-capture point floor on a fixed compact source/pose/parameter range follows from nonzero analytic nonnegative intensity and compact continuity, and its integrals against h_S and (1−h_S) have strictly positive spectral masses. Therefore no endpoint support issue is created even though h_S reaches 0 and 1 at the band endpoints. A model with J_w=0 or degenerate prior can instead be treated separately by zero conditional gain; no such degeneracy is needed here.

Condition on HIT. Let C=1 if its label is T, zero for O. Conditional on the prior state w, C is Bernoulli(p_w), so Var(C|HIT)=a(1−a). The covariance of g_w and C given HIT has absolute value Δ_g ω(1−ω)|p_+−p_-|. Because C is binary, E[g_w|C,HIT] is exactly an affine function of C, with linear coefficient Cov(g_w,C|HIT)/Var(C|HIT). It follows by its conditional variance that

D_S = j Δ_g² ω²(1−ω)² (p_+−p_-)²/[a(1−a)].             (1)

This is the exact optimal Bayes MSE improvement per **true incidence**, with the factor j, not the improvement per successful label or per retained hit. For the affine derivative mask h'=h_{u,v}, both conditional HIT rates transform by the same u+(v−u)p_w, since T_w(h')=uJ_w+(v−u)T_w(h_S). Set w=v−u (scalar coefficient, not the source-world index). Neither j nor the conditional posterior ω changes, because ordinary capture is identical across the two label designs in each world. The transformed conditional tag marginal is a'=u+wa and contrast w(p_+−p_-). Thus, whenever D_S>0 and h' is nonconstant,

D_{h'}/D_S = w² a(1−a)/[a'(1−a')].                         (2)

If D_S=0 both gains vanish. For degenerate constant h' the extra gain is zero even where a'=0 or 1. The formula is valid even when J_+≠J_-, so at subcritical near contact the ordinary binary information is correctly removed before the tag value comparison. At exact contact on an ordinary-alias pair, J_+=J_- and ordinary H provides no hypothesis information; then B_H is simply the prior target variance.

This exact calculation can also be applied to any common conditional prior at the start of a fresh incident, if it is truly the same history-law state for the comparison. It does not equate the posterior states reached after different protocols.

## 3. Sharp Bernoulli-channel contraction for the extra gain

Let 0<a<1. With z=a/(1−a)>0, the ratio (2) is

w² z / [(u+vz)((1−u)+(1−v)z)] .

Divide denominator by z. Its constant cross terms are u(1−v)+v(1−u), while the two positive terms u(1−u)/z + v(1−v)z are at least 2√[u(1−u)v(1−v)] by AM-GM. The denominator is therefore no smaller than

(√[v(1−u)] + √[u(1−v)])².

If u≠v, this is positive, and w=v−u equals v(1−u)−u(1−v). Cancelling the difference of squares gives the exact uniform bound

D_{h'}/D_S ≤ k(u,v) := (√[v(1−u)] − √[u(1−v)])².    (3)

For interior u,v equality in the optimization over a is attained at z=√[u(1−u)/(v(1−v))]; when an endpoint makes an AM-GM term zero, take the appropriate one-sided odds limit (for opposite permutation endpoints the ratio is identically one). Thus k is the sharp algebraic constant over unrestricted Bernoulli input marginals, not necessarily attained in the physically admitted fixed pair/pose class. Simply by the displayed square, k<1 unless (u,v) is (0,1) or (1,0), the identity/swap of the full range. When D_S>0, each other affine direct code loses a strictly positive amount of the additional Bayes MSE value. This is a property of optimal **one-event posterior squared-loss** performance, not just variance of a fixed affine reconstruction score.

The actual prior/pose-independent coefficient for h=s³/54 is

k(1/54,1/2) = (√53−1)²/108 = (54−2√53)/108 < 1/2.

For the maximal proportional h_*=s³/27 the coefficient is

k(1/27,1)=26/27.

In this narrow sense the half-maximal matching mask can retain at most that fraction (<1/2) of the available one-incidence extra MSE reduction of the full-range direct code, and even the maximal proportional code retains at most 26/27. These numbers are not RMSE reduction factors, Fisher-information constants for arbitrary source families, or finite-count efficiency ratios. If D_S is tiny then the absolute improvement can be tiny. In particular neither bound is a practical incidence comparison.

## 4. Strict actual phase-core example, rather than only an abstract probability triangle

At the known contact ρ=1/3, the actual independently reviewed broad phase-core contact theorem on [1,3] admits a fixed positive two-world ordinary-alias pair with distinct true cubic target and no source-dependent reference fields. Use any such pair in the common selected-isotropy scalar spin submodel. This is not the special [1,2] explicit R40 contrast and no numerical gap is transferred.

For that actual pair, some permitted pose p in any nonempty open patch has different matching tag raw probability. Indeed if the matching tag field agreed on the open patch, compact-frequency spatial analyticity would extend its equality, and near DC the known square multiplier is removable. Both signed analytic clear-sum germs, in their common signed source variable, have a known arithmetic average equal to the τ-weighted characteristic function times b_h. Thus matching tag equality would give the same selected first/second moments, contradictory to the actual target pair. With equal ordinary J on this pair, the matched tag difference is (26/54) times the full-range tag difference. Its conditional contrast p_+−p_-≠0, so D_S>0 for every prior ξ∈(0,1). Then the exact optimal single-shot Bayes MSE gains obey (1)–(3), with strict gain of full range over either proportional mask. This uses only the one actual same-kernel T/O/M law at that pose and the prior on the known pair.

The same strict statement persists at that fixed pose for sufficiently small known subcritical e=1/3−ρ on the **same fixed sources**, because actual ordinary/marked square probabilities are continuous in ρ (normalized true compact-support OTF, including the moving clipped inner edge) and their capture denominators stay positive. Formula (2) already incorporates the changed ordinary posterior. No numerical pose, d_T, j, prior optimization or required count has been qualified.

The result is about the direct affine target-recovery family only. A nondirect but full-law identifying mask may be incomparable; no claim of a global optimum over all optical or spectral designs follows. Blackwell simulation gives nonincrease of optimal Bayes risks with the full-range record even after many same-dose trials, but the sharp one-incidence contraction of *extra* MSE reduction must not be iterated into an n-shot multiplicative risk factor, since posteriors and policy actions differ. Real hardware cost/reads, passive synthesis, label uncertainty, actual reference budgets and broad minimax rates remain separate. No execution.
