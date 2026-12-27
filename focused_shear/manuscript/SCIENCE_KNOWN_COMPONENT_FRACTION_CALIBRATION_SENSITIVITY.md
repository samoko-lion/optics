# Deterministic spectral-fraction calibration sensitivity for known compact component models

**Archival status:** independent mathematical and physical-scope PASS within the exact stated method and model. No empirical calibration, noisy branch-access assumption or unrestricted source conclusion.

**Author analytic candidate, independent review required.** Separate direct finite moment-row error propagation from the noncentral branch-row inference in the earlier fixed rank-two/three/four examples. It is a conditional deterministic sensitivity theorem for calibrated nearby spectral fractions and explicitly guarded row values, not identification of unknown fractions, a stable raw-patch analytic continuation result, practical sensor accuracy, or finite-dose guarantee. No numerical work.

## 1. Known model, calibrated uncertainty and norms

Use the same known calibrated hard-annular pupil, known incident spectral density \(q>0\) on its fixed compact admitted band \([L,U]\), normalized \(\int q=1\), known zero chromatic shift, ordinary actual registered square HIT/true complement MISS field as in the accepted fixed known component mixture theorems. The same calculations below apply to each already established fixed actual row system (including the corresponding known one-pupil phase-core low moment rows), not arbitrary unknown optics.

Suppose the actual conditional source is \(\mu_s=\sum_{i=1}^B w_i(s)\mu_i\) with unknown unit nonnegative spatial component laws on a common compact centered-coordinate ball of radius \(R\), and actual known-to-within-error fractions \(w_i(s)\ge0,\sum_i w_i(s)=1\). Use a fixed nominal calibrated fraction set \(\bar w_i(s)\ge0,\sum_i\bar w_i(s)=1\). The component labels/order and known optical operator are held fixed; only the spectral fractions are perturbed. No identifiability of the fractions from the data, no throughput or phase error, and no auxiliary physical measurements are assumed. Put
\[
 E_0=\int q(s)\sum_i|w_i(s)-\bar w_i(s)|ds .
\]
The sum of absolute fraction differences is at most 2 (ordinary simplex geometry). Let \(a\ge0\) be a selected target weight normalized to \(\int qa=1\). Use its explicit weighted calibration residual
\[
 E_a=\int q a\sum_i|w_i-\bar w_i| .
\tag{1}
\]
If \(a\) is bounded, \(E_a\le\|a\|_\infty E_0\). For unbounded but integrable weights, a general sufficient debit is
\(E_a\le T E_0+2\int_{\{a>T\}} qa\), any \(T>0\). This follows by splitting the domain and using the simplex bound on the tail, and ensures \(E_a\to0\) as \(E_0\to0\) for the fixed integrable target. Do not silently use a sup bound for unbounded targets. A nonnegative weight with known positive mass but not normalized is divided by that mass first.

For vectors or tensors of real component moments use respectively Euclidean norm and symmetric matrix operator norm; both satisfy the triangle inequality. The product of B such objects has the maximum norm. For scalar/complex coefficient row matrices use the induced \(\ell^\infty\) norm (maximum sum of absolute values along a row). Characteristic factors obey \(|\Phi_i(t)|\le1\) for real signed ray \(t\). A unit compact component has first moment norm \(\le R\) and raw second tensor norm \(\le R^2\). All statements use the common true registered coordinates.

## 2. Direct finite moment-row matrix sensitivity

Consider a previously justified actual moment row list \(\kappa_r(s)\) (real bounded functions), e.g. \(1,s\) from the two signed central germs, or \(1,s,s^3\) where the actual clear separation rows are recovered. For the \(j\)-th raw tensor \(j=1,2\), write \(X_i^{(j)}\) for the true component tensor and \(R_r^{(j)}=\int q\kappa_r(s)M_j(\mu_s)ds\) for the actual recovered moment row. Thus \(R^{(j)}=M X^{(j)}\), with
\[
 M_{ri}=\int q\kappa_r w_i,\quad
 \bar M_{ri}=\int q\kappa_r \bar w_i,\quad
 E_M=\max_r\int q|\kappa_r|\sum_i|w_i-\bar w_i| .
\]
The actual matrix difference obeys \(\|M-\bar M\|_\infty\le E_M\). For these known central moment extractions, all pure optical corrections (e.g. the known cubic/fifth mass term) are unchanged by the fraction error, because every conditional source is still a unit probability and \(\sum_i w_i=1\). This step assumes actual moment-row recovery as proved for the relevant geometric setup; it doesn't infer additional cubic or log moment observations in a broad unseparated field.

