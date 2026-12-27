**Archive status 2026-12-24: independent mathematical and physical-scope reviews PASS within the stated model.** Original historical candidate language below is retained with this updated review status. No physical validation, priority certification, or execution follows.

# Noncentral outer-only collar: two known separated spectral windows may be identifiable from a union HIT tag even when all-active guards fail

**New analytic candidate for independent review.** One true union HIT label, same actual normalized known hard-annular or quadrature-core pupil, two fixed disjoint spectral windows. We exploit a different noncentral optical collar where the earlier window has only its physical outer clear branch active (inner and, for hard annulus, mixed overlap extinct), and the later window is fully extinct. This can occur even when the windows are very close and the preceding all-active separation guards fail. Recover each true selected covariance and an actual comparable-mass true-count consistency criterion using the same reviewed linear interpolation machinery. No new label, arbitrary interlaced-mask result, growing-band-count, closing-gap, sharp finite RMSE or real filter/device claim. No execution.

## 1. Actual normalized pupils and outer-only physical gate

Fix either of the named known normalized pupils:
- quadrature core D_1+i beta D_rho, beta>0,0<rho<1 fixed, actual normalized OTF
  K_q(y)=[H_c(y)+beta²rho² H_c(y/rho)]/(1+beta²rho²);
- hard annulus D_1−D_rho, fixed 0<rho<1, actual normalized OTF
  K_a(y)=[H_c(y)+rho² H_c(y/rho)−2 C_rho(y)]/(1−rho²).

Here y=r s with reciprocal outer-cutoff variable s in the fixed positive compact band, H_c is actual clipped clear OTF (zero for y≥1), and C_rho is the unit-area-normalized mixed overlap of a radius-one disk and a radius-rho disk displaced by distance 2y. The latter is saturated rho² for y≤(1−rho)/2 and extinct for y≥(1+rho)/2. All of these are true normalized single-pupil autocorrelations; no measured separate branch outputs.

For concision define known constants

b_rho=rho, Z=1+beta²rho²        for the quadrature core,
b_rho=(1+rho)/2, Z=1−rho²        for the hard annulus.

Both satisfy b_rho<1. On the strictly positive range

                           b_rho<y<1

the **actual physical normalized transfer** is simply

                           K(y)=H_c(y)/Z.                    (1)

Indeed inner clear is extinct when y>rho (true for both cases), and in the hard annulus the mixed overlap is also extinct when y>(1+rho)/2. The outer clear remains active. This is a physical outer-only regime, different from the previously used central-active regimes. At y>1 the entire actual transfer is zero. The total mass normalization Z remains the actual original normalized pupil factor, not an extra independently normalized observed clear branch.

Keep known normalized positive continuous true admitted photon spectrum q(s) on [L,U]⊂(0,∞), unit declared admitted gain, known zero chromatic displacement, fixed registered physical square, common compact spatial support and fixed bounded allowed poses containing a genuine real iid fitting square. Conditional unit source laws independently measurable with color, with fixed common positive smooth spatial perturbation reserve for the lower. Target is each true selected preoptical covariance; any physical normalized shear interpretation needs its separately stipulated selected-target isotropy/support and positive tensor margin. No arbitrary optical uncertainty or restricted spatial templates.

## 2. New fixed outer-only isolating collar

Take two ordered fixed nonempty windows [l_1,u_1],[l_2,u_2] inside [L,U] such that

               u_1<l_2,          b_rho u_1<l_1.             (2)

They are strictly disjoint in s; the first window is narrow enough relative to its own color scale for an all-outer-active, all-other-branches-extinct range. No all-active intergroup condition such as u_1<rho l_2 or u_1<c_rho l_2 is assumed. At each experiment take any known measurable selected B_i⊂[l_i,u_i] with known prewindow masses m_i>0. Let m=m_1+m_2, B_0 complement. The true union indicator h=1_(B_1∪B_2) conditional on HIT gives one actual category law

T=J_1+J_2,    O=J_0,    M=1−J_0−J_1−J_2,

where J_i are the true raw group square-capture fields. The two groups share the same actual union label; no individual group tag on any true event. Known prewindow m_i normalize the target source covariances, not observed T counts.

Condition (2) gives one genuinely nonempty fixed strict real radial interval

I=(max{1/l_2,b_rho/l_1}, 1/u_1).                              (3)

For all r∈I and s∈B_2, rs>1, so the entire actual B_2 optical transfer is extinct. For every s∈B_1, b_rho<rs<1, so exactly the physical outer clear part (1) is active. Neither an unobserved subtraction of inner/cross fields, nor continuation of a central constant-cross branch through a partial region, is required. The entire observed union transform in this collar is one genuine outer-only group contribution.

A concrete positive example with fixed q on [1,4], rho=1/2 (beta=1 for phase core), B_1⊂[1,11/10], B_2⊂[6/5,13/10]. These are close distinct spectral windows, whose optical supports overlap extensively at lower frequencies. For either pupil the inequality b_rho u_1<1 holds (hard-annular b_rho=3/4 is the stricter of the two), and (3) contains the fixed interval (5/6,10/11). The earlier fully-active cross-group guard fails even for phase core, since u_1=1.1 >rho l_2=0.6; likewise hard-annular central-saturation guard fails. Thus this is genuinely a different noncentral route, not the old theorem with renamed spectral windows. The example uses the actual normalized pupils and no additional physical observations.

