# Approximate actual polynomial color morphology: TV discrepancy and qualified observation/target uncertainty transfer

**Archival status:** independent mathematical and physical-scope PASS. Deterministic source-side mismatch and qualified existing-count guarantee transfer only; no raw-to-branch stable inversion or inferred true source proximity.

**Author deterministic and elementary finite-law corollary, independent review required.** Use only the accepted exact source-polynomial rank geometries. Separate raw physical law approximation, true target error, actual direct moment-row transfer, and qualified inferred branch-row error. No raw-image-to-analytic-branch Lipschitz claim, arbitrary unknown fraction rank, optical dose recommendation, or new numerical work.

## 1. Positive actual law and a certified nearby positive polynomial law

Use one of the known calibrated hard-annular exact models already accepted: actual conditional \(P_1\) (unknown affine fraction class, direct \(1,s\) moment rows in known hard annulus), \(P_2\) for \(\rho=1/2,[1,3],q=1/2\) overlap/cross-contact geometry, or \(P_3\) for \(\rho=2/5,[1,3],q=1/2\) overlap geometry. The \(P_2,P_3\) full component/conditional identification there used the respective actual noncentral branch rank matrices, not three/four direct DC moment rows. Fixed known optical transfer, known true normalized incident q, unit efficiency, zero chromatic phase, same registered coordinates. The observation experiment is ordinary actual square HIT and true complement MISS per true incident opportunity.

Let the actual color-conditional spatial probabilities \(\mu_s\) be measurable, nonnegative and unit in a common known radius-\(R\) compact disk, not necessarily polynomial. Suppose a certified nearby **actual positive normalized** conditional family \(\tilde\mu_s=\sum_{j=0}^d s^j\tilde\nu_j\) in the relevant admitted polynomial class has the same compact bound. The coefficient measures may be finite signed (appropriate known-span representation), but the whole \(\tilde\mu_s\) is a legal unit nonnegative conditional law. A closeness certificate means a real source-side bound
\[
 \varepsilon=\int q(s)D_{\rm TV}(\mu_s,\tilde\mu_s)\,ds,\qquad
 D_{\rm TV}(P,Q)=\sup_E|P(E)-Q(E)|=\tfrac12\|P-Q\|_{\rm TV,total}.
\tag{1}
\]
Use this probability TV convention throughout. The optical model/calibration and q are the same in both worlds, not parameters inferred from the data. No inference of (1) from small observed optical discrepancy is made.

For a known nonnegative target weight \(a\), normalized \(\int qa=1\), define its separate source-side target debit
\[
 \varepsilon_a=\int q a\,D_{\rm TV}(\mu_s,\tilde\mu_s).
\tag{2}
\]
For \(\|a\|_\infty<\infty\), \(\varepsilon_a\le\|a\|_\infty\varepsilon\); for a possibly unbounded integrable \(a\), \(\varepsilon_a\le T\varepsilon+\int_{\{a>T\}}qa\) for every positive \(T\), since probability TV is at most 1. Thus a fixed integrable target has a vanishing debit under source TV convergence, but a different highly weighted target need not have the same numeric error. Normalize a target of known nonzero mass first. Signed raw target rows require their absolute-weight debit, not a covariance interpretation.

## 2. Deterministic actual optical and target discrepancy

For any one translated actual square pose \(z\), its conditional hit kernel given s and true source position x is \(h_{s,z}(x)=\int_{Q_z}P_s(y-x)dy\in[0,1]\), where \(P_s\) is the normalized physical PSF. This is a genuine Markov kernel. Hence
\[
 |p_\mu(z)-p_{\tilde\mu}(z)|
 \le\int q(s) D_{\rm TV}(\mu_s,\tilde\mu_s)ds=\varepsilon .
\tag{3}
\]
The same bound holds for the true MISS difference. The complete full ordinary physical optical output probability measures also differ in probability TV at most \(\varepsilon\), by applying each convolution Markov kernel and integrating in s. This makes (3) uniform over all actual poses. It does not assert any rowwise analytic continuation sensitivity to an optical sup error.

Likewise the two normalized selected true spatial probabilities \(\mu_a=\int qa\mu_s ds\), \(\tilde\mu_a=\int qa\tilde\mu_s ds\) have \(D_{\rm TV}\le\varepsilon_a\), are unit nonnegative and supported in the same R ball. For each unit direction \(v\), the linear test \(v\cdot x\) has range length \(2R\), the quadratic test \((v\cdot x)^2\) has range length \(R^2\). Thus their true selected mean difference norm is \(\le2R\varepsilon_a\) and their raw second tensor difference in symmetric matrix operator norm \(\le R^2\varepsilon_a\). These follow from the bound on a real test's expectation difference by its range length times probability TV, then take supremum over directions.

