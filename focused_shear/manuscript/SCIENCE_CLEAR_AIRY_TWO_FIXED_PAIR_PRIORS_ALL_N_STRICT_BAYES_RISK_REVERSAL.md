# Two fixed positive pair priors reverse squared covariance Bayes risk at every equal iid count

**Archive v121 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

Author mathematical candidate, 2026-12-24. This strengthens the earlier finite-prescribed-n decision corollary without changing the optical model, source construction or true incidence. It uses the independently accepted full-range positive-pair null construction (optics_clear_Airy_known_eta_full_range_affine_quadratic_HIT_refinements_preserve_actual_positive_pair_KL_reversal_20261224.md) and the exact equal-prior harmonic risk identity. Independent static review requested. No execution, general minimax risk or adaptive/design comparison.

## Fixed actual experiment and positive pairs

Use exactly the known normalized clear-Airy, registered square, zero shift, true \(\kappa\) uniform [1,2], \(s=1/\kappa\in[1/2,1]\), \(q=s^{-2},\eta=s,w=s^{-1}\), compact common source support with the strict positive baseline reserve, and fixed iid real-pose law \(\lambda\) having positive density on the fixed fitting-square interior. The two calibrated same-spatial-kernel conditional-HIT masks are \(H_A=2s-1\) and \(H_B=(4s^2-1)/3\). Each true incidence gives one actual logged (pose, T/O/MISS) record; pooled true MISS includes efficiency loss. The selected normalized true incident target rows are \(\tau_1=(8/3)s^3,\tau_2=(24/7)s^4\), and their two prewindow central covariance matrices are the estimands.

Recall the accepted positive-pair construction for \(J=A,B\):
\[
     \mu_{J,s}^{\pm}=\mu_0\pm(\epsilon F_{J,s}+\delta P_x\chi),
     \qquad P_x=\partial_1^2-\partial_2^2 .
\]
Here \(\mu_0\) has a strict common positive interior reserve, \(\chi\) is a fixed smooth even unit bump, and \(F_{A,s},F_{B,s}\) are the accepted compact polynomial-adjoint lifts. Choose one fixed small \(\epsilon>0\) leaving positive reserve. At δ=0 the null perturbation is hidden exactly by ordinary HIT/MISS and by the corresponding full-range tag J, but creates tagged contrast with positive L²(\(\lambda\)) norm \(d_J>0\) in the other design. It changes no conditional mass, mean or raw second tensor. The common \(\delta\)-spin term gives both targets, in both pairs, the same actual covariance contrast \(4\delta\operatorname{diag}(1,-1)\). Let \(\theta_J^\pm=(\Sigma_{1,J}^\pm,\Sigma_{2,J}^\pm)\) with product Frobenius norm. Its gap \(\Delta=\|\theta_J^+-\theta_J^-\|=8\delta\) will be a strictly positive *fixed* constant after the small δ choice below; it is independent of n and of which label design is used. The sources are actual positive normalized compact laws, the target tensors remain positive, and neither known calibration nor spectral marginal changes.

Denote the actual one-record law in design R, for pair J and state ±, by \(P_{R,J}^{\pm}\). For any integer n≥1 use \(n\) independent true incidents with the fixed pose distribution, giving products \((P_{R,J}^{\pm})^{\otimes n}\). Under the equal prior on that pair, the two covariance matrices are estimated under squared product-Frobenius loss, with unrestricted matrix outputs (posterior means of the positive matrices are also positive). The prior is different for J=A and J=B, but each one will be fixed for all n.

## Harmonic Bayes risk and precise affinity sandwich

For equal prior on a pair of target values separated by \(\Delta>0\) in a Hilbert space, let P,Q be their actual observation laws with densities p,q relative to a common dominating measure. The posterior-mean Bayes risk is exactly
\[
       R^*(P,Q)=\frac{\Delta^2}{2}\int\frac{pq}{p+q},
\]
with a zero integrand when p+q=0. This follows by posterior variance and the \((p+q)/2\) mixture law. Set the Hellinger affinity \(a(P,Q)=\int\sqrt{pq}\in[0,1]\) (so \(1-a=\frac12\int(\sqrt p-\sqrt q)^2\)). The pointwise AM-GM inequality gives \(pq/(p+q)\le\sqrt{pq}/2\). Also Cauchy-Schwarz gives
\[
 \left(\int\sqrt{pq}\right)^2
   =\left(\int\sqrt{\frac{pq}{p+q}}\sqrt{p+q}\right)^2
   \le 2\int\frac{pq}{p+q}.
\]
It follows that \(\Delta^2a(P,Q)^2/4\le R^*(P,Q)\le\Delta^2a(P,Q)/4\). For iid products the affinity factors exactly by Fubini, with \(a(P^{\otimes n},Q^{\otimes n})=a(P,Q)^n\); hence
\[
 \frac{\Delta^2}{4}\,a(P,Q)^{2n}\le
 R^*(P^{\otimes n},Q^{\otimes n})\le
 \frac{\Delta^2}{4}\,a(P,Q)^n.
\]
Consequently, for two experiments on the same pair prior, a sufficient strict all-n risk ordering is \(a_{\rm hidden}^2>a_{\rm visible}\). This is proved by the harmonic identity and affinity itself, not by an inference from KL order.