For narrow shrinking intervals about distinct fixed interior colors, the within-first-window width condition is eventually automatic because b_rho<1; the disjoint separation still must have a fixed positive gap for the uniform quantitative statement below.

## 3. Exact complete union pose law identifies both selected covariances

Equality of actual union T mean fields on a nonempty open registered 2D pose patch implies equality globally by compact optical Fourier bandwidth and real analyticity. Their true raw Fourier transforms are integrable spatial capture transforms times the known square factor. Division at its nonzero points and continuity through its zeros imply equality of actual pre-square union transforms on real k. Equivalently use small protected real subintervals of (3) off the isolated square zeros along each ray. This is uniqueness of actual complete pose laws, not actual recorded Fourier samples.

Fix a real unit ray e and Phi_s(t)=∫ exp(−it e·x) f_s(dx), entire by compact support. Let P(z) be the analytic active clear signed germ on |z|<1, P(z)+P(−z)=2. In the positive actual outer-only collar I, the genuine union pre-square field is exactly

A_1^+(t)=(1/Z)∫_(B_1)q(s) P(ts) Phi_s(t)ds.

In the negative mirror −I it is

A_1^−(t)=(1/Z)∫_(B_1)q(s) P(−ts) Phi_s(t)ds.

These are analytic outer-only germs on the disk |t|<1/u_1 (ordinary clear branch), by dominated integration using compact source support. They are **not** the full physical B_1 transfer at central frequencies, where its other pupil terms may be active. We infer these mathematical outer-component functions from the actual field only on the physical regime where the formula genuinely equals that field. Identity theorem gives their equal analytic extensions to their common disk for any equal-union-law pair. Thus their arithmetic average multiplied by known Z is the actual unnormalized first selected source characteristic:

(Z/2)(A_1^+(t)+A_1^−(t))=∫_(B_1)q(s)Phi_s(t)ds.              (4)

Both germs share exactly the same signed source factor. The derivatives at zero give B_1 raw first/second moments on each ray; axes and diagonal yield vector and symmetric tensor. Divide by true m_1 and center once. This does not assume the physical central B_1 OTF equals its outer-only analytic extension.

Next the actual union field near zero has its real central signed analytic branches for the full normalized pupil. For phase core both clear terms active below rho/U; hard annulus both clear terms active and cross saturated for r<min(rho,(1−rho)/2)/U. At equal signed argument the arithmetic average of those true normalized pupil central analytic kernels is one: for phase core [P(t s)+P(−t s)+beta²rho²(P(t s/rho)+P(−t s/rho))]/[2(1+beta²rho²)]=1; for hard annulus similarly the known −2rho² saturation term in each plus/minus kernel gives [2+2rho²−4rho²]/[2(1−rho²)]=1. Thus the actual central union signed average gives the unnormalized whole selected union source moments. Subtract the already identified B_1 raw moment vector/tensor from those union raw rows, leaving B_2 raw moments; only then divide by its known m_2 and center. No subtraction of centered covariances or inferred actual clipped optical field.

Hence the one actual union T field on an open pose patch identifies both selected covariances under (2), although the direct membership mark rows are identical and their simultaneous direct-score Gram rank one. There are no additional source constraints coupling per-color morphologies, and no arbitrary color profile recovery is claimed. Outer-only signed averaging at noncentral frequencies is sufficient for the first band's raw source rows and central union averaging then gives the second.

## 4. Quantitative fixed-guard actual iid score corollary

Retain the fixed windows and gap in (2)–(3), fixed known pupil and fixed source/pose ranges, and let m_i→0 through known measurable subsets inside these windows. At n true fresh iid uniform poses on the genuine fixed fitting square, observe one T/O/M each incident, including MISS poses. Use raw union score 1_T, zero on O/M, and the same total-degree-J probability-orthonormal Legendre coefficient estimates hat c. They estimate unnormalized actual T field coefficients c unbiasedly with joint covariance PSD≤(m/n)I, m=m_1+m_2, because T≤m pointwise. No conditional T sample.

Use the independently reviewed real-pose Legendre and compact flat-top node functional stages, normalized by known m only in the population argument. The field T/m has positive probability mixture q1_union/m, fixed compact bandwidth/support, uniform Fourier and analytic bounds. These deterministic stages require only a fixed real guarded interval with uniform local holomorphic neighborhood of the **actual** normalized Fourier transform. At any chosen protected subinterval of the outer-only collar I (and its opposite on the ray), aligned with nonzero actual square factor, B_2 is strictly extinct and every inner/cross term of B_1 is strictly extinct with fixed margin. The actual union real Fourier transform there is represented by the single active analytic outer term (1), times compact-source characteristic, square factor and known origin phase. Local complex radial square-root continuation at fixed nonzero real frequencies and the uniform optical margin give the required local holomorphic tube; extinct actual terms are identically zero on that real neighborhood, hence their local continuation is zero. The true physical union function is not treated as analytic through intervening cutoff edges. The central signed union node intervals likewise have a uniform fully active (and hard-annular saturated) margin. These are precisely the actual local tube hypotheses.

