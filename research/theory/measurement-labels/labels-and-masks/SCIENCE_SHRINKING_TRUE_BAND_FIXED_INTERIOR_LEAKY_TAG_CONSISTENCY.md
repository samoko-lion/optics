# Shrinking true incident band with a known leaky HIT label: an actual variance scale and fixed-interior consistency boundary

**Archival status:** independent math and physical-scope PASS for fixed interior u,v and common calibrated broad source class; no arbitrary varying mask or sharp risk claim. Classical rare-prevalence scalings are prior art; optical covariance target proof is the scope.

**Analytic candidate for independent review.** Same normalized calibrated known hard-annulus or quadrature-core pupil, true selected prewindow incident band and actual one-category-per-incidence law as the perfect-tag theorem. A fixed strictly interior two-level known mask causes a different necessary count scale from perfect band indication. The sufficiency uses the separately reviewed deterministic normalized-field real-pose moment adjoints, with a signed raw score. Matching here refers only to an asymptotic consistency condition at fixed nondegenerate mask levels, not a matching finite RMSE rate, a general varying-mask boundary, real filter or practical dose. No execution.

## 1. Actual same-source and true-incidence law

Fix a compact true reciprocal-cutoff spectral band [L,U], 0<L<U, known normalized positive continuous true admitted photon density q(s), fixed known normalized hard-annular or quadrature-core pupil with its fixed positive parameters, unit admitted gain, known zero chromatic displacement and one fixed registered physical square. The source conditional probabilities f_s may vary arbitrarily measurably with color within common compact spatial support and a strict positive compact spatial perturbation reserve including the centered spin witness below. No uniform spectral continuity is imposed. If physical reduced shear is wanted rather than preoptical selected covariance, impose the corresponding true selected intrinsic-isotropy and positive covariance/inverse-pullback reserve, containing that witness. Let allowed poses lie in a fixed bounded set containing the one fixed nonempty real fitting square for the iid upper. Use the fresh independent incident-color and common causal predictable pose/stop model of optics_shrinking_true_incident_band_perfect_HIT_label_necessary_and_sufficient_effective_incidence_consistency_20261223.md.

For each true incidence budget n let B=B_n be a known proper incident color set, m=m_n=∫_B q in (0,1), known before acquisition. The selected true weight is tau=1_B/m. For each actual pose p write the unnormalized capture fields

J_B(p)=∫_B q(s) J_s(p) ds,    J_C(p)=∫_{B^c} q(s) J_s(p) ds,    H(p)=J_B(p)+J_C(p),

where J_s is the capture probability from the actual normalized color-dependent square kernel and source f_s. The selected normalized target raw mean is F_B(p)=J_B(p)/m, with known prewindow unit normalization; this is not the retained-color or captured covariance.

Let the exactly known two-level mask route, conditional on a physical HIT,

h(s)=v on B,    h(s)=u on B^c,    0≤u<v≤1,    d=v−u>0.

Swapping the two HIT names covers the decreasing case. The actual raw probability vector for the single categorical outcome is

T=v J_B+u J_C,    O=(1−v) J_B+(1−u) J_C,    M=1−H.                 (1)

Here T is tagged HIT, O other HIT, M true pooled MISS. The latent color is never recorded separately, even on MISS. There is only one actual mark on one true incident. Levels may be known functions of n for the variance certificate and explicit KL expression below, but the central matched consistency result assumes fixed 0<u<v<1. Shared actual optical state, known exact levels and known q,m are essential. No independently paid prefiltered spectrum or point is introduced.

## 2. Unbiased raw normalized band score and its exact second moment

For one incident define I_T, I_O, I_M as the actual mark indicators and I_H=I_T+I_O. The decoded score

Y=(I_T−u I_H)/(m d)
  =[(1−u) I_T−u I_O]/(m d)                                   (2)

has E[Y|p]=F_B(p) exactly by (1). It is signed when u>0. Its values are (1−u)/(m d), −u/(m d), 0 for T,O,M respectively. It is not calculated by conditioning on an observed hit count, nor by claiming any truly negative photon count. It is a mathematical estimator using the whole actual record at its known registered pose.

Define the known nonnegative coefficients

A_B=(1−u)^2 v+u^2(1−v)=v(1−v)+d²,
A_C=(1−u)^2 u+u²(1−u)=u(1−u).

The exact conditional second moment and variance are

E[Y²|p]=[A_B J_B(p)+A_C J_C(p)]/(m² d²),                     (3)
Var(Y|p)=E[Y²|p]−F_B(p)^2.                                    (4)

Since J_B≤m, J_C≤1−m, a safe known uniform cap is

