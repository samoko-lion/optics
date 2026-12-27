**New recovery-stage document, independently statically audited; not an original historical byte stream.** Specified two ordinary rational shift chains with adjacent dominant degree runs, relative denominator degree q. Exact contiguous Hankel Taylor slots and normalized terminal coefficients yield per-block DC cover ≤m+ceil(q/2), actual free ordinary constant and legal masks. Relative to given fixed chart, not general two-chain or hardware minimum.

# Two rational Airy shift chains with adjacent dominant degree runs: a degree cap for DC redesign

**Analytic candidate, pending independent audit.** The general two-ordinary-chain bound \(4/3\) need not be approached by the natural maximal-overlap, affine-denominator subclass. If the leading polynomial exponent runs of the two carriers are adjacent, a direct pivot argument bounds every full-law leading numerator's degree. In particular affine relative denominator costs at most **one** extra DC mask, regardless of chain lengths. This is conditional on the explicit degree pattern, not a general two-chain exact count.

## Scope and statement

Use the exact known-exterior separated-band Airy model of the fixed analytic leading-space theorem. The complete chart's real analytic mask span A includes the actual ordinary constant \(1\); all kept physical masks are calibrated color-only exclusive probabilities on the connected enclosing reciprocal cutoff interval. The ordinary spatial field, fixed complete exterior profiles and true incidence are the same for the complete and per-block DC models; only the additional category mean fields versus their separately resolved usual block DC rows differ. Target weights can be analytic blockwise and the complete chart's leading span W supplies their required global extensions. We cover the entire W, so the conclusion holds for any target reached by this fixed chart in the admitted model. It requires no finite-dose assumptions.

Suppose A has exactly two ordinary shift chains, lengths \(\ell_1,\ell_2\ge1\), in the earlier shift-filtration decomposition:
\[
 A=p_1\Pi_{\ell_1-1}\oplus p_2\Pi_{\ell_2-1},\qquad
 A+sA=p_1\Pi_{\ell_1}\oplus p_2\Pi_{\ell_2},\qquad n=\ell_1+\ell_2 .
\]
Here \(\Pi_j\) is the polynomial span up to degree j. The \(p_i\) are analytic chain carriers (not physical signed probabilities). If the carriers are independent over \(\mathbb R(s)\), the two extended nested complete chains are a direct sum, and the earlier argument gives an \(n-1\)-mask cover; below assume rational dependence. Choose coprime nonzero real polynomials P,Q for \(p_2/p_1=P/Q\) as a real meromorphic identity, and label the chains so that
\[
 \boxed{\quad q=\deg Q,\quad \deg P=q+\ell_1.\quad}
\tag{1}
\]
The dominant monomial exponent runs are thus adjacent, \([q,q+\ell_1-1]\) and \([q+\ell_1,q+n-1]\). This is an explicit restriction, not implied by having two chains. Let \(m=n-1\) be the additional mask count of this independent complete chart. Then
\[
 W\subset \Pi_{q+2n-1}/H,\qquad
 k_{\rm block\,DC}\ \le\ m+\lceil q/2\rceil
\tag{2}
\]
for a nonvanishing real polynomial H determined by the ordinary row as below. In particular for fixed q, or \(q=o(m)\) along a family, the achievable per-block DC overhead is respectively bounded, or sublinear, for targets of this chart. This is relative to the **given complete chart's** mask count; if it is complete-optimal for the target the same inequality compares the optimal counts. The familiar 2-versus-3 exceptional fixed space has \(\ell_1=2,\ell_2=1,q=1\) (carriers \(1/s,\ s^2/(1+s)\)), and its separated rank-saturating example attains the one-mask allowance. No exact count for arbitrary lengths is inferred.

## Common factor and the degree hypothesis

