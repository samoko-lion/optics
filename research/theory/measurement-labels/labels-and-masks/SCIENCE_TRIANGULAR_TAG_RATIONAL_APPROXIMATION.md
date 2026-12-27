# Closed finite-port approximation of the triangular Chebyshev tag chart

**Reviewed scope:** Globally positive rational simplex approximation to fixed science-band ideal chart, geometric error with log degree, stable abstract causal factors. Degree growing with n is a designed receiver family not one fixed tag; no fixed pole margin/group delay, spatial kernel or hardware identity; no rational degree advantage over direct yet.

**Analytic construction, no physical circuit or instrument claim.** The exact two-tag chart is the stipulated equal-kernel probability model from optics_clear_Airy_two_smooth_exclusive_tag_Chebyshev_robust_design_20261223.md. Here the three probabilities (two tag hits and the residual hit) are approximated by an explicitly positive even rational simplex on the entire real frequency line. The approximate chart can be realized as a finite stable, globally unitary matrix-valued rational function. Exact calibrated phase-span recovery still fails in that closed class; this result only adds a deterministic approximation allowance. One true incident supplies one categorical record including MISS throughout.

## Fixed geometry and explicit analytic reserve

Let \(\omega\in[\omega_-,\omega_+]\subset(0,\infty)\) be a fixed nontrivial band, \(s=\omega_*/\omega=m_s+\Delta u\), \(|u|\le1\), \(m_s>\Delta>0\). Put \(v=\omega^2/(\omega^2+\Omega^2)\), with fixed \(\Omega>0\), and denote the image band by \(B=[a,b]\subset(0,1)\). The positive-frequency germ on B is \(s(v)=(\omega_*/\Omega)\sqrt{(1-v)/v}\). The desired chart is
\[
 p_j(v)=(1+\gamma w_j^\top (T_2(u),T_3(u)))/3,\quad
 w_0=(-1,0),\quad w_\pm=(1/2,\pm\sqrt3/2),\quad\gamma=5/6 .
\]
Here \(p_j\ge p_*>0\) on B by the strict triangular chart reserve. Choose \(h>0\) with \(J=[a-h,b+h]\subset(0,1)\) and all \(p_j\ge p_*/2\) on J. This can be quantitative without any output inspection: take \(h_0=\tfrac14\min(a,1-b)\), bound the derivatives of the three known analytic functions on \([a-h_0,b+h_0]\) by any certified \(D_1\), and use \(h=\min(h_0,p_*/[2(1+D_1)])\). Such a derivative bound follows directly from \(|s'(v)|=(\omega_*/2\Omega)v^{-3/2}(1-v)^{-1/2}\) and the fixed low-degree Chebyshev polynomials. Simplex sum is one on the entire analytic domain because \(\sum w_j=0\).

Center at \(v_c=(a+b)/2\) and choose
\[
 (b-a)/2+h<R<\min(v_c,1-v_c).
\]
The complex disk encloses J but neither 0 nor 1. The branch of \(\sqrt{(1-v)/v}\) chosen positive at \(v_c\) is holomorphic in a neighborhood of that closed disk. Let \(C_p\ge1\) bound \(|p_j|\) there, which is explicit from
\(|s|\le(\omega_*/\Omega)\sqrt{(1-v_c+R)/(v_c-R)}\) and the polynomial formulas. Define \(\theta=[(b-a)/2+h]/R<1\) and \(A=2\max(1,\max(v_c,1-v_c)/R)\). For degree \(k\ge1\), let \(S_{j,k}\) be the degree-k Taylor polynomial at \(v_c\). It is real on the real line, \(\sum S_{j,k}=1\), and Cauchy gives
\[
 \sup_J|S_{j,k}-p_j|\le C_p\theta^{k+1}/(1-\theta),\qquad
 \sup_{[0,1]}|S_{j,k}|\le C_p A^k .
\]
Choose k with the first bound at most \(p_*/4\). This does not impose any analyticity of the physical spectrum or arbitrary source morphology.

## Range-preserving global completion by a common gate

For integer \(M\ge1\) define the degree-M polynomial
\[
 G_M(v)=\sum_{\substack{0\le j\le M:\\a-h/2\le j/M\le b+h/2}}
          {M\choose j}v^j(1-v)^{M-j}.
\]
On [0,1] it is a binomial probability, so \(0\le G_M\le1\). The usual binomial Hoeffding bound gives \(1-G_M\le2e^{-Mh^2/2}\) on B and \(G_M\le e^{-Mh^2/2}\) off J. Real thresholds as written avoid a rounding ambiguity. Take
\[
 M=\left\lceil \frac2{h^2}\,[\,k(\log A+1)+\log(6(C_p+1))\,]\right\rceil
\]
and set \(\widetilde p_{j,k}(v)=(1-G_M(v))/3+G_M(v)S_{j,k}(v)\). The sums are one identically. On J this is a convex combination of polynomials with \(S_{j,k}\ge p_*/4\) and \(1/3\). On the complement in [0,1], its displacement from \(1/3\) is at most \(e^{-k}/6\), by absorbing the exponential Taylor growth into the gate leak. Thus it lies in a fixed strictly positive simplex (including the residual) on the **entire compactified real line**, not merely the admitted band. The common compact-band uniform error is
\[
 \epsilon_k\le C_p\theta^{k+1}/(1-\theta)+2e^{-Mh^2/2}
            \le C e^{-c_0k},\qquad c_0=\min(-\log\theta,1)>0.
\]
This construction uses an enlarged analytic guard plus a polynomial frequency gate, not the direct inverse-power rolloff. Its degree is \(D=k+M=O(k)\) at fixed reserves, hence \(D=O(\log(1/\epsilon))\) to reach tolerance \(\epsilon\). The constants can deteriorate with the band, \(\Delta\), positivity margin or analytic buffer.

Substitute \(v=\omega^2/(\omega^2+\Omega^2)\); the result is even rational with common denominator \((\omega^2+\Omega^2)^D\), numerator degrees \(\le2D\), positive values at every real frequency and at infinity. Equivalently use conditional binary probabilities \(\tilde p_1\) and \(\tilde p_2/(1-\tilde p_1)\) for any choice of two outputs. Both binary pairs have even real positive proper rational powers without zeros/poles on the real axis, and degree-\(\le2D\) denominators. By the previously audited spectral-factor construction in right-half-plane \(p=-iz\), choose the stable halves as common denominator \(P_-(p)\), degree \(\le D\), with reflected all-pass completion \(P_-(-p)/P_-(p)\). Each block is bounded analytic, proper and exactly unitary on the physical real boundary; embed and cascade on the residual arm for two tag outputs and the residual. The common stable amplitude denominator has degree \(\le2D\); no uniform damping or group-delay margin follows. This is only an existence statement about frequency response functions with a fixed abstract port basis.

## Robust calibrated effect and fair comparison

Use the actual known \(\tilde p_j\); the original decoder vector \(D_j=2w_j/\gamma\) on hit and zero on MISS defines calibrated rows \(\tilde z=\sum_j\tilde p_jD_j\) obtainable from the label rows and base \(1\). It differs pointwise from \(z=(T_2,T_3)\) by at most \(\epsilon_z=6\epsilon_k/\gamma\) in Euclidean norm. The conditional raw second matrix changes by at most \(12\epsilon_k/\gamma^2\) in operator norm relative to the ideal triangle, so the conditional proxy \(2/\gamma^2+\sqrt2/\gamma<4.58\) degrades by just this explicit amount. It is still multiplied by the actual ordinary HIT probability when converted to an incident mark variance. Fixed nonzero admitted throughput and fixed k-independent row floors preserve the counted-shot scale. This is a bound on observable decoded contrasts, not true shear RMSE dominance.

The ideal chart's residual Gram singular value is at least \(\sqrt{c_*/6}\) when the normalized admitted spectral density in u has a uniform floor \(c_*>0\) relative to uniform. The actual three functions \((\tilde z_1,\tilde z_2,2u\tilde z_2-\tilde z_1)\) differ from \((T_2,T_3,T_4)\) by at most \(\sqrt{11}\epsilon_z\) in Euclidean norm pointwise. Orthogonal removal of the affine rows is a contraction, so the actual residual singular value is at least \(\sqrt{c_*/6}-\sqrt{11}\epsilon_z\). Thus, for example, the earlier positive reserve remains quantitative once this loss is at most half the ideal bound. As before, converting standardized \(u\tilde z_2\) to the physical \(s\)-weighted row uses \(1/\Delta\).

Use the exact d expansions modulo affine terms,
\[
 s^2=(\Delta^2/2)T_2,\quad
 s^4=(3m_s^2\Delta^2+3\Delta^4/8)T_2+
             (3m_s\Delta^3/4+s\Delta^3/4)T_3 .
\]
Replacing just \(T_2,T_3\) in the unknown centroid–phase cross term yields a known uniform phase residual bounded by
\[
 \epsilon_z\left[\Delta^2/2+3m_s^2\Delta^2+3\Delta^4/8+
                       (3m_s+s_+)\Delta^3/4\right],
\]
where fixed spatial conversion factors for the two coordinates, if present, multiply their respective summands. Pure known phase moments and the target definition are unchanged. For shifted positions of norm ≤L this yields the usual covariance allowance \(2L\|d-\tilde d\|_{L^1}\) in the same selected spectral probability law, and hence a shear allowance only on the established positive SPD bracket. If the desired phase requires other weighted target rows, this is not an automatic general design.

The audited direct inverse-power construction also has geometric degree O(log(1/ε)); its simpler explicit exponent is governed by the residual margin, and can have better degree constants than the present Taylor-plus-gate chart. Its projection bias carries the actual \(1/\alpha_j\) coefficients of its raw powers; the triangular chart uses the Chebyshev residual coefficients above and a uniformly conditioned decoder. The earlier direct range-normalized \(s^2,s^4\) chart's exact quartic coefficient barrier concerns its ideal row functions, not a general lower for approximate causal ports. No uniform practical superiority or minimal degree claim follows. Under the separately audited fixed-band iid calibrated-jet upper, the actual approximant rows have uniform admitted mass and the same analytic optical reserves; the fixed-order subpower statistical envelope can therefore be matched by a deterministic \(k=O(\log N/\log\log N)\) bias schedule with known constants, as in the direct case.

The construction does not establish port-independent spatial transfer, polarization, timing/group delay, throughput, censoring or read noise. The scalar approximation debit is valid only after independently qualifying the actual equal acceptance kernel on the admitted observations; real implementation errors require their own bound. No optics, data, simulation or device design was executed.

Dependencies: optics_equal_kernel_spectral_ports_passive_causal_realizability_independent_audit_20261223.md; optics_finite_port_rational_tag_degree_statistical_calibration_independent_audit_20261223.md; optics_airy_weighted_efficiency_spectral_tag_exact_finite_dose_independent_audit_20261223.md.
