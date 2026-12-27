**New recovery-stage document, independently statically audited; not an original historical byte stream.** Exact uncertainty balls and reduced tensor bias, normalized phase/gain units, robust rank not exact identification. Full-law lower requires actual pointwise compensating phase/point-mass admissibility and local color-cross reserve; summary-only lower separate.

# Uncertain phase and affine tilt leverage: identified means and covariance floors

**Analytic bounded-calibration model, no hardware or run.** Keep one known physical translation control and an actual paid side centroid row under the shared compact tilt law \(Q\) of science. Point may separately calibrate nominal moments under its own actual state. The extra phase and gain uncertainties below are fixed unknown nuisance parameters within supplied envelopes, not independent zero-mean trials. Repeating photons does not average them away.

## 1. What the controlled centroid actually identifies

At matched prewindow spectral weight \(w\), an actual branch sees \(X+d_j^{\rm nom}(s)+r_j(s)+A_j(s)U\), where U is the same tilt law and \(r_j\) is an unknown registered translation residual. \(A_j\) is a bounded linear map on tilt; any affine intercept belongs to \(r_j\) or the known nominal offset. Assume the actual conditional shape/throughput/pose kernels allow the normalized first imaginary centroid jets and weights match. After subtracting known offsets and differencing a side against the baseline, the only observed calibrated vector is
\[
 z=\Gamma_0\mu+E\mu+b,\qquad
 \Gamma_0=\int w(A_1^{\rm nom}-A_0^{\rm nom})\,d\nu,\quad
 E=\int w[(A_1-A_0)-(A_1^{\rm nom}-A_0^{\rm nom})]\,d\nu,\quad
 b=\int w(r_1-r_0)\,d\nu .
\]
Here \(\mu=E U\), with any known common normalization absorbed in all terms. A known translation control in the baseline can verify/calibrate a relative phase for **its linked exposures**: if A is unchanged, subtracting its commanded offset leaves just their residual translation contrast. It cannot constrain independently allowed b of a side path. If the side residual is tied to a calibrated translation path, that *additional* relation can reduce or eliminate b. If an unknown phase \(r(s)=r_0+s r_1\) is exactly common to both rows, it cancels in z but the common chromatic term \(s r_1\) can still confound the true source covariance. With unequal or uncertain effective spectral weights, unknown \(\int(w_1-w_0)m_X\,d\nu\) is another nuisance; the matched-weight result cannot be used as though it were only phase uncertainty.

When fixed \(A_j(s)=sB_j\) plus residual \(r_j(s)=r_{j0}+s r_{j1}\), a normalized row contrast has form
\[
 (r_{10}-r_{00})+\bar s[(B_1-B_0)\mu+(r_{11}-r_{01})].
\]
Different matched spectral means can separate a constant relative offset and this composite relative slope, but cannot by themselves distinguish a phase slope from its tilt contribution. In the main branch the physical offset slope \(B_0\mu+r_{01}\) and blur covariance \(B_0\Sigma_c B_0^\top\) are the combinations relevant to covariance; estimating \(\mu\) alone does not identify either when gain/phase remain independently unknown. An achromatic common offset cancels on centralizing.

**Exact identified set for independent unstructured balls.** If \(\|E\|_{\rm op}\le\epsilon_A\) and \(|b|\le\epsilon_b\) are full independent balls, the prior-compatible possible means are exactly
\[
 {\cal U}(z)=\{\mu:\ \|z-\Gamma_0\mu\|\le \epsilon_A\|\mu\|+\epsilon_b\}.
\]
For nonzero µ a rank-one map sends µ to any vector of norm at most \(\epsilon_A\|\mu\|\), and the independent b-ball adds its radius; for zero µ just the b-ball remains. Structured physical calibration instead gives the corresponding actual Minkowski sets, and the displayed ball is an outer bound only. If \(\sigma=\sigma_{\min}(\Gamma_0)>0\) and \(\|\mu\|\le R_U\), nominal inverse with observed-vector error \(\epsilon_z\) gives
\[
 \|\widehat\mu-\mu\|\le (\epsilon_A R_U+\epsilon_b+\epsilon_z)/\sigma .
\]
If \(\sigma>\epsilon_A\), all allowed unstructured actual levers remain invertible (some can be singular when \(\sigma\le\epsilon_A\)); it does **not** restore exact identification of unknown \(\mu,E,b\) from the one contrast. A data-dependent alternative is \((\epsilon_A\|\widehat\mu\|+\epsilon_b+\epsilon_z)/(\sigma-\epsilon_A)\). Intersect with any genuine independent mean prior, rather than claiming lower bounds outside it. No averaging of unknown fixed b by incident count is warranted.

## 2. Exact covariance error with uncertain main coupling/phase

