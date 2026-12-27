**Archive status 2026-12-24: independent mathematics and physical-scope reviews PASS in the stated model.** Historical candidate wording retained. No empirical calibration, practical dose or unrestricted converse.

The later fixed-geometry actual raw iid grid composition is SCIENCE_HARD_ANNULUS_QA_BANG_MODULUS_ACTUAL_IID_GRID_CONFIDENCE.md; the present donor remains a conditional discrepancy-to-target modulus.

# Explicit elementary Bang propagation and a conditional fixed-clear-branch modulus

**New bounded quantitative analytic candidate, pending independent review.** For a known fixed log-convex Denjoy–Carleman derivative cap, an elementary Bang-type level-crossing argument gives a discrete, potentially extremely weak but explicit real smallness propagation rule. Apply it to the actual physically clipped clear branch differences of the accepted quasianalytic isolated-endpoint theorem, conditional on an upper bound for their **actual separated clear-sum discrepancy** over fixed endpoint neighborhoods. This is not a finite-count transfer, evaluated rate constant, arbitrary shrinking geometry, all smooth classes, hardware or execution.

## 1. Quantitative scalar propagation with known actual derivative convention

Let I=[a,b] be a fixed nonempty real interval, f a real or complex C^∞ function whose derivatives extend to I, with

        sup_I |f^(j)| ≤ M_j,  j=0,1,…,

where M_j>0 is a known log-convex derivative-cap sequence and μ_j=M_j/M_(j−1) is therefore nondecreasing. Assume Σ_{j≥1}1/μ_j=∞. In the accepted Denjoy–Carleman convention one takes M_j=C R^j W_j with fixed known C,R>0 and W_j=j! m_j the common log-convex derivative weight, nondecreasing normalized m_j, and divergent Σ W_(j−1)/W_j. Then μ_j=R W_j/W_(j−1) and the divergence is preserved. All quantities below use the **derivative** cap M_j, not normalized Taylor-coefficient weights.

Define the nonnegative normalized jet envelope

         B_f(x)=sup_{j≥0}|f^(j)(x)|/(e^j M_j) ≤1.

It is continuous, since the individual terms are continuous and the tails uniformly bounded by e^(-j), allowing uniform approximation by finite maxima.

For integer q≥1 and x,x+h∈I, finite Taylor expansion of f^(j) through order q−j−1 for j<q, with true derivative remainder M_q |h|^(q−j)/(q−j)!, gives after normalization

 |f^(j)(x+h)|/(e^j M_j)
 ≤ B_f(x) Σ_{k=0}^{q−j−1} (e μ_q |h|)^k/k!
       + e^(−q)(e μ_q |h|)^(q−j)/(q−j)!.

Here M_(j+k)/M_j≤μ_q^k by log-convexity for j+k≤q, and the last term follows from M_q/M_j≤μ_q^(q−j) and e^(−j)=e^(−q)e^(q−j). The actual segment is inside I; complex f is allowed by triangle applied to the integral Taylor remainder. For j≥q, the normalized derivative is at most e^(−q) by its cap. Taking the supremum proves the elementary Bang inequality

          B_f(x+h) ≤ max{B_f(x),e^(−q)} exp(e μ_q |h|).      (1)

No holomorphic interpolation or infinite Taylor expansion used.

**Level crossing.** Suppose B_f(x₀)≤e^(−N) and some x₁∈I has B_f(x₁)>e^(−p) for integers N>p≥1. Along the straight traveled segment from x₀ to x₁, continuity gives sequential first crossings of the levels e^(−N), e^(−(N−1)), …, e^(−p). Use the first arrival at a level after the preceding first arrival; these exist since the final value is higher. Consecutive crossing positions x_k (level e^(−k)) and x_(k−1) satisfy by (1) with q=k

        e^(−(k−1)) ≤ e^(−k) exp(e μ_k |x_(k−1)−x_k|),

so their distance is at least 1/(e μ_k). These successive segments are disjoint pieces of the traveled monotone segment, regardless of any dips of B_f between levels. Summing yields

           |x₁−x₀| ≥ (1/e) Σ_{k=p+1}^N 1/μ_k.              (2)

Consequently if the sum strictly exceeds e |I|, such an x₁ cannot occur. Divergence of the sum guarantees a finite N>p for each desired p and fixed I. This is a quantitative real propagation rule, not an assertion that a quasianalytic Taylor series converges.

**From ordinary small values to a small jet.** Suppose [x₀,x₀+r]⊂I with r>0 and |f|≤δ on this subinterval. For integer 1≤j<N and any h>0 with j h≤r, the repeated integral formula for forward finite differences gives

 |f^(j)(x₀)| ≤ 2^j δ/h^j + j h M_(j+1).

