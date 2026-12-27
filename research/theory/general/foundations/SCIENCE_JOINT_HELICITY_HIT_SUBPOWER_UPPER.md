**New analytic recovery-stage document; not an original historical byte stream.** Full actual joint HIT port/helicity marks, pooled MISS, known total spectrum, equal kernel and bounded scores. Sufficient subpower iid upper, no rarity penalty or physical read claim.

# Finite-dose upper for actual joint port/helicity HIT marks

**Analytic sufficient rate only.** Fixed admitted clear-Airy common kernel at every port and helicity, actual registered square, known chromatic translation \(d(s)=(s^2,s^4)\) (fixed units), known total true-incident spectral law on one fixed compact positive inverse-cutoff interval, arbitrary compact conditional source/helicity law, and the positive compact true aggregate tensor prior with determinant-one shear. Source position and helicity can be arbitrarily correlated. Photon trials and poses are iid in the fixed law; the known design is uniform on a fixed bounded pose patch with a fixed interior fitting square of probability \(\alpha>0\). One raw category \((\sigma,j)\) upon HIT or true pooled MISS per incident. No unknown frame-shared polarization, port-dependent PSF/phase/timing/gain, cutoff-dependent polarization sorter efficiency, detector read noise, censoring, or helicity misclassification is silently admitted. No runs, hardware or practical counts.

## 1. Bounded paired contrasts estimate aggregate rows, not helicity fractions

Write \(H=1_{\mathrm{HIT}}\), \(I_j=1_{\mathrm{HIT\ at\ }j}\), and set \(\sigma=0\) on MISS just as a score convention. The four chart probabilities and residual are fixed:
\[
 h_j^\sigma(s)=b+a\,\sigma^{o_j}w_j(s),\quad
 a=1/24,\ b=1/12,\quad w_j=s^j/(1+s^2)^2,\quad
 o_j=1_{\{j\ {\rm odd}\}},\ j=0,\ldots,3 .
\]
Use score \(S_j=\sigma^{o_j}(I_j-bH)/a\) on a HIT and zero on MISS. This is a deterministic contrast of the **same** joint mark, not separate weight estimation/exposures. With \(K_s(x,Z)\) the true conditional capture at pose x (including the supplied shift), conditioning on \((s,Z,\sigma,x)\) gives exactly
\[
 E[S_j\mid s,Z,\sigma,x]
 =\sigma^{o_j}[h_j^\sigma(s)-b]K_s(x,Z)/a=w_j(s)K_s(x,Z).
\]
In particular odd scores are differences of the two helicity-specific port-minus-total HIT contrasts; exact cancellation occurs before averaging over an unknown source/polarization correlation. Their magnitudes are at most 22. H is the ordinary row. The fifth weighted row uses \(S_4=H-S_0-2S_2=7H-24 I_0-48 I_2\), bounded in magnitude by 41, since \(w_4=1-w_0-2w_2\). One can equivalently derive it from fitted H, \(S_0,S_2\). All rows use the true total incident denominator n, not the number of either helicity, port or captured HIT. Neither mass, spectrum nor even occurrence of the rare subpopulation enters any divisor or conditioning constant. Positive and negative **spatial Fourier** germs below are not the two helicity populations.

## 2. Simultaneous bounded-pose raw mean radius

Let \(J_w(x)=E[w(s)K_s(x,Z)]\) denote the aggregate row for \(w=1,w_0,\ldots,w_4\). Scores above are uniformly bounded by a fixed B, and their dependence within a single trial is retained. Each raw mean Fourier transform equals the fixed actual square factor times the normalized finite-cutoff Airy transfer integrated against bounded signed spectral weights and the compact shifted source; hence it is uniformly bounded and supported in the disk of the largest cutoff. On the fixed fitting square every J has a degree-M product polynomial approximation with uniform error \(C_0 C_1^{M+1}/(M+1)!\): expand the spatial Fourier exponential through total degree M and use finite Fourier mass. This argument applies to raw means irrespective of helicity correlations because the scores already reproduce aggregate means.

