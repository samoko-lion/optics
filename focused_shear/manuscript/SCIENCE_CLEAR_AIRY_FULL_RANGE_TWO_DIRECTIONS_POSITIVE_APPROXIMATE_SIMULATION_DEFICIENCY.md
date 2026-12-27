# Directional approximate simulation deficiency: positive lower in both directions at each fixed iid count

**Archive v124 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

Author candidate, 2026-12-24. Immediate classical decision-theoretic corollary of the independently math/physical accepted all-n positive-pair Bayes-risk reversal. No optical derivation, experiment, estimator-rate comparison, adaptive policy or general minimax ranking. Independent static review requested.

## Fixed actual experiments and deficiency convention

Use exactly the shared known clear-Airy nonunit-efficiency fixture and all-n fixed two source pairs in optics_clear_Airy_full_range_affine_quadratic_two_fixed_positive_pair_priors_strict_squared_covariance_Bayes_risk_reversal_every_equal_iid_n_affinity_20261224.md (dual PASS). True \(\kappa\) uniform [1,2], \(s=1/\kappa\), \(q=s^{-2},\eta=s\), known zero phase, normalized clear PSF and registered square. The fixed iid pose probability on the real fitting square has positive density on its interior. The two full-range conditional HIT tags are \(H_A=2s-1,H_B=(4s^2-1)/3\); the record in each true incidence is the actual pose and one T/O/MISS outcome, with true MISS including efficiency loss. The state class \(\mathcal M\) is the same broad independently variable common compact source class in both experiments, containing the two audited fixed positive pairs. The target \(\Theta(\nu)\) is the pair of true prewindow covariance matrices selected by \(\tau_1=(8/3)s^3,\tau_2=(24/7)s^4\), with the product Frobenius norm.

For integer \(n\ge1\), denote actual iid record laws by \(\mathsf P_{R,\nu}^{(n)}=(\mathsf P_{R,\nu})^{\otimes n}\) for \(R=A,B\). Define directed simulation deficiency with TV convention \(\|P-Q\|_{\rm TV}=\sup_E|P(E)-Q(E)|\) (half the L¹ distance when densities exist):
\[
 \mathfrak d_{A\to B}(n)=
   \inf_K\ \sup_{\nu\in\mathcal M}
        \left\|K\mathsf P_{A,\nu}^{(n)}-\mathsf P_{B,\nu}^{(n)}\right\|_{\rm TV}.
\]
Here K ranges over arbitrary state-independent measurable Markov kernels from the entire A n-record to the entire B n-record; K may jointly transform all records, randomize or change recorded poses as well as marks. Define \(\mathfrak d_{B\to A}(n)\) separately by swapping. The convention measures approximation at the *same* true incident count and the *same* fixed iid actual pose experiment. It is not restricted to per-record category relabeling or to a pose-preserving channel.

## Pair restriction and bounded covariance loss

Recall the two fixed source pairs \(\nu_J^\pm\), \(J=A,B\), in the accepted proof, with \(\Delta=\|\Theta(\nu_J^+)-\Theta(\nu_J^-)\|=8\delta>0\) the same fixed gap for both. For each J restrict the decision problem to that two-state equal prior and the compact convex action segment \(\mathcal A_J=\operatorname{conv}\{\Theta(\nu_J^+),\Theta(\nu_J^-)\}\). At either of its two states the squared Hilbert covariance loss \(L_J(u,\nu)=\|u-\Theta(\nu)\|^2\) on this segment lies in \([0,\Delta^2]\). The optimal estimator is the posterior mean in that segment; its risk \(R^*_{R,J,n}\) is the same previously derived harmonic Bayes risk, since that posterior mean minimizes squared loss even without the action-segment restriction. The compact segment is only a decision restriction for the pair; its values need not be interpreted as an independently realized source profile.

