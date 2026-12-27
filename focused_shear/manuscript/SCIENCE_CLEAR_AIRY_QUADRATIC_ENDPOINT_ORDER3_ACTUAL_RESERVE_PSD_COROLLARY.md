# Quadratic endpoint mark: one weighted field, joint order three, and exact integrated true-count score envelope

**Archive v119 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

**Author-ready short corollary for independent review.** This instantiates the already reviewed positive-ratio endpoint theorem in the fixed clear-Airy two-target chart. It gives a tighter actual per-opportunity score envelope than the maximal proportional quadratic mark and an exact covariance-matrix improvement for the SAME linear coefficient estimator. It does not assert a finite-dose risk ordering for nonlinear centered covariance, or global mask optimality. No numerical or optical execution.

## 1. Same actual chart, legal endpoint row

True incident κ uniform [1,2], s=1/κ∈[1/2,1], q(s)=s^−2, fixed known source-independent prewindow survival eta(s)=s. The finite surviving measure is λ(ds)=q(s)eta(s)ds=ds/s, Z=λ(I)=log2. Fixed separately normalized known clear-Airy centered pupil upon survival, zero known chromatic displacement, fixed actual registered square, arbitrary measurable true conditional spatial probabilities on common compact support. Let J_s(p) be the surviving-color square-HIT probability, 0≤J_s≤1. Every true incidence is charged before survival and crop. One actual T/O/M record, total H=T+O, true MISS includes losses and crop. No separate ordinary photon, recovered lost-source spatial readout or captured normalization.

Targets τ_1=(8/3)s³, τ_2=(24/7)s⁴ are normalized at true incidence q. In the established quadratic redesign, the single normalized weighted field required for both is
    a_R(s)=(8/3)s²,    ∫a_R dλ=1,
    f_R(p)=∫ a_R(s)J_s(p)dλ(s).
Its surviving ratio endpoints l=2/3, u=8/3. Choose the actual legal same-HIT probability
    h_E(s)=(a_R(s)−l)/(u−l)=(4s²−1)/3∈[0,1] .
Then use one mark score Y_E=u on T, l on residual actual HIT O, 0 on true MISS. Its conditional color mean on actual HIT is l+(u−l)h_E=a_R, so E[Y_E|p]=f_R(p) exactly. This is the required normalized τ_1 field on true q; the two score values belong to one category outcome per true incidence. The normalized field is identical to that of the maximal proportional mask h_P=s² with score Y_P=u·1_T (since its true prewindow tag mass is ∫s² dλ=3/8). This comparison holds at actual physical registered poses, not after choosing a captured-only population.

## 2. One weighted field recovers both through signed order three

By the accepted redesigned quadratic theorem and its actual score transfer
optics_clear_Airy_known_eta_two_targets_fixed_affine_tag_signed_DC_order5_sharp_finite_jet_obstruction_vs_order2_direct_scores_20261224.md
and
SCIENCE_CLEAR_AIRY_QUADRATIC_TAG_ACTUAL_ORDER3_UPPER_RESERVES.md ,
the true signed clear central germs of this SAME normalized f_R are
    Fbar^±(t)=(8/3)∫ w(s)s² P(±st)Φ_s(te)ds,
where Φ_s is the true conditional spatial Fourier factor in the same signed direction and P the clear active analytic primitive. The first target characteristic is (Fbar^++Fbar^-)/2. For the second target, its desired known characteristic coefficients through degree two are exactly
    [t^k]G_2=(9/7)(π/8)[t^(k+1)](Fbar^-−Fbar^+)+
                 1_{k=2}·31/280,   k=1,2 .
This follows from the same known odd clear branch expansion, with the pure spectral mass I5=∫w s⁵ ds=31/160, and the normalized factor (24/7)(3/8)=9/7. The true target zero masses are one. Thus a single actual weighted score field suffices through fixed signed germ order three; evaluate only these named finite coefficients, never divide noisy data by t. Axes and diagonal give true means and raw second tensors, then separate centering. No change to the audited guarded real-pose interpolation proof is needed, since it acts on this identical normalized field; neither complex data nor a central field oracle is observed.

## 3. Exact integrated second-moment envelope and strict actual covariance PSD gap

