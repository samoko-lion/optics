**New recovery-stage document, independently statically audited; not an original historical byte stream.** Qualified true same-site two independent point reference group proportions, capture/rank/contrast floors and actual scene counts, coupled conditional residual and ideal exterior-field Lipschitz fill; no assumption of unknown selector map derivative. Distinct true paid reference/source/science budgets, fixed-gap qualified inference, not practical dose.

# Paid local calibration of smooth selector maps: exterior profile confidence without a map derivative bound

Analytic donor pending independent audit. Fixed known true-incident clear-Airy square/capture and physical registration, known active/exterior color sets and transfer, and common extended source in the science and auxiliary arm. Two unknown groupwise routing probabilities \(\alpha(z),\lambda(z)\in[0,1]\) may be arbitrarily smooth in pose but have **no assumed derivative bound**. They only split actual HITs (exterior group B and active group U); pooled HIT \(H=b+u\), raw exterior \(b=Y_B\), joint tag \(T=\alpha b+\lambda u=\lambda H+c b\), \(c=\alpha-\lambda\), residual HIT \(H-T\), and true MISS \(1-H\). No unverified timing/threshold effects or per-color response within a group. The new assertion is local matched reference and source controls followed by ideal **exterior-field** interpolation, not interpolation of unknown maps and not a calibrated point standing in for an extended exterior profile. No run, actual exposure or device recommendation.

## 1. True reference budgets and local rank reserve

At each chosen site \(z_i\), measure two calibrated point/reference designs **at the same actual routing state \((\alpha_i,\lambda_i)\) as the source sample at that registered site**. Let the actual pooled reference captures be \(p_{ij}>0\), \(j=1,2\), and let \(w_{ij}\in[0,1]\) denote the real fraction of this point's HIT probability originating in group B, from its independently known/qualified absolute group capture model. These reference fractions need not equal the unknown source fraction \(b_i/H_i\). A verified positive capture floor \(p_{ij}\ge p^*_{ij}\) is enough for counts; p does not otherwise need to be estimated. A nominal \(\bar w_{ij}\) can carry qualified uncertainty below; exact known groups \(w=0,1\) are the pure designs. Order the nominal fractions and write \(\Delta_i=\bar w_{i2}-\bar w_{i1}>0\). In the calibrated exact case this is equivalent to rank two of the actually measured true group-row matrix: its determinant has modulus \(p_{i1}p_{i2}|w_{i2}-w_{i1}|\). Two repetitions of the same mixed design are not two independent rows. When w carries interval error, require a real rank reserve if reporting map calibration (e.g. \(\Delta_i>\delta w_{i1}+\delta w_{i2}\)), not just a nominal matrix.

For \(N_{ij}\) **paid true independent point incidences**, retain all misses and untagged hits. Let \(S_{ij}\) count pooled HIT and \(K_{ij}\) count tagged HIT in those same records. Conditional on pooled HIT the tag fraction is \(\zeta_{ij}=\lambda_i+c_i w_{ij}\) if exactly state-matched, so
\[
 S_{ij}\sim{\rm Bin}(N_{ij},p_{ij}),\qquad
 K_{ij}\mid S_{ij}\sim{\rm Bin}(S_{ij},\zeta_{ij}).
\]
For \(S>0\) use \(\hat\zeta=K/S\), with conditional confidence error \(\sqrt{x/(2S)}\) except probability \(2e^{-x}\). A qualified capture floor gives \(S\ge Np^*/2\) except probability \(\le e^{-Np^*/8}\), hence deterministic good-event radius \(\sqrt{x/(Np^*)}\). Sites with \(S=0\) cannot calibrate that row. These are two **actual reference doses** at each site, not a captured-HIT quota or a normalization of the science field. Reference label conditionalization estimates a selector fraction only; it does not divide the true incident field by hits.

For later algebra let \(e_{ij}\) bound \(|\hat\zeta_{ij}-(\lambda_i+c_i\bar w_{ij})|\). With exact matched state and known fraction error \(|w-\bar w|\le\delta w\), use \(e=\sqrt{x/(2S)}+\delta w\), since \(|c|\le1\). An additional independently certified reference-to-source routing-row mismatch \(e^{\rm state}_{ij}\) adds to e. For example independent bounds on both selector changes at that site imply a bound by their maximum on a convex mixture row. Positional proximity alone does **not** certify selector mismatch in this model: without a map modulus, only genuinely same realized pose/routing state or an independently measured mismatch can be used. A shift of a jointly matched actual site relative to its nominal spatial coordinate is a separate exterior-field geometric effect below.