V(m,u,v)=[m A_B+(1−m)A_C]/(m² d²).                            (5)

The positive compact actual square-capture kernel also has a common finite floor j_*∈(0,1/2) for both actual HIT and true MISS over the stated fixed compact pose, spatial support, spectral and known pupil ranges. In particular j_* m≤J_B≤(1−j_*)m and j_*(1−m)≤J_C≤(1−j_*)(1−m) for every admitted source. Explanation: before integration against f_s, the normalized point intensity and its square integral are jointly continuous on the compact guarded ranges. A finite nonempty square and its open complement have strictly positive mass, since a nonzero bandlimited analytic intensity cannot vanish on an open set. Integrating any unit source retains these floors, without requiring any continuity of f_s in color. Thus (3) is between j_* V and (1−j_*)V. Since 0≤F_B≤1, the one-incident score variance is at least j_* V−1. These are score variance statements, not minimax covariance variance lower bounds.

For a perfect h_B (u=0,v=1), (2) reduces to I_T/m and V=1/m. With no out-of-band leakage but known thinning (u=0,v>0), V=1/(mv). In the fixed interior leakage corner 0<u<v<1 with m→0,

V(m,u,v) = [u(1−u)+O(m)]/(m² d²).

The 1/m² penalty is a second-moment property of actual signed subtraction of two imperfect raw HIT categories. It is not a change in the target covariance definition. In particular merely dividing by an observed T count would not estimate this target field.

## 3. Transfer to actual fixed iid normalized-field moment upper

Take exactly n fresh true incidences at iid uniform registered poses in the fixed nonempty real fitting square D, with every pose recorded on HIT or MISS. Use the same total-degree-J orthonormal Legendre basis psi_alpha for the uniform probability design measure as in optics_energy_band_actual_fixed_iid_weighted_endpoint_score_subpower_covariance_upper_20261223.md. For c_alpha=E_design[F_B(p) psi_alpha(p)] estimate

hat c_alpha = (1/n) Σ_i Y_i psi_alpha(p_i).

These are unbiased for the **normalized target** raw field coefficients even though Y is signed. For every real coefficient vector z,

E |z^T(hat c−c)|²
= (1/n) Var(Y z^T psi(p))
≤ (1/n) E_design[E(Y²|p) |z^T psi(p)|²]
≤ (V/n) ||z||².

Hence the whole coefficient covariance satisfies PSD ≤ (V/n) I. The sign of Y is irrelevant to this argument, and there is no independence assumption between its T/O terms or between modes. Define the deterministic sufficient variance reserve

N_eff = n/V = n m² d²/[m A_B+(1−m) A_C].                       (6)

This is not the number of observed independent retained photons, nor a reduction of the n true opportunities charged.

All population ingredients of the normalized-field moment adjoint used in the energy/band weighted endpoint proof remain unchanged: q(s)1_B(s)ds/m is a known positive probability measure on the same compact [L,U]; the spatial source support and fixed calibrated physical square are unchanged; the normalized raw Fourier bandwidth and uniform bounds and known fixed guarded central signed complex germs follow by integration of the same optical family against that probability measure. No derivative bound or positive density floor for the *selected* weight is needed. In particular discontinuous or shrinking B does not affect the deterministic constants. The sign of the observed raw mark score likewise does not change its exact mean field. This transfer requires the same fixed genuine fitting square and guarded optical/moment conditions of the prior deterministic proof; no ideal Fourier samples enter the data.

For precise inherited proof scope, see the normalized field checks and postprocessing in §§3–5 of optics_energy_band_actual_fixed_iid_weighted_endpoint_score_subpower_covariance_upper_20261223.md, the real-pose moment-adjoint construction optics_annular_matching_tag_explicit_actual_iid_direct_legendre_adjoint_moment_score_upper_20261223.md and the phase-core normalized clear-sum transfer optics_phase_core_two_clear_sum_actual_matching_tag_fixed_iid_adaptive_subpower_transfer_20261223.md. These yield known real coefficient vectors ell_(J,k) for the finite required normalized directional first/raw second moments M_k with

