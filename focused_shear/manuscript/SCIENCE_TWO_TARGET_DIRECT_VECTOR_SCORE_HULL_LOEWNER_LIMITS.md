# Two-target direct vector HIT scores: exact convex hull and limits of covariance optimality

**Archive v115 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below is retained as proof provenance.**

**New exact bounded score-geometry theorem, pending independent review.** For two normalized nonnegative desired target rows under the same known positive nonunit efficiency, a finite mutually exclusive conditional-HIT code with fixed real vector decoder exists exactly when its score hull contains the target ratio range. Unrestricted finite label count has no conditional-covariance Pareto-minimal design for an infinite essential ratio range; at a fixed three-label budget a concrete positive normalized two-target example has no universal pointwise Loewner minimum. These are direct-row representation and actual one-incidence score-covariance results, not minimum labels for general full optical-law recovery, fixed-K Pareto-front existence, arbitrary inference/minimax optimality, hardware or execution.

## 1. Actual same-incidence law and two-target representation

Let q be the fixed known normalized true incident color probability, η(s)∈(0,1] known efficiency, and τ_1(s),τ_2(s)≥0 two known normalized target weights (∫q τ_a=1 for a=1,2). Define bounded nonnegative ratio vector

                   a(s)=(τ_1(s)/η(s),τ_2(s)/η(s))∈R².

Assume measurable essentially bounded rows. At a fixed registered pose the known same spatial kernel yields conditional square capture J_s(p)∈[0,1], including arbitrary admitted color-dependent conditional source profiles. One true incident yields a genuine physical HIT with probability η(s)J_s(p). For each true HIT, a known color-only conditional route chooses exactly one of K mutually exclusive labels with probabilities h_j(s)≥0, Σ_j h_j(s)=1. True MISS, including efficiency losses/off-square incidence, remains pooled. On that exclusive HIT label output fixed vector v_j∈R²; on actual MISS output the zero vector. There is one actual event and one deterministic decoded vector per true incidence, not one count per target or independent color/score channels. Scores may be signed, although the target rows are nonnegative. We compare only direct representations satisfying

                   Σ_j h_j(s) v_j = a(s)       (q-a.e.).    (1)

Then E[Z|p,s]=η(s)J_s(p)a(s)=J_s(p)(τ_1,τ_2)(s), so each component's expected actual raw field is its desired normalized prewindow target weighting. This is not a claim of full-law recovery for masks lacking this exact direct-row property.

## 2. Exact feasible convex hull and minimum labels for direct means

For any fixed finite score list V={v_1,…,v_K}, feasible measurable probabilities satisfying (1) exist iff the essential range of a lies inside conv(V), equivalently a(s)∈conv(V) a.e. Necessity is immediate. For sufficiency, every point of a finite convex hull in R² is in the convex hull of some affinely independent subset of at most three of its points (elementary Carathéodory/linear-dependence elimination). Enumerate these finitely many subsets in a fixed order. Choose the first subset whose closed simplex contains a(s); its unique barycentric coefficients are continuous on that simplex, hence this finite measurable selection gives legal probability rows, with zero weight elsewhere. Duplicate decoder points cause no difficulty (merge them or use the enumeration of independent simplices). Null colors can be assigned any legal distribution.

Consequently the minimum number of distinct HIT scores for *direct mean* recovery is affine-dimension-plus-one for this bounded range in R²:
- One iff a is constant a.e.
- Two iff its range is nonconstant but contained in an affine line: boundedness makes it lie in a closed segment with known finite endpoints, which may be chosen in the nonnegative quadrant for nonnegative a.
- Three suffice for a full affine-dimensional range and fewer cannot contain it. For an explicit nonnegative containing simplex choose M≥ess sup(a_1+a_2)>0 and vertices (0,0),(M,0),(0,M); h_1=a_1/M, h_2=a_2/M and residual 1−h_1−h_2. These are exclusive conditional HIT probabilities.

This count concerns abstract direct two-row representation only; exact full optical laws may identify targets by other mechanisms with fewer labels. It is not a realizability result for a physical spectral splitter or a count of actual detector reads.

