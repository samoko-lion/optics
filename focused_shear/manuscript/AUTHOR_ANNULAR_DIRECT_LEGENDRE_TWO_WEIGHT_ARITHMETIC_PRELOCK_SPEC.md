> Inert arithmetic specification only; static specification PASS, no executable, no launch, no actual finite-frequency weights or optical operation.

# Inert prelock: two low-degree exact algebra checks of the direct Legendre/adjoint score

Status: **proposed author arithmetic artifact only, no execution and no launch authorization**. The full direct actual-iid score proof was separately statically reviewed. This checks its normalization and composition algebra at two explicitly frozen low-degree formal weights. It does not evaluate the annular optical transfer, actual square responses, finite-frequency score weights, statistical error, or practical conditioning. No count or hardware promise.

## 1. One fixed symbolic fixture

Keep the exact score interface of the audited tagged model: uniform \(s\in[1,3]\), known tag \(h=s^3/54\), known prewindow mass \(\bar h=5/27\), true tagged HIT bit zero on other HIT and MISS; unit physical square \(Q\). Its known axis-aperture transform is \(W(t)=\operatorname{sinc}(t/2)\). Use the bookkeeping ratio \(\rho=1/3\) so \(1-\rho^2=8/9\), and fixed real pose-square center \(p_0=(1/4,0)\) and half-side one. No optical conditional profile is instantiated. Checking the phase factor uses this nonzero center. The normalizing factors \(1-\rho^2\) before and after the signed average must cancel in the actual weight expression, not be silently dropped as unrelated.

Use total-degree two unnormalized Legendre basis \(B_{ij}(x)=P_i(x_1)P_j(x_2)\) on the uniform probability law on \([-1,1]^2\). This is a rational-arithmetic representation of the orthonormal basis: its exact Gram diagonal is \(1/d_{ij}\), \(d_{ij}=(2i+1)(2j+1)\). The projected coefficient in this basis is estimated by
\[
 \widehat c_{ij}=\frac{d_{ij}}{n\bar h}\sum Z_r B_{ij}(p_r-p_0).
\]
Thus a deterministic adjoint multiplier \(\ell_{ij}\) of that coefficient gives actual per-incident score coefficient \(d_{ij}\ell_{ij}/\bar h\), multiplying \(Z_r B_{ij}(p_r-p_0)\). This is not conditioning on retained tagged HITs.

Fix one rational-scale compact product window of precisely the existing convolution family: \(A_w=1/4\), \(b_w=1/8\), \(M=4\), spatial scale \(R_w=1\). The one-dimensional function \(u=\mathbf1_{[-A_w,A_w]}*u_{b_w/M}^{*M}\), where each small box is normalized uniform on \([-b_w/M,b_w/M]\). Let \(w(x)=u(x_1)u(x_2)\). Its exact transform factor is
\[
 \widehat u(t)=2A_w\,\operatorname{sinc}(A_wt)
                         \operatorname{sinc}(b_wt/M)^M .
\]
All sinc functions use their removable value at zero. The product support lies in the required fixed normalized window ball (\(\sqrt2(A_w+b_w)<1\)). This deliberately tiny rational fixture is **not** the high-degree asymptotic order/scale sequence \(R_J=J/(64\exp(1)\kappa_+)\), etc.; its purpose is to verify algebra common to that family, not bias or extrapolation at \(J=2\).

Use one physical ray \(v=e_1\), only the second raw moment derivative \(k=2\), and exactly two basis indices \((0,0)\) and \((1,0)\). Use symbolic node spacing \(e\) (a formal variable, not a real critical gap or chosen optical probe); the signed interpolation nodes are \(t=\sigma j e\), \(j=1,2,3\), \(\sigma=\pm1\), degree two. All second-derivative Lagrange weights are \(1,-2,1\) divided by \(e^2\) for both sign intervals. The checked quantities are the **constant Laurent coefficients in \(e\)** of the two composed adjoint weights as \(e\to0\), not actual finite-frequency values at a measured sample.

## 2. Producer's exact rational formal-jet route

Use exact rational complex pairs and truncated formal power series through degree four in a dummy real frequency \(t\). No floating transcendental library or optical function. Compute the sinc, phase and reciprocal aperture coefficients from their ordinary series, using the known removable value \(W(0)=1\). The two basis-integral jets on the chosen ray are
\[
 V_{00}(t)=\widehat u(t)\widehat u(0),\qquad
 V_{10}(t)=i\,\widehat u'(t)\widehat u(0).
\]
The second formula is the known Fourier derivative identity for multiplying the window by \(x_1=P_1(x_1)\). In building jets through the order needed by the second-derivative score, the degree-four \(\widehat u\) series suffices. Form
\[
 L_\alpha(t)=\frac{(1-\rho^2)e^{-i t/4}}{W(t)}V_\alpha(t).
\]
Keep all coefficients through \(t^2\) (higher terms, if retained, cannot affect the constant Laurent coefficient in the next step). On formal nodes \(\sigma je\) form the two signed degree-two interpolation combinations with weights as above. Apply the signed arithmetic average and second-derivative minus sign exactly:
\[
 \ell_\alpha(e)=\operatorname{Re}\left[
   -\frac1{2(1-\rho^2)}
   \sum_{\sigma=\pm1}
   \frac{L_\alpha(\sigma e)-2L_\alpha(2\sigma e)+L_\alpha(3\sigma e)}{e^2}
 \right] .
\]
The coefficient arithmetic is rational throughout; \(e^{-2}\) and \(e^{-1}\) are allowed formal powers but must cancel exactly in each signed combination. Extract the constant Laurent coefficient \([e^0]\ell_\alpha(e)\). Verify the Gram diagonal for the **six** total-degree-two basis polynomials independently by ordinary rational monomial integrals (no additional adjoint weights). Then compute the two actual per-incident score coefficient constants \(d_\alpha[e^0]\ell_\alpha/\bar h\).

