# Explicit finite-port rational tag approximation and deterministic versus statistical error

**Reviewed scope:** Fixed inverse-power desired rows with strict simplex margin, explicit globally bounded rational probabilities and exponential compact-band approximation. Stable spectral factor/cascade degree only, no fixed pole margin; bias tuning conditional on audited equal-kernel statistical upper; no actual hardware/read savings.

**Analytic donor only.** Same causal finite square lossless port class, fixed positive admitted angular-frequency band, known common spatial/polarization/temporal acceptance and registered raw square, one iid physical mark per true incident. Exact compact-band polynomial probabilities are excluded for globally unitary analytic finite ports by the prior boundary-uniqueness theorem, but quantitative approximation is possible. Degree below is a polynomial transfer denominator degree, **not** actual optical volume, component count, group-delay tolerance, practical dose or read requirement. No runs or hardware recommendation.

## 1. Exponential rational approximation of the two phase rows

Write \(s=\omega_*/\omega\) on the positive band \([\omega_-,\omega_+]\), \(\omega_->0\), with fixed units \(\omega_*>0\). Desired tag powers are \(h_j(\omega)=A_j/\omega^{2j}\), \(j=1,2\), with \(A_j>0\) fixed and a strict residual margin
\[
 A_1/\omega_-^2+A_2/\omega_-^4\le1-\delta,\qquad 0<\delta<1.
\]
Set \(c=\omega_-(1-\delta/2)^{1/4}\), \(q=c/\omega_-<1\). For integer \(m\ge2\), the following *same rational gate* for both rows is explicit:
\[
 P_m(\omega)=\omega^{2m}+c^{2m},\qquad
 h_{j,m}(\omega)=\frac{A_j\omega^{2m-2j}}{P_m(\omega)} .
\]
This expression is regular at real zero, even and nonnegative on the whole real line. For \(|\omega|\ge c\), the sum is bounded by the ideal decreasing sum at c. For \(|\omega|\le c\), each numerator divided by \(c^{2m}\) is bounded by \(A_j/c^{2j}\), since \(m\ge j\). Therefore on *all* real frequencies
\[
 h_{1,m}+h_{2,m}\le A_1/c^2+A_2/c^4
 \le \frac{1-\delta}{1-\delta/2}<1.
\]
Both errors on the admitted positive band obey
\[
 |h_{j,m}-h_j|
 = h_j\frac{c^{2m}}{\omega^{2m}+c^{2m}}
 \le h_j(\omega_-) q^{2m},\qquad
 q^{2m}=(1-\delta/2)^{m/2}\le e^{-m\delta/4}.
\]
For a simple strictly positive spectral factor without boundary zeros, mix the whole three-component probability vector, including its residual, with any fixed all-positive probability vector \(r\), by weight \(\zeta_m=q^{2m}\). The resulting \(\bar h_{j,m}\) still have common degree-\(2m\) denominator \(P_m\), strictly positive residual and tag powers on the entire compactified real line, and sup band error at most \(2 e^{-m\delta/4}\) per row. This floor decreases with m outside the science band but the desired tag powers have a fixed positive minimum **on** the fixed compact admitted band, so the actual row masses there remain uniformly positive for large m. A sufficient order for common band tolerance \(\epsilon\) is \(m\ge \max(2,\lceil(4/\delta)\log(2/\epsilon)\rceil)\). The strict residual \(\delta\) is a specified mathematical reserve; no uniform order is asserted as it shrinks.

## 2. Arbitrary smooth desired spans

