# Actual finite iid covariance upper under certified spectral label-TV calibration error: signed nonunit direct scores

**Archival status:** independent mathematical and physical-scope PASS for the stipulated fixed calibrated observation and source prior. No unknown calibration or moving-collar, sharp minimax or device claim.

**Separate analytic candidate requiring independent review.** The previously dual-reviewed deterministic weighted-norm/range decoder tradeoff and spectral calibration debit are extended to an actual finite statistical upper. The key point is a linear signed finite-measure extension of the reviewed positive-normalized population moment adjoints; it never treats a signed/nonunit actual decoded row as a known positive normalized source. This is a sufficient robust consistency design, not necessary calibration tolerances, sharp rate, minimax, arbitrary unknown mask inference, actual hardware, practical dose or new optical result. No execution.

## 1. Actual fixed optical experiment and independently supplied calibration budget

Use either the accepted known normalized hard-annular or quadrature-core operator, with fixed known pupil parameters (positive radii/phase-core contrast as already stipulated), fixed positive compact reciprocal cutoff band \([L,U]\), known normalized continuous positive incident \(q(s)\), declared admitted-plane unit gain, fixed zero chromatic displacement and registered unit square. All conditional source laws \(\mu_s\) are positive probabilities, measurably dependent on s, on a common spatial radius-R support. Nothing here requires spectral smoothness, radiality or known profiles. The desired selected covariance is of their actual true prewindow normalized source mixture; physical reduced shear additionally requires the same uniform selected tensor floor and stipulated aggregate intrinsic-isotropy/inverse-pullback support conditions.

For each n true incident opportunities, let \(B_n\) be a known measurable selected set, mass \(m=m_n=\int_B q\in(0,1)\) known, and \(a_B=1_B/m\). The nominal calibrated conditional-on-a-real-HIT label routing vectors \(r_B,r_C\) are distinct elements of the *known* finite K-slot probability simplex (K may vary with n, all possible actual HIT slots including residual and nominal-zero specified). Write \(\bar r(s)=r_B1_B+r_C1_{B^c}\). Actual legal HIT routing vector \(r(s)\) obeys independently supplied deterministic spectral calibration bound
\[
 \int q(s)\operatorname{TV}(r(s),\bar r(s))\,ds\le\eta=\eta_n,
\]
with probability TV half coordinate l1. This is not a measured tag count nor inferred from actual accepted photons. All geometric/optical/incident-spectrum conditions common across comparisons; the only calibration debit concerns the conditional tag probabilities.

Choose a known real decoder \(w=w_n\) before independent science acquisition, using fixed nominal calibration and known certified bounds (not dependent on realized science marks), satisfying \(w^\top r_B=1/m,\ w^\top r_C=0\). Explicit values on every K slot, even those nominally zero, are required; canonical constrained designs in the reviewed tradeoff can set nominal-zero slots to 1 inside the feasible extrema. Score zero on true pooled MISS. Define
\[
 a=m r_B+(1-m)r_C,\quad L_w=\operatorname{osc}(w),\quad
 Q_w=\sum_c a_c w_c^2,\quad
 E=L_w\eta,\quad V=Q_w+L_w^2\eta .
 \tag{1}
\]
We use separate names \(L_w\) (decoder range) and L (spectral band lower end). By nominal constraints \(\sum a w=1\) and min w<=0<=max w, so \(Q_w\ge1,\max|w_c|\le L_w\). All these may vary with n without changing the fixed optical/pose/source-support constants. Independent externally obtained random calibration certificates may require a separate conditioning/failure accounting; the present proof takes supplied valid deterministic budgets and known decoder, and does not assume a free calibration dataset.

