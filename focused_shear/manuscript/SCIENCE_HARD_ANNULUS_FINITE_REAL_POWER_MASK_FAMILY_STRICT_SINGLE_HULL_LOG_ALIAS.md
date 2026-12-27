<!-- Independent mathematical and physical scope reviews PASS for finite real-power masks, strict single-cross width only. New proof record. -->

# Finite real-power HIT masks including negative exponents: strict single-cross-hull actual log alias by high-reference rational elimination

**New author extension, independent hostile math and physical scope review required.** This explicitly addresses negative real exponents without evaluating the auxiliary low-branch Mellin integral at any nonpositive order. The method is a high-positive-reference modification of the independent PASS direct positive-power single-hull proof, and the immediately separate finite positive-power expansion. No arbitrary masks, equality-width, numerical optics, covariance or statistics.

## 1. Model/result and notation

Same fixed calibrated normalized hard annulus 0<ρ<1, ℓ=(1−ρ)/2,u=(1+ρ)/2, unit true gain, zero displacement, positive calibrated nondegenerate [L,S], fixed registered native square, compact spatial admission K with interior, broad arbitrary unknown unit joint incident probability P(ds,dx). Fixed known legal same-kernel HIT mask h(s)=Σ_(b∈B_h)c_b s^b, B_h a finite set of distinct real powers including possible negative ones, real coefficients, pointwise 0≤h≤1. Put B={0}∪B_h, m=|B|, B_*=B apart from zero. For
  log(S/L)>log(u/ℓ)                                         (1)
we construct genuine positive normalized compact joint pairs with exactly identical actual full T/O/M fields and different true log(s/s_ref) incident scalar. In fact simultaneous true fields weighted by every s^b, b∈B, vanish for their difference, so any finite known legal exclusive same-kernel masks in that finite power span have same-labeled actual laws as well. Negative exponent bounded on positive compact bracket, no other physical change. Count of powers no longer grows the sufficient width. Strict equality not claimed and no arbitrary-mask minimum.

