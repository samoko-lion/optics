# A continuum spectral-tag finite-dose upper from one categorical incident record

**Reviewed scope:** One actual calibrated categorical record per incident, no extra photons, explicit effective count min(n,n_eff), n_eff=nη²/[h0(1−h0)+|η|] for h=h0+η htilde; interior noisy vs rare thinning, fixed tag subpower upper only, actual common optics and known tag span.

**Proposed analytic supplement, subsequently independently reviewed and the exact-tag model audit.** A calibrated spectral split whose centroid rows span the known phase offset gives a sufficient bounded-pose iid shear RMSE \(C\exp[-c\log n/\log\log n]\) at fixed admitted optical and tag parameters. This improves the elementary inverse-log route by using protected *positive*-frequency windows and the analytic Airy germ. It does not claim an algebraic/optimal rate, a finite detector dose, or that any real splitter meets the assumed conditional law.

## One paid observation, reachable calibration

Fix a known unit-gain incident spectrum \(\nu\) on \([\kappa_-,\kappa_+]\subset(0,\infty)\), known phase map \(d(\kappa)\), one actual centered square \(Q\) and a fixed bounded nonempty open two-dimensional pose patch. Arbitrary conditional pre-phase positions \(X\) have common compact absolute support. Set \(Y=X+d(\kappa)\), with bounded absolute location, and \(s=1/\kappa\). The pre-phase aggregate central tensor \(T\) lies in a uniformly positive compact bracket with \(T=\tau S^2\), \(\det S=1\) and \(\tau>0\) bounded below. Band optics are normalized circular clear Airy with their respective cutoffs. Iid poses follow the same known uniform design; a fixed interior fitting square has known pose probability \(\alpha>0\).

Each true incident is counted once. Conditional on \(\kappa\), its spectral assignment is independent of source position and the hit outcome and uses a specified calibrated multinomial split: probabilities \(h_i(\kappa)\ge0\), \(\sum_i h_i\le1\), plus a residual class, all with the **same** actual registered square/PSF kernel. The categorical mark is a tagged HIT, a residual HIT, or pooled true MISS. The pooled hit variable and any tagged hit indicator are functions of the same mark. With \(q=1\) or \(h_i\), write \(J_q(x)=E[q K_\kappa(x-Y)]\) and \(v_q=E_\nu q\). In particular \(0\le J_q\le v_q\), every fit is normalized by the true incident denominator and known pose mass, and \(v_q=0\) rows are omitted. Rescaling by the *known incident* probability \(v_q\) in a proof is not conditioning on actual tagged hits.

Assume a known coefficient representation
\[
 d(\kappa)=a+b\,s+\sum_i(c_i+e_i s)h_i(\kappa)\quad(\nu\text{-a.e.}).
\]
If fixed-direction residual \(\psi\) is nonconstant, the one-row choice \(h=(\psi-\operatorname{ess\,inf}\psi)/\operatorname{ess\,osc}\psi\) is one instance, not a claim that all two-coordinate phase maps admit one row. All coefficient bounds below concern the known actual calibration span, not a flux/phase estimator from the science marks.

## Deterministic comparison: flat-top then signed Airy continuation

For a known row \(q\), compare two admitted normalized raw means with patch discrepancy \(\delta_q\). For a positive nonzero row normalize both fields by \(v_q\); their band support and real Fourier \(L^\infty\) envelope are then the same as for a unit incident row. The argument also applies to a known signed row with \(\|q\|_\infty\le1\) without rescaling, using its total variation envelope. Shape and gain calibration are identical within each fixed model comparison.

Write \(W=\widehat{\mathbf1_Q}/|Q|\). Choose a fixed small \(r>0\) with \(8r<\kappa_-/2\) and with \(W\) bounded away from zero on the ray segments \(k=t e,\ r\le t\le2r\), where \(e\) is either coordinate direction or their unit diagonal. The compact union of these segments is a fixed positive distance from zero, the smallest cutoff and aperture zeros. In a common complex neighborhood of each point, use the holomorphic branch \(\sqrt{z\cdot z}\) positive there. Every \(\kappa\) in the continuum then has the same analytic neighborhood and bound for its active Airy function. The compact conditional locations give uniform exponential bounds for their transforms there; bounded spectral weights permit integration in \(\nu\) while preserving holomorphy and uniform bounds. No regularity of the conditional morphology or \(h_i\) as a function of \(\kappa\) is needed. The raw Fourier difference is globally bounded on the real plane and compactly supported in \(|k|\le\kappa_+\).

