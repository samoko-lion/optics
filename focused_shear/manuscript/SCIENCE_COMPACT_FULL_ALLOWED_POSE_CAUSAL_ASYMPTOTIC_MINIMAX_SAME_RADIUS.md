# Fixed allowed action domain: causal minimax has the same limiting exact-fiber radius as admitted iid design

**Archive v124 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

**Author statistical corollary for independent review.** Extends the accepted compact fixed-iid Chebyshev radius identity to common randomized causal actions on the SAME complete allowed compact pose domain and fixed calibrated observation law. A full-support iid action design is itself allowed. This is an equality of limiting minimax radii, not finite-count risks, rate optimality, or a comparison against different optical masks/hardware. Dense nonclosed source subclasses are handled by a sequential conditional-TV argument. No execution.

## 1. Exact fixed-action model and claim

Let K be a nonempty compact metrizable source/model space, A the fixed nonempty compact metric action domain (e.g. the full allowed known bounded real registered-pose square), E a finite exhaustive category set. In the optical application the known pupil, efficiency, registration, conditional spectral mark and all permitted optical state are FIXED. Every fresh true admitted incidence at action a has conditional category probability vector
    F(θ)(a)=(p_(θ,j)(a))_(j∈E),
with F:K→C(A;R^E) continuous in the uniform norm. The field includes the COMPLETE actual recorded category law at every allowed action (T/O/true MISS or appropriate fixed finite marks). No state changes, source-informed calibration oracle, added free observation, uncharged filter rejection, alternate target/incident spectrum or changing mask are allowed. The target G:K→R^d is continuous, Euclidean loss (Frobenius covariance embedding if applicable). Let C=conv(G(K)), compact in finite dimension; estimates can be projected into C without increasing squared loss, so a bounded reporting range suffices.

At true opportunity t a common causal policy uses a state-independent known probability kernel for the next action given its recorded history (and private randomization independent of the unknown θ). A fresh category is then drawn from F(θ)(action). The transcript includes all chosen actions and actual marks, including MISS; private randomness needed by the estimator can be included from the outset or as common state-independent kernels. All n true opportunities charged. The policy may depend on n, known model/target and prior, not on θ except through the actual history. Assume a fixed full-support iid action probability π on A is an allowed policy (in the original fixture, uniform on the full closed fitting square). For a non-square compact A, full support means every nonempty relatively open subset has positive π measure.

For y∈F(K) set the exact target fiber
    C_y={G(θ):F(θ)=y},
    r(C_y)=min_z max_(a∈C_y)||z−a||,   r_*=sup_(y∈F(K)) r(C_y).
The accepted fixed-iid theorem
optics_compact_actual_iid_full_record_target_fiber_Chebyshev_radius_exact_asymptotic_minimax_and_Jung_factorial_cap_20261224.md
characterizes its limiting minimax squared risk as r_*². Its raw confidence and radius argument use the FULL actual fixed observation law on the design support. Because π has full support on the entire allowed A and fields are continuous, equality of complete recorded iid laws (actions and categories) is equivalent to F being equal on all A. This equivalence is essential; a design omitting an open allowed-action region would not imply the same conclusion without a separately justified equality extension.

Let R_causal,n² be the infimum over common causal policies on A and their estimators of the worst expected squared target error. Let R_iid,n² be the infimum over estimators using the specified allowed full-support iid action design. The claim is
    r_*² ≤ R_causal,n² ≤ R_iid,n²,       all n,
    lim_(n→∞) R_causal,n² = lim_(n→∞) R_iid,n² = r_*².       (1)
This does not say the degree/order/exposure required to approach the floor is the same under different policies, nor that their finite-n risks coincide.

## 2. All-causal identical transcript law on an exact field fiber

