# One affine clear-Airy HIT tag: actual shared-iid two-covariance upper via fixed signed coefficients through order five

**Archive v117 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

**Author finite-count transfer candidate; independent review requested.** This supplies a deterministic actual-count estimator for Response's explicit exact one full-field tag versus three pointwise direct HIT categories fixture. It reuses the independently audited real-pose Legendre/guarded Fourier/signed interpolation proof and checks all its hypotheses in the particular nonunit-efficiency clear-Airy chart. The higher germ orders are read as finite coefficients of controlled analytic interpolants, not as noisy divisions at DC or supplied complex Fourier data. Both designs admit a same-true-n consistency upper of subpower order; no finite-dose superiority, sharp rate, architecture or execution.

## 1. Same fixed actual calibrated law and two normalized targets

Use exactly Response's fixture
optics_clear_Airy_known_eta_two_target_covariances_one_full_field_tag_vs_three_direct_HIT_scores_exact_contrast_20261224.md .
Its exact construction has physical scope PASS and separate math review pending at the time of the author request; the needed coefficient algebra is repeated below. True incident cutoff κ uniform on [1,2]; s=1/κ∈[1/2,1], q(s)=s^−2 normalized true incidence. Known source-independent prewindow efficiency η(s)=s, so w(s)=q(s)η(s)=1/s. Known normalized clear-disk Airy intensity kernel conditional on survival, zero known chromatic displacement, fixed registered positive native square Q, actual clear transfer H_c(s|k|). The broad source class consists of independently measurable unit compact conditional probabilities μ_s with common fixed spatial support |x|≤R. For covariance recovery no per-color radial shape, centroid, or derivative prior is needed. Additional positive selected-tensor/intrinsic-isotropy reserves only if reading a derived physical shear, not assumed here.

One actual conditional HIT mask
    h(s)=s/2∈[1/4,1/2]
produces exactly T, O, MISS probabilities at each pose p, with
    T(p)=∫ w(s) h(s) J_s(p)ds,
    O(p)=∫ w(s)(1−h(s)) J_s(p)ds,
    MISS=1−T−O,
actual ordinary survival-and-crop HIT H=T∪O. Here J_s(p) is the known-kernel native-square hit probability of that true conditional source upon survival. Lost photons and crop misses are all charged, one true output per fresh true incident; no recovered spatial observation of an efficiency loss. We use n true iid poses uniform on one fixed real fitting square p0+[−b,b]^2 of positive b, recorded also on MISS; true incident colors and calibrated conditional outcomes fresh on these independent opportunities.

The two true incident normalized weights are
    τ_1(s)=(8/3)s³,      τ_2(s)=(24/7)s⁴,
with ∫q τ_i=1. They correspond to surviving-weight ratios a_1=(8/3)s², a_2=(24/7)s³. Each target Σ_i is the central covariance of ∫qτ_i μ_s ds, not a captured or survivor-normalized target. Both are estimated on the SAME n actual observations, not independent target streams.

## 2. Actual two raw-field coefficient vectors and shared true-count covariance

Let g be either 1 or s and let
    m_g=∫_{1/2}^1 w(s)g(s)ds,
    J_g(p)=∫ w(s)g(s)J_s(p)ds.
Then m_1=log 2, m_s=1/2. The actual H-indicator has expectation J_1; twice the actual T-indicator has expectation J_s. For the normalized raw means f_g(x)=J_g(p0+x)/m_g, take one-shot scores
    Y_1=1_H/m_1,
    Y_s=2·1_T/m_s=4·1_T.
These are simply two scores of the single actual T/O/M outcome, with no conditioning on H or T. Each normalized raw mean is the same color-dependent known kernel reweighted by the normalized probability w(s)g(s)ds/m_g; the known m_g are prewindow survival-weight normalization constants. Since 0≤J_s(p)≤1, each f_g lies in [0,1].

Consequently
    E[Y_1|p]=f_1(p−p0),    E[Y_s|p]=f_s(p−p0),
    E[Y_1²|p]≤1/m_1,      E[Y_s²|p]≤2/m_s=4.
Let ψ_alpha be the usual real orthonormal total-degree≤J tensor Legendre polynomials on the fixed fitting-square UNIFORM PROBABILITY measure (as in the audited donor). For g=1,s estimate c_(g,alpha)=∫ f_g ψ_alpha by
    hat c_(g,alpha)=n^−1 Σ_{r=1}^n Y_(g,r) ψ_alpha(p_r−p0).
