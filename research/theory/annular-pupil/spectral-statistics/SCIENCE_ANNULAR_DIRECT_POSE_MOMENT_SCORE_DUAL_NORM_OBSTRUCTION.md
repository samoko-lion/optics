> Static independent PASS, actual iid bounded-pose linear scores only. No optimized score weights, empirical or hardware result.

# Direct bounded-pose moment scores exist, but analytic-prior hard pairs force their norm to grow rapidly

Status: new analytic functional-approximation route and conditioning obstruction under the same actual matching-tag model, pending independent review. This does not propose a numerical score optimization or practical finite dose. It deliberately avoids full-field continuation in the estimator definition; exact central identification is used only in the functional-approximation existence proof.

## 1. Actual score experiment and desired linear moment

Keep the fixed known normalized hard annulus, uniform \(s\in[L,U]\), unit throughput at declared true incidence, calibrated equal-kernel source HIT tag \(h(s)=s^3/(2U^3)\) and normalized cubic target \(\tau=A s^3\). Let \(K\) be the common fixed compact spatial support and \(D\) the fixed bounded open square of actual registered poses, with \(\lambda\) its uniform probability law. One incident at pose \(p\) gives a single exhaustive outcome \(Z\in\{T,O,M\}\) (tagged HIT/other HIT/true MISS), with the original actual probabilities \(p_T,p_O,p_M\). All \(n\) iid poses and fresh photon outcomes are paid; exact known optical state and label operator are supplied. There is no spectral sample, free point reference, or observed Fourier datum.

For real source position \(u\in K\), let
\[
 J_s(p,u)=\int_{p+Q}P_{\rho,1/s}(y-u)\,dy,\qquad
 A_p(s,u)=h(s)J_s(p,u).
\]
These are continuous in the compact variables \((s,u)\), uniformly for \(p\) in a bounded closure, by normalized compact-frequency pupil scaling and the fixed square. The observed tagged raw mean is
\[
 p_T(p)=\int q(s)\int A_p(s,u)d\mu_s(u)ds .
\]
Focus on one linear selected moment target, for example the raw diagonal spin
\[
 L(\mu)=\int q(s)\tau(s)\int (u_1^2-u_2^2)d\mu_s(u)ds,\qquad
 g(s,u)=\tau(s)(u_1^2-u_2^2).
\]
An analogous construction works for each first or second raw moment. Centering a multicomponent tensor remains a separate deterministic step; the lower below already applies to this single linear row, and the exhibited hard pairs have fixed zero centroids.

A direct tagged score \(a(p)\) would estimate \(L\) using \(n^{-1}\sum_i a(p_i)\mathbf1_{\{Z_i=T\}}\). More generally let real \(a_T,a_O,a_M\in L^2(\lambda)\) be arbitrary per-outcome scores and use their sample mean, with any deterministic offset if desired. This is a fixed actual true-pose linear-score class, not nonlinear admitted-field fitting.

## 2. Existence of uniformly approximating direct linear scores without reconstructing an image

Let \(\mathcal A\) be the closed real linear span of \(\{A_p:p\in D\}\) in the space \(C([L,U]\times K)\) with the supremum norm. Claim \(g\in\mathcal A\).

If not, Hahn–Banach and the Riesz representation theorem give a finite signed real measure \(\sigma\) on \([L,U]\times K\) annihilating every \(A_p\) but with \(\int g\,d\sigma\ne0\). This separating measure need not itself be an admitted source, nor have the fixed marginal \(q\); importantly, the following optical identity is valid on the larger finite signed-measure space.

The signed tagged spatial field \(\int A_p\,d\sigma\) is bandlimited in the real pose \(p\), by the normalized annulus's fixed maximum optical cutoff and the square aperture. It has an analytic extension and vanishes on the open \(D\), hence globally. Its Fourier transform is
\[
 W(k)\int h(s)H_\rho(s|k|)e^{-ik\cdot u}\,d\sigma(s,u).
\]
The fixed square factor is nonzero near DC, so the corresponding signed pre-square field vanishes there. Taking the same positive and negative analytic central germs as in the exact matching-tag theorem, their arithmetic sum removes all clear branch terms beyond the common constant:
\[
 \frac{\widetilde F_\sigma^+(t)+\widetilde F_\sigma^-(t)}{2(1-\rho^2)}
   =\int h(s)e^{-it v\cdot u}\,d\sigma(s,u)=0 .
\]
The compact support and finite signed total variation justify the holomorphic integrals just as for probability sources. No unit conditional mass is required for this linear null argument. The source Fourier factor is the same on both signed branches. Differentiate twice in the two axial directions. Since \(\tau\) is a fixed known multiple of \(h\), one obtains \(\int g\,d\sigma=0\), a contradiction. Thus the claimed closed-span property holds for any known fixed calibrated \(\rho\), including the formerly nonidentified untagged contact/overlap regimes.

