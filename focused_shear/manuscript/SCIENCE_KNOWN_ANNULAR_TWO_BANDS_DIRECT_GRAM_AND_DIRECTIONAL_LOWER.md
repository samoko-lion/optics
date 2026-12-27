# Two disjoint shrinking selected bands: joint direct score Gram matrix and genuine physical directional count lower

**Archival status:** independently reviewed math and physical-scope PASS for the distinct sufficient calibrated direct-score Gram criterion and actual optical directional lower. No minimum-eigenvalue necessity, matched joint criterion, or universal multiband claim.

**New analytic candidate for independent review.** Extend only to two selected disjoint bands and their complement in the fixed known normalized hard-annulus or quadrature-core model. The observed HIT mark law depends on membership in these three groups alone. We derive exact simultaneous minimum-weighted-norm direct scores and one sufficient true-iid consistency condition. We also construct an actual uniform positive equal-ordinary-law target alias basis and obtain a directional causal count lower through its actual band-field responses. The latter does not generally match the minimum eigenvalue of the routing Gram matrix, since the two actual normalized band fields can have different spatial responses. No arbitrary many-band or general minimax claim, unknown calibration, sharp finite RMSE, hardware or run. A separate rank-deficient phase-core positive example is not part of the direct-score theorem.

## 1. Exact observed law, target pair and mark-conditioning convention

Keep either of the audited normalized known hard-annular or quadrature-core pupils, true admitted spectral density q(s)>0 continuous and normalized on fixed positive compact [L,U], zero known chromatic displacement, unit stated admitted gain, fixed registered physical square, common compact spatial source support and fixed bounded allowed pose region including one nonempty actual iid fitting square. Use the same fixed broad measurable-in-color conditional unit source prior with strict common positive perturbation reserve. Actual independent fresh incidents have known q conditional on earlier recorded histories and chosen predictable poses. Selected physical shear additionally needs its target-specific isotropy and positive tensor/inverse-pullback reserve; this theorem concerns the two selected covariances and does not impose simultaneous intrinsic isotropy.

For each n choose known disjoint measurable B_1,B_2 with known true masses m_i=∫_(B_i)q>0, both m_i→0, and m_0=1−m_1−m_2>0. B_0 is their complement. For each actual registered pose write J_i(p)=∫_(B_i)q(s)J_s(p)ds, 0≤J_i≤m_i. The two targets are the normalized true preoptical mixtures of weights 1_(B_i)/m_i, each covariance centered once. Their normalized raw fields are F_i=J_i/m_i. Ordinary HIT probability H=J_0+J_1+J_2.

Conditional on an actual HIT and group i, generate one known mark from probability law U_i on a known standard Borel space; finite exclusive channels are a special case. The U_i can be fixed or known varying in n, but are state/source/pose-independent within each group. There is no other dependence on color and the spatial kernel is unchanged. One actual incident produces one mark or one true pooled MISS. The actual mark subprobability is Σ_(i=0)^2 J_i U_i, with true MISS 1−H. The latent color/group is not observed separately. All n actual true incident opportunities count; no extra samples per mark dimension. Policies are common measurable causal predictable poses/stops under true cap n.

Define the known incident mixture law a=Σ m_i U_i, RN densities r_i=dU_i/da, so Σ m_i r_i=1 a.e. All U_i are dominated and r_i≤1/m_i. We ignore arbitrary a-null mark slots. Put the 2-vector d=(r_1−r_0,r_2−r_0)^T, diagonal M=diag(m_1,m_2), e=M d and

D=∫ d d^T da,     G=M D M=∫ e e^T da,     ∫ e da=0.

These are finite real PSD matrices for each known positive-mass experiment. The two groups have no assumed optical shape equality.

## 2. Joint direct score and Loewner-minimum weighted norm

A vector score w(x)=(w_1,w_2)^T on the actual HIT mark, zero vector on true MISS, estimates both normalized raw fields exactly under the direct band-row constraints

