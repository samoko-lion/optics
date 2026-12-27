# Actual finite-count bounds for the approximate affine color prior: exact ambiguity floor plus a tied-source lower

**Archival status:** independent mathematical and physical-scope PASS in the stated fixed actual source/operator class. Exact-law error floor and statistical bounds are distinct; no matched joint minimax, practical dose, or universal source statement.

**Author synthesis, conditional on the independent audit of the fixed robust exact-law radius result; separate independent review required for these combined bounds.** Uses the already dual-audited tied-component actual adaptive near-quarter lower and broad actual iid \(1,s\)-row direct-score upper. The lower and upper are not matched as joint functions of \(n,\varepsilon\); no finite-dose optimum or detector claim. No numerical work.

## 1. Same physical experiment and genuine union prior

Fix the known calibrated hard annulus \(D_1-D_\rho,\rho=1/2\), reciprocal outer cutoff \(s\in[1,3]\), normalized true admitted incident density \(q=1/2\), unit efficiency, zero chromatic displacement. Actual known normalized intensity transfer; one true registered unit-square HIT or its true complement MISS per science incidence. The source is a family of nonnegative unit probabilities \(\mu_s\) in one fixed common radius-R spatial disk. One known compact bounded real pose closure \(D\) with nonempty interior (a fixed square for the iid upper). Fresh independent true incidences conditional on the executed real pose and history; an allowed causal policy uses the same conditional control law given the same history under all worlds. No unlogged frame-shared latent state, observed spectral/component labels, retained-only normalization or extra free source observations. Same independent source-uninformative point channel if separately charged, not an additional source-dependent reference.

Fix the normalized positive actual incident cubic target \(a(s)=s^3/10\), \(\int_1^3 qa=1\), and its true selected central covariance \(\Sigma_a(\mu)\). The true class is the **union** over positive affine conditional source laws:
\[
 \mathcal C_\varepsilon=
 \big\{\mu_s\text{ actual unit positive compact}:\exists\tilde\mu\in\mathcal P_1,\
     \int q(s)D_{\rm TV}(\mu_s,\tilde\mu_s)ds\le\varepsilon\big\},\quad
 \mathcal P_1=\{\tilde\mu_s=\nu_0+s\nu_1
   \text{ actual unit nonnegative on the same compact disk}\}.
\]
Here \(D_{\rm TV}\) is probability TV (half total variation difference). The coefficient measures can be signed. The approximating affine source is not given to the estimator, and the class includes all exactly tied unknown compact families \(\mu_s=\nu\) (\(\varepsilon=0\) subfamily). In particular it is not a neighborhood of a single fully known source whose finite-sample inference risk would be different. Require the admitted compact source class includes the fixed positive centered baseline and the small compact smooth perturbations used by the already reviewed exact ambiguity pair and near-quarter tied lower, with strict support/tensor reserve where relevant; no narrower individually radial, known fixed source, uniform infinite-order spectral/spatial cap, or distinct-required component condition.

For the true n-incident experiment define \(\mathcal R^*_{\rm causal}(n,\varepsilon)\) as the infimum over the allowed bounded causal pose policies and estimators of worst-case covariance operator-norm RMSE \(\sup_{\mu\in\mathcal C_\varepsilon}(E_\mu\|\hat\Sigma-\Sigma_a(\mu)\|_{\rm op}^2)^{1/2}\). Define \(\mathcal R^*_{\rm iid}\) for the supplied uniform iid pose design on the fixed fitting square. Every such iid design is an allowed causal policy if both use the same allowed D; otherwise read the two experiment statements separately. No \(\varepsilon\)-dependent change of aperture/OTF or external calibration is included.

**Combined conditional theorem.** For sufficiently small \(0\le\varepsilon\le\varepsilon_0\) and sufficiently large \(n\), constants depend only on the stated fixed model/reserve,
\[
 \max\{c_0\varepsilon,\ c_1 n^{-1/4}\exp[-C_1\log n/\log\log n]\}
 \ \le\ \mathcal R_{\rm causal}^*(n,\varepsilon)
 \ \le\ \mathcal R_{\rm iid}^*(n,\varepsilon)
 \ \le\ C_2\varepsilon+C_3\exp[-c_3\log n/\log\log n].
\tag{1}
\]
The \(\varepsilon\) lower is conditional on independent acceptance of SCIENCE_HARD_ANNULUS_APPROXIMATE_AFFINE_PRIOR_EXACT_LINEAR_CUBIC_RADIUS.md, not a substitute for that audit. The tied finite lower and broad-row stochastic upper are the already separately accepted actual-incidence theorems. This sandwiches the true finite-risk problem but does not establish a matched joint minimax rate or optimum.

