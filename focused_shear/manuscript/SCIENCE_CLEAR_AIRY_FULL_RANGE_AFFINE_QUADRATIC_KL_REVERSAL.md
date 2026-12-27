# Full-range scalar HIT refinements retain pairwise KL incomparability

**Archive v120 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

Author candidate, 2026-12-24. Short consequence of the independently mathematically and physically accepted polynomial-adjoint KL reversal in optics_clear_Airy_known_eta_affine_vs_quadratic_single_HIT_tags_actual_pairwise_KL_order_reversal_positive_source_adjoint_witnesses_20261224.md. Separate audit requested for the full-range endpoint floors and refinement. No new run, practical dose, general risk ranking or hardware claim.

## Fixed known model and endpoint refinements

Keep the identical true incident \(\kappa\) uniform [1,2], \(s=1/\kappa\in[1/2,1]\), \(q(s)=s^{-2},\eta=s,w=q\eta=s^{-1}\), zero chromatic displacement, known normalized clear Airy, registered native square, common compact source disk with positive interior reserve, same fixed iid logged pose distribution \(\lambda\) positive on its fitting-square interior. Keep the normalized targets \(\tau_1=(8/3)s^3,\tau_2=(24/7)s^4\). Replace the earlier proportional one-tag probabilities \(h_A=s/2,h_B=s^2/2\) by the legal, nonconstant full-range conditional probabilities
\[
        H_A(s)=2s-1,\qquad H_B(s)=\frac{4s^2-1}{3}.
\]
Each lies in [0,1], attaining the endpoints only at the two spectral endpoints, and is strictly between zero and one in the interior. The actual observation in either experiment is still one of T, O, pooled true MISS per true incidence. No extra color observation, change of true incidence, or physical splitter transfer is claimed.

Within each scalar family, the full-range mask can simulate its earlier proportional mask by an ordinary color-independent coin applied to actual HIT labels:
\[
     h_A=\tfrac14+\tfrac14 H_A,\qquad
     h_B=\tfrac18+\tfrac38 H_B .
\]
Thus for A the desired output T probability is 1/4 given input O and 1/2 given input T; for B these probabilities are 1/8 and 1/2. MISS remains MISS. These are legal stochastic relabelings. They show the full-range design does not lose information to the proportional design within its own family, including actual KL data processing. Because each full-range mask has nonzero slope in the appropriate \(s^j\), the complete ordinary and T raw fields also determine the same corresponding \(s\) or \(s^2\) field exactly by a known linear combination. Hence both identify both target covariances, and the same ordinary positive-pair alias makes one added label the minimum in the declared broad prior. Neither is an affine stochastic relabel of the other, since no nonzero-degree quadratic can be affine in s and no nonconstant affine function of s can be affine in \(s^2\) on this interval.

## Exact old null perturbations and actual full-range categorical floors

Use exactly the fixed signed source perturbations \(F_{A,s},F_{B,s}\) already constructed and audited by the polynomial-adjoint donor. They are common compact bounded spectral/spatial derivative lifts, with zero conditional mass, first moment and raw second tensor, and positive baseline reserve. Their ordinary HIT contrasts vanish. The A-null perturbation also vanishes in the spectral row s, but is nonzero in row \(s^2\); B-null vanishes in row \(s^2\), but is nonzero in row s. All are identities for the true physical clipped clear PSF square fields, not direct Fourier observations.

Consequently the exact hidden contrast persists for its matching full-range tag, which is a linear combination of ordinary and the matching null row. The off-family visible contrast is multiplied by a nonzero constant. More explicitly, for the same signed pair \(\mu_0\pm\epsilon F_{J,s}\) prior to adding the target spin, its off-family actual T contrast at each pose scales from the proportional case by 8/3 for \(J=A\) (quadratic visible) and by 4 for \(J=B\) (affine visible). This follows immediately from the zero ordinary row: \(H_B=(8/3)h_B-1/3,\ H_A=4h_A-1\). Thus each visible T field still has strictly positive L²(\(\lambda\)) norm on the fixed pose square. There is no new OTF or nullspace approximation.

