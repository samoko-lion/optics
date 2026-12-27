# Analytic versus finite-step spectral tagging: exact information costs in broadband annular imaging

**Stand-alone author companion theorem introduction and proof-navigation draft.** The v231 integrated analytic case-cover now has independent hostile mathematical and physical-scope PASS. This draft is complementary to the accepted v215 deterministic finite-step theorem and the revised v223 core manuscript; it does not replace that manuscript, supply alternative unreviewed proof, or certify publication priority. No numerical or optical work was performed.

**v233 scope update:** the separate nonexceptional closed-neighborhood analytic exact-clear-contact subcase now has dual PASS using higher endpoint jets, but the larger-contact analytic-class minimum remains open. See SCIENCE_HARD_ANNULUS_NONEXCEPTIONAL_ANALYTIC_EXACT_CLEAR_CONTACT_HIGHER_ENDPOINT_JETS.md.

## Abstract

We compare two classes of ideal spectral labels for exact recovery of incident spectral moments in a fixed calibrated hard-annular broadband imaging model with arbitrary unknown compact joint spectral–spatial source probability. Each spectral mark is routed only conditional on physical capture and uses the original spatial kernel. The complete ordinary mean field identifies the cubic and logarithmic spectral moments under two independent strict support-separation guards. Let \(W=\log(S/L)\) be the logarithmic reciprocal-cutoff extent, \(d=-\log\rho\) the clear shift, and \(b=\log[(1+\rho)/(1-\rho)]\) the cross-overlap shift. For tags real analytic on the connected spectral interior, the exact minimum number of added labels jointly identifying these two scalars is zero below \(\min(d,b)\), one between the two thresholds (including the smaller contact), and two strictly above \(\max(d,b)\). The minimum at the larger contact remains open between one and two. The strict lower covers each fixed analytic tag by actual positive equal-category-law aliases, using independent analytic multiplier rows or an exhaustive exceptional-ratio case partition. In contrast, deterministic finite-step routing has an exact binary threshold \(d+\min(d,b)\) and a universal three-color construction. The two classes can consequently have different minimum label counts in either direction. These are exact-law comparisons of ideal encoding classes, not a cost model or a theorem for unrestricted measurable masks.

## 1. Why analyticity changes the question

A fixed broadband optical mean field may determine some pure incident spectral moments and not others. An abstract same-kernel spectral label can add information without changing the physical monochromatic capture map. There are different mathematical restrictions on that label. A deterministic partition may have sharp wavelength seams and be nonconstant only by changes between intervals. A real-analytic route on a connected spectral interior is generally graded, and a nonconstant discontinuous finite step is not analytic there. These are incomparable restrictions, not different levels of smoothness in one nested design class.

The accepted deterministic theorem gives a sharp information count by interval support geometry and actual positive local aliases. The accepted analytic theorem instead uses the algebraic structure of a known analytic mask times a four-dimensional candidate optical row space, and exhausts the exceptional ratio cases by independent actual full-category null constructions. Comparing the exact minima is a way to distinguish what the optical law encodes from what the imposed mask class permits. Neither result prescribes how an actual filter should be built, or how close a finite measured field must be to its ideal mean.

## 2. Exact calibrated comparison chart

Fix one known normalized hard-annular pupil with \(0<\rho<1\), calibrated positive compact nondegenerate reciprocal cutoff bracket \([L,S]\), true unit admitted gain, zero chromatic displacement, registered native square and fixed compact spatial support \(K\) with nonempty interior. The source law is an arbitrary unknown positive unit joint probability \(P(ds,dx)\) on \([L,S]\times K\), with arbitrary spectral marginal (including atoms) and arbitrary color–position dependence. Independently known spectrum, arbitrary unknown pupil, or a fixed calibrated color fraction is not assumed.

For \(m\) added known masks \(h_j\), each legal, nonnegative and \(\sum_j h_j\le1\) pointwise, a true incident opportunity gives exactly one of the added tagged HITs, ordinary residual HIT, or pooled true MISS. If \(Q(s,x;p)\) is the calibrated actual capture probability at pose \(p\), each tag mean is \(\int h_j Q\,dP\), residual mean \(\int(1-\sum_j h_j)Q\,dP\), and MISS probability \(1-\int Q\,dP\). At each color, the spatial kernel is identical across routing categories, and no wavelength is observed on a MISS. The known complete actual category mean functions on a nonempty open real 2D pose patch are the data. The actual positive category submeasure has its true incident mass inferred from its exact field (global analytic pose identity and known square area/normalized PSF or pre-square DC), not independently measured wavelength counts or normalization by captured photons.

For known routing legal on the closed band, define the targets \(T_C=\int s^3dP\) and \(T_X=\int\log(s/s_{\rm ref})dP\) with fixed positive reference. Counts below mean added **ideal HIT labels**, not photon counts or additional independent exposures. Uniform identification means all admitted laws giving the same complete actual category means agree in the target pair.

