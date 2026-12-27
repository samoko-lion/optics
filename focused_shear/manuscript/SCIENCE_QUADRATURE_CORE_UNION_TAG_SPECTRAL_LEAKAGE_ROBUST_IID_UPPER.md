# Calibrated union-HIT leakage in the strict separated phase-core two-band optical recovery: deterministic and actual iid score robustness

**Archival status:** independently reviewed mathematical and physical scope PASS for the fixed separated phase-core union tag observation and stated source prior. Unequal mass sufficient guard not matched; calibrated leakage bound sufficient only, not an unavoidable floor.

**New analytic candidate for independent review.** Robust transfer of the independently audited fixed *physical* noncentral-collar score estimator for two separated comparable shrinking selected bands, under a supplied spectral calibration error of the one actual union HIT mask. This is a sufficient robustness/consistency statement for that fixed estimator, not an unavoidable calibration floor, unknown arbitrary-mask recovery, unequal-mass matched criterion, hardware or numerical/practical dose claim. Crucial distinction: actual leaking tag fields need not isolate B1 in the old collar, and robust error is charged through the fixed linear reconstruction instead.

## 1. Actual fixed optical state, true masses and tag error

Retain precisely the accepted single normalized quadrature-core pupil \(D_1+iD_{1/2}\), fixed positive reciprocal-cutoff band s in [1,4], q=1/3 normalized true admitted photon density, known zero chromatic displacement, unit declared admitted gain, same fixed registered square in pitch-one units, fixed nonempty bounded real fitting square \(D=p_0+[-b,b]^2\) and common compact spatial support radius R. The same physical conditional source probabilities \(\mu_s\) may vary arbitrarily measurably in s. No change between ideal and actual optical state, no additional latent spectral labels or reference. The two known disjoint selected measurable sets \(B_1\subset[1,5/4]\), \(B_2\subset[3,13/4]\) and known prewindow masses \(m_i=\int_{B_i}q>0,\ m=m_1+m_2\) are fixed per experiment. In shrinking sequence \(m_i\to0\), assume fixed comparability \(m_i/m\ge c_m>0\) only when giving uniform consistency. Each target is covariance of its true normalized source measure \(\nu_i=\int_{B_i}q\mu_s/m_i\), not a captured condition. Separate physical shear interpretation only with each stated selected intrinsic-isotropy and positive tensor/inverse-pullback reserve.

The ideal nominal mask is \(h_0(s)=1_{B_1\cup B_2}(s)\) conditional on a real square HIT. Actual calibrated selector \(h(s)\in[0,1]\) has independently supplied deterministic error
\[
 \int q(s)|h(s)-h_0(s)|\,ds\le\eta .
 \tag{1}
\]
All actual true incident opportunities yield one T (tagged HIT), O (other HIT), or M (true MISS). At any pose p their actual probabilities are
\[
 T_h(p)=\int qh J_s(p), \qquad O_h(p)=H(p)-T_h(p),\qquad M(p)=1-H(p),\qquad H=\int q J_s.
\]
Here \(J_s(p)\) is the genuine normalized color-dependent square capture probability in [0,1] under the current fixed source. The corresponding ideal theoretical union field for the **same** source is \(T_0(p)=\int q h_0 J_s=J_1+J_2\). It is not separately observed. Let \(\Delta T=T_h-T_0=\int q(h-h_0)J_s\). The ordinary field H and true MISS are common in this comparison. Since the actual true tag legal,
\[
 \sup_{p\in\mathbb R^2}|\Delta T(p)|\le\eta,\qquad 0\le T_h(p)\le \min(1,m+\eta).
 \tag{2}
\]
These are actual raw probability/field debits, not a target moment-weight identity. Leakage can add arbitrary s outside the nominal windows or lose some selected photons. In particular the actual T_h field need not be B1-only anywhere in the old positive collar. Exact signed branch arithmetic average for a *different* effective spectrum is not enough to recover the two desired individual target fields. Likewise the nominal group-level direct score Gram is singular for the union tag; none of this creates an invertible direct Gram or newly observed color.

## 2. Held linear collar score for the ideal comparator and conservative first transfer

The independently audited donor `optics_quadrature_core_union_HIT_tag_fixed_separated_two_shrinking_bands_linear_collar_moment_scores_and_comparable_mass_true_count_boundary_20261223.md` (math PASS same stem `_independent_math_audit_20261223.md`) established fixed geometry-only raw linear vectors \(\ell_{i,k,J}\) for each selected band i and directional moment order k=1,2 on the real total-degree-J Legendre coefficient vector. Its physical collar \(1/3<r<2/5\) isolates low B1 for \(T_0\) because all B1 clear branches active and all B2 extinct. It first uses windowed guarded real-node evaluations from actual ideal-union raw field coefficients; then two B1-only signed holomorphic germs propagated across a fixed finite chain with arithmetic average, and separate union central signed average, subtracting B1 for B2. We do **not** assume these optical isolation/holomorphic B1-only statements for \(T_h\).