Let a known nominal left inverse \(L\bar M=I_B\) satisfy \(\|L\|_\infty=\kappa<\infty\). If the supplied actual moment-row estimates have qualified norm error \(\|\widehat R^{(j)}-R^{(j)}\|_{\max}\le \eta_j\), set \(\widehat X^{(j)}=L\widehat R^{(j)}\). Algebra gives
\[
 \widehat X^{(j)}-X^{(j)}
 =L[(\widehat R^{(j)}-R^{(j)})+(M-\bar M)X^{(j)}],\qquad
 \|\widehat X^{(j)}-X^{(j)}\|_{\max}
 \le \kappa(\eta_j+R^j E_M).
\tag{2}
\]
A known deterministic model-specific \(\bar M,L\) is used. If true fractions are known after recalibration and \(\kappa E_M<1\), the Neumann inverse of \(I_B+L(M-\bar M)\) additionally gives a true left inverse of \(M\) with norm at most \(\kappa/(1-\kappa E_M)\). This is a sufficient rank robustness condition if the recalibrated \(M\) is actually known; it does not identify unknown fraction entries or eliminate their systematic uncertainty.

For example the audited fixed rank-two model \(q=1/2\) on \([1,3]\), nominal fractions \(1-s/4,s/4\), has \(1,s\) rows \(\bar M=\begin{pmatrix}1/2&1/2\\11/12&13/12\end{pmatrix}\), \(L=\begin{pmatrix}13&-6\\-11&6\end{pmatrix}\), \(\kappa=19\), and \(E_M\le3E_0\). Equation (2) then gives one conservative explicit component moment debit. These are conditional finite moment-row errors \(\eta_j\), not errors of individual raw photons or a consequence of a particular finite registered patch fit.

For the normalized selected target let \(c_i=\int q a w_i\), \(\bar c_i=\int q a\bar w_i\); both vectors are positive (nonnegative) with sum one and \(\sum|c_i-\bar c_i|\le E_a\). The true raw weighted tensors are \(Z_j=\sum_i c_i X_i^{(j)}\); take \(\widehat Z_j=\sum_i\bar c_i\widehat X_i^{(j)}\). Then
\[
 \|\widehat Z_j-Z_j\|
 \le e_j:=\kappa(\eta_j+R^j E_M)+R^j E_a .
\tag{3}
\]
The last term is the **target-weight** mismatch, separately needed even when the inferred component tensors are otherwise correct. For signed integrable raw targets the analogous algebra multiplies the component term by \(\int q|a|\) and uses its absolute-weight error \(\int q|a|\sum|\Delta w_i|\); no covariance interpretation is made for an arbitrary signed zero-mass row.

## 3. Covariance recentering with actual compact support guard

Let \(m=Z_1,Q=Z_2\), true selected covariance \(\Sigma=Q-mm^\top\). Since the nominal finite-row inverse might not be physically positive, clip \(\widehat Z_1\) by Euclidean projection onto the known ball of radius \(R\), call it \(\widehat m\). The true \(m\) lies inside that ball; projection is nonexpansive, so \(\|\widehat m-m\|\le e_1\). Put \(\widehat\Sigma=\widehat Z_2-\widehat m\widehat m^\top\). The exact norm identity bound is
\[
 \|\widehat\Sigma-\Sigma\|_{\rm op}
 \le e_2+(\|\widehat m\|+\|m\|)\|\widehat m-m\|
 \le e_2+2R e_1 .
\tag{4}
\]
This correctly handles different component centroids and center-color mixtures; it does not assume components individually centered. If both moment outputs come from actual positive compact candidate measures no clipping is needed. Physical normalized shear extraction would additionally need the specified positive covariance/trace floor, and selected intrinsic isotropy, not merely (4); no shear rate without those guards is asserted.

## 4. Noncentral branch-row systems: a separate conditional value-level guard

