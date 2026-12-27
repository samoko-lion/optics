# Conditional corollary: no exact joint-record garbling at equal iid counts

**The prerequisite pair-specific KL reversal has now also passed both independent reviews.**

**Archive v119 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

Author-only, 2026-12-24. **Conditional on independent mathematical and physical acceptance** of SCIENCE_CLEAR_AIRY_AFFINE_QUADRATIC_ACTUAL_PAIRWISE_KL_REVERSAL.md. This is a direct information-theoretic consequence, not a new optical construction or numerical result.

Use precisely that fixed known clear-Airy model, true \(\kappa\) uniform [1,2], \(s=1/\kappa,\eta=s\), zero displacement, shared fixed native square and fixed compact spatial disk with the strict independently variable source reserve. The two calibrated same-kernel conditional-HIT masks are \(h_A=s/2\) and \(h_B=s^2/2\). Let \(\mathsf P_{R,\nu}\), \(R\in\{A,B\}\), denote the actual law of one logged (pose, T/O/MISS) record under admitted source \(\nu\) with the same fixed iid pose distribution \(\lambda\). The state space consists of the same admitted conditional source laws in both experiments, and contains **both** strict positive fixed pairs furnished by the pending donor.

That donor gives an A-hidden pair \(\nu_A^\pm\) and a B-hidden pair \(\nu_B^\pm\) for which, defining
\[
 K_R(\nu^+,\nu^-)=D_{\rm KL}(\mathsf P_{R,\nu^+}\|\mathsf P_{R,\nu^-}),
\]
the strict inequalities \(K_B(\nu_A^+,\nu_A^-)>K_A(\nu_A^+,\nu_A^-)\) and \(K_A(\nu_B^+,\nu_B^-)>K_B(\nu_B^+,\nu_B^-)\) hold. All these KL values are finite by the uniform positive actual category floors; both target covariance rows differ in each pair. The same fixed pose law applies to every displayed comparison. No color label or conditional optical Fourier datum is part of the record.

**Conclusion.** No state-independent Markov kernel can transform the entire one-record law of either fixed experiment into that of the other for every admitted source. This conclusion permits a channel to randomize or change the recorded pose as well as the mark. For every integer \(n\ge1\), the same statement holds for arbitrary joint Markov kernels between the equal-n iid experiments \(\mathsf P_{A,\nu}^{\otimes n}\) and \(\mathsf P_{B,\nu}^{\otimes n}\).

Indeed, relative entropy is nonincreasing under any common Markov kernel. To see this directly, for \(P\ll Q\) with density g, extend their records by applying the same stochastic kernel to an output Y. Under the Q joint law, the marginal output likelihood ratio is \(\mathbb E_Q[g\mid Y]\). Convex Jensen for \(u\log u\) gives \(D_{\rm KL}(PK\|QK)\le D_{\rm KL}(P\|Q)\), using the conditional expectation on the joint record. If a kernel transformed A into B universally, apply this inequality to the A-hidden pair, contradicting its strict KL ordering. If it transformed B into A, apply the B-hidden pair instead. At equal iid n, the product likelihood ratio has log equal to the sum of the n one-record logs, so each displayed KL is multiplied by n. The same contradiction applies even to a kernel acting jointly on all n records, without a per-record or preserved-pose constraint.

This strengthens the earlier restricted common-pose mark-channel obstruction, which by itself says nothing about an arbitrary joint pose/mark channel. It is incomparability in the sense of exact state-independent garblings of these particular fixed experiments, conditional on the positive-pair donor. It does **not** prove a minimax ordering, identify a specific advantage for all decision losses, assert anything about adaptive policies or different count/design comparisons, or quantify statistical deficiency or approximate garblings. Both designs still identify the two selected target covariances exactly. No execution.
