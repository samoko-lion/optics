# Quadrature-core extension: explicit bounded DC inverse and uniform positive ordinary alias for shrinking measurable band targets

**Archival status:** independent mathematical and physical-scope PASS for separate fixed known quadrature-core model and broad compact measurable-color prior. Known two-level contrast only, no arbitrary phase/mask or physical device claim.

**Separate analytic candidate for review.** Same broad actual source/count experiment and calibrated known quadrature-core pupil, not a transfer of a hard-annular operator. The phase-core polynomial weak annihilator and its explicit DC transpose inverse are verified below. This gives the same arbitrary known two-level contrast consistency criterion as the hard-annulus candidate, conditional on independent review, without assuming its annular Wronskian proof. No other pupil, arbitrary mask, sharp rate, device or practical dose. No execution.

## 1. Actual normalized phase-core operator and weak identity

Fix the actual known complex amplitude pupil D_1+i beta D_rho for fixed beta>0, 0<rho<1, with its normalized single stationary intensity and actual normalized OTF

K(r,s)=[H_c(rs)+beta²rho² H_c(rs/rho)]/(1+beta²rho²)

over the fixed positive reciprocal-cutoff band [L,U]. This is one coherent pupil's normalized autocorrelation, whose conjugate cross terms cancel, not two separately observed powers or a claim of equal upstream transmission. Use the declared true admitted-plane unit gain, q(s) known normalized continuous strictly positive on [L,U], zero known chromatic displacement, same true registered square and fixed bounded allowed poses. The broad fixed independent measurably color-varying unit conditional source prior, compact spatial support, strict positive perturbation reserve and optional stipulated physical shear interpretation are as in the accepted quadrature-core L1 classifier

optics_quadrature_core_full_integrable_target_moment_row_space_distributional_DC_kernel_corollary_candidate_20261223.md

with independent physical review optics_quadrature_core_full_integrable_target_row_space_independent_physical_scope_audit_20261223.md and parent's dual PASS.

Write z=r², lambda=rho^(-2), B_o=1−zs², B_i=1−lambda z s². The actual order-three polynomial operator in that theorem is

L_z=−s B_o B_i D_s³+(1−lambda z²s⁴) D_s²+lambda z²s³ D_s
    =Σ_(j=0)^2 z^j A_j.                                      (1)

It kills each clipped clear transfer H_c(rs), H_c(rs/rho) in the actual weak distribution sense on s>0. To verify the optical weak premise directly: on an active branch of cutoff factor z'=z or lambda z, its first derivative is a constant times sqrt(1−z's²), second derivative is that constant times −z's/sqrt(1−z's²), and third is that constant times −z'/(1−z's²)^(3/2). Substitution in (1) vanishes using the corresponding B_o or B_i factor. On the inactive branch the transfer is zero. At its real extinction edge the clipped H_c is C¹ with locally integrable H_c'' of order edge-distance^(-1/2). The leading coefficient w=−s B_o B_i vanishes at the edge, and w H_c'' tends to zero there; the distribution w D_s H_c'' = D_s(w H_c'')−w' H_c'' is locally integrable with no endpoint delta (the first derivative of the piecewise w H_c'' includes no jump delta, and its active-side derivative is integrable). Thus the pointwise branch cancellation extends exactly to the clipped weak law. At z=0 the constant transfer is killed directly. The normalized clear sum is killed by linearity, with its known unit normalization unchanged. In particular for all real compact smooth spectral tests b in (L,U),

∫ K(r,s)L_(r²)^* b(s)ds=0 for every physical r≥0.             (2)

All fixed polynomial coefficients and their requisite derivatives are smooth bounded on the common compact positive band. The DC operator is L_0=−sD³+D² and its full smooth homogeneous kernel is V_3=span{1,s,s³}; this is the exact accepted DC kernel, irrespective of whether the ordinary complete-field geometry identifies all its rows. The real transpose is especially simple:

