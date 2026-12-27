# Compact actual-iid inverse problems: exact asymptotic Euclidean Chebyshev fiber radius

**Archive v123 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

**Author statistical theorem candidate for independent review.** On a fixed compact physical source model with a continuous full recorded conditional-law map, the limiting minimax Euclidean squared risk under actual fixed-iid pose observations equals the supremum of squared Chebyshev radii of its exact target fibers. This sharpens the previous approximate-fiber diameter upper without claiming an actual optical diameter or a convergence rate. Applies in particular to the already audited exceptional-contact finite-order confidence theorem and its compact weak closure. Scalar targets give half the maximal exact fiber width; symmetric 2×2 covariance tensors use the Euclidean dimension-three Jung factor when only a diameter cap is known. No execution.

## 1. Compact model, full actual iid record, Euclidean target loss

Let K be a nonempty compact metrizable parameter/source model. In the optical application K can be the compact weak joint-source closure in
optics_hard_annulus_exceptional_contact_uniform_finite_mode_TV_Taylor_closure_actual_raw_iid_confidence_fiber_limsup_factorial_cap_20261224.md
under the fixed true spectral marginal, common compact spatial support and uniform projected endpoint finite Taylor closure assumption. We do not assume inverse continuity of separately derived optical components.

Let D be a fixed nonempty bounded real fitting square (its compact closure suffices), with the fixed uniform probability π on poses. The actual single-incident outcome lies in a finite exhaustive label set E (ordinary HIT/MISS, or actual T/O/M, for example); the true recorded pose is included even on MISS. For θ∈K write its COMPLETE conditional observation field
    F(θ)(p)=(P_θ(A=j |p))_(j∈E),    p∈D .
Assume F:K→C(D;R^E) continuous in the uniform norm (coordinate maximum). Every field takes probability-vector values. The actual experiment consists of n true fresh independent records (p_r,A_r), p_r iid π, outcomes drawn from F(θ)(p_r). We count every true incident, not retained tags, and impose the same fixed actual design for all θ. In particular for T/O/M the exact fibers below refer to BOTH actual marked and residual information (the complete recorded field), not a deliberately reduced T-only statistic. Compact-support calibrated optics give the stated continuity of the actual fields as in the prior donor.

Let g:K→R^d be the continuous target (a scalar, real spin/mean vector, or covariance tensor with Frobenius norm via Euclidean embedding). Estimators may report arbitrary Euclidean vectors; equivalently restrict to the closed convex hull C of g(K), as projection onto C cannot increase squared error to any true target. An estimator required to return exactly the target of a single admitted source, rather than a Euclidean point estimate, is a different constrained decision problem. C is compact in finite dimension and consists of PSD covariances if those are the true tensor targets. Randomized estimation is allowed.

Define minimum worst squared risk and its square-root RMSE by
    R_n²= inf_estimators sup_(θ∈K) E_θ ||hat g_n−g(θ)||²,
    R_n=sqrt(R_n²).
For y∈F(K), exact target fiber
    A_y={g(θ): θ∈K, F(θ)=y}
is compact nonempty. Define its Euclidean Chebyshev radius
    r(A)=min_(z∈R^d) max_(a∈A)||z−a||,
    r_* = sup_(y∈F(K)) r(A_y).
A center exists in conv(A): projection onto this compact convex set does not increase distance to any a∈A; minimize the continuous maximum-distance function there. The supremum r_* is finite by compact target range. The theorem is
    lim_(n→∞) R_n² = r_*²,  hence lim R_n = r_*.             (1)
This is a fixed-design asymptotic minimax identity in terms of its exact actual observation-law fibers, not an expression for the optical fibers themselves.

## 2. Every-n lower via the actual same-law fiber and Jensen

Equal F fields give exactly equal complete recorded iid laws at every n. Conversely in this continuous fixed pose experiment equality of actual joint single-record laws implies equality of F almost everywhere under the pose law, hence everywhere on D by continuity/full support. Thus these are genuine statistical fibers.