Thus the independently audited moving flat-top lemma applies directly to these segments with local analytic radius and global real bound: the same bandlimited real-ray spatial continuation reaches radius \(L\asymp D/\log D\) for \(D=\log(v_q/\delta_q)\); a fixed-amplitude spatial flat-top of radius \(L\) and order proportional to \(L\) cancels the corresponding frequency Taylor moments and leaves \(O(e^{-cL})\) error on those segments. Integrating the admissible spatial difference against this window costs only \(O(L^2)\) times the continued sup error and is absorbed. This is a statement about a comparison of admitted mean fields, not analytic continuation of a noisy polynomial. Divide by \(W\) only on the protected real segments. For the signed unit-envelope row use \(D=\log(1/\delta_q)\) instead. In either case the comparison of normalized pre-square spectra on \(t\in[r,2r]\) costs \(E\le C e^{-cD/\log D}\).

Now **only the positive-frequency Airy germ** is continued to zero. For each fixed real direction \(e\), the one-variable function
\[
 F_{q,e}^+(z)=E\!\left[q\,H_\kappa^{\rm an}(z)e^{-iz e^\top Y}\right]
\]
uses the holomorphic Airy overlap with \(H^{\rm an}_\kappa(0)=1\) and \(H^{\rm an}_\kappa(z)=1-(4/\pi)s z+O(z^3)\) on a common disk \(|z|\le8r\). For positive real \(z\) it agrees with the de-apertured measured branch. Its continuation at negative \(z\) is generally **not** the physical Fourier spectrum there. The continuum expectation is holomorphic uniformly by the fixed positive cutoff reserve and compact locations. Interpolate a difference of these admitted normalized germs at \(j+1\) equispaced points in \([r,2r]\). On \(|z|\le r\), the Lagrange coefficient sum is at most \((6e)^j\), from node spacing \(r/j\), numerator lengths \(\le3r\), and factorial denominators. On the contour \(|\zeta|=8r\) the analytic interpolation remainder is at most \(C(3r/6r)^{j+1}\). Taking \(j=\lfloor \log(1/E)/(2\log(6e))\rfloor\) gives a fixed positive power \(O(E^\beta)\) on the target disk for all small \(E\). Cauchy's fixed-radius jet estimate bounds the first two derivatives at zero by the same order. Analytic derivatives cost only a fixed factor now, not a noisy finite-difference inverse power of shrinking \(r\).

Write \(m_q=E[qY]\), \(k_q=E[qsY]\), and \(N_q=E[qYY^\top]\), all in absolute registered coordinates. The raw analytic expansion is
\[
 F_{q,e}^+(z)=E q-(4/\pi)E(qs)z-i(e^\top m_q)z
    +\left[-\tfrac12 e^\top N_qe+i(4/\pi)e^\top k_q\right]z^2+O(z^3).
\]
The required latent-coordinate jets are therefore \(m_q,k_q\) on the axes and \(N_1\) on axes plus diagonal. The known marginal supplies the scalar terms. These are not first/second spatial moments of the blurred Airy image. Uniform row comparison errors are bounded by
\[
 E_q=C v_q\Psi(\delta_q/v_q),\qquad
 \Psi(x)=\exp[-c\log(1/x)/\log\log(1/x)]
\]
for small \(x>0\), taking \(0\) at zero and a bounded capped envelope for inadmissibly large errors. The analogous signed row uses \(v_q=1\). Constants can be chosen uniformly over normalized rows of this fixed spectral/compact class, and the finite direction set.

For the tensor, \(E[Yd^\top]=m_1a^\top+k_1 b^\top+\sum_i(m_{h_i}c_i^\top+k_{h_i}e_i^\top)\). Subtract its symmetric contribution from \(N_1\), add the exactly known \(E[dd^\top]\), and centralize by \(E Y-E d\). Uniform bounded centers and the positive tensor bracket give
\[
 \|\Delta g\|\le C\left[(1+\|a\|+\|b\|)E_1+
                   \sum_i(\|c_i\|+\|e_i\|) E_{h_i}\right].
\]
The tensor-to-shear transformation is the usual positive determinant-normalized square root followed by the shear coordinate map. For an explicit generic conditioning bound let \(v(\kappa)=(1,s,h_i,sh_i)_i\) (include \(1,s\) only once) and \(G=E_\nu vv^\top\). The least Euclidean coefficient vector for each exactly reachable \(d\) coordinate has norm at most \(\|d_j\|_{L^2(\nu)}/\sqrt{\lambda_{\min}^+(G)}\), by the nonzero singular values of the finite row map. Actual chosen coefficients or contrast coordinates may be much sharper; nearly redundant rows do not admit a uniform calibration-inverse constant.

## Simultaneous categorical mean fit, dose, and attenuation