In the main branch write \(Y=X+d_0^{\rm nom}(s)+r(s)+A(s)U\), with \(A=A_0+\Delta A\), \(\|\Delta A\|_\infty\le\epsilon_0\), \(\|A_0\|_\infty\le L_0\). Assume correct target spectral rows and all relevant cross moments are available; this is the error **after** their actual statistical estimation, not a new observability claim. The nominal correction uses known \(A_0\), side-calibrated \(\widehat\mu\), and point \(\Sigma_p\). Set
\[
 c(s)=r(s)+A(s)\mu-A_0(s)\widehat\mu,\qquad
 T_{\rm nom}=\operatorname{Cov}_\tau(Y-d_0^{\rm nom}-A_0\widehat\mu)
              -E_\tau[A_0\Sigma_p A_0^\top].
\]
Conditional on s, \(U-\mu\) is centered and independent of the true source. Therefore the exact deterministic error is
\[
 T_{\rm nom}-T_X =
 \operatorname{sym}\operatorname{Cov}_\tau(X,c)+\operatorname{Cov}_\tau(c)
 +E_\tau[A\Sigma_cA^\top-A_0\Sigma_p A_0^\top].
\]
Write \(\rho_c=\|c-E_\tau c\|_{L^2(\tau)}\), \(\rho_r=\|r-E_\tau r\|_{L^2(\tau)}\), and \(\ell_0^2=\|\ E_\tau[(A_0-E_\tau A_0)^\top(A_0-E_\tau A_0)]\ \|_{\rm op}\). If \(|X|\le R_X\), \(|U|\le R_U\), \(\|\Sigma_c-\Sigma_p\|_F\le r_\Sigma\), then
\[
 \rho_c\le \rho_r+\epsilon_0 R_U+\ell_0\|\mu-\widehat\mu\|,
 \qquad
 \|T_{\rm nom}-T_X\|_F
 \le 2R_X\rho_c+\rho_c^2+L_0^2r_\Sigma+
                      (2L_0\epsilon_0+\epsilon_0^2)R_U^2.
\]
The blur term follows by expanding around \(A_0\) with \(\|\Sigma_c\|_F\le R_U^2\). Any constant achromatic part of c cancels in the central tensor; this distinction matters more than an absolute phase-radius cap. If \(A_0=sI\), then \(\ell_0=\sqrt{\operatorname{Var}_\tau(s)}\); if \(r=r_0+s r_1\), then \(\rho_r=\sqrt{\operatorname{Var}_\tau(s)}\|r_1\|\). For \(A=sB_0\) the two combinations are \(B_0\mu+r_1\) and \(B_0\Sigma_c B_0^\top\); an exact side estimate of µ alone need not determine them. Projection onto the admitted positive tensor bracket and the same determinant-normalized map make this an added shear error of the same order, on top of the separately charged raw field estimation errors.

## 3. Genuine ambiguity witnesses versus certificate allowances

The following show why the linear terms generally cannot be dropped; they are not universal bounds if extra reliable optical rows calibrate the uncertain quantities.

* **Uncertain side phase or gain, known main, covariance exact.** Take matched s-weight rows, main \(A=sI\), side nominal \(sB\) with nonsingular \(\Gamma_0=B-I\) in normalized slope units, and phase residual allowed of form \(s b\) in the side. Choose point prototype \(Q_p=\delta_{\mu_*}\) fixed and true science prototypes \(Q_c^\pm=\delta_{\mu_*\pm hv}\) (all prototype covariances zero). Compensate the true conditional sources by \(\mp s h v\). Then the actual full main/translation-controlled fields are identical, not just centroids. Let the side gains be \(B+E_\pm\) and choose the independent residuals so
\[
 E_\pm(\mu_*\pm hv)+b_\pm=\mp h\Gamma_0v .
\]
The same actual full side fields then agree at every color, because the tilt is a point mass and its entire remaining effect is translation. For a right singular direction v, these calibrations fit whenever \(h\sigma\le\epsilon_b+\epsilon_A\min_\pm\|\mu_*\pm hv\|\), within all support/mean reserves. With a fixed nonzero interior \(\mu_*\) this realizes ambiguity of order \((\epsilon_b+\epsilon_A\|\mu_*\|)/\sigma\) for small radii. Pure gain error need not induce a mean floor when the true mean is zero and phase is exact. Choose a strict compact baseline with conditional true centroid correlated with s perpendicular to v; the two true covariance tensors then differ linearly in h in a nonzero trace-free direction, while their common points, entire main and side laws, all actual spectral rows and MISS agree. If residual phase is restricted to a color-independent offset instead, only the side **centroid** alias follows from matching its integrated offset; full spectral side fields may contain extra information. The full-field gain example uses the permitted one-point tilt prototypes, not unknown broad covariance changes hidden by calibration.

* **Unknown common main chromatic phase even with exact relative lever.** In two worlds add shared residual \(r^\pm(s)=\pm s h e\) to all science settings and translate the true conditional source oppositely. All science fields remain equal and the side contrast even gives the same true µ. If the existing paid reference has no guaranteed copy of this absolute phase residual, take its law identical. The true covariance gap is linear for the same transverse source–color correlation. This is why a known relative side phase is not knowledge of the absolute chromatic phase in science. A genuinely shared calibrated point phase can remove this particular gauge.

* **Unknown main matrix, even centered Gaussian-free compact tilt with exact moments.** Take a fixed centered positive compact tilt law Q with isotropic covariance \(\sigma_Q^2 I\), actual main responses \(A_\pm=s(I\pm hB)\), with \(B\) real trace-free symmetric (e.g. diag(1,−1)). In world + give the true source the other world's pushed-forward tilt blur convolved with the common strict compact baseline Z, and conversely. The full main science fields agree, and any added **centroid-only** side row still has the same centroid since all constituent means are zero. If the separately calibrated point sees only its stipulated reference coupling, fix that law unchanged; do not count a reference that actually measures the uncertain main matrix as uninformative. The true covariance gap is \(4h\,E_\tau[s^2]\sigma_Q^2 B\) up to sign, linear although \(\mu=0\) and \(\Sigma_c=\Sigma_p\). A richer genuine side full field may distinguish this pair; the lower is for the stated centroid-only addition, not every extra optical record.

Under strict positive source/support priors the indicated linear gaps correspond to genuine different det-one shear via the usual inverse intrinsic pullback. Independent mismatch in \(\Sigma_c\) contributes the earlier separate covariance-only floor even with perfect means and phases. These examples show order-sharp residuals in their stated nuisance directions, not an exact universal covariance radius or independence of all terms simultaneously. Any deterministic allowance must be added to the separately qualified statistical error and cannot be reduced merely by increasing n in identical-law worlds. No optical or detector design, measurement, or run.
