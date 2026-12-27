**New recovery-stage document, independently statically audited; not an original historical byte stream.** Reduced-shear Lipschitz on fixed SPD floor, inverted sufficient calibration phase/gain/blur error caps. Linear requirements only specific admitted exact-alias witnesses; not an instrument tolerance or recommendation.

# Conservative phase/gain calibration target for a requested shear tolerance

**Analytic requirement in the stated matched raw-observation model, not an instrument prescription.** Fix independently justified compact source/tilt radii \(R_X,R_U\), the actual selected spectral law, nominal gain map and side rank, and a true positive covariance floor \(T\succeq mI\), \(m>0\). Gauges refer to the fixed physical angular coordinates and calibrated prewindow spectral weights. A radius measured from different cropped source data cannot be substituted without a guarantee. No optical/data or hardware action.

## 1. Explicit conversion of a covariance budget into shear

For the standard two-component determinant-normalized reduced shear,
\[
 g(T)=\frac{(T_{11}-T_{22},\,2T_{12})}
                  {\operatorname{tr}T+2\sqrt{\det T}},
\]
the Frobenius-to-Euclidean Lipschitz constant on \(T\succeq mI\) is at most \(1/(2\sqrt2\,m)\). In eigen-coordinates its magnitude is \((\sqrt{\lambda_1}-\sqrt{\lambda_2})/(\sqrt{\lambda_1}+\sqrt{\lambda_2})\). For each diagonal derivative the absolute value is at most \(1/(4m)\), using \(r/(1+r)^2\le1/4\) at \(r=\sqrt{\lambda_1/\lambda_2}\) (and the reciprocal when needed). The perpendicular derivative from the off-diagonal entry is \(2H_{12}/(\sqrt{\lambda_1}+\sqrt{\lambda_2})^2\). The radial and perpendicular terms are orthogonal, and the off-diagonal Frobenius coordinate is \(\sqrt2 H_{12}\), giving the displayed bound; at equal eigenvalues use the smooth explicit formula. The convex floor class permits integrating along the segment. Project a nominal tensor to the known convex SPD bracket before converting if necessary; Frobenius projection does not increase error to the true tensor.

Allocate a desired final tolerance \(\varepsilon\) between the separately established finite-data error and a deterministic calibration budget \(\varepsilon_{\rm cal}>0\) (e.g. half when the other half is a proved error, not an assumption). Set
\[
 B=2\sqrt2\,m\,\varepsilon_{\rm cal}.
\]
If the statistical guarantee is high probability only, add the usual bounded invalid-event term for an unconditional RMS statement; do not use the whole tolerance twice.

## 2. Sufficient phase, leverage and blur inequalities

Use the affine residual model already audited. Let the actual main tilt response be \(A=A_0+\Delta A\), \(\|A_0\|_\infty\le L_0\), \(\|\Delta A\|_\infty\le e_0\), with independently certified centered chromatic phase radius \(\rho_r=\|r-E_\tau r\|_{L^2(\tau)}\). Let \(r_\Sigma\) bound the prototype covariance mismatch in Frobenius norm, and define the known dispersion
\[
 \ell_0^2=\|E_\tau[(A_0-\bar A_0)^\top(A_0-\bar A_0)]\|_{\rm op}.
\]
The matched paid side contrast has nominal rank \(\sigma_0=\sigma_{\min}\Gamma_0>0\). In its **actual normalized centroid units**, bound independent side gain error by \(e_A\), side differential phase by \(e_b\), and measured contrast error, when included here, by \(e_z\). Then \(E_\mu=(e_A R_U+e_b+e_z)/\sigma_0\) bounds the mean error. Enforce \(e_A<\sigma_0\) only if also claiming that every physically admissible side map remains full rank; it does not remove fixed phase/gain ambiguity. If the stochastic centroid contribution is already in the separately budgeted \(r_{\rm stat}\), omit it from \(e_z\) here.

From the exact identity,
\[
 R_\mathrm{drift}=\rho_r+e_0R_U+\ell_0 E_\mu,\qquad
 R_\mathrm{blur}=L_0^2r_\Sigma+(2L_0 e_0+e_0^2)R_U^2
\]
give \(\|T_{\rm nom}-T_{\rm true}\|_F\le2R_X R_\mathrm{drift}+R_\mathrm{drift}^2+R_\mathrm{blur}\). The first term uses physical source covariance with the color-varying residual; a constant known or unknown achromatic translation is not a central-tensor error. Choose any \(0<\theta<1\) and let
\[
 u_*=\sqrt{R_X^2+\theta B}-R_X
     =\frac{\theta B}{\sqrt{R_X^2+\theta B}+R_X}.
\]
A simple **certified sufficient target** is \(R_\mathrm{drift}\le u_*\) and \(R_\mathrm{blur}\le(1-\theta)B\). In particular, with positive slack in these expressions, equivalent conservative caps on the budgets are
\[
 e_0\le\min\left\{
 \frac{u_*-\rho_r-\ell_0 E_\mu}{R_U},
 \ \sqrt{L_0^2+\frac{(1-\theta)B-L_0^2r_\Sigma}{R_U^2}}-L_0
 \right\},
\qquad
 e_b+e_A R_U+e_z\le\frac{\sigma_0}{\ell_0}(u_*-\rho_r-e_0R_U),
\]
where the second display is used only for \(\ell_0>0\) and trivial zero-radius cases are handled by the original inequalities. A negative slack signals the chosen certificate does not meet the requested budget; it does not prove physical impossibility.

