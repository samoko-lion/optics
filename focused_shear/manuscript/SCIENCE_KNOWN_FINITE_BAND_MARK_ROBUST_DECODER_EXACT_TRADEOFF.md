# Finite band-conditioned HIT channel: weighted-norm optimal score versus calibration-robust minimum-range score

**Archival status:** independently math and physical-scope PASS for finite calibrated band-conditioned known nominal mark law and stated deterministic channel-error allowance. This is a tradeoff between conservative score norm and calibration amplification, not a global risk optimum.

**Separate analytic candidate for independent static review.** This is an exact finite-dimensional comparison of conservative physical score certificates for the known finite band-conditioned mark model. No unknown-mask recovery, global design optimum, minimax rate, practical dose, hardware, optical computation or numerical execution.

## 1. Actual nominal finite mark model and two distinct certificates

Use the same fixed known calibrated normalized admitted hard-annular or quadrature-core experiment, true prewindow incident photon density \(q\), known selected measurable spectral set \(B\) with mass \(m=\int_B q\in(0,1)\), fixed registered true square HIT/MISS, compact conditional positive unit source laws with spatial support radius R. Nominal conditional-on-a-HIT mark routing has fixed probability vector \(r_B\) in \(B\) and \(r_C\) in its complement, each in the finite probability simplex of K **exhaustive HIT labels** (including any residual). There is one true pooled MISS separate, contributing score 0. These are logical outcomes of one incident, not independent trials. Fix two distinct group vectors and known true m at this stage; actual calibration residual will be introduced only in section 4. No generic arbitrary-optics or unknown classifier claim.

A real score vector \(w\in\mathbb R^K\), applied to the HIT category and zero on MISS, has exact desired normalized prewindow band row iff
\[
 w^\top r_B=1/m,\qquad w^\top r_C=0.
 \tag{1}
\]
It is a signed decoder, never a probability assignment. This follows directly by integrating the actual normalized true physical square probabilities against q; the actual weighted field is the desired \(J_B/m\).

Define nominal prewindow mark mass vector and difference
\[
 a=m r_B+(1-m)r_C,\quad d=r_B-r_C,\quad
 S_a=\{c:a_c>0\},\quad
 b_c=d_c/a_c\quad(c\in S_a),\quad
 D_a=\sum_{c\in S_a}d_c^2/a_c.
\]
Inactive coordinates (a=0) have \(r_{B,c}=r_{C,c}=d_c=0\). They may later receive actual calibrated probability error; define their decoder weights too. The fixed nominal constraints (1) are exactly \(\sum a_cw_c=1,\ \sum d_cw_c=1/m\). Since group vectors distinct, \(D_a=\sum a_c b_c^2>0\), \(\sum a_c b_c=0\).

Review two independent quantities:
\[
 Q(w)=\sum_c a_c w_c^2,\qquad
 L(w)=\max_c w_c-\min_c w_c.
\]
\(Q\) upper bounds the true per-incident second moment of this decoder in the **nominal calibrated** experiment at every actual pose: each true conditional square probability is in [0,1] and the category score squared is nonnegative, so the capture-free upper is the incident mixture \(\sum a w^2\). It does not assert true variance is Q or that all sources/poses can attain it. \(L\) is a deterministic calibration-TV amplification for changes of conditional-HIT mark vectors, proved below. Distinguish these objectives.

The held finite-score theorem \( \texttt{optics\_known\_annular\_models\_arbitrary\_finite\_band\_conditioned\_HIT\_mark\_channels\_optimal\_direct\_score\_and\_exact\_true\_count\_consistency\_boundary\_20261223.md} \) (independent math PASS by Response) supplies the same nominal weighted-norm optimum. The following exact elementary derivation is self-contained and also handles calibration comparison.

## 2. Exact weighted optimum, exact minimum-range optimum, and coincidence

By the two affine constraints and \(\sum a b=0\), expand in the weighted real Hilbert space on active S_a coordinates. Every feasible w satisfies
\[
 w=w_*+v,\qquad w_{*,c}=1+\frac{b_c}{mD_a},\qquad
 \sum a_cv_c=\sum d_cv_c=0.
\]
Consequently
\[
 Q(w)=Q_*+\sum_c a_cv_c^2,\qquad Q_*=1+\frac{1}{m^2D_a}.
 \tag{2}
\]
In particular w_* uniquely optimal on active coordinates. On nominal-zero slots assign weight 1; that value is within its active extremes by \(\sum a w_*=1\). This defines the complete score vector even if actual calibration later populates these nominal-zero slots. Any other weight in its active range would also attain Q_* without unnecessarily enlarging L. This optimizing Q is not in general an actual per-pose shot-variance optimization, because the true capture probabilities change the score's second-moment weights.

