# Classical fixed-pair squared Bayes risk credit (author-only)

**Scope:** The generic Bayesian identity and overlap comparisons are established mathematical statistics. This is a bounded primary-source check, not a proof or acceptance of the ongoing optical fixed-pair all-n reversal candidate.

## Closest primary evidence

- XuanLong Nguyen, Martin J. Wainwright and Michael I. Jordan, *On surrogate loss functions and f-divergences*, Annals of Statistics **37**(2), 876–904 (2009), [DOI 10.1214/08-AOS595](https://doi.org/10.1214/08-AOS595), [author-hosted published PDF](https://people.eecs.berkeley.edu/~jordan/papers/nguyen-wainwright-jordan-aos-2009.pdf). Eq.1(a,b) defines μ(z),π(z) as **prior-weighted** class measures of a fixed quantizer, with total mass sum one. In §2.1.3, p.886, the squared loss for labels ±1 has optimal discriminator (μ−π)/(μ+π) and optimal risk Σ4μπ/(μ+π), equivalently one minus triangular discrimination. This is a direct primary antecedent, not merely analogous hypothesis-testing loss. Section 2.1.2, pp.885–886, gives optimal exponential-loss risk Σ2√(μπ), equivalent to affinity. Their setting is a quantizer/discrimination problem; it does not feature calibrated chromatic diffraction or independently variable compact spatial sources.
- Xi Chen, Adityanand Guntuboyina and Yuchen Zhang, *On Bayes Risk Lower Bounds*, JMLR **17** (2016), [primary full paper](https://jmlr.csail.mit.edu/papers/volume17/16-185/16-185.pdf), appendices A.4–A.5, Eq.82 and subsequent two-point comparison. The authors apply classical Le Cam/Tsybakov TV–Hellinger bounds in testing reductions. This corroborates the established use of affinity for statistical lower bounds; it is not the exact squared-risk identity (which Nguyen et al. explicitly give). No claim of direct access to Le Cam's original book or Tsybakov's exact theorem text is needed.

## Self-contained normalization for the actual pair's loss

Let P,Q be any two joint single-incidence pose+category probability laws, with densities p,q relative to a common dominating measure. Give the two source states equal prior probability and let their target values be z_P,z_Q (real, or tensors in a squared Hilbert norm), with Δ=||z_P−z_Q||>0. The posterior mean minimizes squared loss. At any record its conditional variance is Δ²pq/(p+q)²; the mixture record density is (p+q)/2. Thus

R_B(P,Q)=Δ²/2 ∫ pq/(p+q),

where zero-over-zero contributes zero. This reproduces the least-squares identity in Nguyen et al. after substituting μ=p/2,π=q/2 and rescaling their ±1 values. If T=∫(p−q)²/(p+q) denotes triangular discrimination using probability rather than prior-weighted measures, then R_B=Δ²(1−T/2)/4.

Write A(P,Q)=∫√(pq)∈[0,1]. The pointwise arithmetic-geometric mean inequality yields ∫pq/(p+q)≤A/2. Cauchy–Schwarz applied to √[pq/(p+q)] times √(p+q) yields ∫pq/(p+q)≥A²/2. Consequently,

(Δ²/4) A² ≤ R_B ≤ (Δ²/4) A.

Fubini factors the affinity for n iid true incidences, A(P^n,Q^n)=A(P,Q)^n exactly. This is the product measure identity, not independent latent color readouts, an adaptive chain, or a finite-jet record. The all-n sandwich is therefore Δ²A^{2n}/4≤R_B(P^n,Q^n)≤Δ²A^n/4.

For a fixed source pair and two designs X,Y with exactly the same target gap, A_X²>A_Y is sufficient for strict R_B,X>R_B,Y for every integer n≥1. Two separately fixed source pairs could reverse this ordering. The inequalities and this consequence are elementary, not novelty.

**Optical boundary:** Only the physical construction of different positive compact unit-flux source pairs, with verified actual common-pose T/O/MISS laws and one fixed nonzero covariance gap per pair, could establish a nontrivial optical instance of that reversal. Existing v119 actual pairwise KL order reversal/no exact equal-n iid garbling is independently passed, but a KL order alone does not order squared Bayes risk. Response's separate fixed-δ all-n actual Bayes-risk ordering remains under development/review at this seal. Do not claim global Bayes/minimax ranking, arbitrary priors, adaptive or unequal-count comparison, or practical device performance. Companion/supplement placement remains the existing recommendation.

No new manuscript edit, data download, simulation, or priority certification.
