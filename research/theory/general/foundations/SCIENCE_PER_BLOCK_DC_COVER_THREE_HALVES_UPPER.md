**New recovery-stage document, independently statically audited; not an original historical byte stream.** Fixed known analytic complete menu m: redesigned separately resolved per-block usual DC can cover entire global leading space with at most ceil(3m/2) additional legal masks via shift chains and actual free ordinary 1. Same known complete exterior, per-block not global DC, two-vs-three saturates m=2, large-m sharp ratio open, no physical read budgets.

# A three-halves upper for freely designed per-block DC masks

**Analytic candidate, pending independent audit.** A shift-chain decomposition of the *ordinary mask span* yields a stronger general upper than the direct factor two. For separated bands with known complete exterior profiles, if m globally analytic complete-field masks identify a selected target in the broad fixed-chart model, a redesigned chart with at most \(\lceil3m/2\rceil\) globally analytic masks suffices when their usual DC rows are available **separately per active block**. The proof covers the entire fixed complete leading space, not only its selected target rows. It does not assert a universal sharp ratio, a bound for global DC compression, or a physical implementation.

## 1. Inputs and conclusion

Use the known normalized clear Airy, fixed square, exact registered per-incidence category laws, connected enclosing reciprocal cutoff interval J, finitely many separated independently variable active intervals with known complete exterior post-shear/pre-phase profiles, known positive throughput and shift, and the fixed-chart leading-space theorem under its analytic-target/local positivity assumptions. Masks are freely redesigned real analytic functions on a neighborhood of J, then converted to actual color-only exclusive probabilities; no global causal splitter synthesis assumed. The complete minimum below counts additional named HIT categories, with a residual HIT and true pooled MISS in either design. The compressed competitor receives the same complete ordinary field and exterior information, and the usual shifted first and second moments of its own \(h_i,sh_i\) rows separately on each active band. This ideal exact summary can be obtained by global fields plus gap peeling; it is not a premise about available finite instruments.

Let \(A=\operatorname{span}(1,h_1,\ldots,h_m)\) for any full chart with m additional masks, and \(n=\dim A\le m+1\). Denote its exact leading space by \(W\), so \(\dim W=2n\), \(A+sA\subset W\), and all spaces consist of known real analytic functions. In fact the argument uses only \(\dim W\le2n\), ordinary inclusion, and a finite-dimensional s-multiplication setting. We prove there is an analytic span \(N\) containing 1, with
\[
 W\subset N+sN,\qquad \dim N-1\le\left\lfloor\frac{3n}{2}\right\rfloor-1
                         \le\left\lceil\frac{3m}{2}\right\rceil .
\tag{1}
\]
A basis of N containing 1 becomes that many additional positive masks by a fixed small offset and rescaling on compact J, with a residual bounded below. Such rescaling preserves paired span because \(1,s\) are free ordinary rows. Therefore the per-block DC competitor can reproduce every sufficient target weight from the original full chart on every active interval, with proper exterior subtraction and one final global centering. Taking an optimal complete chart gives the advertised count. No inference to global tagged DC summaries is made.

## 2. Finite shift chains inside the ordinary mask span

Let \(S\) denote multiplication by s. Write
\[
 D_j=\{v\in A:\ v,Sv,\ldots,S^jv\in A\},\qquad D_0=A .
\]
The decreasing filtration is eventually zero: \(n+1\) successive multiples of a nonzero analytic function are linearly independent on a real interval, so \(D_n=0\). For each j, S gives an injective induced map
\[
 D_{j+1}/D_{j+2}\ \longrightarrow D_j/D_{j+1}.
\]
Indeed \(Sv\in D_j\) for \(v\in D_{j+1}\); if \(Sv\in D_{j+1}\) then \(v,Sv,\ldots,S^{j+2}v\) all lie in A, so \(v\in D_{j+2}\). Descend the filtration. At level j, take the S-shifts of the already chosen basis representatives at level \(j+1\), extend their independent quotient classes to a basis of \(D_j/D_{j+1}\), and choose analytic representatives of the newly added quotient classes. The resulting chains
\[
 p_i,\ s p_i,\ \ldots,\ s^{\ell_i-1}p_i,\qquad i=1,\ldots,c,\qquad \sum_i\ell_i=n
\]
give a real basis of A (their elements are exactly a compatible set of representatives across the filtration). Their last elements give a basis of \(A/D_1\). The induced map \(A/D_1\to (A+sA)/A\), \(v\mapsto sv\), is an isomorphism by the definition of \(D_1\). Hence extending each chain by one element \(s^{\ell_i}p_i\) gives a basis of \(A+sA\). In particular
\[
 \dim(A+sA)=n+c,\qquad \dim(W/(A+sA))\le n-c=\sum_i(\ell_i-1).
\tag{2}
\]
This elementary argument does not assume a shift-invariant finite-dimensional space, polynomial masks, or a vanishing tolerance at a gap.

## 3. Cover a finite chain with paired weights while retaining the actual constant

A chain of A of length \(\ell\) has extended chain span \(p\,\Pi_\ell\) in \(A+sA\), where \(\Pi_\ell\) denotes degree at most \(\ell\). Multiplying by a nonzero analytic p is an injective map of polynomial functions on J. The key small construction is the following.