Restrict any estimator to C by Euclidean projection. For all θ in one exact fiber y its output (including internal randomization) has the same law and hence one mean z_y∈C. Jensen or the elementary squared-distance decomposition gives for every a in the target fiber
    E_y ||hat g−a||² ≥ ||z_y−a||² .
Therefore the worst squared risk restricted to this fiber is at least
    max_(a∈A_y)||z_y−a||² ≥ r(A_y)².
Take the supremum over y, yielding R_n²≥r_*² for EVERY n. This lower permits randomized estimators; randomization cannot improve a Euclidean squared loss against indistinguishable states. No pairwise diameter relaxation is necessary (a fiber may contain more than two relevant support points).

For adaptive causal measurements a corresponding lower holds on any genuine exact shared-law fiber whose conditional observations agree at EVERY action/pose available to that policy, by same-history coupling followed by the same Jensen argument. Equality on this fixed iid fitting law alone is not in the abstract sufficient to claim equality for arbitrary new actions outside it. No adaptive upper/equivalence is asserted.

## 3. Radius of approximate fibers converges to exact supremal radius by compactness

For any vector field y (it need not be continuous, physical or itself in F(K)), define the approximate target fiber
    A(y,δ)={g(θ): θ∈K, ||F(θ)−y||_∞≤δ}
when nonempty. It is compact by continuity of F (the uniform distance to a fixed bounded function is continuous in F). Let
    r_δ=sup_{y: A(y,δ)≠empty} r(A(y,δ)).
Then r_δ≥r_* (take exact image centers) and
    lim_(δ↓0) r_δ=r_* .                                    (2)
Proof: take δ_n↓0 and centers y_n with nonempty fibers and radii attaining or approaching the limsup. Pick anchor states θ_n∈K with ||F(θ_n)−y_n||≤δ_n. Compactness gives a subsequence θ_n→θ_0, hence y_n→y_0=F(θ_0) uniformly, even if y_n were discontinuous functions. The one-sided target set distance from the approximate fiber to A_(y_0) tends to zero:
    sup_{a∈A(y_n,δ_n)} dist(a,A_(y_0)) →0.
Otherwise a subsequence of offending target points has states θ_n′∈K with ||F(θ_n′)−y_n||≤δ_n, dist(g(θ_n′),A_(y_0)) bounded below. Compactness gives a further θ_n′→θ′, then F(θ′)=y_0 and g(θ_n′)→g(θ′)∈A_(y_0), contradiction. A center of A_(y_0) covers A(y_n,δ_n) after enlarging its radius by at most this one-sided distance. Thus their radii have limsup≤r(A_(y_0))≤r_*. This proves (2) with no rate or continuity of an inverse. In particular even wildly varying empirical field centers cause no difficulty if their near-fibers are nonempty.

## 4. Uniform actual raw confidence and the attaining asymptotic upper

We need only uniformly consistent estimates of the FULL actual recorded conditional-law field, not a Fourier inversion. In the fixed optical model the point-kernel continuity and compactness give a uniform pose Lipschitz bound as in the previous confidence theorem. More generally compact F(K) in C(D) has a uniform pose continuity modulus, say ω_pose(h)→0: take a finite sup-norm approximation net of the compact image, use uniform continuity of its finite functions. This is a forward, not inverse, regularity statement.

For actual n iid records, partition D into K_n×K_n equal pose-mass cells C_l, with K_n=max(1,floor(n^(1/8))). For every actual category j∈E set
    Fhat_(n,j)(C_l)=(K_n²/n)Σ_r 1_{p_r∈C_l, A_r=j}.
This is an unbiased estimate of that cell's conditional pose-average probability, using known pose mass K_n^−2, NOT dividing by a random captured or cell sample count. For any fixed category/cell Hoeffding on the unscaled Bernoulli empirical average gives the tolerance t_n=n^−1/8 bound; union over all cells and all finite E yields
    P(uniform cell-average error >t_n)
        ≤ ε_n=2 |E| K_n² exp(−2 n t_n²/K_n⁴) →0 .
The common uniform pose modulus bounds within-cell population error, so with a fixed square-diameter factor C_D,
    sup_(θ∈K) P_θ(||Fhat_n−F(θ)||_∞>δ_n)≤ε_n,
    δ_n=t_n+ω_pose(C_D/K_n) →0 .                           (3)