The nominal group TV separation is \(\gamma=\frac12\sum|d_c|=\sum_{d_c>0}d_c>0\). Every feasible score obeys
\[
 \frac1m=w^\top d\le \gamma L(w),\quad L_{\min}=(m\gamma)^{-1}.
 \tag{3}
\]
This lower is attained by a simple sign-set decoder: \(w=(1_S-r_C(S))/(m\gamma)\) with \(S=\{d>0\}\). Equality in (3) holds exactly when all positive-d slots have the score maximum and all negative-d slots have score minimum (with zero-d slots anywhere between); follows by writing positive weighted sums each with its own extremal bound. Thus (3) is the sharp minimum deterministic range under the exact group conditions, not an assertion of physical label count minimization.

Denote \(b_{\max}=\max_{S_a}b_c>0,\ b_{\min}=\min_{S_a}b_c<0\). For the canonical w_* just defined,
\[
 L_* =\frac{b_{\max}-b_{\min}}{mD_a},\qquad
 D_a=\sum_c d_c b_c
 \le\gamma(b_{\max}-b_{\min}).
\]
The last inequality is tight iff every positive-d slot has \(b_c=b_{\max}\) and every negative-d slot has \(b_c=b_{\min}\), since all the weights of these signed parts are strictly positive magnitudes. Zero-d active slots have b=0 already. Therefore \(L_*=L_{\min}\), equivalently simultaneous weighted-norm and minimum-range optimality, **iff the normalized contrast \(b_c=d_c/a_c\) is constant separately on its strictly positive and strictly negative groups**. Inactive slots must be assigned within active extremes, as above. This includes binary two-level channels with actual distinct group mark distributions, and channels that are groupwise proportional on each sign set; generally multi-mark channels need not meet this condition. It is not necessary that positive and negative constants have equal magnitudes.

## 3. Weighted optimum among exactly minimum-range scores, and an explicit continuum of conservative tradeoffs

To minimize the nominal Q among all minimum-range feasible scores (rather than picking arbitrary sign-set decoder), put
\[
 a_+=\sum_{d_c>0}a_c,\qquad a_-=\sum_{d_c<0}a_c,\qquad
 a_0=1-a_+-a_-,\qquad \theta=\frac{a_+}{a_++a_-}.
\]
Here \(a_\pm>0\). An attaining vector \(w^\circ\) is
\[
 w^\circ_c=\begin{cases}
 1+L_{\min}(1-\theta),&d_c>0,\\
 1-L_{\min}\theta,&d_c<0,\\
 1,&d_c=0.
 \end{cases}
 \tag{4}
\]
It satisfies \(\sum a w^\circ=1,\ \sum d w^\circ=L_{\min}\gamma=1/m\), including nominal-zero slots, and exact range \(L_{\min}\).

To prove nominal Q optimality under minimum range, every such score must be \(t+L_{\min}U_c\) with \(U=1\) on positive slots, \(U=0\) on negative slots, and \(0\le U\le1\) on zero slots by the equality characterization above. Mean constraint determines \(t=1-L_{\min}\sum a U\). Thus Q equals \(1+L_{\min}^2\operatorname{Var}_a(U)\). If \(a_0>0\), Jensen for the zero-group average shows variance at fixed zero-group mean is minimized by one common value \(z\in[0,1]\) there. Its remaining variance is
\[
 a_++a_0 z^2-(a_++a_0z)^2.
\]
Derivative \(2a_0[(1-a_0)z-a_+]\) and convexity give the minimum at \(z=\theta\in(0,1)\). If \(a_0=0\), the active U is already determined; inactive slots arbitrary in allowed range. The common variance value is \(a_+a_-/(a_++a_-)\). This proves
\[
 Q_\circ=1+L_{\min}^2\frac{a_+a_-}{a_++a_-}.
 \tag{5}
\]
It equals Q_* exactly under the coincidence condition in section 2, by strict weighted norm optimality on active slots and the minimum-range property.

For any prescribed range cap \(L\ge L_{\min}\), solve the finite convex problem
\[
 Q_L=\min_w Q(w)\ \text{subject to (1), and }
              w_i-w_j\le L\quad\text{for all }i,j.
 \tag{6}
\]
Feasibility from (4). Weighted mean is fixed one and score range bounded, so all coordinates in \([1-L,1+L]\), including nominal-zero slots; compact feasible set, hence minimizer. Q strictly convex on active variables, yielding uniqueness there. Inactive coordinates can always be chosen as 1 without violating the range or constraints; specify them this way for actual-routing perturbations. \(Q_L\) nonincreasing and convex as a function of L: feasible optimizers at two caps interpolate feasibly at their interpolated cap, and Q convex. For \(L\ge L_*\), Q_L=Q_*. At \(L=L_{\min}\) value exactly (5). No unsupported assertion of a closed-form minimizer at intermediate caps or globally optimal stochastic acquisition.

