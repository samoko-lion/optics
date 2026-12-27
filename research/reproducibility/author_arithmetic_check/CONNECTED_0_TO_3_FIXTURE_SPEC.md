# Inert exact-arithmetic fixture: connected target 0–3 and fixed-chart versus selected-target redesign

**Pre-run specification only, for independent arithmetic audit and later explicit root authorization.** Every mathematical case below is a worked example in the corrected standalone connected-target proof, especially its last section. The fixture checks exact consequences with rational coefficient algebra, not by sampling a spectrum, evaluating optics or re-proving the classification. The existing rational Hankel/confluence checker is out of scope and has not been replayed. No test implementation or execution is authorized by this note.

## 1. Exact operations and locked inputs

Work over Q in the formal variable s, with fixed interval [1/2,1]. Use stdlib Fraction or equivalent exact operations, coefficients in ascending powers, missing terms identically zero. Compare polynomial vectors, never tolerances or evaluation nodes. For rational rows with common denominator P, check span by Gaussian elimination on numerator coefficient columns; include the ordinary rows P,sP. Use exact long division for a degree guard. Ambient degree 0 through 12 suffices for this bundle (degree 7 largest in the exceptional fixed chart, degree 12 in the three-mask normal test). No root-finder, numerical optimization, data or optical kernel execution.

The L-test coefficient map sends arbitrary affine normal coefficients to the remainder of Σ_i l_i(s)N_i on division by P, plus coefficients of the quotient above degree 2. The Q map uses quadratic normals and quotient degree 3. If P=1, the remainder block is empty. Rank of the kernel pencil means the coefficient-column rank of (u,v) or (u,v,z) for the actual normal u+s v+s² z, **not** the dimension of its solution space. The theorem's physical reserve remains separately proved.

## 2. Counts 0 and 1: the sealed ordinary and single-weight examples

**0.** Use τ=1, a=1, d=0, P=1, target rows (1,0,0). The ordinary numerator basis (1,s) has rank 2; adding all target rows leaves rank 2. Target quotient r=0; no added HIT probability in the exact theorem. There is still an ordinary HIT and true MISS.

**1.** Use the sealed a=1+ε s³, d=0 example at ε=1/8, τ=1, η=1/a. Then P=1 and the residual is s³. Appending a to (1,s) raises rank from 2 to 3 (zero-mask negative control). Use h=1/4+s³/8, the sealed probability scaling formula with k=1,G=1. Exact identity a=3/4+h. The span (1,s,h,sh) has rank 4 and adding the target does not raise it. On [1/2,1], h∈[17/64,3/8], residual at least 5/8; this is a symbolic inequality, not a photon test.

## 3. Fixed two-mask chart and selected two-mask target

Use the exact sealed masks
h_f,1=1/(6s), h_f,2=s²/[6(1+s)],
P=s+s², Q=s⁶+(9/19)s⁵.
Symbolic admission: P∈[3/4,2], h_f,1≤1/3 and h_f,2≤1/12 (s²/(1+s) is increasing), so their sum is at most 5/12. No hardware or spatial support qualification is tested.

### 3.1 Fixed-chart DC versus held full leading span

The numerator columns for 1,s,h_f,1,sh_f,1,h_f,2,sh_f,2 are, in order,
P, sP, (1+s)/6, P/6, s³/6, s⁴/6.
Acceptance: rank 5 and span Π₄, with explicit redundancy 6 sh_f,1=1. Appending Q raises rank to 6.

Check one held confluence as polynomial arithmetic, not a Hankel replay: use p=1/s, h=s²/(1+s), α₁=−1/6, α₂=−1/40. Verify s³p=h+sh after multiplying by P. The next leading row after subtracting E_h+U_h from (U_p−E_{sp})/(α₁z) and removing z has rational weight (α₂/α₁)s⁵p−α₁s³h. Its numerator over P is exactly
(3/20)s⁵+(19/60)s⁶=(19/60)Q.
The held theorem, not this one check, supplies the complete leading numerator space W=Π₄+span{Q}.

### 3.2 Whole-space pairability negative control