Take any common randomized causal policy and any two θ,θ′ with equal F on all A. The initial private randomization has the same law. Given any equal recorded history h, the next action uses the same state-independent policy kernel Π_t(da|h). Conditional on a, the actual exhaustive category probabilities F(θ)(a) and F(θ′)(a) are equal by the exact full field fiber. Thus the full next action/category kernel is literally identical:
    Π_t(da|h) p_(θ,j)(a) = Π_t(da|h) p_(θ′,j)(a).
Appending history and common randomization does not change this equality. Induction gives identical complete causal transcript laws at every n, not just equality of average pose responses. This includes deterministic/adaptive randomized action rules that choose poses from previous marks, as long as the stipulated fixed action domain and calibrated observation law are not altered.

For any one exact target fiber C_y an estimator consequently has a common output distribution on that fiber. Jensen on its squared Euclidean loss gives worst risk ≥max_{a∈C_y}||E hat G−a||²≥r(C_y)². Suprema over fibers and infima over all common policies and estimators imply R_causal,n²≥r_*² for all n. This uses multi-point indistinguishable fibers, not a two-point half-diameter assumption. The allowed fixed iid policy immediately gives the middle upper R_causal,n²≤R_iid,n². In the fitting-square application the prior iid theorem already gives its limit r_*². The next section shows that the full-support assumption also suffices on general compact A without equal-mass square cells.

## 3. Optional raw-confidence extension to any compact metric full-support action domain

The prior compact fixed-iid radius theorem needs uniform raw conditional-field consistency for its upper, not inverse optical continuity. Here is an elementary actual-iid precursor if the allowed A is not a square. Compact F(K) in C(A) has a common pose continuity modulus ω_action(h)→0 (take finite sup-norm nets of F(K) and uniform continuity of finitely many continuous functions).

For each positive integer l choose a radius r_l→0 and a finite r_l/2 net {a_(l,i)}_(i=1)^N_l of A. Let U_(l,i) be the relatively open ball of radius r_l centered at a_(l,i). Full support gives known p_(l,i)=π(U_(l,i))>0, finite common minimum p_min,l>0 at this level. For any category j estimate the actual conditional action-average on its neighborhood by
    fhat_(l,i,j)=(n p_(l,i))^−1 Σ_r 1_{a_r∈U_(l,i), category_r=j}.
Each is unbiased for ∫_(U_(l,i)) p_(θ,j)(a)dπ(a)/p_(l,i), using known action probability, not a random retained count. The actual iid summands are Bernoulli; overlapping neighborhoods and different categories need not be independent. A union bound and Hoeffding give
    P(max_(i,j) neighborhood-average error >1/l)
       ≤2 |E| N_l exp(−2 n p_min,l²/l²).
Choose deterministic increasing finite thresholds n_l large enough that this probability ≤1/l for n≥n_l, for instance n_l≥[l²/(2p_min,l²)] log(2 |E|N_l l) with increasing integer adjustment. Use the largest l≤n for which n_l≤n (for the initial finite cases any bounded estimate is fine). Then l(n)→∞. Assign each action a to the first nearest net center (ties fixed; measurable finite set). Every sampled action in the corresponding U lies within 2r_l of a, so the piecewise constant full field estimate satisfies, uniformly over θ,
    P(||Fhat_n−F(θ)||_∞ > 1/l(n)+ω_action(2r_l(n)))≤1/l(n).
For each fixed n the estimates depend on finitely many integer counts. This supplies an actual uniform raw confidence radius δ_n→0 and failure ε_n→0 with no quantitative rate claimed, even for a general full-support law on compact A.

Apply the accepted compact approximate-fiber Chebyshev-center estimator: let the target set be {G(θ):||F(θ)−Fhat_n||≤δ_n}, choose its Euclidean Chebyshev center when nonempty, a bounded default otherwise. Its radius limsup ≤r_* by the prior one-sided Hausdorff compactness argument; estimator is measurable because the finite counts admit predetermined center choices. With uniform coverage, bounded target diameter handles failures. Thus R_iid,n²→r_*². This supplies the upper in the general full-support domain as well and completes (1). It does not imply an adaptive inverse-stability modulus.