Consequently for every tolerance \(\epsilon>0\) there are a finite set of actual interior poses \(p_j\in D\) and real coefficients \(c_j\) such that
\[
 \sup_{s,u}\left|g(s,u)-\sum_j c_j A_{p_j}(s,u)\right|\le\epsilon/2 .
\]
This is a mathematical approximation existence statement, not a computed set of weights. Convert to a score under the actual **uniform iid** design rather than assuming repeated measurements at exact point poses. For each \(p_j\) take a small real ball \(B_j\subset D\) with positive \(\lambda(B_j)\). By uniform continuity of \(A_p\) on the compact source domain, choose these finitely many balls small enough that replacing \(A_{p_j}\) by its normalized \(\lambda\)-average on \(B_j\) incurs combined error at most \(\epsilon/2\), weighted by the fixed \(|c_j|\). Then
\[
 a_\epsilon(p)=\sum_j c_j\,\mathbf1_{B_j}(p)/\lambda(B_j)
\]
is a bounded \(L^2(\lambda)\) score on the actual pose domain, whose tagged sample average has worst deterministic bias at most \(\epsilon\) over all admitted sources and RMSE at most
\[
 \epsilon+\|a_\epsilon\|_{L^2(\lambda)}/\sqrt n .
\]
The variance bound follows from the true binary tag score on every incident, including zeros on other HIT and MISS. No new image or frequency observations are acquired. One could formulate an explicit direct-moment design gate as minimizing the score norm subject to a certified supremum residual in the kernel approximation above. This would avoid field fitting/continuation in the estimator, but existence alone gives no feasible magnitude or rate for the norm.

## 3. Quantitative dual linear-score obstruction in the fixed analytic-TV prior

Impose the particular fixed spectral analytic-TV envelope proved in the separate analytic-prior lower: holomorphic complex spatial measure map on \(\Omega_r=\{z:\operatorname{dist}(z,[L,U])<r\}\) for fixed \(0<r<L/2\), with fixed TV majorant \(M_{\rm an}>1\), constant radial baseline with strict slack, fixed compact spatial support and positive selected tensor reserve. This is a stronger explicit model, not every all-order prior. Keep any fixed known \(\rho\) and the same actual matching tag (the previously guarded compact ratio interval also works with common floors).

Write \(a_0=L/U\), \(\gamma=\log[(1+\sqrt{a_0})/(1-\sqrt{a_0})]\), \(\delta_r=2r/[(1-a_0)(L-r)]\), and \(E_r=1+\delta_r+\sqrt{(1+\delta_r)^2-1}\). The previously constructed analytic-prior hard pairs use a polynomial Legendre spectral annihilator with a fixed amplitude and scale \(E_r^{-m}\) to satisfy this one fixed TV envelope. Its real positive source lift has:

* zero changes in conditional flux and centroids;
* absolute selected raw spin difference at least
  \[
    \Delta L_m\ \ge c_0(m+1)^{-2}\exp[-(\gamma+\log E_r)m],
  \]
  by the known nonzero spatial spin moment and the explicit polynomial mass pairing;
* actual categorical probability discrepancies, uniformly on all \(p\in D\), at most
  \[
    \delta_m\ = C_0 E_r^{-m}(C_1/m)^m
  \]
  for large \(m\), from annihilating the actual square response's cutoff powers and the factorial Taylor tail of the compact pupil/pose/spatial integral. The same factor \(E_r^{-m}\) scales the physical signed contrast, not just its target moment.

These are quantities in the actual tag/other/MISS experiment; no spectral sample approximation is substituted.