A desired signed function \(g_j(s)\) can be represented by a target probability \(b_j+\alpha_j g_j(s)\) with fixed offsets and small nonzero scales on the compact admitted interval, choosing strict all-row simplex slack. The untagged row removes each offset. Map \(\omega\) to \(v=\omega^2/(\omega^2+\Omega^2)\) for any fixed \(\Omega>0\), monotone on the admitted positive band. A bounded continuous probability vector on this v subinterval extends to [0,1] by clamping v, keeping its simplex and strict margin. Apply the same degree-m Bernstein operator to all rows (including residual); its positive partition of unity makes the probabilities sum exactly to one on [0,1]. If row j has Lipschitz constant \(L_j\) in v, binomial variance yields uniform error at most \(L_j/(2\sqrt m)\). With an admitted range-preserving \(C^2\) extension, Taylor gives the sharper \(\|f_j''\|_\infty/(8m)\), because the first moment of the Binomial proportion is exactly v. Conversion of a supplied spectral Lipschitz constant to this coordinate can use \(|ds/dv|=(\omega_*/(2\Omega))v^{-3/2}(1-v)^{-1/2}\) on the admitted v interval only.

For a faster algebraic option, suppose the target is \(C^k\), \(k\ge2\), on a neighborhood of the closed v-band with the strict margin. Extend smoothly by blending with a fixed strictly positive probability vector outside a slightly larger interior neighborhood; use one scalar smooth cutoff for all rows. For \(F_j(\theta)=f_j((1+\cos\theta)/2)\), the resulting \(2\pi\)-periodic even function has \(|\widehat F_j(\ell)|\le\|F_j^{(k)}\|_\infty|\ell|^{-k}\) by integrating by parts. The truncation through \(|\ell|\le m\) is a polynomial in v of degree m, and the sup error is at most
\[
 \frac{2\|F_j^{(k)}\|_\infty}{k-1}m^{1-k}.
\]
Use identical truncation for every row, so their sum stays one; once the error lies below the row floor, positivity follows globally. For \(C^\infty\) this gives a separate bound at each fixed k, not an automatic uniform geometric rate. The constants use actual derivatives of an admitted extension, not a generic smoothness label. Substitution for v again makes even rational powers with a common denominator of degree at most \(2m\). These generic approximants are separate from the simpler geometric construction in §1.

## 3. Stable causal spectral factor and finite-port composition

For either approximation use probabilities \(N_1/P,N_2/P\) with strictly positive residual and a fixed even proper rational representation, then prescribe binary routing fractions \(t_1=N_1/P\), \(t_2=N_2/(P-N_1)\). The pairs \((t_1,1-t_1)\) and \((t_2,1-t_2)\) have common denominators P and \(P-N_1\), each of degree at most \(2m\), with no real-axis poles and strictly positive values at every real frequency including infinity. No small denominators occur in the **probability** fractions on the real boundary. In the right-half-plane Laplace variable \(p=-iz\) they become even real quotients with no imaginary-axis zero or pole. Factor each transformed polynomial into its open left-half-plane roots and their reflected partners, pairing conjugates. Taking only the stable roots gives proper real rational factors \(f,g\) with common stable denominator \(P_-(p)\), degree at most m, and boundary powers t and \(1-t\). The positive normalization can be fixed at \(p=0\). In this paragraph \(P_-\) denotes the relevant denominator's stable factor for each block, not necessarily the same polynomial across blocks.