Every coefficient is unbiased. The two vector estimates have common shot correlations (H includes T); we do not assume independent rows. For any combined real/complex coefficient vectors v_1,v_s use |u+v|²≤2(|u|²+|v|²) conditionally and orthonormality in pose. Independence of the actual fresh incidences gives the entire joint block covariance bound
    E| v_1^*(hat c_1−c_1)+v_s^*(hat c_s−c_s)|²
        ≤(2/n)[(1/m_1)||v_1||²+(2/m_s)||v_s||²]
        ≤(8/n)(||v_1||²+||v_s||²).                         (1)
This is actual true-count noise, not n times a surviving count or three independent labels. Multiplying a row by its known m_g later is just deterministic scaling.

## 3. Legitimate fixed real-patch → guarded real Fourier → two analytic signed germ approximation

We use ONLY the independently audited deterministic population linear score mechanism of
optics_annular_matching_tag_explicit_actual_iid_direct_legendre_adjoint_moment_score_upper_20261223.md, §§3–6,
with formal independent review
optics_annular_matching_tag_explicit_actual_iid_direct_legendre_adjoint_moment_score_upper_independent_redteam_audit_20261223.md
and its reviewed guarded raw-field flat-top and signed-germ components in
optics_airy_annular_near_contact_actual_iid_strongest_upper_self_contained_reader_proof_20261223.md, §§2–3.
The annular collar/gap theorem itself is NOT transferred. Its fixed central real reconstruction and controlled signed-interpolation calculation has the following explicit hypotheses, verified here for each of the two normalized f_g.

* With known native square Fourier factor W(k), normalized f_g has real Fourier transform equal to the known translation phase times W(k)∫(wg/m_g)H_c(s|k|)Φ_s(k)ds, where Φ_s is the true conditional source Fourier characteristic. Its actual compact optical bandwidth is |k|≤2 because s≥1/2. The real transform is bounded by fixed |Q|, and has fixed uniform L1 bound because of this bandwidth. Spatial integral is |Q|. The donor uses pitch-one area for convenience; a different fixed known positive native square area simply multiplies these uniform bound constants. The Fourier spatial Taylor estimates on real pose balls have exactly the same total-degree factorial bound.

* Choose fixed a_0>0 small enough that 9a_0<1 and each signed fixed real interval ±[a_0,2a_0] on the two coordinate rays and their unit diagonal lies in a nonzero protected W neighborhood. Such a choice exists by W(0)=|Q|>0. A fixed small complex neighborhood of these nonzero guarded real nodes has a well-defined analytic radial square-root branch agreeing with the real radius, strictly inside the active clear domain for every fixed s∈[1/2,1]. The known active analytic primitive P and all compact-source Fourier factors are uniformly bounded there, as are the known W and pose-center phase. Holomorphic integration against the positive normalized probability (wg/m_g)ds preserves these uniform bounds without requiring analytic variation in s. No assertion of a holomorphic tube through the radial DC cusp or through a physical cutoff.

* Therefore the audited deterministic total-degree Legendre projection proof applies: its population projection Π_J f_g uniformly approximates the actual f_g on an expanding **mathematical** proof ball of radius R_J∼J with error C exp(−cJ), by the single factorial real Taylor bound on the original fitting square and known polynomial extrapolation norm. A compact flat-top window with signed Fourier-moment cancellations approximates the actual uniform guarded real Fourier nodes; its bias is also C exp(−cJ) by the fixed local analytic tube and real global Fourier bound. Evaluating the window coefficient functionals on Π_J f_g and dividing by the known W only at the guarded real nodes yields linear estimates (population input c_g) of the normalized actual pre-aperture real Fourier values there, with exponential bias and coefficient-vector Euclidean norm ≤C exp[J log(J+1)+C′J]. This is the explicit accepted donor construction, not extra measured real-frequency samples or a larger actual pose window.

For each fixed ray e and sign, the true unnormalized analytic germ after known scaling m_g is
    F_g^±(t)=∫_{1/2}^1 w(s)g(s) P(±st) Φ_s(t e) ds ,
