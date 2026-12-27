# Known finite band-conditioned HIT marks: weighted decoder norm and shared actual Legendre covariance

**Independent analytic candidate/derivation.** Conditional on the already dual-PASS actual uniform hard-annular ordinary alias for arbitrary shrinking measurable bands and fixed known calibration; the score algebra and iid covariance step below do not themselves need that lower. Multiple HIT categories on the *same single actual incidence* and true pooled MISS, finite alphabet K_n allowed to change, calibrated probabilities known. No unknown code, arbitrary color-dependent channel outside the band-conditioned family, extra measured labels, sharp rate, practical arithmetic or hardware claim. No execution.

## 1. Actual calibrated mark law

Keep fixed known normalized hard annulus, q normalized positive known on fixed compact [L,U], unit declared admitted throughput, zero chromatic displacement, fixed registered square and common compact spatial source support. The broad prior allows arbitrary measurably color-dependent unit conditionals and contains the dual-audited uniform exact ordinary equal-law constant selected-gap pair for any sufficiently small measurable B. Stipulate its fixed positive spatial/source reserve and selected covariance floor/inverse-pullback isotropy reserve when physical shear rather than covariance is the target. Each true fresh incidence records actual real registered pose and a single HIT mark j in {1,…,K_n}, or true MISS. For iid sufficiency pose design is uniform on one fixed nonempty real square, independent fresh actual incidents. B=B_n and its true prewindow mass m=∫_B q∈(0,1) are known; for consistency comparisons let m→0. The normalized selected target is τ_B=1_B/m. No detected-only mass normalization or independent per-category photon source.

The known calibrated band-conditioned mark channel uses probability vector v=(v_j) on B and u=(u_j) outside B, both in the probability simplex of finite K_n (potentially changing with n, coordinates may be zero). Conditional on physical HIT it chooses exactly one observed j with that known vector, independent of within-color source shape/position, with the same physical spatial capture kernel. On actual color s the optical capture is J_s(p). Define unnormalized J_B=∫_B qJ_s,J_C=∫_{B^c} qJ_s and H=J_B+J_C. The actual probabilities at pose p are
\[
 p_j=v_jJ_B+u_jJ_C,\qquad p_M=1-J_B-J_C .
\tag{1}
\]
No extra latent source color or event conditional on MISS is recorded. Let
\[
 a_j=mv_j+(1-m)u_j,\qquad b_j=v_j-u_j .
\]
These known a_j are prewindow incident *conditional HIT-code mixture probabilities*, not actual retained-hit counts or pose-conditioned mark ratios. They sum to one. If a_j=0 then u_j=v_j=0 and that mark has zero actual probability in every allowed source/pose; omit it or assign arbitrary unused score zero. All sums below are over I={j:a_j>0}, so no division by zero.

## 2. Exact weighted optimal raw-score cap

For fixed known w=(w_j) assign Y=w_j on the actual j-th HIT mark, zero on true MISS. The linear decoder conditions
\[
 w\cdot u=0,\qquad w\cdot v=1/m\tag{2}
\]
give E[Y|p]=J_B(p)/m for every source and pose. These are true selected raw mean scores; weights may be signed or large in magnitude, not physically negative detections. Under a nonconstant channel u≠v these constraints are feasible and the following gives an explicit calibrated decoder.

Define weighted inner product <x,y>_a=Σ a_j x_jy_j and vector c_j=b_j/a_j. Then (2) is equivalent to
\[
 \langle w,\mathbf1\rangle_a=1,\qquad
 \langle w,c\rangle_a=1/m .
\]
Indeed w·a=m w·v+(1−m)w·u; subtract u from v gives w·b; conversely these two identities solve back for w·u and w·v. We have <1,c>_a=Σb_j=0, ||1||_a²=1, and define the exact nonnegative contrast parameter
\[
 D=\|c\|_a²=\sum_{j:a_j>0}\frac{(v_j-u_j)^2}{a_j}.
\]
When u=v, D=0 and (2) is infeasible; there is no such selected raw decoder from a constant band-agnostic mark channel. For D>0 the unique weighted-norm minimizer on the positive-support coordinates is
\[
 \boxed{w_j^*=1+\frac{v_j-u_j}{m D a_j},\qquad
 V=\sum a_j(w_j^*)²=1+\frac1{m²D}.}
 \tag{3}
\]
Proof is orthogonal projection onto span{1,c}: every feasible w is w^* plus a vector orthogonal to both, with squared norm V+||residual||_a². Zero-support coordinates are irrelevant. This minimizes a known safe global second-moment cap among the stipulated fixed affine HIT scores, not necessarily actual per-pose variance for an individual unknown source or the final covariance/shear minimax loss.