Write \(f^\#(p)=\overline{f(-\bar p)}=f(-p)\) and similarly for g. The scalar all-pass \(\theta(p)=P_-(-p)/P_-(p)\), up to an immaterial unit phase, cancels the marked reflected denominator. Thus
\[
 U(p)=\begin{pmatrix}f(p)&-\theta(p)g^\#(p)\\g(p)&\theta(p)f^\#(p)\end{pmatrix}
\]
is proper, analytic in the right half-plane with all remaining poles in the open left half-plane, and unitary for real physical frequency. Its common denominator degree remains ≤m; pole expansion gives the causal response including any allowed direct feedthrough. Embed two such blocks on the residual arm to give three exclusive powers \(\bar h_1,\bar h_2,1-\bar h_1-\bar h_2\). A common amplitude denominator for the cascade has degree at most \(2m\), absent cancellations. This is a stable spectral-factor construction for each m, not a uniform damping assertion: in §1 the first block's possible poles from \(P_m\) can be as close as \(c\sin(\pi/(2m))\) to the real frequency line, and the second's distance is not bounded below uniformly here. A multiplied frequency response alone is not a finite-window causal snapshot validation.

## 4. Bias versus the separately established bounded-pose statistical upper

For the unit-gain target phase \(d_j=c_j^*s^{2j}\), write \(A_j=\alpha_j\omega_*^{2j}\) and use the actual known probabilities in the tagged row fit. Let \(X=Z+d\) be the true shifted compact location, \(|X|\le L\), and form the projected phase function \(\widetilde d_j=(c_j^*/\alpha_j)\bar h_{j,m}\). Exact untagged rows still identify shifted aggregate first/raw second moments; exact actual tag first jets identify \(\int \bar h_{j,m} E[X|\omega]d\nu\). Use \(\widetilde d\) only in the unknown cross between X and d, retaining known pure d terms and the original true target. Then the deterministic covariance allowance is
\[
 B_{\rm cov}(m)\le 2L\,\|d-\widetilde d\|_{L^1(\nu;\mathbb R^2)}
 \le 4L\left[\sum_j(|c_j^*|/\alpha_j)^2\right]^{1/2} e^{-m\delta/4}.
\]
In an admitted-pair comparison with both models using approximate tag spans the allowance can be twice this. Uniformly positive target tensors let one carry this to shear by the established determinant-normalized map; a covariance plug-in may need a certified clipping factor. None of this is a lower bound, and weak tag amplitudes explicitly amplify the error.

The independently audited statistical result is for the real one-mark bounded-pose iid experiment with the same known Airy/square/phase family and fixed support, true incident and pose denominators, and calibrated raw tagged rows. It recovers actual row jets through a sufficient subpower envelope \(C\exp[-c_\ast\log N/\log\log N]\) in RMSE, with \(N\asymp n\) at fixed nonzero row masses and fixed contrast coefficients. Its moment/jet comparison is uniform over known normalized row functions using the compact cutoff/source envelopes; thus a deterministic chosen \(m=m(n)\) with uniform actual admitted tag-mass floors fits the same reasoning. In a near-uninformative or rare tag design with changing contrast, use the proved effective-count and conditioning bounds instead of substituting n. In particular, the lossless circuit degree does not create independent draws for tag arms.

Combining the statistical row-jet bound on *actual* outputs with the displayed deterministic projection residual gives conditional total upper of the form
\[
 C_1\exp[-c_\ast\log N/\log\log N]+C_2 e^{-m\delta/4}
\]
for the shear RMSE in this specified class, not exact identifiability for the approximate circuit. To make design bias no larger than a chosen proof envelope, it suffices that \(m\ge(4/\delta)[c_\ast\log N/\log\log N+\log(C_2/C_1)]\), with the usual positive-part/rounding and constants. Thus the explicit polynomial-phase design needs denominator degree \(O(\log N/\log\log N)\) for this comparison with fixed margins; \(O(\log N)\) at a fixed positive coefficient is a more conservative asymptotic tolerance without matching unknown proof constants. With generic \(C^k\) approximation \(m^{1-k}\), the analogous sufficient degree grows like \(\exp[O(\log N/((k-1)\log\log N))]\) for fixed k and supplied derivative bounds. These are mathematical upper schedules, not optimal cutoff complexity or practical detector settings.

A separately calibrated deviation between the actual scalar tag and the designed one can only be charged with its own joint guarantee. If actual h is known, use it in the field model and add the stated scalar projection error; blindly fitting nominal h when physical h is different is not the same analysis. Most importantly the causal port matrix gives no equal-spatial-kernel or equal accepted-exposure guarantee. Each incident spectral component must see the same registered actual aperture, PSF, phase and timestamp acceptance regardless of tag; angle/polarization coupling, port-dependent centroid/PSF, unresolved pulse windows, gains and censoring require independent bounds. The residual hit and pooled true MISS remain part of the one-incidence ledger, and extra read/noise or calibration costs have not disappeared.
