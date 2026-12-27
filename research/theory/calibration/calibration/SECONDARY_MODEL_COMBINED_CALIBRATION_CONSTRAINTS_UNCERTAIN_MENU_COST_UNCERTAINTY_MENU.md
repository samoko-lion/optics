**New recovery-stage document, independently statically audited; not an original historical byte stream.** Secondary finite-product calibration and menu model, not full optics. Local-to-global distinction, exact minimum when independent gains/complementary constraints, realized secant cover and uncertainty coupling, Chebyshev radii, strict compact target continuity, finite-net weighted greedy only against margin-qualified optimum. Use containing closed convex ball clipping; not arbitrary optics or cost ranking.

# Fixed reference menu under uncertainty: local margin, global ambiguity and greedy failure

**Theory-only decision rule for the positive product model.** An admitted compact state \(q=(\theta,\beta)\) gives signed science products \(x(q)=\theta\odot D\beta\) with positive gains and a bounded true target. An actual paid reference row gives \(y_j=m_j^T\beta\). Each sample is a known incident with a signed-HIT mark or true MISS; raw sampling envelopes come from this declared count law, not from unknown crop throughput. A finite predeclared menu contains actual permitted reference rows, fixed costs and allowed integer incident allocations. Use prior exact state constraints and only independently qualified calibration/target uncertainty sets. This criterion does not assert the analytical optimization is computationally easy, and no optical apparatus is designed.

## 1. Declare uncertainty and the exact compact ambiguity object

For a concrete unstructured calibration contract let \(H=H_0+E_H,\ b=b_0+e_b\), where \(\|E_H\|_{\rm op}\le\eta_H,\ |e_b|\le\eta_b\); the true target obeys \(H\theta=b\). If these are independent full balls of actually admitted alternatives, then the exact projected target admissibility condition is
\[
 |H_0\theta-b_0|\le \eta_H|\theta|+\eta_b .
\]
The converse follows by decomposing the residual into the two allowed vector balls and constructing a rank-one \(E_H\) mapping \(\theta\) to the chosen vector (at \(\theta=0\), only the rhs ball contributes). If constraints must share a single unknown structure across several targets, or \(\theta\) and the calibration errors are coupled, retain that actual common nuisance; the displayed condition may then only be an outer relaxation. An independently known normalization remains exact and should not be weakened.

Let nominal rows be \(\bar m_j\) with actual shifts bounded by \(|m_j-\bar m_j|\le\eta_j\). For a selected actual count \(n_j\), let \(\tau_j\) be the calibrated raw data error radius on its confidence event; \(\tau_s\) is the corresponding science product error in a stated norm ball. Independent full row balls imply an exact set of possible reported reference values at state \(q\),
\[
 \mathcal Y_j(\beta)
 =[\bar m_j^T\beta-\eta_j|\beta|-\tau_j,\ \bar m_j^T\beta+\eta_j|\beta|+\tau_j].
\]
This is an actual nuisance/data envelope if every row shift and data perturbation in it is allowed; otherwise use it as a conservative cover. For example, bounded signed incident score \(|Y_j|\le R_j\) gives the Hoeffding radius \(R_j\sqrt{2\log(2/\delta_j)/n_j}\) for the raw mean at fixed true counts. Union the preallocated confidence failures, including any science or calibration failures; a deterministic error-box radius is not a minimax RMSE unless failure risk is separately bounded.

