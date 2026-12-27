**New recovery-stage document, independently statically audited; not an original historical byte stream.** Fixed leading space W, singleton ordinary-shift chains and paired odd tail constructions give chart-specific upper and structural necessary profile for approaching asymptotic 3/2 cover. Exactly two ordinary chains upper asymptotic 4/3 in this stage, coprime rational overlap. No extremal existence or general sharper universal claim.

# Shift-chain obstruction to a large complete-field versus per-block DC ratio

**Analytic candidate, pending independent audit.** A fixed complete-field Airy chart can yield a large optimal mask-count gap only if its leading space has many genuinely isolated shift directions and its ordinary chains overlap unusually strongly after their explicit nested confluences. This narrows the asymptotic \(7/6\)–\(3/2\) gap without resolving it. For charts with only two ordinary shift chains there is a stronger asymptotic \(4/3\) upper. No unrestricted chart is said to attain or fail to attain \(3/2\).

## Model and notation

Keep the exact known separated-active-band experiment and globally analytic spectral masks of the three-halves cover theorem: same complete ordinary field and known complete post-shear/pre-phase exterior profiles, true incidence and shared normalized Airy/square, separately available usual active-block DC summaries for the compressed comparison. Targets use the same covariance and positive isotropic-target shear normalization. No assertion about global-only DC summaries, finite statistical experiments, or changing optical hardware. We work at the level of covering the *whole complete leading space*; any smaller selected simultaneous extension target inherits an upper.

Let \(A=\operatorname{span}(1,h_1,\ldots,h_m)\), \(n=\dim A\) and \(W\) be its \(2n\)-dimensional complete Airy leading space. A minimal complete chart may be assumed independent, so \(n=m+1\); redundant chart rows can be replaced by a positively rescaled known analytic basis containing 1. For any finite-dimensional analytic space \(B\) write
\[
 I(B)=\{f\in B:sf\in B\},\qquad B_{\rm in}=I(B)+sI(B),\qquad
 i(B)=\dim(B/B_{\rm in}).
\]
Use the shift-filtration decomposition into a real basis of chains \(p,sp,\ldots,s^{\ell-1}p\) from the earlier DC upper theorem: descending through \(D_j(B)=\{f:f,sf,\ldots,s^j f\in B\}\), shift injects each consecutive quotient into the preceding one. In that construction \(D_1(B)=I(B)\) is spanned by all chain elements except their last ones (the latter are the chosen basis representatives of \(B/D_1(B)\)). Therefore \(B_{\rm in}\) is exactly the span of all chains of length at least two, and \(i(B)\) is the exact number of singleton chains. This is intrinsic to B, not a count of gaps in an arbitrarily arranged spectral list.

## A chart-specific paired cover

Set \(i=i(W)\). Each even length nonsingleton chain of W can be covered with consecutive pairs. For an odd length chain of length at least three, cover its even initial portion, retaining a final triple. Two remaining triples \(p,sp,s^2p\) and \(q,sq,s^2q\) can be covered by three generators \(p,sq,sp+q\): their partners give \(sp,s^2q,s^2p+sq\), and subtracting already present rows yields q and \(s^2p\). If one odd triple remains unpaired, two generators suffice. Thus all nonsingleton directions (dimension \(2n-i\)) need at most \(\lceil(2n-i)/2\rceil\) generated pairs. Add at most one generator per singleton. This gives
\[
 k_{\rm block\,DC}\le n+\lceil i/2\rceil
                  =m+1+\lceil i/2\rceil
 \quad\text{when } n=m+1 .
\tag{1}
\]
We deliberately do **not** subtract an ordinary-generator credit in (1), because this particular paired cover has not been required to contain the function 1 in its generator span. The ordinary row is still supplied free, no extra cost; the expression is a safe count of added functions. The independent \(\lceil3m/2\rceil\) upper using a forced-vector chain cover of the ordinary space can be used when smaller. For (1) choose bounded analytic generator functions, offset and scale them into strictly positive exclusive probabilities with positive residual; the existing free affine rows preserve their paired span. No displayed signed generator is a negative physical probability.

## Explicit Airy restrictions on i(W)

Let \(c\) be the number of shift chains of A and write its chain carriers and lengths as \(p_j,\ell_j\), with \(\sum_j\ell_j=n\). The ordinary space \(B=A+sA\) has dimension \(n+c\) and belongs to \(W_{\rm in}\) (indeed both members of every ordinary pair lie in W). For every held chain length, the exact signed Airy confluence of the nested packet \(p_j,sp_j,\ldots,s^{\ell_j-1}p_j\) yields the contiguous higher chain \(p_j\Pi_{2\ell_j-1}\). The companion analytic lemma proves this for all fixed finite lengths by the Hankel moments of the circular overlap coefficients; one may use only the independently checked small orders to obtain the following partial constraint as well.

