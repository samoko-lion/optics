**New author-only work products, not original historical streams, submission readiness, simulated or measured data.** No illustration was executed or rendered. The v19 index is archival to that version; v20 updates supersede earlier scope where identified.

# Reproducibility checklist: exact decision grid and finite-count certificate strip

**Status:** specification for the already audited two-panel analytic illustration. No code, optics, render, simulated trials, or external data were used in preparing this checklist. The planned graphic has no empirical observations and no estimated error curve.

## Frozen inputs and expected outputs

| Panel | Inputs to print or record | Exact expected output |
|---|---|---|
| **A: classifier** | Uniform incident cutoff on \([1,2]\), normalized clear Airy, true-incidence registered-square mean, same broad compact prior in each row. \(V=\operatorname{span}\{1,\kappa^{-1}\}\); \(a=\tau/\eta\); require \(a,ad_1,ad_2\in V\). Column 1 is \(\tau=1\); column 2 is \(\tau=\eta/Z,\ Z=\int\eta\,d\nu\) **before capture**. | First optics example: incident **alias**, pre-window throughput **identified**. Second optics example: incident **identified**, pre-window throughput **alias**. The cells refer to the selected covariance; physical shear interpretation additionally requires the selected intrinsic aggregate-isotropy/positive-covariance prior. |
| **B: exact versus finite** | One fixed known rough tag in the audited unit-gain phase \(d=(\kappa^{-2},\kappa^{-4})\) model on a fixed positive uniform cutoff interval \(I=[a,b]\). Actual outcome is a tagged HIT, complementary HIT, or pooled true MISS. This is not panel A's gain law and not the separate four-split chart. | “Exact open-patch record identifies the conditional laws.” Under it, two contiguous *certificate blocks* for all integer true counts in their intervals. Each has \(\mathrm{KL}\le1/8\), \(\mathrm{TV}\le1/4\), and symbolic \(R_n(h)\ge\Delta_m/4\); the witness pair changes with block, the calibrated tag does not. |

### A. Elementary symbolic check sheet

1. **First optics row:** \(\eta=1/\kappa,\ d=0,\ Z=\log 2\). Incident \(a=\kappa\). If it belonged to \(V\), some constants \(A,B\) would obey \(\kappa^2=A\kappa+B\) on the entire interval, impossible by coefficients. For the other target \(a=1/Z\) and \(ad=0\), so both guards hold.
2. **Second optics row:** \(\eta=\kappa/(1+\kappa)\), \(d=v/(1+\kappa)\) with fixed \(v\ne0\) in the declared spatial unit, \(Z=1-\log(3/2)\). Incident \(a=1+1/\kappa\) and \(ad=v/\kappa\), so both pass. For the throughput target \(a=1/Z\), but the nonzero component of \(ad\) would require \(1/(1+\kappa)=A+B/\kappa\); multiplication yields \(\kappa=A\kappa(1+\kappa)+B(1+\kappa)\). The quadratic and constant coefficients force \(A=B=0\), contradiction. Record the expressions, not sampled rank. One may display \(v=(1,0)\); its magnitude is a fixed illustrative unit choice, not a measured displacement.
3. **Normalization:** \(Z\) follows by the elementary integrals \(\int_1^2 d\kappa/\kappa\) and \(\int_1^2(1-1/(1+\kappa))\,d\kappa\). Both examples satisfy \(0<\eta\le1\) over the whole interval, and dividing the throughput weight by its corresponding positive \(Z\) makes \(\int\tau d\nu=1\). No exposure, point, or capture normalization enters either column.
4. **Acceptance:** all four labels exactly match the table; “alias” means failure of target injectivity by the independently audited positive-source whole-field theorem, **not** that a finite individual trial failed or that all scenes alias. “Identified” means exact continuum means, not low noise or a surveyed calibration guarantee. Do not deduce or display a numerical shear gap for these two optics rows from span membership alone.

### B. Fixed-tag arithmetic and quantitative guards