There is a useful direct covariance bound, even without known or equal true centers:
\[
 \|\Sigma(\mu_a)-\Sigma(\tilde\mu_a)\|_{\rm op}\le4R^2\varepsilon_a .
\tag{4}
\]
For a proof, the directional central variance of any such law is the minimum of \(E[(v\cdot X-m)^2]\) over real m, attained at its own mean in \([-R,R]\). Use the other law's minimizing m as a candidate: the squared test then ranges from zero to at most \(4R^2\), and the directional variance difference in each sign is at most \(4R^2\varepsilon_a\). Taking the supremum of absolute directional quadratic forms gives (4). This avoids assuming any component centroid equality or falsely comparing uncentered tensors. A signed raw target instead uses its corresponding absolute-weight TV debit; no signed covariance is claimed. If physical normalized shear is the final estimand, an additional selected positive tensor margin, the stipulated intrinsic aggregate isotropy and the explicit covariance-to-shear modulus are needed; (4) by itself is a covariance bound.

## 3. Transfer an independently valid finite-count confidence region by actual probability-law coupling

Suppose an existing estimator/procedure for the **actual polynomial-source incidence experiment** has a valid finite-\(n\) confidence guarantee for \(\Sigma(\tilde\mu_a)\), say radius b at miscoverage \(\alpha\). We do not create such a guarantee by this theorem, and do not infer one for noncentral branch models merely from exact identifiability. Here n is the actual number of science incident opportunities in the covered experiment (fixed finite cap also suffices), observing true HIT/MISS at known poses; if poses are selected adaptively use the same policy and same recorded true count history in both worlds. Conditional source photons are fresh independent incidences under the held source model. Any auxiliary source-independent same-law reference can be coupled identically; if referring to a total cap across arms, using that cap in place of n is conservative.

For any common pose the one-incident true mark law differs in probability TV by at most \(\varepsilon\) from (3). At each step when the prior recorded histories agree, a common realization of the policy selects identical next poses and a maximal coupling matches the conditional true marks with probability at least \(1-\varepsilon\). Inducting gives the complete transcript bound
\[
 D_{\rm TV}(\mathcal L_\mu(\mathsf{record}),\mathcal L_{\tilde\mu}(\mathsf{record}))
 \le \delta_n:=1-(1-\varepsilon)^n\le \min(1,n\varepsilon).
\tag{5}
\]
This applies to fixed iid designs, fixed nonidentical designs, and adaptive policies within the stated actual conditional mark model. It is not an independent-photon claim for an unmodeled shared latent physical frame or uncontrolled external calibration channel.

The same estimator evaluated on the actual record therefore obeys
\[
 P_\mu\big[\|\widehat\Sigma-\Sigma(\mu_a)\|_{\rm op}
                \le b+4R^2\varepsilon_a\big]
 \ \ge\ \max(0,1-\alpha-\delta_n).
\tag{6}
\]
Indeed the ideal confidence event transfers with probability loss at most \(\delta_n\), and (4) is a deterministic target shift. More generally enlarge a valid ideal confidence set by the norm ball of radius \(4R^2\varepsilon_a\); the same miscoverage loss applies. If a squared-loss guarantee is supplied instead and the estimator's distance from the ideal covariance is uniformly bounded by \(B_{\rm loss}\) on all transcripts, probability TV gives
\[
 {\rm RMSE}_\mu(\widehat\Sigma,\Sigma(\mu_a))
 \le\sqrt{r_{\rm ideal}^2+B_{\rm loss}^2\delta_n}+4R^2\varepsilon_a .
\]
No such risk transfer for unbounded loss without a moment/bounding guard. The generic confidence transfer (6) can be very weak for large \(n\varepsilon\); it establishes no stability or realistic-dose guarantee for the approximation class.

## 4. Sharper deterministic use of directly justified actual moment-row guards

In models where a finite list of actual raw moment rows against known weights \(\kappa_r(s)\) is available by the accepted optical proof, one can account for approximation directly at the target, without the transcript penalty if valid row confidence bounds for the **actual** source class are separately available.