## One choice of positive δ gives both strict affinity inequalities

The accepted full-range construction has a common strictly positive *integrated actual categorical floor* \(p_*^E\), even though a routing probability is zero at a spectral endpoint. T/O floors follow from the compact positive actual square-capture minimum times the integrated \(wH_R,w(1-H_R)\); MISS is at least \(1-\log2>0\). Thus for each pair J the matching (hidden) design has
\[
 \chi^2(P_{J,J}^+\|P_{J,J}^-)\le C\delta^2,\quad
 C=12\|P_x\chi\|_1^2/p_*^E
\]
by the shared actual three-category contrast bound \(2\delta\|P_x\chi\|_1\) in each row, since only the δ term remains visible in that design. All integrals are over actual records, with densities relative to \(\lambda\) times counting measure. The elementary identity
\((\sqrt p-\sqrt q)^2=(p-q)^2/(\sqrt p+\sqrt q)^2\le(p-q)^2/q\)
then gives
\[
    a_{J,J}\ge 1-\tfrac12 C\delta^2,\qquad
    a_{J,J}^2\ge 1-C\delta^2
\]
when \(C\delta^2/2\le1\), where \(a_{R,J}=a(P_{R,J}^+,P_{R,J}^-)\).

For the other design R≠J, choose δ sufficiently small that \(2\delta\|P_x\chi\|_1\le \min(d_A,d_B)/2\). The actual T probability contrast has L²(\(\lambda\)) norm at least \(d_J/2\) by the triangle inequality, with d_J the nonzero fixed δ=0 contrast above. Because actual conditional T probabilities are at most one, their square-root sum has square at most four. Using just that coordinate in the squared-root contrast,
\[
  1-a_{R,J}\ge \tfrac18 \int |T^+(x)-T^-(x)|^2\,d\lambda(x)
             \ge d_J^2/32 .
\]
Fix **one** \(\delta>0\) now, within the joint strict source positivity, tensor and visible-norm reserves, with \(C\delta^2/2\le1\) and \(C\delta^2<\min(d_A^2,d_B^2)/32\). Because both d_J are positive and C finite and fixed, this is possible independently of n. For each J and R≠J the last two estimates yield
\[
 a_{J,J}^2\ge1-C\delta^2>1-d_J^2/32\ge a_{R,J}.
\]
The source pairs, priors and positive target gap \(\Delta=8\delta\) are now fixed.

By the exact affinity sandwich, for every equal iid \(n\ge1\) simultaneously,
\[
 R^*_{J,J,n}-R^*_{R,J,n}
 \ \ge\ \frac{\Delta^2}{4}
       \big[(a_{J,J}^2)^n-(a_{R,J})^n\big]\ >\ 0,\qquad R\ne J .
\]
Thus under the fixed A-hidden pair prior the B full-range tag strictly lowers optimal squared covariance Bayes risk at every n≥1, whereas under the different fixed B-hidden pair prior A strictly lowers it at every n≥1. Both pair priors have the identical nonzero gap at both target covariances. The arrays of target gaps, source pairs, pose law, known optics and calibrated masks do not depend on n.

## Scope

This is an actual equal-count **iid pair-prior** decision reversal for the same two fixed source pairs, stronger than selecting a smaller amplitude for every prescribed n separately. It is compatible with both experiments identifying both covariances and becoming consistent; the strict risk difference need not have a nonzero lower bound uniform as n grows. In fact the marked laws are distinct on each pair by exact identification of the nonzero gap, so each one-record affinity is strictly less than one. There is no claim about minimax risk over the broad prior, the best mask, all decision losses, adaptive policies, changing pose laws, different count budgets, or actual hardware. Affinity bounds here are symbolic and use no direct measurement of hidden optical Fourier fields. No execution.

Classical statistics lineage (Public primary verification): Nguyen, Wainwright & Jordan, *Annals of Statistics* 37(2), 876–904 (2009), DOI 10.1214/08-AOS595, author-hosted published PDF https://people.eecs.berkeley.edu/~jordan/papers/nguyen-wainwright-jordan-aos-2009.pdf, §2.1.3 p.886 gives the optimal quadratic-margin risk in harmonic density form (prior-weighted measures). The balanced arbitrary-target Hilbert identity, elementary affinity sandwich and iid factorization are standard statistical ingredients; this note's specific content is their use with the actual positive optical counterpairs and a fixed common amplitude. No claim of novelty for those classical ingredients.
