# Classical deterministic upper ingredients for a bounded native-line spectral inverse

2026-12-24. Precise primary theorem credit only. No numerical work or asserted optical upper bound. All measured probability, calibrated square and spectral inverse conditions still require their own proof.

## Quantitative real-interval extrapolation of a compact-bandwidth field

M. Isaev and R. G. Novikov, *Hölder-logarithmic stability in Fourier synthesis*, Inverse Problems **36**, 125003 (2020), [DOI 10.1088/1361-6420/abb5df](https://doi.org/10.1088/1361-6420/abb5df), [primary manuscript arXiv:2005.01414v2, §2](https://arxiv.org/pdf/2005.01414). This is an especially direct reference for the field-continuation step, independent of the final inverse problem in the article.

Eqs. (2.1)–(2.2): v is a complex L¹ function on R^d, ||v||₁ ≤ (2π)^d N, supported where Σ_j|x_j|≤σ. The normalized Fourier transform is Fv(ξ)=(2π)^{-d}∫exp(i ξ·x)v(x)dx. Data w on [-r,r]^d have sup discrepancy ≤δ<N. For R>r and ρ>4R/r, Theorem 2.2 gives the Chebyshev extrapolant C_{R,n*} satisfying
||Fv−C_{R,n*}[w]||∞([-R,R]^d) ≤ (16/3)^d (R/r) (N exp(rσρ)/δ)^τ δ,
τ=log(4R/r)/log(3ρ),
n*=ceil((log(N/δ)+rσρ)/log(3ρ)).
Lemma 2.1 gives the unoptimized two-term approximation/noise estimate. Corollary 2.3 specializes to a growing real domain: for fixed τ₀∈[0,1], L=max{1, (1/4)[(1−τ₀)log(N/δ)/(rσ)]^{τ₀}}, R=rL, the article's specified truncation gives error ≤(16/3)^d N(δ/N)^{(1−τ₀)^2} L. The later Theorem 3.1 for L² reconstruction of v adds Sobolev smoothness; that latter estimate is not directly a spectral probability measure result.

For a native spatial line, apply this only after identifying its *own* one-dimensional compactly supported L¹ Fourier density and uniform norm cap under the known optical band. This density is the line response's spatial-frequency marginal with the actual transverse-coordinate/aperture factors; it is not the unknown incident spectrum. Translation to a centered measured interval multiplies that density by a unit phase and preserves the L¹/support cap. The theorem extrapolates exact/noisy continuous mean values in real t. It neither recovers an unobserved transverse integral nor deconvolves the native square, identifies the mixture spectrum, supplies an analytic spectral-germ estimate or samples photon outcomes. Complex-germ continuation and coefficient extraction, where necessary, require separate verified bounds. The already held Trefethen, BIT 60 (2020), 901–915, [DOI 10.1007/s10543-020-00802-7](https://doi.org/10.1007/s10543-020-00802-7), Theorem 5.2, gives conditional pointwise Hölder continuation for analytic g bounded by 1 on a fixed region Ω with small values on a piecewise-smooth set E; the exponent depends on the point/domain. Such a statement is not a uniform growing-domain or actual-count rate.

## Deterministic moment inverse (Jackson approximation + Wasserstein duality)

W. Kong and G. Valiant, *Spectrum estimation from samples*, Annals of Statistics **45** (2017), 2218–2247, [DOI 10.1214/16-AOS1525](https://doi.org/10.1214/16-AOS1525), [primary article §4](https://theory.stanford.edu/~valiant/papers/AOS1525.pdf#page=20). Proposition 1 bounds for distributions on [-1,1] with first k moment vectors α,β:
W1 ≤ C/k + C'3^k||α−β||₂,
with absolute constants. §4.1 uses Kantorovich duality and degree-k polynomial approximation of Lipschitz test functions, the constructive Jackson ingredient. This is already reported in the companion prior-scope memo, together with exact matching lower Prop. 2 and finite-atom Wu–Yang moment comparison.

For a general compact calibrated spectral bracket the affine scaling of variable, moments and W1 must be accounted for. The upper bound assumes moment estimates are already available; optical identification of which transform derivatives are those moments, how finite-square/unknown transverse offset enters them, and how uniform analytic continuation and Cauchy estimates bound their errors with degree k are separate steps. Those steps cannot be replaced by the fact that ordinary Fourier-transform derivatives at zero are moments. Both primary sources are adequate credit for the established extrapolation and moment-inversion components; no unsupported novelty is claimed for Jackson, Chebyshev or analytic-continuation arguments. A photon-count theorem still needs its actual-law statistical stage, and no practical resolution/dose statement follows.