The earlier rank-three overlap and rank-four/five known-mixture proofs identify component characteristic factors by recovered exact branch row **values** on a nonzero real-frequency interval, not by a direct finite moment mixing matrix. Do not insert their branch-kernel matrix into (2) as if its entries were raw moment rows.

Fix a compact interval \(I=[t_a,t_b]\) with \(0<t_a<t_b\) strictly inside the actual invertible rank-proof interval for the nominal fractions. Use the rows already established from the actual one optical field, with known kernels \(K_r(t,s)\):
\[
 Y_r(t)=\int q(s)K_r(t,s)\sum_i w_i(s)\Phi_i(t)ds,\quad
 M_{ri}(t)=\int q K_r(t,s)w_i(s)ds,\quad
 \bar M_{ri}(t)=\int q K_r\bar w_i .
\]
Here \(\Phi_i(t)\) is the compact component characteristic function on a fixed ray. Kernels may include known analytic continuation lips and their differences, recovered from the same physical field; they are not independently observed channels. On the chosen compact interval require known uniform bound for the nominal left inverse \(\sup_{t\in I}\|L(t)\|_\infty\le\kappa_I<\infty\). Continuity and exact full rank at each t on a closed subinterval imply some finite bound, but a quantitatively used budget must certify it for the actual fixed \(I\). If a row was divided by a known small cross/clear jump mass, keep its positive lower bound on that same I in these kernel norms. The mass is known optical/q normalization, not a detected-count normalization and does not vary with the calibrated source fractions.

Set the actual coefficient mismatch guard
\[
 E_I=\sup_{t\in I}\max_r\int q(s)|K_r(t,s)|
                       \sum_i|w_i(s)-\bar w_i(s)|\,ds .
\tag{5}
\]
It is finite under bounded kernels on I; a simpler conservative bound is \(\max_{r,t,s}|K_r| E_0\). The tighter (5) retains the actual known normalization and support of each branch row. The unknown components are unit probabilities, so \( \|(M-\bar M)\Phi(t)\|_\infty\le E_I\) on real rays. Noncentral continuation does not require the fractions themselves to be analytic: bounded measurable fractions times entire compact component transforms suffice for the known optical-kernel derivations. But if q/pupil/centering change, the earlier row identities themselves may change, which is outside this calibration model.

Assume a **qualified row-value error** \(\sup_{e,\,t\in I}\|\widehat Y_e(t)-Y_e(t)\|_\infty\le\eta_I\) (e unit ray) from a separately justified procedure. This is where noise/analytic continuation would enter; no claim here that finite raw square data yield such an error. Then the pointwise nominal value operation \(L(t)\widehat Y(t)\) has characteristic value discrepancy \(\le\kappa_I(\eta_I+E_I)\) relative to the true component values. It need not itself be a characteristic function or have any entire extension; **do not differentiate this arbitrary value inversion to get moments**.

A defensible compact-component fit instead ranges over actual candidate compact unit laws \(\tilde\mu_i\) with characteristic factors \(\widetilde\Phi_i(t)\), nominal forward row residual \(\sup_{e,t}\|\bar M(t)\widetilde\Phi_e(t)-\widehat Y_e(t)\|_\infty\le b_I\). Such a fit set is nonempty for \(b_I\ge\eta_I+E_I\), because the true compact components are feasible when their fractions are replaced by nominal fractions with this row tolerance. This is a deterministic feasible-set statement, not a proposed practical optimization. For any such fit,
\[
 \sup_{e,t\in I}\|\widetilde\Phi_e(t)-\Phi_e(t)\|_\infty
 \le d_I:=\kappa_I(b_I+\eta_I+E_I).
\tag{6}
\]
Indeed \(\bar M(\widetilde\Phi-\Phi)=\bar M\widetilde\Phi-\widehat Y+\widehat Y-Y+(M-\bar M)\Phi\), then apply the nominal left inverse. For a pair of physical mixture worlds with \(\bar w\) vs \(w\) and identical complete actual fields, the inferred exact row values are identical (their recovery depends on fixed optical kernel/q, not on which fractions generated the field). In that special comparison (6) reduces to \(d_I=\kappa_I E_I\), with \(\eta_I=b_I=0\). This gives an exact-field calibration uncertainty comparison without supposing any noisy row recovery. Two models each lying within a nominal calibration radius can instead be compared to the same nominal-row feasible fit and use triangle/mismatch bounds; no unknown fraction identification asserted.