## 3. The conditional covariance order and its actual-incidence consequence

On a true HIT of color s, the decoded vector has mean a(s), second moment matrix Σ_j h_j v_j v_j^T, and conditional covariance

           C(s)=Σ_j h_j v_j v_j^T−a(s)a(s)^T ⪰0.

In this direct class, say one design dominates another in the conditional Loewner/Pareto order if C_new(s)⪯C_old(s) for q-a.e. s and the trace reduction is positive on a positive-q-measure set (or weak dominance if equality everywhere is allowed). This is stronger than simply minimizing individual integrated variance of one coordinate; it is an order on the full two-component per-color HIT covariance. Per actual incident, zero score on MISS gives

 E[ZZ^T|p] = ∫ q(s) η(s) J_s(p)[a(s)a(s)^T+C(s)] ds.

Any such conditional covariance dominance therefore implies actual conditional second-moment PSD dominance for every pose and every admitted morphology at the same true q,η and kernel. Because the actual conditional mean field is common, it implies the same actual conditional covariance order. Strictness at a particular pose holds when its actual η(s)J_s(p) gives positive mass to a set with nonzero trace reduction; the conditional-HIT result itself does not assume strictly positive actual capture for every color.

For fixed genuine fresh independent iid real-pose acquisition with known design probability λ and any fixed real pose basis vector ψ(p), consider the empirical joint Legendre coefficient vector n^(-1)Σ_r [Z_r⊗ψ(p_r)]. The actual coefficient covariance difference between two same-mean direct codes is exactly

 (1/n) ∫_D [ ∫ q(s)η(s)J_s(p)(C_old(s)−C_new(s))ds ]
                         ⊗ [ψ(p)ψ(p)^T] dλ(p).

The common full coefficient mean cancels. The integrand is PSD under conditional Loewner dominance (Kronecker product of PSD matrices is PSD). Thus every fixed linear function of these shared actual coefficients inherits the corresponding shot covariance nonincrease, with the same population bias for the direct target fields. All n true incident records are charged, including MISS zeros; no independent target-specific trials. This order does not rank arbitrary nonlinear estimators or optical minimax risk over different mark laws and masks.

## 4. Unrestricted finite label count: exact Pareto-minimality dichotomy

Suppose the essential range of a has infinitely many distinct values. Consider any feasible finite decoder with duplicate scores merged. On a positive-q-measure set of colors its conditional distribution must mix at least two distinct score vectors with positive probability: otherwise its mean a would take only values in the finite score list a.e. There are finitely many score pairs, so one pair j,k with v_j≠v_k has both h_j(s),h_k(s)>0 on a positive-q-measure set. Add the fixed midpoint decoder score z=(v_j+v_k)/2 (if already in the list, use that existing label). Define d(s)=min{h_j(s),h_k(s)}. At each color remove d from the probability of label j and d from label k and add 2d to the midpoint label. Other probabilities unchanged.

This is a legal known conditional-HIT routing: nonnegative, sum one, measurable, at most one new label. Its conditional mean remains exactly the same by 2d z=d(v_j+v_k). The actual conditional covariance difference is

 C_old(s)−C_new(s)
 =d(s)[v_j v_j^T+v_k v_k^T−2 z z^T]
 = (d(s)/2)(v_j−v_k)(v_j−v_k)^T ⪰0,

and its trace is strictly positive wherever d>0 for this distinct pair. Thus every feasible finite decoder of an infinite-essential-range target ratio is dominated by another finite decoder in the conditional Loewner/Pareto order. There is **no Pareto-minimal finite decoder when the label count is unrestricted but each design finite** (for this order). This statement does not require a globally optimal code or a particular source field. If a has finite essential range of L distinct values, a deterministic route to score a(s) itself with those L labels gives C(s)=0 a.e., hence attains the global minimum in this order. Conversely zero conditional covariance forces the random score to equal its mean a.s. at each color (trace is expected squared distance), so the score list must contain a(s) a.e.; at least L distinct decoder values are needed for this zero-covariance design.