There is an explicit simpler family with an exact interpolation identity:
\[
 w_\lambda=(1-\lambda)w_*+\lambda w^\circ,\qquad0\le\lambda\le1.
\]
All preserve (1), \(Q(w_\lambda)=Q_*+\lambda^2(Q_\circ-Q_*)\) by the weighted orthogonality in (2). Moreover
\[
 L(w_\lambda)=(1-\lambda)L_*+\lambda L_{\min}.
 \tag{7}
\]
The upper bound follows convexity of range; equality because a maximum/minimum active slot of w_* lies in the positive/negative d group, hence simultaneously attains the respective maximum/minimum of \(w^\circ\). This is an explicit feasible frontier **upper** for (6), not a claim that the segment gives the constrained optimum at every L. It shows a quadratically increasing nominal Q excess for linearly reduced calibration range when the objectives differ.

A purely exact finite example of strict difference (illustration of algebra, not optical data or a searched design): fix \(m=1/2,r_B=(1/2,1/3,1/6),r_C=(1/6,1/6,2/3)\). Then \(a=(1/3,1/4,5/12),d=(1/3,1/6,-1/2),b=(1,2/3,-6/5)\). Positive ratios differ, so coincidence fails. Direct rational identities \(D_a=47/45,\ \gamma=1/2,\ L_*=198/47>4=L_{\min}\), \(Q_*=227/47<44/9=Q_\circ\) confirm the distinct two certificates. This is a fixed mathematical three-label model only.

## 4. Actual calibration residual: deterministic target debit versus actual shot second moment

Let actual predicted-calibrated conditional HIT probability vector \(r(s)\) be legal on the same K slots, possibly not constant within nominal groups, with independent supplied spectral probability-TV certificate
\[
 \eta_{\rm cal}=\int q(s)\,{\rm TV}(r(s),\bar r(s))\,ds,
 \qquad
 \bar r(s)=1_B(s)r_B+1_{B^c}(s)r_C .
\]
Probability TV here is half of coordinate l1. True physical square source/operator/incidence already fixed, not changed. This is an admitted error bound, not a method of measuring unknown responses. Score values defined on all possible slots, even nominal-zero, as above. At any feasible real w, effective actual signed source row \(w^\top r(s)\) differs from known true normalized selection \(a_B=1_B/m\) by \(\Delta_w=w^\top(r(s)-\bar r(s))\). Since the two vectors have equal coordinate mass one,
\[
 \int q|\Delta_w|\le L(w)\eta_{\rm cal}=:\mathcal E_w.
 \tag{8}
\]
This is a deterministic row error bound in signed scalar spectral integral (not probability TV of the normalized selected source). The actual decoded field is \(\int q(w^\top r(s))J_s(p)\); its difference from the desired band-normalized field also at most \(\mathcal E_w\) at every real pose. The corresponding true compact signed decoded spatial measure \(\widetilde\nu_w\) has signed total variation norm difference from normalized target \(\nu_B\) at most \(\mathcal E_w\). It need not have unit mass. The previous deterministic calibration note \(\texttt{optics\_known\_shrinking\_band\_spectral\_label\_calibration\_normalized\_selected\_covariance\_debit\_and\_exact\_redecode\_candidate\_20261223.md}\) proves exact signed linear raw row extraction from the arithmetic average of fixed known central signed optical germs, not a positive normalized source assumption or generic raw mean Lipschitz bound. Thus true raw decoded mean/second corrections are bounded by \(R\mathcal E_w,R^2\mathcal E_w\) respectively in Euclidean/Frobenius norms. Clip these raw estimated moments to the support-radius \(R,R^2\) balls containing the true normalized target moments, then center once. Their deterministic covariance mismatch debit is at most
\[
 B_\Sigma(w)=3R^2 L(w)\eta_{\rm cal}.
 \tag{9}
\]
Optional projection onto a fixed closed convex PSD/positive-eigenvalue reserve containing truth preserves this norm bound; the separate selected intrinsic-isotropy/pullback is required for physical shear interpretation. Formula (9) is an upper, not irreducible bias or arbitrary-state discrepancy transfer.