∫ w dU_0=0,   ∫ w dU_1=(1/m_1,0)^T,   ∫ w dU_2=(0,1/m_2)^T.

They are equivalent to ∫ w da=one=(1,1)^T and ∫ w e^T da=I_2. These are the calibrated directly unbiased score subclass, not all possible estimators using full optical fields. The constraints have a square-integrable solution iff G is nonsingular: if G has a nonzero null v, v^T e=0 a.e. and the second equation implies 0=v, contradiction. When G is positive definite the unique Loewner-minimum squared norm matrix is attained by

w_*(x)=one+G^-1 e(x),
∫ w_* w_*^T da = one one^T+G^-1 = C.                         (1)

Indeed w_* has the two stipulated means and matrix cross constraint. Every other feasible score differs by R=w−w_* satisfying ∫R da=0 and ∫R e^T da=0. Hence the mixed terms vanish and

∫w w^T da=C+∫ R R^T da ≥ C in PSD order.

Equality implies R=0 a.e. Thus this is minimum weighted score matrix for simultaneous direct unbiased reconstruction, not pointwise risk dominance or a nonlinear full-law impossibility when G is singular. The diagonal entries of C control the two individual scores and its PSD form their joint covariance cap.

The actual HIT subprobability density g_p=Σ J_i r_i lies in [0,1] relative to a; true MISS score is zero. Therefore for the one vector score Y of the one actual observation,

E[Y|p]=(F_1(p),F_2(p))^T,
E[YY^T|p]≤ C in PSD order.                                  (2)

No independence between scores or group counts is assumed. This conditional second moment argument has no factor depending on finite mark alphabet size or countability. Normalize by known true m_i, never by an observed accepted count.

For reference, G is bounded above by the complete membership routing Gram matrix. Under the mathematical *incident* mixture of group and mark, define a latent 2-vector Z=e_i (coordinate vector) if group i=1,2 and Z=−m_vec/m_0 on group 0, m_vec=(m_1,m_2)^T. Then E Z=0, E[ZZ^T]=M+m_vec m_vec^T/m_0, and E[Z|mark]=e. Consequently

0≤G≤M+m_vec m_vec^T/m_0.                                    (3)

This is an algebraic upper on the known routing Gram, not observing the membership group. In particular its diagonal G_ii→0 as m_i→0.

## 3. Actual fixed iid upper when direct score Gram is invertible

Take n fresh true incidents at iid uniform poses on the one fixed real fitting square, every registered pose recorded on HIT or MISS. Use the same probability-normalized total-degree-J Legendre basis psi_alpha and empirical coefficient rows hat c_(i,alpha)=n^-1 Σ Y_{r,i} psi_alpha(p_r). These estimate the two F_i projections unbiasedly. For any two real coefficient arrays z_(i,alpha), put z_i(p)=Σ z_(i,alpha) psi_alpha(p). Then the variance of the summed coefficient linear functional is at most

n^-1 ∫ z(p)^T C z(p) d_design(p)
=n^-1 Σ_alpha z_alpha^T C z_alpha

by (2) and orthonormality. This gives actual joint coefficient covariance PSD bound C tensor the identity in the Legendre indices, divided by n. In particular each row block obeys coefficient covariance PSD≤C_ii/n times identity. No extra observations or cross-row independence.

For each i the normalized selected joint probability measure q(s)1_(B_i)/m_i is on the same fixed compact band; the true normalized raw-field modal adjoints of the independently accepted energy/band and signed mark upper have uniform optical/population constants independent of B_i,m_i and the mark law, from compact source support and fixed guarded central signed germs. Apply those actual real-pose moment scores to each empirical row and clip/center the two sets of moments separately. Each raw moment RMSE is bounded by

C_0 exp(−cJ)+C_0 exp[J log(J+1)+C_1J] sqrt(C_ii/n),