Indeed Δ_h^j f/h^j is the average of f^(j) on x₀+hΣ_{l=1}^j v_l, v_l∈[0,1]; the derivative's Lipschitz cap M_(j+1) controls its deviation from f^(j)(x₀). The binomial difference has absolute bound 2^jδ. Choose explicitly

 h_j=min{r/j, e^(j−N) M_j/(2j M_(j+1))},
 δ_N=min{ e^(−N) M_0, min_{1≤j<N} [e^(j−N) M_j h_j^j/2^(j+1)] }.

For N=1 take the minimum only over the first term. Every threshold is positive and uses known caps. If δ≤δ_N, then both finite difference terms together are ≤e^(j−N)M_j, while j=0 follows from the first cap and j≥N from the derivative envelope alone. Thus B_f(x₀)≤e^(−N).

Combining: for each integer p≥1 choose any N(p)>p with Σ_{k=p+1}^{N(p)}1/μ_k>e |I|, then define the above δ_{N(p)} from r. Whenever δ≤δ_{N(p)}, the actual condition is

           sup_{x∈I} B_f(x)≤e^(−p),
           sup_{x∈I}|f^(j)(x)|≤ e^(j−p)M_j for every j.

This yields a known discrete modulus φ_{M,I,r}(δ) for the jet envelope by taking the infimum of 1 and all e^(−p) whose threshold condition is met. It is nondecreasing in δ and tends to zero as δ↓0, since each fixed p has a strictly positive threshold. At δ=0 all p are available. The value modulus is ω_{M,I,r}(δ)=M_0 φ_{M,I,r}(δ). The thresholds may be extremely small, especially for slowly divergent reciprocal-ratio sums, but are specified rather than a bare compactness assertion. This is an elementary proof of the required propagation estimate; no external theorem about numeric rates or inequalities is invoked.

## 2. Actual quasianalytic clear branch cap convention

Use the accepted exact hard-annular isolated clear endpoints theorem `optics_hard_annulus_disjoint_windows_isolated_clear_endpoints_quasianalytic_Denjoy_Carleman_effective_source_exact_identification_20261223.md` and fixed common effective weighted-difference derivative-envelope prior. Known normalized pupil, full fixed selected intervals with strict disjointness, known q, same actual source support, registered square and target prewindow masses, no displacement. Fix two admitted actual worlds and real unit ray. Let the genuine **physical clipped** separated clear-sum difference (not individually observed components) be

        S_diff(t)=Σ_(i,γ) a_γ Y_(i,γ)(t),      a_1=1,a_ρ=ρ²,
        Y_(i,γ)(t)=∫_(B_i) H_c(ts/γ) E_i(s,t) ds,
        E_i(s,t)=∫ e^(−it e·x) q(s)d(μ_s^(1)−μ_s^(2))(x).

It is the actual mathematical clear component of the hard-annular union pose law produced by clear/cross separation; we make a **conditional discrepancy hypothesis on S_diff** here, not an extra observed clear field.

For any fixed compact interval inside one open status of a branch (fully active, partially active, or extinct), the accepted composition/weighted integration proof gives a uniform scalar cap of the form C_loc R_loc^n W_n on all real derivatives. In the partial case, use the validated moving cutoff split within a compact interior s interval and formula δ(t)^(5/2)∫_0^1 v^(3/2) A(δv)E(g_v(t),t)dv. The common effective-source cap and known analytic parameter maps on fixed compact t neighborhoods give the constants by its explicit finite-jet closure bounds. A finite cover of a fixed compact t interval permits the maximum of finitely many C_loc,R_loc. On the fully active region, a fixed compact neighborhood away from its activation edge has ordinary analytic derivative cap, which fits the W_n envelope since m_n≥1. Even at t=0 the active analytic germ admits such a cap on the fixed compact central interval. Extinct zero terms harmless. Finite sums of other branches on neighborhoods where all their endpoints are avoided likewise admit caps of this form. One must supply or bound these finite local constants from the known geometry/source prior to evaluate a numerical modulus; no favorable values are invented here. The following conditional modulus uses any such **certified fixed** caps, and their sequences are log-convex with divergent reciprocal ratios as above.

## 3. Fixed path from an isolated target branch's extinction to its signed DC moments