The zero covariance bound for an infinite range is still an approachable infimum. Enclose the bounded nonnegative ratios in a rectangle [0,B_1]×[0,B_2] and put a finite rectangular score grid of mesh≤h there. For each color, represent a by product barycentric probabilities on its at most four neighboring grid vertices, with degenerate endpoint conventions. This chooses one exclusive corner label, not two observations. The two decoded coordinates have the correct conditional means and their conditional covariance is diagonal under these product probabilities; each variance is (a_i−l_i)(u_i−a_i)≤h²/4. Thus C(s)⪯(h²/4)I uniformly. Refining the finite known score grid gives arbitrarily small conditional covariance but never attains zero everywhere for an infinite essential range. These are exact mean/covariance constructions, not actual hardware feasibility or a reason one may make label count unbounded in a given device.

## 5. Fixed three-label budget: a sharp positive four-corner obstruction to a universal minimum

The above midpoint dominance permits another label and so does not settle Pareto nondominance within a **fixed** label count. Even for the smallest generally feasible K=3, a single conditional covariance matrix-minimizing design across all colors/contrasts need not exist. Here is a concrete normalized two-target example with nonnegative candidate scores and known nonunit efficiency.

Use a known nonatomic positive incident spectrum q on a compact positive color interval and fixed positive nonunit efficiency η; for concreteness κ uniform on [1,2], η=1/κ (genuine known varying efficiency). Write η_bar=∫qη, c=1/η_bar, A=3c/4, B=5c/4 and d=B−A=c/2. Partition the color law into four known measurable subintervals of equal prewindow detected-color mass η_bar/4 under qη (possible by continuity/nonatomicity; no actual conditioning on observed captures). On these four sets assign the ratio vectors to the four corners of [A,B]², each once. Set τ_i(s)=η(s)a_i(s). These are positive bounded target rows, and each normalizes exactly as

 ∫q τ_i=(η_bar/4)(2A+2B)=η_bar c=1.

This is a full two-dimensional four-corner essential range and needs at least three direct HIT scores. For each chosen corner w, define signs σ_i=+1 if w_i=A, −1 if w_i=B. There is a legal three-score containing triangle with vertices

            w,   w+2d σ_1 e_1,   w+2d σ_2 e_2.

All decoder coordinates are nonnegative since the smallest possible extension value is B−2d=c/4. For any a in the square its barycentric weights on these last two vertices are |a_1−w_1|/(2d)≤1/2, |a_2−w_2|/(2d)≤1/2, and the residual weight at w is nonnegative. This explicitly represents the entire square and therefore every actual ratio color. At the chosen corner w the decoder is deterministic and its conditional covariance equals zero.

If a single feasible three-score design were a **universal pointwise Loewner minimum** over all three-score direct designs, compare it to the corresponding corner-exact triangle for each of the four color intervals in turn. Its covariance would have to be ≤0 on that interval, hence zero there by nonnegativity; altogether zero conditional covariance at all four distinct positive-mass ratio values. As shown in §4 this requires all four vectors to occur in its finite decoder list, impossible with three. Thus this concrete three-label direct mean problem has no universal covariance-minimizing code, even though feasible triangles exist and all used scores can be nonnegative. Four scores attain zero here by routing each corner to itself. We make no claim that a Pareto-nondominated three-label design (rather than one dominating all others), or an optimizer of any particular positive weighted integrated scalar loss over three-label designs, fails to exist. The impossibility is precisely simultaneous pointwise covariance optimality under fixed K=3.

## 6. Scope

These results use one true incident/same known q,η, same physical capture kernel at all conditional HIT labels, pooled true MISS, fixed vector decoder and exactly synthesized two-target conditional row. The convex hull requirement is not a full optical identifiability necessity, and the covariance/Pareto comparisons are not general minimax or arbitrary observation-design results. No claim of positive-frequency realizability by a real causal optical splitter, port count, detector electronics, optimal finite physical dose or evaluation. No computation, data or execution.