For a score triple \(a=(a_T,a_O,a_M)\), define its **contrast norm**
\[
 N(a)=\left(\int_D [(a_T-a_M)^2+(a_O-a_M)^2]\,d\lambda\right)^{1/2}
\]
and worst deterministic bias \(b(a)=\sup_{\mu\in\mathcal C_{\rm an}}|\mathbb E_\mu[a_Z(p)]-L(\mu)|\). An additive deterministic constant in the estimator may be included; it cancels in the next difference. Because the actual three categories sum to one, the difference of its expectations under the \(m\)-th hard pair obeys
\[
 |\Delta \mathbb E a_Z|
 =\left|\int_D [(a_T-a_M)\Delta p_T+(a_O-a_M)\Delta p_O]d\lambda\right|
 \le \sqrt2\,N(a)\delta_m.
\]
If \(b(a)\le\epsilon\) and \(\epsilon\le\Delta L_m/4\), then the left side is at least \(\Delta L_m-2\epsilon\ge\Delta L_m/2\). Hence
\[
 N(a)\ge
 c_2(m+1)^{-2}e^{-\gamma m}(m/C_1)^m .
\]
The common analytic-envelope scaling cancels in this score norm inequality but still controls the target gap and therefore the allowable choice of \(m\).

Let
\(\mathcal N(\epsilon)=\inf\{N(a):b(a)\le\epsilon\}\).
It is finite for each \(\epsilon>0\) by §2 (tag-only scores suffice). Let \(\beta=\gamma+\log E_r>0\). For any fixed \(0<\theta<1\) and small \(\epsilon\), choose \(m=\lfloor(1-\theta)\log(1/\epsilon)/\beta\rfloor\), which eventually has \(\Delta L_m\ge4\epsilon\) by the explicit pairing bound. Taking logarithms in the preceding inequality and then \(\theta\downarrow0\) yields the genuine **linear-functional conditioning obstruction**
\[
 \liminf_{\epsilon\downarrow0}
 \frac{\log\mathcal N(\epsilon)}
 {\log(1/\epsilon)\log\log(1/\epsilon)}
 \ \ge\ \frac1{\gamma+\log E_r}.
\]
This is not an impossibility of all direct moment scores; it says their required contrast norm grows superpolynomially in inverse bias in this particular fixed analytic spectral class.

Furthermore for the fixed baseline world the actual conditional probabilities of all three marks on the compact pose closure have a uniform positive floor \(\zeta>0\), as established in the actual tagged lower. The conditional variance formula for a categorical score gives at every pose
\[
 \operatorname{Var}_{0}(a_Z\mid p)
  =\sum_{i<j}p_i(p)p_j(p)(a_i(p)-a_j(p))^2
  \ge\zeta^2[(a_T-a_M)^2+(a_O-a_M)^2].
\]
By total variance, an iid sample-mean score has variance at least \(\zeta^2N(a)^2/n\) at the baseline. Thus if a direct linear score has uniform RMSE at most \(\epsilon\), it must have \(b(a)\le\epsilon\) and \(\zeta N(a)/\sqrt n\le\epsilon\). These facts necessitate
\[
 \liminf_{\epsilon\downarrow0}
 \frac{\log n_{\rm any\,such\,score}(\epsilon)}
      {\log(1/\epsilon)\log\log(1/\epsilon)}
 \ \ge\frac{2}{\gamma+\log E_r}
\]
along any successful score sequence, in the sense of the preceding inequalities. This is specifically an actual true-count bias–variance barrier for direct empirical linear moment estimators, even if their weights are computed optimally.

## 4. What this route decides and what remains open

A direct moment-score design is mathematically legitimate on the actual bounded-pose record, without reconstructing an image or treating continued frequency values as data. The uniform kernel residual provides a falsifiable sufficient certificate and the contrast-norm condition identifies the resource cost that any such score must confront in the fixed analytic-envelope class. The lower does not rely on a choice of all-field continuation algorithm, so replacing that algorithm alone cannot yield linear scores with both algebraically small bias and polynomial shot-norm growth. The existing nonlinear feasible-field fit still supplies the proven subpower upper; no explicit upper bound matching the optimal direct-score norm or its leading constant is derived here.

These results do not claim a lower for every nonlinear estimator beyond the already established actual pair bound, for arbitrary all-order spectral priors, for separate spectral observations, for unbounded pose domains, for future calibrated alternative tags or hardware. A fixed analytic envelope that excluded the explicit positive baseline-slack perturbations would require a different analysis. The argument is a mathematical direct-functional design criterion and obstruction, not a numerical implementation, actual measurement or new rate match.

Dependencies: audited exact matching cubic HIT tag and central signed identity; the analytic-TV hard pair and bandwidth constants (as independently reviewed or separately pending); actual calibrated category probability floor. No optical or count simulation run.