For the actual \(P_1\) affine-measure model, the rows \(1,s\) are justified from actual central signed germs for the **broad** hard-annular source class, not just the affine class. Let their actual true moments be \(R_r^{(j)}\), \(j=1,2\), with supplied estimates \(\hat R_r^{(j)}\) and simultaneous qualified norm error radii \(\eta_{r,j}\). Pure optical flux corrections are known because both actual and approximating conditional probabilities have unit mass. Choose real target row coefficients \(\lambda_r\) such that
\[
 b_a(s):=a(s)-\sum_r\lambda_r\kappa_r(s),\qquad
 \int q(s)b_a(s)s^\ell ds=0\quad(0\le\ell\le1).
\tag{7}
\]
For \(1,s\) these two linear equations have invertible known moment matrix (determinant \({\rm Var}_q(s)>0\)). For instance uniform q on \([1,3]\) and normalized a gives \(\lambda_0=13-6m_a,\ \lambda_1=-6+3m_a,\ m_a=\int qa s\). The coefficients may have signs; this is an estimator identity, not positive photon routing. By (7), the approximating actual affine source contributes exactly zero to the residual target row. Therefore for the actual broad (approximately affine) source,
\[
 M_j^\mu(a)-\sum_r\lambda_r R_r^{(j)}
    =\int q(s)b_a(s)\,[M_j(\mu_s)-M_j(\tilde\mu_s)]ds .
\]
Let \(\varepsilon_{b_a}=\int q|b_a|D_{\rm TV}(\mu_s,\tilde\mu_s)\). The raw estimated target errors on the qualified row event satisfy
\[
 e_1=\sum_r|\lambda_r|\eta_{r,1}+2R\varepsilon_{b_a},\qquad
 e_2=\sum_r|\lambda_r|\eta_{r,2}+R^2\varepsilon_{b_a}.
\tag{8}
\]
For the mean estimate project onto the known radius-R ball; the true mean lies there and projection is nonexpansive, so its error remains \(\le e_1\). The estimated central covariance error is at most \(e_2+2R e_1\). This sharper residual-weight result is conditional on actual row-error radii valid for the broad true family; an ideal polynomial-only finite-count row guarantee does not automatically remain valid under misspecification (then use §3). If some other verified geometry has direct raw rows with an invertible target coefficient matrix on \(P_d\), the same residual proof applies with \(\ell=0,\dots,d\) in (7). In particular the fixed separated-clear rank-three alternative has \(1,s,s^3\) raw rows, but those do **not** identify \(P_2/P_3\) raw tensors by this same inversion in the accepted overlapping models. Do not silently use unknown high moments as directly supplied rows.

## 5. Noncentral branch rows: approximation bound from the source TV certificate, and qualified inferred-value errors only

For the actual rank-three/four overlap branch systems in the fixed \(P_2/P_3\) models, choose a fixed compact real interval \(I=[t_a,t_b]\), \(0<t_a<t_b\), strictly inside the independently witnessed full-rank physical branch-row interval. Known optical row kernels \(K_r(t,s)\) give the **inferred** row values for any actual independent compact profile family by the established signed-germ/branch identities:
\[
 Y^\mu_r(t,e)=\int q(s)K_r(t,s)\Phi^\mu_s(t,e)ds,\qquad
 \Phi_s(t,e)=\int e^{-it e\cdot x}\mu_s(dx).
\]
This representation holds for the actual compact true family, without a polynomial assumption. The rows are consequences of exact known ordinary optical fields, including appropriate continued boundary values for the rank-four system, not independently measured channels. If one row was divided by a known positive correction-strip mass, keep its positive lower bound on this same closed interval and the resulting actual bounded \(K_r\) in the following guard.

By (1) and bounded unit-modulus characteristic test, for every real t and unit ray \(e\),
\[
 |\Phi^\mu_s(t,e)-\Phi^{\tilde\mu}_s(t,e)|\le2D_{\rm TV}(\mu_s,\tilde\mu_s).
\]
Thus the true inferred branch-value difference is bounded by the **source-side** weighted debit
\[
 E_I=2\sup_{t\in I}\max_r \int q(s)|K_r(t,s)|D_{\rm TV}(\mu_s,\tilde\mu_s)ds
\quad (\le2\sup_{t,r,s}|K_r(t,s)|\,\varepsilon \text{ if that sup is finite}).
\tag{9}
\]
All kernels are fixed by the known optical model, not by an unknown mixture. This does **not** derive a bound for analytic branch continuation from the raw physical field sup error (3) alone. Both (3) and (9) separately follow from the stronger certified actual source discrepancy (1). In particular a noisy finite square acquisition does not directly produce an inferred \(Y_r\) with a controlled error in (9).

For the positive polynomial-law candidate fits, the known monomial coefficient matrix
\[
 \mathcal M_{rj}(t)=\int q(s)K_r(t,s)s^j ds,\qquad j=0,\ldots,d
\]
has the same full rank as the accepted earlier polynomial-basis mixture matrix by constant invertible basis change. Require a known fixed uniform left inverse \(L(t)\mathcal M(t)=I\) with guard \(\sup_{t\in I}\|L(t)\|_\infty\le\kappa_I<\infty\); a compact subinterval with continuous full rank gives existence, and an applied quantitative statement must supply the actual guard. If some row-recovery process supplies estimates \(\widehat Y\) with a qualified uniform bound \(\|\widehat Y-Y^\mu\|_\infty\le\eta_I\) on \(I\) and the rays used, choose any actual positive unit compact \(P_d\) conditional fit \(\hat\mu_s\) with inferred-row residual \(\|\mathcal M(t)\widehat\Psi(t,e)-\widehat Y(t,e)\|_\infty\le b_I\). Here \(\widehat\Psi\) are the Fourier transforms of its finite signed polynomial coefficient measures. This feasible-fit set is nonempty for \(b_I\ge\eta_I+E_I\), since the certified nearby \(\tilde\mu_s\) is then feasible. No claim of computational tractability; a numerical pointwise inverse need not itself define an actual compact positive fit.