For a fitting square with normalized product design, the tensor product degree-M Legendre projector has kernel \(K_M\) with diagonal ≤\((M+1)^4\). Use the empirical projection
\[
 \widehat J_w(x)=(n\alpha)^{-1}\sum_{i=1}^n
  1_{\{X_i\ {\rm in\ fitting\ square}\}} S_{w,i}K_M(x,X_i)
\]
(where \(S_{1}=H\)). Its expectation is the orthogonal projection on the fitting square. The uniform bias is at most \(C[1+(M+1)^2]C_1^{M+1}/(M+1)!\), since point evaluation of the projector has \(L^2\)-to-\(L^\infty\) norm at most \((M+1)^2\). One summand before division by n has variance ≤\(B^2(M+1)^4/\alpha\), using the kernel's conditional squared integral on the fitting square, and magnitude bounded by \(B(M+1)^4/\alpha\). The latter is before centering; Bernstein only changes its universal constant. Markov control on degree M polynomials uses a fixed-grid spacing \(O((M+1)^{-2})\) in each normalized coordinate to recover their sup from \(O((M+1)^4)\) grid points. These grid points are **only for the proof**, not observations. Bernstein plus a union bound over the finite rows and grid gives joint uniform radius
\[
 R_n=C\left[(1+(M+1)^2)\frac{C_1^{M+1}}{(M+1)!}
  +B (M+1)^2\sqrt{\frac{\log n}{\alpha n}}
  +B (M+1)^4\frac{\log n}{\alpha n}\right]
\]
with failure probability ≤\(n^{-2}\) for all sufficiently large n, after adjusting fixed constants. Row independence is not used. Taking M a sufficiently large fixed multiple of \(\log n/\log\log n\) gives \(R_n=n^{-1/2+o(1)}\) as an upper envelope with fixed \(\alpha\). For other n a bounded prior output is sufficient.

Choose a measurable near-fit of the actual **aggregate** row family in the simultaneous patch sup norm, tolerance ≤\(R_n\). For example take the first admissible index within tolerance of the infimum over a countable dense family of response tuples with their associated target shear in the compact prior range. All true aggregate source candidates obey the same total \(\nu\); no fit of a helicity fraction or individual helicity spectrum occurs. The true tuple lies in the closure; on the good event each fitted raw row differs from truth by at most \(3R_n\). This compares two admitted mean fields; do not analytically continue the noisy empirical polynomial.

## 3. Protected signed Airy germs and fixed-order confluence

For clarity, the deterministic input is the independently audited bounded-pose moving flat-top and protected Airy germ comparison for signed spectral weights with fixed unit envelope. Its conditions hold here on the fixed square: uniformly compact optical Fourier disk, bounded real Fourier fields, and a shared complex neighborhood of the **protected real segments** \(k=t e\) with \(r\le t\le2r\) and with \(k=-t e\), \(r>0\) fixed small enough for the smallest cutoff and for the actual square factor to be nonzero. The common compact shifted sources and positive cutoff reserve give uniformly bounded holomorphic Airy branches there. Take \(e=e_1,e_2,(e_1+e_2)/\sqrt 2\). For two admitted rows within raw patch error \(\delta\), that comparison continues the admitted spatial difference to radius \(\asymp D/\log D\), \(D=\log(1/\delta)\); an independently audited high-order flat-top estimates the complex-analytic Fourier difference on each real protected segment with error \(C\exp[-cD/\log D]\). Divide out the known square transform \( |Q|\widehat{\mathbf1_Q}/|Q|\) there, retaining the area once. Positive-branch analytic interpolation from \([r,2r]\) into a fixed disk about zero costs only a fixed power of that error: on equispaced real nodes the interpolation amplification is \(C_2^m\), and the fixed surrounding Airy analytic circle gives a geometric remainder \(\rho^m\), \(\rho<1\), so choose m proportional to the log inverse segment error. For the other branch apply the **same** comparison in direction −e and reflect the variable; no claim that an analytic extension of the positive branch equals the negative physical spectrum. The established fixed-disk bound is therefore \(C\Psi(\delta)\) for both germs, with
\[
 \Psi(\delta)=\exp\!\left[-c\,\frac{\log(1/\delta)}{\log\log(1/\delta)}\right]
\]
for small positive δ. We only compare signed aggregate rows with \(|w|\le1\) here; unlike a rare spectral subpopulation, there is no row-mass normalization. By Cauchy at fixed disk radius the Taylor coefficients through degree **eight** differ by \(C_8\Psi(\delta)\). This costs constants, not an extra log exponent. The fixed protected lemma, its pose fitting square and compact optical/color support are indispensable; finite-grid or noisy analytic extrapolation is not substituted.

