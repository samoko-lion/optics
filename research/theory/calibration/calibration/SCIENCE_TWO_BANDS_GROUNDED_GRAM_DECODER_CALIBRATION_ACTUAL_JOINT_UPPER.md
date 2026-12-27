# Two disjoint selected bands: finite known HIT-channel Gram decoder, joint spectral calibration sensitivity and robust sufficient iid covariance upper

**Archival status:** independent mathematical and physical-scope PASS for fixed known finite three-group channel, direct Gram SPD and independently supplied calibration mismatch. Sufficient only, no full optical rank converse or noise minimax.

**Separate analytic candidate for independent static review.** The nominal two-band calibrated Gram score and the independently reviewed one-band signed calibration mean/variance debits are put together for precisely **two disjoint known selected bands** and their complement, with a finite known mark alphabet. This is a sufficient actual iid robust consistency result for calibrated direct scores, not a necessary condition, arbitrary-many-band/overlapping-target theorem, sharp risk, unknown mask identification, hardware or simulation.

## 1. Actual admitted experiment and known nominal two-target decoder

Fix one of the accepted known normalized hard-annular or quadrature-core pupils, fixed known optical parameters, positive compact reciprocal cutoff band \([L,U]\) with known normalized positive continuous incident photon density \(q(s)\), declared unit admitted gain, known zero chromatic displacement, fixed registered unit square and common radius-R support for arbitrary measurably color-dependent unit spatial probabilities \(\mu_s\). All constants in the population moment proof come from the fixed optical/pose/support guard. A simultaneous two-covariance result does not itself assert intrinsic isotropy for both selected populations or a common physical reduced shear; individual physical tensor-shear readings additionally require the separately stated target-specific reserves.

For each experiment let \(B_1,B_2\) be known disjoint measurable selected spectral subsets and \(B_0\) their complement, true prewindow masses \(m_i=\int_{B_i}q>0,\ \sum_{i=0}^2m_i=1\). In the shrinking-band setting \(m_1,m_2\to0\), so \(m_0\to1\). The two desired raw normalized fields and true source measures are independently normalized
\[
 F_i(p)=J_i(p)/m_i,\qquad J_i(p)=\int_{B_i}q(s)J_s(p)\,ds,\quad
 \nu_i=\int_{B_i}\frac{q(s)}{m_i}\mu_s\,ds,\quad i=1,2 .
\]
Here \(J_s\in[0,1]\) is the actual physical conditional square capture; total HIT \(H=\sum_iJ_i\), true pooled MISS \(1-H\). Neither denominator is a captured or tagged count. Target covariances of \(\nu_i\) use their own means and raw second tensors centered once.

Use the finite-slot specialization of the accepted nominal two-band proof `optics_known_annular_models_two_shrinking_selected_bands_membership_mark_Gram_scores_uniform_target_alias_basis_and_directional_count_lower_20261223.md` (Response independent math PASS `optics_known_annular_models_two_disjoint_bands_Gram_and_directional_lower_independent_response_audit_20261223.md`). Nominal known probability mark vectors \(U_0,U_1,U_2\) on the same K exhaustive HIT slots depend only on group. K may vary, but remains finite each experiment. Actual one observation is that mark on HIT, true MISS otherwise; no observed membership or extra trials per target.

