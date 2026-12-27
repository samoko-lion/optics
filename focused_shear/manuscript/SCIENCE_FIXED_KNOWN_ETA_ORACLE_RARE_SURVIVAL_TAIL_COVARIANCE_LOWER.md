# A quantitative survival-tail covariance lower even with a full incident-color survivor oracle

**Archive v115 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below is retained as proof provenance.**

**New symbolic two-point lower candidate, independent math/physical scope review requested.** This makes the survival uniform-integrability necessity quantitative in a fixed known scalar-efficiency model with broad independently variable positive compact conditional sources. It bounds the target error for any true-incidence-capped observation protocol that can be simulated from the much stronger hypothetical incident-color, survival-flag and surviving-preoptical-position record. It is an exact no-surviving-band two-point lower; no matching rate, sufficiency from uniform integrability, real device or numerical execution.

## 1. Fixed known survival experiment and normalized target family

Let ν be the fixed normalized true incident spectral probability (arbitrary standard Borel color coordinate, e.g. known density q on a compact positive band). Known measurable scalar efficiency \(0\le\eta(s)\le1\), fixed across worlds and protocols. Each true fresh incidence draws a color \(S\sim\nu\); independently of source morphology conditional on S, its physical survival indicator \(L\sim{\rm Bernoulli}(\eta(S))\). If survived, the photon has preoptical spatial source coordinate \(X\sim\mu_S\), the actual conditional unit spatial source probability. Equivalently draw X at every opportunity but only survivors' X can ever be seen. All draws fresh independent across true opportunities. Define the fixed survival subprobability measure
\[
\lambda(B)=\int_B \eta(s)\,d\nu(s).
\]
This is **prewindow survival**, not captured or tagged HIT mass. The actual optical square, known kernel, wavelength tags, pose/decision strategy are allowed any common downstream processing of the survived photons that has no independent source information from failed ones; fixed known efficiency η is not redesigned by the protocol.

For a known nonnegative normalized target weight \(\tau(s)\), ∫τ dν=1, selected true preoptical source aggregate \(\mu_\tau=\int\tau(s)\mu_s\,d\nu(s)\). Target G may be its central covariance (Frobenius norm) or trace-normalized covariance spin \(e_1(\Sigma)=(\Sigma_{11}-\Sigma_{22})/\operatorname{tr}\Sigma\) with positive trace. For each measurable spectral set B, true selected mass \(\beta_\tau(B)=\int_B\tau\,d\nu\in[0,1]\) need not be comparable to survival mass. τ supplied to the estimator/design; we are bounding uniform over a given family of such known targets if needed. No arbitrary signed probability covariance.

Oracle idealization: at **every paid true incident** it records actual S and survival flag L, including failed ones; for L=1 additionally reveals exact preoptical X (stronger than surviving optical positions or any finite square/tag outcomes). No X of failed photons. A fixed calibrated optical/noise/mark protocol with actual pose choices can be simulated as common randomized processing of this oracle; thus information lower for this stronger oracle also applies to downstream protocols, including common causal/adaptive policies using at most n opportunities. No additional independently morphology-revealing observations or efficiency-changing design allowed. This is a hypothetical mathematical comparison, not proposed hardware.

## 2. A fixed spatial positive reserve pair localized only in B

Use a broad source class admitting any independently measurable per-color unit probability on one compact spatial support and a common centered radial smooth positive baseline reserve, so in particular the following ordinary spin submodel. Choose a fixed even radial unit density p_* compact, strictly positive on a smaller fixed disk. Choose fixed smooth even unit bump χ within that disk with compact support, \(T_x=\partial_1^2-\partial_2^2\). Pick one fixed ε>0 small enough that \(p_* \pm\epsilon T_x\chi\) remain genuine nonnegative compact unit densities, positive reserve still present, e.g. use a known strict lower floor and derivative sup. This choice independent of B, target, n. Their conditional means 0, and covariance tensors differ from baseline \(\Sigma_*= \sigma_*^2 I\) by \(\pm 2\epsilon\,\mathrm{diag}(1,-1)\) by compact integration by parts; trace \(T_*=\operatorname{tr}\Sigma_*>0\) unchanged, positivity support ensures tensors positive definite. No new optical adjoint null required: the lower will be from no surviving photons in B, not exact law equality at all poses on B.