Write a=ℓ²,c=u² to avoid confusing exponent b with endpoint; Q(v)=(v−a)(c−v). Actual clear Mellin H^*(z) and actual cross C^*(z) for Re z>0; compact entire D(z)=∫_ℓ^u y^z(−C'(y))dy, D(z)=zC^*(z) on actual Mellin domain. Literal physical mixed derivative as in prior proof and true recurrence
  H^*(z+2)/H^*(z)=z(z+1)/[(z+2)(z+4)],
  (z+6)D(z+4)=(z+3)(a+c)D(z+2)−zacD(z).                    (2)
Both are used only as multiplied analytic identities at positive Mellin arguments when restoring actual rows; D recurrence also holds entire by its actual finite compact derivative integral. Let unshifted R_j(p)=H^*(p+2j)/H^*(p) rational, R_j=p r_j for j≥1, r_j(0)=H^*(2j), R_0=1. Let unshifted two-basis rational A_j(p),B_j(p) satisfy D(p+2j)=A_j(p)D(p)+B_j(p)D(p+2); j≥1 A_j(0)=0, B_j(0)=D(2j)/D(2). These are from the direct positive-power math PASS.

Choose one fixed integer J_*≥1 large enough that
  q_b=2J_*+b>0 for every b∈B.
Only columns j≥J_* and j=0 will be used. Final finite subset chosen below. Thus ALL moment sequences used for rank, including the auxiliary low primitive, have strictly positive Mellin arguments. No negative-order low Mellin evaluation or continuation is required.

## 2. Unshifted elimination and rational high-reference shifted rows

As in the reviewed single-hull proof, eliminate one column by
  F_0(p)=−Σ_(j≥J_* selected) R_j(p)F_j(p).                    (3)
The actual unshifted outer row zero; remaining inner rational row and unshifted cross coefficient rows are
  C_1j=(ρ^(2j+2)−ρ²)r_j(p),
  v_j=A_j(p)/(p+2j)−r_j(p),
  w_j=B_j(p)/(p+2j).
The latter give the actual p-multiplied unshifted cross remainder p[D(p)v·F+D(p+2)w·F]. At zero v_j(0)=−H^*(2j), w_j(0)=C^*(2j)/D(2). R_j=p r_j exactly; that simple zero is central to the negative-shift regularization below.

For each fixed b∈B_* (including negatives), define rational shifted clear ratios R_j^{[b]}(p) by recurrence product normalized at positive reference J_*, so in the multiplied sense for sufficiently right Re p
  H^*(p+b+2j)=R_j^{[b]}(p) H^*(p+b+2J_*).
For j≥J_* forward products are regular at0 and
  R_j^{[b]}(0)=H^*(b+2j)/H^*(q_b).
For j=0 inverse product is
  R_0^{[b]}(p)=∏_(h=0)^(J_*−1)
       [(p+b+2h+2)(p+b+2h+4)]/[(p+b+2h)(p+b+2h+1)].
The denominator factors have distinct roots −b−n, n=0,...,2J_*−1, so pole at p=0 at most simple even if b is negative integer (cancellations may remove it). In particular p R_0^{[b]} is regular at0; define σ_b=lim_(p→0)p R_0^{[b]}(p), possibly zero. We do not evaluate the physical Mellin integral H^*(b) anywhere.

The two remaining shifted clear rows after (3) are precisely
  C_(2,b),j = R_j^{[b]}(p)−R_0^{[b]}(p)R_j(p),
  C_(3,b),j = ρ^(2j+2)R_j^{[b]}(p)−ρ²R_0^{[b]}(p)R_j(p).       (4)
Their regularity at0 for every real b≠0 follows from R_j=p r_j canceling the possible simple reference-inverse pole. At zero, subtracting appropriate multiples of the base v row (v_j(0)=−H^*(2j)) yields precisely the two DC sequences H^*(b+2j)/H^*(q_b) and ρ^(2j+2) times that. Explicitly the original (4) values are the high j reference moment minus σ_b H^*(2j) (times ρ² for the inner subtraction), so this row-span assertion is exact.

## 3. Shifted cross rational bases at the high reference; no low branch beyond positive arguments

For every b∈B_* define A_j^{[b]}(p),B_j^{[b]}(p) expressing the actual high transform using the reference pair:
  D(p+b+2j)=A_j^{[b]}(p)D(p+b+2J_*)+
            B_j^{[b]}(p)D(p+b+2J_*+2).                        (5)
Initial pairs j=J_* and J_*+1 are (1,0),(0,1). For j≥J_*, forward recurrence (2) uses denominators p+b+2h+6, all nonzero at p0. For j=0 use backwards recurrence, solving for D(p+b+2h) from the next two moments:
  D(p+b+2h)=[(p+b+2h+3)(a+c)D(p+b+2h+2)
             −(p+b+2h+6)D(p+b+2h+4)]/[(p+b+2h)ac].
Induction backwards proves the common denominator of the two coefficients at any 0≤h<J_* divides a nonzero real constant times ∏_(k=h)^(J_*−1)(p+b+2k), because the previous next-two expressions both have denominators dividing the product from h+1 onward. Each such factor occurs at most once; in particular both j=0 coefficients have at most a simple pole at p=0, even for negative even exponents with an intermediate zero. Define finite residues α_b=lim p A_0^{[b]}(p) and δ_b=lim p B_0^{[b]}(p), possibly zero. This construction uses rational recurrence for actual D only; it does NOT integrate the low branch at low reference p+b.

The actual shifted cross Mellin row at regular right-domain p is C^*(p+b+2j)=D(p+b+2j)/(p+b+2j), including j=0. Substitute (3), then (5). Its two coefficient rows are
  c_(b),j = A_j^{[b]}(p)/(p+b+2j)
              − A_0^{[b]}(p)R_j(p)/(p+b),
  d_(b),j = B_j^{[b]}(p)/(p+b+2j)
              − B_0^{[b]}(p)R_j(p)/(p+b).                    (6)
Both rational and regular at0 because b≠0 (so p+b nonzero at0), b+2j>0 on selected j, and backward possible simple pole canceled by R_j=p r_j. They multiply the actual two high bases in (5) after elimination. Enforcing them each separately zero is a sufficient algebraic strengthening of the actual cross zero, not asserting two independent measured channels or independence between bases for differing powers. At p=0 their values are
  A_j^{[b]}(0)/(b+2j) − (α_b/b)H^*(2j),
  B_j^{[b]}(0)/(b+2j) − (δ_b/b)H^*(2j).
Thus again appropriate multiples of the base v row erase the reference-pole correction; the DC rank reduces to the pure high-reference two coefficient rows stated. We have not multiplied any actual cross transform into these rational rows.

For rank ONLY use the same positive auxiliary low derivative
  tilde g(y)=4/(π y)√[(u²−y²)(ℓ²−y²)] on 0<y<ℓ;
  tilde D(z)=∫_0^ℓ y^z tilde g(y)dy for Re z>0;
  tilde C(y)=∫_y^ℓ tilde g(t)dt, zero above ℓ.
At positive q_b and all q_b+2n≥q_b>0, integrating derivative of v^(z/2)(−Q)^(3/2) gives the SAME forward recurrence (2); no backward extrapolation is used for this auxiliary object. On selected j≥J_*, all needed pairings are at b+2j=q_b+2(j−J_*)>0, so
  tilde D(b+2j)=A_j^{[b]}(0)tilde D(q_b)+B_j^{[b]}(0)tilde D(q_b+2).
Analogous actual D equality from (5). Since positive high/low integrals at q_b have support y²>ℓ² and y²<ℓ² respectively,
  tilde D(q_b+2)/tilde D(q_b)<ℓ²<D(q_b+2)/D(q_b),
the pair matrix is invertible. Real positive-domain IBP tilde D(q)=q tilde C^*(q) holds for q>0, since lower boundary y^q tilde C(y)→0 (log growth). Therefore the corrected two rows of (6) at DC span exactly C^*(b+2j),tilde C^*(b+2j), using only positive arguments throughout. In particular even when b<0 it is NOT necessary to define tilde D(b), tilde C^*(b), or either at nonpositive orders; backward (5) was used only to compute actual rational coefficient for column0.

## 4. Exact DC rank and all-real power sums, including coincident ρ=ℓ

Total rational rows d=4m−1: C1,v,w and four rows (4),(6) per b∈B_*. From items above and nonzero constant row scalings, their DC evaluation independence is exactly linear independence across j≥J_* of
  H^*(2j+b), ρ^(2j)H^*(2j+b), C^*(2j+b)    for b∈B;
  tilde C^*(2j+b)                          for b∈B_* .        (7)
All arguments positive by chosen J_*. For scaled clear moment, under y=ρz the kernel y^b P_clip(y/ρ) contributes constant ρ^b relative to that named sequence, absorbed. A putative dependence means the finite signed measure y^(2J_*−1) K_*(y)dy on [0,1] annihilates all polynomials in y², with
  K_*(y)=A(y)P_clip(y)+I(y)P_clip(y/ρ)+X(y)C(y)+U(y)tilde C(y),
A,I,X finite real power sums over B, U over B_*.
This signed measure is finite even with negative shifts: each exponent b satisfies 2J_*+b>0, and the only additional possible singular factor is tilde C(y)=O(1+|log y|) near 0. Under the homeomorphism y↦y² polynomial uniform density gives zero measure, hence K_*=0 on open positive intervals by continuity. This uses no Mellin integral at zero or negative order.

On (u,1), only positive outer clear survives, forcing A identically zero by independence of exponential functions after log coordinate. On (max(ρ,ℓ),u), only true physical cross positive survives, forcing X=0. If ρ≠ℓ, the open gap between their cutoffs peels the larger of inner clear vs auxiliary low, then the other. If ρ=ℓ, remaining
  I(y)P_clip(y/ℓ)+U(y)tilde C(y)=0     (0<y<ℓ).
If one sum zero, positivity forces both zero. Otherwise as y↓0, each nonzero finite real-power sum has a unique smallest exponent with nonzero coefficient, so I/U∼k y^d0 for a real d0 and real k≠0. Since P_clip→1 and tilde C(y)∼(4uℓ/π) log(1/y), this ratio cannot equal −tilde C/P: y^d0/log tends zero for d0≥0, infinite absolute value for d0<0. This argument does not assume signs or positivity of exponents, and handles all overlaps between the two finite exponent sets. Therefore all coefficients zero. The rational bases may overlap between shifts; the proof did not assume their independence, only exact DC row rank by moments.

Select d finite distinct positive j≥J_* whose column evaluations span R^d, by elementary finite-dimensional linear algebra. Form M(p) rows C1, all four shifted rows per nonzero b, then v,w. From regularity and rank, M inverse a real rational matrix regular at0. The selection is existential, no numerical sweep or uniform conditioning.

## 5. Single-hull null and true positive log alias

On selected columns prescribe
  F(p)=M(p)^−1(0,...,0,D(p+2),−D(p))^T
and F0 by (3). All clear/shifted coefficient constraints zero, unshifted cross p[D(p)D(p+2)−D(p+2)D(p)]=0. Thus every physical component row for each shifted b and unshifted b=0 nulled. At p0, derivative as before
  F0(0)=0, F0′(0)=−Σ r_j(0)F_j(0)=v(0)·F(0)=D(2)>0.
No negative-shift residue remains in this equation or spoils the log contrast. Importantly the high-reference D(p+b+2J_*) pair and aux low objects were used only in row equivalences/rank, whereas constructed F_j and F0 involve **only unshifted actual D(p),D(p+2)** as nonrational functions. Common real polynomial clearing their rational coefficient denominators regular at0, with its value normalized1 at0, produces compact real distribution transforms on the same one hull J=[−log u,−log ℓ]. No convolution of multiple cross transforms. Under strict (1) common translated narrow smooth unit bump convolution places all inverse densities g_j smoothly and boundedly inside [log L,log S]. Every row null and derivative retained. True f_j(s)=s^(2j−1)g_j(log s), exactly ∫s^(−p−2j)f_j=P_j. Thus actual scalar masszero and nonzero log pairing −D(2).

For any b∈B and literal physical kernel K0=P_clip,ρ²P_clip(·/ρ),C, weighted real compact-upper-supported response ∫s^b K0(rs)Σ r^(2j)f_j(s)ds has Mellin sum Σ K0*(z+2j) P_j(z−b). Choose Re z sufficiently large so p=z−b far right, p+b>0, no poles/zeros of finite rational denominator factors. Restoring common clear H^*(p+b+2J_*) (or unshifted H^*(p)) and inner ρ^(p+b), and cross actual D/(p+b+2j), gives zero directly by constructed row identities. Since s^b bounded on compact positive band, Fubini and ordinary Fourier uniqueness along fixed right vertical line valid; continuity yields zero at all real r≥0. Thus true clipped normalized annular component sum zero for every named b. No native continuation beyond physical support.

Unspun v_source(s,x)=Σ f_j(s)(−Δ_x)^jχ(x) for compact smooth unit spatial bump χ has true spectral marginal f0 and zero total mass, true log difference nonzero. Its actual b-weighted pre-square Fourier vanishes for all k, so same known mask h finite combination gives exact actual tagged field null, ordinary total null and thus residual HIT and true pooled MISS null. Positive whole-bracket spectral baseline times smooth unit spatial density with strict reserve on suppχ admits ±ε perturbation, genuine nonnegative normalized compact worlds; true incident log gap −2εD(2)≠0. No per-color mass-fixed perturbation or supplied spectral marginal.

## 6. Proof status / exact inheritance

Direct positive-power strict single-hull author and independent math audit:
  optics_hard_annulus_any_fixed_positive_power_same_kernel_HIT_mask_actual_log_alias_strict_single_cross_hull_two_rational_cross_bases_high_low_moment_rank_20261224.md
  same stem _independent_redteam_audit_20261224.md (6,467 B).
Separate finite nonnegative-power single-hull extension:
  optics_fixed_hard_annulus_finite_nonnegative_real_power_combination_same_kernel_HIT_masks_actual_log_alias_strict_single_cross_hull_rational_basis_moment_rank_20261224.md .
Earlier finite real-power multiple-hull proof:
  optics_fixed_hard_annulus_finite_real_power_combination_same_kernel_HIT_mask_strict_multiple_cross_hull_actual_log_scalar_alias_general_Mellin_shift_rank_endpoint_polynomial_gap_20261224.md .
New needed work in this donor is explicit high-reference regularity of shifted clear/cross elimination (at most simple col0 rational poles canceled by R_j) and all-positive-argument auxiliary rank at arbitrary real powers. The proof above gives these independently, using direct single-hull recurrence only as antecedent. No assertion that negative low branch can actually be integrated at nonpositive arguments, and no such continuation used. Width strict only, legal finite masks fixed, unknown broad incident spectrum. No equality at single hull, arbitrary masks or infinite power sums, quantitative reserve, noisy/count, centered covariance, hardware or optical execution. Independent review requested.