L_0^* b=D³(sb)+D² b=s b'''+4b''.                             (3)

## 2. Arbitrary measurable small B: explicit uniformly bounded compact inverse

For each known B=B_n⊂[L,U], m=∫_B q∈(0,1), m→0, project 1_B in L²(ds) onto the fixed finite span V_3. Let

g_B=1_B−Pi_(V_3)1_B.

Because a fixed smooth basis of V_3 has a nonsingular finite Gram matrix, ||Pi_(V_3)1_B||_infty≤C|B|≤C m/q_min. Here 0<q_min≤q≤q_max<∞ are fixed known bounds. This is uniform over arbitrary measurable B, not only intervals. Therefore ||g_B||_infty≤2 for small m, g_B≥1/2 a.e. on B, ∫ g_B a=0 for all a in V_3, and

m^-1 ∫_B g_B ds≥1/(2 q_max).                                 (4)

Solve explicitly (3) with initial jets b(L)=b'(L)=b''(L)=0:

y_B(s)=s^-4 ∫_L^s t³ g_B(t)dt,
b_B(s)=∫_L^s (s−t)y_B(t)dt.                                  (5)

Then b_B''=y_B, y_B is absolutely continuous, and s y_B'+4y_B=g_B a.e. The fixed positive L and compact U imply uniform ||b_B||_(W^{3,infty})≤C ||g_B||_infty≤2C, no derivatives of g_B required. At U, y_B(U)=0 by the s³ orthogonality. Moreover integrating g_B=s b'''+4b'' by parts gives