Solve the nominal two equations with \(\hat c_i=(\hat\zeta_{i2}-\hat\zeta_{i1})/\Delta_i\) and \(\hat\lambda_i=\hat\zeta_{i1}-\bar w_{i1}\hat c_i\). Keep these linear estimates in the interpolation formulas (separate clipping of each calibrated constant need not preserve the identity). A valid contrast confidence radius is
\[
 r_{c,i}=(e_{i1}+e_{i2})/\Delta_i,\qquad |\hat c_i|>r_{c,i}
\]
as the nonzero true-contrast certificate. When the nominal design itself has exact zero rank or the realized contrast is not certified nonzero, omit that site or use only its trivial exterior range. Large errors do not become an identifiable exterior response by fitting a smooth unknown map.

## 2. Coupled source marks and barycentric calibration transport at a site

At each accepted site take \(N_{i}^{\rm loc}\) paid true same-source auxiliary incidences with complete actual categories \(T,H-T,1-H\), independent within that fixed site/state. Let \(\hat H_i=S_i/N_i^{\rm loc}\), \(\hat T_i=K_i/N_i^{\rm loc}\) be the two raw means **computed on the same incidences**, with S pooled and K tagged. When \(H_i>0\), set the unknown actual source exterior mix \(w_i=b_i/H_i\in[0,1]\), and \(\zeta_{s,i}=\lambda_i+c_iw_i\). Exactly \(K_i\mid S_i\) is binomial with that fraction. Therefore on a valid event
\[
|\hat T_i-\zeta_{s,i}\hat H_i|
   \le \frac{\sqrt{S_i x/2}}{N_i^{\rm loc}}
   =:d_{s,i}
\]
except probability \(2e^{-x}\). If \(S_i=0\) the residual is identically zero; no positive source capture floor is required for this **raw** residual bound. Separately take \(|\hat H_i-H_i|\le r_{H,i}\), e.g. the unconditional Hoeffding radius \(\sqrt{x/(2N_i^{\rm loc})}\) (or a separately certified simultaneous actual-count radius). These two source events can be unioned; they are not assumed independent. If \(H_i=0\), true \(b_i=0\), and the raw estimator is exactly zero on its always-all-MISS record once calibration passes.

Use barycentric weights
\[
v_1(w)=\frac{\bar w_{i2}-w}{\Delta_i},\qquad
v_2(w)=\frac{w-\bar w_{i1}}{\Delta_i}.
\]
They sum to one and give the full affine interpolation, \(\hat\lambda_i+\hat c_i w=\sum_jv_j(w)\hat\zeta_{ij}\), while \(\lambda_i+c_iw=\sum_jv_j(w)(\lambda_i+c_i\bar w_{ij})\). Thus at the true unknown source fraction
\[
|\hat\lambda_i+\hat c_i w_i-\zeta_{s,i}|
   \le |v_1(w_i)|e_{i1}+|v_2(w_i)|e_{i2}.
\]
This avoids replacing calibration by a worst eigenvector norm if its actual interpolation direction is bracketed. In particular if the known admissible source mix lies between the two nominal point mixtures, the weights are nonnegative and this term is at most the larger row error. The **contrast** certification above still costs the reciprocal separation \(1/\Delta_i\). For mixtures beyond their span, the extrapolation factor is expressly paid; a safe all-fractions bound is \(\sum_j |v_j(w)|\le1+2/\Delta_i\). Pure group reference designs bracket every source mix if both are available and truly match the source routing state.