Write \(a_c=\sum_{i=0}^2m_iU_{ic}\) for the incident mixture on marks. On \(S_a=\{c:a_c>0\}\), let \(r_{ic}=U_{ic}/a_c\). As in that donor, define scaled contrast
\[
 e_c=M\begin{pmatrix}r_{1c}-r_{0c}\\r_{2c}-r_{0c}\end{pmatrix},
 \quad M=\operatorname{diag}(m_1,m_2),\qquad
 G=\sum_c a_c e_c e_c^\top,\quad\sum_c a_c e_c=0 .
\]
This is the donor's **mass-scaled** G, not the unscaled difference Gram; both selected masses enter separately. Assume \(G\succ0\) for the nominal direct-score construction. A real \(2\times K\) decoder W with column scores \(w_c\in\mathbb R^2\), true MISS score zero vector, gives both desired direct normalized fields in the nominal model precisely under
\[
 \sum_c U_{0c}w_c=0,\quad
 \sum_c U_{1c}w_c=\binom{1/m_1}{0},\quad
 \sum_c U_{2c}w_c=\binom{0}{1/m_2}.
 \tag{1}
\]
These are equivalent to \(\sum a_c w_c=\mathbf1=(1,1)^\top,\ \sum a_c w_c e_c^\top=I_2\): the latter matrix columns are the m_i multiples of the differences from group zero, and the weighted mean then fixes group zero to zero. Thus the canonical nominal vector score is
\[
 w_c^*=\mathbf1+G^{-1}e_c,\qquad
 Q_*=\sum_c a_c w_c^*(w_c^*)^\top=\mathbf1\mathbf1^\top+G^{-1}.
 \tag{2}
\]
It is Loewner-minimal for \(Q_W=\sum a_c w_c w_c^\top\) among feasible decoders: the feasible difference \(V_c=w_c-w_c^*\) has zero weighted mean and mean outer product with \(e_c\), so \(Q_W=Q_*+\sum a_cV_cV_c^\top\). This is a capture-free conservative nominal score second-moment matrix, not actual pointwise shot variance or minimax risk. The unobserved nominal-zero slots (\(a_c=0\), all \(U_{ic}=0\)) must still be scored when actual calibration can populate them. Assign \(\mathbf1\) for the canonical decoder or any other decoder if desired: \(\mathbf1=\sum a_cw_c\) is in its active-column convex hull, so adding it does not enlarge row ranges or vector diameter. The exact known decoder is chosen using nominal calibration and independently supplied budgets before science, not fitted on realized science marks.

If G is singular, these simultaneous direct constraints are impossible: choose nonzero v with \(v^\top e_c=0\) a.e.; then \(\sum a_cw_c e_c^\top v=0\ne v\). This says nothing about nonlinear/optical full-field retrieval from spectral union geometry. In particular the separately proved rank-deficient union-collar optical recovery example is not an instance of the direct decoder here.

## 2. One actual calibrated joint mark vector and signed row error matrix

At actual color s conditional on real HIT, let the legal finite probability vector be \(U(s)\). Nominal \(\bar U(s)=U_i\) for \(s\in B_i\). Assume independent deterministic probability-TV calibration certificate
\[
 \int q(s)\operatorname{TV}(U(s),\bar U(s))\,ds\le\eta
 \tag{3}
\]
with TV half coordinate l1 over *all* HIT slots including residual/nominal zeros. This is one joint mark error certificate, not two independent error sources or uncharged calibration trials. Same known true physical color capture and incidence as before; no unknown optical response, gain, change of q or band membership. It is legitimate for actual \(U(s)\) to vary within each group under this known discrepancy guard; the result is not recovery of its arbitrary unknown full spectral behavior.

For any feasible W define row ranges and joint column diameter
\[
 \ell_i=\max_c w_{ic}-\min_c w_{ic},\qquad
 D_W=\max_{c,d}\|w_c-w_d\|_2,\qquad
 \max_i\ell_i\le D_W\le\sqrt{\ell_1^2+\ell_2^2}.
 \tag{4}
\]
The actual vector score means at pose \(p\) are the two signed raw fields of effective spectral rows \(\widetilde a_i(s)=\sum_c w_{ic}U_c(s)\). Their desired normalized row vector is \(a^B(s)=(1_{B_1}(s)/m_1,1_{B_2}(s)/m_2)^\top\). From (1) the row error vector is \(\Delta(s)=W(U(s)-\bar U(s))\) and
\[
 \int q|\Delta_i|\le E_i:=\ell_i\eta,\quad
 \int q\|\Delta(s)\|_2\le E_{\rm pair}:=D_W\eta .
 \tag{5}
\]
For each row, subtract its range midpoint from every decoder coordinate and use probability-TV. For the joint bound, at each s let signed mark difference have positive and negative parts of common mass t=TV. If t>0, \(W(U-\bar U)/t\) is a difference of two convex combinations of full score columns. Their separation is at most \(D_W\) since it equals a convex combination of column differences (product of normalized positive and negative mass weights); if t=0 it is zero. Integrate to obtain (5). The separate signed decoded row masses may differ from one and signed row laws need not be positive:
\[
 \|\widetilde a_i\|_{L^1(q)}\le1+E_i,\qquad
 |\widetilde c_i-1|\le E_i,\ \widetilde c_i=\int q\widetilde a_i .
\]
No need to estimate actual spectral response to form these fixed W scores; these are certified debits, not exact actual unbiasedness.