For one actual incident at registered pose p, the true exhaustive outcome distribution is \(P_c(p)=\int q(s)J_s(p)r_c(s)\,ds\) for K HIT slots, \(P_M=1-\int q J_s\), where each \(J_s\in[0,1]\) is from the same physical color-specific source square capture. The real score Z=w_c or zero on MISS has expectation
\[
 f_w(p)=\int q(s)\widetilde a_w(s)J_s(p)\,ds,\qquad
 \widetilde a_w(s)=w^\top r(s).
\]
Here the effective actual row \(\widetilde a_w\) need not be positive, unit-mass or known exactly. Nevertheless the signed row error is
\[
 \int q|\widetilde a_w-a_B|\le E,\qquad
 T_w:=\int q|\widetilde a_w|\le1+E,\qquad
 |\widetilde c-1|\le E,\quad \widetilde c=\int q\widetilde a_w .
 \tag{2}
\]
All use the equal-mass actual/nominal HIT mark vector and \(L_w\) probability-TV bound from the dual-reviewed decoder tradeoff. The decoded signed compact spatial measure \(\widetilde\nu_w=\int q\widetilde a_w\mu_s ds\) differs from actual true normalized target \(\nu_B=\int q a_B\mu_s ds\) in signed total variation norm by at most E. This source-side spectral certificate is stronger than mere raw patch proximity and is essential.

Same-physical-kernel actual score second moment satisfies
\[
 {\mathbb E}(Z^2\mid p)
 =\int q J_s\sum_c w_c^2 r_c(s)\,ds
 \le Q_w+\operatorname{osc}(w^2)\eta\le V .
 \tag{3}
\]
The last inequality uses \(|w_c|\le L_w\). The common MISS and all K actual HIT slots are counted; this is actual uniform upper for second moment, not necessarily exact variance. Actual complete-category per-pose TV relative to the nominal routing at the same physical source also <=eta; using squared complete score vector including MISS zero gives the same conservative \(L_w^2\eta\) correction. There is no change in optical PSF, throughput, spectrum or source induced by switching the decoder. These are exactly the already reviewed deterministic and variance certificates, not new inference of actual h.

## 2. Actual iid coefficient covariance with potentially growing signed score

Take all n fresh independent true incident trials, actual logged iid uniform real poses on the same one fixed nonempty bounded square \(D=p_0+[-b,b]^2\), independently drawn before each incident. Each trial uses one real physical categorical outcome; same marks supply all scores and moments. Include true MISS pose and zero score. There is no conditional-on-hit renormalization, surrogate independent tag trials or imaginary additional poses.

Use the established real orthonormal total-degree-J tensor Legendre basis \(\psi_\alpha(x)\) for the uniform **probability** measure on \([-b,b]^2\). The coefficients of actual signed raw field \(f_w(p_0+x)\) and estimates are
\[
 c_\alpha=\int f_w(p_0+x)\psi_\alpha(x)\,d\lambda(x),\qquad
 \hat c_\alpha=n^{-1}\sum_{i=1}^n Z_i\psi_\alpha(p_i-p_0).
\]
These are unbiased for the actual decoded field (not for the ideal band field without error). Independence across true incidents and (3) give for any real coefficient vector v
\[
 {\mathbb E}|v^\top(\hat c-c)|^2\le (V/n)\|v\|^2,\qquad
 \operatorname{Cov}(\hat c)\preceq(V/n)I.
\]
This variance proof does not require uniformly bounded w across n, only the displayed finite V at each n. No assumption of independence across modes, target rows or multiple labels from a single trial. Define the deterministic variance reserve \(N_{\rm eff}=n/V\); it is not a number of actual accepted photons or a reduced independent sample. No K-slot factor: each real incident contributes one scalar value Z no matter how many known label possibilities.

## 3. Exact linear signed extension of the established population moment adjoints