## 2. Deterministic exact-law lower persists for all actual counts

The fixed robust exact-law theorem cited above embeds one broad strict-overlap actual cubic spin null \(v_s\) into the \(\varepsilon\)-TV neighborhood of a single fixed centered tied radial baseline p. Specifically with \(C_v=(1/2)\int q\|v_s\|_1>0\), \(J=\int a f_0>0\) its actual cubic target coefficient, the two worlds \(p\pm(\varepsilon/C_v)v_s\) are genuine nonnegative unit centered compact conditional families for \(0<\varepsilon\le\varepsilon_0\). Both are at exactly source probability-TV distance \(\varepsilon\) from p and therefore belong to the union \(\mathcal C_\varepsilon\). Their full actual optical intensity equals p's at every real pose, so their true conditional H/M law matches at every action, not just approximately or within a finite FOV. Their selected true covariance difference is \(4J\varepsilon/C_v\,\operatorname{diag}(1,-1)\), with common center and trace.

For any shared causal policy, induction on equal actual same-history outcome kernels yields the same distribution of the entire logged finite-n transcript under the two worlds. An independent source-uninformative same-law reference preserves equality. Thus any covariance estimate has the same output distribution in the two worlds. Triangle inequality in the L² norm of that common output law gives maximum pair RMSE at least half the operator-norm target separation. Hence the finite-n risk is at least \(2J\varepsilon/C_v\) for every n, independently of whether covariance moments might otherwise be estimated accurately. This is the true deterministic **prior approximation ambiguity floor**, not error from a finite photon sample. It vanishes at exact affine restriction \(\varepsilon=0\). No analogous nonzero lower is asserted for an already broadly identifiable target weight at this geometry.

## 3. A separate audited finite-count lower from the tied unknown spatial source submodel

Use the dual-reviewed exact donor optics_hard_annulus_known_rank_two_tied_component_effective_OTF_actual_adaptive_quarter_lower_20261223.md, with its independent mathematics/physical scope audits (mathematical locator optics_hard_annulus_known_rank_two_tied_component_effective_OTF_actual_adaptive_quarter_lower_independent_redteam_audit_20261223.md). That donor explicitly realizes hard pairs in the fixed known two-component class via its allowed tied subfamily. **The applicability here is precisely inclusion of every such tied actual source in the unknown affine union class**, not a generic transfer of a monochromatic lower to a broadband unknown source.

In a tied world \(\mu_s=\nu\) for all s. The true effective known stationary normalized intensity \(\bar P=\int_1^3P_{\rho,s}q(ds)\) and optical transfer \(\bar H(k)=\int_1^3H_\rho(s|k|)q(ds)\) are exactly the actual ordinary integrated kernels of the source law. This is no averaged complex pupil. Each normalized hard-annulus autocorrelation is nonnegative real even, bounded by one and compactly supported. The known effective \(\bar H\) is therefore nonnegative, real even, bounded on fixed disk \(|k|\le1\), continuous, \(\bar H(0)=1\), with fixed central positive floor. The actual unit-square aperture sinc is positive on that disk. Compact bounded optical Fourier support yields a real-analytic nonnegative nonzero intensity; at the fixed admitted baseline convolved source, HIT and true MISS have positive floors on any fixed compact allowed pose closure. The donor checked all these assumptions for this specific q, rho, and unit mask rather than positing an effective clear pupil.

