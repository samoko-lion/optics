# Endpoint binary HIT decoder minimizes the direct target score's conditional second moment

**Archive v114 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below is retained as the original proof record.**

**Bounded exact score-design theorem, pending independent review.** For known positive efficiency and an essentially bounded nonnegative desired target-to-efficiency ratio, the smallest feasible pair of constant HIT decoder endpoints is the unique direct-row second-moment minimum (up to relabeling when the ratio is nonconstant). This concerns one calibrated color-only same-spatial-kernel HIT split and its exact target-row score, not arbitrary optical inference, optimal physical splitter, read count, device or full minimax risk. No execution.

## 1. Fixed actual probabilities and admissible score class

Let q be the known normalized true incident color law, η(s)∈(0,1] the known scalar prewindow efficiency, τ(s)≥0 the desired known preoptical target weight with ∫qτ=1, and a(s)=τ(s)/η(s) an essentially bounded real nonnegative ratio. Let J_s(p)∈[0,1] be the true color-specific source-averaged native-square capture under the fixed calibrated spatial kernel (the same argument applies before integrating source points). One true admitted event survives/detects in the square with conditional probability η(s)J_s(p). On actual HIT a known color-only binary routing assigns T with probability h(s)∈[0,1], other HIT O otherwise, preserving the actual spatial kernel; all true MISS (including efficiency loss) pooled. No extra observation or incident. Use fixed real deterministic decoder scores u on O, v on T, and zero on M. We compare only decoders that synthesize the target conditional color row exactly,

                  (1−h(s))u+h(s)v=a(s)  (q-a.e.),           (1)

so E[Z|p,s]=η(s)J_s(p)a(s)=τ(s)J_s(p). No pose-, morphology- or source-dependent decoder, nonzero MISS score, extra reference arm or different optical kernel is in this class.

Define A=ess inf_q a≥0 and B=ess sup_q a<∞. Since ∫qη a=1, B>0. If A<B, assume without loss u<v by exchanging HIT labels; the constant pair u=v cannot meet (1) for a nonconstant ratio. Feasibility implies u≤A≤a≤B≤v a.e. (because the value in (1) is a convex combination), and for that pair the routing is uniquely h(s)=(a(s)−u)/(v−u) a.e. Conversely these inequalities give a legal routing. Endpoint h_*(s)=(a(s)−A)/(B−A) is admissible, using decoder (A,B). Values on q-null colors can be assigned legally without affecting the stated experiment.

## 2. Exact pointwise optimality

For a true HIT of color s, the second moment of its two-valued decoder is

 (1−h)u²+h v² = (u+v)a−uv
                       = a²+(a−u)(v−a).                  (2)

Thus its conditional variance on HIT is exactly (a−u)(v−a). Since u≤A≤a≤B≤v, both nonnegative factors in that product are minimized simultaneously by u=A, v=B. Consequently the pointwise conditional HIT second moment and variance minimum is attained at the endpoint decoder, with values

          E[Z_*²|s,HIT]=(A+B)a−AB,
          Var(Z_*|s,HIT)=(a−A)(B−a).

This proof permits even signed candidate u,v; the optimizing endpoints are automatically nonnegative. The difference in conditional second moments between any candidate and the endpoint rule is explicitly

 (A−u)(B−a)+(v−B)(a−A)+(A−u)(v−B) ≥ 0.

If the ratio is nonconstant and a candidate attains equality for q-a.e. color, both u=A and v=B are necessary: if u<A, then {a<B} has positive q measure, giving strict positive first term there; likewise v>B and {a>A}. Thus unique minimizing decoder endpoints up to the chosen label ordering; fixed scores and routing then determined a.e. This does not assert strictness at every individual color for every wider interval, or at a color/pose where no actual HIT occurs.

If A=B=a_0, the row is constant. The deterministic score a_0 on every actual HIT (no extra label needed for this row) achieves conditional second moment a_0² and zero HIT-conditional variance. Every candidate reproducing that mean has second moment ≥a_0² by variance nonnegativity, with equality exactly when its actual HIT score is a.s. constant. Decoder values on unused labels are irrelevant. Here normalized τ gives a_0∫qη=1.

