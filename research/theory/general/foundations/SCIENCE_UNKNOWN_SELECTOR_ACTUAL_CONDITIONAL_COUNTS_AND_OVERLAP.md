**New recovery-stage document, independently statically audited; not an original historical byte stream.** Same-data actual per-setting ratios and observed Gram fit conditional on genuinely nonreactive complete design; structural overlap yields sufficient leading raw fit, Gram failure is probability; bare positivity even known no uniform risk. No iid within balanced permutations or arbitrary nuisance regularity.

# Same-paid-data allocation: conditional counts, nonuniform design, and a fail-closed overlap test

**Proposed quantitative analytic follow-up, pending independent audit.** In the exogenous announced five-binary-setting Airy chart, a fitted setting propensity need not be treated as an additional independent uncertainty. Conditional per-setting counting gives a direct local event bound. Under suitable joint pose/selector overlap, a conditional polynomial fit gives the same near-parametric raw-field scale as known-propensity weighting, without estimating a continuous propensity. Positivity alone with no uniform overlap yields no uniform rate even for the eventual shear target. No data, numerical execution, allocation optimum or hardware claim.

## Experiment and notation

There are \(n\) actual independent true incidences for the iid branch, with logged pose \(X_i\), premark setting \(L_i\) on each trial including true MISS, and its single categorical outcome. For ordinary field \(J_H\), the response \(Y_i^H\) is total HIT. For setting \(j\), the available binary \(Y_i^j\) on trials with \(L_i=j\) records chosen-group HIT, with zero on its other-group HIT and MISS. Under exogeneity and the same calibrated optical state, \(E[Y_i^j\mid X_i,L_i=j]=J_j(X_i)\) and ordinary is \(J_H\). No latent state–selector coupling is admitted. We condition on a nonreactive full realized design; independence of responses follows from fresh source/mark draws independent of that design, and not from independence of the several row estimators on common records.

On a fixed fitting square \(P\), let \(\mu\) denote uniform *probability* and let the actual pose density be \(g(x)\) with respect to area. For the iid design set \(a_j(x)=|P|g(x)e_j(x)\), with \(e_j(x)=\Pr(L=j\mid X=x)\), and \(a_H(x)=|P|g(x)\); these give the subprobability densities of active rows relative to \(\mu\) on \(P\). The \(a_j\) may vary nonuniformly, be unknown, and need not be smooth. The conditioning result itself does not require a density; conditions for a uniform iid rate will be explicit. The known original optical routing powers and matched spatial kernel remain distinct from these assignment densities.

## 1. Conditional ratios from the same paid counts

In a predeclared pose cell \(C_b\subset P\), let \(N_b\) be all true trials, \(N_{bj}\) mask-j trials (including its MISS), and \(K_{bj}\) chosen-group HITs in them. With \(N_{bj}>0\), the empirical pooled ratio obtained by inserting \(\hat e_{bj}=N_{bj}/N_b\) is **exactly**
\[
 \frac{1}{N_b}\sum_{i:X_i\in C_b}
       \frac{1_{\{L_i=j\}}Y_i^j}{\hat e_{bj}}
 =K_{bj}/N_{bj}.
\]
There is no independent propensity-variance debit. Conditional on logged poses/settings this is centered at \(\bar J_{bj}=N_{bj}^{-1}\sum_{X_i\in C_b,L_i=j}J_j(X_i)\); its actual variance is \(\sum_i J_j(X_i)(1-J_j(X_i))/N_{bj}^2\le1/(4N_{bj})\). Conditional on the count alone in the iid design, its fixed-cell Bernoulli mean is instead the average weighted by \(g(x)e_j(x)\) in the cell, not the pose-uniform average. Both views show why simply replacing a pointwise frequency by a broad bin count can bias a spatial projection.

For a prespecified cell cover with diameters \(\ell_b\) and a certified common Lipschitz constant \(L_J\), the row mean is within
\[
 L_J\ell_b+
 \sqrt{\log(2B(K+1)/\gamma)/(2N_{bj})}
\]
throughout \(C_b\) simultaneously with conditional probability at least \(1-\gamma\), by Hoeffding over \(B\) cells and \(K\) settings plus ordinary. The ordinary row uses \(N_b\). An empty required count means use an uninformative interval, leave the entire prior, or refuse the comparison. A local neighborhood and smoothing bandwidth may be chosen using only the realized exogenous design (not outcomes) before applying the corresponding finite conditional union. More general nonnegative local weights of sum one pay spatial Lipschitz debit \(L_J\sum_i u_i|X_i-x|\) and noise radius \(\sqrt{(\sum_i u_i^2)\log(2B(K+1)/\gamma)/2}\) for a prescribed finite collection of evaluation rules. Neither unknown propensity smoothness nor extra counted experiments is needed for these direct conditional claims.

