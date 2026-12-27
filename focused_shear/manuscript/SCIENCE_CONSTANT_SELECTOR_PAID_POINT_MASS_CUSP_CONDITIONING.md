**New recovery-stage document, independently statically audited; not an original historical byte stream.** Constant calibrated-family exterior selector mass/cusp conditioning uses protected Fourier near-DC interval including arbitrarily small t, known group mass/mean reciprocal cutoff. Actual pure-group point categories and capture floor permit conditional HIT ratio for selector estimation with all true incidents charged, mixed point rank needs verified group fields. Point does not reveal exterior source morphology, no pose-dependent transfer.

# Unknown constant exterior selector: mass/cusp conditioning and paid point calibration

**Analytic author note, not a device or finite exposure recommendation.** Use the actual calibrated normalized clear-Airy square/capture law and true incidence. Let \(B\) denote exterior colors and \(U\) active colors. The unknown selector is constrained to **two true constants**, \(\alpha\) on B and \(\lambda\) on U, shared by all poses, science and calibration states as specified. It only changes the label of an actual HIT. Complete categories are tag HIT \(T=\alpha Y_B+\lambda Y_U\), residual HIT \(H-T\), true MISS \(1-H\), where \(H=Y_B+Y_U\). Arbitrary pose leakage/gain, wavelength dependence within a group, unknown point/science transfer mismatch and phase/spectrum uncertainties are excluded.

## Exact DC conditioning and protected finite error

For the calibration spectrum being used (which must be known in true prewindow units), write \(s=1/\kappa\), \(m_D=\int_D\eta\,d\nu\), \(m_{D,s}=\int_D\eta s\,d\nu\), \(\mu_D=m_{D,s}/m_D\), \(D=B,U\). These are finite prewindow masses, not finite crop totals. When \(m_B,m_U>0\), the tagged un-apertured field's real DC mass and negative first cusp in units \(4/\pi\) give
\[
 M_0=\alpha m_B+\lambda m_U,\qquad
 M_1=\alpha m_{B,s}+\lambda m_{U,s}.
\]
Indeed the true conditional profile has mass one, known Airy \(H_\kappa(t)=1-(4/\pi)st+O(t^3)\) for positive radial t, and bounded registered source/point shifts have no **real** linear term. Divide the known square transform only near DC or on protected intervals used to establish admissible comparison. The determinant is \(m_Bm_U(\mu_U-\mu_B)\). For \(\Delta_s=|\mu_B-\mu_U|>0\), errors \(\varepsilon_0,\varepsilon_1\) on these two rows give
\[
 |\Delta\alpha|\le(\varepsilon_1+|\mu_U|\varepsilon_0)/(m_B\Delta_s),\qquad
 |\Delta\lambda|\le(\varepsilon_1+|\mu_B|\varepsilon_0)/(m_U\Delta_s).
\]
This exhibits the group mass and inverse-cutoff separation penalties. If \(\Delta_s=0\) these two rows are singular, not a theorem that all point/field observations are nonidentifying. If \(\lambda=0\) is supplied, one positive \(m_B\) and mass alone determine the single constant. If a normalized color weight or gain is unknown, there is no equation with a known matrix merely because its nominal passband is available.

Certified finite protected **real** Fourier discrepancy \(E\) between admissible tag fields bounds the difference of \(M_0\) by E. Comparing positive small radial t, the uniform real \(O(t^2)\) remainder bounds the \(M_1\) discrepancy by \(C(E/t+t)\), hence \(C\sqrt E\) with t of order \(\sqrt E\) in the fixed protected near-DC interval. The displayed division by \(\Delta_s\) then applies. This is a conservative deterministic error conversion, not observed mass/cusp at finite dose. An independently qualified finite raw patch estimate plus an admitted physical forward fit may use the prior compact-bandwidth/true Airy tail comparison to supply E; no analytic continuation of noisy estimates or free calibrated moment observation is assumed.

## Paid true point controls can avoid the spectral determinant