In particular, in the notation \(D_\ell(A)\) just above,
\[
 C_0=(A+sA)+s^3D_1(A)+s^5D_2(A)+s^6D_3(A)+s^7D_3(A)
       \ \subset W_{\rm in}.
\]
For \(p\in D_1\), \(s^3p\) is available via the first removable confluence of \(U_p-E_{sp}\), and its predecessor \(s^2p\) is ordinary. For \(p\in D_2\), nested length three yields \(s^5p\), with predecessor \(s^4p=s^3(sp)\) already accessible from \(sp\in D_1\). For \(p\in D_3\), the held nested length four yields \(s^6p,s^7p\) with predecessors from \(D_2\) and then each other. These are actual analytic source-moment kernel rows obtained from the signed germs with the known source-independent second-derivative corrections, not formal spectra or extra photons.

Using the companion general nested-chain lemma, put
\[
 C=\sum_{j=1}^c p_j\Pi_{2\ell_j-1}\subset W_{\rm in},\qquad
 b=\dim C-(n+c)\ge0 .
\]
The inclusion holds because each contiguous higher chain (length at least two) is generated by internal s-pairs; overlaps of different chains do not change this property of their sum. It gives
\[
 i(W)\le 2n-\dim C=n-c-b,\qquad
 k_{\rm block\,DC}\le n+\left\lceil\frac{n-c-b}{2}\right\rceil .
\tag{2}
\]
Everything remains true with \(C_0\) and its (possibly smaller) rank gain if unwilling to invoke the new all-orders lemma. If a subset \(\mathcal J\) of analytic chain carriers is linearly independent over \(\mathbb R(s)\) (real meromorphic germs in one interior subinterval suffice), their polynomial chains have direct sum. Consequently
\[
 \dim C\ \ge\ 2\sum_{j\in\mathcal J}\ell_j .
\tag{3}
\]
For example, if all carriers are independent over \(\mathbb R(s)\), then \(C=W\), no singleton directions occur, and this class has a whole-space cover with \(n-1\) additional DC masks, not just the cost n in (1). Indeed each length-\(2\ell_j\) complete chain is covered by \(\ell_j\) paired generators. The actual constant 1 has components in the original \(p_j\Pi_{\ell_j-1}\); the earlier forced-vector polynomial covering lemma allows those components in the respective generator spaces with no extra generators, so their sum contains 1 as a free mask. This holds more generally whenever \(\dim C=2n\), since then the nested extended chains must be independent (their dimensions sum to exactly \(2n\)). This is a structural class with no existential ratio advantage for rank-saturating selected targets, not a statement about every fixed physical mask's own low jets.

## Two-chain upper and an explicit near-extremal obstruction

If the ordinary space A consists of **two** shift chains of lengths \(L_1,L_2\), \(n=L_1+L_2\), the above gives a stronger asymptotic cap even with rationally dependent carriers. If their higher chains intersect nontrivially, write \(p_2/p_1=P/Q\) in lowest real rational terms. Intersection of the extended spans \(p_1\Pi_{2L_1-1}\) and \(p_2\Pi_{2L_2-1}\) consists exactly of equal products \(p_1P r=p_2 Qr\) with admissible polynomial degree bounds. Therefore its dimension d is
\[
 d=\max\{0,\min(2L_1-\deg P,\,2L_2-\deg Q)\}.
\]
The ordinary *once-extended* spaces \(p_1\Pi_{L_1}\), \(p_2\Pi_{L_2}\) are independent by the shift-decomposition theorem, so not both \(\deg P\le L_1\) and \(\deg Q\le L_2\). Consequently d is at most the larger of \(\min(L_1-1,2L_2)\) and \(\min(L_2-1,2L_1)\), which is at most \(2n/3\). If the extended spaces are disjoint, take d=0. Now \(\dim C=2n-d\) gives \(i\le d\) and \(k_{\rm block\,DC}\le n+\lceil n/3\rceil\), asymptotically no more than \(4/3\) times the m-mask complete cost when \(n=m+1\). A single chain is the nested case, with no premium. Neither statement claims the two-chain bound is attainable or analyzes charts with a growing number of chains in the same way.

In general, suppose any sequence of optimal complete charts has \(m=n-1\to\infty\) and its selected target actually requires a per-block DC count with ratio tending to \(3/2\). The rigorous bounds above **force**:
\[
 i(W)=n-o(n),\qquad \dim C=n+o(n),\qquad c=o(n),\qquad b=o(n).
\]
Moreover every rationally independent carrier subset has total original chain length at most \(n/2+o(n)\), by (3). Thus a candidate extremal design needs very few ordinary chains relative to dimension, massive overlap of their individually accessible higher chains (the individual dimensions sum to \(2n\)), and almost all remaining directions truly isolated under multiplication by s. Merely separating more rational exceptional blocks, changing their tilts, or supplying a generic collection of independent analytic carriers cannot do this. The condition does not prove such simultaneous behavior impossible. At present the scalable \(7/6\) lower and the \(3/2\) universal asymptotic upper remain distinct, and this is an algebraic obligation for closing the gap, not a guessed sharper universal bound.

No stochastic counts, unknown exterior transfer, real filter design, pose budget or hardware result.

Dependencies: optics_airy_finite_analytic_leading_space_per_block_DC_three_halves_upper_20261223.md (shift filtration and forced-vector ordinary cover); optics_airy_all_fixed_nested_monomial_chains_exact_signed_confluence_20261223.md (all-orders nested lemma, with low orders already held); fixed finite analytic leading-space theorem and known-exterior per-block physical comparison. No runs.