The held direct score proof `optics_energy_band_actual_fixed_iid_weighted_endpoint_score_subpower_covariance_upper_20261223.md` (dual-reviewed) uses a geometry-only sequence of real linear vectors \(\ell_{J,k}\) (one per finite directional raw first/second component) acting on the population Legendre coefficient vector. It establishes, for a **normalized nonnegative spectral weight** on the same compact band with arbitrary compact unit conditional sources, uniform bounds
\[
 \left|\ell_{J,k}^\top c_\tau-M_{\tau,k}\right|\le C e^{-cJ},\qquad
 \|\ell_{J,k}\|_2\le C\exp[J\log(J+1)+C'J].
 \tag{4}
\]
The constants and vectors are fixed by optical geometry, band/support/pose limits and chosen J, not by the spectral weighting law/profile or selected band mass. This independence is explicit in its sections 3–4 and the underlying direct matching-tag proof. It uses compact Fourier bandwidth, factorial raw Taylor error, population Legendre extrapolation onto a growing mathematical ball, guarded fixed signed real Fourier intervals with known aperture floor, flat-top window and signed-germ interpolation. None of its virtual continuation/proof-window values are actual observed additional data. The normalized positive law in the population proof supplies uniform amplitude and holomorphic bounds; it does not supply a weight-dependent coefficient or measured spectral node.

For completeness, the central normalized transfer germ for each color has arithmetic average one over its two *signed analytic* germs at the same signed coordinate t (local clear-active and, for hard annulus, mixed saturated guards). Thus for an arbitrary integrable real spectral weight \(\alpha(s)\) the corresponding arithmetic-average preaperture characteristic function at guarded ray v is
\[
 G_\alpha(t)=\int q(s)\alpha(s)\widehat\mu_s(tv)\,ds.
\]
Uniform compact support and fixed signed central branch analyticity justify integration against finite signed spectral rows. Even if \(\int q\alpha\ne1\), the identity remains linear: its value at zero is that true signed mass; first/raw-second directional moments with negative Fourier sign are \(iG'_\alpha(0),-G''_\alpha(0)\). For this arithmetic-average **1-weighted-row** extraction there is no pure optical cubic moment subtraction, which would require actual weighted unit-flux correction for the separate s-weight row. We neither falsely assume \(G_\alpha(0)=1\) nor insert a nominal higher pure-optical mass in the present score.

The strongest straightforward proof of uniform extension of (4) uses a mathematical Jordan decomposition of the actual spectral row:
\[
 \widetilde a_w=\widetilde a_+-\widetilde a_-,\qquad
 \alpha_\pm=\int q\,\widetilde a_\pm\ge0,\qquad
 \alpha_++\alpha_-=T_w\le1+E .
\]
Whenever \(\alpha_\pm>0\), use the positive unit spectral law \(q\,\widetilde a_\pm/\alpha_\pm\) on the same fixed compact band and the same compact conditional probabilities. These laws can vary arbitrarily with n and need not have continuity/floors. The reviewed population bounds (4) are uniform on precisely these positive normalized laws. No knowledge of the actual decomposition or its masses is needed to form \(\ell_{J,k}\): all such laws use the same vectors, because the pure source 1-row arithmetic average is linear and has no weight-dependent additive correction. If \(\alpha_\pm=0\) omit that term. By linearity of the physical field, coefficient integration and raw moment identity, multiply (4) by \(\alpha_\pm\), subtract field/moment terms and triangle:
\[
 |\ell_{J,k}^\top c-\widetilde M_{w,k}|
 \le C(\alpha_++\alpha_-)e^{-cJ}
 \le C(1+E)e^{-cJ}.
 \tag{5}
\]
The coefficient norm bound is unchanged. Equation (5) is a population analysis for the single actual signed decoded field; the Jordan parts are not separately measured/observed, not additional counts and not inferred latent colors. It does not require the actual signed row to be normalized or positive. The target normalization remains the supplied true \(m\), independent of actual selected/captured/tagged mass. This explicitly establishes the signed finite-measure transfer rather than blindly citing a normalized proxy estimator.

Now form the same actual linear estimators \(\widehat M_{w,k}=\ell_{J,k}^\top \hat c\) from actual marks. By (2), (3), (5),
\[
 \boxed{\displaystyle
 \big(\mathbb E|\widehat M_{w,k}-\widetilde M_{w,k}|^2\big)^{1/2}
 \le S_J:=C(1+E)e^{-cJ}
   +\frac{C\exp[J\log(J+1)+C'J]}{\sqrt{N_{\rm eff}}}. }
 \tag{6}
\]
This is the actual decoder's signed raw-moment statistical error separately from selected-target approximation. Axes/diagonal linear polarization gives the corresponding finite vectors and tensor joint Euclidean/Frobenius errors \(\le C_1 S_J,C_2 S_J\) with fixed multiplicative constants; no covariance cancellation or row independence assumed. All estimators reuse the same one actual science record.

## 4. True normalized selected target covariance and sufficient robust actual iid consistency

Write \(\widetilde b,\widetilde Q\) for actual signed row first/raw-second tensors; actual selected moments \(b_B,Q_B\) from the positive unit true target satisfy
\[
 \|\widetilde b-b_B\|\le R E,\qquad
 \|\widetilde Q-Q_B\|_F\le R^2 E
 \tag{7}
\]
by source-side signed norm (2), no unknown-field stability inference. Use the estimated raw moments from (6), then project vector and symmetric tensor into respective Euclidean/Frobenius balls of radii R and \(R^2\) containing the *actual true normalized target moments*. Their errors relative to truth cannot increase under these projections (even if signed-population moments lie outside the balls or have nonunit mass). Triangle in L2 using (6), (7) gives clipped mean and raw second error allowances \(C_1S_J+R E,\ C_2 S_J+R^2 E\).

Center once using the clipped means. Both actual clipped and true target means have norm <=R, so their outer-mean difference norm <=2R times mean error. Hence
\[
 \boxed{\displaystyle
 {\rm RMSE}\big(\widehat\Sigma_B,\Sigma_B\big)
 \le C_R\left[(1+E)e^{-cJ}
       +\frac{\exp[J\log(J+1)+C'J]}{\sqrt{N_{\rm eff}}}\right]
     +3R^2 E,\quad
 E=L_w\eta,\quad N_{\rm eff}=\frac{n}{Q_w+L_w^2\eta}.
 }\tag{8}
\]
This is an unconditional L2 upper for the stated actual fixed iid experiment. Optional final projection onto a known closed convex bounded PSD/positive-eigenvalue reserve containing truth is nonexpansive in same norm and supports the separate uniform Lipschitz normalized shear calculation where the selected covariance floor applies. No assertion of physical shear for arbitrary underlying morphology without the intrinsic aggregate-isotropy premise. No required actual signed mass normalization in estimator (8): target normalization is independently known and the direct signed raw moments are compared to the true target through (7). The output need not be valid physical covariance until optional PSD projection.

If for a sequence of supplied known channels/selected bands/decoder choices
\[
                 L_{w,n}\eta_n\longrightarrow0,\qquad
 \frac{n}{Q_{w,n}+L_{w,n}^2\eta_n}\longrightarrow\infty,
 \tag{9}
\]
choose \(J=\lfloor\zeta\log N_{\rm eff}/\log\log N_{\rm eff}\rfloor\), fixed \(0<\zeta<1/2\), for sufficiently large \(N_{\rm eff}\). Then \(J\log(J+1)=(\zeta+o(1))\log N_{\rm eff}\), \(C'J=o(\log N_{\rm eff})\). The stochastic term decays at least a fixed negative power of \(N_{\rm eff}\); bias is subpower and \(1+E\) bounded eventually by (9). Hence the same uniform actual covariance RMSE upper
\[
 C_R\exp[-c_\zeta\log N_{\rm eff}/\log\log N_{\rm eff}]+3R^2 L_w\eta
\]
for all sufficiently large reserves, and consistency follows. Uniformity includes arbitrary B geometry and K_n and growing score weights, since only (1)–(3) and *common fixed* optical/pose/spatial constants enter. For smaller reserves, bounded-target output gives a trivial bound, not practical exposure recommendation. Preselect w using the reviewed deterministic range-cap and weighted-norm tradeoff with independent valid calibration upper if desired. Equations (8),(9) do not claim necessity; the decoder's calibration-error upper can be conservative, and full-field inverse procedures could do better. The old exactly calibrated same-ordinary-law lower/consistency criterion does not prove these robustness budgets necessary.

## 5. Optional actual signed mass estimation or true gain correction (not needed in main bound)

If actual incident routing spectrum has separately calibrated \(\widetilde c=\int q\widetilde a_w\), it is the actual signed decoded row mass, not a raw tag count ratio. Equation (2) bounds \(|\widetilde c-1|\le E\). The zero-order signed germ score is also available from the very same established geometry-only interpolation proof: replace its fixed first/second Cauchy derivative evaluation by evaluation of the arithmetic average at zero. Population bias and coefficient norm bounds (4) follow immediately from the same already-reviewed uniform central disk population approximation (evaluation order zero costs no derivative). For positive normalized unit laws this moment is 1, then Jordan linearity in section 3 gives actual signed mass population target \(\widetilde c\) with bias \(C(1+E)e^{-cJ}\). The actual same n coefficient estimator therefore gives \(\hat c_0\) with L2 error bounded by (6). This is not declaring that a noisy zero Fourier ordinate was externally measured or that actual mass comes from normalization of the observed HIT count.

If the goal includes optional actual *decoded row* mass correction, a certified \(E<1\) implies \(\widetilde c\in[1-E,1+E]\) is positive. With exact supplied \(\widetilde c\), dividing the signed measure by \(\widetilde c\) exactly normalizes its signed mass; it need not become positive. The normalized signed row mismatch to **true** target is bounded in signed variation norm by
\[
 \left\|\frac{\widetilde\nu_w}{\widetilde c}-\nu_B\right\|_{\rm TVnorm}
 \le\frac{E+|\widetilde c-1|}{\widetilde c}\le\frac{2E}{1-E}.
 \tag{10}
\]
This normalization can exactly remove a sole common multiplicative row-gain error \(\widetilde\nu_w=\widetilde c\nu_B\), but does not remove arbitrary spectral residual. Actual known group-level re-decode remains distinct. No assertion that mass normalization improves the conservative worst-case bound in (8).

For noisy same-record mass estimate, define \(\check c\) as \(\hat c_0\) clipped into the known interval \([1-E,1+E]\). For E<1 this is fail-closed bounded away from zero with \(\|\check c-\widetilde c\|_{L^2}\le \|\hat c_0-\widetilde c\|_{L^2}=:b_0\); at E=0 set exactly 1. Let \(\hat M_j\) denote actual signed raw tensor estimate of order j (j=1,2) with L2 error allowance \(b_j\) about \(\widetilde M_j\). Algebra and \(\|\widetilde M_j\|\le R^j(1+E)\) give
\[
 \left\|\frac{\hat M_j}{\check c}-\frac{\widetilde M_j}{\widetilde c}\right\|_{L^2}
 \le\frac{b_j}{1-E}
      +\frac{R^j(1+E)b_0}{(1-E)^2}.
\]
This uses no independence between raw score and mass estimate, only pointwise denominator lower bound and L2 triangle. Combine (10), clip vector/tensor relative to the true normalized target and center once to obtain actual noise allowances for this optional normalized decoded estimator plus deterministic debit \(3R^2(2E/(1-E))\). Under E<=1/2 the statistical constants are uniform and (9) still sufficient, but this is not an improved general guarantee. When no independent positive denominator reserve exists, do not divide. Main bound (8) avoids this entire issue. In no case can mass correction by actual science zero mode automatically recover the correct spectral shape or true prewindow band mass if that true mass itself is unknown.

**Dependencies and independent review.** Population positive-row score donor cited in §3 and its dual review; exact categorical decoder variance and deterministic signed-debit proof `optics_known_finite_band_HIT_channel_weighted_norm_vs_minimum_oscillation_robust_decoder_exact_tradeoff_candidate_20261223.md` (dual PASS reported), `optics_known_shrinking_band_spectral_label_calibration_normalized_selected_covariance_debit_and_exact_redecode_candidate_20261223.md` (independently reviewed). New required checks: Jordan extension of the fixed geometry-only linear adjoints to signed rows, actual coefficient covariance under possibly growing scores, actual true target clipping and deterministic calibration addition, optional zeroth-order mass estimator without known signed unit flux and with bounded denominator. No lower or proof of optimal robust tradeoff, no arbitrary unknown calibration, optical simulation, practical dose or hardware.
