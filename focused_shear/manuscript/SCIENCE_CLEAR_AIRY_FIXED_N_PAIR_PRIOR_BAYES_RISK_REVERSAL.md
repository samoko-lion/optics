# Two positive pair priors reverse the actual squared covariance Bayes risk

**Stronger fixed-pair/all-n result is separately established in SCIENCE_CLEAR_AIRY_TWO_FIXED_PAIR_PRIORS_ALL_N_STRICT_BAYES_RISK_REVERSAL.md; this fixed-n proof remains a weaker independently audited result.**

**Archive v121 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

Author candidate, 2026-12-24. Direct corollary using the independently mathematically and physically accepted full-range affine/quadratic actual positive-pair construction in optics_clear_Airy_known_eta_full_range_affine_quadratic_HIT_refinements_preserve_actual_positive_pair_KL_reversal_20261224.md. Independent static review requested. This is a decision calculation using triangular discrimination, **not** an inference that KL ordering alone orders Bayes risk. No execution, general minimax ranking, adaptive comparison or hardware claim.

## Same actual full-range experiments, same true n

Keep the exact clear-Airy fixture: true cutoff \(\kappa\) uniform [1,2], \(s=1/\kappa\in[1/2,1]\), \(q=s^{-2},\eta=s,w=q\eta=s^{-1}\), registered square and zero chromatic displacement, fixed common compact spatial support with strict positive source reserve. Two fixed calibrated conditional HIT masks \(H_A=2s-1,H_B=(4s^2-1)/3\) yield one actual T/O/true-MISS outcome at each true incident with same logged iid pose law \(\lambda\), positive on the fixed fitting-square interior. True MISS includes efficiency losses. The targets are the two true incident normalized central covariances with \(\tau_1=(8/3)s^3,\tau_2=(24/7)s^4\).

Use the audited null perturbations \(F_{A,s},F_{B,s}\) and fixed baseline \(\mu_0\), spatial unit bump \(\chi\) and \(P_x=\partial_1^2-\partial_2^2\). For \(J=A,B\) take the actual positive source pair
\[
 \mu_{J,s}^\pm=\mu_0\pm(\epsilon F_{J,s}+\delta P_x\chi)
\]
with fixed small \(\epsilon>0\) and sufficiently small positive \(\delta\). At \(\delta=0\) the null perturbation is completely hidden by the ordinary field and the matching endpoint-tag J, but creates a nonzero actual tagged contrast in the other design. It changes no conditional moments up to order two. The common \(\delta\)-spin term changes both true selected covariance matrices by exactly \(4\delta\operatorname{diag}(1,-1)\) across each pair. Covariances are positive for small amplitudes. Let \(\theta_J^\pm=(\Sigma_{1,J}^\pm,\Sigma_{2,J}^\pm)\) in the Hilbert space of pairs of real symmetric two-by-two matrices with product Frobenius norm. Thus
\[
 \Delta=\|\theta_J^+-\theta_J^-\|=8\delta>0
\]
for both J; the true target gap is the same under both label designs for either pair.

Let \(\mathsf P_{R,J}^\pm\) be the actual one-record law (pose, mark) for design \(R\in\{A,B\}\) when truth is the corresponding \(\pm\) source of pair J. For any prescribed integer n≥1, the observations are exactly \((\mathsf P_{R,J}^\pm)^{\otimes n}\), n fresh independent true incidents in each experiment. Consider the fixed equal prior on those two source alternatives, and squared product-Frobenius estimation loss for their covariance pair, allowing arbitrary output covariance estimates. This is a pair-prior decision problem, not minimax over the broader class. The posterior-mean estimate attains the Bayes risk (and its matrices are themselves positive as convex combinations here).

## Exact squared-loss Bayes identity

