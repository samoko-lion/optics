# Hard annulus: uniform exact ordinary alias for arbitrary shrinking measurable bands and the full known two-level contrast consistency criterion

**Archival status:** independent math and physical-scope PASS for stated calibrated broad prior, true incidence, and known two-level tag only; no sharp error rate, unknown mask, or hardware claim.

**New analytic candidate for independent mathematical and physical review.** The fixed calibrated known hard-annular pupil and broad measurable-color compact source class of the accepted integrable target classifier. We construct a genuine positive exact ordinary-law counterpair with constant normalized band-selected covariance gap, uniformly as the known selected band mass shrinks, even for noninterval measurable selected sets. This resolves the same-ordinary-law obstruction needed for arbitrarily small known two-level tag contrast in that model. The proof uses a bounded measurable polynomial-z optical adjoint via a regular DC transpose ODE, not a numerical optical calculation. No arbitrary spectral mask, source regularity, device, practical dose or sharp risk-rate claim. Separate pupil extensions not made here.

## 1. Actual fixed optical/source/count experiment and proof input

Fix the calibrated normalized hard annulus D_1−D_rho with known 0<rho<1, fixed positive compact reciprocal-cutoff band [L,U], known normalized continuous true admitted photon density q(s)>0 on the closed band, declared unit gain, zero known chromatic displacement, and one fixed registered physical square. Actual unit-normalized color-dependent intensity kernel is as in the accepted hard-annular complete L1 target theorem. There is one common bounded allowed pose region containing the fixed nonempty real iid fitting square. The broad fixed admitted conditional source class allows independently measurable dependence on color on a common compact spatial support and contains a common strict positive smooth baseline perturbation reserve at every color. It does not require spectral continuity, finite derivative caps or endpoint flatness of these actual conditional profiles. A fixed positive selected tensor and intrinsic-isotropy/inverse-pullback reserve are additionally assumed only for the stipulated physical shear interpretation of the covariance. The source prior, q, pupil, allowed poses and physical square do not depend on n.

For each n let B=B_n be a known measurable subset of [L,U] with known true prewindow selected mass m=m_n=∫_B q∈(0,1), and m_n→0. It need not be an interval, and may change position or fragment arbitrarily. The target is the covariance of the true normalized source mixture with spectral weight a_B(s)=1_B(s)/m, centered once. No observed captured or tagged count defines this target.

We use exactly the already audited actual scalar polynomial-in-z annihilator of the known hard annular transfer K_rho(r,s), z=r², as in §3 of

optics_hard_annulus_full_integrable_target_row_space_distributional_DC_kernel_corollary_pending_equality_audit_20261223.md

(staged SCIENCE_HARD_ANNULUS_COMPLETE_INTEGRABLE_TARGET_ROW_SPACE.md and its independent math/physical audits, author date suffix retained). The hard-annular distributional DC kernel and weak optical adjoint inputs from that proof are independent of spectral threshold or cross-contact classification. In notation here:

- L_z=Σ_(k=0)^p c_k(s,z) D_s^k, p=4, with all real coefficients smooth on positive s and polynomial in z of some fixed finite degree J_*. Thus L_z=Σ_(j=0)^{J_*} z^j A_j, A_0=L_0, each differential order at most p.
- For every compactly interior real smooth spectral test b, at every physical real r≥0,
  ∫ K_rho(r,s) L_(r²)^* b(s) ds=0, using the ordinary real distribution-formal transpose of the actual weak annihilator. This is the optical identity across the true clipped/support/overlap branches, not just an analytic central germ. All required edge multipliers are included in this actual operator.
- At z=0 the order-p scalar L_0=Σ c_k(s,0)D_s^k is regular on positive s: c_p(s,0) is nowhere zero there. Its complete homogeneous classical kernel is
  V=span{1,s,s³,log(s/s_ref)}
  for fixed s_ref>0. In particular these p independent smooth functions extend over [L,U]. The coefficients and their required derivatives are smooth and bounded on the fixed compact positive band, with |c_p(s,0)| bounded strictly away from zero.

These are the accepted local polynomial-annihilator data, not an assumption of independent physical clear/cross branch observations or of recovering every row of V. Some rows may be ordinarily unavailable depending on geometry, but V here is only the complete kernel of this one regular DC differential operator. The new task is to realize a uniformly bounded f_0 outside its annihilated dual rows with a compact weak adjoint, rather than choosing an unquantified smooth test separately for each target.