## 4. Dense nonclosed source subclass: exact fixed-n supremum continuity under every fixed common causal policy

Suppose the original admissible set Θ is not closed, but dense in K, with the above fixed known actual field map and continuous target on K (e.g. the established compact finite-TV-Taylor closure). For any fixed θ,θ′ in K define
    Δ(θ,θ′)=sup_(a∈A) TV(F(θ)(a),F(θ′)(a)),
where probability TV for the finite categorical laws is half their L1 difference. Then
    Δ(θ,θ′)≤(|E|/2)||F(θ)−F(θ′)||_∞ →0
as θ′→θ. This is uniform over allowed actions, not continuity at just an initially selected pose.

For any FIXED state-independent randomized causal policy on A and any common history h before step t, its history-to-action kernel Π_t is the same for both states. Thus the conditional joint next action-category distributions differ in TV by at most Δ: integrate the F-category TV under the same action distribution. Appending the recorded history and any common subsequent randomness cannot increase TV. If P_(θ,t) denotes the whole t-step history law, the standard sequential kernel triangle/contraction bound gives
    TV(P_(θ,t) K_(θ,t), P_(θ′,t) K_(θ′,t))
       ≤ TV(P_(θ,t),P_(θ′,t))
            + sup_h TV(K_(θ,t)(h),K_(θ′,t)(h))
       ≤ TV(P_(θ,t),P_(θ′,t))+Δ.
Here the kernels include the common policy and actual outcomes. The inequality follows by inserting P_(θ′,t) K_(θ,t), contracting under a common kernel for the first term and integrating the conditional kernel difference for the second. Starting from identical pre-sampling randomization and empty observed record yields
    TV(P_(θ,n),P_(θ′,n))≤min(1,nΔ).                         (2)
Equivalently a sequential coupling uses identical actions on shared histories, and conditional finite-category maximal coupling fails with probability at most Δ per step. No continuity of the policy in the history/action is required; merely the same measurable policy kernel at the same history. Any common estimator decision kernel contracts TV as well.

For a fixed n, fixed such policy, and estimator projected into C, the squared loss is bounded. As θ′→θ, G(θ′)→G(θ) and the loss functions on C converge uniformly (compact C). Equation (2) and the bounded-loss TV inequality then imply its actual risk is a continuous function of θ on K. Therefore the supremum risk of that policy/estimator over dense original Θ equals its supremum over K. Infimize over the SAME allowed state-independent policy/estimator class; the finite-n minimax squared risks of Θ and K are equal. In particular the causal asymptotic identity (1) uses exact fibers in the compact closure. A radius-supporting exact field fiber might exist only in the closure; continuity for each fixed n justifies the lower on the dense original class, not a claim of an actual original exact alias or an exchange of n→∞ with per-state approximations. If the allowed policy or action set changes between states, (2) need not apply.

## 5. Optical scope and inherited factorial application

For the known hard-annular exceptional contact fixed mark/pose law, the audited compact TV-Taylor closure supplies exact-limiting-pair factorial raw-mode ambiguity caps. If the allowed action domain is exactly that same calibrated full field domain with admitted full-support iid design, the Chebyshev radius and Jung bounds from the previous compact iid theorem are therefore ALSO limiting upper caps on the optimal common causal design, with limiting identity (1). No sharp optical diameter or attaining exact positive pair is inferred. If another pose outside the observed design, a different spectral mask or efficiency, alternative hardware, or another information channel were allowed, the relevant complete field map/fibers would change; one cannot transfer (1) without re-qualifying that action set and full-support design. No uniform convergence rate, finite causal-vs-iid equality, data or execution.

Independent review requested: equal conditional history-action-mark kernels and Jensen, full-support identification and elementary compact-domain confidence, sequential TV continuity for a fixed common causal policy and dense subclass, same allowed action/domain restrictions and limiting versus finite-risk distinction. This is an incremental statistical corollary of the already accepted compact radius theorem, not a general claim of priority.