Thus the normalized c/m protected **real Fourier node approximation functionals** have deterministic bias C exp(−c_0J) and Euclidean weight norm C exp[J log(J+1)+C_0J] as in the audited hard-annular direct Legendre/flat-top proof and its weighted field variants. The known Z factor is fixed. From the actual outer-only node intervals use the fixed finite analytic interpolation chain of the independently reviewed phase-core two-window quantitative proof, now in the outer-only germ disk |t|<1/u_1: fixed protected center c∈I and sufficiently small h>0 such that the initial radius-h nodes are protected and the moving radius-8h contours down to zero remain inside |t|<1/u_1; finite step shifts ≤h. For degree k at each step, evaluation on the next radius-2h disk has Lagrange basis sum ≤(4e)^k and exact Cauchy interpolation remainder ≤C(4/7)^(k+1). Choose successively small positive fixed degree fractions k=floor(theta J) to maintain exp(−cJ) errors through the finite chain; multiplication of linear coefficient norms is exp[O(J)] only. The same negative mirror chain recovers the other signed branch. Thus (4) yields B_1 raw moment weights from actual normalized union c/m; a standard central signed interpolation for total union moments followed by **raw moment subtraction** gives B_2 weights. This is the same audited finite-chain mathematics, with the different physical outer-only starting intervals and larger outer analytic domain.

Exact preceding quantitative donor and math receipts:
optics_quadrature_core_union_HIT_tag_fixed_separated_two_shrinking_bands_linear_collar_moment_scores_and_comparable_mass_true_count_boundary_20261223.md, its _independent_math_audit_20261223.md and _independent_redteam_audit_20261223.md; both true pupil central normalized-field score stages previously reviewed. The new outer-only geometry above has its own actual proof; we do not assume the old B_1 two-clear germ on this collar.

Consequently each needed raw group moment has known linear coefficient vector ell with deterministic unnormalized bias ≤C m exp(−cJ) when applied to c, and Euclidean norm ≤C exp[J log(J+1)+C'J]. Actual variance of ell^T hat c is at most (m/n)||ell||². Divide by respective known m_i for normalized selected moments; componentwise unconditional RMSE is bounded by

C(m/m_i)[exp(−cJ)+exp[J log(J+1)+C'J]/sqrt(nm)].

Finite polarization, bounded compact-support moment clipping and centering separately for the two groups preserve the same convergence. Both covariance estimates use the same actual true n records. Under comparable shrinking mass guard m_i/m≥gamma>0, N=nm→∞ gives actual uniform iid consistency by J=floor[zeta log N/loglog N], fixed 0<zeta<1/2. No matched arbitrary unequal-mass criterion inferred.

For necessity in the same broad class, vary only B_j by a fixed small actual positive centered spatial spin perturbation on a common radial baseline, as the independently proven perfect-band/local true latent coupling lower. The true normalized selected covariance gap is fixed positive, other selected target unchanged, and source worlds identical for every other color. For any common bounded causal true n-cap policy, couple common latent fresh incident colors and identical actual outside-B_j T/O/M kernels, so complete records agree on the event none of the n incident colors is in B_j of probability (1−m_j)^n. The true labels on other selected group's HITs remain union T and are the same across this pair. This gives a constant positive risk lower on bounded subsequences n min(m_i), independent of whether the full optical law is exact-identifiable. Under comparability it matches the sufficient true count divergence

                           n(m_1+m_2)→∞.

This is the actual consistency criterion for these fixed two-window outer-only guards, not a matching finite RMSE rate. It does not require the earlier fully-active cross-group spacing and uses no extra tag or photon.

## 5. Precise remaining limitation

The outer-only collar argument yields B_1's outer clear signed germs and hence its raw selected source moments. It does **not** by itself reconstruct that group's true full per-pupil active-plus-inner/cross optical field for use at an arbitrary later collar. For example P(st) weighted by the source characteristic Phi_s(t) cannot be turned into the inner germ merely by replacing t with t/rho: doing so also changes the source characteristic to Phi_s(t/rho), which is generally different and correlated with color. Hard-annular mixed overlap would create an additional missing spectral-source field. Thus a longer-group recursive subtraction at a later interval where one of these missing components is physically active requires another genuine optical argument (or further strong guards ensuring only earlier outer contributions there). The present two-group final raw subtraction needs none of that. In particular we do not infer arbitrary interlaced/overlapping convex-hull spectral sets, touching windows, arbitrary larger within-band widths, unknown calibration, vanishing actual optical gaps, or all masks from the sufficient geometry (2). The exact availability of these outer-only physical collars is a new sufficient route beyond central full-branch guards, not proof that those old conditions were necessary or of a universal exact multi-band classification.

Independent reviews requested for actual outer-only physical gate, analytic source factor/normalization signs, adaptation of fixed-node local flat-top/finite chain and true-count comparable upper/lower. No numerical, optical execution, hardware or new experiment.
