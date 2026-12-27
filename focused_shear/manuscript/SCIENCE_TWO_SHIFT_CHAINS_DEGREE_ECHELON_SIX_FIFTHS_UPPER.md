**New recovery-stage document, independently statically audited; not an original historical byte stream.** Exactly two ordinary rational relative chains, including overlapping dominant ranges, degree echelon/parity moment slot bound gives extra per-block DC masks ≤m+floor((m+1)/5)+2. Asymptotic upper 6/5 relative to target-optimal complete two-chain chart, not general or matching.

# A 6/5 asymptotic per-block DC upper for exactly two Airy shift chains

**Analytic candidate, pending independent audit.** For a complete analytic chart whose ordinary span consists of exactly two shift chains, the general \(4/3\) upper from rational intersection can be improved to \(6/5\) asymptotically. The improvement uses degree-echelon Taylor pivots and does not assume the original dominant degree runs are disjoint or adjacent. No matching two-chain family, general-m upper, detector design or finite-dose statement follows.

## Model and precise bounds

Use the exact admitted known exterior separated-band Airy model of the earlier fixed-chart results: globally analytic calibrated color-only masks and positive known true-incidence weights on active blocks, common known clear Airy, phase and square, complete ordinary field and fixed exterior supplied on both sides of the comparison. The compressed design is given the added categories' ordinary shifted first/second DC moments **separately per active block**. The exact target weights can be blockwise analytic; we cover the whole complete-chart leading space, hence every selected target that chart identifies. Masks may be analytically redesigned and rescaled into strictly positive exclusive probabilities with residual HIT and true pooled MISS, no additional independent photon record. Let \(n=\dim A=m+1\) for the independent complete chart, ordinary 1 included. An upper relative to m is a ratio of optimal counts only if the given complete chart is optimal for the target.

Assume the ordinary shift decomposition has exactly two chains with nonzero analytic carriers:
\[
 A=p_1\Pi_{a-1}\oplus p_2\Pi_{b-1},\qquad
 A+sA=p_1\Pi_a\oplus p_2\Pi_b,\qquad n=a+b .
\]
Here \(\Pi_j\) denotes all real polynomials through degree j. If \(p_1,p_2\) are linearly independent over \(\mathbb R(s)\), their individual full nested chains are independent and exhaust W, and a cover with m DC masks exists using the earlier forced-vector construction for the actual ordinary row. Otherwise write the reduced rational quotient \(p_2/p_1=P/Q\) with real coprime nonzero polynomials; set \(r=\deg P,\ q=\deg Q\). Put
\[
 D_A=\max(q+a-1,\ r+b-1),\quad h=D_A+1-n\ge0,\qquad
 d=\max\{0,\min(2a-r,\ 2b-q)\}.
\tag{1}
\]
Then the full leading space admits a per-block DC cover with
\[
 k_{\rm DC}\le m+
 \min\left\{\left\lceil\frac{h+3}{2}\right\rceil,\ 1+\left\lceil\frac d2\right\rceil\right\}
 \ \le\ m+\left\lfloor\frac{m+1}{5}\right\rfloor+2 .
\tag{2}
\]
If \(d=0\) the direct complete nested-chain cover improves this to \(k_{\rm DC}\le m\). The last bound shows a 6/5 asymptotic upper in this two-chain class. The number of exterior gaps does not enter this **exact** algebraic constant; no stability when gaps shrink is claimed. In the earlier adjacent-degree setting the more precise \(m+\lceil q/2\rceil\) still applies.

## 1. Normalize by the actual common denominator, then use degree-echelon runs

By a polynomial Bézout identity there is a common analytic carrier \(p\) with \(p_1=pQ,\ p_2=pP\). In particular if A includes the actual constant one, \(1=pH\) with
\[
 H\in A_P:=Q\Pi_{a-1}+P\Pi_{b-1};
\]
H is a real polynomial with no zero on J, of degree at most \(D_A\), and \(A_P=HA\). This accounts for, rather than discards, the actual ordinary reference row. Multiplication by H commutes with multiplication by s and with the z-dependent row operations defining leading modes, so \(W_P=HW\) is the complete leading numerator space. The two given direct decompositions imply
\(\dim A_P=n\), \(\dim(A_P+sA_P)=n+2\). Maximum degree in \(A_P\) is exactly \(D_A\), since individual highest-degree products are in the span. Hence \(D_A+1\ge n\).