In one real trial let \(H\) be pooled hit and \(H_i\) the tagged-hit indicator. Conditional on pose, \(E H_i=J_{h_i}\), \(\mathrm{Cov}(H_i,H_j)=\mathbf1_{i=j}J_{h_i}-J_{h_i}J_{h_j}\), and \(\mathrm{Cov}(H,H_i)=J_{h_i}(1-J_1)\). In particular tag estimates cannot be treated as independent arms. A simultaneous Bernstein event needs no such independence across rows. For example apply the audited product Legendre projection estimator on the fixed pose-fitting square to each of these bounded indicators, with \(m\)th order and kernel diagonal \(\le(m+1)^4\). For a row \(q\), conditional second moment is at most \(v_q\), so a uniform row radius with grid log factor \(x\) is bounded by
\[
 R_q\le C\left[(m+1)^2\sqrt{\frac{v_q x}{n\alpha}}
           +(m+1)^4\frac{x}{n\alpha}
           +v_q[1+(m+1)^2]\frac{C_0^{m+1}}{(m+1)!}\right].
\]
The grid used for Markov interpolation of the fitted polynomial is mathematical only; no additional poses or photon trials. Union over the finite row grid and use a measurable joint admitted near-fit (countable dense family of allowed row tuples with associated shear, tolerance in the max normalized \(R_q\) norm). On the same good event the true and fitted rows differ by at most \(3R_q\) each, simultaneously. The estimator returns an admitted shear in the bounded compact prior; failure \(\le n^{-2}\) costs at most \(D_g/n\) in RMSE. Plugging \(\delta_q=3R_q\) into the tensor inequality gives an explicit conditional-resource upper with \(\Psi(R_q/v_q)\), coefficient norms and paid-count failures. For fixed nonzero masses and calibration, \(m\asymp\log n/\log\log n\) and the usual polynomially small failure make every \(R_q/v_q=n^{-1/2+o(1)}\), so the unconditional result is \(C\exp[-c\log n/\log\log n]\). If a rare row is the limiting source use the corresponding known \(n v_q\) scale and a row-specific order/failure budget, or stay with the displayed radius and cap the result. The same \(n\) photons still supply every row.

**Nearly uninformative binary tag.** Write \(h=h_0+\eta\tilde h\) with known \(h_0\in[0,1]\), \(0<|\eta|\), \(\|\tilde h\|_\infty\le1\), and a valid probability throughout the calibrated spectrum. If the target is reachable via \(\tilde h,s\tilde h\), form the actual single-trial mark \(U=H_1-h_0H\). Its mean is \(\eta J_{\tilde h}\), it is bounded by one, and
\[
 E[U^2\mid x]
 =h_0(1-h_0)J_1(x)+(1-2h_0)\eta J_{\tilde h}(x)
 \le \sigma_\eta^2:=h_0(1-h_0)+|\eta|.
\]
Fit \(J_{\tilde h}\) by dividing the known probability contrast by \(\eta\). Its noise radius has the same kernel calculation with variance factor \(\sigma_\eta^2/\eta^2\), range factor \(1/|\eta|\), and the unit signed-field Taylor bias. Thus the natural count parameter for the sufficient bound is \(n_{\rm eff}=n\eta^2/\sigma_\eta^2\), with \(n|\eta|\ge n_{\rm eff}\) to control the bounded-increment term. When \(n_{\rm eff}\) diverges, selecting the contrast polynomial order and a polynomial failure budget using that known scale gives the same subpower envelope with \(n_{\rm eff}\) as the slower count (alongside the aggregate \(n\)). Interior noisy mixing costs order \(\eta^{-2}\) in count, whereas true rare thinning at \(h_0=0\) or \(1\) costs order \(|\eta|^{-1}\), under this precise Markov model. If the scale does not grow, this upper need not shrink. These are not extrapolated empirically measured attenuation laws. At \(\eta=0\) there is no new spectral information.

For a strictly admitted held pair with identical ordinary fields, a complementary elementary check gives the same *scales for initial distinguishability* only: at interior \(h_0\) and small \(|\eta|\), conditional on a hit both tag rates remain bounded away from zero and one, and their difference is \(O(|\eta|)\); adding the common hit probability gives per-trial KL \(O(\eta^2)\). At genuinely rare thinning the full per-trial three-category TV is \(O(|\eta|)\); tensorization or causal coupling gives total TV at most \(C n|\eta|\). The interior KL chain analog is \(C n\eta^2\). This held-pair comparison is conditional on actually admitting a common ordinary-field alias and does not establish a minimax rate or a finite practical threshold.

No point-reference, branch replication, capture renormalization, unknown tag throughput, measured detector, data, experiment or compute is used. A genuine calibration of the split's probabilities, shared spatial law, true incident normalization, and the known spectrum/phase remains prerequisite.
