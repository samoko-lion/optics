<!-- Independent mathematical and physical scope reviews PASS for finite nonnegative powers and strict width guard. New proof record. -->

# Finite nonnegative real-power HIT masks: strict single-cross-hull actual log scalar ambiguity in a fixed hard annulus

**New deterministic author extension of the independently checked single-positive-power rational-basis proof, requiring separate math/physical review.** The sufficient width is now independent of how many fixed positive powers a mask uses. This note treats a finite set of strictly positive real shifts plus exponent zero. Negative shifts are not inferred from it; a separate high-reference regularization would be needed. No arbitrary analytic/measurable/rational quotient mask, contact equality or finite-dose result. Actual raw pure spectral scalar only, no optical execution.

## 1. Fixed model and result

Fix known normalized hard annular pupil D_1−D_ρ, 0<ρ<1, calibrated positive nondegenerate [L,S], fixed registered native square, unit admitted gain and zero displacement, arbitrary unknown positive unit joint incident probability P(ds,dx) on [L,S]×K with fixed compact spatial support K having interior. Known fixed mask
  h(s)=c_0+Σ_(β∈B_+) c_β s^β
with distinct finitely many β>0, coefficients real, and 0≤h≤1 on bracket (units absorbed). Actual T/O/M complete mean fields on nonempty open real pose patch; one mutually exclusive same-kernel conditional HIT tag, residual HIT, true pooled MISS, no extra incidence. Define ℓ=(1−ρ)/2,u=(1+ρ)/2, J=[−log u,−log ℓ], and B={0}∪B_+.

We prove genuine positive compact normalized pairs with identical entire actual category fields but distinct true incident ∫log(s/s_ref)dP whenever
  log(S/L)>log(u/ℓ).                                       (1)
In fact the pair nulls the actual optical fields weighted by every s^β, β∈B, so any finite number of predeclared known mutually exclusive legal masks in their finite power span also cannot recover this scalar under (1). These many weighted fields are simultaneously canceled as a sufficient construction, not assumed independently measured. The result does not contradict a different mask, e.g. an affine-log tag, identifying log. No universal arbitrary-label minimum. Contact equality W=|J| not established here.

## 2. Literal Mellin equations and finite rational reduction

Use notation and reviewed actual identities from direct fixed-β single-hull author
  optics_hard_annulus_any_fixed_positive_power_same_kernel_HIT_mask_actual_log_alias_strict_single_cross_hull_two_rational_cross_bases_high_low_moment_rank_20261224.md
  _independent_redteam_audit_20261224.md (6,467 B).
