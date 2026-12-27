**New recovery-stage document, independently statically audited; not an original historical byte stream.** Known complete exterior and fixed blockwise incident target, K_j=(2M+10)j separated polynomial degrees, exact minimum 3M complete analytic fields vs 3M+ceil(M/2) per-block DC tags; original K_j=10j only bounds [3M+ceil(M/4),3M+ceil(M/2)]. Rational retraction/positive masks, numerical ordinary field may differ between layouts, same within comparison. No universal ratio or hardware.

# Sharper separated-band mask gap: Laurent slot bounds and exact DC count for widened blocks

**Analytic candidate, pending independent audit.** The direct-sum Airy construction admits a stronger obstruction for arbitrary analytic DC masks even when their span strictly exceeds the desired target space. With wider *polynomial degree spacing* a matching construction yields an exact compressed count \(3M+\lceil M/2\rceil\), not \(4M\). This changes only a fixed exponent choice, not the spectral-gap, centroid, receiver, or photon-resource assumptions. The original \(K_j=10j\) choice has a strengthened lower and a tighter upper, not a proved exact general minimum.

## 1. Same actual experiment and target family

Keep the known clear Airy/square, true incident block model and fixed exterior profiles from the unbounded additive-gap theorem. Work on \(s\in[1/2,1]\) with \(d=0\) and normalized target \(\tau=1\). Let
\[
 P=s(1+s),\quad Q=s^6+\beta s^5,\quad\beta=9/19,\qquad
 W_P=\operatorname{span}(P,sP)\oplus
         \bigoplus_{j=1}^M s^{K_j}(\Pi_4+\mathbb R Q),\qquad W=W_P/P .
\]
Here \(\Pi_4\) means all polynomials of degree at most four and the degree ranges are disjoint, even after a shift by one. The exact complete-field chart uses \(3M\) analytic masks given by small positive rescalings of \(s^{K_j},s^{K_j-1},s^{K_j+2}/(1+s)\) for each j. The known three-row nested confluence in each group, multiplied by \(s^{K_j}\), yields the six independent weights \(s^{K_j}(\Pi_4+\mathbb R Q)/P\); together with \(1,s\) this exhausts the exact complete leading dimension \(2+6M\). Taking the masks with common factor \(1/(6M)\) is legal on this compact interval, leaving a positive residual. This reuses the known fixed-chart, complete known exterior and analytic-extension result, not a new optical computation.

As in the original example, assign one of the \(6M\) independent quotient basis functions \(s^{K_j}f/P\), for \(f\in\{1,s,s^2,s^3,s^4,Q\}\), to each of \(6M\) finitely many separated active intervals. On the corresponding block choose \(a=1+\epsilon s^{K_j}f/P\), smooth nonnegative transitions in the known gaps, actual \(\eta=1/a\), and keep the incident target \(\tau=1\). Each block's actual a is analytic there and extends analytically to the enclosing interval as its specified expression, not as the same global a across every block. Positivity of the basis functions on J gives physical \(0<\eta\le1\); exterior complete true sky profiles and local positive compact target reserves are held fixed. The ordinary optical field, exterior information and incidence normalization are unchanged. The simultaneous extension target space is exactly W. The complete count is \(3M\): fewer fixed masks have leading dimension below \(2+6M\), and the legal chart attains it. A DC chart is required to cover W by \(N+sN\) with \(N=\operatorname{span}(1,h_1,\ldots,h_k)\), because its newly added category's usual DC rows are given even separately by active block while full ordinary field and exterior profiles remain available. This necessity is the previous localized exact physically positive alias result; it does not assume the whole DC space equals W. The following works for arbitrary admissible analytic masks, not just monomials or rational tags.

## 2. Reduction to rational functions and Laurent functionals

Assume \(W\subset N+sN\), multiply by P, and fix any real interior \(s_0\) in J. Real meromorphic germs at \(s_0\) form a field containing \(\mathbb K=\mathbb R(s)\); the true analytic mask numerators \(P h_i\) are such germs. In the finite-dimensional \(\mathbb K\)-linear span of 1 and these numerator germs (including P), extend 1 to a \(\mathbb K\)-basis, and take the \(\mathbb K\)-linear retraction sending that basis element to 1 and the other elements to zero. It fixes rational functions in the span, and commutes with multiplication by s. Applying it to the exact identities in \(W_P\subset PN+s(PN)\) gives a real rational linear subspace \(N_R\), \(\dim_{\mathbb R}N_R\le k+1\), such that
\[
 W_P\subset Y=N_R+sN_R .
\]
The retraction is solely a proof of a necessary algebraic covering condition; its rational images are not proposed masks and need not be pole-free on J. No assumption that the actual masks extend to infinity was used. The Laurent expansion at infinity of a real rational function defines real linear functionals \([s^d]f\) for each integer d, including functions with poles in J. Laurent shifts are exact: \([s^d](s f)=[s^{d-1}]f\). Thus testing at these Laurent slots adds no optical sample and no assertion about the actual analytic masks outside J.

Set \(R=Y/W_P\), \(\pi:Y\to R\), \(e=\dim R\le 2(k-3M)\). Define vector-valued linear functionals with \(j=1,\ldots,M\)
\[
 C_j(f)=[s^{K_j+6}]f,\quad
 A_{0,j}(f)=[s^{K_j+7}]f,\quad
 B_j(f)=[s^{K_j+5}]f-\beta[s^{K_j+6}]f .
\]
Both \(A_0,B\) vanish on \(W_P\), so are also well-defined maps on R; \(C(W_P)=\mathbb R^M\). If \(w=f+s g\in W_P\) with \(f,g\in N_R\), Laurent shift gives
\[
 C(w)=A_0(\pi(s f))+\beta A_0(\pi(s g))+ B(\pi g).
\tag{2}
\]
Therefore \(C(W_P)\subset A_0(R)+B(R)\), so \(M\le2e\) and \(k\ge3M+\lceil M/4\rceil\). This lower holds already for the original spacing \(K_j=10j\).