where P is the central clear primitive, P(0)=1, P′(y)=−4 sqrt(1−y²)/π, P(−y)=2−P(y). Both germs are uniformly holomorphic on any fixed disk |t|<1. Each agrees with the actual physical pre-aperture Fourier restriction on the appropriate guarded real side. The source factor Φ_s(t e) is identical in both analytic formulas and not replaced by a conjugated source. There is no annular denominator or mixed term in this clear chart.

Now use the audited fixed signed-segment interpolation step explicitly. On each fixed signed interval take j_J+1 equally spaced real-frequency nodes, j_J=floor(θJ) with sufficiently small fixed θ>0. The Lagrange basis-sum bound (5e)^(j_J) on the fixed output disk containing |t|≤a_0/2 and the contour remainder C(5/13)^(j_J+1) on the protected analytic disk are from the reviewed donor. Apply this to the population linear node approximations above, multiply by the known m_g. Thus the two actual signed interpolants for each g, as linear functions of the real coefficient vector, approximate F_g^± uniformly on a fixed central disk with bias C exp(−cJ), using θ small enough that real-node exponential error dominates basis amplification. Their component coefficient norms on this central disk remain ≤C exp[J log(J+1)+C′J].

Finally on any fixed smaller central circle |t|=r_c>0, Cauchy's coefficient formula for orders j=0,...,5 reads
    [t^j]F = (2πi)^−1 ∮ F(t) t^(−j−1)dt .
For the population interpolants' bias this introduces at most the fixed factor r_c^−j, and for the real-input linear weight norm it introduces the same fixed factor times the interpolation basis-sum bound. Since j≤5 is fixed, the reviewed proof for derivative orders 1,2 extends to this finite coefficient set directly, with no growth in J beyond the already established exp[JlogJ+C′J]. Therefore for each ray and sign, each of these finite scalar coefficient estimates built from hat c_g has deterministic bias ≤C exp(−cJ) and real-input (possibly complex output) coefficient-vector norm ≤C exp[J log(J+1)+C′J]. Use real/imaginary combinations for real physical moments. This is a proved finite fixed-order continuation transfer from actual bounded real-pose data, not using unobserved complex fields as observations.

## 4. Known unit-mass corrections, exact finite coefficients through order five

For any known weight g(s), put M_g(t)=∫w(s)g(s)Φ_s(t e)ds; a subscript such as s³g denotes multiplication of the weight, not a derivative or exponent index. Define E_g=(F_g^++F_g^-)/2 and D_g=F_g^-−F_g^+. The clear Taylor expansion gives
    U_g(t)=(π/(8t))D_g(t)
           =M_{s g}(t)−(t²/6)M_{s³ g}(t)
                           −(t⁴/40)M_{s⁵ g}(t)+O(t⁶),
and E_g=M_g. The apparent division by t is removable for the TRUE analytic germs. The donor's exact two target combinations are
    B_2(t)=U_s(t)+(t²/6) I_4
            =∫w s² Φ_s(t e)ds+O(t³),
    B_3(t)=−6[U_1(t)−E_s(t)]/t²−(3t²/20) I_5
            =∫w s³ Φ_s(t e)ds+O(t³),
where the known unit-conditional-mass corrections are
    I_4=∫w s⁴ ds=∫_(1/2)^1 s³ ds=15/64,
    I_5=∫w s⁵ ds=∫_(1/2)^1 s⁴ ds=31/160.
In B_2 the t² unknown characteristic's constant is I_4; in B_3 subtraction cancels the whole M_s characteristic (not merely a known moment), leaving M_{s³}+(3/20)t²M_{s⁵}+O(t⁴) for the true removable quotient. The known I_5 removes its degree-two correction. These signs are those of the true clear expansion P(y)=1−4y/π+2y³/(3π)+y⁵/(10π)+O(y⁷).

**Finite-data implementation must not divide noisy approximants by t.** For k=1,2 extract the following fixed linear/affine coefficient combinations from the four interpreted signed germ interpolants (each coefficient with the certified bound from Section 3):
    [t^k]B_2 =
       (π/8)[t^(k+1)] D_s + 1_{k=2} I_4/6 ,
    [t^k]B_3 =
       −6{(π/8)[t^(k+3)] D_1
                  − (1/2)[t^(k+2)](F_s^++F_s^-)}
       −1_{k=2}(3/20) I_5 .                               (2)