For the endpoint mark the per-color conditional second score value on HIT is
    l²+(u²−l²)h_E(s)=(l+u)a_R(s)−lu≥0.
Consequently at each actual registered pose
    E[Y_E²|p] = ∫ [(l+u)a_R(s)−lu] J_s(p)dλ
               =(l+u) f_R(p) − lu H(p),
    H(p)=∫ J_s(p)dλ(s)  (the ordinary actual HIT mean).
Since the colorwise second-score integrand is nonnegative and J_s≤1, its exact no-crop integrated upper is
    V_E=(l+u)∫a_R dλ−lu Z
       =10/3−(16/9)log2.                                  (1)
This is an explicit uniform per-true-incidence SECOND-MOMENT envelope, not a measured actual variance (the conditional covariance also subtracts the squared mean). In the proportional h_P=s² design, E[Y_P²|p]=u f_R(p)≤u and V_P=u=8/3. Hence
    V_P−V_E = (2/3)[(8/3)log2−1]>0,
since log2>3/8. The score envelope improvement is symbolic, not a target-risk percentage.

The stronger pointwise actual difference is
    E[Y_P²|p]−E[Y_E²|p]
       = l∫ (u−a_R(s)) J_s(p)dλ(s) .
Use the same fixed compact true source/pose/color range and known point-square capture floor j_*>0, whose positivity follows from continuity of actual capture and nonzero nonnegative analytic PSF on every nonempty open square (as the earlier independent endpoint proof specifies). Integrating the true point-source capture lower over each conditional spatial probability yields J_s(p)≥j_* throughout the fixed fitting square. It follows that the above actual second-moment difference is at least
    δ=j_* l(uZ−1)=j_* (V_P−V_E)>0.                        (2)
The scores have the same conditional mean f_R, so this is also the conditional variance difference. Neither J_s nor its point floor is being measured or fitted by the estimator; it is the fixed-model mathematical reserve. It does not imply a real instrument's numerical performance.

Take the same actual iid uniform registered-pose distribution π on the fixed nonempty real fitting square and n true opportunities in each design. The same real Legendre basis ψ is orthonormal in this probability measure. Define each unbiased empirical coefficient vector hat c=(1/n)Σ Y_r ψ(p_r) using the respective actual mark score; their common population c is ∫ f_R ψ dπ. Equation (1) gives
    Cov(hat c_E) ⪯ (V_E/n) I.
The common mean outer product cancels in the actual covariance difference, independent of category correlations within each shot:
    Cov(hat c_P)−Cov(hat c_E)
       =(1/n)∫ [E(Y_P²|p)−E(Y_E²|p)] ψψ^T dπ
       ⪰ (δ/n) I.                                        (3)
This is the precise same-score estimator raw coefficient PSD improvement, with every true incident and MISS charged. Any fixed nonzero linear raw moment functional using the identical normalized f_R and same deterministic order-J adjoint has strictly smaller variance under endpoint marking, identical optical population approximation bias, and the sufficient upper variance reserve can replace 8/3 by V_E. Known additive mass correction constants do not affect its variance. The prior actual iid guarded real-pose moment upper therefore transfers with the same population bias and variance term C exp[Jlog(J+1)+C′J]sqrt(V_E/n), and the same sufficient asymptotic subpower order. No nonlinear risk ranking after bounded projection, separate centering, or optional shear normalization follows from (3).

The conditional mark law also directly simulates h_P=s²: keep an endpoint T as T, relabel endpoint O as T with probability 1/4 and otherwise O, leave true MISS unchanged. Then h_P=1/4+(3/4)h_E=s². The preceding family note already proves thinning from h_P to c s² for c≤1. This is a simple source-independent one-incidence garbling of actual records, not a comparison to arbitrary unrelated masks/operators or new spatial data.

## Scope

Fixed known calibrated color survival and centered surviving pupil, one target-dependent endpoint tag with positive lower normalized ratio, same actual normalized weighted field and same fixed fitting-square iid coefficient estimator, joint covariance summaries read through signed order three. Exact second-moment reserve (1) and actual PSD gap (3) are the only quantitative improvement claims. No final nonlinear covariance/shear risk ratio, general optimal mask assertion, practical resource/real filter prescription, unknown efficiency or external calibration claim. Independent algebra/physical scope review requested. No execution.