## 2. A uniformly bounded desired DC coefficient

Write v(s)=(1,s,s³,log(s/s_ref))^T and use ordinary Lebesgue ds on [L,U] for this differential-operator argument. Define the finite real Gram matrix G=∫_L^U v(s)v(s)^T ds; linear independence implies G is positive definite. Let Pi be its L²(ds) orthogonal projection onto V. For each actual measurable B define

g_B(s)=1_B(s)−Pi(1_B)(s)
      =1_B(s)−v(s)^T G^-1 ∫_B v(t) dt.                       (1)

Then g_B is bounded measurable, and ∫ g_B a=0 for all a in V. With fixed C_V=||G^-1|| sup_[L,U]||v||², one has

||Pi(1_B)||_infty ≤ C_V |B| ≤ C_V m/q_min,                    (2)

where q_min>0 and q_max<∞ denote the fixed density bounds and |B| is its Lebesgue measure. Thus ||g_B||_infty≤2 eventually and g_B≥1/2 almost everywhere in B for all sufficiently small m, irrespective of the geometry of B. In particular

(1/m) ∫_B g_B(s) ds ≥ |B|/(2m) ≥ 1/(2 q_max).                 (3)

The target normalization is m=∫_B q, not |B|. We used a ds projection because the actual optical adjoint is with respect to ds; the known q is incorporated in the actual source lift below. There is no growing derivative norm of an indicator imposed on g_B.

## 3. Uniform compact transpose ODE solution

We show that each such bounded g_B is exactly L_0^* b_B for a compactly supported Sobolev test on the actual closed band, with uniform derivative bounds through p. This is the crucial analytic step.

Write c_k(s)=c_k(s,0), so the real formal transpose is

L_0^* b=Σ_(k=0)^p (−1)^k D_s^k(c_k(s)b(s)).

Expand derivatives by the ordinary product rule. As c_p is smooth nonzero through [L,U], the coefficient multiplying b^(p) is (−1)^p c_p(s), bounded away from zero; all lower-order coefficients are smooth bounded. Solve the regular nonhomogeneous initial value problem

L_0^* b_B = g_B on (L,U) almost everywhere,
b_B^(j)(L)=0 for j=0,...,p−1.                                 (4)