For the common affine-in-s case \(A_0=sB_0,\ A=s(B_0+\Delta B),\ r=r_0+s r_1\), sharpen drift to \(\sqrt{\operatorname{Var}_\tau(s)}\,(\|r_1\|+R_U\|\Delta B\|+\|B_0\|E_\mu)\), and use the blur bound \(E_\tau[s^2]\{\|B_0\|^2r_\Sigma+[2\|B_0\|\|\Delta B\|+\|\Delta B\|^2]R_U^2\}\). Units of side slope, detector angular offset and gain must be calibrated in the same normalization; a known commanded translation does not bound an unrelated chromatic residual. At fixed nonzero coefficients and margins these conditions give the conservative linear-in-\(\varepsilon\) target. Near-monochromatic spectra suppress the drift lever \(\sqrt{\operatorname{Var}(s)}\), but not the blur-gain term \(E[s^2]\). If the actual cross-covariance \(\operatorname{Cov}(X,c)\) is independently zero for the full allowed drift, the corresponding safe bound is quadratic and a \(\sqrt{\varepsilon}\)-scale drift allowance suffices. This is not a claim of an irreducible quadratic error; science may identify and remove the mean in that subclass.

## 3. Why linear scaling can be required, only on the stated exact witnesses

The following are information lower examples after physically allowing the stated nuisance perturbations, not universal inverse requirements on all optical states.

* **Allowed common chromatic phase gauge.** Let \(\operatorname{Cov}_\tau(X,s)=b f\) with \(b>0\) and \(f\perp e\). Take two admissible phases shifted by \(\pm s h e\) and true sources shifted oppositely, with the independently uncertain phase not separately observed on the paid reference. All actual science paths with that shared gauge agree, and the true covariance tensors differ by \(2h b(fe^\top+ef^\top)\) up to sign. Choose a fixed diagonal baseline in the \(e,f\) frame with strict reserves; the two off-diagonal signs then have the same trace and determinant, so if \(T\preceq MI\), their shear gap is at least \(hb/M\). Any identical-law estimate has worst RMS at least \(hb/(2M)\). If the phase-slope uncertainty admits \(h\) up to its stated radius, a uniform guarantee of size \(\varepsilon\) on this witness forces that radius to be \(O(\varepsilon)\). If phase is truly calibrated by the same reference or if the spectrum/cross correlation is absent, this particular requirement need not hold.
* **Side phase/gain ambiguity despite known main.** In normalized matched slope units the previous full alias uses genuine point-mass science tilts \(\mu_* \pm hv\), fixed independent point, and opposite source shifts. If v is a least singular direction, nuisance solutions exist whenever \(h\sigma_0\le e_b+e_A\min_\pm\|\mu_*\pm hv\|\), using admitted actual \(s\,b\) phase or rank-one gain correction. Choosing nonzero \(\mu_*\) and an admitted transverse source–color cross as above gives a shear lower linear in h. Thus for that family a combined side radius \(e_b+e_A\|\mu_*\|\) of the corresponding order \(\sigma_0\varepsilon\) is genuinely necessary up to its fixed source/tensor constants. An integrated centroid-only phase ball does not establish full-field equality without the actual pointwise chromatic allowance. At \(\mu_*=0\), exact phase and robust rank, pure side gain uncertainty creates no analogous mean floor.
* **Uncertain main blur gain, centered tilt, side centroid only.** In the prior transverse swap take \(A_\pm=s(I\pm hD)\), \(D=\operatorname{diag}(1,-1)\), and a fixed centered compact tilt with covariance \(\sigma_U^2I\). The full science fields are equal by the swapped source blur and the side centroid remains zero. The paid reference is identical only when it does not actually independently measure the uncertain main gain. The two true diagonal tensors for a radial baseline have equal trace/determinant and difference \(-4h E_\tau[s^2]\sigma_U^2 D\); their shear gap is at least \(2hE_\tau[s^2]\sigma_U^2/M\). The corresponding gain radius must shrink linearly for uniform accuracy on this admitted witness, even though means agree. This is not a lower against a genuinely richer calibrated full side-field observation.

Thus these sufficient thresholds separate phase, leverage conditioning and blur scales, and the indicated witness-dependent linear orders can be sharp. They are not exact global minimax constants or permissions to treat unqualified phase or gain data as calibrated. No detector, wavelength choice, physical precision recommendation, shot threshold or execution.

Dependency: optics_uncertain_affine_tilt_leverage_phase_identified_set_and_covariance_robustness_20261223.md and its independent instrument audit.