∫ g_B = [s b'']_L^U+3[b']_L^U,
∫ s g_B = [s² b'']_L^U+2[s b']_L^U−2[b]_L^U.

Both left integrals vanish by the constant/linear orthogonality. All L traces vanish, hence b_B'(U)=0 and then b_B(U)=0. All traces through two vanish at both endpoints.

Extend by zero. The compact extension belongs to W^{3,infty}(R) with no boundary deltas in its derivatives through order three. Approximate it in W^{3,1} by C_c^infty((L,U)) via affine compression inside the interval and compact mollification; as in the hard-annular transpose ODE note, the compressed derivatives converge in L¹ by L¹ continuity of dilation/translation, then approximate each compressed test with an interior smooth mollifier. Since L_z^*:W^{3,1}→L¹ is continuous for each fixed z and K is bounded, (2) passes to this limit. Thus

F_B(s,z)=L_z^*b_B=f_(B,0)+z f_(B,1)+z² f_(B,2),
f_(B,0)=g_B,     max_j ||f_(B,j)||_infty ≤ C_fixed,
∫ K(r,s)F_B(s,r²)ds=0 for every real r≥0.                     (6)

The coefficients are bounded measurable functions, no endpoint distributions, and support stays in the admitted closed band. This verifies all operator-specific premises, without importing the hard-annular p=4 kernel. The phase-core known geometry and exact physical weak identities, not a separately observed virtual branch, supply (6).

## 3. Actual normalized positive sources and constant selected covariance gap

Use one fixed centered smooth radial unit baseline p_* with covariance mu I, strict positive compact interior reserve, and a fixed smooth compact centered radial unit bump chi supported in that reserve. Put T_chi=(partial_1²−partial_2²)chi. The phase-core actual two-band-conditioned source pair is

p_B^±(s,x)=p_*(x)±epsilon q(s)^-1 Σ_(j=0)^2 f_(B,j)(s)(−Delta_x)^j T_chi(x).

Since q_min>0, (6) is uniform and there are just three fixed spatial derivative functions, one sufficiently small epsilon>0 independent of B,m,n ensures nonnegative unit conditional densities in the same prior and common compact support/strict positive and tensor reserves. Each color center is zero and mass one by integration by parts; no 1/m scaling of an actual source perturbation is used. Actual equality of the full ordinary intensity follows from Fourier uniqueness and the actual polynomial weak relation (6) multiplied by the common Fourier transform of T_chi. Therefore true ordinary square HIT probabilities and true pooled MISS are identical everywhere.

For the true selected prewindow weight 1_B/m, the actual centered covariance pair is

Sigma_B^± = mu I ± (2 epsilon/m)∫_B g_B(s)ds diag(1,−1).

The higher spatial derivatives give zero against quadratic tests. By (4) the fixed lower bound on its Frobenius gap is Delta_*=2 sqrt(2) epsilon/q_max>0 independent of B. Upper tensor and positivity reserves likewise remain uniform by the fixed sup bounds. The broad measurable spectral prior expressly allows these bounded weak spectral coefficient shapes and does not assume source spectral regularity or an all-order endpoint-flat class. Shear interpretation only under the separate selected target intrinsic-isotropy/support premise.

## 4. True same-incidence calibrated two-level pair lower and iid upper

Let the known conditional-HIT selector have arbitrary legal levels 0≤u_n<v_n≤1 with d_n=v_n−u_n>0, including truly vanishing d_n. For each known true band mass m put A=u+md∈(0,1). The ordinary field J=J_B+J_C is identical in the constructed pair. The actual one categorical outcome has T=uJ+dJ_B, O=J−T, M=1−J. Its differences are (d delta_B,−d delta_B,0), |delta_B|≤m, with ordinary aggregate and true MISS exactly equal. Uniform actual prelabel HIT/MISS positivity on the common compact physical pose/source/color ranges gives category floors T≥j_* A, O≥j_*(1−A), M≥j_*>0 in both worlds. This is the integrated actual floor despite arbitrary measurable f_s; no colorwise lower bound on h or 1−h required.

Hence actual perincidence KL≤Pearson ≤m²d²/[j_* A(1−A)], and the common causal predictable policy true n-cap full transcript KL≤ n r_*/j_* with r_*=m²d²/[A(1−A)]. The proof is exactly the complete same-observed-history chain and true-count midpoint lower of §§5–6 of

optics_hard_annulus_arbitrary_shrinking_measurable_band_uniform_ordinary_alias_transpose_ODE_and_known_two_level_contrast_count_boundary_20261223.md.

It depends only on the actual equal-ordinary positive constant-gap pair, established separately in §§1–3 here. Thus worst RMSE for every allowed bounded causal policy is at least Delta_* exp(−n r_*/(2j_*))/(2 sqrt(2)). Separately paid reference contributes zero only if identical conditional law across this pair; none is needed.

For the actual fixed iid uniform real fitting square, the exact prior normalized-field phase-core score upper (audited in the energy/band and fixed leaky-mask proof) uses Y=(I_T−uI_H)/(md), unbiased mean J_B/m, second moment cap V=1+A(1−A)/(m²d²)=1+1/r_*. The actual Legendre coefficient covariance PSD≤V/n I and the calibrated central signed-germ normalized moment adjoints apply to the same positive probability spectral law q1_B/m on the fixed compact spectral band, without a spectral regularity requirement. Thus sufficient actual iid covariance consistency whenever N_eff=n/V→∞. With A≥m d, 1−A≥(1−m)d, r_*≤m/(1−m)→0; therefore N_eff and n r_* are asymptotically equivalent uniformly over all known levels. The pair lower proves n r_*→∞ necessary for any allowed causal policy, hence together this is the **same calibrated two-level consistency criterion**, conditionally on independent review of the new phase-core compact inverse and its physical lift:

n m_n²(v_n−u_n)² /
 [(u_n+m_n(v_n−u_n))(1−u_n−m_n(v_n−u_n))] → ∞.

No claim for arbitrary non-two-level masks or different priors/pupils, unknown levels, practical photon count, sharp error rate, physical mask realization or real instrument. This extension is limited to the true fixed known normalized quadrature-core operator and same admitted count plane. No numerical, optical or simulation execution.