Coprimality lets one write \(p_1=p Q,\ p_2=p P\) with a common analytic p: take a polynomial Bézout identity \(a_0Q+b_0P=1\), and \(p=a_0p_1+b_0p_2\). The actual ordinary row \(1\in A\) gives \(1=pH\) with \(H=Q f+P g\), \(f\in\Pi_{\ell_1-1}\), \(g\in\Pi_{\ell_2-1}\). Thus H is a real zero-free polynomial on J, \(p=1/H\), and by (1) \(\deg H\le q+n-1\). The common H is used in the algebra only and then undone. Multiplication by H commutes with taking the leading kernel coefficients in the signed-germ t parameter and converts the input mask span exactly to
\[
 H A=Q\Pi_{\ell_1-1}+P\Pi_{\ell_2-1}.
\]
Ordinary shift-chain independence would exclude the adjacent case q=0 (then the P-carrier already lies in the first once-extended chain); this edge observation is not needed for the bound. If q is one the numerator degree gap only permits the one extra mask in (2), irrespective of how many extension rows the target needs across its active bands.

## Exact Taylor pivot after scaling the Airy branch

The known complete leading-space procedure is applied to numerator kernels
\[
 Q(s)s^i,\ Q(s)s^i V_{t^2}(s)\quad(0\le i<\ell_1),\qquad
 P(s)s^j,\ P(s)s^j V_{t^2}(s)\quad(0\le j<\ell_2),
\]
where \(V_z(s)=\int_0^s\sqrt{1-zv^2}\,dv\) and \(z=t^2\). These are functions for analytic germs of the raw spatial law after ordinary square normalization near DC, not sampled spectra. Use \(x=t s\), and define
\[
 \widehat Q(x,t)=t^q Q(x/t),\qquad
 \widehat P(x,t)=t^{q+\ell_1}P(x/t).
\]
These are polynomials jointly in x,t. Since \(V_{t^2}(s)=t^{-1}V_1(ts)\), multiplying the respective rows by their indicated monomial t factor yields an analytic x,t family
\[
 x^i\widehat Q,\quad x^i\widehat Q\,V_1(x),\quad
 x^j\widehat P,\quad x^j\widehat P\,V_1(x).
\tag{3}
\]
The scalar powers used for the Q rows are \(t^{q+i}\) and \(t^{q+i+1}\), and for P rows \(t^{q+\ell_1+j}\) and \(t^{q+\ell_1+j+1}\). For t nonzero this is simply the original numerator-multiplied row span written in x. The signed variable t is legal for comparing analytic continuations: \(V_1(x)\) is odd analytic and the identity with \(t^{-1}V_1(ts)\) has its even removable germ at t=0. We use t-dependent transformations only as an **algebraic degree bound** on the actual even-in-t leading space, not to claim additional physical signed rows.

At t=0 the highest-degree polynomials in (3) give precisely \(x^q\Pi_{n-1}\) and that list multiplied by \(V_1(x)\), up to nonzero real scalar factors, because the two input degree runs are adjacent. Their \(2n\times2n\) coefficient matrix in the Taylor slots \(x^q,\ldots,x^{q+2n-1}\) is invertible. To verify this explicitly, remove the first n direct monomial slots from the V rows. With \(V_1(x)=\sum_{a\ge0}\alpha_a x^{2a+1}\), separate parity and reverse one index in each square coefficient block. The resulting Hankel matrices are \((\alpha_{\nu+i+j})\) with \(\nu=0\) or \(1\), exactly the two matrices of the all-orders nested lemma. For \(\nu=1\) the matrix is negative definite by \(-\alpha_r=\int u^{r-1}d\mu(u)\) for \(r\ge1\) with a positive interval-supported measure; for \(\nu=0\) the first entry is 1 and the remaining principal block is negative definite, so its Schur complement is positive. This proves the Taylor matrix assertion directly, not merely abstract Wronskian independence.