Choose a real degree-echelon polynomial basis \(F_i\) of \(A_P\), meaning its highest degrees \(e_i\) are distinct (use Gaussian elimination on the polynomial coefficient vectors). Let \(\mathcal E=\{e_i\}\). For every degree in \(\mathcal E\cup(\mathcal E+1)\) there is a polynomial in \(A_P+sA_P\) with exactly that leading degree, one of \(F_i,sF_i\). Choosing one per degree gives independent functions by triangularity, so
\[
 |\mathcal E\cup(\mathcal E+1)|\le n+2 .
\tag{3}
\]
For a finite integer set, \(|\mathcal E\cup(\mathcal E+1)|-|\mathcal E|\) is the number of consecutive runs, one contributed by each run's right endpoint. Thus the **echelon** degree set has at most two runs. This is true even when the high monomial ranges of the original \(Q\Pi_{a-1}\) and \(P\Pi_{b-1}\) overlap; no disjointness of those ranges is assumed, and a gap in echelon degrees can be arbitrarily large. Consequently each exponent parity appears at most \(n/2+1\) times in \(\mathcal E\). This is the precise place the two-shift-chain structure enters the Taylor bound.

## 2. Sparse moment rank and degree cap for the full leading numerator

Put \(x=t s\), \(z=t^2\), \(V_z(s)=\int_0^s\sqrt{1-zv^2}\,dv=t^{-1}V_1(ts)\). Let \(\widehat F_i(x,t)=t^{e_i}F_i(x/t)\), a polynomial jointly in \((x,t)\). After the known meromorphic rescalings of each unweighted and V row, the numerator family in x is \(\widehat F_i,\widehat F_i V_1(x)\), analytic near \(x=t=0\); for \(t\ne0\) it is exactly the original numerator-germ space. At t=0, constant rescaling gives the monomial packet \(x^e,x^e V_1(x)\), \(e\in\mathcal E\). We prove that some \(2n\) independent coefficient slots lie at degree at most
\[
 D=D_A+n+3.
\tag{4}
\]

The n direct monomials have their pivots at their own degrees. For each output parity, choose high Taylor slots, beyond all direct degrees, against the V rows with the opposite input parity. If there are \(c\) such rows, choose \(c\) consecutive slots of the output parity starting at the smallest of that parity at least \(D_A+2\) (if \(D_A\) already has output parity) or \(D_A+3\) (otherwise). In either case the chosen degree exceeds every direct degree and is at least three higher than every opposite-parity input exponent. Thus every coefficient index in this block is at least 1. Writing output powers \(2k+p\), input \(2i+(1-p)\), the coefficients are \(\alpha_{k-i-\delta}\), \(\delta=1-p\), for consecutive k and distinct i. Here \(\alpha_j=-\int_0^1 u^{j-1}\,d\mu(u)\) for \(j\ge1\) with the positive full-support measure of the audited/nested Hankel calculation. To see nonsingularity, suppose a row-coefficient vector annihilates all \(c\) chosen columns. For \(i_{\max}\) of those input rows, this gives \(c\) consecutive orthogonal moments of
\[
 F(u)=\sum_i c_i u^{i_{\max}-i}
\]
against \(u^\gamma d\mu(u)\), with \(\gamma\ge0\). A nonzero polynomial with at most c monomials has at most \(c-1\) distinct positive roots: divide by its lowest monomial, differentiate, and apply Rolle inductively. In particular the product of F with the polynomial changing sign at its sign-changing roots in (0,1) has fixed nonzero sign away from its zeros. That sign polynomial has degree at most \(c-1\), contradicting the consecutive zero moments and the positive support of \(\mu\). Thus both parity blocks are nonsingular (omit an empty one). Their top degree is at most \(D_A+3+2(c-1)\le D_A+n+3\) by (3). On the n direct monomial slots and these n high slots, the combined coefficient matrix is block triangular with nonsingular blocks. This proves (4). We need not assert that these are the lowest possible pivots or that they are contiguous.