with the fixed physical/population constants. Thus a sufficient condition for joint uniform covariance consistency of both true selected targets is

n/max_i C_ii → ∞,                                            (4)

with actual G positive definite eventually. For a 2x2 SPD matrix, max_i (G^-1)_ii ≤1/lambda_min(G)≤2 max_i (G^-1)_ii, so with n→∞ condition (4) is equivalent to n lambda_min(G)→∞. This is an actual fixed-iid sufficient count scale for the direct-score procedure, not claimed necessary. The normalized-field score proof and per-target clipping do not require source spectra smooth, cross-row independence or simultaneous intrinsic isotropy.

## 4. Physical uniform two-target ordinary-alias basis from the audited scalar DC inverses

Use separately for each named pupil the accepted actual weak polynomial-z operator L_z=Σ_(k=0)^{J_*} z^k A_k of fixed order p and regular DC L_0=A_0, with complete homogeneous kernel V_p. For hard annulus p=4, V_p=span{1,s,s³,log(s/s_ref)}; for quadrature core p=3, V_p=span{1,s,s³}, J_*=2. The audited compact transpose ODE constructions are the antecedents:
- optics_hard_annulus_arbitrary_shrinking_measurable_band_uniform_ordinary_alias_transpose_ODE_and_known_two_level_contrast_count_boundary_20261223.md and its _independent_math_audit_20261223.md, with physical review optics_hard_annulus_arbitrary_shrinking_measurable_band_uniform_ordinary_alias_transpose_ODE_known_two_level_contrast_independent_physical_scope_audit_20261223.md.
- optics_quadrature_core_arbitrary_shrinking_measurable_band_explicit_bounded_DC_inverse_ordinary_alias_and_known_two_level_contrast_count_boundary_20261223.md and its _independent_math_audit_20261223.md, with physical review optics_quadrature_core_arbitrary_shrinking_measurable_band_bounded_DC_inverse_ordinary_alias_known_two_level_contrast_independent_physical_scope_audit_20261223.md.

Use the ordinary ds projection Pi onto V_p and let g_j=1_(B_j)−Pi 1_(B_j). The fixed finite Gram bound gives ||Pi 1_(B_j)||_infty≤C m_j, hence ||g_j||_infty≤C and ||g_j||_1≤C m_j. Solve L_0^* b_j=g_j with zero left jets through p−1. As audited, complete V_p compatibility forces zero right jets too, so compact zero extension and interior W^{p,1} approximation preserve the actual weak optical annihilation. The finite spectral coefficient bank f_(j,k)=A_k^* b_j, f_(j,0)=g_j, is uniformly bounded and for every physical radial frequency r satisfies the exact relation

∫ K(r,s) Σ_(k=0)^{J_*} r^(2k) f_(j,k)(s) ds =0.

Here K is that named pupil's true normalized OTF, not separately observed branches. For the directional bound below we additionally verify a useful uniform off-band estimate. The regular transpose companion ODE with zero initial data has fixed fundamental matrix integral solution against g_j. Its derivatives through p−1 obey a sup cap C||g_j||_1=O(m_j). The equation expresses b_j^(p) as fixed smooth bounded coefficient times g_j plus bounded linear combination of those lower derivatives. Therefore each f_(j,k) is a fixed smooth coefficient times g_j plus an O(m_j) uniform remainder. In particular

|f_(j,k)(s)|≤C throughout the actual band, and ≤C m_j for a.e. s outside B_j.   (5)

The constants are independent of the shape of either B. This only uses the actual regular inverse, no derivatives of the indicator or uniform source spectral smoothness.

Let p_* be one fixed smooth compact centered radial baseline with covariance mu I and strict positive support reserve; choose one fixed smooth centered radial compact unit bump chi within that reserve; T_chi=(partial_1²−partial_2²)chi. For j=1,2 use the actual spatial perturbation