For any measurable B set actual conditional source worlds
\[
\mu_s^\pm =
\begin{cases}
p_*\pm\epsilon T_x\chi,&s\in B,\\
p_*,&s\notin B.
\end{cases}
\]
These are admitted measurable compact positive unit laws, known same ν,η, unchanged everything outside B. Color-dependent indicator permitted by broad prior; no transfer to prescribed spectral smoothness, tying/radial conditional-shape priors excluding this spin pair, or fixed intrinsic shear constraints. True target aggregate centered at0 with covariance
\[
\Sigma_{\tau,\pm}=\Sigma_*\pm 2\epsilon\beta_\tau(B)\operatorname{diag}(1,-1).
\tag{1}
\]
Thus pair gap in raw covariance Frobenius = \(4\sqrt2\epsilon\,\beta_\tau(B)\). Pair gap in scalar trace-normalized spin is \(\Delta_e=(8\epsilon/T_*)\beta_\tau(B)\). These linear factors use common trace/center, so no nonlinear covariance centering loophole. Optional physical shear needs separate target-specific intrinsic isotropy and allowed pullback reserve; here covariance only.

## 3. Exact fixed-tail two-point gap versus n true opportunities

Consider n oracle records, with common ν/η draws in both worlds. Let
\[
E_B=\{\text{none among the first $n$ true opportunities both survives and has }S\in B\}.
\]
Each fresh trial event of a survived B color has probability λ(B), independent across opportunities, so
\[
\Pr_\pm(E_B)=(1-\lambda(B))^n.
\tag{2}
\]
This uses actual true n, not expected observed HIT count, not independent samples conditional on being detected. Importantly oracle sees all incident colors including B failures, but those colors and failure flags have identical joint laws in both worlds; failed spatial coordinates remain unobserved.

Conditioned on E_B, every revealed surviving X is from outside B and has exactly same conditional law in both worlds. The entire oracle conditional law (incident colors, survival flags, revealed positions and any common randomization) is identical. Formally couple common (S,L) sequences; on every L=1 outside B choose same X, only surviving B coordinates may differ. On E_B all oracle records equal. Thus oracle two-world measures share identical conditional submeasure of mass p0=(1−λ(B))^n (E_B is actually oracle-measurable). Any downstream common randomized process retains a common submeasure of at least this mass. A policy using at most n true opportunities, even adapting poses or stopping to actual observations, can be simulated from all n presampled oracle opportunities and common random decisions; when E_B holds, complete actual transcripts likewise identical. No free repeated incidence and no additional assumptions on actual optical probabilities needed.

For any estimator \(\widehat\theta\) of target θ in a real Hilbert space (scalar spin or Frobenius covariance tensor), the worst two-world squared error has
\[
\max_\pm \mathbb E_\pm\|\widehat\theta-\theta_\pm\|^2
\ge\tfrac12(\mathbb E_+\|\widehat\theta-\theta_+\|^2+
                  \mathbb E_-\|\widehat\theta-\theta_-\|^2)
\ge\frac{\|\theta_+-\theta_-\|^2}{4}\,p_0 .
\tag{3}
\]
Last inequality integrate only the common conditional submeasure: for any value a, average two squared distances equals \(\|a-(\theta_++\theta_-)/2\|^2+\|\theta_+-\theta_-\|^2/4\). No test error approximation. This works for randomized estimator as common processing. Consequently actual worst RMSE lower
\[
\boxed{\quad R_n(\tau;B)\ \ge\ \frac{4\epsilon}{T_*}\,\beta_\tau(B)(1-\lambda(B))^{n/2}
                 \quad \text{for scalar trace-normalized spin},\quad}
\tag{4}
\]
and for raw covariance Frobenius same expression with prefactor \(2\sqrt2\epsilon\). These constants independent B,τ,n in admitted broad class. The lower is for actual any n-capped protocol even if full oracle given; actual finite-square law, spectral tags or any processing can only lose information.

