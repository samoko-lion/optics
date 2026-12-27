**New recovery-stage document, independently statically audited; not an original historical byte stream.** Separate finite-dimensional product-model calibration analysis, not full diffraction. Scalar quotient row span iff under relative interior, common scalar product anchor, vector targets and true Jacobian gauge; exact simplex/equality example self-calibrates, fold counterexample & appropriate constraints/margins. Cost variance proxy only.

# Normalized vector targets can self-calibrate shared gains: exact gauge and finite conditioning

**Fixed finite-mode summary model, not a general optical claim.** The actual supplies are science products \(x_i=\theta_i g_i,\ g=D\beta\), and any separately paid known-excitation products \(y=C\beta\). Positive gains obey \(g_i\in[\gamma,G_{\max}]\), \(\gamma>0\), and \(\beta\) lies in the declared admitted compact convex state set. The true target is nonnegative and carries exact known constraints \(H\theta=b\) (normalization \({\bf1}^T\theta=1\) is one possible row). When using a statistical statement, the products are the signed intensities of declared true-incident finite mark streams, not capture-normalized counts: raw estimates require known denominators and retained sign marks, with aggregate MISS score zero. Exact constraints on the *true* target are independent prior information; a normalized crop does not supply them. More than one science coordinate may be in the same paid record only if that joint mark law was actually qualified.

## 1. Exact gauge and what counts as self-calibration

For exact products let \(I=\{i:x_i>0\}\) in a feasible instance. Positive gains force \(\theta_i=0\) for inactive \(i\notin I\). The exact active-target identified set is
\[
 \left\{\ \operatorname{diag}(x_I)(D_I\beta)^{-1}:\
 \beta\in\mathcal B,\ C\beta=y,\
 H_I\operatorname{diag}(x_I)(D_I\beta)^{-1}=b\ \right\},
\]
with coordinatewise inverse and other admitted target constraints retained. This is generally not a convex interval. Two states are exactly gauge equivalent in the declared summaries iff their reference products agree and their active targets compensate the active gain ratios coordinatewise: \(\theta_i'=\theta_i g_i/g_i'\). The compensation must itself be physically admissible and satisfy the calibrated target constraints. These equal products give identical whole sign/MISS laws in the fixed centroid-summary model, not in any richer source-bearing optical record.

A useful exact subcase is to put \(r_i=1/g_i\) for active coordinates. Then \(\theta_I=\operatorname{diag}(x_I)r\) and the known target constraints are the linear equations \(H_I\operatorname{diag}(x_I)r=b\). If the calibrated prior on reciprocal gains is convex (e.g. independent positive gain boxes turned into reciprocal intervals, with no additional nonlinear link), exact target ranges are obtained by intersecting that convex set and the linear rows. Arbitrary *shared linear* gains \(g=D\beta\) need not give a convex reciprocal prior, so treating the reciprocal coordinates as freely independent can invent gauge directions.

### Local regular gauge count

Work at a physical relative-interior state on a fixed active face with strict positive active target/gain reserves. Put exact affine prior constraints into C, so \(\ker C\) represents the allowed local slope perturbations at the fixed reference product y. On the effective gain fiber the local free tangent space is \(W=D_I(\ker C)\), of dimension \(k\); directions in \(\ker C\cap\ker D_I\) are invisible to the target. The target constraint map restricted to the affine local gain plane is \(g\mapsto H_I\operatorname{diag}(x_I)g^{-1}\), with derivative
\[
 -H_I\operatorname{diag}(x_I/g_I^2)|_W.
\]
If its rank r is constant in a neighborhood of the state on that plane, the exact local **target** gauge has dimension \(k-r\), since on the active face the compensation map \(g_I\mapsto x_I/g_I\) is locally one-to-one. Full column rank r=k gives local exact identification and stable local inversion from a suitable independent set of constraint rows. A regular deficient rank produces actual locally different admissible targets at the same products. A single normalization can remove at most one regular gain direction, and q independent target equalities can remove at most q; simply counting constraints does not prove rank or global injectivity. At a singular state the linear kernel may overstate the actual fiber, and even an isolated fiber can be unstable. Active-set changes and prior boundary uniqueness are different questions.

For local conditioning one can select a bounded linear lift \(L\) of reference changes to effective gains on the admitted affine slope space, so \(\delta g_I=L\,\delta y+w,\ w\in W\). With \(M=\operatorname{diag}(\theta_I/g_I)\), \(P=\operatorname{diag}(1/g_I)\), the exact differential equations are
\[
 H_I M w=H_I P\,\delta x_I-H_I M L\,\delta y,\qquad
 \delta\theta_I=P\,\delta x_I-M(L\,\delta y+w).
\]
Thus the relevant local margin is the smallest singular value of \(H_I M|_W\) when injective, not a condition number for reconstructing all slopes. A selected nonsingular minor yields a finite local Lipschitz certificate on a neighborhood with certified positive gains and derivative margin. This is local on a chosen branch; it does not discard distant solutions.