P_j(s,x)=q(s)^-1 Σ_(k=0)^{J_*} f_(j,k)(s)(−Delta_x)^k T_chi(x).

All these have common compact spatial support, uniform amplitude, zero mass and centroid in every color. For any parameter vector c∈R² with ||c||_2≤1, choose one fixed sufficiently small amplitude epsilon>0 (independent of c,B_i,n,mark law) and use the two worlds p_±=p_*±epsilon Σ c_j P_j. They are actual nonnegative unit centered source profiles in the same fixed broad measurable-color prior; use q_min and the fixed finite spatial derivatives plus (5) for the uniform positive margin. Actual ordinary optical equality is exact by the weak relation above, Fourier uniqueness, and the same physical square; all true ordinary HIT/MISS fields match at every registered pose. No 1/m_i scaling of actual source amplitudes.

Each normalized selected covariance is

Sigma_i^±=mu I ±2 epsilon Σ_j A_ij c_j diag(1,−1),
A_ij=(1/m_i)∫_(B_i) g_j(s) ds.

The higher spatial derivatives vanish against quadratic tests. Because B_i disjoint, A_ii=|B_i|/m_i+O(m_i) and A_ij=O(m_j) for i≠j. Here 1/q_max≤|B_i|/m_i≤1/q_min, so A is a positive diagonal matrix with both entries ≥1/q_max plus a perturbation of operator norm O(m_1+m_2). It is uniformly invertible for small m_1+m_2. Hence for every ||c||_2=1 the joint pair of two scalar covariance first-diagonal entries, or two full Frobenius tensors, has gap at least a fixed Delta_*>0 independent of direction and the two measurable bands. For example the first-diagonal vector difference has norm 4 epsilon ||A c||≥2 epsilon/q_max eventually. Conversely bounded invertibility realizes arbitrary sufficiently small selected spin directions by bounded c. All selected mean/covariance positivity reserves hold uniformly by choosing epsilon small once. This is a uniform genuine **target alias basis**; it is not a statement of arbitrary prescribed optical field differences in the two selected groups.

## 5. Actual directional mark lower and what the Gram matrix does not show

For each pose p and basis j let L_ij(p) be the normalized B_i raw-capture difference J_i^+−J_i^− divided by m_i from the actual pair parameter c=e_j, with the fixed epsilon of §4. Then the normalized 2-vector of group capture differences for an arbitrary c is exactly L(p)c by linearity of the true physical intensity and square capture. From (5), q^-1 bounded and convolution with a nonnegative unit intensity, bounding capture by spatial L¹ norm of the perturbation gives

|L_ii(p)|≤C,     |L_ij(p)|≤C m_j (i≠j),                     (6)

uniform over every allowed p. In fact each actual color perturbation in pair j is O(m_j) outside B_j in L¹ by (5); integrating over B_i and dividing by m_i proves the off-diagonal estimate. There is no assertion that L_11(p)=L_22(p).

Both worlds have identical H, hence ΔJ_0=−ΔJ_1−ΔJ_2 and true MISS unchanged. The actual mark density difference relative to a is

δ g_p=ΔJ_1 d_1+ΔJ_2 d_2=(L(p)c)^T e(x).

A common fixed j_*>0 bounds actual prelabel HIT and MISS from below over the compact actual pose, source-position and color ranges (positive actual normalized square/complement probability before integration of unit sources). Therefore g_p^±=Σ J_i^± r_i≥j_* Σ m_i r_i=j_* a.e. with true MISS≥j_*. As in the audited measure-level single-band proof, actual full law KL≤Pearson, including the unchanged MISS, so

KL(P_p^+||P_p^−) ≤ (1/j_*) ∫ |δ g_p|² da
                 = (1/j_*) c^T L(p)^T G L(p)c.              (7)

