> Independent static PASS. Known actual row mismatch and actual pose-law residual are distinct; no measured calibration or hardware tolerance.

> Audit guard: the 3R²ξ covariance debit also holds in Frobenius norm by rank-one bounds; use Frobenius for nonexpansive SPD projection, not operator-norm nonexpansiveness.

# Actual direct matching-tag score: row-target mismatch versus raw-pose model error

Conditional robustness calculation using the independently reviewed explicit Legendre/adjoint score and the existing compact-row covariance debit. No hardware tolerance, model-error measurement, changing-calibration rate or numerical run is claimed.

## 1. Fixed known row and actual raw-law discrepancy

Keep the known normalized hard-annulus pupil, a fixed compact ratio range bounded away from degenerate pupils, known spectral bracket and admitted density \(q\), unit throughput at the declared true incidence, fixed spatial registration, physical square, and actual fixed iid uniform real pose design \(\lambda\) on the fitting square. All \(n\) true incident records retained; one actual categorical mark tagged HIT / other HIT / true MISS per photon. Conditional photons are fresh and independent in this iid model. Let \(h(s)\) be a fixed **known calibrated actual intended** color-only routing row, with \(0\le h\le1\) and known prewindow mass
\[
 m=\int q(s)h(s)ds>0,\qquad w(s)=h(s)/m.
\]
Let \(\tau(s)\) be the desired normalized selected target (e.g. cubic \(\tau\) as before), and \(\xi=\int q|w-\tau|\). Source conditional laws are compact in a common radius-\(R\) disk; the \(\tau\)-target covariance retains the fixed positive reserve.

For the actual same source, denote its **modeled** raw tagged mean by
\[
 p_T^0(p)=\int q(s)h(s)J_s(p)ds,\qquad 0\le p_T^0(p)\le m,
\]
using the intended calibrated common spatial kernel and registration. Let the actual physical recorded tagged-event probability at that pose instead be \(p_T^{\rm act}(p)\). Suppose a separately justified bound is available on the model discrepancy, in actual per-true-incidence raw pose norms,
\[
 r(p)=p_T^{\rm act}(p)-p_T^0(p),\qquad
 \|r\|_{L^2(\lambda)}\le\delta_2 .
\]
Optionally suppose \(\|r\|_\infty\le\delta_\infty\). These are absolute probability mean errors on the actual pose design, not optical PSF TV, a Fourier-adjoint norm, a captured-normalized curve or a relative per-wavelength efficiency error. They must be established for the same actual source/state comparison (or uniformly over the intended admissible class); the score theorem does not supply such data. A bound on the actual three-category per-pose total variation \(d_{\rm TV}=(1/2)\sum |\Delta p_c|\) would dominate the absolute tagged mean error pointwise, but a physical operator error need not already provide it. If the row is known exactly and has the common intended kernel, \(r=0\) even when \(w\ne\tau\).

## 2. Existing direct score and an unamplified known-row debit