1. The already audited example schedule is \(N_m=2^{\,2^{\,2^m}}\), \(m\ge1\). Nested powers give \(N_1=16,\ N_2=65{,}536,\ N_3=2^{256}\). The two displayed certificate intervals are \([N_1,N_2]\) and \([N_2,N_3]\); their common endpoint is valid for both. Preserve \(\log\log N_m\) or symbolic powers in display if useful; never imply a calibrated time axis. These are chosen proof thresholds, not simulated or observed sample sizes.
2. The fixed probability function is formed once on \(u=(\kappa-a)/(b-a)\):
   \[
   G_k(u)=2^{-(k-1)}\!\!\!\sum_{i=1,3,\ldots,2^k-1}
          (u-i2^{-k})_+^{1/2},\qquad
   \omega_k=\frac{2^{-k}}{16\sqrt{N_k}},\qquad
   h(u)=\tfrac12+\sum_{k\ge1}\omega_k G_k(u).
   \]
   The partial \(h_m\) is a **proof auxiliary, never an observed device setting**. The first knot among prefix levels is \(2^{-m}\), and the hard pair's perturbation is supported strictly inside \(u\in(2^{-m}/4,3\cdot2^{-m}/4)\); hence \(h_m=1/2\) there. Because \(0\le G_k\le1\), the geometric tail gives \(\xi_m=\|h-h_m\|_\infty\le 2^{-m}/(16\sqrt{N_{m+1}})\le1/(16\sqrt{N_{m+1}})\). Positive cusp weights and dense knots ensure failure of every locally Lipschitz representative by the audited argument; no numerical smoothness score is needed.
3. At a common pose, ordinary HIT equals \(p\) in the pair and MISS is exactly equal. For \(p>0\) the two hit differences are opposite, each at most \(2\xi_m p\) in absolute value, and their comparison cell probabilities are at least \(p/4\). The elementary chi-square upper is \(2(2\xi_m p)^2/(p/4)\le32\xi_m^2\); for \(p=0\) the laws are equal without division. The accepted common-policy chain bound gives
   \[
    \mathrm{KL}_n\le32n\xi_m^2\le32/16^2=1/8,\qquad
    \mathrm{TV}\le\sqrt{\mathrm{KL}_n/2}\le1/4
   \]
   for \(N_m\le n\le N_{m+1}\). The audited two-point bound is \(R_n(h)^2\ge\Delta_m^2(1-\mathrm{TV})/8\), which implies the conservative \(R_n(h)\ge\Delta_m/4\) because \(3/32>1/16\). \(\Delta_m\ge c_0 2^{-3m}\) is the mathematical shear-pair gap lower; keep \(c_0\) and \(\Delta_m\) symbolic in the panel. No point- or hardware-derived value of \(c_0\) is authorized.
4. **Acceptance:** one fixed \(h\), same true-incidence normalization and two adjacent valid **bound** blocks, plus a separately labeled exact-identification box for the same optical law. The expected content is the upper KL/TV bounds and a lower minimax RMSE inequality, never a plotted trajectory, empirical simulated errors, measured input noise, error bars, calibrated exposure, or permanently indistinguishable fixed source pair. Different hard pairs may be used in the two blocks.

## Reproduction boundary and signoff

- The normalization, two span tests, nested powers, ordering of cusp knots, geometric tail, and probability inequalities above are reproducible by hand or symbolic algebra without any optics, downloaded inputs or stochastic jobs.
- The fixed square's exact analytic continuation, the positive compact full-law aliases (and the shear gap constant), the rough-tag exact-identification theorem, and the common-policy testing argument require the linked audited proofs; **do not infer them from the table arithmetic or from float-tolerance equality.** They are mathematical proofs, not data or hidden run outputs. No code recipe or numerical “certificate generator” is necessary for these panels.
- If a figure is later approved, pin the displayed two optical rows, explicit tag schedule, labels and formula text as the manifest. Accept only arbitrary-precision integer/symbolic or hand-checked values for the printed quantities, and preserve unknown constants as unknown. No fitted rates, estimated source maps, sensor values or dataset dependencies belong in the asset. Leave out the separate fixed four-split chart unless it is visually separated and clearly labeled as a different experiment.

Proof pointers: the audited known-efficiency classifier’s two separating examples and the fixed continuous irregular-tag all-large-\(n\) lower/independent audit. The decision/plotting plan may be read separately. No empirical or venue claim.