This is sharp **as the no-surviving-band contribution**: on E_B the conditional midpoint is optimal two-point decision, squared error precisely gap²/4. The still stronger purely hypothetical relaxation that reveals true world whenever \(E_B^c\) occurs has exact two-point risk (3) achieved by midpoint on E_B and correct target otherwise. Actual oracle may carry incomplete distinction even on \(E_B^c\) for these positive overlapping sources, so (4) is not claimed exact actual minimax risk, lower exponent optimality, or realistic resource threshold. If λ(B)=0 and βτ(B)>0, oracle laws actually equal for all n and genuine fixed target covariance ambiguity follows; if λ(B)=1 expression zero trivial for n≥1.

## 4. Uniform target-family survival UI necessity and quantitative tail envelope

For any family \(\mathcal T\) of normalized nonnegative known target weights, define survival-small-set modulus
\[
W_{\mathcal T}(\ell)=\sup_{\tau\in\mathcal T,\ B:\lambda(B)\le\ell}\beta_\tau(B),
\quad 0\le\ell\le1 .
\]
Because the broad positive compact source class includes localized pair for every B with the uniform fixed ε above, (4) gives for worst normalized-spin RMSE over this target family and source class, even allowing protocol/estimator to depend on each known τ,
\[
\inf_{\text{common allowed protocols/estimators}}\sup_{\tau\in\mathcal T,\ \mu}
{\rm RMSE}_{\tau,\mu}(n)
\ \ge\ \frac{4\epsilon}{T_*}\sup_{0\le\ell<1}
W_{\mathcal T}(\ell)(1-\ell)^{n/2}.
\tag{5}
\]
The supremum over B,τ need not attained; approximate arbitrarily, fixed constants. For raw covariance replace prefactor as above. In particular choose \(\ell=1/(2n)\) for n≥1. Bernoulli inequality \((1-\frac1{2n})^n\ge1-\frac12=1/2\) yields
\[
\boxed{\quad {\rm worst\ RMSE}(n)
\ \ge\ \frac{4\epsilon}{\sqrt2 T_*}\,
W_{\mathcal T}(1/(2n))\quad}
\tag{6}
\]
for normalized spin. Also along any prescribed sequence τ_n and sets B_n, if \(n\lambda(B_n)\) bounded while β_{τ_n}(B_n) stays bounded below, (4) prevents vanishing risk along that sequence (for n large, λ≤1/2 and log(1−λ)≥−2λ). This is a useful tail obstruction even when each fixed target separately identifiable.

If each target measure τ dν is absolutely continuous with respect to λ, let \(a_\tau=d(\tau\nu)/d\lambda=\tau/\eta\) λ-a.e. where η>0. Their λ integrals equal1. Standard uniform integrability of this nonnegative density family under finite λ is exactly \(W_{\mathcal T}(\ell)\to0\) as \(\ell\downarrow0\): if UI, split each \(\int_B a_\tau d\lambda\le M\lambda(B)+\int_{\{a_\tau>M\}}a_\tau d\lambda\); conversely \(\lambda(a_\tau>M)\le1/M\) implies every such tail mass ≤W_T(1/M), hence UI. If some target charges η=0 ν-positive set, βτ(B)>0 with λ(B)=0 and exact oracle ambiguity case already prevents consistency; keep separate rather than divide by zero.

Failure of survival UI for legitimate absolutely continuous target family ⇒ \(\lim_{\ell\downarrow0}W_T(\ell)>0\), and (6) gives nonvanishing uniform worst RMSE even under the hypothetical full incident-color survivor oracle. Equivalently for specific τ tail \(B_v=\{a_\tau>v\}\), fixed true mass βτ(B_v)=∫_{a>v}a dλ and λ(B_v)≤1/v, so (4) lower at least prefactor × that tail mass × \((1-1/v)^{n/2}\) for v>1. Tail dependence quantitative, uses survival measure not count of realized selected HITs. No uniform-integrability sufficiency for actual optical recovery is asserted: finite noisy optical inverse conditioning, other source restrictions, available tag laws and target-specific observable spans remain separate. No broad minimax optimal rate or hardware/physical design, no data or computation.

Independent audit requested for actual oracle domination scope, spectral λ/target mass normalization, fixed positive spin submodel, n-opportunity common-submeasure probability, squared risk sharp no-event coefficient, uniform-family/sequence quantifiers and UI equivalence.