The selected \(2n\)-slot matrix stays invertible analytically near t=0. Normalize the x-row basis to identity in those exact slots, then substitute \(x=t s\) and divide each row by the corresponding monomial \(t^j\). It now has identity among the selected **s** Taylor coefficients, and its s slots above D have tail \(O(t)\) on every fixed bounded s-disk by the analytic x-radius and \(j\le D\). Low unselected slots may have poles in t. This does not endanger the cap: each actual terminal numerator even-in-t germ is jointly analytic near t=0 on a fixed s-disk, because the original numerator kernels are polynomial times \(V_{t^2}\) and every divided coefficient vanishes as a polynomial if it vanishes on J. For \(t\ne0\), express it in this meromorphic normalized basis. Its coefficients are **exactly its selected s Taylor coefficients**, so are analytic at zero. No cancellation of low poles can force singular expansion coefficients and resuscitate an above-D tail. Thus
\(W_P\subset\Pi_D\).

Apply the forced-vector polynomial covering lemma to \(\Pi_D\) with forced vector H (degree at most \(D_A<D\)): a span of at most \(\lceil(D+1)/2\rceil\) generators contains H and covers \(\Pi_D\) under multiplication by s. Divide by the real zero-free H and count the actual row 1 for free. This gives additional mask count at most
\(\lceil(D+1)/2\rceil-1=m+\lceil(h+3)/2\rceil\).
All generator functions are bounded real analytic on the admitted compact band; small offsets/scalings preserve their paired span modulo \(1,s\) and give legal positive exclusive probabilities. No real poles from a proof-only algebraic projection enter this design.

## 3. Intersection bound and the arithmetic giving 6/5

The two nested complete chain spaces \(p_1\Pi_{2a-1}\) and \(p_2\Pi_{2b-1}\) are both accessible and internally paired. Their intersection requires \(Q f=P g\), hence \(f=P u,\ g=Q u\), with \(\deg u\le\min(2a-1-r,2b-1-q)\). Its dimension is exactly d as in (1), including the case d=0. Their sum is therefore a \(2n-d\) dimensional subspace of \(W_{\rm in}=(W\cap s^{-1}W)+s(W\cap s^{-1}W)\). The singleton-chain covering argument yields \(k_{\rm DC}\le n+\lceil d/2\rceil=m+1+\lceil d/2\rceil\); it deliberately claims no additional free-ordinary credit. If \(d=0\), the two complete nested spans are direct and exhaust W, and the earlier per-chain forced-vector cover of the actual ordinary generator improves the count to m. More explicitly each chain of length \(2a\) or \(2b\) is covered with a or b paired generators, respectively; choose its component of the actual constant as the forced polynomial vector so the combined span contains 1.

For \(d>0\), relabel carriers so \(a\ge b\) (this may swap P and Q), keeping definitions (1). If \(D_A+1=q+a\), then \(h=q-b\), and \(d\le 2b-q=b-h\), so \(\min(h,d)\le b/2\le n/4\). If \(D_A+1=r+b\), then \(h=r-a\) and \(d\le \min(a-h,2b)\), so
\[
 \min(h,d)\le \min(a/2,2b)\le 2n/5
\]
(the last maximum is at \(a=4b\) when \(a+b=n\)). In the first case \(n/4\le2n/5\) too. For nonnegative integer h,d,
\[
 \min\{\lceil(h+3)/2\rceil,\ 1+\lceil d/2\rceil\}
    \le \left\lfloor\min(h,d)/2\right\rfloor+2.
\]
This gives (2). No approximation is used in the integer bound, and m vs n includes the ordinary row properly.

## Interpretation

For an optimal full-chart family with exactly two ordinary shift chains, the proven asymptotic DC-to-complete count upper is \(6/5\), improving the prior \(4/3\) for that class. Nonadjacent separated dominant runs are included, but so are overlapping original degree runs through the echelon argument (3). The previous adjacency result can be much sharper, e.g. at most one extra for affine relative denominator. This work does not exhibit a two-chain family attaining \(6/5\) or prove an unbounded two-chain gap. Multi-chain exact mask counts, global (not per-block) DC summaries, unknown exterior calibration, stability of Laurent/Taylor steps, finite photons, and hardware implementation are outside this theorem. No runs.

Dependencies: optics_airy_two_rational_shift_chains_adjacent_degree_DC_cap_20261223.md (scaled exact Taylor pivot idea); optics_airy_all_fixed_nested_monomial_chains_exact_signed_confluence_20261223.md (positive scalar coefficient moments and complete nested chain weights); optics_airy_leading_space_singleton_chain_obstruction_to_larger_mask_ratio_20261223.md (rational intersection and singleton cover); optics_airy_finite_analytic_leading_space_per_block_DC_three_halves_upper_20261223.md (forced-ordinary polynomial cover).