Write \(Y=Z+d(s)\) and on the same signed variable t put
\[
 X_j(t)=E[w_j(s)e^{-it e^\top Y}],\qquad
 Y_j(t)=E[w_j(s)U(s,t)e^{-it e^\top Y}],\qquad
 U(s,t)=s+\alpha_1t^2s^3+\alpha_2t^4s^5+\alpha_3t^6s^7+\cdots
\]
with \((\alpha_1,\alpha_2,\alpha_3)=(-1/6,-1/40,-1/112)\). The two de-apertured germs are \(F_j^\pm=X_j\mp(4/\pi)tY_j\). Coefficients of \(X_j=(F_j^++F_j^-)/2\) and \(Y_j=(F_j^--F_j^+)/(2(4/\pi)t)\) are fixed linear functionals of the original branch Taylor coefficients, the latter shifting the degree by one. For the admissible true and fitted models, the common exact confluence gives
\[
\begin{split}
 [t]X_6 &=\alpha_1^{-1}[t^3](Y_3-X_4),\\
 [t]X_8 &=(\alpha_3-\alpha_2^2/\alpha_1)^{-1}
  \big([t^7](Y_1-X_2)-\alpha_1[t^5]X_4
           -(\alpha_2/\alpha_1)[t^5](Y_3-X_4)\big),
\end{split}
\]
where \(\alpha_3-\alpha_2^2/\alpha_1=-29/5600\ne0\). Thus every needed coefficient of a \(Y_j\) through degree seven costs at most an original-branch coefficient at degree eight. There is no numerical division by a noisy \(t^6\). The weighted centroid rows follow because \(s^2=w_2+2w_4+w_6,\ s^4=w_4+2w_6+w_8\). The ordinary \(X_0+2X_2+X_4\) gives shifted first and second directional moments, or use the actual H row and its own signed-branch sum. Polarize the three directions to obtain the \(2\times2\) tensor. Known total \(\nu\), not either helicity's spectral mass, supplies \(E d\) and \(E dd^\top\). Subtract \(\operatorname{sym}(E[Yd^\top])\), add \(E dd^\top\), and centralize by \(E Y-E d\). Thus true incident covariance differs between fitted and true models by at most \(C\Psi(3R_n)\) on the good event. The uniformly positive covariance bracket gives the same scale for determinant-normalized shear.

## 4. Consequence and boundary

The worst-case unconditional shear RMSE in this fixed ideal class obeys, for large n,
\[
 \sup_{\rm admitted}\sqrt{E\|\widehat g-g\|^2}
  \le C\Psi(3R_n)+D_g/n
  \le C'\exp[-c'\log n/\log\log n],
\]
where the failure term uses the compact prior diameter \(D_g\). Uniformity includes arbitrary rare or absent individual helicity and arbitrary spatial/spectral polarization correlation, under the *same exactly calibrated conditional* mark law. All constants can depend on fixed phase/optical support, actual fitting region, covariance floor, the chart and order-eight jets; no practical sample count, optimal rate or robustness to an unqualified state change is claimed.

In contrast, on the broad class the grouped chart without joint event helicity has a fixed exact-law shear alias even if per-color **incident** helicity fractions are known; that proof fixes the signed helicity density while varying total morphology. The full joint record changes information, not the number of true incidents; MISS remains pooled. Shared-batch joint marginal histogram data are a distinct finite experiment, not equivalent to the event-level covariance rate by this proof. Nothing here certifies physical preparation, paired detection optics, equal temporal windows, or changed numbers of native channels/reads.