### Theorem 1 (analytic class, accepted v231)

Allow each known probability mask to be real analytic on the **connected interior** \((L,S)\), with any specified legal Borel endpoint values. Let \(m_{\rm an}\) be the exact minimum number of added ideal labels for joint identification in that class. Put \(m_0=\min(d,b)\), \(M=\max(d,b)\). Then
\[
m_{\rm an}(W)=
\begin{cases}
0,&W<m_0,\\
1,&m_0\le W<M,\\
2,&W>M.
\end{cases}
\quad\text{and}\quad
1\le m_{\rm an}(M)\le2.
\tag{1}
\]
If \(d=b\) the middle interval is empty. The larger equality \(W=M\) remains open as a full analytic-class question (including the common-contact case). Below both thresholds the accepted ordinary scalar classifier supplies the pair; once either fails, its actual ordinary alias excludes zero added labels. At intermediate widths one direct matching analytic tag for the missing scalar suffices, retaining the ordinary other scalar via total HIT. Two universally legal analytic matching tags (e.g. half-normalized cubic and logarithmic response functions) suffice for any width. The strict upper branch in (1) is matched by the accepted exhaustive actual full-category one-mask lower: **for every fixed legal analytic h** there exists an admitted positive same-law pair with at least one target contrast. It is not one uniform pair for all h and not a size bound on the contrast.

### Theorem 2 (separate deterministic finite-step class, accepted v215)

When the known mask functions are mutually exclusive indicators of colors constant on finitely many nondegenerate spectral-log interval interiors, with each endpoint assigned once, let \(m_{\rm step}\) denote the minimum added labels for the same targets and model. The accepted exact result is
\[
m_{\rm step}(W)=
\begin{cases}
0,&W<m_0,\\
1,&m_0\le W<D,\\
2,&W\ge D,\qquad D=d+m_0 .
\end{cases}
\tag{2}
\]
Both equality boundaries move upward in this class. The proof uses actual local pure-scalar aliases and known-support finite deterministic stripe designs; it does not require analyticity of the assigned mask.

### Contrast: neither design class dominates the other

When \(M<D\), for every \(M<W<D\) a deterministic finite-step design has exact minimum one while every legal single connected-interior analytic tag fails, so the analytic minimum is two. At \(W=M\), equation (1) is open even though the deterministic minimum is one. Example: \(\rho=1/2\), \(d=\log2,b=\log3,D=\log4\), and \(S/L=7/2\). This band lies strictly beyond both ordinary thresholds but below the deterministic binary threshold. A geometric split into two subbrackets is an actual one-label deterministic solution; accepted v231 excludes every single analytic route on it.

When \(D<M\) (which can occur when \(b>2d\)), for \(D\le W<M\) the analytic minimum is one but the deterministic finite-step minimum is two. Example: \(\rho=3/4\), \(d=\log(4/3),b=\log7,D=\log(16/9)\), and \(S/L=2\). Then \(D<W<M\); ordinary log is known, a matching analytic cubic tag suffices, while the accepted finite-step binary lower rules out every one-label selector in that deterministic class. At \(D=M\), the two formulas agree away from their shared boundary and the analytic equality remains unresolved. These are direct symbolic comparisons of accepted formulas, not optical computations or new source aliases.

For the larger unrestricted model of arbitrary known measurable/graded same-kernel routes, (1) and (2) are not general lower bounds. Either successful class design may give a useful upper; in the wider both-missing region where no one-label construction is known, the exact unrestricted minimum remains **open between one and two**. Do not infer an arbitrary-mask theorem from either accepted class.

## 3. Reader proof navigation (accepted optical dependencies)

**Integrated reader theorem:** SCIENCE_HARD_ANNULUS_ANALYTIC_HIT_LABEL_EXACT_MINIMUM_STRICT_CASE_COVER.md, together with its _MATH_REVIEW.md and _PHYSICAL_REVIEW.md copies, under focused_shear/manuscript. Matching-tag upper physical-scope leaf: AUTHOR_ANALYTIC_MATCHING_HIT_LABEL_EXACT_UPPER_PHYSICAL_SCOPE.md. The complete integrated author donor (13,947 B), Redteam hostile integration review and Instrument physical branch-coverage review were read directly. Older conditional/pending author-header wording reflects seal time and is superseded by their dual PASS.

Read the baseline exact continuous scalar phase chart first, SCIENCE_HARD_ANNULUS_CONTINUOUS_PURE_SPECTRAL_EXACT_TWO_THRESHOLD_PHASE_CHART.md. It supplies actual ordinary positive aliases including both strict contact failures, and the available ordinary target rows. Then check the upper construction: any legal matching tag's inferred true mass is enough for its affine target, and summing actual HIT categories recovers the ordinary field. Two half-normalized matching analytic tags sum to at most one; endpoint atoms, including a zero residual probability at a spectral endpoint, are legal.