## 3. Actual true-incidence and integrated variance reserve

The actual score Z is zero on every true MISS. Multiplying (2) by actual η(s)J_s(p) proves the same endpoint pointwise second-moment minimum conditional on the full incident color and pose (or color/source point and pose), including the real miss process. The common conditional mean τ(s)J_s(p) implies minimum conditional variance as well. After color/source integration, the actual per-incidence endpoint second moment is

 E[Z_*²|p]=∫q(s)η(s)J_s(p)[(A+B)a(s)−AB]ds.

The bracket is nonnegative because it is a conditional second moment. Thus J_s≤1 gives the known safe uniform reserve

 V_end = (A+B)∫qτ − AB∫qη = A+B−AB η_bar,
 η_bar=∫qη.

It obeys V_end≤B because 1=∫qη a≤Bη_bar and A≥0. This can be tighter than the simpler bound Z_*²≤B Z_* and E[Z_*|p]≤1, or V=B. The actual variance may be lower depending on capture and source; V_end is a certified bound, not a measured noise constant. For constant a=A=B the formula reduces to a_0 since a_0η_bar=1, consistent with ordinary deterministic HIT score.

At fixed genuine fresh independent iid real-pose design, the same exact decoded mean field is obtained by every admissible pair. For any given probability-orthonormal pose basis vector psi, the empirical coefficient vector from n true mark scores Z psi has covariance difference relative to the endpoint decoder exactly

 (1/n) ∫ [E(Z²|p)−E(Z_*²|p)] psi(p)psi(p)^T d design(p) ⪰ 0.

The common mean vector cancels; each integrand factor is nonnegative by (2). In particular covariance of the endpoint coefficient vector is PSD≤V_end I/n. All n true marks included, no tag-count denominator. Consequently for the same fixed linear decoder weights of the target raw field, this endpoint choice minimizes the shot covariance within this direct-score class (same population bias). It does not automatically rank broad nonlinear estimator risk or all possible physical spectral label designs, which may retain different additional information or use different observations.

A related scope check: within exactly this freely chosen direct representation class and A<B, any wider pair's label probability h(s)=(a−u)/(v−u) equals (1−h_*) (A−u)/(v−u)+h_* (B−u)/(v−u). Thus its true T/O mark can even be obtained by a known color-independent stochastic garbling of the endpoint mark, leaving pooled MISS unchanged. This is a conditional-label comparison among these feasible direct two-score masks only, not an optimum over all optical measurements or arbitrary non-direct masks.

## 4. Main known-η clear-Airy example

For the fixed calibrated clear-Airy benchmark κ∈[1,2], η(κ)=1/κ, incident target τ=1 and d=0, one has a=κ, A=1,B=2 (positive incident spectrum covering the interval). The endpoint route is exactly h_*(κ)=κ−1 and the score Z_*=I_O+2 I_T, zero on all true MISS, matching the prior exact gain benchmark; no extra count. Its known conditional second-moment reserve is improved to

 V_end=3−2∫_(1)^2 q(κ)/κ dκ ≤2.

For uniform normalized q on [1,2], this is exactly 3−2 log 2, without numerical evaluation. This refines the earlier safe V=2 actual score ledger, not an observed detector measurement or a stronger asymptotic minimax exponent. The exact ordinary nonidentification criterion for incident covariance in that benchmark, and its actual same-incidence matching-tag rescue, are separate previously audited theorems. Known hard-annular cubic/log or other targets have their own a, η and calibrated geometry and are not substituted here. The mask construction is an abstract legal probability under the stipulated equal spatial-kernel actual mark law; no physical passive/causal splitter implementation or throughput equalization is inferred.

This proof compares feasible direct scalar HIT scoring only under known η and target, same true q/source/normalization, fixed same-kernel routing and genuine pooled MISS. No unknown calibration, changed target weighting, real device or practical dose. No computation or execution.