Set \(D=q+2n-1\). The relevant Taylor coefficient matrix of (3) stays invertible analytically near t=0. Normalize its rows to functions \(\Psi_j(x,t)\), indexed by \(q\le j\le D\), with coefficient exactly one in x slot j and zero in every other slot \(q,\ldots,D\), for all sufficiently small t. Now consider the meromorphic-in-t s-functions
\[
 f_j(s,t)=t^{-j}\Psi_j(ts,t).
\]
Their exact s pivot coefficients in those same slots are the identity. The x coefficients of each \(\Psi_j\) are uniformly bounded on a fixed small complex x disk as t→0, by analyticity of (3) and the invertible matrix. After composition, every slot above D contributes a tail \(O(t^{D+1-j})=O(t)\) uniformly on any fixed bounded s-disk. The finitely many slots below q may have poles in t; no assertion of an analytic individual \(f_j\) at t=0 is needed.

Every actual numerator-multiplied terminal row \(G(s,t^2)\) of the original even leading-space procedure is analytic near t=0 and on a fixed s-disk centered at zero containing J. Indeed its construction uses only constant linear combinations and division by powers of \(z=t^2\) of the polynomial-times-\(V_z\) rows. At a division, its zero leading coefficient on J is a polynomial identity in s and therefore holds throughout that disk; the divisor is genuinely removable there. Consequently the s Taylor coefficients of \(G\) in slots \(q,\ldots,D\) are analytic at t=0. For t nonzero small, express \(G\) in the \(f_j\) basis; its coefficients are **exactly these pivot Taylor coefficients**, by their identity matrix. In particular they have no pole that could amplify any high tail. It follows that every coefficient of s degree \(>D\) vanishes in the t=0 leading numerator. Equivalently the tail bound and analyticity show \(G(s,0)\in\Pi_D\). This argument allows cancellation among the low-slot poles, but precludes their causing a hidden higher leading degree. It proves the first part of (2). It never assumes each scaled x mode separately equals one actual even Airy germ.

## Positive paired redesign retaining the actual ordinary row

The degree cap gives an explicit whole-space cover: use the earlier polynomial forced-vector lemma on \(\Pi_D\) with forced vector H. Its degree is at most \(q+n-1\le D-1\) for these two nonempty chains. The lemma provides a subspace G of dimension at most \(\lceil(D+1)/2\rceil\) with \(H\in G\) and \(\Pi_D\subset G+sG\). Dividing G by the zero-free H gives analytic known weights that already contain the actual ordinary function 1. Choose a real basis retaining 1 free, and use bounded offsets and sufficiently small positive scalings for each remaining basis weight to produce legal exclusive probabilities with strictly positive residual. This yields the extra-mask count \(\lceil(D+1)/2\rceil-1=n+\lceil q/2\rceil-1=m+\lceil q/2\rceil\), as claimed. The paired weights may cover more than W; this is allowable and does not assume exact equality of a DC span with W. With exact per-block DC summaries these modes give all the required shifted first/second moments via the held target formula, including accurate subtraction of known exterior contributions and global target centering.

## Limit and open case

This handles a natural would-be \(4/3\) extremal family: long rationally dependent chains with affine Q and \(\deg P=\ell_1+1\), where initial nested higher chain overlap can be large, yet higher confluence does not create an extensive mask premium. It gives no general tight ratio for two shift chains. If the dominant degree runs overlap or are separated, the scaled monomial packet's first Taylor slots are not the contiguous nested situation; the above determinant proof does not silently apply. More generally a provable invertible pivot matrix with bounded maximal x slot could give a similar degree cap, but no such bound sufficient for every two-chain case is claimed. The earlier general two-chain asymptotic \(4/3\) bound remains the only stated result outside the present cases. No hardware, software run or finite-dose promise.

Dependencies: optics_airy_all_fixed_nested_monomial_chains_exact_signed_confluence_20261223.md (Hankel pivots); optics_airy_finite_analytic_leading_space_per_block_DC_three_halves_upper_20261223.md (forced polynomial vector cover); optics_airy_leading_space_singleton_chain_obstruction_to_larger_mask_ratio_20261223.md (general two-chain rational intersection bound); fixed finite analytic leading-space and separated known-exterior target theorems.