For the unknown-row nuisance model where different admissible candidate worlds may have different actual rows, two states share a possible data vector iff
\[
 \|x(q)-x(q')\|\le 2\tau_s,\qquad
 |\bar m_j^T(\beta-\beta')|\le\eta_j(|\beta|+|\beta'|)+2\tau_j
 \quad\text{for every selected }j .
\]
This is just overlap of science balls (use the midpoint) and of each reference interval. It yields a compact secant set under the admitted compact state prior; if data perturbations or row errors are correlated, use their actual joint intersection, not independent overlaps. **Different** contract: if the same single unknown actual row must hold in both candidate worlds, and can be chosen anywhere in its unstructured ball under both, the reference test becomes \(|\bar m_j^T(\beta-\beta')|\le\eta_j|\beta-\beta'|+2\tau_j\). This comes from applying the shift to the difference itself. This stronger common-nuisance-pair criterion is not generally the full minimax compatibility set when each world may carry a different unknown row or the estimator is not told which common row; state which object is being bounded. A lower for the exact stochastic experiment requires identical actual law and calibration metadata, not merely overlap of confidence boxes.

Let \(D_J\) be the maximum target separation \(|\theta-\theta'|\) on the stated compatible secant set for design J. Compactness makes this attained if the set is nonempty. It equals the supremum of feasible target diameters over possible observed data in the deterministic uncertainty experiment. The **exact** minimax deterministic radius with unrestricted Euclidean decisions is the supremum of the smallest enclosing-ball radii of those target fibers. In target dimension d it lies between \(D_J/2\) and \(D_J\sqrt{d/[2(d+1)]}\); a feasible-target-valued decision always has the cruder upper \(D_J\). For the ball upper, a minimum enclosing ball center is a convex combination of at most d+1 active boundary points (otherwise a separating direction moves it closer to all active points); if their weights are \(\lambda_i\), the squared radius equals \(\frac12\sum_{i,j}\lambda_i\lambda_j|\theta_i-\theta_j|^2\le D_J^2(1-\sum_i\lambda_i^2)/2\). This also explains why half diameter is not generally the exact vector radius. If outside-confidence estimates are clipped to a bounded target set or ball, one may add the declared exceptional probability times its squared worst loss to an on-event MSE certificate. No rate is inherent in the secant formula.

## 2. Local robustness reserve is a separate certificate

In fixed state and response units define the nominal augmented map \(F_0(q)=(x(q),\bar M\beta,H_0\theta)\), with derivative blocks \([\operatorname{diag}(D\beta),\operatorname{diag}(\theta)D]\) for the science products and the actual selected nominal reference/constraint rows below. Quotient only by directions known to be invisible to the target **and** all admitted actual rows, or require full-column rank on the stronger declared tangent. A nominal null space that can rotate into a target direction is not a safe quotient. Work on a predeclared active/tangent coordinate region; if a fixed source constraint is exact it can already be enforced in coordinates, whereas an uncertain one belongs in the residual and error ledger.

For that quotient let \(\sigma_0\) bound the smallest nominal singular value locally, and \(\Delta\) bound the operator norm of the allowed augmented row/constraint perturbation in the same units (e.g. combine full row norm errors in Frobenius norm). For a shared actual calibration map and a segment of length \(\ell\) in its trusted local chart, the bilinear science remainder has some verified second-derivative bound K; hence
\[
 \|F_{\rm act}(q+v)-F_{\rm act}(q)\|
 \ \ge\ (\sigma_0-\Delta-K\ell/2)\|v\|\qquad (\|v\|\le\ell).
\]
It follows by subtracting the derivative perturbation and the integral Taylor remainder from the nominal tangent bound. Take a uniform \(\sigma_0\) over whichever base states are to qualify, and require a chosen strictly positive slack. An uncertain rhs affects the tolerated residual, not this derivative margin. Across worlds with different admissible row perturbations, do not apply this common-map bound as if the nuisance canceled; use nominal residual radii and the joint secant test. In particular good local singular values, even at every feasible solution of one data vector, cannot exclude a distant compatible branch.

**Finite-menu decision.** Prelock budget, candidate packet counts, confidence split, tolerated worst target radius, and the local reserve region and derivative units. For each menu/count design, reject a lost local reserve if stability is required; certify an upper for \(D_J\) over the actual compact secants (or exhibit a lower witness from the actual admissible set). Accept only a design whose validated global radius upper meets tolerance, and where useful select least priced among certified passes or smallest validated upper at that budget. Inconclusive global certification is abstention, not a pass because nominal rank is high. The expressions define a rigorous comparison over a fixed menu; they do not claim a practical solver or global optimality for untested/continuous designs. Adding a row with unchanged envelopes can only shrink compatibility, but reallocating a fixed count budget can worsen the other envelopes.

## 3. Explicit greedy rank-per-cost failure, including positive uncertainty room

Let a and t range over a compact strictly positive gain box \(g=(a+t,a-t)\), e.g. \(a\in[1,2]\), \(|t|\le1/4\). The true normalized target is a positive simplex vector. There are two one-row reference packets, measuring a or measuring t, both independently feasible with within-law physical sign probabilities. At a nonzero interior symmetric-product state either row increases the local calibration rank by one and removes the one local gauge. Give the a packet cost 1 and the t packet cost 2 in declared packet units, budget 2 (take each packet's paid counts large enough for its qualified tolerance, not two photons). Then greedy positive rank gain per cost chooses a, after which the t packet is unaffordable. With fixed a and any nonzero interior t, the allowed source targets
\[
 \big((a-t)/(2a),(a+t)/(2a)\big),\qquad
 \big((a+t)/(2a),(a-t)/(2a)\big)
\]
at the two slopes \(t,-t\) have the same products \(x_1=x_2=(a^2-t^2)/(2a)\), the same whole paid-a law, and Euclidean target gap \(\sqrt2|t|/a\). They both have full local rank because the fixed-x scalar normalization derivative is \(2t/(a^2-t^2)\) and its negative. Any uncertainty boxes containing the exact nominal states preserve this obstruction.

The t packet instead removes the mixed-sign gain direction globally; it remains robust at small calibration and target errors. For example allow the effective target constraint \(|\theta_1+\theta_2-1|\le\zeta<1\). Let \(\gamma,G\) bound all gains across the displayed product box, \(\bar X=G(1+\zeta)\), and \(\kappa=\gamma(1-\zeta)/G^2>0\). For actual candidate x,t, the function \(a\mapsto x_1/(a+t)+x_2/(a-t)\) is strictly decreasing with magnitude derivative at least \(\kappa\), since \(\sum x_i\ge\gamma(1-\zeta)\). Thus any two feasible candidates satisfy
\[
 |a-a'|\le \frac{2\zeta+\|x-x'\|_1/\gamma+
                         \bar X\,|t-t'|/\gamma^2}{\kappa},\qquad
 \|\theta-\theta'\|_1
 \le\frac{\|x-x'\|_1+(1+\zeta)(|a-a'|+|t-t'|)}{\gamma}.
\]
Apply the secant envelopes to \(\|x-x'\|_1\) and \(|t-t'|\) for the t row. Its global radius goes to zero as qualified uncertainties tend to zero; the a-row half-gap persists. At equal packet costs a rank-only tie already admits the bad choice; the stated costs make simple rank-per-cost strict. This is one explicit failure of greedy row selection in the finite multilinear experiment, not a lower for real instruments or for each greedy method. No runs, observations, hardware or repository changes.