These are actual raw true-count scores. Piecewise constant estimates need not be exact probability fields; bins at their boundaries use one fixed convention. The optical Lipschitz case replaces ω_pose by a fixed linear bound. These exponents are a convenient confidence construction only and are not asserted optimal.

On the data construct A_n=A(Fhat_n,δ_n). If nonempty output a Chebyshev center of this compact target set in C, otherwise a fixed point of C. For fixed n the cell-category counts take finitely many possible vectors, so one may fix center choices for those finitely many observations in advance, ensuring measurability without a numerical inverse algorithm. This rule is an actual finite-data admissible estimator, not an assumption that an optical fit is efficiently computable. On the event in (3) the true target is in A_n and its error is ≤r_{δ_n}. On failure both the output and truth lie in C, whose diameter equals the diameter D_all of the compact target range g(K), so error is ≤D_all. The squared risk upper is uniform:
    sup_θ E_θ||hat g_n−g(θ)||²
         ≤ r_(δ_n)² + D_all² ε_n .
Using (2),(3) yields limsup R_n²≤r_*² and the lower proves (1). No quantitative modulus for r_δ−r_* and hence no convergence rate to the asymptotic floor arises from this argument. A confidence ball of radius at most r_δn about the chosen center covers the target with probability ≥1−ε_n on nonempty reported fibers. The exact radius, rather than a crude entire diameter, is the decision-theoretically correct limiting point-estimation quantity for squared Euclidean error.

## 5. If the original source class is not itself closed

For completeness, suppose the original admissible class Θ is dense in the compact model K=closure(Θ), with the same continuous F and g on K. In the actual fixed iid finite-category pose experiment the following justifies using closure fibers for minimax, even if a boundary state is not admitted literally.

For a single actual record law P_θ(dp,j)=π(dp)F_j(θ)(p), weak parameter convergence in K implies
    TV(P_θ,P_θ′) ≤ (|E|/2)||F(θ)−F(θ′)||_∞
(where TV is probability total variation distance). For fixed n iid product, TV distance ≤n times this by elementary product coupling. Since estimators can be projected into compact C, the squared loss is uniformly bounded; moreover as g(θ) varies continuously its squared-distance loss on C converges uniformly. Thus for every fixed n and every such (possibly randomized) estimator its risk is a continuous function of θ on K: combine the bounded-loss total variation bound, the pointwise target continuity, and if randomized integrate its same decision kernel. Supremum risk over dense Θ equals supremum over K for each estimator, then their minimax values agree at every fixed n. Consequently (1) holds with exact fibers of the COMPACT CLOSURE even when Θ itself is nonclosed. A lower witness may occur only in the closure; the continuity argument, not an assertion that it was an original exact pair, gives the lower in the original fixed-iid model. This extension is for the fixed iid recorded law, not a general statement of adaptive product-law continuity over unspecified control spaces.

## 6. Self-contained Euclidean diameter-to-radius cap and factorial application

For any nonempty compact A⊂R^d with diameter D_A,
    r(A) ≤ D_A sqrt[d/(2(d+1))]                            (4)
for d≥1; a singleton has zero radius. This is the classical Euclidean Jung bound; a short proof fixes the normalization. Take a smallest enclosing ball centered at z with radius r>0. The center lies in the convex hull of the active boundary set S={a∈A:||a−z||=r}. Otherwise strictly separate z from conv S, giving a direction v with (a−z)·v uniformly positive on S. By compactness the same positive margin persists on a sufficiently near-active neighborhood; moving z a small amount toward v strictly decreases their squared distances, while the remaining points have a fixed radius reserve and remain strictly inside. This contradicts minimality. By finite-dimensional Carathéodory choose at most ℓ≤d+1 active points a_j with nonnegative weights β_j summing to one and Σβ_j a_j=z. All have distance r, and the usual Euclidean weighted variance identity gives
    r²=Σβ_j||a_j−z||²
       =(1/2)Σ_(i,j)β_i β_j||a_i−a_j||²
       ≤(D_A²/2)(1−Σβ_j²)
       ≤(D_A²/2)(1−1/(d+1)).