The audited construction for every sufficiently large integer M makes true positive tied source pairs \(p_*\pm t_M f_M\), same fixed support/strict reserve, both unit and centered, actual signed raw second perturbation \(\int xx^\top f_M=\operatorname{diag}(1/2,-1/2)\) and zero flux. Here \(t_M=\exp[-M\log M-CM]\) with fixed sufficiently large C, giving covariance difference \(t_M\operatorname{diag}(1,-1)\). The actual positive-OTF four-jet construction bounds the true HIT probability difference on all allowed real poses by \(C'\exp[-2M\log M]\), MISS difference its negative. Every normalized selected target has the same source law \(\nu\) in a tied world, hence these are also the actual cubic selected covariance pairs. No source profile varies in color.

The actual Bernoulli positive floors and the same-history causal chain give total true transcript KL \(\le C'' n\exp[-4M\log M]\) for every allowed bounded causal policy. Choose the least sufficiently large integer \(M\) with \(4M\log M\ge\log(C_0 n)\) for fixed C_0 large enough to keep KL a fixed small constant. Then \(M\log M=(\log n)/4+O(\log\log n)\) and \(M=O(\log n/\log\log n)\). The audited two-point testing bound gives covariance operator-norm RMSE at least
\[
 c_1 n^{-1/4}\exp[-C_1\log n/\log\log n] .
\]
The operator-norm contrast is of order \(t_M\) exactly, not a shear-only theorem needing an unproved parameter conversion. Even if physical common selected-isotropic shear is additionally imposed, the donor's own strict inverse-pullback reserve is required; our covariance problem does not invoke such a stronger source constraint.

Each tied family lies in the exact positive affine class, hence in every \(\mathcal C_\varepsilon\) including zero. This gives the second lower term independently of \(\varepsilon\), unlike an \(\varepsilon\)-neighborhood of a **single fully known** true tied profile, which might not contain these high-degree perturbations. Combining this and §2 takes the maximum of two distinct actual pairwise lower bounds over the same union prior; it neither adds different physical pairs into one bound nor implies a rate for a distinct-required-component model.

## 4. Actual broad-row iid upper plus the deterministic affine residual

Use the independently accepted broad actual iid \(1,s\) score theorem for the always-identified rows in both known pupils, recorded in SCIENCE_TWO_PUPILS_ALWAYS_ROWS_ACTUAL_UNTAGGED_SUBPOWER_RATES.md with its independent mathematical/physical audit. The corresponding explicit hard-annulus formulas appear in optics_hard_annulus_known_two_component_fixed_fraction_actual_iid_direct_moment_score_upper_20261223.md §§2–4, but here use the **broad actual row scores**, not its known-component decoder or any inference that actual morphology lies exactly in that named mixture. The parent archival review qualifies precisely the broad source use of these score proofs. Required assumptions here: supplied fixed known hard annulus/q/unit aperture/zero shift, all actual conditional probabilities compact with common radius R and unit mass, independent fresh true incidents at logged iid uniform poses in the fixed nonempty bounded real fitting square. No analytic-in-color, radial, separable or exact affine condition is used for the raw row estimation. Common Fourier bandwidth, bounded true raw field and guarded central signed germs suffice for that estimator theorem.

For clarity the actual normalized central hard-annulus germs on a real ray of unit direction \(v\) have
\[
 G_0(t)=(F^+(t)+F^-(t))/2,\quad
 J_o(t)=(F^+(t)-F^-(t))/2=c_1tG_1(t)+c_3 t^3G_3(t)+O(t^5),
\]
with \(c_1=-8/\pi,\ c_3=8/(3\pi),\ G_j(t)=\int q(s)s^j\Phi_s(tv)ds\) and \(G_3(0)=10\) known **for every actual unit conditional source family**, even off-affine. The required physical rows are the \(1,s\)-weighted true first and raw second moments:
\[
 R^{(1)}_{0,v}=\Re(iG_0'(0)),\ R^{(2)}_{0,v}=-\Re G_0''(0),\quad
 R^{(1)}_{1,v}=\Re(iJ_o''(0)/(2c_1)),\quad
 R^{(2)}_{1,v}=\Re[-J_o'''(0)/(3c_1)+2c_3G_3(0)/c_1].
\]
Their actual iid direct-score estimates use one true-incidence H/M record with log poses and bounded Legendre score basis on the real fitting square, guarded real-frequency evaluation and exact signed-germ interpolation. The qualified theorem directly controls those *raw moment score estimators*, not a raw-patch-sup-to-branch Lipschitz bound. For fixed degree J sufficiently large their uniform RMSE over the broad compact actual source class is bounded by
\[
 E_J\le C e^{-cJ}+
          C\exp[J\log(J+1)+C'J]/\sqrt n .
\]
In this statement constants depend on fixed optics, support, mask and pose square; finitely many directions produce true first vectors and raw second tensors with fixed norm factors. Correlation of different inferred rows is allowed (all reused records). Choosing a fixed \(0<\zeta<1/2\) and \(J=\lfloor \zeta\log n/\log\log n\rfloor\) gives a sufficient common subpower order
\(E(n)\le C_3'\exp[-c_3'\log n/\log\log n]\) for large n. We take \(E(n)\) large enough to bound the Euclidean RMSE of both mean-vector row estimates and operator-norm RMSE of both symmetric tensor row estimates (operator norm \(\le\) Frobenius norm). This is the actual admitted-count iid upper, not a virtual Fourier observation or statistical claim for arbitrary adaptive policies.

Now use exactly these actual row estimates \(\widehat R_0^{(j)},\widehat R_1^{(j)}\), \(j=1,2\), in the robust target residual estimator. Since \(a(s)=s^3/10\), \(E_q[s]=2,E_q[s^2]=13/3,E_q[as]=121/50\), the unique affine reconstruction coefficients are
\[
 \lambda_0=-38/25,\qquad \lambda_1=63/50,\qquad
 \|b\|_\infty=\|a-\lambda_0-\lambda_1s\|_\infty=11/25,\quad
 |\lambda_0|+|\lambda_1|=139/50
\]
as in the exact robust-radius proof. Every approximating affine source has zero moment row against residual weight b; no need to know which such approximation realizes (or nearly realizes) \(\varepsilon\). For each actual \(\mu\in\mathcal C_\varepsilon\), its true deviation from the affine combination of its own actual \(1,s\) moment rows is at most \(2R(11/25)\varepsilon\) for the mean, \(R^2(11/25)\varepsilon\) for the raw second tensor, by the actual source probability-TV certificate and compact moment-test ranges. Thus with \(\hat m_{\rm raw}=\lambda_0\widehat R_0^{(1)}+\lambda_1\widehat R_1^{(1)}\) and \(\widehat Q=\lambda_0\widehat R_0^{(2)}+\lambda_1\widehat R_1^{(2)}\), Minkowski yields
\[
 \|\hat m_{\rm raw}-m\|_{L^2}\le (139/50)E(n)+2R(11/25)\varepsilon,\quad
 \|\widehat Q-Q\|_{L^2}\le (139/50)E(n)+R^2(11/25)\varepsilon .
\]
These are true broad moment-estimation errors plus deterministic **target** residuals. They are not a finite-n ideal-polynomial distribution comparison followed by an \(n\varepsilon\) transcript TV penalty.

Project the estimated mean onto the R ball, obtaining \(\hat m\) whose distance to the true contained m can only decrease. Report \(\widehat\Sigma=\widehat Q-\hat m\hat m^\top\) (or if desired separately choose a projection with a compatible validated norm). Compact mean recentering gives
\[
 \left(E_\mu\|\widehat\Sigma-\Sigma_a(\mu)\|_{\rm op}^2\right)^{1/2}
 \le (1+2R)(139/50)\,E(n)+(11/5)R^2\varepsilon
\tag{8}
\]
uniformly over the union actual approximate prior, by triangle and \(\|\hat m \hat m^\top-mm^\top\|_{\rm op}\le2R\|\hat m-m\|_2\). This gives the last inequality of (1) for the fixed iid policy. The middle inequality follows because this iid policy is an allowed member of the bounded causal policy class as specified in §1.

## 5. Interpretation and boundaries

For fixed small \(\varepsilon>0\), the deterministic exact alias sets an irreducible order-\(\varepsilon\) risk as \(n\to\infty\), and (8) approaches that order. At \(\varepsilon=0\), or in a joint limit where \(\varepsilon\) shrinks with n, the variance/continuation gap between the tied near-quarter lower and the broad direct-row subpower upper is not closed. We do not assert a sharp joint minimax rate or crossing dose. A faster algebraic estimator for the particular **known named** two-component fractions h=s/4 may exploit more than the broad \(1,s\) rows; no such improvement is transferred to unknown-affine or off-span approximate actual conditional sources. Our union class includes that known-h model and its tied subfamily, but is not equivalent to known named components or unknown arbitrary nonlinear fractions. The actual polynomial conditional law at \(\varepsilon=0\) is identified even when named affine components are nonunique; the positive \(\varepsilon\) ambiguity is of the real conditional family and true cubic covariance, not only decomposition gauge.

This combines exact lower and existing actual row estimation without assuming small raw-image errors yield small analytic branch values. It does not certify the source TV approximation from data, or handle unknown true q/PSF/fractions not in the stated class, unbounded poses, extra source labels, hidden correlation, upstream throughput, physical instrument calibration, hardware or any practical photon threshold. All optical states and error/positive reserve scopes are fixed, and the lower small-\(\varepsilon\) amplitude is tied to the actual admitted baseline reserve.