## 2. Two genuinely unknown slopes recovered from two calibrated target constraints

Let three true target coordinates lie in the simplex, with the additional exactly known equality \(\theta_1=\theta_2=s\). Declare the gains
\[
 (g_1,g_2,g_3)=(\alpha,\beta,\alpha+\beta),\qquad \alpha,\beta>0,
\]
with compact physical gain/mark reserves. There is no separately known gain and no paid reference row. The science products alone give
\[
 L=2(x_1+x_2)+x_3=\alpha+\beta,\qquad
 \theta=\frac{(x_1+x_2,\ x_1+x_2,\ x_3)}{L}.
\]
For \(s>0\) the two individual slopes follow as \(\alpha=x_1/s,\ \beta=x_2/s\). At \(s=0\) their split is unidentified but the target and total gain remain exactly identified. Thus two unknown gains can genuinely be self-calibrated in a normalized vector model, because of the source equality and the known relation among the science gains, not because of unlabeled extra photons. For one common unknown scale \(g_i=a_i\alpha\) with known \(a_i>0\), normalization alone is the simpler special case \(\alpha=\sum_i x_i/a_i\).

**Finite target estimate without division by a small source component.** If \(L\ge L_0>0\), form \(\hat z=((\hat x_1+\hat x_2)_+,(\hat x_1+\hat x_2)_+,(\hat x_3)_+)\), then normalize by its sum, with any fixed admissible midpoint if all are zero. For the true \(z\) and all admissible estimates, the usual normalization inequality (decompose using the larger positive mass) gives
\[
 \|\hat\theta-\theta\|_1
 \le \frac{2}{L_0}
       [2|\hat x_1-x_1|+2|\hat x_2-x_2|+|\hat x_3-x_3|] .
\]
If \(\hat z=0\), its true vector error norm is L and the bound still holds. Thus if the actually recorded product means have root-mean-square errors \(v_i/\sqrt{n_i}\), the same triangle inequality gives \(2[2v_1/\sqrt{n_1}+2v_2/\sqrt{n_2}+v_3/\sqrt{n_3}]/L_0\) for root mean square target \(\ell^1\) error. For independently allocated raw signed streams one may use \(v_i=R_i\sqrt{p_i}\) with actual true \(n_i\) and \(\sum_i n_i\) charged; if rows reuse a joint mark, use its actual marginal error ledger and do not count it as separate new photons or give an independence credit. The target bound does not grant stable individual slopes when s approaches zero.

## 3. What one normalization can fail to do, and one clean global margin

For two targets \(\theta_1+\theta_2=1\) and allowed gains \(g=(1+t,1-t)\), with t in a small interval about zero, use the targets \(\theta=((1-t)/2,(1+t)/2)\). They give \(x_1=x_2=(1-t^2)/2\), and therefore t and −t give exact distinct targets at identical science products. At t=0 the equal-products fiber \(x=(1/2,1/2)\) has only \(t=0\), despite zero constraint derivative. A one-sided t guard on the exhibited equal-products subfamily removes the sign ambiguity there but the product changes only quadratically while the target changes linearly: no uniform Lipschitz inversion at zero. Counting “one unknown, one normalization” would miss both points.

A clean **sufficient** global regime with one residual slope parameter is \(g_i(t)=g_{0i}+t v_i\), \(t\) in a fixed interval, all gains in \([\gamma,G_{\max}]\), and \(v_i\ge0\) with \(v_i\ge v_0>0\) on a subset carrying true \(\theta\)-mass at least \(\tau_0>0\) uniformly. At fixed actual nonnegative products, \(t\mapsto F_x(t)=\sum_i x_i/g_i(t)\) is strictly decreasing with \(-F_x'(t)\ge\kappa=\gamma\tau_0 v_0/G_{\max}^2\) throughout. Hence \(F_x=1\) identifies t globally; two admissible product vectors obey
\[
 |t-t'|\le\frac{\|x-x'\|_1}{\gamma\kappa},\qquad
 \|\theta-\theta'\|_1\le
 \frac{\|x-x'\|_1+\|v\|_\infty|t-t'|}{\gamma}.
\]
For noisy products fit an admitted compact model by minimum product discrepancy in \(\ell^1\), using one deterministic fit per possible finite histogram. Because the truth is feasible, the fitted products differ from truth by at most twice the raw product error. This yields a finite bound under the declared fixed paid streams; no claim for an unqualified mixed-sign direction, unknown target normalization, alternative optical nuisance, or practical dose. The cone of allowed target directions, actual gain relations and rank reserve decide whether self-calibration can replace a separately paid reference. No runs or hardware.