This proves (4), not a claim that optical target fibers attain equality. For targets in a known affine subspace replace d by its dimension. In the scalar case the exact radius of a nonempty compact set is half its diameter (center the min/max), so (1) recovers exact limiting scalar RMSE = half the largest exact fiber width, generalizing the earlier finite-alphabet closure result.

For the audited exceptional-contact finite-mode closure model, let a=t_* and r_m=k_m+3. Its exact limiting-pair normalized raw spin, mean and trace diameter caps (only for the respective assumed modes) are
    δ_2=16R²(aR)^(2r_2)/(2r_2+2)!,
    δ_1=4R(aR)^(2r_1)/(2r_1+1)!,
    δ_0=8R²(aR)^(2r_0)/(2r_0+2)! .
They hold on exact fibers of the FULL actual T/O/M field because such equality in particular gives the actual union field equality needed in the earlier proof. No need for a noisy cross-component reconstruction. Apply (1),(4):
- For normalized raw spin as a two-dimensional Euclidean vector under the mode-2 regularity closure, limiting minimax RMSE ≤δ_2/√3. For a scalar directional spin component, ≤δ_2/2 (or half its sharper actual exact fiber width). This is about raw spin; it is central spin only if the respective true means are identical/independently controlled.
- For a full real symmetric 2×2 central covariance with Frobenius norm, if all required mode bounds or equivalent independent constraints apply, put d_S=δ_2+2Rδ_1 and d_T=δ_0+2Rδ_1. The previous exact centering cap gives diameter
      D_Σ=sqrt[(d_S²+d_T²)/2],
  using spin and trace coordinates. Embed Σ as (Σ11,Σ22,√2 Σ12) in R³; thus the limiting covariance minimax RMSE ≤sqrt(3/8) D_Σ by (4). If a genuine fixed common central trace within every exact fiber is separately imposed, use affine dimension at most two and its corresponding diameter cap instead. If both true means and central traces are fixed in the fiber, D_Σ≤δ_2/√2 and hence limiting RMSE≤δ_2/√6. None of these factorial caps assumes a saturating optical fiber or equality of covariances at finite k.

These are upper bounds on the exact limiting radius in (1), not identified numeric optical fiber sizes or a claim that a fixed finite k gives uniformly zero error. For a joint larger target tensor vector use its actual Euclidean embedding dimension and compatible exact diameter bounds; do not mix different modes/targets without their independent known reserves.

## Scope

Compact true source model (or dense subclass with the fixed-iid risk continuity above), continuous full actual recorded conditional-law map on fixed uniform real poses, continuous finite-dimensional Euclidean target, bounded reporting range, true n charged incidences. The exact minimax radius identity uses the actual experiment's complete conditional fields; no arbitrary causal upper, no new equality for hidden optical channels or inverse continuity, no convergence rate, no sharp optical diameter, numerical computation or hardware claim. Independent review requested for Jensen exact fibers, approximate radius limsup, actual histogram coverage/measurability, fixed-n closure continuity, Euclidean Jung proof and factorial covariance scope. No execution.

### Classical geometric credit
Chebyshev centers/radii of deterministic observation-feasible target sets are classical optimal recovery, not claimed new here. Public Truth verified Mahmood Ettehad and Simon Foucart, *Instances of Computational Optimal Recovery: Dealing with Observation Errors*, SIAM/ASA Journal on Uncertainty Quantification 9 (2021), DOI 10.1137/20M1328476, https://foucart.github.io/publi/OR_Uncertainty_v2.pdf, §1 equations (2), (3), (7), and Cohen, Dahmen, DeVore, Fadili, Mula, Nichols, arXiv:1903.07938v1 §1.2 equations (1.11)–(1.14), for closely related deterministic global fiber-radius recovery. This note's distinct scope is the proved passage from complete recorded fixed-iid statistical laws and actual uniform raw confidence to their exact limiting squared-risk radius, with the optical factorial cap applied only under its own compact closure. No novelty/priority claim for the classical geometry or the general statistical principle.