Let \(a_J(p)\) be any one of the fixed real direct Legendre/adjoint weights of the reviewed construction for a selected raw moment of order one or two; the actual score is \(Z a_J(p)/m\), where \(Z\) is one only for Tagged HIT, zero otherwise. In the correctly modeled normalized tagged field, the same fixed geometry-dependent weights estimate the \(w\)-weighted moment \(M_w\), with uniform deterministic bias
\[
 |b_J|=\left|\frac1m\int a_J p_T^0 d\lambda-M_w\right|\le B_J,\qquad
 B_J\le C e^{-cJ}.
\]
This follows from the same reviewed guarded real-pose polynomial approximation and signed central average irrespective of the detailed fixed spectral row: the normalized source measure weight is now \(w=h/m\), and the known positive tagged mass is the normalization. No need to refit color morphology or invoke the hidden collar. Denote \(A_J=\|a_J\|_{L^2(\lambda)}\); for a finite group of moment components use their maximum norm and bias bound. The explicit direct-score proof provides the conservative \(A_J\le C\exp[J\log(J+1)+C'J]\), and the actual chosen known weights may have smaller norms.

The difference of the desired *normalized prewindow* target from this exactly modeled normalized row is a separate spectral-weight question. For a single world,
\[
 \|m_w-m_\tau\|\le R\xi,\quad
 \|R_w-R_\tau\|_{\rm op}\le R^2\xi,\quad
 \|\Sigma_w-\Sigma_\tau\|_{\rm op}\le3R^2\xi.
\]
The last inequality uses bounded mean norms and one centering step. No score-norm amplification occurs in this deterministic **known row versus desired target** comparison. If \(h\) is known and differs from the exact nominal \(h_0=m_0\tau\), a convenient certificate is
\(\xi=\|h/m-h_0/m_0\|_{L^1(q)}\le2\|h-h_0\|_{L^1(q)}/m\),
using known masses. This is not a permission to fit a model with an unknown routing row.

## 3. Actual score bias and shot conditioning under raw model error

For the actual sample mean \(\widehat M_J=(nm)^{-1}\sum_{i=1}^n Z_i a_J(p_i)\), the bias to \(M_w\) is exactly
\[
 \mathbb E_{\rm act}\widehat M_J-M_w
 = b_J+\frac1m\int a_J(p)r(p)d\lambda(p).
\]
Therefore absolute bias \(\le B_J+A_J\delta_2/m\). Here \(A_J/m\) is the actual linear score norm conditioning for raw model errors, not a physical tolerance. The result holds for coherent signed errors as well as arbitrary spatial error shape subject to the given norm.

The sampling variance satisfies the direct actual Bernoulli bound
\[
 \operatorname{Var}_{\rm act}(\widehat M_J)
 \le\frac{1}{n m^2}\int a_J^2(p)p_T^{\rm act}(p)d\lambda(p).
\]
If \(p_T^{\rm act}\le p_{\max}\) with \(p_{\max}=\min(1,m+\delta_\infty)\) when the latter error bound is available (or simply \(p_{\max}=1\)), this gives \({\rm SD}\le A_J\sqrt{p_{\max}}/(m\sqrt n)\). For an \(L^2\)-only mean-error certificate one may instead use
\[
 \int a_J^2 p_T^{\rm act}d\lambda
 \le m A_J^2+\|a_J\|_{L^4(\lambda)}^2\delta_2
\]
by Cauchy–Schwarz; the fixed polynomial score is bounded on the compact pose square. These variance inequalities charge all \(n\) actual incidents and do not identify a random captured/tag count with a known independent photon quota. In the exact intended row model \(r=0\), they reduce to the previously reviewed shot bound \(A_J/\sqrt{n m}\). The increased variance under raw mismatch must not silently retain that ideal simplification.

Use the finite score family for the selected mean components and raw second tensor (axes and diagonal). Bound their joint \(L^2\) errors by summing scalar errors with fixed dimension factors; no independence of scores evaluated on the same photons is assumed. Apply the same nonexpansive preliminary bounded moment projections and single covariance centering as in the reviewed direct estimator. Relative to the true \(w\)-moments this has error at most
\[
 C_R\left[B_J+\frac{A_J}{m}
                 \left(\delta_2+\sqrt{p_{\max}/n}\right)\right]
\]
in covariance RMSE, where \(C_R\) absorbs the fixed component and matrix-norm factors. No positive definiteness reserve on \(\Sigma_w\) is needed: this bound can be used before the final positive-tensor projection. By the deterministic row debit above and nonexpansiveness of projection onto the known positive compact tensor set containing the **desired** \(\Sigma_\tau\), the target-covariance RMSE has the valid upper
\[
 \boxed{\displaystyle
 {\rm RMSE}_{\Sigma_\tau}\le
 C_R\left[B_J+\frac{A_J}{m}
                 \left(\delta_2+\sqrt{p_{\max}/n}\right)\right]+3R^2\xi .}
\]
A fixed Lipschitz factor on the target positive tensor reserve converts this to normalized selected shear RMSE under its physical selected-isotropy interpretation. The row term and model-error term have different mechanisms: \(3R^2\xi\) is a target functional difference for the same exactly modeled sources; \(A_J\delta_2/m\) is the score's amplification of a raw observation mean perturbation. These are sufficient bounds, neither an inevitable physical error nor a measured decoder risk.

## 4. Calibration structure and a useful bias/conditioning choice

Even with the same spatial kernel, a known changed row should be normalized by its own known \(m\). If one instead divides the score by a deterministic supplied \(\widehat m>0\), its actual expectation error relative to \(M_w\) is
\[
 \frac{m}{\widehat m}b_J+
 \frac{m-\widehat m}{\widehat m}M_w+
 \frac{\langle a_J,r\rangle}{\widehat m}.
\]
Consequently a **pure scalar row-mass normalization error** can use the bounded true moment in the middle term, not unnecessarily pay the worst raw-pose error norm. This identity needs the actual row decomposition and a supplied deterministic calibration factor; random jointly estimated calibration would require its own error/coverage and covariance accounting. Likewise a genuinely known scalar gain on the entire raw field multiplies the modeled moment expectation and need not saturate the generic perturbation norm bound. Arbitrary unmodeled spatial changes or unknown row/kernel coupling do not share this benefit.

A conservative actual-design gate is to choose \(J\) using the certified \(\xi,\delta_2,p_{\max},m,n\) to minimize the displayed bound. If these raw model-error bounds are fixed, taking \(J\to\infty\) just because \(n\) grows is not certified: \(A_J\) can grow superpolynomially in inverse nominal bias. In terms of
\[
 \lambda_{\rm err}=(\delta_2+\sqrt{p_{\max}/n})/m ,
\]
the inherited explicit weight envelope yields a sufficient error estimate
\[
 C_R\inf_J\{B_J+A_J\lambda_{\rm err}\}+3R^2\xi .
\]
If \(\lambda_{\rm err}\downarrow0\) one may take \(J=\lfloor\zeta\log(1/\lambda_{\rm err})/\log\log(1/\lambda_{\rm err})\rfloor\) with fixed \(0<\zeta<1\) and use the previous exponential-bias/superexponential-weight envelope to get a conservative subpower term in the combined error. This is a bias-conditioning **certificate**, not an optimized physical noise threshold. For a given desired tolerance its sufficient raw discrepancy reserve involves the actually chosen \(A_J\); the dual norm inequality is sharp over an abstract unconstrained \(L^2\) perturbation ball, but actual admissible PSF or label errors need not be able to align with the score. Nothing establishes an inevitable systematic floor or a hardware tolerance.

Dependencies: independently reviewed direct actual iid Legendre/adjoint moment score, actual known matching tag law and approximate row covariance debit; no statistical model beyond the expressly stated iid actual-pose categorical mismatch is introduced. Unknown drifting source/point states or correlated frames, actual optical calibration, phase/registration mismatch and finite measured mass errors require their own admitted error law. No data, code execution, numerical score evaluation or main-manuscript change.