## 3. Wider degree spacing: outgoing gap forces \(M\le e\)

Now choose the fixed exponents \(K_j=(2M+10)j\). As an explicit upper of \(4M\) exists (in each block weights with numerator shifts \(0,2,4,Q\) suffice), to prove the minimum it is enough to consider any covering k with \(k\le4M\), and then \(e\le2M\). Larger k already meets the forthcoming bound. The missing Laurent slots
\[
 A_{i,j}(f)=[s^{K_j+7+i}]f,\qquad 0\le i\le e+1
\]
are **all outside** the polynomial support of \(W_P\): in each group the last possible term is \(K_j+6\), and the largest chosen slot \(K_j+2M+8\) is strictly before the next left endpoint \(K_j+2M+10\). The ordinary numerator has degree at most three. Thus all \(A_i:R\to\mathbb R^M\) are well-defined, and for every \(f\in N_R\)
\[
 A_{i+1}(\pi(s f))=A_i(\pi f),\qquad 0\le i\le e .
\tag{3}
\]

The descending chain \(S_i=\bigcap_{r=0}^i\ker A_r\) has \(e+1\) inclusions from \(S_0\) to \(S_{e+1}\) inside an e-dimensional space, so some \(S_j=S_{j+1}=S\) with \(j\le e\). Let \(q:R\to R/S\) be the quotient map. Equations (3) show that \(q\pi f\) is determined by \(q\pi(s f)\) among \(f\in N_R\): if the latter is zero then \(\pi(s f)\in S_{j+1}\), so \(\pi f\in S_j\). Differences of two f realize the same conclusion for equality of inputs. Thus there is a well-defined linear map
\[
 T:q\pi(sN_R)\longrightarrow R/S,\qquad T(q\pi(s f))=q\pi f .
\]
For a physical algebraic covering decomposition \(w=f+s g\in W_P\) set \(x=q\pi(s f)\). Because \(\pi(sg)=-\pi f\), the value \(Tx\) belongs to the domain \(q\pi(sN_R)\) and \(q\pi g=-T^2x\) for this x. Hence the square T is used only on the linear subspace of its domain where the second application is defined; no extension of T by assumption is made.

Use (3) with \(i=0\) in (2) to write
\[
 C(w)=(A_0-\beta A_1)(\pi(s f))+B(\pi g).
\]
Both \(A_0,A_1\) vanish on S (also if \(j=0\), by \(S_0=S_1\)). The first term therefore factors through x. Choose a linear section \(\sigma:R/S\to R\). The second term is \(-B\sigma(T^2x)+B(v)\) for some \(v\in S\). Each possible \(C(w)\) lies in the sum of the image of one linear map from the allowable x subspace of \(R/S\) and \(B(S)\). Its dimension is at most \((e-\dim S)+\dim S=e\), so \(M=\dim C(W_P)\le e\). It follows that in this widened-spacing variant
\[
    k_{\rm block\,DC}\ \ge\ 3M+\lceil M/2\rceil .
\tag{4}
\]
There is no overlap of the outgoing positive Laurent slots with other polynomial degree blocks; negative Laurent coefficients, if a retracted numerator has any, are permitted freely and do not enter these identities. Equation (4) applies to **all** legal global analytic masks, not just rational or degree-bounded masks.

## 4. Pairing construction attains (4), and improves the original-spacing upper

For either spacing, within group j the two DC weights \(s^{K_j}/P,\ s^{K_j+2}/P\) supply shifts \(0,1,2,3\) of the low polynomials. Let \(L_j=s^{K_j+4}/P\) and take a third weight \(g_j=(s+\beta)L_j\); its paired weight \(s g_j=s^{K_j}Q/P\) supplies the high direction. Thus only \(L_j\) remains needed per group. Pair distinct groups j and j'. One additional weight
\[
 u=L_j+s^{K_{j'}+3}/P
\]
recovers \(L_j\) after subtracting the already available low row and recovers \(L_{j'}\) from the paired row \(su=g_j-\beta L_j+L_{j'}\). If M is odd take \(L_j\) itself for the unpaired group. All these known functions are bounded analytic and nonnegative on the compact positive band; scale all by a small positive factor to make simultaneous exclusive masks with positive residual. Their true paired span covers W. Thus an upper \(3M+\lceil M/2\rceil\) is valid under either spacing. In particular \(4M\) is not the minimum when \(M\ge2\).

**Final exact distinctions.** In the original family \(K_j=10j\), we prove
\[
 3M+\lceil M/4\rceil\le k_{\rm block\,DC}\le 3M+\lceil M/2\rceil .
\]
In the widened family \(K_j=(2M+10)j\), we prove the exact equality \(k_{\rm block\,DC}=3M+\lceil M/2\rceil\). The complete count remains exactly \(3M\) in both. The graph of endpoint slot tests is algebra about the compressed exact observation law; it does not mean extra windows have been observed. No statement about other analytic masks' universal optimal ratio, finite samples, global DC summaries alone, instrumental transfer, manufacturing, or practical read counts follows. No runs.

Dependency: optics_airy_separated_bands_unbounded_additive_full_vs_DC_mask_gap_20261223.md (original physical target, leading spaces, per-block target necessity and count); optics_airy_separated_bands_analytic_extension_exact_mask_counts_full_vs_block_DC_20261223.md (exact separated-band physical interpretation).