Although a per-color HIT label probability can be zero at a spectral endpoint, the actual *integrated* category probabilities have uniform positive floors across all admitted sources and poses. Let \(k_*>0\) be the minimum of the common conditional square capture \(K_s(x,y)\) on the compact true color/pose/source-position product, as justified in the donor by strictly positive integrated square capture and continuity (intensity ring zeros are allowed). Then for R=A,B actual T and O probabilities obey \(p_T\ge k_*\int wH_R,\ p_O\ge k_*\int w(1-H_R)\). All four integrals are strictly positive because the weights and routing probabilities are positive on the interior. Explicitly
\[
 \begin{array}{c|cc}
 &\int wH_R&\int w(1-H_R)\\\hline
 A&1-\log2&2\log2-1\\
 B&(3/2-\log2)/3&(4\log2-3/2)/3 .
 \end{array}
\]
The pooled true MISS probability remains at least \(\int q(1-\eta)=1-\log2>0\). Taking the minimum of these five uniform lower bounds gives \(p_*^E>0\). This uses the fixed known true incident spectrum and integrated actual mark law, not a claimed uniform positive per-color routing floor.

## Same target change, reversed pairwise KL at the refined endpoints

Fix the donor's common smooth even unit bump \(\chi\) and \(P_x=\partial_1^2-\partial_2^2\). For \(J=A,B\) use the same source formula \(\mu_{J,s}^\pm=\mu_0\pm(\epsilon F_{J,s}+\delta P_x\chi)\), small fixed \(\epsilon>0\), then choose \(\delta>0\) small enough for all required positivity and KL comparisons. For any such fixed \(\delta\) the exact covariance contrast at **each** target, in **both** pairs, is unchanged by the choice of proportional versus full-range tag: it is \(4\delta\,\operatorname{diag}(1,-1)\). The true source and target law do not change when changing the calibrated label design. The equality does not assert a lower bound on this target gap independent of a subsequently requested large KL ratio.

Let \(d_A^E=(8/3)d_A>0,d_B^E=4d_B>0\) denote the off-family actual T contrast norms at \(\delta=0\), with d_J as in the accepted proportional donor. For the matching endpoint design the hidden-row null part contributes no probability contrast, and the remaining δ spin changes each actual T/O/MISS row by at most \(2\delta\|P_x\chi\|_1\), since the probabilities of capture, routing, and efficiency are each at most one. In the other endpoint design that spin changes the tagged contrast norm by at most the same quantity. The accepted conditional categorical upper and lower KL arguments, now using the integrated floor \(p_*^E\), give
\[
  \mathcal K_J^E\le \frac{12\|P_x\chi\|_1^2}{p_*^E}\delta^2,\qquad
  \mathcal K_{R\ne J}^E\ge(d_J^E)^2/8
\]
provided \(2\delta\|P_x\chi\|_1\le\min(d_A^E,d_B^E)/2\). Choose the same sufficiently small fixed positive δ for both pairs and, if desired, for the earlier proportional-design comparison as well. For every fixed \(M>1\), by making that fixed choice small enough the A-hidden pair has \(\mathcal K_B^E>M\mathcal K_A^E\) and the B-hidden pair has \(\mathcal K_A^E>M\mathcal K_B^E\). The smaller KL is positive because the target covariance contrast is nonzero and both endpoint designs identify both targets. No existing arbitrary amplitude from the earlier donor is asserted automatically to meet a new lower-floor constant; a single common δ may be selected satisfying both sets of inequalities. Every resulting pair is fixed independently of n.

Thus the reverse ordering survives fully using the probability range of either scalar row, rather than exploiting an artificially attenuated proportional code. The same standard KL data-processing and equal-n iid tensorization corollary now excludes universal state-independent exact joint-record Markov garblings in either direction for these two fixed endpoint experiments. It does not compare statistical losses for arbitrary sources, rank broad minimax risk, prove an optimal freely designed mask, evaluate counts, or make an adaptive or apparatus claim. No execution.