Compute the raw exterior anchor \(\tilde b_i=(\hat T_i-\hat\lambda_i\hat H_i)/\hat c_i\), optionally clip the *result* to \([0,m_B]\) where \(m_B\) is the known original-incidence exterior opportunity mass. On the simultaneous calibration/source event,
\[
|\tilde b_i-b_i|
\le w_i r_{H,i}
 +\frac{d_{s,i}+\hat H_i\big[|v_1(w_i)|e_{i1}+|v_2(w_i)|e_{i2}\big]}{|\hat c_i|}.
\tag{1}
\]
This follows exactly from subtracting \(w_i\hat H_i\) first, using the same-incidence source residual, then comparing \(w_i\hat H_i\) to \(b_i\). Multiplication by \(\hat H_i\) and true denominators retain absolute incident weighting; the conditional fractions do not become capture-normalized exterior science fields. For a reportable radius take the supremum of the right side over a known set \(W_i\ni w_i\), at worst \([0,1]\). If externally admitted opportunity masses bound \(b\le m_B,u\le m_U\) and a positive lower interval on \(H_i\) is known, it is allowable to narrow \(W_i\) using them. A simultaneous confidence interval from direct linear feasibility may also be used instead of (1); no nonlinear average of subjects with different states is made.

If \(T_i,H_i\) come from different true samples (or H from the separately fit primary science field) the coupled residual \(d_{s,i}\) does not apply. Use raw confidence radii \(r_T,r_H\) and the exact triangle identity with \(r_T+|\hat\lambda_i| r_H\), plus the corresponding selector uncertainty debit. Do not count a pooled-H statistic on the same auxiliary marks as an additional dose.

## 3. Fixed local anchors give a profile field bound without map smoothness interpolation

Let \(F\) be the fixed observed fitting square and \(z_i\) the accepted actual source/point sites. With the ideal calibrated operator the actual exterior field has Lipschitz bound
\[
L_B\le A_Qm_B\kappa_+^3/(3\pi^2)
\]
in Euclidean pose coordinates, from Fourier support and \(\int_{|k|\le\kappa_+}|k\cdot e|\,dk=4\kappa_+^3/3\) in any unit direction. This is a property of **b**, not of the distorted source tag field or uncalibrated \(\alpha,\lambda\). With certified anchor radii \(r_{B,i}\) from (1), the simultaneous interval at any \(z\in F\) is
\[
[0,m_B]\ \cap\ \bigcap_{i\text{ accepted}}
[\hat b_i-r_{B,i}-L_B|z-z_i|,\ \hat b_i+r_{B,i}+L_B|z-z_i|].
\]
In particular exterior-field sup radius
\(
r_B=\sup_{z\in F}\min_{i\text{ accepted}}\{r_{B,i}+L_B|z-z_i|\}
\)
is sufficient, with deterministic fill-distance \(h\) giving simpler \(r_B\le\max_i r_{B,i}+L_B h\) for a qualified coverage set. It is legitimate that the accepted subset or radii depend on data, because all confidence events were first paid simultaneously for the predeclared sites/reference/source scores. If no site passes contrast/rank or weighted fill is unusably large, abstain/fallback. A known coordinate error relative to the fill grid adds \(L_B\delta_z\) only if point and source still match each other's *same actual pose/routing state*; otherwise there is a separate selector-state qualification, not an ideal field debit.

For fixed calibrated active-band gaps, real sinc-safe protected rays and supplied exterior true target moments, combine this r_B with the independent or legitimately reused admissible total-science raw fit radius \(r_s\). Use an admitted joint near-fit to the data (possibly to per-site intervals), making active pair raw discrepancy \(\le 3(r_s+r_B)\) on the good event; only **admitted true fields** enter the known fixed-gap comparison. This gives a sufficient target confidence \(C\Omega(3[r_s+r_B])^\beta\) with the previously checked fixed-gap modulus and positive target tensor prior. No derivative bound on \(\alpha,\lambda\) appears because maps are never interpolated outside their actual calibrated sites. Posing more sites improves only the geometric fill after their admission and rank checks; it is not an assumed dense point observation of the unknown exterior extended source.

Charge all \(N_{\rm ref}=\sum_{ij} N_{ij}\) true point/calibration incidences, all \(N_{\rm loc}=\sum_i N_i^{\rm loc}\) true source auxiliary incidences, and any separately paid primary science incidences. For a finite design allocate failure budgets to the reference capture shortfalls and conditional count errors, the same-incidence source residual and raw H confidence, and the primary score fit, and use their union; if pooled marks from one arm also serve another fit, count them just once with the correct covariance/union proof. A measured response or routing bias not included in the guards is not repaired by this bound. No general smooth-map interpolation, optimal sites/dose, real hardware, model drift, external data or optical runs are asserted.