For completeness H^* is true physical clear Mellin; C^* true mixed clipped Mellin. R_j(p)=H^*(p+2j)/H^*(p) rational via actual beta recursion, always in multiplied analytic sense, R_0=1; for j≥1 R_j=p r_j with r_j regular at zero and r_j(0)=H^*(2j)>0. The actual compact-log cross derivative transform D(p)=∫_ℓ^u y^p(−C'(y))dy is entire, equals p C^*(p) on Re p>0. In v=y², a=ℓ²,b=u²,Q=(v−a)(b−v), derivative IBP of v^(p/2)Q^(3/2) gives
  (p+6)D(p+4)=(p+3)(a+b)D(p+2)−pabD(p).
Therefore rational A_j(p),B_j(p), initial (1,0),(0,1), with denominators only p+2h+6, express
  D(p+2j)=A_j(p)D(p)+B_j(p)D(p+2).
For j≥1 A_j(0)=0 and B_j(0)=D(2j)/D(2) by recurrence, D(2)>0. No negative argument of an actual Mellin integral is needed.

There are finite positive column indices j≥1 to be chosen. We seek transforms F_j(p)=∫ s^(−p−2j)f_j(s)ds for a genuine radial polynomial amplitude. As in the prior author eliminate the column0 coefficient by
  F_0(p)=−Σ_(j≥1) R_j(p)F_j(p).                              (2)
Thus the actual unshifted outer clear Mellin row already zero. The unshifted inner remaining rational row, after division by removable p, is
  C_1j=(ρ^(2j+2)−ρ²)r_j(p).
Its unshifted cross multiplied remainder is
  p[D(p) a·F+D(p+2) b·F],
  a_j=A_j(p)/(p+2j)−r_j(p),
  b_j=B_j(p)/(p+2j).                                         (3)
Here rows a,b separate from squared endpoint notation, and F denotes positive-index vector. At p=0, a_j=−H^*(2j), b_j=C^*(2j)/D(2).

For every positive β∈B_+, keep its own pair of shifted entire cross bases D(p+β), D(p+β+2), even if shifted bases between powers coincide or algebraically related. The shifted remaining clear rows and cross rational coefficient rows are exactly
  C_(2,β),j = R_j(p+β)−R_j(p),
  C_(3,β),j = ρ^(2j+2)R_j(p+β)−ρ²R_j(p),
  c_(β),j = [(p+β)/(p+β+2j)] A_j(p+β)−R_j(p),
  d_(β),j = [(p+β)/(p+β+2j)] B_j(p+β).                         (4)
These follow by substituting (2) into the actual shifted clear and (p+β) multiplied cross rows. We impose each cβ,dβ separately zero, a stronger sufficient rational condition that enforces the actual shifted cross sum D(p+β)cβ·F+D(p+β+2)dβ·F=0. All rows are regular at p=0 for β>0. None of these shifted cross transforms need ever enter the constructed F. We do not rely on any linear independence of D(p+β) as entire functions or on observing them.

## 3. Finite DC rank for ALL positive shifts, including coincident cutoff radii

Let r=|B_+|, so the full rational row matrix consists of C1, the four rows in (4) for each β, and a,b in (3), total d=4r+3. Show its DC evaluations across positive integer columns j≥1 span R^d. We use exact moment independence rather than high-order determinant asymptotics.

For rank only, define the same positive auxiliary lower derivative
  tilde g(y)=4/(π y)√[(u²−y²)(ℓ²−y²)], 0<y<ℓ,
  tilde D(q)=∫_0^ℓ y^q tilde g(y)dy for Re q>0,
  tilde C(y)=∫_y^ℓ tilde g(t)dt on (0,ℓ), zero above ℓ.
No physical or observed auxiliary field. Its v-integral uses √(-Q); derivative of v^(q/2)(−Q)^(3/2) has endpoint vanishing when Re q>0 and yields the same recurrence for tilde D. Each β>0 gives the two independent moment pairs
  tilde D(β+2)/tilde D(β)<ℓ²<D(β+2)/D(β)
by positive support means. Also tilde D(q)=q tilde C^*(q) for q>0 by real integration by parts (log lower boundary term y^q log y→0); tilde C ∼(4uℓ/π)log(1/y) near zero. These finite positive-argument facts are all that will enter the rank.

At DC C1,a span H_j=H^*(2j) and ρ^(2j)H_j, b row gives C^*(2j). For each β, R_j(0)=0 gives C2β,C3β equal nonzero fixed multiples of H^*(2j+β),ρ^(2j)H^*(2j+β). The pair cβ,dβ maps by invertible matrix of high/low pairs at β to β C^*(2j+β), β tilde C^*(2j+β). Thus rank is exactly independence of the d moment sequences
  H^*(2j+b), ρ^(2j)H^*(2j+b), C^*(2j+b)    for b∈B;
  tilde C^*(2j+β)                          for β∈B_+.         (5)
Each scaled clear term corresponds to moment of y^b P_clip(y/ρ) times constant ρ^(−b), absorbed by a coefficient. Suppose a real dependence over all j≥1. Then finite signed measure y K_*(y)dy on [0,1] annihilates all powers of y², where
  K_*(y)=A(y)P_clip(y)+I(y)P_clip(y/ρ)+X(y)C(y)+U(y)tilde C(y),
and A,I,X are finite real power combinations of B, U of B_+. Since β>0, all auxiliary log terms integrable; actually y times the combined kernel is integrable through both endpoints. By polynomial uniform density under homeomorphism y↦y², the measure is zero. Interior continuity of kernels and real powers gives K_*(y)=0 on every open interval between cutoffs.

Peel the exact true support scales. On (u,1), only outer clear survives, strictly positive; hence A(y)=0 on an interval. Distinct real powers are independent there (v=log y gives distinct exponentials), so all its coefficients zero. On (max(ρ,ℓ),u), only true C survives, strictly positive, forcing X=0. These intervals nonempty since u>ρ,ℓ. If ρ≠ℓ, on the gap between these two remaining cutoff scales only the larger-support one of inner clear or auxiliary lower primitive survives, strictly positive, forcing its finite power coefficients zero; then the other group zero.

The remaining exceptional coincidence ρ=ℓ=1/3 deserves explicit proof because neither support now isolates. On (0,ℓ) the identity is
  I(y)P_clip(y/ℓ)+U(y)tilde C(y)=0.
If either power sum identically zero, positivity of the other kernel forces the other sum zero. If both nonzero, each has a unique smallest exponent with nonzero coefficient and therefore nonzero asymptotic I(y)∼i0 y^α, U(y)∼u0 y^γ as y↓0, i0,u0≠0 (distinct exponents and finite sums; possibly α=0 but γ>0). Their ratio is asymptotic to (i0/u0)y^(α−γ). Meanwhile actual ratio −tilde C(y)/P_clip(y/ℓ) ∼ −(4uℓ/π) log(1/y) since P_clip→1. No real power is asymptotic to a nonzero multiple of log(1/y): if α−γ≥0 the power/log tends zero; if α−γ<0 its absolute value tends∞. Contradiction. Hence both sums zero, regardless of how many positive exponents or repeated exponents between the two sums. This also handles coincident or overlapping shifted rational bases without any assumption of extra independence there.

All groups thus zero, proving (5) independent, hence full DC rank d. Choose d distinct finite positive indices whose sequence evaluation columns span; existence from finite-dimensional column span, not numeric degree selection. Form the square rational M(p) on those columns, row order C1, all four shifted rows per β, then a,b. det M(0)≠0, inverse rational regular at0. No uniform conditioning in # and values of exponents or pupil ratio.

## 4. Log residue and single-hull exact optical perturbation

On these chosen indices prescribe
  F(p)=M(p)^−1(0,...,0,D(p+2),−D(p))^T,
and F0 by (2). Every clear row and every shifted coefficient cβ,dβ zero by design. Untagged cross bracket (3) zero since D(p)D(p+2)−D(p+2)D(p)=0. Thus all actual component rows for every b∈B vanish on regular Mellin domain. At zero, since R_j=p r_j and all F_j regular,
  F0(0)=0,   F0′(0)=−Σ r_j(0)F_j(0)=a(0)·F(0)=D(2)>0.         (6)
This is prior to spatial lift and proves genuine log contrast. The only nonrational functions in any F_j (including F0) are the two actual unshifted high transforms D(p),D(p+2). Low auxiliary moments and shifted high transforms occurred solely to prove rank or motivate the separate rational constraints, **never** in the source support construction.

Choose common real polynomial q(p) clearing all rational coefficient denominators in representations of F_j as linear combinations of D(p),D(p+2), normalized q(0)=1 since regular at0. This retains homogeneous row nulls and (6). Every resulting entire function is compact distribution transform on the single log hull J: D(p+2) weights the same pushforward real derivative density by e^(−2w), and multiplication by polynomial p is finite-order compact distributional derivative. No convolution of multiple cross hulls. Condition (1) gives room to convolve every such distribution with the same translated narrow nonnegative compact smooth unit bump ψ and place all supports strictly inside [log L,log S]. Thus inverse log coefficients g_j real smooth bounded compact interior; their transforms P_j now retain same rows and P0(0)=0,P0′(0)=D(2)>0.

True real spectral coefficients f_j(s)=s^(2j−1)g_j(log s) satisfy ∫s^(−p−2j)f_j=P_j by real Jacobian. Hence true signed mass ∫f0=0 and ∫log(s/s_ref)f0=−D(2)≠0. Let F(s,z)=Σ_j z^j f_j(s). For each b∈B and literal actual component kernel K0=P_clip,ρ²P_clip(·/ρ),C, the real weighted response ∫s^b K0(rs)F(s,r²)ds is continuous and bounded near0, compact upper support. Its actual Mellin integral equals Σ_j K0*(p+2j)P_j(p−b); set ζ=p−b and restore common H*(ζ+b), inner ρ^(ζ+b), or cross factor 1/(ζ+b). All null by (2)–(4) and solution, on sufficiently right domain away from rational zero factors. Ordinary Mellin uniqueness along one vertical line (Fourier in log radius, L1) yields real zero all r>0 and at zero by continuity. Thus the literal clipped single annular field
  ∫s^b H_ρ(rs)F(s,r²)ds=0
for all b∈B and real r≥0. No native inactive replacement or new measured component.

Unspun spatial lift v(s,x)=Σ f_j(s)(−Δ_x)^jχ(x) for compact smooth unit real nonnegative χ in int K is bounded, real, and has actual marginal f0(s)ds. Total mass zero, true log gap nonzero. Total and each b-weighted actual pre-square Fourier difference vanish by same radial identities; therefore any given fixed legal mask in their linear span has zero tagged HIT difference, likewise residual and true pooled MISS. Whole-bracket positive spectral baseline q0 and smooth unit spatial p0 strictly positive on suppχ admit genuine normalized positive states P±=(q0p0±εv)ds dx for sufficiently small fixed ε>0. Their true spectral marginal differs, log gap −2εD(2) nonzero. One exhaustive outcome per true incident, no fixed q or capture normalization.

## 5. Scope and review dependency

Direct single-power author and independent math audit pinned in §2. The new finite-power extension uses that same actual recurrence/zero-row construction, but rank (5) and the coincident cutoff mixed-power log comparison are explicitly proved here. Earlier multi-hull finite real-power cofactor had a wider sufficient condition growing with number of shifts. Current proof instead gives strict ONE-hull width independent of number of fixed positive exponents; no equality at single width without a separate endpoint regularization. The all-negative/negative-mixed shift case is not claimed here (its low rank branch and rational normalization must use strictly positive moment reference). No arbitrary mask or continuum limit of increasing powers, no covariance or physical shear, finite-count/noisy effect, hardware or numerical execution. Independent math and physical review requested.