The maximum needed germ order is k+3≤5. The known normalization corrections are constants added exactly; no fitted higher source moment. Equations (2) apply to the desired true coefficients and define the corresponding estimators as linear weights plus known constants. If noisy interpolants do not themselves satisfy a removable division identity, this does NOT affect the estimator: the relevant coefficients are read directly by (2), never by numerical quotient at t=0.

Multiply these two rows respectively by 8/3 and 24/7 for the true normalized target characteristics. Their known zero-order masses are one: ∫w s²=3/8 and ∫w s³=7/24. With e^−itx convention the first directional moment is i times the first derivative (coefficient order one) and the raw second directional moment is minus the second derivative (−2 times coefficient order two); physical scalar moment outputs are real. Thus the above actual fixed coefficient scores yield each raw first/second moment of both targets with the same deterministic bias order and coefficient norm order, multiplied by fixed known factors only.

## 5. Actual shared-iid covariance upper for one full-field tag

Combine equations (1) and (2) with the deterministic bounds above. Every needed directional raw moment has unconditional RMSE bounded by
    C exp(−cJ) + C exp[J log(J+1)+C′J]/sqrt(n) .            (3)
Constants depend on fixed known optical/sample chart, m_1,m_s, actual fitting square and spatial support, and the fixed derivative order five. No known-η uncertainty or target-dependent unknown coefficients enter the estimator. Finitely many axes and diagonal scores recover both mean vectors and symmetric raw second tensors by fixed polarization; no independence between their errors is assumed. Project means/raw tensors of each target onto fixed known bounded convex moment balls containing the true values, then center each covariance once. The Lipschitz centering bound on the bounded mean ball (raw second error plus 2R times mean error) yields the same RMSE form for both covariances, or their finite joint Frobenius norm.

For any fixed 0<ζ<1/2 let J=floor[ζ log n/loglog n] for sufficiently large n. Then J log(J+1)=(ζ+o(1))log n and C′J=o(log n). Thus the stochastic term decays as a fixed algebraic power, while the deterministic term yields the unconditional upper
    joint covariance RMSE ≤ C exp[−c′ log n/loglog n].       (4)
This is an actual fixed-iid true-incidence estimator on the precise single affine-tag source model, not an arbitrary adaptive upper and not a finite-data exact germ claim. There is no assertion of sharp leading constants, practical sample sizes or a matching lower rate. Ordinary exact ambiguity in Response's same model is a separate inherited equal-law floor, not transferred to this tagged experiment.

## 6. Three direct HIT scores: same certified asymptotic feasibility, not an ordering

For comparison use Response's other legal design: three exclusive actual HIT categories with known probabilities conditional on color/HIT
    p_1=s²/3, p_2=s³/3, p_0=1−p_1−p_2≥1/3,
score vectors v_1=(8,0), v_2=(0,72/7), v_0=(0,0), and pooled true MISS (also score zero). The actual record retains residual HIT as distinct from true MISS; it is not an independent observation. Under the same known w=s^−1 the conditional expected vector score at a pose gives exactly the two normalized target weighted raw fields because v_1 p_1 gives a_1=(8/3)s², v_2p_2 gives a_2=(24/7)s³. Each component is nonnegative bounded, with E[Y_i²|p]≤max(v_i component)·E[Y_i|p]≤max(v_i component). Consequently its same-true-n joint real Legendre coefficient variance is PSD≤C/n I (one joint categorical record; the usual sum or exclusive-score bound). The same normalized-field guarded raw-to-signed-germ construction now directly half-averages the two signed germs for each target; only coefficient orders one and two are needed. The resulting actual iid joint covariance upper is of the same certified order (3)–(4) with possibly different fixed constants.

This comparison is solely one exact direct-field design with **three HIT categories (two added labels)** versus one full-field affine design with **two HIT categories (one added label)** at the same true incident n and known optical/efficiency state. The full-field affine design uses higher-order fixed signed moment extraction and potentially distinct coefficient constants/correlations. Certified subpower upper feasibility for both does NOT imply that fewer labels gives smaller finite-dose error, optimal count, tighter variance constants, or the same minimax rate. No general Blackwell ordering, adaptive policy comparison, independent target reads, device or numerical evaluation.

Independent review requested: exact same surviving weights and joint coefficient covariance; legitimate fixed real-patch signed interpolation transfer and uniform fixed fifth-order coefficient bound; known pure-spectral mass corrections/derivative factors; actual direct vector score comparator and no rate ordering. No execution.
