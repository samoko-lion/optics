# Full-state approximate simulation: directional liminf at least one-half from exact hidden marked-law null pairs

**Archive v125 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

Author candidate, 2026-12-24. A separate elementary full-state statistical experiment consequence of the accepted positive polynomial-adjoint null pairs, **before** adding the covariance-changing common spin. No new optical proof, experiment, execution, target-risk ordering or adaptive acquisition claim. Independent review requested.

## Accepted exact hidden pairs at zero target gap

Keep the fixed known clear-Airy two-target model: true incident \(\kappa\) uniform [1,2], \(s=1/\kappa\), \(q=s^{-2},\eta=s\), fixed normalized clear PSF, registered square and zero chromatic displacement, same fixed compact spatial source disk with strict positive interior reserve. Both full-range conditional HIT tags \(H_A=2s-1\), \(H_B=(4s^2-1)/3\) use the same fixed iid logged pose distribution \(\lambda\), positive on the actual fitting-square interior. The one actual logged record is (pose, one T/O/MISS outcome), with pooled true MISS including efficiency rejection. The state space \(\mathcal M\) is the common broad independently variable compact unit source class. The two selected target densities relative to q are \(\tau_1=(8/3)s^3\), \(\tau_2=(24/7)s^4\).

The audited polynomial-adjoint construction in optics_clear_Airy_known_eta_affine_vs_quadratic_single_HIT_tags_actual_pairwise_KL_order_reversal_positive_source_adjoint_witnesses_20261224.md, §3, establishes the actual pairs
\[
          \nu_J^\pm:\quad \mu_{J,s}^\pm=\mu_0\pm\epsilon F_{J,s},\qquad J=A,B,
\]
with \(\epsilon>0\) chosen small and fixed. Indeed the compact spectral coefficients and fixed spatial derivatives of the signed \(F_{J,s}\) are uniformly bounded after division by positive w=qη; \(\mu_0\) is strictly bounded below on the perturbation disk; every \(F_{J,s}\) has zero conditional mass, mean and raw second tensor. Thus the pairs already at this step are distinct admissible nonnegative normalized compact conditional densities. Their two selected target covariances agree exactly within each pair. No positive covariance-changing \(\delta\)-spin term is needed for the present argument, and adding one would invalidate the exact hidden-law equality. This deliberately uses the **zero target gap** pairs.

The accepted full-range extension optics_clear_Airy_known_eta_full_range_affine_quadratic_HIT_refinements_preserve_actual_positive_pair_KL_reversal_20261224.md shows that the same hidden-law identities hold with the endpoint masks above: matching J-tag is a linear combination of ordinary and the corresponding annihilated spectral row. Hence its true T/O/MISS probability fields agree everywhere between \(\nu_J^+\) and \(\nu_J^-\). The other design R≠J has nonzero actual tagged contrast field with L²(\(\lambda\)) norm \(d_J>0\), because the accepted off-row polynomial contrast remains nonzero and a nonzero real analytic square-convolved field cannot vanish on the common open pose patch. The affine or quadratic full-range refinement only multiplies the old off-row contrast by 4 or 8/3, respectively. All statements concern actual recorded category probabilities, not noiseless observed Fourier samples.

## Both directional lower bounds at equal n, including asymptotic separation

Use TV convention \(\|P-Q\|_{\rm TV}=\sup_E|P(E)-Q(E)|\). Write \(\mathsf P_{R,\nu}\) for the actual one-record law in design R at true source ν, and for each \(n\ge1\) define the directed full-state simulation deficiency
\[
 \mathfrak d_{J\to R}(n)=\inf_K\sup_{\nu\in\mathcal M}
      \bigl\|K\mathsf P_{J,\nu}^{\otimes n}-\mathsf P_{R,\nu}^{\otimes n}\bigr\|_{\rm TV},
\]
with K arbitrary state-independent Markov kernels of the full joint n-record, including pose-changing or cross-record transformations. Each side uses exactly n true iid opportunities and the identical fixed calibrated pose law.

For J=A or B and R≠J, by the hidden-pair identity
\(\mathsf P_{J,\nu_J^+}^{\otimes n}=\mathsf P_{J,\nu_J^-}^{\otimes n}\) for every n. Hence any proposed K necessarily yields the same approximating law S for the two input states. The elementary TV triangle inequality gives
\[
 \max_{\pm}\bigl\|S-\mathsf P_{R,\nu_J^\pm}^{\otimes n}\bigr\|_{\rm TV}
 \ge\tfrac12\bigl\|\mathsf P_{R,\nu_J^+}^{\otimes n}-\mathsf P_{R,\nu_J^-}^{\otimes n}\bigr\|_{\rm TV}.
\]
Taking the infimum of the supremum over the whole state class preserves this lower bound; no attainment or finite-state reduction equality is assumed.

Let \(a_J=\int\sqrt{pq}\) be the one-record Hellinger affinity of the two **visible** actual laws \(\mathsf P_{R,\nu_J^\pm}\). They are distinct on a positive pose-measure set, so \(a_J<1\) by Cauchy-Schwarz equality (the normalized measures could have affinity 1 only if equal). Moreover \(1-a_J=\tfrac12\int(\sqrt p-\sqrt q)^2\ge d_J^2/8\) by taking only the actual tagged T coordinate and using \((\sqrt{T^+}+\sqrt{T^-})^2\le4\) on the fixed pose domain. Thus \(0\le a_J\le1-d_J^2/8<1\), with \(d_J\le1\) since \(\lambda\) is probability and T probabilities lie in [0,1].

For normalized distributions \(\|P-Q\|_{\rm TV}=1-\int\min(p,q)\ge1-\int\sqrt{pq}\). The visible iid product has affinity \(a_J^n\) exactly by Fubini. Combining,
\[
 \begin{split}
   \mathfrak d_{A\to B}(n)&\ge\tfrac12(1-a_A^n)
       \ge\tfrac12\big[1-(1-d_A^2/8)^n\big],\\
   \mathfrak d_{B\to A}(n)&\ge\tfrac12(1-a_B^n)
       \ge\tfrac12\big[1-(1-d_B^2/8)^n\big].
 \end{split}
\]
Both bounds are strictly positive for every n≥1 using the same two fixed positive pairs. In particular
\[
   \liminf_{n\to\infty}\mathfrak d_{A\to B}(n)\ge\tfrac12,\qquad
   \liminf_{n\to\infty}\mathfrak d_{B\to A}(n)\ge\tfrac12 .
\]
This proves asymptotically nonvanishing directed full-state approximate simulation error in both directions for this common fixed iid experiment. It is not an equality or evaluated numerical deficiency, and does not assert actual limits or an optimal lower constant.

**Essential distinction from the target-risk deficiency proof.** The two hidden-null pairs here have identically zero covariance gap, so their two-point squared-covariance Bayes risk is zero in either experiment. They do not witness any loss of the selected target information. They witness different nuisance/source-state information retained by the complete optical mark fields and hence different full-state record experiments. The separate positive-gap pair-prior Bayes reversal requires adding one common nonzero δ-spin, which spoils hidden exact equality, and yields different, risk-based lower envelopes that can decay with n. Both exact target recoveries and covariance consistency remain compatible with the present full-state deficiency separation. No broad source-law reconstruction, target-only deficiency, arbitrary-design or adaptive policy comparison, final minimax ranking, instrument transfer or novelty of these elementary TV/affinity inequalities is asserted. No execution.