Compute W∩s^−1 W by the constraints
coefficient s⁷ in sN = 0,
coefficient s⁵ in sN minus (9/19)·coefficient s⁶ in sN = 0
on N in basis 1,s,s²,s³,s⁴,Q. Acceptance: constraint rank 2, kernel exactly span(1,s,s²,s³) of dimension 4. (The first isolates Q's coefficient; the second isolates s⁴ once the first is zero.) Explicit negatives N=s⁴ and N=Q are in W but sN is not; N=s³ passes. If a two-mask DC span contained W/P, the six-dimensional cap would force equality; each numerator and its s multiple would then have to lie in W. The pairable kernel cannot reproduce Q. This is a two-mask **whole-space** containment obstruction, not impossibility for each selected target or impossibility with more labels.

### 3.3 Selected target has exactly two masks

Use the sealed physical target family a=1+ε Q/P, ad=(δ/P,δ s²), with small prescribed positive factors in its physical proof. Here only the quotient representatives t=(1/P,s²,Q/P) are tested. The target numerators (1,s²P,Q) with (P,sP) give rank 5, so r=3. The fixed existing DC chart does not contain its Q/P row; adding the held complete leading row does. The theorem's one-mask quotient dimension cap excludes one freely designed mask even for complete fields; no photon assertion enters.

L negative: for affine normal components (A,B,C), impose (A+B s²P+C Q)/P∈Π₂. The six-variable map has rank 5 and kernel generated by (A,B,C)=(0,1,0). Highest degrees force C=0 and the slope of B=0; divisibility at formal roots 0 and −1 of P forces A=0. The remaining normal has coefficient rank one, so L fails. These are formal polynomial roots, not physical arguments at s=0.

Q positive: with c=10/19 and b=9/19, the normal (c s,−s²,1) gives exact quotient c(1−s+s²−s³) with zero remainder. The ordered coefficient columns u=(0,0,1), v=(c,0,0), z=(0,−1,0) have determinant −10/19.

Explicit rational realization of the proof's redesign: set
n₁=c(1+s)−b s⁴−s⁵, n₂=−c s−b s³−s⁴, g_i=n_i/P.
With reordered target y=(Q/P,c/P,−s²), verify
y=(c,−c,c−c s)+(−s,1,0)g₁+(0,−s,1)g₂
by coefficient equality. Equivalently g₂=−s²−c+c s and g₁=c/P+c+s g₂. Since |g₂|≤24/19 and |g₁|≤142/57<3 on the interval, k=2,G=3 gives h_new,i=1/6+g_i/36, each in [1/12,1/4] with sum at most 1/2. This is the sealed probability scaling with a pinned rational upper bound.

Acceptance for the new DC numerator list (P,sP,n₁,sn₁,n₂,sn₂): rank 6; adjoining (1,s²P,Q) adds no rank. Adjoining W instead gives rank 7. Independent hand check: among the new six columns, unique degree 6 forces the coefficient of sn₁ to zero in a zero relation, the constant term then forces n₁ to zero, and degrees 5 and 4 successively force sn₂ and n₂ to zero, leaving P,sP independent. Moreover n₁∉W because it contains degree 5 with degree 6 zero. The new selected-target redesign therefore is **not** whole-space replication.

## 4. Count 3: sealed separated monomial ranges

Use P=1 and quotient representatives t=(s⁴,s⁶,s^10) from the sealed physical choices a=16s⁴, η=(2s)^−4, d=ε(s²,s⁶), τ=1 on [1/2,1]. The ordinary+selected coefficient matrix has rank 5, hence r=3. For L the six normal columns produce degrees 4,5,6,7,10,11, all distinct and above 2: rank 6, kernel zero. For Q the nine columns produce degrees 4,5,6,6,7,8,10,11,12, all above 3: rank 8, one-dimensional kernel generated by normal (s²,−1,0). Its coefficient-column rank is 2, not 3. The Q test must reject despite a nonzero quadratic relation.

For the constructive three-mask control take g_i=t_i and h_i=1/8+g_i/16 (k=3,G=1). Each lies in [1/8,3/16], their sum is at most 9/16 and residual at least 7/16. Each target column equals 16h_i−2, so inclusion passes. The numerator columns (1,s,h₁,sh₁,h₂,sh₂,h₃,sh₃) have rank 8, with distinct degrees 0,1,4,5,6,7,10,11 after the trivial offsets are removed.

## 5. Predeclared acceptance log and deliberate negative controls

Later reviewed execution may use these fixed log rows, exact equality throughout:
- zero: base rank 2, with target 2;
- one: base 2, no-mask with target 3, design 4, design+target 4;
- chart: fixed DC 5, fixed+Q 6, pairable dimension 4;
- selected: quotient 3, L-map rank 5 with its normal rank 1, Q determinant −10/19, redesign 6, redesign+target 6, redesign+old-full 7;
- three: quotient 3, L rank 6, Q rank 8/kernel 1/normal rank 2, design 8.

Standalone negative mutations: flip α₂ to +1/40 and recompute the fixed confluent numerator, which must become −(3/20)s⁵+(1/60)s⁶, **not** (19/60)Q. Delete the −s g₂ term only in the second redesigned coordinate, which must give nonzero residual s g₂. The fixed-chart pairability negatives, insufficient zero mask for the one-case and rank-two quadratic obstruction in the three-case are additional intrinsic controls. No floating thresholds, fresh case selection, or hidden Hankel invocation.

**Proof-versus-test boundary.** A passing result would authenticate these finite coefficient identities, ranks, sign conventions and symbolic ideal probability inequalities. It would not re-prove the full connected analytic classification, positive compact physical counterpairs, or experimental realizability; it does not test arbitrary denominators or imply photon/sample-size, stability or finite pose claims. Keep this fixture inert until independent review and explicit root execution approval.