For example, if each \(a_j\ge\rho>0\) a.e. on \(P\), cells of side comparable to \(h\) each have pose-setting probability at least \(c\rho h^2\) with fixed geometry. Standard binomial count concentration gives \(N_{bj}\ge c n\rho h^2/2\) simultaneously except with probability at most \(B(K+1)e^{-c'n\rho h^2}\). Thus a regular mesh with \(h\asymp(\log n/(n\rho))^{1/4}\) gives the usual \(O((\log n/(n\rho))^{1/4})\) 2D Lipschitz raw bound at a polynomial failure level for fixed \(\rho\). This is only one sufficient local construction and is not a universal limit on statistical use of the analytic mean.

## 2. Stronger conditional Legendre least squares without known \(e_j\) or \(g\)

Use the product Legendre vector \(\phi(x)\in\mathbb R^d\) of coordinate degrees at most \(m\), orthonormal for \(\mu\), \(d=(m+1)^2\), with \(\|\phi(x)\|^2\le d^2\). Let \(I_{ij}\) be the design indicator of a trial in \(P\) with mask \(j\) (in \(P\) alone for ordinary). Set
\[
 G_j=\frac1n\sum_i I_{ij}\phi(X_i)\phi(X_i)^\top,\qquad
 \hat f_j(x)=\phi(x)^\top G_j^{-1}\frac1n\sum_i I_{ij}\phi(X_i)Y_i^j .
\]
Only actual design data enter \(G_j\); invert only on a positive certified eigenvalue \(\lambda_j=\lambda_{\min}(G_j)>0\), with an admitted prior fallback if a required row cannot be certified. No use of estimated inverse propensity. For the conditional weight \(l_i(x)=I_{ij}\phi(x)^\top G_j^{-1}\phi(X_i)/n\), exactly
\[
 \sum_i l_i(x)^2=\frac{\phi(x)^\top G_j^{-1}\phi(x)}n\le\frac{d^2}{n\lambda_j}.
\]
Let \(p_{j,m}\) be an allowed polynomial with \(\|p_{j,m}-J_j\|_{\infty,P}\le b_m\). The known actual bounded bandlimited Airy mean class admits uniform \(b_m=C C_0^{m+1}/(m+1)!\) by a total Taylor polynomial of degree \(m\), which is in this product space. Conditional mean error from approximating \(J_j\) by \(p_{j,m}\) is amplified at each x by at most \(b_m\sum_i|l_i(x)|\le b_m d\sqrt{N_{Pj}/(n\lambda_j)}\), where \(N_{Pj}=\sum_i I_{ij}\); the exact polynomial reproduces, so add only the direct \(b_m\). The centered stochastic error is a polynomial with conditional independent bounded increments of ranges \(|l_i(x)|\). Apply conditional Hoeffding on the same virtual rectangular degree-m norming grid: Markov derivative bounds and spacing \(c/m^2\) give \(O((m+1)^4)\) grid points and a factor at most two from grid max to sup. Thus with \(u=\log[C(K+1)(m+1)^4/\gamma]\) a valid simultaneous conditional raw radius rowwise is
\[
 R_j\le b_m\big(1+d\sqrt{N_{Pj}/(n\lambda_j)}\big)
                +2d\sqrt{u/(2n\lambda_j)} .
\]
This proof charges the actual paid row count through the design Gram and leverage. The grid is a mathematical bound, not an added pose. Eigenvalue and actual design overlap can be checked without any mark responses. A small \(\lambda_j\) can make a bound useless even at large total n.

**Uniform rate only with a structural overlap condition.** If \(a_j\ge\rho>0\) a.e. for every required row (exact \(a_j\), and even its exact numerical floor, need not be used by the estimator), \(\Sigma_j=E G_j\succeq\rho I\). For any unit vector \(v\), one iid quadratic summand is in \([0,d^2]\), so scalar Hoeffding bounds its centered empirical average. A \(1/4\)-net of size at most \(9^d\) on the real unit sphere controls symmetric operator norm by twice the net supremum. Consequently
\[
 \Pr(\|G_j-\Sigma_j\|_{\rm op}>\rho/2)
 \le 2\,9^d\exp[-n\rho^2/(8d^4)] .
\]
This deliberately crude proof suffices for fixed \(\rho\), \(m\asymp\log n/\log\log n\) and conditional failure \(n^{-2}\): all raw radii are \(n^{-1/2+o(1)}\), including the Gram exceptional event. After a measurable admitted near-fit on the same fixed square and the previously proved exact-field signed-germ modulus, this also retains the fixed-overlap sufficient subpower shear RMSE scale \(C\exp[-c\log n/\log\log n]\) with bounded-prior loss on failure. No uniform constant over \(\rho\downarrow0\), or global risk optimality, follows from this statement.

**Known design comparison.** If both the nonuniform pose density and selector are known, the usual uniform-square projection coefficients instead use true scores \(I_{ij}Y_i^j/a_j(X_i)\), whose population expectations are the uniform-\(\mu\) Legendre coefficients. With \(a_j\ge\rho\) their fixed evaluation-kernel variance is \(\le d^2/\rho\) and their individual magnitude \(\le d^2/\rho\). This avoids the empirical Gram gate and gives the direct Bernstein noise radius \(C[d\sqrt{u/(n\rho)}+d^2u/(n\rho)]\), plus the usual factorial projection bias. In the unknown design case the proof supplies the same fixed-overlap leading raw order, but with random conditioning, a proof debit for its failure and potentially different constants. An arbitrary plugged-in continuous \(\hat e(x)\) is not justified by cell counts alone: same-data weighting would require its own design-balance and bias analysis.

**Randomized balanced blocks.** A separately stipulated nonreactive design can assign preset integer quotas for each mask at every fixed pose or inside every fixed cell, randomly ordering the quotas before outcomes. Conditional on the realized schedule, tests above require only fresh independent optical incident responses, not iid mask assignments inside a permutation. At one exact pose its row average has no spatial smoothing debit; in a cell retain the diameter debit and charge all actual quotas. For the polynomial method use its observable Gram gate; an iid Gram probability calculation does not apply unchanged to dependent block assignments. Blocks chosen after reading past outcomes need appropriate predictable-time analysis rather than treating the full realized schedule as exogenous. No balancing is free physical reuse, and these abstract designs stipulate matching source/optical state across all trials.

## 3. No uniform consistency from bare positive unknown overlap

The previously audited single-mask even-rational \(E_0\) alias supplies an admissible fixed pair with true shear gap \(\Delta>0\), equal \(E_0\) and ordinary HIT/MISS laws at every pose, and otherwise the same physical chart. Use iid source-independent allocation with \(e_{E_0}=1-\epsilon\) everywhere and distribute \(\epsilon>0\) among the other four masks. Those two worlds share exactly the same logged design law. On the event no non-\(E_0\) selector is used their full recorded laws coincide; therefore full-record TV (half \(L^1\)) is at most \(1-(1-\epsilon)^n\le n\epsilon\). For each \(n\) the class of all strictly positive assignments permits \(\epsilon\le1/(4n)\), so the two-point worst squared-shear risk is at least \((\Delta^2/8)(1-\mathrm{TV})\ge3\Delta^2/32\). This is a lack of *uniform* consistency over arbitrary positive allocations, even if the actual choice is known to the estimator, not a contradiction to exact identification for any fixed positive exogenous design. The avoided assumption is a uniform lower on informative design counts (or another quantitative observability condition).

Scope refinement: a per-incident log including MISS suffices for the conditional-count and Gram certificates as written. Exact exogenous recovery can sometimes use less bookkeeping: if both HIT subgroups still retain the setting and the ordinary HIT probability is known from true-incidence accounting, then \(e_j(x)=\Pr(L=j,H\mid x)/J_H(x)\) wherever \(J_H>0\) because total HIT is setting-invariant; when \(J_H=0\) all raw rows vanish. Finite uncertainty then belongs to a different capture-conditional denominator ledger. A completely setting-unlabelled HIT mixture does not supply those two setting-specific subgroups.

Dependencies: optics_airy_announced_selector_unknown_allocation_and_latent_coupling_alias_20261223.md (selector exact scope; independent note regarding HIT-only labels); optics_airy_announced_five_binary_shear_incident_finite_dose_and_joint_lower_transfer_20261223.md (signed-germ modulus); optics_airy_rational_splitter_full_law_even_alias_non_even_confluence_20261223.md and optics_rational_splitter_even_alias_non_even_confluence_independent_instrument_audit_20261223.md (actual single-even-mask alias). No runs.
