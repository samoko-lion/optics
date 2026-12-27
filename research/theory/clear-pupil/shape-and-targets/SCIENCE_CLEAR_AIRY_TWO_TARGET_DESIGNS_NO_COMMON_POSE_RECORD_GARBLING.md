# Exact target recovery does not imply common-pose mark garbling

**Archive v118 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

Author candidate, 2026-12-24. This is a restricted statistical-experiment comparison for the already audited fixed two-target fixture, not an unrestricted Blackwell theorem. No rate, run, hardware interpretation or risk ordering.

## Two actual experiments

Use the same known clear Airy, registered square, zero phase, true \(\kappa\) uniform [1,2], \(s=1/\kappa\in[1/2,1]\), \(q(s)=s^{-2}\), \(\eta=s\), \(w=q\eta\), fixed common compact spatial disk K with nonempty interior, and unit conditional source laws \(\mu_s\) arbitrarily variable over colors in K. The same true incident opportunity and same logged pose x occur in each design, with fixed iid design density positive on its compact fitting square. The target covariances have normalized relative densities \(\tau_1=(8/3)s^3,\tau_2=(24/7)s^4\). The two alternative conditional HIT probability vectors are
\[
 p(s)=(s/2,\ 1-s/2),\qquad
 p'(s)=(s^2/3,\ s^3/3,\ 1-(s^2+s^3)/3).
\]
The first recovers both covariances from complete signed optical germs, the second from direct vector score means; both are consistent in the previous qualitative fixed iid compactness sense. Both have a true pooled MISS including efficiency loss, so their actual conditional mark probabilities on HIT labels are \(\int wp_j(s)K_s(x,y)\mu_s(dy)ds\), and MISS is one minus their sum. Here \(K_s\) is the same normalized square capture kernel conditional on true source coordinate and color before efficiency. The target ratios and direct score vectors in the second experiment are as in the audited exact proof.

We ask only about a state-independent per-record stochastic postprocessing channel on the actually recorded mark **at the same pose x**. It may know all fixed calibrations and x, and may toss a private random coin, but cannot know the latent color or unknown source profile. It is required to reproduce the desired actual conditional law for *every* admitted source. In particular it need not be stipulated in advance that MISS is preserved, and we show this is forced. No pose remapping, repeated-photon joint transformation or unrestricted statistical decision equivalence is addressed.

## A common-pose channel lemma

For two exclusive probability vectors \(p,p'\) whose entries are positive on the color interval (positive almost everywhere suffices), a common-pose channel can transform all actual source laws only if a genuine stochastic matrix C on their HIT labels satisfies
\[
                  p'(s)=C p(s)\quad\text{for q-almost every }s .
\]
Conversely this relation suffices by applying C on HIT and retaining MISS. The necessity depends on variable conditional source positions, not merely integrating an arbitrary spectral vector.

**Proof.** Fix a pose x where the purported channel works. For one output HIT row j let \(g_i\) be its conditional probabilities given the input HIT labels i and b its probability given input MISS, all at x. These are numbers independent of s and \(\mu_s\). The output HIT mean after channel is
\[
 b+\int w(s)K_s(x,y)\bigl[\sum_i(g_i-b)p_i(s)\bigr]\mu_s(dy)ds .
\]
The required mean is \(\int w K_s p'_j(s)\,d\mu_s\,ds\). Thus with
\[
 B(s)=p'_j(s)-\sum_i(g_i-b)p_i(s)
\]
we would have \(\int wK_s B\,d\mu_s\,ds=b\) for all admitted sources.

The map \(y\mapsto K_s(x,y)\) is continuous and real analytic on the whole plane for each fixed s and x. Indeed the square-convolved normalized clear intensity has compact Fourier support. It is integrable, nonnegative and not identically zero (its spatial integral equals the square area), hence cannot be a constant on the nonempty interior of K by the real analytic identity theorem. Choose two source laws equal off an arbitrary measurable spectral set E but with point positions \(y_1,y_2\in K\) on E. Subtract the two equalities to obtain
\[
 \int_E w(s)B(s)\,[K_s(x,y_1)-K_s(x,y_2)]ds=0 .
\]
Since this holds for all E, the integrand is zero almost everywhere. Taking a countable dense set of pairs \(y_1,y_2\) in K and using continuity in y, there is one full-measure set of colors on which \(B(s)=0\): if not, the kernel at that s would be constant in y on K. Here w is strictly positive. Substitution into the original mean equality now forces b=0. Apply to all output HIT rows. It follows that MISS must map to MISS. Also, \(p'_j=\sum_i g_{ji}p_i\); summing the rows gives \(1=\sum_i p_i(s)\sum_j g_{ji}\). Stochasticity of the original channel says \(\sum_jg_{ji}\le1\); positivity of each input HIT probability on a common full-measure set forces equality in every column. Consequently input HIT cannot go to MISS either. The HIT submatrix C is column stochastic, as asserted.

If the assumed channel is measurable and pose dependent and only required to reproduce the full joint one-record law with fixed design \(\lambda\), conditional equality is initially \(\lambda\)-almost everywhere separately for each source. To avoid uncountable exceptional sets, it suffices in the proof to use the countable family of constant point-source laws and the two-position source laws on spectral subintervals with rational endpoints and positions a countable dense subset of K. Take their common full-measure pose set. At each such pose equality of the integrals over these intervals implies the integrable spectral function vanishes almost everywhere (intervals generate the Borel sigma field, or use its absolutely continuous indefinite integral). This is precisely the pairwise integrand argument above; thus the lemma is valid even for joint-law equality rather than stipulated pointwise conditional equality. A matrix found at any such pose proves the finite algebraic relation necessary for the pose dependence as well. This is an actual pair-family test of the proposed single channel, not conditioning on measured color. The enclosing compact prior used for qualitative consistency contains these point-source laws. If one wants a strictly positive smooth-density reserve instead, the same argument can be made using a common positive baseline and small zero-mass differences of translates of a fixed compact smooth unit bump within its interior: the convolved square kernel is still nonconstant real analytic by positive spatial integral. That variant needs the stated independently variable per-color local reserve.

## Application: no channel in either direction

For the affine single-tag design, the span of its conditional HIT probabilities is \(\operatorname{span}(1,s)\). In the direct three-HIT design the span is \(\operatorname{span}(1,s^2,s^3)\). These are subspaces of functions on a genuine interval. A stochastic HIT garbling must send each output probability into the linear span of the input probabilities by the lemma.

From the single-tag to the direct design, its required \(s^2/3\) row is not affine. From the direct design to the single tag, its required \(s/2\) row is not a linear combination of \(1,s^2,s^3\). Both exclusions follow from polynomial identity on the interval, and apply even before nonnegativity constraints on the candidate matrix. Thus neither actual design is a state-independent per-record mark garbling of the other at a common calibrated pose on the stated prior, even allowing the channel to try relabeling MISS. No latent color observation has been introduced.

The exact two-target theorem (optics_clear_Airy_known_eta_two_target_covariances_one_full_field_tag_vs_three_direct_HIT_scores_exact_contrast_20261224.md) and qualitative consistency theorem (optics_clear_Airy_known_eta_two_targets_single_full_field_tag_compactness_actual_iid_uniform_consistency_and_ordinary_plateau_20261224.md) nevertheless apply separately. Equality of exact recoverability of these selected target covariances does not supply a common-pose category simulation. This is **not** a claim of no unrestricted Markov kernel between entire experiments, no all-decision equivalence, no strict minimax comparison, no impossibility when the device has real color access, and no asymptotic deficiency or optimal allocation result. No execution.