Useful exact upper range on D: because a_j≥m v_j and a_j≥(1−m)u_j, the random variable c_j over the probability measure a lies in [−1/(1−m),1/m], with mean zero. For A_-=1/(1−m), A_+=1/m, (c+A_-)(A_+−c)≥0 gives E_a c²≤A_- A_+; hence
\[
 0\le D\le\frac1{m(1-m)},\qquad V\ge1/m \quad(D>0). \tag{4}
\]
Equality at the upper D bound holds exactly when every positive a_j has c at one endpoint; equivalently v_j=0 or u_j=0 on each such coordinate (disjoint mark supports), i.e. the ideal perfect distinction of the chosen band. Arbitrarily small D is possible through nearly equal calibrated channels; no hidden contrast lower bound is imposed.

For the actual mark law (1), since J_B≤m,J_C≤1−m, one has p_j(p)≤a_j. Thus for w^*,
\[
 E[Y²|p]=\sum p_j(p)(w_j^*)²≤V.
\tag{5}
\]
No uniform bound on max_j |w_j| is required. At finite n each a_j>0 gives finite real w_j for D>0, even if some are very large. The existence theorem below uses only the second moment cap, not an exponential-tail score concentration or a computationally stable implementation of these weights.

The common compact known optical/spatial/pose guard yields fixed positive true square HIT and outside-square MISS floor j_*∈(0,1/2) before tagging. Indeed each normalized nonnegative nonzero compact-bandwidth point intensity is real analytic, so every nonempty open square and its open complement have positive mass; these integrals continuous over fixed compact s, origin/source positions and poses give common minima; integrating actual unit conditional source probabilities preserves them. Thus j_*a_j≤p_j≤(1−j_*)a_j, and true pooled MISS≥j_* (independent of K_n). Consequently j_*V≤E[Y²|p]≤(1−j_*)V and per-actual-pose variance ≥j_*V−1 because E[Y|p]=J_B/m≤1. This lower is strictly a property of the chosen raw score's variance, not a minimax lower or a proof that no other estimator beats it.

## 3. Shared actual iid coefficient covariance with K_n and weights varying

Take n fresh true incidents with iid uniform logged real poses on the fixed nonempty fitting square D. The calibrated decoder at each incidence is one random scalar Y from (3), zero on actual MISS. Even when K_n and u,v,m change with n, within that experiment the supplied decoder is fixed known and each incident independent. Use total-degree-J real tensor Legendre orthonormal functions ψ_α for the uniform *probability* design measure λ on D (up to fixed known center/scale). Write f(p)=J_B(p)/m for the true normalized selected raw field, and c_α=∫f ψ_α dλ. The actual record estimator
\[
 \widehat c_\alpha=\frac1n\sum_{i=1}^n Y_i\psi_\alpha(p_i)
\]
is unbiased. For an arbitrary real coefficient vector z, all entries use the same actual incidence marks/poses, with
\[
 E|z^\top(\widehat c-c)|²
 =\frac1n\operatorname{Var}[Y z^\top\psi(p)]
 \le\frac1n\int E[Y²|p]|z^\top\psi(p)|²d\lambda(p)
 \le\frac Vn\|z\|_2² .
\tag{6}
\]
Thus the full real coefficient covariance is bounded by (V/n)I in PSD order. The proof does not need fixed K, bounded per-event absolute score independent of n, or independent coefficients/marks within one incidence. Different moment rows are correlated; only independent true incidences, known pose probability orthonormality and finite second moment (5) enter. In particular no uniform maximum score range appears in this unconditional MSE transfer. Exponential-concentration claims or practical finite-precision weight implementations would require separate controls, are not used here, and cannot be inferred when rare a_j or small contrast produce huge scores.