## 5. Elementary compact-source DC modulus from a qualified fixed real interval

Although (6) is only a characteristic-value guard on \(I\), the physical compact candidate requirement suffices to give a simple, possibly poorly conditioned **separate** moment continuation modulus (still not a raw-patch statistical bound).

For one component and direction let \(f(t)=\widetilde\Phi_i(t)-\Phi_i(t)\). Both are actual compact unit laws of radius R, so every real derivative satisfies \(|f^{(n)}(t)|\le2 R^n\) by differentiating the bounded-support exponential. Let \(N\ge j\) be an integer with \(j=1\) or 2, \(T_N\) the Taylor polynomial of \(f\) at zero through degree N. For real \(t\in[t_a,t_b]\), ordinary real Taylor integral remainder applied to the complex scalar gives
\[
 |f(t)-T_N(t)|\le \tau_N:=2(Rt_b)^{N+1}/(N+1)! .
\]
Use \(N+1\) equally spaced real nodes \(t_i=t_a+i(t_b-t_a)/N,\ i=0,\ldots,N\). From (6), all \(|T_N(t_i)|\le d_I+\tau_N\). For the Lagrange basis polynomial \(\ell_i(t)\) of these nodes, the denominator absolute product is \(((t_b-t_a)/N)^N i!(N-i)!\). Its numerator is a product of N linear factors; the j-th derivative at zero has at most \(j!\binom Nj\) such surviving terms, each bounded by \(t_b^{N-j}\). Therefore
\[
\begin{aligned}
 |f^{(j)}(0)|=|T_N^{(j)}(0)|
 &\le \sum_i|T_N(t_i)|\,|\ell_i^{(j)}(0)|\\
 &\le K_{N,j}(d_I+\tau_N),\\
 K_{N,j}&=j!\binom Nj t_b^{N-j}
 \left(\frac{N}{t_b-t_a}\right)^N\frac{2^N}{N!}.
\end{aligned}
\tag{7}
\]
The last factor sums \(1/[i!(N-i)!]\). For fixed I and R this yields an explicit conditional deterministic modulus \(\omega_j(d)=\inf_{N\ge j}K_{N,j}(d+\tau_N)\). It tends to zero as \(d\to0\): \(K_{N,j}\le N^j t_b^{-j}(2e\,t_b/(t_b-t_a))^N\) by \(N!\ge(N/e)^N\), whereas \(\tau_N\) decays superexponentially; first choose a sufficiently large fixed N, then sufficiently small d. There is no assertion of a good Lipschitz constant or of optimal modulus, and no numerical radius/degree is selected here. The modulus uses true compact **candidate** laws, not an entire extension of an arbitrary pointwise inverse.

For uniform ray guard in (6), (7) bounds every component first moment difference in Euclidean norm by \(\omega_1(d_I)\), and symmetric raw second tensor difference in operator norm by \(\omega_2(d_I)\), via directional first derivatives and second quadratic forms. If only the two coordinate and one normalized diagonal rays carry the qualified guard, the elementary bounds become \(\sqrt2\omega_1,\ 3\omega_2\) (off-diagonal second entry is the diagonal ray's quadratic form minus half the two coordinate forms). This is still a qualified inferred-row error, not an observable noise assumption.

For normalized selected positive target the nominal compact candidate tensors formed with \(\bar c_i\) therefore differ from actual true tensors by at most
\[
 \tilde e_j=\omega_j(d_I)+R^j E_a
\]
(or the displayed finite-direction factors), from the same target mixing triangle as §2. Both candidate and true selected means are already in the radius-R ball because their component mixtures are actual unit nonnegative probabilities. Hence the covariance difference is at most \(\tilde e_2+2R\tilde e_1\) as in §3. This completes a deterministic conditional-error bridge for the actual fixed branch-row models, while explicitly separating matrix calibration error, actual inferred row-value error, compact analytic continuation of candidate law moments, and final target recentering.

No known bound on these row errors from a noisy finite physical square acquisition is supplied by this theorem. No identifiability of unknown true fraction functions, universal finite-dose/crossover claim, alternative optical channel, practical instrument or calibration recommendation follows.
