# Actual same-source clear spin hierarchy: global color/spatial constraints and small-support relative ambiguity

**Physical copy guard:** as fixed compact support radius R shrinks, a positive absolute trace floor cannot remain fixed (trace≤R²); normalized spin or physical shear interpretation needs actual relative-scale trace and mean control, plus isotropy where applicable.

**Archive v124 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

New mathematical structural consequence for independent review, not a fixed-R identifiability theorem or full-law alias. Fixed exceptional hard-annular k=c model, exact actual full union-field equality, independently measurable compact conditional sources. No finite radial slot restriction, no invented analytic branches, no execution.

## 1. Actual physical global relation

Use the previously audited exact S_clear/X_cross separation in the fixed exceptional geometry rho=sqrt(2)-1, c=1/rho, bands U=B1∪B2=[1,c]∪[c²,c³], known positive continuous q on fixed [1,c³], normalized known pupil, unit gain, zero shift and registered square. Two original conditional unit probabilities supported in |x|≤R yield effective difference M(s)=q(s)(mu_s^+−mu_s^-). Let d(s)=∫(x1−i x2)^2 dM(s); |d(s)|≤2R²q(s). True selected masses m_i=∫Bi q(s)>0. Their raw normalized spin difference magnitude is |∫Bi d(s)|/m_i. No known mean/trace assumption.

Project onto angular m=2 by the audited bounded product-measure rotation projection P_2; its TV≤2q(s), same disk support, Fourier ray expansion E(s,t)=hat(P_2 M(s))(t e1)=∑_{j≥0} e_j(s)t^{2+2j} entire even. Angular Fourier Taylor gives e_0=−d(s)/8 and e_1=+(1/96)∫|x|²(x1−i x2)^2 dM(s) (coefficient binomial 4/(24·16)). General bound |e_j(s)|≤2q(s)R^{2+2j}/(2+2j)! follows by compact Fourier derivative bound on the complex measure. Uniform compact support and q integrability justify actual spectral interchange of the power series on fixed small central t-disk.

The real physical summed-clear component is zero by exact split. On the fully active real central interval this component is precisely the analytic integral ∫_U [P(st)+rho² P(st/rho)] E(s,t)ds, where P'(y)=−(4/pi)sqrt(1−y²), P(0)=1. The known central primitive has odd coefficients p_l=−(4/pi)(−1)^l binom(1/2,l)/(2l+1), all nonzero. Thus A(y)=P(y)+rho²P(y/rho)=(1+rho²)+∑_{l≥0} b_l y^{2l+1}, b_l=p_l(1+rho^{1−2l}) nonzero. Actual integral equality on a nonempty real interval implies all its Taylor coefficients vanish. In particular ∫_U e_j(s)ds=0 for every j (even coefficients), and for every N≥0 the odd coefficient of t^{2N+3} gives the SAME-SOURCE constraint
    ∑_{j=0}^{N} b_{N−j} ∫_U s^{2(N−j)+1} e_j(s)ds=0.       (1)
This uses no reconstructed branch independent of the source. N=0 is the known exact ∫s d=0 and even row gives ∫d=0. For N≥1,
    |∫_U s^{2N+1} d(s)ds|
    ≤16 ∑_{j=1}^N |b_{N−j}/b_N| R^{2+2j}/(2+2j)! ∫_U q(s) s^{2(N−j)+1} ds.  (2)
This does NOT set the odd spectral spin moments to zero: higher spatial moments from the same unknown actual source occur.

As a sharp algebra check for N=1: p_0=−4/pi, p_1=2/(3pi), b_0/b_1=−6rho. By e_0,e_1 formulas,
    ∫_U s³ d(s)ds = −(rho/2)∫_U s∫|x|²(x1−i x2)^2 dM(s) ds,
so its absolute value is ≤rho R⁴ ∫_U s q(s)ds. This is a new genuine global color/spatial moment guard beyond the affine indicator row, not an extra Fourier-circle zero.

## 2. Deterministic actual bound from an arbitrary finite odd polynomial

Fix any finite real polynomial L(s)=alpha+∑_{N=0}^J beta_N s^{2N+1}. For group i subtract L from its actual indicator in ∫_U 1_Bi d, use zero rows for alpha,beta_0 and (2) for all remaining coefficients. Then for every actual full-equal pair,
    |Δ raw spin_i|/R²
    ≤ (2/m_i) ∫_U q(s)|1_Bi(s)−L(s)|ds
      + (16/m_i)∑_{N=1}^J |beta_N|∑_{j=1}^N |b_{N−j}/b_N|
             R^{2j}/(2+2j)! ∫_U q(s)s^{2(N−j)+1}ds .        (3)
For J=1 the exact N=1 relation improves the second term to |beta_1| rho R²/m_i ∫ s q(s), i.e. an optional cubic color approximation with explicit fourth spatial moment debit. At any fixed R intersect (3) with the existing elementary cap; if endpoint finite-mode regularity imposed, also intersect independent Hermite factorial cap. No computable optimized polynomial or rate claimed.

## 3. Uniform small-source relative ambiguity

For the fixed bands and q, consider varying compact support radius R→0 while all physical optical kernels, spectra and band selection stay fixed. Pair class at each R is arbitrary actual positive unit conditional sources with exact full equal-law, no endpoint smoothness, no tied radial/spatial profiles. For every eta>0 choose one polynomial L of the form s p(s²) approximating 1_Bi uniformly on U to accuracy eta. Indeed y=s² maps U onto a compact union of disjoint intervals away from zero, and 1_Bi(sqrt y)/sqrt y is continuous there; extend across the gap and approximate by Weierstrass on the whole compact interval, then multiply by s. For that FIXED polynomial, first term of (3) ≤(2/m_i) eta∫_U q, and all remaining terms tend to zero as R² or faster, uniformly over every pair. Let eta→0 AFTER taking limsup R→0. Therefore
    lim_(R↓0) sup_{actual equal-law pairs supported in K_R} |Δ raw spin_i|/R² = 0.  (4)
The class includes identical pairs, so supremum nonnegative; no actual nonzero alias existence assumed. This is a relative small-spatial-support limit, not a proof of exact recovery at any fixed R>0. It is compatible with remaining broad k=c unknown full-law question. Mean equality is needed to apply raw bound to central spin without centering debit, and true trace control for normalized ellipticity. Small-R limit alone does not supply trace scale or shear stability.

The obstruction to turning this approach into fixed-R exact recovery is explicit in (1): approximating the indicator by higher-degree odd polynomials trades spectral residual against a bank of genuinely unknown higher spatial moments, and (3) provides no uniform error→0 for growing degree at fixed R. Do not drop the coupled terms, infer extra nonzero-frequency circle zeros, or claim fixed-R alias/no-alias. This note is a global same-source physical integral consequence independent of the abstract prefix barrier. No new slots, simulation, numerical evaluation or hardware. Independent review requested.