For any pair of actual n-record laws P,Q with densities p,q with respect to a common dominating measure, define
\[
 {\mathfrak D}(P,Q)=\int\frac{(p-q)^2}{p+q}
\]
with integrand zero where the denominator is zero. This is symmetric triangular discrimination. The posterior probability of the first state is \(p/(p+q)\) and the mixture density is \((p+q)/2\). Conditional squared loss of the posterior mean is the product of the two posterior probabilities times the squared target gap. Consequently
\[
 R^*(P,Q)=\frac{\Delta^2}{2}\int\frac{pq}{p+q}
       =\frac{\Delta^2}{4}-\frac{\Delta^2}{8}{\mathfrak D}(P,Q).
\]
No likelihood-ratio approximation is used. Thus for the SAME pair prior and gap, more triangular discrimination strictly lowers its squared-error Bayes risk. KL itself is not substituted for this identity.

## Bound that reverses the actual risk

Use the already certified common **integrated** positive actual T/O/MISS floor \(p_*^E\). Despite endpoint routing zeros per color, it is uniform on the fixed pose/source class. For the hidden design R=J all of the actual three-category contrast arises from the \(\delta\) term, each conditional probability difference bounded by \(2\delta\|P_x\chi\|_1\). Hence
\[
 \chi^2(\mathsf P_{J,J}^+\|\mathsf P_{J,J}^-)
 \le C\delta^2,\qquad C=12\|P_x\chi\|_1^2/p_*^E.
\]
Here \(\chi^2(P\|Q)=\int(p-q)^2/q\). Since \({\mathfrak D}\le\chi^2\) and for iid products \(1+\chi^2(P^{\otimes n}\|Q^{\otimes n})=(1+\chi^2(P\|Q))^n\) (factor the second moment of the product likelihood ratio under Q), the hidden design obeys
\[
 {\mathfrak D}_{J,J,n}
 := {\mathfrak D}((\mathsf P_{J,J}^+)^{\otimes n},(\mathsf P_{J,J}^-)^{\otimes n})
 \le (1+C\delta^2)^n-1 .
\]

For visible design \(R\ne J\), let \(d_J>0\) denote the L²(\(\lambda\)) norm of its actual T contrast at \(\delta=0\), the positive fixed full-range norm documented in the accepted construction. It is computed conceptually from the actual pose field, not an unobserved spectral readout. Choose \(\delta\) small enough that \(2\delta\|P_x\chi\|_1\le\min_J d_J/2\). The visible actual tagged probability contrast norm is then at least \(d_J/2\). Since the denominator in that conditional T-coordinate of triangular discrimination is the sum of two true T probabilities and hence at most two,
\[
 {\mathfrak D}(\mathsf P_{R,J}^+,\mathsf P_{R,J}^-)
 \ge \tfrac12\int |T^+(x)-T^-(x)|^2\,d\lambda(x)\ge d_J^2/8 .
\]
The visible n-record triangular discrimination is no smaller than the one-record value. This follows directly by marginalizing the remaining records: conditional Cauchy-Schwarz gives \((\int (p-q))^2/\int(p+q)\le\int (p-q)^2/(p+q)\) over those records. No assumption of monotone posterior KL suffices or is required.

Fix any one desired finite n≥1 in advance. Choose a shared \(\delta>0\) for both source pairs, within all positivity/target reserves and satisfying the visible-norm condition and
\[
             (1+C\delta^2)^n-1<\min(d_A^2,d_B^2)/16.
\]
This is possible by continuity at δ=0 for that fixed n. The selected source pairs and priors are then fixed before any actual data. Each has nonzero gap Δ. In the A-hidden pair prior the B endpoint experiment has strictly lower squared covariance Bayes risk than A; in the B-hidden pair prior A has strictly lower risk than B. More precisely, in each comparison the hidden-minus-visible optimal pair-prior risk is at least \(\Delta^2 d_J^2/128>0\) by the exact identity and above bounds. The common amplitude gives the same true target gap across the two pair priors.

This is a reversal for **different fixed two-point priors at the same prescribed finite true count and pose law**, proven in the actual categorical experiment, not by using KL as a risk surrogate. It includes n=1. No uniform positive covariance gap as n varies is asserted: the amplitude used to enforce comparison for an arbitrarily prescribed larger n may be smaller. It does not rank broad minimax risk, compare arbitrary losses, transfer to adaptive acquisition or claim one design physically better. No evaluated count or numerical value of \(d_J\) is provided. No execution.