Choose one target branch Y=Y_(i,γ), with both endpoints α=γ/u_i and β=γ/l_i distinct from every other clear branch endpoint; a=a_γ>0. All geometry fixed. Choose η>0 small enough that α−2η>0, α+2η<β−2η, and both real neighborhoods I_α=[α−2η,α+2η], I_β=[β−2η,β+2η] avoid all other branch endpoints. Set the fixed partial interior I_P=[α+η,β−η] and active compact I_A=[0,α−η], with its active analytic germ at zero.

Define B_α, B_β on their endpoint neighborhoods as the same negative scaled sum of the *other* physical branch differences, B=−a^(−1)Σ_other a_other Y_other, each restricted to the relevant interval. Each has its own fixed quasianalytic cap M^α,M^β since all other endpoint statuses are strict there. Y itself has fixed caps M^P on the partial compact and M^A on the active compact by §2. Suppose the actual separated clear-sum difference satisfies |S_diff|≤δ on the two fixed endpoint neighborhoods (a stronger uniform such bound over all target t is of course sufficient). Algebraically throughout those neighborhoods

                         Y = B + S_diff/a.

This approximate relation comes from the true physical summed-clears model, not from observing an individual branch.

- At I_β, Y is physically zero on [β+η,β+2η], so |B_β|≤δ/a there. Use §1 propagation from that small-value interval across the entire I_β. Write ω_β for its explicit value modulus with known r=η and cap M^β. Then Y is bounded by u_β=δ/a+ω_β(δ/a) on the partial-side interval [β−2η,β−η].
- That interval lies within fixed connected I_P. Propagate Y itself using cap M^P and the same length-r starting interval across I_P, to obtain |Y|≤u_P=ω_P(u_β), in particular on [α+η,α+2η].
- On the latter interval B_α differs from Y by at most δ/a. Propagate B_α across I_α with its own cap and initial length η to obtain |Y|≤u_α=δ/a+ω_α(u_P+δ/a) on the all-active interval [α−2η,α−η].
- That interval is in I_A. Propagate the analytic all-active branch on I_A with its known derivative cap M^A and that length-η starting interval. At DC this bounds its signed positive analytic germ Y^+ derivatives by

                    |(Y^+)^(j)(0)| ≤ e^j M^A_j φ_A(u_α).

Here φ_A is the explicit jet modulus of §1 for I_A,r=η. All u quantities and φ_A(u_α) tend to zero as δ↓0, with explicit staircase thresholds from the fixed caps and path lengths. No local analyticity of the partially clipped branch is assumed (indeed a genuine nonanalytic quasianalytic contrast was previously demonstrated).

To obtain the negative optical germ, either repeat with the reflected actual ray or use reality of the signed measures and real coefficients of P: near DC, Y^−(t)=overline{Y^+(−bar t)}. This identity is only a relation between the properly signed analytic germs; their arithmetic average still uses the same E_i(s,t) at the same t and P(z)+P(−z)=2 to yield the actual group's aggregate signed source difference. Their derivative magnitudes obey the same bound. Thus for j=1,2 the difference of each unnormalized group directional raw moment is at most e^j M^A_j φ_A(u_α). Divide by fixed known positive m_i and use finite ray polarization and one centering with compact spatial support to obtain a covariance discrepancy modulus. Repeating across each group's isolated endpoint branch gives a **conditional quantitative modulus** in terms of the actual separated clear-sum discrepancy δ and the fixed interval derivative caps. All constants and finite intervals remain in the permitted status domains; no analytic transport across the branch's own physical endpoint.

## 4. Scope

This is an explicit known-cap real quasianalytic propagation rule and its conditional fixed-geometry optical application—not a fast algebraic or subpower bound substituted for compactness. The reciprocal-ratio sums and finite-difference thresholds may be extremely unfavorable for the selected W_n; no numerical size was evaluated. The proof accounts for the actual physical partial branch statuses, not generic analytic interpolation applied to a nonanalytic output. It assumes certified common uniform derivative envelopes, not just pair-dependent local exact identity conditions.

The discrepancy hypothesis here is on the mathematically separated **actual** clear-sum field. To turn this into a finite noisy result from only actual bounded real union-HIT poses, one would also need an explicit bound from that actual raw pose discrepancy/statistics to the separated clear-sum comparison on the specified endpoint neighborhoods, including all necessary known-aperture reserves and mass/normalization factors. The separate geometric-height clear-component theorem suggests a possible route, but no such composed raw-count rate is asserted in this note. Compactness qualitative iid consistency of the fixed common quasianalytic prior remains independently established. No arbitrary smoothness, unknown spectral/color law or optical calibration, closing endpoints, varying envelope, full-law rank converse, practical dose, physical experiment or execution.