Write actual decoded signed spatial measures \(\widetilde\nu_i=\int q\widetilde a_i\mu_s ds\). True selected \(\nu_i\) are positive normalized probabilities. For every per-color mean vector \(b_s=\int x\,d\mu_s\), raw symmetric tensor \(T_s=\int xx^\top\,d\mu_s\), their norms <=R,R². Pair-vector joint raw difference is \(\int q(\Delta_1 b_s,\Delta_2 b_s)\); joint Euclidean (two-row product) norm <=\(R E_{\rm pair}\). Similarly joint Frobenius norm of raw second rows <=\(R^2 E_{\rm pair}\). Per row respective bounds \(RE_i,R^2 E_i\). These bounds exploit source-side spectral TV and actual common kernel, not an unguarded inversion of a raw optical field sup discrepancy. At any actual pose direct raw score mean errors also at most \(E_i\) individual and \(E_{\rm pair}\) joint by \(0\le J_s\le1\).

Clip raw first and second estimates individually into radius-R Euclidean and \(R^2\) Frobenius balls containing the *actual true normalized target moments*, then center once each. Product-ball projection nonexpansive against true target pair. Mean outer-product difference per row has multiplier <=2R after clipping. By product L2 norm triangle the joint deterministic normalized covariance mismatch of the decoder is at most \(3 R^2 E_{\rm pair}\), or individual \(3 R^2 E_i\). This remains upper only, not unavoidable calibration bias; optional final closed convex bounded PSD/positive-eigenvalue reserve projection preserves the metric if truth is in that reserve.

## 3. Actual joint score second moment and true iid coefficient covariance

Under actual joint label calibration, the one true incident vector Z (column \(w_c\) on physical HIT label c, zero on pooled MISS) has
\[
 \mathbb E_{\rm act}[Z Z^\top\mid p]=
   \int q(s) J_s(p)\sum_c U_c(s) w_c w_c^\top ds .
\]
Under nominal group law its upper PSD is \(Q_W\): same capture kernel and group capture \(0\le J_i\le m_i\) imply all nominal label weights \(\sum_i J_i U_{ic}\le a_c\). Actual full categorical difference from nominal for this same source/pose is integrated \(J_s(U-\bar U)\) on HIT slots and zero on M; full actual probability TV <=eta.

For any fixed test vector \(v\in\mathbb R^2\), the scalar projected score \(v^\top w_c\) has nominal group-zero mean 0 by (1). Its minimum <=0<= its maximum; its absolute value bounded by its own range, which is at most \(\|v\|D_W\) by (4). Then probability-TV difference for its **squared score** over all HIT slots is at most \(\eta\operatorname{osc}_c((v^\top w_c)^2)\le\eta D_W^2\|v\|^2\). This also follows with complete mark slots incl true MISS score0 and common real capture. Thus actual uniform second moment bound
\[
 \boxed{\displaystyle
 \mathbb E_{\rm act}[ZZ^\top\mid p]\preceq Q_W+\eta D_W^2 I_2=:C_W,\qquad
 \mathbb E_{\rm act}[Z_i^2\mid p]\le (Q_W)_{ii}+\eta\ell_i^2=:V_i .}
 \tag{6}
\]
The actual conditional covariance subtracts the actual mean outer product, so satisfies these same PSD bounds; we never assume independence between row scores. Q and C_W are conservative incident second-moment matrices, not pointwise true variance minimizers.

