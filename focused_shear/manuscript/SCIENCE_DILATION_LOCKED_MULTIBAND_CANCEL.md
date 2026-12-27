# Exact extra spatial jets from dilation-locked Airy bands

**Reviewed scope (controls the proof):** Exact extra spatial Taylor orders and first nonzero degree refer to PRE-aperture blurred field at common optical center only. Integrate remainder over X+Q for native square means; no identical zero post-aperture jet assertion. Fixed finite distinct list, no leading exponent gain.


New analytic result subsequently independently reviewed. It demonstrates a genuine cross-band cancellation with nonzero aggregate tensor spin in the radial-polynomial direction left open in the related analytic proof. For a fixed list of B distinct known cutoffs it gains exactly 2(B−1) spatial Taylor orders over a single dilation-locked band. The gain is additive, not sufficient to assert a better leading adaptive exponent. General independently shaped band polynomials remain open.

## Aligned shifted supports and a shared normalized radial weight

Take \(0<\kappa_1<\cdots<\kappa_B\), \(A_j=\kappa_j^2\), known signed offsets \(d_j\), and fixed positive incident weights. Choose a common **optical** center \(x_0\) such that the admissible baseline conditional density of each band is strictly positive on a small disk around \(u_j=x_0-d_j\) in pre-phase coordinates, with strict support slack there. Common phases and a common centered positive baseline suffice; distinct known phases work if their shifted positive regions overlap. This explicit condition is not automatic for disjoint supported bands. We perturb these baselines without changing any band mass or centroid.

Choose a small-support smooth radial probability \(\chi_m\) in dimensionless coordinates, with real radial transform \(\widehat\chi_m(\zeta)\in[1/2,1]\) for \(|\zeta|\le1\). Its size is chosen so that the dilation by \(1/\kappa_j\) fits the available disk at \(u_j\) for every band. The same normalized bump is used in all channels at this m. Let
\[
 {\cal W}_m(u)=u^2 H_1(\sqrt u)\widehat\chi_m(\sqrt u),\qquad 0\le u\le1,
\]
where \(H_1\) denotes the normalized clear-Airy OTF with cutoff one and radial arguments are used for the bump. Let \(P_m\) be the real degree-m orthonormal polynomial with positive leading coefficient for this positive weight. There is no division by a band mass in the moment analysis. The radial profile appears only in the chosen perturbations; the broad prior remains arbitrary compact conditional morphology.

## Exact signed perturbations and their target

In pre-phase position coordinates define signed compact perturbations by the frequency representation
\[
 \widehat f_j(k)
 =c_j e^{-ik\cdot u_j}(k_2^2-k_1^2)
       P_m(|k|^2/A_j)\,\widehat\chi_m(k/\kappa_j).
\]
This is a finite even real differential polynomial applied to the radial bump dilated spatially by \(1/\kappa_j\), then translated to \(u_j\). It is separately even and swap-antisymmetric about that center. Its mass, centroid, trace and mixed second moment are zero. The translations do not alter the signed trace or spin because mass and first moments vanish. In angular Fourier units the exact signed spin \(\int(y_1^2-y_2^2) f_j(dy)\) is \(4c_jP_m(0)\), by the second derivative at k=0. Treat each known science-weighted source difference as \(t f_j\) for a sufficiently small common t (so conditional differences are \(t f_j/w_j\)). Positivity follows from the strict baseline on all perturbation supports when t is small, for the fixed positive weight list.

The endpoint coefficient satisfies \(|P_m(0)|\ge1\), uniformly in m and in the bump. Indeed for m≥1 the quotient \([P_m(u)-P_m(0)]/u\) is a polynomial of degree m−1. Orthogonality gives
\[
 P_m(0)\int_0^1 P_m(u){\cal W}_m(u)/u\,du
 =\int_0^1 P_m(u)^2{\cal W}_m(u)/u\,du\ge1.
\]
Cauchy–Schwarz bounds the absolute factor on the left by \((\int_0^1{\cal W}_m(u)/u^2\,du)^{1/2}\le1\); the apparent quotients are integrable because \({\cal W}_m\le u^2\). This proves the nonzero target and is not a dimension argument.

## Additional exact spatial cancellations by cutoff Vandermonde

After applying the fixed known phases, the **pre-aperture** blurred field perturbation has Fourier spectrum
\[
 t e^{-ik\cdot x_0}(k_2^2-k_1^2)
   \sum_j c_j H_{\kappa_j}(|k|) P_m(|k|^2/A_j)\widehat\chi_m(k/\kappa_j).
\]
About x₀, odd spatial Taylor coefficients vanish by parity, and the constant coefficient vanishes by angular spin. A monomial of even total degree \(2s\), \(s\ge1\), has an angular constant times the following radial factor, where \(r=s-1\):
\[
 \mu_{m,r}\sum_j c_j A_j^{r+3},\qquad
 \mu_{m,r}=\int_0^1 u^r P_m(u){\cal W}_m(u)\,du .
\]
To see the power, the radial integrand includes \(r_{\rm rad}^{\,2s+3}dr_{\rm rad}=\tfrac12 A_j^{s+2}u^{s+1}du\) under \(u=|k|^2/A_j\); by clear-Airy scaling \(H_{\kappa_j}(|k|)=H_1(\sqrt u)\). For the pure first-axis monomial at degree 2s, its angular factor is nonzero: \(\int\cos^{2s}\theta(\sin^2\theta-\cos^2\theta)d\theta=-s/(s+1)\int\cos^{2s}\theta d\theta\) by the even cosine integral recurrence.