For the strict analytic obstruction, let \(V_4=\operatorname{span}\{1,s,s^3,\log(s/s_{\rm ref})\}\). Under strict \(W>M\) one may choose a closed **interior** subband retaining strict both overlap. Analytic dependence/independence on the connected interior persists there; the original legal endpoint values do not affect the ordinary bounded-density signed witnesses. This useful argument makes explicit that no extension across the original band endpoints is required. If \(V_4\cup hV_4\) is independent, the v217 cubic full-law alias applies. Otherwise a real relation \(hB=A\) with \(A,B\in V_4\), \(B\not\equiv0\), holds pointwise on interior, including zeros of \(B\). The constructions use multiplication by a common denominator or exact confluence, not unguarded division at zeros or replacement of the full \(s\)-weighted field by the scalar \(E[s]\).

Review the following **accepted** reader theorem leaves and their paired reviews in the order used in the case cover:

1. SCIENCE_HARD_ANNULUS_NONEXCEPTIONAL_ANALYTIC_SINGLE_MASK_CUBIC_CLEAR_OVERLAP_ALIAS.md — eight independent analytic rows; strict clear overlap gives actual cubic alias. Exact clear contact has additional endpoint Wronskian guards only.
2. SCIENCE_HARD_ANNULUS_V4_RATIO_LOG_DENOMINATOR_STRICT_CROSS_LOG_ALIAS.md — write \(A=a_0+a_1s+a_3s^3+a_L\log s\), \(B=b_0+b_1s+b_3s^3+b_L\log s\). Nonzero \(b_L\) yields strict cross-overlap actual log alias. Exact cross-contact companion SCIENCE_HARD_ANNULUS_V4_RATIO_LOG_DENOMINATOR_EXACT_CROSS_CONTACT_LOG_ALIAS.md is accepted but not needed for strict case-cover.
3. SCIENCE_HARD_ANNULUS_FINITE_EXCLUSIVE_RATIO_MASK_FAMILY_COMMON_MULTIPLIER_LOG_ALIAS.md — \(b_L=a_L=0\), both finite real-power rows. Pointwise multiplier products (including zeros) yield log alias at/above cross contact.
4. SCIENCE_HARD_ANNULUS_EXCEPTIONAL_V4_POWER_DENOMINATOR_SECOND_CONFLUENCE_CUBIC_ALIAS.md — \(b_L=0,a_L\ne0\) and \(b_3\ne0\) or \(a_3=b_3=0\): strict clear-overlap cubic alias.
5. SCIENCE_HARD_ANNULUS_V4_AFFINE_NONCONSTANT_DENOMINATOR_MIXED_NUMERATOR_STRICT_BOTH_ALIAS.md — remaining \(b_L=0,a_L\ne0,b_3=0,a_3\ne0,b_1\ne0\), actual two-contrast strict-both-overlap alias.
6. SCIENCE_HARD_ANNULUS_CONSTANT_DENOMINATOR_LINEAR_CUBIC_LOG_STRICT_BOTH_ALIAS.md — remaining constant nonzero denominator, mixed numerator including arbitrary linear term \(a_1s\), actual strict-both two-target contrasts. SCIENCE_HARD_ANNULUS_FIXED_AFFINE_CUBIC_LOG_MASK_STRICT_BOTH_OVERLAP_ALIAS.md is the earlier \(a_1=0\) mixed special case.

Every eligible strict-overlap analytic representation falls in this reviewed partition; each same-law witness changes at least one raw target. Carefully retain strict slack, the actual positive normalized source lifts, equal total and tagged fields, thus equal residual and true MISS. Do not use a finite-jet-only witness as the integrated lower. Individual guarded-contact results are valuable but not an exhaustive contact theorem.

For the different deterministic class, read SCIENCE_HARD_ANNULUS_FINITE_STEP_BINARY_SHARP_JOINT_CUBIC_LOG_WIDTH_THRESHOLD.md and SCIENCE_HARD_ANNULUS_THREE_CYCLIC_COLORS_EXACT_DETERMINISTIC_STEP_0_1_2_MIN.md, and the accepted concise finite-island proof route in the revised v223 core paper and supplement. They use actual continuum-interval contact aliases for finite-step lower and known-support gap recovery for upper. That proof cannot be applied to an arbitrary analytic graded mask by declaring an interval color interior.

## 4. Scope

This companion can form a distinct comparative theorem section or paper track. The decisive scientific contrast is exact optical information under different regularity restrictions of the same ideal routing class. It is not a theorem on physical filter construction, a bound on observed finite photons, numerical stability, empirical calibration, covariance or shear, or a publication priority claim. Human proof verification and literature comparisons remain external to the current independently reviewed author record. No manuscript overwrite, new proof, numerical check or optical execution.
