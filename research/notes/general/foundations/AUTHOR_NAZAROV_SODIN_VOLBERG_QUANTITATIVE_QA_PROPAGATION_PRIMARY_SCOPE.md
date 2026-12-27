# Primary quantitative comparator: Bang and Nazarov–Sodin–Volberg

**Directly relevant classical tool**, not a new optical inverse theorem. Read the primary published article and author preprint; no data, simulation or manuscript edit.

Fedor Nazarov, Mikhail Sodin, Alexander Volberg, *Lower bounds for quasianalytic functions, I. How to control smooth functions*, Mathematica Scandinavica **95** (2004), 59–79, [DOI 10.7146/math.scand.a-14449](https://doi.org/10.7146/math.scand.a-14449); [published full PDF](https://journals.msp.org/mscand/article/download/770/769/801). The preprint [math/0208233v2](https://arxiv.org/pdf/math/0208233v2) has the same main theorem but a different printed constant in §5.5; use the published version.

## Exact relevant statements (published §1 pp.60–63, §2, §5.5 pp.76–77)

Normalize to one real closed interval [0,1] and scalar f with
\[
 \sup_{[0,1]}|f^{(j)}|\le M_j,\qquad M_0=1,\qquad
 M_j/M_{j-1}=A(j)>0.
\]
The derivative weights are log-convex; the ratio interpolation A:[1,infty)→(0,infty) is nondecreasing. Quasianalyticity is the classical divergent sum Σ 1/A(j)=infty. For nonzero f define its Bang degree n_f as the largest N satisfying
\[
 \sum_{\log(1/\|f\|_{[0,1]})<j\le N} A(j)^{-1}<e.
\]
This is their Eq.(1.6), depending on the *actual* nonzero function norm as well as the derivative class. Theorem A (credited to Bang 1953) bounds zero multiplicities by this degree. Bang's pointwise derivative-norm propagation is given in Lemma 2.1, Eq.(2.2): with B_f(x)=max_j |f^(j)(x)|/(e^j M_j),
\[
 B_f(x+h)<\max(B_f(x),e^{-q})\exp(e|h|A(q))
\]
for positive integer q and x,x+h in the interval. The derivative norm B is not automatically small merely from small function values on an observed finite set.

For the Remez inequality, A is C¹ (piecewise linear interpolation with left derivative is also specified). Put
\[
 \gamma(k)=\sup_{1\le s\le k}\frac{sA'(s)}{A(s)},\qquad
 \Gamma(k)=4\exp(4+\gamma(k)).
\]
Theorem B, Eq.(1.8), gives for I⊂[0,1] and positive-measure E⊂I
\[
 \|f\|_I\le
 \left[\Gamma(2n_f)\frac{|I|}{|E|}\right]^{2n_f}\|f\|_E.
\]
These are true sup-norm comparisons, not observed spatial-frequency samples or endpoint Taylor coefficients.

Cor.5.5.1 supplies an implicit uniform modulus for regular quasianalytic classes (nondecreasing C¹ A, divergent ∫_1^infty ds/A(s), global \(\gamma=\sup_{s\ge1}sA'/A<\infty\)). In the **published** version set \(\Gamma=4\exp(4+\gamma)\), \(\alpha(E)=1/[3\log(\Gamma/|E|)]\), and
\[
 \Omega(x)=\exp\left[-\frac1e\int_1^{\log(e/x)}\frac{ds}{A(s)}\right]
\quad (0<x\le1),\quad \Omega(0)=0 .
\]
Their Eq.(5.5.2) is
\[
 \Omega(\|f\|_{[0,1]})\le e\,\Omega(\|f\|_E^{\alpha(E)}).
\]
Thus for fixed envelope and known fixed positive-measure E, small supplied f on E controls its whole interval norm. The published article gives the real analytic ratio A(s)=Cs example explicitly, Eq.(5.5.3), \(\|f\|_{[0,1]}\le e\,\epsilon^{\alpha(E)e^{-eC}}\) when \(\|f\|_E\le\epsilon\). For the logarithmic ratio A(s)=Cs log(s+e), integration gives I(v)=C^{-1}log log v+O(1). Substitution in the corollary yields a sufficient modulus of form \(\exp[-c(\log(1/\epsilon))^\theta]\) for some fixed positive c,theta. This last form is an elementary inference from the published formula, not a claimed optical rate or matching sharp bound.

## Precisely what may and may not transfer to the current optical problem

The two accepted exact spectral quasianalytic theorems assume a common sequence W_n=n!m_n and local **pair-dependent** TV bounds for q times the conditional source difference on compact interior spectral subintervals. Their short moving-cutoff closure estimate produces local real quasianalytic scalar branch functions. This is why Bang's proof is a promising relevant deterministic tool if a future quantitative theorem supplies **uniform fixed** derivative constants on protected real propagation intervals. To compare on a finite interval of length ℓ having bounds C0 R^j W_j, divide by a fixed amplitude cap C0 and rescale the argument: the normalized derivative ratios become A(j)=ℓ R W_j/W_(j−1). For complex source characteristics apply real and imaginary components separately; a bound for one real function alone is not a tensor/operator guarantee.

However the physical clipped branch is generally not in that class across its own threshold. Exact endpoint-component gluing in the existing proof works by *exact* equality to a complementary sum in a protected local interval. A small but arbitrary residual on this interval is not a quasianalytic extension or a derivative-bound certificate. Neither Theorem B nor the corollary applies to a discontinuously switched branch or an approximate glued function without a new argument. Nor does local spectral TV regularity with pair-dependent constants give one uniform bound over the prior. A rate transfer requires, at minimum: fixed uniform effective-source envelope, quantitative closure with protected interval constants, bounded error for the true derived clear/cross fields from the actual recorded law, a justified approximate endpoint-component propagation or avoidance, and final stable moment extraction. An actual n-count guarantee additionally needs the admitted pose design and true mark/MISS likelihood. No existing cited result supplies these optical links.

**Decision:** credit NSV 2004 and Bang directly for quantitative quasianalytic propagation; the earlier Denjoy–Carleman identity-principle citation alone is insufficient background if a quantitative extension is claimed. This is a direct mathematical antecedent for the proposed scalar propagation step, not prior optical target covariance identification or evidence of a new optical rate. No novelty/priority certification, matching bound, manuscript change or further search.