Use those very same fixed vectors, not a fit chosen after observing leakage. For raw population coefficients \(c_0\) of \(T_0(p_0+x)\) in the probability-normalized fitting-square Legendre basis, their already established error in **unnormalized** true B_i moment
\[
 M_{i,k}=\int_{B_i}q(s)\,\mathbb E_s[(e\cdot X)^k]\,ds
\]
is
\[
 |\ell_{i,k,J}^\top c_0-M_{i,k}|\le C m e^{-cJ},\qquad
 \|\ell_{i,k,J}\|_2\le A_J=C\exp[J\log(J+1)+C'J].
 \tag{3}
\]
The population proof originally normalized by m; (3) restores the raw normalization. All weights depend only on fixed protected geometry and J, and all constants uniform over selected sets and conditional compact source class. No complex/virtual Fourier observations are acquired, no new collar selected from data.

Let \(c_h\) be population raw coefficients of \(T_h\). By orthogonal projection contraction and (2), \(\|c_h-c_0\|_2\le\eta\) on the fitting-square probability measure. A simple already sufficient bound on deterministic bias of continuing with the old score is therefore
\[
 |\ell^\top c_h-M_{i,k}|\le C m e^{-cJ}+A_J\eta .
 \tag{4}
\]
This makes no further claim about actual leaking field's collar behavior. The following refinement separates the leakage contribution using the known **physical signed kernel field** structure rather than merely arbitrary bounded fitting-square coefficient error.

## 3. Sharper leakage amplification for the same fixed collar algorithm, without extending the leaking field across an edge

The physical signed row difference in (1) has an additional global integral bound. For each s, normalized intensity and unit spatial source mass imply \(\int_{\mathbb R^2}J_s(p)\,d^2p=|Q|=1\) in pitch-one known square units, by integrating translations of the physical square over all real poses. Therefore Tonelli/triangle yields
\[
 \|\Delta T\|_{L^1(\mathbb R^2)}\le \int q|h-h_0|\int J_s\le\eta.
 \tag{5}
\]
A fixed different known aperture area is just a constant in this step, exactly canceled at nominal aperture division. This is a mathematical population field bound, not a larger observed real pose record. Fixed optical support gives compact Fourier bandwidth \(|k|\le1\) for \(\Delta T\); (5) bounds its real Fourier sup <=eta and fixed disk area gives Fourier L1 \(C\eta\). Consequently all real spatial factorial Taylor remainder bounds used by the audited expanding *proof-window* Legendre extrapolation apply to \(\Delta f(x)=\Delta T(p_0+x)\) with prefactor \(C\eta\). This does **not** need any local holomorphic frequency tube for the actual leaked field, which may have moving physical cutoffs crossing the collar.

More explicitly, the reviewed real-pose direct projection stages in `optics_annular_matching_tag_explicit_actual_iid_direct_legendre_adjoint_moment_score_upper_20261223.md` §§3–4 use the factorial real Taylor bound and orthogonal projection contraction on the fixed fitting square to get, for the chosen \(R_J=c_*J\) proof-ball radius,
\[
 \sup_{|x|\le R_J}|\Pi_J\Delta f(x)-\Delta f(x)|
 \le C\eta e^{-c'J}.
 \tag{6}
\]
Indeed Taylor remainder of the finite signed field scales directly with its Fourier L1 norm, and the projection/Taylor cancellation and total-degree basis growth constants are the same as audited. Alternatively split the signed spectral error \(q(h-h_0)\) into its positive/negative mass parts, apply the uniform real Taylor/projection input to each normalized positive part, and sum weighted by total mass <=eta. Neither argument asks to know those parts or observe them. This only invokes the audited *spatial* projection bound, before any fixed-frequency analytic-tube flat-top error lemma.

At the initial protected real Fourier nodes in the ideal collar algorithm, its actual linear node functional applied to a population coefficient vector c is the Fourier integral of the known compact flat-top window \(w_J(x)\Pi_J f(x)\), multiplied by known phase and aperture inverse at the given real node. The real window in the audited construction is product of interval indicators convolved with normalized boxes and scaled by \(R_J\): \(0\le w_J\le1\), support in \(|x|\le R_J\). The real aperture/phase factors have a fixed finite bound at all preselected central and noncentral nodes. Consequently the linear contribution from \(\Delta c=c_h-c_0\) to each initial raw node approximation is bounded by
\[
 \begin{split}
 |\text{node}_J(\Delta c)|&
 \le C\int |w_J\Pi_J\Delta f|
 \le C\|\Delta f\|_{L^1}+ C|\operatorname{supp}w_J|
                 \sup_{|x|\le R_J}|\Pi_J\Delta f-\Delta f|\\
 &\le C\eta+C R_J^2\eta e^{-c'J}\le C'\eta.
 \end{split} \tag{7}
\]
This is the key stronger deterministic perturbation bound. It uses the physically signed global field norm, not a raw arbitrary patch sup error alone. Crucially we bound the *linear node functional on the leaked difference*; we do not assert that it approximates a locally holomorphic actual collar germ, or even use a Fourier-window approximation error for the leaked field at its possibly clipped frequency nodes. The exact ideal comparator still has the previously proved protected analytic geometry. All windows and nodes remain those fixed before science; no extra actual measured poses.

The rest of the ideal optical score is a finite linear map of those real node values. In the audited B1 finite continuation chain each step with degree \(k_j=\lfloor\theta_j J\rfloor\), fixed \(\theta_j\) and finite fixed number of steps, has absolute Lagrange evaluation sum \(\le (4e)^{k_j}\) on its controlled target disk. When acting on the perturbation (7), this is a pure linear amplification bound: no analytic interpolation remainder or actual leaking branch identification is needed. The product over the finite fixed chain is at most \(e^{C_*J}\). A fixed final complex Cauchy circle bounds derivative orders one/two of the resulting polynomial's perturbation contribution by a constant times its disk sup. This is justified for that computed polynomial irrespective of whether the underlying leaked physical frequency profile is analytic there. Likewise the ideal union central signed interpolation has fixed degree proportional to J and exponential absolute basis-sum bound and fixed derivative circles. Arithmetic averages and B2 subtraction add only fixed factors. Therefore
\[
 |\ell_{i,k,J}^\top(c_h-c_0)|\le C \eta e^{C_*J}.
 \tag{8}
\]
The much larger \(A_J=e^{J\log J+O(J)}\) coefficient bound in (3) still applies to arbitrary coefficient noise; (8) is a **structured population leakage** refinement exploiting (5),(6),(7). We do not replace that shot-noise norm by \(e^{C_*J}\). Both (4) and (8) are valid under their stated hypotheses; (8) sharper eventually for the physical mask perturbation here. Exact ideal optical identification uncertainty and leakage response are logically distinct.

## 4. Actual one-label iid score, true normalization, and finite robust upper

Take actual fresh true incidences at logged iid uniform real poses on the same fixed fitting square, independent of incident source/label randomization. Use \(Z_r=1_T\), zero on both other HIT and true MISS, and actual empirical raw coefficient
\[
 \hat c_\alpha=n^{-1}\sum_{r=1}^n Z_r\psi_\alpha(p_r-p_0).
\]
It is unbiased for \(c_h\), not \(c_0\). From (2), actual covariance PSD \(\preceq (m+\eta)I/n\) (or replace numerator by \(\min(1,m+\eta)\)); conditional second moment \(T_h\), actual independent true draws and probability-basis orthonormality. Both selected estimates and all axes/moments reuse the same n true records with their own clipping/centering. No independence of coefficient rows, no count conditional on T.

For each actual linear raw moment estimate \( \ell_{i,k,J}^\top\hat c/m_i\), (3) ideal bias, (8) leakage deterministic population perturbation, and the actual covariance give
\[
 \boxed{\displaystyle
 \mathrm{RMSE}_{i,k}
 \le \frac{C}{m_i}\left[
       m e^{-cJ}
       +\eta e^{C_*J}
       +\exp\{J\log(J+1)+C'J\}\sqrt{\frac{m+\eta}{n}}
                  \right].}
 \tag{9}
\]
The true target moment is \(M_{i,k}/m_i\) computed from the actual underlying source, and the ideal comparator c0 is its same-source perfectly calibrated field, merely theoretical. Nothing about actual leakage can change this target normalization, and dividing by an actual tagged mass or captured count would not fix the spatial/spectral leakage. Equation (4) instead of (8) would also give a qualified looser bound replacing \(e^{C_*J}\eta\) by \(A_J\eta\).

Finite polarization on axes/diagonal yields same order of raw mean and second tensor errors. Project each group's real raw moment estimates into radius-R vector and \(R^2\) symmetric Frobenius balls containing its true normalized source moments and center once per group. Projection nonexpansive relative to truth, outer-mean error multiplier <=2R, hence actual covariance RMSE upper (9) up to fixed support constant. Joint L2 Frobenius norm via product-space triangle with two targets (no cross-row independence), and optional fixed closed convex PSD/positive reserve projection where it contains truth, supported as before. No claim that an actually leaking field's two group optical reconstruction is exact or positive; the signed/biased numerical decoder is simply compared to true normalized rows via (9).

## 5. Comparable shrinking masses: sufficient robust regime, with separate calibration exponent

For \(m_i/m\ge c_m>0\), define
\[
 \delta=\eta/m,\qquad N=\frac{n m^2}{m+\eta}=\frac{nm}{1+\delta}.
\]
They are deterministic calibration ratio and variance reserve, not observed band count. Formula (9) gives a simultaneous upper of order
\[
 C_R\left[e^{-cJ}+\delta e^{C_*J}
      +\frac{\exp[J\log(J+1)+C'J]}{\sqrt N}\right].
 \tag{10}
\]
Here constants include fixed comparability guard. Thus \(\delta_n\to0\) and \(N_n\to\infty\) suffice, equivalently \(\eta_n/m_n\to0,\ n m_n\to\infty\). No assertion these calibration conditions are necessary or that exact ideal criterion extends unchanged to arbitrary leakage.

One admissible degree sequence uses \(0<\zeta<1/2\) fixed, \(C_*>0\) enlarged if necessary, and for sufficiently large reserves and \(\delta<1\):
\[
 J=\left\lfloor\min\left\{
        \zeta\frac{\log N}{\log\log N},
        \frac{\log(1/\delta)}{2C_*}\right\}\right\rfloor ,
 \tag{11}
\]
with second cap omitted for \(\delta=0\). For the sufficient sequence both available caps tend to infinity. Since \(J\) at most the first cap, the actual shot term in (10) decays at a fixed negative power of N for large N. Since J at most the second cap, the deterministic leakage amplification term is at most \(\delta^{1/2}\) for positive \(\delta\). Bias subpower in N or fixed positive power of \(\delta\) depending which cap is smaller: by floor and min,
\[
 e^{-cJ}\le e^c\max\left\{
  \exp[-c\zeta\log N/\log\log N],\ \delta^{c/(2C_*)}\right\}.
\]
The resulting sufficient joint covariance RMSE is therefore bounded for large reserves by a fixed constant times the subpower shot/bias term plus \(\delta^\gamma\) for some geometry-dependent \(\gamma=\min(1/2,c/(2C_*))>0\) (omit calibration term at \(\delta=0\)). This stronger deterministic calibration rate uses precisely the global physically signed bound (5) and known real-window score structure; if only arbitrary raw fitting patch sup error were supplied without that assumed actual spectral mask error, the generic coefficient norm amplification (4) is the available bound instead. No claim of best calibration exponent.

If masses are not comparable, keep the explicit separate normalization \(m/m_i\) in (9); there is no unequal-mass matched threshold conclusion here. The parent ideal no-band lower is not being repurposed as an unavoidable calibration floor. The new proof uses no arbitrary unknown tag model, no direct Gram inversion for identical membership marks, no independent optical branches, actual complex observations, extra source/point law or photon/read savings. No execution.

**Dependencies & review:** fixed actual ideal collar donor and its independent math review in §2; earlier actual matching-tag Legendre projection and spatial-window construction §§3–4 for known total-degree extrapolation and \([0,1]\) window bounds; actual true iid coefficient covariance and known target raw normalization. Independent new checks requested: same-state global raw leakage L1 (5), spatial-only projection transfer (6) for signed field, node amplitude (7) without asserting leakage local analyticity, finite linear chain amplification (8), actual statistical normalization (9), explicit sufficient degree cap (11).

### Asymmetric sufficient guard directly from (9), not a matched unequal-mass criterion

The per-band true normalizations in (9) also explicitly quantify any imbalance, without replacing either denominator by m. Let \(m_*=\min(m_1,m_2)\), \(A=m/m_*\), \(N_*=n m_*^2/(m+\eta)\), \(d_*=\eta/m_*\). Taking the worse of the two raw normalization factors and the finite covariance output gives a sufficient joint upper
\[
 C_R\left[A e^{-cJ}+d_*e^{C_*J}
       +\frac{\exp[J\log(J+1)+C'J]}{\sqrt{N_*}}\right].
 \tag{12}
\]
For any sequence (whether comparable or not) for which a fixed-before-data degree sequence makes all three terms vanish, the **same proven scores** yield joint consistency. One explicit conservative asymmetric sufficient regime is \(N_*\to\infty,\ d_*\to0\), with
\[
 \log A=o\left(\min\left\{\frac{\log N_*}{\log\log N_*},
                     \log(1/d_*)\right\}\right),
\]
where the second cap is ignored when \(d_*=0\). Choose J as in (11) with \(N_*,d_*\) in place of \(N,\delta\). Both degree caps tend to infinity; the displayed scale separation ensures \(A e^{-cJ}\to0\), and the other two terms vanish by the same bounds as (11). Alternatively use exactly the three vanishing terms in (12) rather than this stronger o-condition. This is only an explicit **sufficient asymmetric guard** derived from the audited uniform raw score upper, not necessary, not a matched unequal-mass count criterion, and does not change the distinct exact ideal no-band lower.
