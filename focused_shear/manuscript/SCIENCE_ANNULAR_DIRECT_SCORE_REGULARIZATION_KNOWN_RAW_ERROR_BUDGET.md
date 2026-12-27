> Author-only independent static PASS within specified model; no new experiment or hardware.

# A conservative degree rule for actual direct scores with known raw mean uncertainty

Conditional algebraic corollary of the reviewed direct actual-iid score and its separately sealed raw-error robustness bound; the latter may undergo independent readback. No new physical calibration, optimal degree claim, error floor, dose estimate, implementation or experiment.

## 1. Inputs and objective

Keep the same fixed supplied calibrated pupil, same-kernel actual tag, known positive prewindow tagged mass \(m\), true \(n\) iid recorded real poses and categorical HIT/MISS outcomes (tagged bit zero on other outcomes), and fixed compact source and target tensor reserve. Let \(\xi\) be a known **normalized intended row vs desired target** \(L^1(q)\) discrepancy. Independently let \(\delta_{2,n}\) bound the actual tagged raw probability discrepancy \(\|p_T^{\rm act}-p_T^0\|_{L^2(\lambda)}\) on that uniform real pose design, for the same source model. This should be a uniformly valid bound if making a uniform guarantee. Let \(p_{\max,n}\le1\) be a supplied upper bound on the actual conditional tagged probabilities (take 1 if no tighter bound is known; under exact matching model it may be the known \(m\)). No errors of unknown physical hardware are inferred solely by naming these quantities.

For every sufficiently large integer polynomial degree \(J\ge J_0\) let the reviewed explicit score construction have conservative, certified envelopes over its finite moment components
\[
 B_J\le B_0 e^{-bJ},\qquad
 A_J=\max \|a_J\|_{L^2(\lambda)}
       \le A_0\exp[J\log(J+1)+c_a J],
\]
with fixed positive \(A_0,B_0,b\), and take \(c_a\ge0\) by enlarging it if necessary. These are mathematical theorem bounds, not evaluated numerical instrument coefficients. \(B_J\) is correctly modeled deterministic moment bias, and \(A_J\) is the actual pose-score norm before division by \(m\). The sealed robustness statement after bounded moment projections/one centering and final positive tensor reserve is
\[
 {\rm RMSE}_{\Sigma_\tau}(J)\le
 C_R\{B_J+A_J\lambda_n\}+3R^2\xi,\qquad
 \lambda_n=\frac{\delta_{2,n}+\sqrt{p_{\max,n}/n}}{m}.
\]
The conditional Bernoulli variance underlying this is at most
\(\int a_J^2 p_T^{\rm act}d\lambda/(n m^2)\); \(n\) is true incidences, **not** a retained count. The compact covariance-row debit is separately unamplified. Multiply the final bound by the known positive-tensor Lipschitz factor when displaying normalized shear error.

## 2. Exact conservative balancing rule

For \(\lambda_n>0\) define
\[
 L_n=\log\frac{B_0}{A_0\lambda_n},\qquad
 F(J)=J[\log(J+1)+c_a+b].
\]
The continuous expression \(F\) is strictly increasing for \(J\ge1\), and tends to infinity. If there is an integer \(J\ge J_0\) satisfying \(F(J)\le L_n\), choose
\[
 J_n=\max\{J\ge J_0:\ F(J)\le L_n\}.
\]
This is a deterministic rule in the **known envelope parameters and actual count**, not tuning against measured fit residuals or favorable outcomes. If no eligible degree exists, do not claim a certified small-error balance: either use a separately qualified fallback bound or abstain. If solving the monotone inequality exactly is inconvenient, for sufficiently large \(L_n\) the conservative integer
\[
 J_n^{\rm safe}=
 \left\lfloor\frac{L_n}{\log(L_n+1)+c_a+b}\right\rfloor
\]
is eligible once it reaches \(J_0\). Indeed \(J_n^{\rm safe}\le L_n\) for large enough \(L_n\), so \(F(J_n^{\rm safe})\le L_n\).

For any eligible degree,
\[
 A_0\lambda_n\exp[J\log(J+1)+c_aJ]\le B_0 e^{-bJ}.
\]
Thus the balanced robust bound is
\[
 {\rm RMSE}_{\Sigma_\tau}(J_n)\le
 2 C_R B_0 e^{-bJ_n}+3R^2\xi.
\]
This is an upper bound from balancing two certified envelopes; it is not an optimizer of true minimax risk or a necessary raw-error scale.