|ell_(J,k)^T c−M_k|≤C exp(−cJ),
||ell_(J,k)||≤C exp[J log(J+1)+C' J].

The same explicit estimator ell_(J,k)^T hat c from the actual true data therefore has unconditional RMSE at most

C exp(−cJ)+C exp[J log(J+1)+C' J]/sqrt(N_eff).                (7)

No score distribution beyond independence across fresh incidences, the actual exact mean and the second moment cap was needed. With N_eff→∞, take J=floor[zeta log N_eff/log log N_eff] for fixed 0<zeta<1/2. The noise term is O(N_eff^(-a)) for some a>0 eventually, and the bias is O(exp[-c_1 log N_eff/log log N_eff]). Using the finitely many moment directions and clipping the mean/raw symmetric second estimates to fixed known bounded convex reserves, then centering once, transfers this unconditional error to selected covariance. A fixed positive SPD bracket gives the corresponding Lipschitz normalized shear postprocessing only when the physical target interpretation is stipulated. As a consistency-only alternative, choose J slowly enough for the right side of (7) to vanish.

Consequently N_eff→∞ is a sufficient variance-controlled actual iid condition for uniform covariance consistency. In the fixed interior mask case and m→0, (6) is bounded above and below by positive fixed multiples of n m², and this upper is consistent if n m²→∞. In the perfect case or fixed positive u=0 thinning, it is instead the n m or n m v condition. For varying u_n,v_n, (6) remains a sufficient scale with the known d_n>0, not a general necessary count boundary. The deterministic-population transfer depends on the separate proof and audit, while the entire score and statistical step here is newly explicit.

## 4. Actual constant-gap positive physical pair and complete causal lower

Use precisely the fixed broad prior and baseline construction of the perfect-band necessary-count theorem. Let f_0 be a fixed centered smooth radial unit density with covariance mu I, mu>0, and a strict positive interior reserve. Let chi be a fixed centered smooth compact unit bump supported within it. Write W=(partial_1²−partial_2²)chi. Compact integration by parts gives

∫W=0,    ∫x W=0,    ∫xx^T W=2 diag(1,−1).

Fix one sufficiently small positive epsilon so that f_0±epsilon W are actual positive compact unit densities with the common tensor/support reserve. For every known B_n, make the two actual worlds

f_(s,n)^± = f_0 ± epsilon 1_{B_n}(s) W.

They are admissible for every n under the same broad measurable-color source prior. Physical positivity, conditional unit flux, center and the perturbation amplitude are fixed independently of m_n,u,v. The true normalized selected source is exactly f_0±epsilon W, so its two covariance tensors

Sigma^± = mu I±2 epsilon diag(1,−1)

have fixed Frobenius gap Delta>0 (or use one fixed scalar entry or stipulated aligned reduced-shear target). There is no division by m in an actual source perturbation. Outside B the two worlds are identical. Their actual captures satisfy

J_C^+=J_C^-=J_C,    Delta_B=J_B^+−J_B^- ,    |Delta_B|≤m.

For example the last bound follows from the difference of two same-band captures each in [0,m]. Then by the actual category law (1),

Delta_T=v Delta_B,    Delta_O=(1−v) Delta_B,    Delta_M=−Delta_B.

The untagged ordinary HIT field differs by Delta_B as well: ordinary aggregate information is not assumed zero.

Let j_*>0 be the compact actual HIT/MISS floor verified in §2. In each world, at every allowed actual pose,

p_T≥j_*[m v+(1−m)u],
p_O≥j_*[m(1−v)+(1−m)(1−u)],
p_M≥j_*.

For every proper band and 0≤u<v≤1 all three categories have positive probability (for perfect h_B the T,O floors are mass-dependent). Hence with P=p^+(p), Q=p^-(p) the usual inequality KL(P||Q)≤chi²(P,Q) gives

KL(p^+||p^-) ≤ (Delta_B²/j_*) K(m,u,v),
K(m,u,v)= v²/[m v+(1−m)u]
         +(1−v)²/[m(1−v)+(1−m)(1−u)] +1.                     (8)

This bound includes actual true MISS and both real HIT categories; no removed conditional tag data or latent color is treated as observed. It is uniform in every allowed bounded pose. For the fixed 0<u<v<1 corner, the denominators are convex combinations of strictly positive endpoint numbers; K is bounded by a finite constant independent of m, and

KL(p^+||p^-)≤C m².                                          (9)

Let a common acquisition policy choose actual poses predictably from the previous recorded poses and marks plus its own randomization, and stop no later than the deterministic true cap n. At a fixed common history the actual action/stop kernel is the same in the two worlds (thus adds zero conditional KL). Conditional on a continuing common history and chosen pose, the next fresh actual categorical observation has the above law with the same known q. Chain KL sums these conditional increments in the plus world, with upper bound C n m²; deterministic padding of the stopped record gives the same inequality. Independent reference data, if charged in an extended protocol, are ancillary to this lower only when their actual same-history conditional kernels are identical across this pair. The known-pupil experiment here needs none.

For clarity, if D_KL(P_n^+||P_n^-)≤K_n, the affinity A=∫sqrt(dP_n^+ dP_n^-) satisfies A≥exp(−K_n/2) by Jensen under P_n^+. Also TV≤sqrt(1−A²) by Cauchy–Schwarz, hence 1−TV≥A²/2≥exp(−K_n)/2. The common-submeasure midpoint inequality for the two squared losses gives worst MSE ≥Delta²(1−TV)/4. Thus the minimax worst RMSE over the stated known-pupil fixed broad source class and all allowed causal policies of at most n fresh true incidents satisfies

R_n^* ≥ (Delta/(2 sqrt(2))) exp[−C n m²/2]                    (10)

for fixed interior u,v. Here Delta is fixed positive independent of n and B_n. No point sample, tagged sample or second observation was added. For n→∞, if n m_n² fails to tend to infinity there is a bounded subsequence n m_n²≤C_0, on which (10) stays bounded strictly away from zero. Hence n m_n²→∞ is necessary for uniform consistency in this same class. If n m_n²→0 the actual pair transcript TV tends to zero by Pinsker and the pair-only optimal worst RMSE tends to Delta/2 (the ordinary constant midpoint attains that value for the known pair). This last statement is not a full-prior minimax value.

## 5. Keep ordinary HIT information and arbitrary contrast limits explicit

For the same pair at one pose, define H_-=J_B^-+J_C, a=T_-/H_-=u+d J_B^-/H_-, so 0<a<1. The exact Pearson discrepancy (before its bound by (8)) is

chi²(p^+,p^-)
= Delta_B²(1/H_- +1/M_-)
  +(v−a)² Delta_B²/[H_- a(1−a)]
= Delta_B²(1/H_- +1/M_-)
  +d² (J_C/H_-)² Delta_B²/[H_- a(1−a)].                       (11)

Indeed for the two HIT entries δ_T,δ_O with δ_H=δ_T+δ_O, expansion of their squares gives δ_T²/T_-+δ_O²/O_- = δ_H²/H_-+(δ_T−a δ_H)²/[H_- a(1−a)]; add δ_M²/M_-. The first term in (11) is exactly the ordinary merged HIT/MISS Pearson discrepancy; the additional term comes from distinguishing the label within HIT. In particular the ordinary term does not acquire d². It can matter when d becomes small. A lower using only this band-supported pair cannot show a necessary factor d² when the ordinary aggregate signal is present.

Equations (8) and (11) hold also for varying known legal u_n,v_n when d_n>0. They supply a family of explicit causal two-point KL caps n m² K/j_* and not a matching general converse to (6). The perfect-mask specialization gives K=1/m+1, hence KL=O(nm), consistent with the independently stronger actual no-band coupling lower. With u=0 and v variable, (8) for m≤1/2 gives KL≤C n(mv+m²), since the first fraction is v/m and the other bounded. This is an obstruction only when that combined quantity is bounded; it does not prove necessity of n m v where ordinary color-integrated information may accumulate. No arbitrary varying-mask threshold or contrast-optimal design conclusion is made from these calculations. An exact same-ordinary-law family or other suitably controlled physical pair would be needed for a stronger varying-contrast converse.

## 6. Actual fixed-level comparison and limitations

Under the common fixed guards of §§1–4 and accepted normalized-field moment-score upper, the **fixed nondegenerate interior leaking tag** (fixed 0<u<v<1) has the asymptotic uniform consistency condition n m_n²→∞ for shrinking known bands in the broad admitted class. Necessity holds for every allowed bounded causal true-incidence policy; sufficiency is one particular actual iid pose design, available within that policy class. Under perfect indication, the separate no-band coupling lower and actual normalized weighted-field upper give n m_n→∞ instead. These are compatible theorems about the same selected covariance target, actual same calibrated optical kernel and true n opportunities, with different known category routing. For instance m_n=n^(-alpha), 1/2≤alpha<1, is a regime of actual perfect-tag consistency but fixed interior leakage inconsistency under those assumptions. This comparison is conditional on the respective independently accepted population/upper transfers; it does not claim matching finite-count rate or a practical threshold for any instrument. It also does not estimate hardware or detector read cost.

The underlying physical spectrum/source class and pose/kernel guard are essential. Restrictions that correlate source morphology across colors, a uniform spectral regularity envelope excluding the step witnesses, externally known band moments, color preselection before true counted admission, uncertainty of u,v,q or masks with changed spatial kernels would change the problem. No claim for such models is made. There is no necessity for arbitrary priors or arbitrary spectral masks, no realized event-count normalization, no calibrated instrument validation, no simulation or numerical run.