The test does not evaluate sine at a nonzero frequency, infer a physical transfer value, or approximate any actual unknown source. It checks the symbolic adjoint including the sign convention \(e^{-ik\cdot x}\), phase removal, square inverse, signed average, Legendre probability normalization, and one true-incidence tag mass. No reliance on numerical cancellation of high-degree weights.

## 3. Independent moment-derived expected values, fixed before any code/run

The independent acceptance path uses **real convolution moments**, not the producer's sinc Taylor coefficients. The window measure \(u/(2A_w)\) is the law of a sum of one uniform \([-A_w,A_w]\) variable and \(M\) independent uniform \([-b_w/M,b_w/M]\) variables. Its mean is zero and its variance
\[
 \mu_2=A_w^2/3+b_w^2/(3M)=17/768.
\]
The two-dimensional window mass is \(w_0=(2A_w)^2=1/4\). Consequently
\[
 V_{00}(0)=w_0,\quad V_{00}'(0)=0,\quad V_{00}''(0)=-w_0\mu_2,
\]
\[
 V_{10}(0)=0,\quad V_{10}'(0)=-i w_0\mu_2,\quad V_{10}''(0)=0 .
\]
This follows directly from integral moments of even \(u\) and the spatial polynomial \(x_1\), not from differentiating the symbolic producer. The physical square's uniform coordinate variance is \(1/12\); thus \(W(0)=1\), \(W'(0)=0\), \(W''(0)=-1/12\), and \((1/W)''(0)=1/12\). The phase has derivative \(-i/4\) and second derivative \(-1/16\) at zero. Quadratic interpolation is exact on degrees \(0,1,2\), so its constant Laurent second derivative equals the true jet derivative (the two signs agree on it).

Product differentiation with these real moment identities yields the two preregistered exact expected adjoint coefficients:
\[
 [e^0]\ell_{00}=w_0\big[(1/4)^2+\mu_2-1/12\big]
               =1/3072,\qquad
 [e^0]\ell_{10}=2(1/4)w_0\mu_2=17/6144.
\]
In the actual unnormalized-Legendre per-incident coefficient convention their normalized score multipliers are
\[
 d_{00}[e^0]\ell_{00}/\bar h=9/5120,\qquad
 d_{10}[e^0]\ell_{10}/\bar h=459/10240 .
\]
These rational targets are symbolic hand deductions for prelock acceptance, not executed numeric results.

The two deliberate algebra control mutations are fixed now:

* Remove the factor \(1/W(t)\) in the normal producer. Then the constant-mode expected adjoint becomes \(w_0[(1/4)^2+\mu_2]=65/3072\), distinct from the required \(1/3072\). Its gate must reject. This tests whether the aperture derivative participates, not whether an OTF is physically nonzero.
* Change the producer's phase to \(e^{+it/4}\) while otherwise preserving all inputs. The linear-mode second moment is then \(-17/6144\), distinct from \(17/6144\). Its gate must reject. No other alternative weights or mutations will be selected based on results.

## 4. Independent acceptance and future stop conditions

A future standalone standard-library rational checker (if separately authorized) performs only this small formal polynomial/series calculation. Static review must confirm that its normal path actually forms the sinc and phase series, uses reciprocal \(W\), signed node operator and the specified normalization; the comparison constants come from the independent moment derivation above, not injected as the computed output. Control paths must alter the actual factor and compare against the unchanged expected normal values. Gram exactness is checked against all entries using ordinary polynomial antiderivatives. Its compact receipt should state immutable source identity, fixed fixture, exact Gram and two adjoint/score coefficients, negative Laurent cancellation in each sign, control mismatch values/failed gates, and actual exit/time if a run is later authorized. Expected rational values are preregistration, not a receipt. No optical backend, external data, floating sine calls, generated photons, further probes, degree adaptation, or retries on a failed gate. A normal mismatch, unexpected negative acceptance, overflow/bit/resource guard failure or missing independent static review is HOLD/fail; preserve diagnosis and do not retune. The operation sizes are tiny fixed rational series/polynomial operations, but no actual runtime promise.

Even a PASS would certify **only this low-degree adjoint algebra fixture**, not whole estimator correctness, finite-frequency weights, the hard annular pupil formula, subpower error constants, signal-to-noise at any \(n\), or all other target moment rows. The already reviewed theorem is the independent rationale; the checker merely improves reproducibility of a concrete piece of its score algebra. Evaluating its actual high-degree weights inherits the established norm overconditioning and would require separately certified precision/error budgets; no dose or feasible hardware inference is made from the symbolic constants.

Reference: optics_annular_matching_tag_explicit_actual_iid_direct_legendre_adjoint_moment_score_upper_20261223.md and its independent mathematical/physical reviews. This inert specification is separate from all existing executed arithmetic and tiny annular Fourier-transfer receipts.