If \(L_n\to\infty\), the maximal eligible degree satisfies \(J_n\sim L_n/\log L_n\): substituting the trial sizes \((1\pm\epsilon)L_n/\log L_n\) into \(F\) gives \(F/L_n\to1\pm\epsilon\) for every fixed \(\epsilon>0\), and taking integer parts does not affect this limit. The safe degree above has the same asymptotic order. Therefore for vanishing \(\lambda_n\) the nominal balanced contribution decreases at the conservative scale \(\exp[-c\log(1/\lambda_n)/\log\log(1/\lambda_n)]\), with constants from the fixed envelopes. This is a direct score-conditioning consequence, not a new statistical rate match.

## 3. Explicit sufficient uncertainty budget for a degree or target tolerance

For any nominated degree \(J\ge J_0\), the exact sufficient **joint raw model-uncertainty and shot** budget for this balance is
\[
 \boxed{\displaystyle
 \delta_{2,n}+\sqrt{p_{\max,n}/n}
 \le m(B_0/A_0)\exp[-J(\log(J+1)+c_a+b)] .}
\]
Equivalently the permitted certified raw error is the right side minus the displayed shot term; if that difference is negative, this degree is not qualified by the bound. Do not interpret it as a physical impossibility: a smaller degree or different estimator may still succeed. The discrepancy on the left is a raw true-incidence pose-probability norm, not a PSF-width error or detector tolerance. It must be supplied by a valid calibration comparison, not inferred from the desired tolerance.

For a desired covariance-error budget \(t_n\), one simple sufficient allocation is \(3R^2\xi\le t_n/2\), choose \(J\ge J_0\) with \(C_R B_0e^{-bJ}\le t_n/4\), and require
\[
 \delta_{2,n}+\sqrt{p_{\max,n}/n}
 \le \frac{m t_n}{4 C_R A_0}\exp[-J(\log(J+1)+c_a)].
\]
Then the displayed deterministic-plus-shot upper is at most \(t_n\). For a normalized shear tolerance first divide by its fixed positive-tensor Lipschitz factor. Such a tolerance allocation is wholly a **sufficient error certificate** for these chosen weights; it does not assert that real optical errors align with score directions.

## 4. What is logically sufficient for uniform consistency

For a fixed calibrated \(m>0\), an exact matching row (\(\xi=0\)), and known uniformly valid raw-error sequence \(\delta_{2,n}\to0\), the bounded \(p_{\max,n}\le1\) and \(n\to\infty\) imply \(\lambda_n\to0\), hence \(J_n\to\infty\) and the robust bound tends to zero. This is consistency with arbitrary slow approach of those **certified actual raw** errors to zero; the degree automatically rises more slowly when needed. If examining known approximate rows with a separately certified \(\xi_n\to0\), the same conclusion from this inequality requires the same uniform score-envelope/support/calibration/mass guards; no changing efficiency or joint optical model is silently introduced. For a fixed nonzero row debit the bound retains that ordinary target approximation allowance, not a consistency proof for the exact \(\tau\).

For an illustration with fixed \(m,p_{\max}\), suppose \(\delta_{2,n}\le D n^{-\alpha}\) with some fixed \(\alpha>0\). Using that certified upper in the rule gives \(\log(1/\lambda_n)\ge \min(\alpha,1/2)\log n-O(1)\) (if the bound is smaller the guarantee is only stronger). Thus a sufficient balanced upper has subpower exponent with that reduced logarithmic scale, plus the stated row allowance. This is not a claim that real calibration errors obey a power law.

If a fixed model-error bound does not vanish, the balancing rule simply need not permit arbitrarily high degree; that is a limitation of the particular certified upper. Likewise a fixed \(\xi>0\) retains an upper row debit. Neither fact demonstrates an *unavoidable* risk floor, an adversarial physically realizable aligned optical error, or impossibility of improvement using better calibration/direct scores. Unknown or measured-with-error calibration factors, correlated frame states, unknown routing and changed spatial kernel require separate admitted error envelopes.

The role of this rule is to avoid increasing score degree beyond the certified actual raw model uncertainty plus shot budget. All constants, poses, normalization and covariance reserve are those of the reviewed ideal actual-incidence construction. No numerical values of these constants, target photon dose or hardware tolerance were computed.