To make existence and the function space explicit, divide by the leading coefficient and write the first-order companion system for Z=(b_B,b_B',...,b_B^(p−1)). Its coefficient matrix M(s) is fixed and smooth bounded on [L,U], its forcing vector is g_B(s) times the fixed bounded last-coordinate coefficient, and Z(L)=0. The ordinary fundamental matrix variation-of-constants integral gives an absolutely continuous Z for bounded measurable forcing. It satisfies the system almost everywhere. The first p−1 equations are the derivative identities and the last is the displayed p-th order equation. The fixed finite interval and bounded fundamental matrix/inverse give

||b_B||_(W^{p,infty}([L,U])) ≤ C_L ||g_B||_infty ≤ 2 C_L.       (5)

The derivatives through p−1 have Lipschitz representatives and endpoint traces. No derivative of g_B is used.

All p right traces vanish too. Indeed, for any smooth homogeneous solution a of L_0 a=0, formal Green integration by parts is valid for b_B∈W^{p,infty}. Its boundary form is

∫_L^U a L_0^* b_B−b_B L_0 a
= [Σ_(k=1)^p Σ_(j=0)^{k−1} (−1)^{k+j}
      a^(j) D_s^{k−1−j}(c_k b_B)]_L^U.                     (6)

The left side is ∫a g_B=0 by (1); the left endpoint form vanishes by (4). At U the values a(U),a'(U),...,a^(p−1)(U) range independently over R^p because the regular homogeneous scalar ODE with arbitrary right endpoint initial jets has a unique classical solution, and its full kernel is V. Thus the coefficient of each jet in (6) must vanish. In descending jet order, the coefficient of a^(p−1) is −c_p b_B, so b_B(U)=0. Then the coefficient of a^(p−2) is a nonzero signed c_p b_B' plus terms proportional to b_B, forcing b_B'(U)=0. Inductively the coefficient of a^(p−1−r) contains a nonzero signed c_p b_B^(r)(U) from k=p, plus only lower b_B derivatives from this product and the terms k<p; all those vanish already. Thus

b_B^(j)(U)=0 for all j=0,...,p−1.                            (7)

This uses all homogeneous rows of the DC operator, not just the ordinarily identified row subspace. The orthogonal correction in (1) supplies exactly the compatibility (6).

Extend b_B by zero outside [L,U]. Its derivatives through p−1 match the zero outside traces at both boundaries; the distributional derivatives through p are the zero extensions of its ordinary weak derivatives, with no boundary delta. Hence this is a real compactly supported W^{p,infty}(R) function with the uniform bound (5). In particular it belongs to W^{p,1}(R). It can be approximated in W^{p,1} by real C_c^infty tests strictly inside (L,U): compress the zero-extended function by an affine rescaling of [L,U] into [L+delta,U−delta], and then convolve with a smooth compact mollifier of radius less than delta/2. As delta→0, affine dilation/translation tends to the identity in L¹ of each weak derivative (by density of smooth compact functions in L¹ and bounded dilation norms); the explicit derivative dilation factors tend to one. Mollification converges in W^{p,1} for each compressed function, so choose an approximating sequence with its error tending to zero. This argument keeps all actual optical test supports within the admitted interval and does not rely on spectrum outside the band.

For every fixed real z≥0, L_z^* acts as a bounded linear map from W^{p,1}([L,U]) to L¹([L,U]) since its smooth coefficients and their finitely many derivatives are bounded there at that z. The actual optical transfer K_rho(r,s) is bounded on real r,s (it is a normalized intensity OTF), so the exact actual weak annihilation from §1 passes to the W^{p,1} limit for each fixed r≥0. Thus

F_B(s,z):=L_z^* b_B(s)=Σ_(j=0)^{J_*} z^j f_(B,j)(s),
f_(B,j)=A_j^* b_B,  f_(B,0)=g_B,
∫_L^U K_rho(r,s) F_B(s,r²)ds=0 for every real r≥0.            (8)

All f_(B,j) are bounded measurable real functions supported in the actual closed band (up to a.e. convention), and from the fixed finite polynomial bank, smooth coefficient derivative bounds and (5),

max_j ||f_(B,j)||_infty ≤ C_*                                (9)

with C_* independent of B and its mass once sufficiently small. No extra endpoint distributions arise. The proof does not approximate the physical law by a tolerance or require uniform spectral smoothness of these coefficient functions; (8) is exact.

## 4. One uniformly positive physical exact ordinary-law pair

Take one fixed smooth centered radial compact unit source density p_* with covariance mu I, mu>0, and a strict positive plateau reserve on a smaller compact spatial set. Choose one fixed smooth centered radial unit bump chi supported strictly within that reserve. Put T_chi=(partial_1²−partial_2²)chi. With the actual finite bank in (8), use the real per-color perturbation

D_B(s,x)=q(s)^-1 Σ_(j=0)^{J_*} f_(B,j)(s) (-Delta_x)^j T_chi(x),
p_B^±(s,x)=p_*(x)± epsilon D_B(s,x).                          (10)

This is bounded measurable in s and spatially smooth compact. The constant q_min>0, uniform (9), fixed finite J_* and fixed derivatives of the compact bump imply a uniform finite sup bound on |D_B| for all small m. All nonzero perturbations have spatial support in the strict positive reserve. Choose one positive epsilon independent of B,m,n and tag levels small enough to ensure p_B^±≥0 with the same positive baseline margin on the perturbation support, and to keep the selected covariance/reserve constraints. Each actual color has unit mass and center zero by compact integration by parts. Values on any coefficient null set can be set to the common baseline. No hidden 1/m factor has entered the physical source amplitude.

With the Fourier convention e^(−ik·x), the ordinary full pre-square optical intensity Fourier difference between these two actual worlds is

2 epsilon hat(T_chi)(k) ∫_L^U K_rho(|k|,s) F_B(s,|k|²) ds =0

by (8). All measures are finite and each intensity unit-normalized. Fourier uniqueness gives identical actual ordinary intensity fields, hence identical actual square HIT probabilities at every registered pose, and true MISS as well. This is an exact equal-ordinary-law pair even over the entire plane and every allowed causal full-history pose choice. There is no assumption of actual branch-resolved physical data.

Compact integration by parts of quadratic tests gives ∫xx^T T_chi=2 diag(1,−1), and for j≥1 the higher total derivatives of T_chi give zero when integrated against any quadratic polynomial. Therefore the true selected covariance pair (all centers zero) is

Sigma_B^± = mu I ± (2 epsilon/m)(∫_B f_(B,0)(s)ds) diag(1,−1).  (11)

By (3) and f_(B,0)=g_B, their positive Frobenius gap Delta_B satisfies

Delta_B=4 epsilon sqrt(2) |∫_B g_B|/m ≥ 2 epsilon sqrt(2)/q_max =: Delta_*>0.

The scalar first diagonal contrast likewise has a fixed positive lower bound. This gap and the fixed amplitude hold simultaneously for every sufficiently small measurable B, including bands whose color distribution is spread across the original compact spectral interval. Positivity and covariance floor remain uniform because |g_B| is uniformly bounded, |B|/m≤1/q_min, and epsilon is fixed sufficiently small. With the appropriate stipulated selected intrinsic-isotropy/support reserve the aligned covariance gap also gives a fixed positive reduced-shear gap on the resulting compact aligned SPD subfamily; the covariance target itself requires no separate intrinsic shape interpretation. No endpoint spectral atom or unbounded source perturbation is used.

## 5. Distinct-tag lower now retains the known contrast attenuation

For each known n let the actual mask levels be arbitrary known legal 0≤u_n<v_n≤1, d_n=v_n−u_n>0, without a nondegenerate separation guard. Values may approach endpoints or d_n→0. As before write J_B^± and J_C^± for the true raw capture subfields, J=J_B+J_C for the common ordinary total field of the exact pair (10). At the actual pose p each true incidence yields one tagged HIT T, other HIT O, or true pooled MISS M with probabilities

T^±=v J_B^±+u J_C^± =u J+d J_B^±,
O^±=J−T^±,
M^±=1−J.

Hence with delta_B=J_B^+−J_B^−, |delta_B|≤m,

delta_T=d delta_B,   delta_O=−d delta_B,   delta_M=0.            (12)

This is the feature missing from the previous pair that varied only B with a nonzero ordinary aggregate difference. Here the outside-band source perturbation is essential and constructed by the exact weak optical adjoint. It balances the ordinary fields without making the normalized selected covariance gap vanish.

Let A=u+md, the known mean conditional tag routing probability over the **incident spectrum**, not the actual captured tag ratio. It satisfies 0<A<1 when 0<m<1 and d>0. Uniform positivity of actual HIT/MISS before tagging on common compact pose, source-position and spectral ranges follows from the normalized nonzero analytic point intensity: every fixed nonempty square and open complement have positive mass, continuously on the compact relevant parameters. Denote a fixed common lower bound by j_*>0. Integrating actual per-color unit sources, in both worlds the true category floors obey

p_T≥j_* A,   p_O≥j_*(1−A),   p_M≥j_*.

They may vanish at the correct mass-dependent rates as A tends to an endpoint; no positive fixed floor on T or O is assumed. In the actual 3-category observation, (12) and KL≤Pearson yield uniformly over every allowed registered pose

KL(p^+||p^−)
≤ d² m²/j_* [1/A+1/(1−A)]
= r_*/j_*,    r_*:=m²d²/[A(1−A)].                             (13)

Thus any common causal predictable acquisition policy with true n cap has full transcript KL≤n r_*/j_* by shared-history action kernels (zero extra conditional KL), fresh actual categorical laws and common stop/padding convention. No latent spectral observation is used or added. Additional separately paid reference data would add zero only if their actual shared-history conditional kernels are identical across these worlds; none is needed in this known calibrated model.

The two-point common-submeasure midpoint squared-risk lower with the fixed gap Delta_*, using Jensen affinity and Cauchy–Schwarz 1−TV≥exp(−KL)/2, gives uniform worst RMSE over the broad fixed prior and all these causal policies at least

R_n^* ≥ Delta_* /(2 sqrt(2)) exp[−n r_*/(2 j_*)].             (14)

This count lower is valid despite the exact perfect ordinary record: the actual tag conditional contrast is the only difference between the worlds. When d=0 exactly and legal, the ordinary equal pair also has identical full tag and MISS laws, and the pair lower is Delta_*/2 for every count. The de-biasing upper below uses d>0.

## 6. Matching necessary/sufficient true count scale for the calibrated two-level family

The previously audited actual fixed-iid score transfer applies at all known levels d>0. Per pose the actual score Y=(I_T−u I_H)/(m d) is unbiased for normalized band field J_B/m, and its second moment is bounded by the exact safe cap

V=[m(v(1−v)+d²)+(1−m)u(1−u)]/(m²d²)
 =1+A(1−A)/(m²d²)
 =1+1/r_*.                                                   (15)

The simplification follows by expanding A=u+md; the numerator is A(1−A)+m²d². For the actual fixed uniform iid real pose design and its probability-normalized Legendre basis, joint coefficient covariance PSD≤V/n I as in the independently audited signed leaky-score proof. The deterministic normalized target field has known positive probability law q1_B/m on the same fixed compact band, fixed physical optics and spatial support, no extra spectral smoothness. Use the same real-pose direct raw-moment adjoints with uniform bias C exp(−cJ) and norm C exp[J log(J+1)+C'J], exactly as the previously audited energy/band normalized-field transfer. Actual unconditional covariance convergence, after clipping and centering once, follows whenever

N_eff=n/V=n r_* /(1+r_*) → ∞.

If desired use J=floor[zeta log N_eff/loglog N_eff] for fixed 0<zeta<1/2 in the reviewed moment upper; no matching sharp rate asserted.

These variance scales are comparable to the causal lower exponent with no unproved contrast guard. In fact A≥m d and 1−A=1−v+(1−m)d≥(1−m)d, so r_*≤m/(1−m). For shrinking m, eventually m≤1/2,

N_eff ≤ n r_* = (1+r_*)N_eff ≤ 2 N_eff,     and r_*→0.          (16)

Thus if N_eff fails to tend to infinity, there is a subsequence of bounded N_eff and bounded n r_*; (14) gives a constant nonzero risk lower there. Sufficiency is the actual fixed-iid policy admitted into the same causal menu.

**Conditional on independent review of the new bounded transpose ODE/physical pair:** under precisely this fixed hard-annular broad measurable source prior, arbitrary known shrinking measurable selected sets, exact calibrated known two-level masks with 0≤u_n<v_n≤1, uniform selected covariance consistency holds if and only if

                 n m_n² (v_n−u_n)² /
                       [(u_n+m_n(v_n−u_n))(1−u_n−m_n(v_n−u_n))]
                 → ∞.

Equivalently n/V→∞ with (15). The ordinary full-field exact ambiguity of (10) is what makes the small tag-contrast factor genuinely necessary here, instead of merely a variance penalty of one chosen unbiased score. This remains a consistency-only criterion, not an optimal finite-n RMSE expression. It includes exactly the independently audited nondegenerate false-positive crossover and perfect label as special cases while also allowing truly vanishing contrast d_n. The resulting target is the true selected source covariance, not the covariance of actually labeled captures.

## 7. Review boundary and source interpretation

Core existing proofs: hard-annular complete L1 author and staged dual-audited proof listed in §1; actual signed two-level decoder/variance and real-iid transfer optics_shrinking_incident_band_two_level_calibrated_leaky_HIT_tag_actual_effective_variance_and_causal_consistency_boundary_20261223.md with math PASS optics_shrinking_band_fixed_interior_leaky_actual_HIT_count_boundary_independent_response_audit_20261223.md; weighted normalized actual raw-field upper optics_energy_band_actual_fixed_iid_weighted_endpoint_score_subpower_covariance_upper_20261223.md with independent math PASS optics_energy_band_actual_fixed_iid_weighted_endpoint_score_subpower_covariance_upper_independent_math_audit_20261223.md. The previous nondegenerate crossover proof is separate.

The new ingredients needing independent audit are the projection correction uniform in arbitrary measurable B, the regular transpose ODE two-endpoint compatibility/zero-extension, weak optical identity under W^{p,1} approximation, and the actual uniform positive source/constant-gap construction. They concern the declared broad measurable-in-color conditional source class only. A common spectral continuity or derivative cap, all-order endpoint flatness restriction, tied morphology, known selected source summaries or different optical/incident calibration can exclude these witnesses. No claim for such restrictions, other pupils without their own verified weak polynomial operator, arbitrary non-two-level masks, uncertain mask levels, independently changed spectrum, arbitrary point streams, physical device realization or practical photon threshold. No simulation, data or numerical execution.