All source and policy kernels are measurable; every allowed causal predictable shared-history pose/stop policy gives full transcript KL≤(n/j_*) sup_p c^T L(p)^T G L(p)c. The true n cap is the only number of fresh observations. A separately charged reference adds no information here only if its actual conditional law is identical across this pair. Use the fixed gap Delta_* from §4, common-submeasure squared midpoint inequality and Jensen affinity/TV argument:

R_n^* ≥ (Delta_* /(2 sqrt(2))) exp[−(n/(2j_*)) sup_p c^T L(p)^T G L(p)c]

for every unit c. Thus for this explicit physical alias family a necessary condition for uniform joint consistency is

n inf_(||c||=1) sup_(allowed p) c^T L(p)^T G L(p)c → ∞.       (8)

If the infimum is not attained, choose directions approximating it within 1/n; the same bounded-subsequence reasoning works. Under the fixed bounded response estimates the expression is finite and continuous in c, so the compact circle also permits taking a minimizer. This is an actual directional two-point lower family, not an assertion that (8) is sufficient.

One useful explicit necessary consequence for arbitrary measurable B_i follows by c=e_j and (6). For any PSD G, |G_12|≤sqrt(G_11 G_22), and hence x^T G x≤2 G_11 x_1²+2 G_22 x_2². With constants independent of both small masses,

sup_p e_j^T L(p)^T G L(p)e_j ≤ C_2 (G_jj+m_j² G_kk),   k≠j.

Therefore joint consistency requires for both j=1,2 that

n (G_jj + m_j² G_kk) → ∞.                                    (9)

This is a necessary bound, possibly weak when cross-group terms are amplified. When the bands are constrained inside two fixed disjoint positive spectral subintervals, choose a localized version of the same DC adjoint projection/inverse on the fixed subinterval containing B_j (regular operator, corresponding complete kernel restriction, compact W^{p,1} approximation strictly inside it). The coefficient perturbation vanishes outside that subinterval, and the other selected band has exactly unchanged true profile. Then L_kj=0 and pair j has the same fixed selected-target gap as above. This yields the stronger necessary condition n G_jj→∞ for each j in this separated-support subclass, not in arbitrary interlaced B. All these are genuine actual source pairs, not independent arbitrary mark-field changes.

Critically, even though A in §4 is uniformly invertible, this is a covariance response matrix, not the matrix L(p) of full optical responses. Choosing c in a small-eigenvalue direction of G need not force L(p)c to stay in that direction at every actual pose. Rather (7) contains G sandwiched by the actual optical L(p); the diagonal functions can depend on band location and optics. Thus (8) cannot be replaced by necessity of n lambda_min(G)→∞ using this proof. Likewise direct-score infeasibility at a singular G does not establish full-field optical nonidentifiability. This is a precise separation between a known membership mark score inverse and the actual pose-dependent optical source information; see the separate rank-deficient phase-core example if independently reviewed. No matching multiband necessity/sufficiency claim is inferred here.

## 6. Scope and proof status

This uses only the two accepted fixed-pupil scalar weak-adjoint families, separate actual selected positive sources, all true marks/MISS, bounded causal policies for lower and one actual fixed iid policy for upper. The one-band arbitrary measurable shrinking-set exact consistency theorem remains unchanged. The novel two-target score matrix, uniform L¹-to-off-band coefficient estimate, actual direction lower and separated-subinterval specialization require independent review. The reviewed single-band standard-Borel score/measure channel precursor is optics_known_annular_models_standard_Borel_band_conditioned_HIT_mark_channel_L2_score_and_true_count_consistency_corollary_20261223.md and its independent Response math audit optics_known_annular_models_standard_Borel_band_conditioned_HIT_marks_independent_response_audit_20261223.md.

No arbitrary many-band extension, unknown optical or mark calibration, arbitrary s-dependent masks within each group, different spatial kernels, additional reference assumptions, sharp minimax rate, practical dose or real physical implementation. No numerical, data or optical execution.