For actual iid fresh true incidents at independently logged uniform real poses on the same fixed nonempty fitting square (including MISS), employ fixed probability-normalized real Legendre basis \(\psi_\alpha\). Empirical two-row coefficient matrix \(\hat c_{i,\alpha}=n^{-1}\sum_{r=1}^n Z_{r,i}\psi_\alpha(p_r)\) is unbiased only for the actual signed two-row fields, as intended. For arbitrary deterministic coefficient arrays \(z_{i,\alpha}\), let \(z_i(p)=\sum_\alpha z_{i,\alpha}\psi_\alpha(p)\). Actual joint conditional second moment bound and orthonormality give covariance quadratic form bound
\[
 \mathrm{Var}\left(\sum_{i,\alpha}z_{i,\alpha}\hat c_{i,\alpha}\right)
 \le \frac{1}{n}\int z(p)^\top C_W z(p)\,d\lambda(p)
 =\frac1n\sum_\alpha z_\alpha^\top C_W z_\alpha .
\]
Thus actual joint coefficient PSD cap \(C_W\otimes I/n\), ordered by row then polynomial coordinate. The individual row-block sharper bound is \(V_i I/n\). All rows/modes reuse same true record; no covariance independence or factor of K. Let \(V_{\max}=\max_i V_i,\ V_{\rm pair}=\lambda_{\max}(Q_W)+\eta D_W^2\). Since Q PSD and (4),
\[
 V_{\max}\le V_{\rm pair}
 \le\operatorname{tr} Q_W+\eta(\ell_1^2+\ell_2^2)
 \le 2V_{\max}.
 \tag{7}
\]
The two variance-reserve conditions are therefore equivalent up to fixed two-row factor; the separate per-row controls sometimes more transparent. They are not a single total-band mass constraint or a realized sample size. Define \(N=n/V_{\max}\) for simultaneous upper (or \(n/V_i\) for each individually).

## 4. Actual robust simultaneous signed population score extension and sufficient condition