The already independently audited normalized-field direct moment adjoints apply uniformly to f(p) for all known B on the fixed compact spectral bracket. Its weighted measure q1_B/m is a unit probability (no spectral derivative or positive lower-density guard is needed for this selected measure), common compact source support, actual known optical bandwidth and central signed-germ aperture/tensor guards stay fixed. The arbitrary channel changes only observed raw-score variance; its conditional expectation is this exact normalized raw field. The deterministic coefficient bias C e^(−cJ) and real adjoint weight norm C exp[Jlog(J+1)+C'J] therefore give for each of the finite directional first/raw-second moments
\[
 \operatorname{RMSE}(\widehat M_k)
 ≤C e^{-cJ}+C\exp[J\log(J+1)+C'J]\sqrt{V/n}.
\tag{7}
\]
There is no additional observation or sample split. All expectations use the actual true n pose/mark records; the Fourier/window and interpolation steps in the inherited proof are deterministic adjoint constructions, not measured inputs. Taking J slowly or J=floor[ζ log(n/V)/loglog(n/V)] with fixed 0<ζ<1/2 when n/V grows gives uniform consistency. Bounded mean/raw-second clipping, finite polarization and one aggregate centering then give selected covariance RMSE consistency; normalized physical shear additionally uses its stipulated uniform selected SPD reserve. Thus N_eff=n/V→∞ is sufficient for this fixed iid design, even with varying finite labels and unbounded-in-n score magnitudes. This is a second-moment sufficient condition, not a sharp RMSE claim.

## 4. Conditional same-ordinary-law lower and full known-channel consistency implication

Use only the dual-audited actual uniform hard-annulus ordinary-alias source construction: for each sufficiently small known shrinking measurable B within the fixed broad source prior, actual positive unit compact source pair with fixed selected covariance/shear distance Δ>0 and identical **ordinary full HIT mean** at every allowed pose. Its compact source/pupil guard is exactly the one used above. This source lower is not imported to a generic independent pupil or narrower spectral prior.

For these two worlds put Δ_B=J_B^+−J_B^−, |Δ_B|≤m. Equal H forces ΔJ_C=−Δ_B. From (1) the actual category differences are then Δp_j=b_j Δ_B, Δp_M=0, with both worlds p_j≥j_* a_j for each active coordinate. Inactive coordinates identically zero are excluded as above. Thus true per-pose KL satisfies
\[
 D_{KL}(p^+||p^-)≤\sum_{j\in I}\frac{b_j²\Delta_B²}{p^-_j}
    ≤\frac{m²D}{j_*}.
\tag{8}
\]
No positive individual fixed mark floor is assumed here; floors follow the calibrated masses a_j. This bound retains the known contrast even if every mark's calibration changes with n, because ordinary aggregate equality is exact rather than a small-band approximation.

Every common bounded causal true n-cap policy has identical conditional next pose/stop kernels given the same recorded history and supplied known code, with fresh true mark increments as in (8); no conditioning on the whole adaptive pose sequence or extra latent source observation. Chain KL therefore ≤n m²D/j_* for the entire actual transcript (pad stopped record; identical ancillary reference, if separately supplied, only contributes zero when same conditional law). By (4) and (3), m²D≤m/(1−m) and
\[
 N_{eff}=n/V=\frac{n m²D}{1+m²D},\qquad
 N_{eff}≤n m²D≤\frac{N_{eff}}{1-m}≤2N_{eff}\quad(m≤1/2).
\tag{9}
\]
Usual two-point squared-risk/affinity bound with the fixed target gap Δ then gives broad causal minimax RMSE ≥Δ/(2√2) exp[−n m²D/(2j_*)], and any bounded subsequence N_eff obstructs uniform consistency. If u=v, D=0 and the exact same ordinary pair induces identical full mark laws, so RMSE floor Δ/2; no decoder at those n.

Combining the accepted uniform ordinary pair and normalized-field upper with (3),(6)–(9), in this **fixed hard-annular broad prior, known band-conditioned channel only**, the consistency condition is
\[
 N_{eff}\to\infty\quad\Longleftrightarrow\quad n m²
      \sum_{a_j>0}\frac{(v_j-u_j)^2}{a_j}\to\infty .
\]
Each n may use any known finite K_n, with exact lawful u,v and same-kernel HIT routing; arbitrary varying contrast and rare categories within this model are included. For two HIT labels D reduces to d²/[a(1−a)] (scalar a upper tag mass), consistent with the separately audited exact two-level theorem. Perfect distinction reaches (4)'s upper D and the variance reserve nm. The proof does not extend to arbitrary color-dependent many-port probabilities not constant within B and its complement, unknown calibration, mixed spatial kernels, narrow cross-color source priors, different optical class without the uniform ordinary alias, or uncharged extra measurements. It is a consistency boundary, not a matched finite regret/RMSE rate, physical detector cost, practical score computation or optimal channel-design claim.

**Dependencies and audit scope:** source alias optics_hard_annulus_arbitrary_shrinking_measurable_band_uniform_ordinary_alias_transpose_ODE_and_known_two_level_contrast_count_boundary_20261223.md with dual math/physical PASS as reported; actual selected normalized field score optics_energy_band_actual_fixed_iid_weighted_endpoint_score_subpower_covariance_upper_20261223.md and accepted leaky signed score/PSD proof. New independent items: weighted norm minimizer including zero supports, D maximum, true actual per-pose second moment/PSD with varying K and arbitrary finite weights, and conditional-band exact ordinary pair likelihood generalization. No execution.