A mathematically adequate reference consists of separately counted point opportunities whose true spectral incidence is guaranteed in **one group at a time** (e.g. exact monochromatic reference inside each group), with the same actual selector state. Pure membership is essential; category relabeling of an unknown mixed/captured spectrum is not membership. Let \(\theta=\alpha\) or \(\lambda\). At a fixed registered reference pose and optical state, let \(p\) be its honest pooled HIT probability per true incident. Even if p is an unknown nuisance, the calibrated constant model implies exact category vector
\[
 (\theta p,(1-\theta)p,1-p).
\]
For N independent **paid true incidences**, let S be the number of all HITs and K the number tagged. \(S\sim\mathrm{Bin}(N,p)\), \(K\mid S\sim\mathrm{Bin}(S,\theta)\). At S=0 abstain/fallback; otherwise use \(K/S\). Given a verified positive capture floor \(p\ge p_*>0\), a shortfall \(S<Np_*/2\) has probability at most \(e^{-Np_*/8}\). Conditional Hoeffding gives the simultaneous per-arm width \(\sqrt{x/(2S)}\) except probability \(2e^{-x}\); on no shortfall it is \(\le\sqrt{x/(Np_*)}\). All misses are charged in N and no random hit quota is used as the resource. The event \(S=0\) carries no selector information; without a capture floor no uniform finite-incident guarantee follows (at \(p=0\) the exact law is constant in \(\theta\)). The raw capture p need not be known to self-normalize this **pure group classifier**; its use here does not authorize conditional-HIT normalization of the science/exterior field. Unverified active spectral contamination or a state-dependent selector invalidates the binomial law.

One can alternatively use one known mixed-spectrum point. If the true measured/calibrated point group contributions at a fixed finite set of poses are \(v_B(z_j),v_U(z_j)\), sample tag indicators in true incident units there. The linear response matrix \(A_{j,:}=(v_B(z_j),v_U(z_j))\) must have a verified nonzero least singular value \(\sigma_*\). Then count radii \(e_j\) on the actual tag probabilities yield coefficient vector error at most \(\sigma_*^{-1}(\sum_j e_j^2)^{1/2}\) by pseudoinverse and convex clipping to \([0,1]^2\). A point with verified positive masses and distinct inverse-cutoff means in its admitted spectrum has nonproportional group fields (otherwise their exact mass/cusp ratios would agree); exact spatial analyticity implies that some two points in any open pose patch give rank two. This is an existence argument, not a lower bound on \(\sigma_*\) for arbitrary chosen poses or an assumption that a nominal PSF publishes those point rates. Any measured A matrix uncertainty requires its own conditioning debit; matching only relative image shape does not supply raw \(v_D\).

## Use in the science exterior error budget

Let \(\widehat\alpha,\widehat\lambda\) have verified error radii \(r_\alpha,r_\lambda\) from the separately paid controls and let \(\widehat c=\widehat\alpha-\widehat\lambda\). A robust physically nonzero tag contrast requires \(|\widehat c|>r_\alpha+r_\lambda\). With independently valid actual tag and pooled raw errors \(r_T,r_H\) in a matched science/exterior pose, the nominal subtraction score yields exterior field discrepancy
\[
 \left|\frac{\widehat T-\widehat\lambda\widehat H}{\widehat c}-Y_B\right|
 \le \frac{m_B r_\alpha+m_U r_\lambda+r_T+|\widehat\lambda|\,r_H}{|\widehat c|},
\]
where these \(m_D\) are the **science** group masses (not calibration group weights when spectra differ). Only an admitted matched forward fit can carry this through the fixed-gap target modulus, with exterior true target moments separately supplied/qualified. Charge science \(N_s\), any separate exterior controls \(N_\mathrm{aux}\), and the actual calibration incidences \(N_B^{\rm cal}+N_U^{\rm cal}\) or mixed-point pose sum. Joint confidence uses their separate failure allocations; shared auxiliary scores need not be independent. If no contrast or no same-state selector qualification passes, abstain from this transfer. No actual calibration data, real measurement proposal or practical dose claim.