Use exactly the reviewed one-band signed/nonunit direct-score extension `optics_finite_band_HIT_channel_spectral_TV_calibration_signed_nonunit_score_actual_iid_subpower_sufficient_consistency_candidate_20261223.md` with the following direct population argument. The underlying actual positive-row adjoints are linear geometry-only vectors on fixed-pose raw Legendre coefficients, with uniform positive normalized compact spectral law first/raw-second moment bias \(Ce^{-cJ}\), norm \(C\exp[J\log(J+1)+C'J]\). These are dual-reviewed in `optics_energy_band_actual_fixed_iid_weighted_endpoint_score_subpower_covariance_upper_20261223.md`; their arithmetic-average fixed central signed-germ identity extracts each row's pure source 1-row moments and needs no higher known spectral mass correction. For actual \(\widetilde a_i\), decompose its positive/negative spectral parts into a scalar times normalized positive law on same band (omit zero terms). Their masses sum to \(\int q|\widetilde a_i|\le1+E_i\). Same geometry-only linear coefficient vectors apply to both parts of each row; linearity and triangle give population bias \(\le C(1+E_i)e^{-cJ}\), same vector norm. This Jordan split is proof-only, not measured separately and not required known. Both rows can be signed/nonunit actual decoders; we do not divide by observed decoded mass. The true normalized target m_i supplied separately. Fixed true source/optical support ensures all constants independent of m_i, B geometry, K_n and actual calibration shape once certified.

Use the rowwise true coefficient covariance bound in (6) and common fixed degree J. For each actual signed decoded raw moment error L2 (relative to its actual row) \(\le C(1+E_i)e^{-cJ}+C\exp[J\log(J+1)+C'J]\sqrt{V_i/n}\). Finite axis/diagonal polarization and both rows together give product-space statistical L2 raw first/tensor allowance of order
\[
 S_J=C\left[(1+E_{\rm pair})e^{-cJ}+
       \frac{\exp[J\log(J+1)+C'J]}{\sqrt N}\right].
\]
There are only two rows and finitely many fixed directional components, so combine via product norm and triangle; no additional independent observations. From section 2 target residual and product clipping/centering, the joint true normalized covariance bound is
\[
 \boxed{\displaystyle
 \left(\mathbb E \sum_{i=1}^2\|\widehat\Sigma_i-\Sigma_i\|_F^2\right)^{1/2}
 \le C_R \left[(1+D_W\eta)e^{-cJ}+
       \frac{\exp[J\log(J+1)+C'J]}{\sqrt{n/V_{\max}}}\right]
       +3R^2D_W\eta .
 }\tag{8}
\]
Likewise separate row \(i\) bound with \(E_i,V_i\); maximum individual RMSE or L2 max over the two targets follows joint bound. The final target subtraction uses true normalized selected covariance not the covariance of tagged detections, and each row performs its own one centering.

For fixed \(0<\zeta<1/2\), \(J=\lfloor\zeta\log N/\log\log N\rfloor\) when N is sufficiently large gives subpower statistical term \(C_R(1+E_{\rm pair})\exp[-c_\zeta\log N/\log\log N]\). Therefore a sufficient actual iid simultaneous consistency design is
\[
 \boxed{\displaystyle
       \max_i\ell_{i,n}\eta_n\longrightarrow0,\qquad
       \frac{n}{\max_i\{(Q_{W,n})_{ii}+\ell_{i,n}^2\eta_n\}}
          \longrightarrow\infty .}
 \tag{9}
\]
By (4),(7) equivalent for this two-row fixed dimension to \(D_W\eta\to0,\ n/V_{\rm pair}\to\infty\). No claim necessity or optimal calibration tolerance. An optional actual signed mass estimate/normalization on each row needs the separate \(E_i<1\) denominator guard and same-record zero-order signed average score exactly as the earlier one-band note; not needed in (8), and mass correction cannot undo arbitrary within-group spectral residual.

## 5. A conservative explicit nominal Gram margin specialization

For the canonical weighted-norm optimal decoder (2) at positive definite G, set \(\lambda_G=\lambda_{\min}(G)>0\). It minimizes nominal Q in PSD order but not necessarily row maximum range or joint vector diameter. Calibration sensitivity depends on both; weighted cap alone is not a guaranteed robust certificate.

On active slots the scaled contrast coordinates satisfy
\[
 -m_i/m_0\le (e_c)_i\le1,\quad i=1,2,
\]
since \(a_c\ge m_i U_{ic}\) and \(a_c\ge m_0 U_{0c}\). Thus, with \(m_0\) bounded below and fixed known masses summing to one,
\[
 D_{W^*}\le\|G^{-1}\|\max_{c,d\in S_a}\|e_c-e_d\|
 \le \frac{\sqrt{(1+m_1/m_0)^2+(1+m_2/m_0)^2}}{\lambda_G}.
 \tag{10}
\]
On nominal-zero slots \(\mathbf1\) is in active convex hull, so does not enlarge this diameter. In shrinking \(m_i\to0\), eventually \(m_0\ge m_i\) for each, the numerator bounded by \(2\sqrt2\). Meanwhile \(\lambda_{\max}(Q_*)\le2+\lambda_G^{-1}\), giving conservative joint variance
\[
 V_{\rm pair}\le2+\lambda_G^{-1}+8\eta\lambda_G^{-2}
       \quad\text{(eventual shrinking-band regime)}.
\]
For these two simultaneous shrinking groups G has small eigenvalues: e.g. separate simple diagonal upper \(G_{ii}=m_i^2\sum_c(U_{ic}-U_{0c})^2/a_c\le m_i+m_i^2/m_0\) because both group squares divided by a separately sum <=1/m_i and 1/m_0, and cross product nonnegative. Thus \(\lambda_G\to0\). A convenient conservative sufficient specialization of (9) for canonical W_* is then
\[
         \eta_n/\lambda_G(n)\to0,\qquad n\lambda_G(n)\to\infty .
 \tag{11}
\]
Indeed (10) bounds \(D\eta\); the variance bound is \(O(\lambda_G^{-1})\) under first assumption, yielding divergent reserve in second. For other fixed positive masses use the actual formula (10) with its explicit \(m_0\) guard and original condition (9). These are sufficient conditioning margins, not a characterization of necessary robustness; scores can have much smaller ranges than the spectral bound (10), or other feasible decoders better calibration ranges at increased nominal Q. A conservative range-constrained finite convex problem may impose row oscillation caps (pairwise linear inequalities) and minimize \( \max_i (Q_W)_{ii}\) or \(\lambda_{\max}(Q_W)\) (convex by squared score norm or supremum of directional quadratic forms); no claim this optimizes actual covariance risk. The separate old rank-deficient optical union-collar result explicitly shows Gram direct-score obstruction is not general optical-identification obstruction. We neither need nor transfer that retrieval method here.

**Final scope and dependencies.** Only two disjoint known target bands and exterior group, fixed known normalized pupils/poses/support/incident spectrum, finite complete mark alphabet with calibration-TV guard, deterministic nominal direct scores chosen before data. Nominal Gram proof cited in §1; deterministic signed spectral calibration debit/variance and finite iid linear signed row transfer from the existing one-band author/audited chain. New checks: vector probability-TV diameter bound, true common mark vector second-moment PSD with calibration error, simultaneous true target centering/variance, explicit scaled-G canonical range bound. No arbitrary many-band, unknown optical calibration, necessity of (9)/(11), rank-deficient general optical impossibility, hardware or practical finite threshold. No execution.