By orthogonality, \(\mu_{m,r}=0\) for \(r<m\). Also \(\mu_{m,r}>0\) for integer \(r\ge m\): the degree-m orthogonal polynomial has m simple roots in (0,1), since fewer sign changes would produce a lower-degree polynomial giving a nonzero constant-sign inner product. Interpolate \(u^r\) at those roots using degree m−1. The real Lagrange remainder has the sign of the product of the root differences, since the mth derivative of \(u^r\) is positive on (0,1); multiplying by the positive-leading-coefficient \(P_m\) and integrating gives strict positivity after dropping the lower-degree interpolant.

For distinct positive \(A_j\), define \(\gamma_j=1/\prod_{i\ne j}(A_j-A_i)\) and
\[
 c_j=\frac{\gamma_j A_j^{-m-3}}{|\gamma_1|A_1^{-m-3}} .
\]
The leading coefficient in the Lagrange interpolation formula implies \(\sum_j\gamma_j A_j^q=0\) for q=0,…,B−2 and \(=1\) for q=B−1. Consequently the weighted radial factors also vanish at \(r=m,\ldots,m+B-2\), but do not vanish at \(r=m+B-1\). The first potentially nonzero even spatial degree is exactly \(2(m+B)\), and the pure first-axis coefficient there is nonzero. In this dilation-locked one-polynomial family no choice of nonzero scalar \(c_j\) can add the next zero: the B requirements \(r=m,\ldots,m+B-1\), after removing the positive \(\mu_{m,r}\) and powers \(A_j^{m+3}\), form an invertible B-node Vandermonde.

For the fixed separated list, \(|c_1|=1\) and \(c_j\to0\) for j>1 because \((A_1/A_j)^{m+3}\to0\); in particular \(|\sum_j c_j|\ge1/2\) for all sufficiently large m. The aggregate pre-phase spin difference is therefore \(|4t P_m(0)\sum_jc_j|\ge2t\). Target spin is not lost by the cancellations. The cutoff-dependent threshold is not uniform as gaps shrink.

## Physical aperture, finite perturbation cost, and the limit of this result

Moment cancellation was on the pre-aperture field. The actual native hit response is its integral over x+Q. For bounded poses use the Taylor remainder on the bounded set X+Q relative to x₀, then integrate; no radial-square equivalence or approximate aperture inverse is needed. With \(M=2m+2\) the source polynomial degree, the uniform raw mean difference obeys
\[
 \|Y_1-Y_0\|_{\infty,X}
 \le C t\,\frac{K^{\,M+2B-2}}{(M+2B-2)!}
\]
where fixed K bounds \(\kappa_B|y-x_0|\) on the enlarged pose set, enlarged to at least one. The Fourier L¹ factors in this estimate are bounded independently of m: on each band use \(|k_2^2-k_1^2|\le |k|^2\) and Cauchy–Schwarz for \(\int_0^1 u\,H_1(\sqrt u)\widehat\chi_m(\sqrt u)|P_m(u)|\,du\) against its unit \(u^2 H_1\widehat\chi_m\) norm, with the fixed cutoff scaling and bounded c_j.

One can realize the source cost \(\|f_j\|_{C^s}\le D_s(CM)^M\) for each fixed s if desired, without optical computation. Choose \(\chi_m\) as a fixed smooth radial unit bump convolved with M small normalized uniform disks, whose radii are order 1/M keeping total support fixed. A first coordinate derivative of a uniform disk is a signed boundary measure with TV \(4/(\pi h)\) at radius h, obtained by integrating the absolute normal component. Allocate distinct derivative factors to distinct disks and remaining fixed derivatives to the smooth bump. The scale factors \(\kappa_j\) cost at most \(C^M\). Monomial coefficients of \(P_m\) on the fixed radial scale are bounded by \(C^m\): its unit weighted L² controls its L² norm on a fixed interior interval where \({\cal W}_m\) has a uniform positive floor; the sine-substitution/Chebyshev second-kind expansion on that interval gives the coefficient bound. Substituting \(|k|^2/A_j\) and the fixed spin factor preserves exponential coefficient cost for the fixed compact cutoff bracket. Derivative allocation and the coefficient bound give the stated spatial cost. Thus t can be chosen positive of size \(\exp[-M\log M-O(M)]\) with strict physical source reserves, and the same bounded adaptive Bernoulli argument applies to the actual hit/MISS difference.

The additional \(2(B-1)\) factorial orders are exact but additive at fixed B. They do not by themselves change the leading \(M\log M\) attenuation exponent or close the multiband minimax rate gap; no simultaneous B→∞ uniform claim is made. The independent-polynomial problem is different: full freedom in each \(Q_j\) might cancel a degree proportional to Bm, but neither this construction nor its Vandermonde ceiling proves or rules that out. The latter ceiling applies only to the dilation-locked one-polynomial family defined here. This note is static analytic only; no data, optical/numerical runs, code, or repository work.