For the coefficient Fourier transforms \(\widetilde\Psi\) of \(\tilde\mu_s\),
\[
 \|\widehat\Psi(t,e)-\widetilde\Psi(t,e)\|_{\max}
 \le D_I:=\kappa_I(b_I+\eta_I+E_I)
\tag{10}
\]
on the guarded interval and rays. Form the **selected true compact candidate probabilities**
\(\hat\mu_a=\int qa\,\hat\mu_s ds,\ \tilde\mu_a=\int qa\,\tilde\mu_s ds\).
Their actual characteristic-value difference on the interval is bounded by
\[
 d_a=D_I\sum_{j=0}^d\left|\int q(s)a(s)s^j ds\right|,
\tag{11}
\]
using the known polynomial target coefficients. No positivity of individual signed polynomial coordinate measures and no TV bound on them is necessary in the next step; both selected full laws are genuine unit positive probabilities with support radius R.

For completeness an elementary compact-target continuation modulus turns (11) into a conditional bound on target moments, as in the previously authored spectral-fraction guard. If \(f(t)=\Phi_{\hat\mu_a}(t,e)-\Phi_{\tilde\mu_a}(t,e)\), then \(|f^{(n)}(t)|\le2R^n\) on real t. On \(I=[t_a,t_b]\) its degree-N Taylor polynomial at zero has remainder at most \(\tau_N=2(Rt_b)^{N+1}/(N+1)!\), with \(N\ge j\) for \(j=1,2\). Interpolation of this Taylor polynomial at \(N+1\) equally spaced actual real argument nodes gives
\[
 |f^{(j)}(0)|\le K_{N,j}(d_a+\tau_N),\quad
 K_{N,j}=j!\binom Nj t_b^{N-j}
       \left(\frac{N}{t_b-t_a}\right)^N\frac{2^N}{N!}.
\tag{12}
\]
Indeed each Lagrange basis j-derivative at zero has numerator bound \(j!\binom Nj t_b^{N-j}\) and denominator \(((t_b-t_a)/N)^N i!(N-i)!\) at node i; sum the reciprocal factorials. This interpolation uses the analytic Taylor polynomial of a difference of **actual compact laws**, not differentiating an arbitrary pointwise nominal inverse. The infimum \(\omega_j(d)=\inf_{N\ge j}K_{N,j}(d+\tau_N)\) tends to zero with d: K grows at most exponential times a polynomial by factorial lower bound, whereas \(\tau_N\) decays superexponentially. This gives a deterministic conditional modulus, no good rate claimed. Uniform guard over all ray directions bounds means by \(\omega_1(d_a)\) and raw second tensors by \(\omega_2(d_a)\). If using only coordinate/diagonal rays, elementary factors \(\sqrt2,3\) respectively apply. Since both candidate selected laws are positive compact, their means lie inside radius R; the candidate-to-approximation covariance difference is at most \(\omega_2(d_a)+2R\omega_1(d_a)\) for the uniform-ray version. Add the actual target mismatch (4) to obtain
\[
 \|\Sigma(\hat\mu_a)-\Sigma(\mu_a)\|_{\rm op}
 \le \omega_2(d_a)+2R\omega_1(d_a)+4R^2\varepsilon_a .
\tag{13}
\]
If the qualified inferred-row error \(\eta_I\) is supplied on some finite-count confidence event, the same confidence transfers to (13) on that event; this is **conditional on the actual row-error guarantee**, not a finite-dose result from raw source TV or raw pose histograms alone. With exact fields and exact row recovery use \(\eta_I=0\); then (9) accounts for deterministic approximation error rather than analytic instability. There is no general claim that arbitrary polynomial posterior solutions can be recovered at feasible optical dose.

## 6. Precise scope

The result quantifies what follows if an independently certified actual source is close to an admitted positive compact polynomial conditional model in source weighted TV. In each fixed geometry this permits a direct actual-law discrepancy, target covariance debit, an elementary true transcript transfer of any already valid ideal finite-count confidence set, and sharper row-specific deterministic compensation if the actual row-error guard is separately justified. It does not establish such source closeness from a raw image, identify unknown fractions, replace branch continuation error by the raw sup difference, or supply a finite-count/stable reconstruction for the noncentral overlap ranks. All constants depend on their calibrated fixed interval, physical model, support and actual row-error/normalization guards. No instrument recommendation, extra observation or empirical dose claim.