**Separate actual shot second moment.** For the actual conditional mark vectors and true physical source square kernel \(J_s(p)\), the one-incidence real score random variable Z has mean \(\widetilde Y_w(p)=\int q J_s w^\top r(s)\), and exact second moment \(\int q J_s\sum_c r_c(s)w_c^2\) (zero on MISS). Hence
\[
 \mathbb E_{\rm act}(Z^2\mid p)
 \le Q(w)+\int q J_s\left|\sum_c (r_c-\bar r_c)w_c^2\right|
 \le Q(w)+\operatorname{osc}(w^2)\eta_{\rm cal}
 \le Q(w)+L(w)^2\eta_{\rm cal}.
 \tag{10}
\]
Here \(w^2=(w_c^2)_c\); its oscillation bound follows because (1) gives weighted convex mean 0 under r_C, so \(\min w\le0\le\max w\) and every coordinate absolute value at most L(w). This remains true for a nominal inactive slot included in the actual score range. The **actual conditional shot variance** equals the exact second moment minus \(\widetilde Y_w(p)^2\), hence at most (10); generally strictly smaller than this conservative capture-free upper. No assumption that selected scores are observed as independent Gaussian or Poisson data.

If one uses actual iid logged fixed poses and any established orthonormal raw-field projection coefficient average \(n^{-1}\sum Z_i\psi(p_i)\), the true coefficient covariance PSD is at most the uniform second-moment cap (10) times \(I/n\), by the same conditional calculation and orthonormality. All scores from the same categorical record can be correlated. This is an actual shot-variance bound only; no dose or new estimator rate is claimed. To see the independent target-error term, any separately qualified estimator of the actual signed decoded raw first and second moments with respective L2 error allowances \(b_1,b_2\) yields, by clipping and single centering,
\[
 {\rm RMSE}_{\rm true\ target}\le b_2+2R b_1+3R^2\mathcal E_w .
\]
The last deterministic bias does not multiply by n; the first allowances must be obtained from the actual protocol. Do not reuse a positive normalized proxy statistical estimator unqualified when its score row is signed or varying mass.

## 5. Robust score selection under a known certificate, not minimax

Equations (6), (8)–(10) give a finite conservative design choice. A known deterministic covariance-error allowance can impose an upper range cap through (9); solve (6) to get smallest nominal second-moment cap among exact linear nominal scores with that deterministic range. For a supplied calibration bound one may instead minimize the convex surrogate \(Q(w)+\eta_{\rm cal}L^2+\lambda_0 L\), \(\lambda_0\ge0\), over (1), \(L\ge0\), \(w_i-w_j\le L\); this controls conservative actual second moment and penalizes deterministic calibration gain, not claimed optimal risk. Explicit family (7) can also be preselected from independently certified budgets. In it nominal Q increases by exactly \(\lambda^2(Q_\circ-Q_*)\), deterministic calibration bound drops linearly with the score range. No assertion that this family/numerical optimization minimizes true covariance RMSE or the true actual per-pose shot variance (which depends on unobserved physical captures as well). If actual exact distinct constant group responses are supplied rather than bounded differences, re-decode exact (1) with the actual vectors and true m; within-group spectral residual otherwise remains under (8). When actual group vectors coincide an exact linear group decoder fails, not a new assertion of full-field alias under arbitrary color-dependent r.

**Scope:** fixed known nominal group-channel calibration and actual bounded probability-TV deviation, common known normalized physical operator and true incident band mass. Separate two exact finite objectives, conservative actual variance cap and deterministic mismatch upper. No arbitrary unknown tag inference, joint minimax lower, finite-dose optimality, new pupil or physical device/real data.

### Complete actual categorical law consistency of the variance debit

Explicitly, for fixed clean physical source/kernel and any actual pose, the full K+1-category probability vectors for calibrated actual and nominal routing have common MISS \(1-J(p)\); HIT-coordinate difference is \(\int q J_s(p)(r(s)-\bar r(s))\,ds\). Thus their full probability TV is bounded by \(\int q J_s(p)\operatorname{TV}(r,\bar r)\le\eta_{\rm cal}\), without dropping any label. The actual complete-category squared score vector includes MISS value zero. Since the difference on that slot is exactly zero, the sharper correction \(\operatorname{osc}(w^2)\eta_{\rm cal}\) in (10) uses the equal-mass HIT-slot difference alone (all HIT slots included, irrespective of nominal zeros). If one retains only the full categorical TV, the correction \(\max w_c^2\,\eta_{\rm cal}\le L(w)^2\eta_{\rm cal}\) follows as well. Both compare the same true physical source/pose capture kernels at actual and nominal routing; neither admits unrelated optical/incident changes.