**Polynomial cover lemma.** For any \(v\in\Pi_{\ell-1}\), there is a polynomial subspace \(G\) of dimension at most \(q=\lceil(\ell+1)/2\rceil\), containing v, such that \(\Pi_\ell\subset G+sG\). The case \(v=0\) follows from the usual alternating starts among powers. For nonzero v, if \(\ell\) is even, use the lemma for \(\ell+1\) in place of \(\ell\), with the same q; this may cover one extra polynomial direction, which is allowed. Thus assume \(\ell\) odd, and start with generators \(1,s^2,\ldots,s^{\ell-1}\) whose paired rows tile consecutive even/odd slots in \(\Pi_\ell\).

Let j be the highest degree with nonzero coefficient \(a\) in v, and set \(b=[s^{j-1}]v,\ c_0=[s^{j-2}]v\), using zero for missing slots.
- If j is even, remove the standard generator for the pair \(j,j+1\) and insert v. Projecting \(v,sv\) onto those two previously uncovered slots gives determinant \(a^2\ne0\); all other slots still come from standard pairs.
- If j is odd, the four slots \(j-1,j,j+1,j+2\) are in the polynomial range (since \(j\le\ell-1\), with \(\ell-1\) even). Replace their two standard generators by \(v\) and \(g=s^{j-1}+\delta s^{j+1}\). On those four slots the columns \(v,sv,g,sg\) have determinant
  \[
  \delta\big[a^2+\delta(b^2-a c_0)\big] .
  \]
  Indeed the projected columns are \((b,a,0,0)^\top,(c_0,b,a,0)^\top,(1,0,\delta,0)^\top,(0,1,0,\delta)^\top\). Choose any sufficiently small nonzero real \(\delta\). The determinant is nonzero and all other slots remain covered.

This proves the lemma, including the required retained vector v. For the actual ordinary constant 1, use the chain basis of A to write \(1=\sum_i p_i v_i(s)\) with \(v_i\in\Pi_{\ell_i-1}\), uniquely. Apply the lemma in each chain with its own \(v_i\); the sum of the spaces \(p_iG_i\) then contains **the same actual constant 1** (not an artificial all-mask row), and their paired span contains all \(A+sA\). Their summed dimension is at most \(\sum_i\lceil(\ell_i+1)/2\rceil\). They may cover additional directions outside W, which is permitted; no physical mask is required to be in W.

Now adjoin at most \(n-c\) analytic functions representing a basis of \(W/(A+sA)\), using (2). The resulting N contains 1 and covers W by paired rows. Its dimension cost is bounded by
\[
 \dim N\le \sum_i\left[\left\lceil\frac{\ell_i+1}{2}\right\rceil+\ell_i-1\right]
          =\sum_i\left\lfloor\frac{3\ell_i}{2}\right\rfloor
          \le\left\lfloor\frac{3n}{2}\right\rfloor .
\]
The last ordinary generator lowers the actual additional mask count by one, proving (1). To check positivity, choose a real basis \(1,g_1,\ldots,g_{k}\) for N and use bounded known offsets/scales \(h_i=b_i+\epsilon_i g_i\) with \(0<h_i<1/(k+1)\) on J. Then \(h_0=1-\sum_i h_i>0\) even with known color support across gaps, and \(N+sN\) is unchanged. The complete exterior plot and actual target on each block have not been modified by this decoder-side design.

## 4. Consequences and remaining gap

For a selected target identifiable with an optimal complete chart of \(m\) masks, (1) gives \(k_{\rm block\,DC}\le\lceil3m/2\rceil\); conversely the complete fields for a fixed DC chart determine its per-block summary in the ideal known-exterior experiment, so \(m\le k_{\rm block\,DC}\). The available upper ratio is thus \(3/2+O(1/m)\), with the exact integer bound \(\lceil3m/2\rceil\) (for \(m=0\), zero; \(\min(2m,\lceil3m/2\rceil)\) if using the direct target-row cap also). This bound is independent of the finite number of active bands and their gap sizes for its **exact** scope, not a stability assertion. The earlier two-complete vs three-per-block-DC example saturates the bound at \(m=2\); the known scalable lower sequence still tends only to \(7/6\). Hence the asymptotic interval between \(7/6\) and \(3/2\) is open in this work. There is no proof the new bound is sharp at large m or that arbitrary mask families cannot beat the common rational example. A \(\lceil3m/2\rceil\) cover of a general extension space also does not identify a target that is not reachable by any finite complete analytic chart.

The bound relies on separately resolved **per-block** DC summaries. Requiring only global added-tag DC can fail for every finite globally analytic DC category menu in the separate piecewise-target example; those summaries lack independent active-block coefficients. No claim about such a comparator, unknown exterior profile calibration, finite statistical rates, paid photons, real filter realizability, or detector hardware follows. No runs.

Dependencies: optics_airy_fixed_finite_known_analytic_masks_full_law_leading_space_20261223.md (finite leading dimension and low-span inclusion); optics_airy_separated_bands_analytic_extension_exact_mask_counts_full_vs_block_DC_20261223.md (per-block physical experiment, two-vs-three example); optics_airy_separated_bands_Laurent_slot_exact_wide_DC_mask_count_20261223.md (known scalable lower).