For any one proposed K simulating B from A let \(e_K\) be its supremum TV error over \(\mathcal M\). Compose the B-optimal pair decision with the simulated B record produced by K. This is a legal randomized A decision on the same action segment. For each one of the two true states, the difference between its expected loss under the simulated and true B observations is at most \(\Delta^2 e_K\): for any measurable \(0\le f\le\Delta^2\), \(|\int f\,dP-\int f\,dQ|\le\Delta^2\|P-Q\|_{\rm TV}\) by the layer-cake formula. Thus by pair-prior averaging and optimality of the A Bayes decision,
\[
            R^*_{A,J,n}\le R^*_{B,J,n}+\Delta^2 e_K .
\]
Taking the infimum over K gives
\[
       \mathfrak d_{A\to B}(n)\ge
       (R^*_{A,J,n}-R^*_{B,J,n})/\Delta^2
\]
whenever the pair-prior difference is positive. No attainment of the infimum is assumed, and randomization cannot improve the squared-loss posterior-mean optimum. This is the classical decision/Le Cam deficiency inequality with an explicit bounded loss; restricting the state space to a pair is valid for a lower bound on the original supremum over \(\mathcal M\). The tight pair-specific range \(\Delta^2\) is justified on the pair, not asserted to bound loss on every other source. One can instead bound by the diameter squared of the entire compact target image for a weaker full-state bounded-loss formulation.

## Positive directional lower envelopes for every fixed n

Write \(a_{R,J}\) for the Hellinger affinity of the two actual one-record laws in design R under pair J. In the accepted construction a *single fixed* positive amplitude δ, independent of n, was chosen so that \(a_{J,J}^2>a_{R,J}\) for \(R\ne J\). Its hidden-design actual categorical \(\chi^2\) bound is \(C\delta^2\), with \(C=12\|P_x\chi\|_1^2/p_*^E\) and the integrated T/O/MISS floor \(p_*^E>0\); the other endpoint design at δ=0 has actual tagged contrast norm \(d_J>0\) in L² of the fixed pose law. The proven choice ensures
\[
 a_{J,J}^2\ge 1-C\delta^2>1-d_J^2/32\ge a_{R,J}.
\]
The harmonic Bayes/affinity sandwich and iid product law give
\[
 R^*_{J,J,n}-R^*_{R,J,n}
 \ge \frac{\Delta^2}{4}\big[(a_{J,J}^2)^n-a_{R,J}^n\big]>0 .
\]
Therefore use the fixed A-hidden pair prior for the A→B deficiency and the different fixed B-hidden pair prior for B→A, obtaining the two explicit symbolic bounds
\[
 \begin{split}
 \mathfrak d_{A\to B}(n)&\ge \tfrac14\big[(a_{A,A}^2)^n-a_{B,A}^n\big]
   \ge\tfrac14\big[(1-C\delta^2)^n-(1-d_A^2/32)^n\big]>0,\\
 \mathfrak d_{B\to A}(n)&\ge \tfrac14\big[(a_{B,B}^2)^n-a_{A,B}^n\big]
   \ge\tfrac14\big[(1-C\delta^2)^n-(1-d_B^2/32)^n\big]>0 .
 \end{split}
\]
The same prechosen δ satisfies \(C\delta^2<\min(d_A^2,d_B^2)/32\), so all bases in the last expressions are nonnegative and their strict order is preserved for each n. In particular the infimum over approximate joint kernels is strictly separated from zero at each prescribed fixed n, not just that no exact garbling is attained. The constants are actual pair-specific mathematical quantities; no evaluated or practical TV bound is given.

Each pair's laws are distinct by exact target identification and nonzero gap, so the one-record affinities are <1 and the displayed risk-derived bounds may decay to zero as \(n\to\infty\). No positive deficiency lower bound uniform over n, no conclusion that the actual deficiencies tend to zero, no broad minimax ordering, no optimal decision for all losses, no transfer to arbitrary adaptive acquisition or different count/pose designs, and no physical implementation claim. This is a restricted actual statistical experiment comparison via a standard bounded-loss inequality, not novelty of deficiency theory. No execution.
