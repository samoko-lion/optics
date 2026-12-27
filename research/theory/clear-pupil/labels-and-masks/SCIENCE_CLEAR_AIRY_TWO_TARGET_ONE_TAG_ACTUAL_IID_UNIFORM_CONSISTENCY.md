# Actual iid consistency for the one-tag, two-target clear-Airy example

**Archive v117 review status (2026-12-24): independent mathematical and physical scope reviews PASS under the stated model and guards. Candidate wording below retained as proof provenance.**

Author mathematical note, 2026-12-24. This is a qualitative stability-to-statistics consequence of the exact two-target identification and ordinary-null construction in optics_clear_Airy_known_eta_two_target_covariances_one_full_field_tag_vs_three_direct_HIT_scores_exact_contrast_20261224.md. It is conditional on that exact result's independent audit. No numerical rate, execution, practical dose, comparison of optimal statistical performance across marked designs, or hardware claim.

## Fixed physical and statistical class

Use precisely the known clear pupil and fixed registered native square, true \(\kappa\) uniform on [1,2], \(s=1/\kappa\in[1/2,1]\), true marginal \(q(s)=s^{-2}\), \(\eta=s\), zero phase and one conditional routing probability \(h=s/2\) of the exact two-target example. The selected normalized relative densities are \(\tau_1=(8/3)s^3,\tau_2=(24/7)s^4\). Let K be a fixed compact spatial disk and let \(\mathcal M\) consist of all probability measures \(\nu\) on \([1/2,1]\times K\) with prescribed s marginal \(q(s)ds\). This is exactly the enclosing class of measurable conditional unit spatial probability laws \(\mu_s\) on K, modulo q-almost-everywhere changes, by regular conditional probabilities on compact metric spaces. No spectral smoothness, finite template, or TV-norm compactness is assumed.

The design is a fixed iid known pose distribution \(\lambda\) on a fixed compact square D with a density positive almost everywhere on its nonempty interior (e.g. uniform). Each of n true independent incident opportunities yields **one** logged pair \((X,M)\) of pose and actual mark \(M\in\{T,O,\mathrm{MISS}\}\), with true pooled MISS including efficiency loss. The pose is independent of source/color and used by the calibrated square operator. This is the actual fixed iid experiment, not noiseless Fourier data or n per category. Denote the resulting probability law of one record by \(\mathsf P_\nu\).

Write \(K_s(x,y)\) for the normalized clear-pupil square capture probability at pose x of a photon from position y, conditional on color and prior to efficiency. It lies in [0,1] and is jointly continuous on \([1/2,1]\times D\times K\), since the normalized Airy PSF at positive finite cutoff is jointly continuous and the fixed square integral is over a bounded translated region. Actual conditional T and O means are respectively
\[
 t_\nu(x)=\int \eta(s)h(s)K_s(x,y)\,d\nu(s,y),\qquad
 o_\nu(x)=\int\eta(s)(1-h(s))K_s(x,y)\,d\nu(s,y).
\]
MISS is \(1-t_\nu-o_\nu\). The target map \(\Theta(\nu)=(\Sigma_1,\Sigma_2)\) is the pair of central covariances of the true prewindow weighted unit spatial marginals \(\int \tau_i(s)\,d\nu(s,y)\). Use the product Frobenius norm on this pair.

## Deterministic compact inverse modulus

The class \(\mathcal M\) is compact for weak convergence: the underlying product is compact metric, and the fixed marginal condition is weakly closed. The two raw mean maps are continuous into \(C(D)\) in sup norm, not only pointwise. Indeed a weakly convergent sequence tests each fixed continuous kernel; uniform continuity of the kernels on the compact product gives a common modulus in x and a finite pose net upgrades pointwise convergence to uniform. The target map is continuous because all \(\tau_i(s)\), \(\tau_i(s)y\) and \(\tau_i(s)yy^\top\) are bounded continuous on the product, and centering is a finite continuous operation.

On the compact record space \(D\times\{T,O,\mathrm{MISS}\}\), use a bounded compatible metric, and the bounded-Lipschitz distance \(d_{\rm BL}\) between probability laws (test functions of sup norm at most one and Lipschitz constant at most one). This metrizes weak convergence there. The observation map \(\nu\mapsto\mathsf P_\nu\) is continuous even in TV under sup convergence of the categorical fields. If \(\mathsf P_\nu=\mathsf P_{\nu'}\), their actual conditional mark means agree \(\lambda\)-almost everywhere and, by continuity and positive design density, on the open interior of D. The exact one-tag signed-germ theorem then gives \(\Theta(\nu)=\Theta(\nu')\). No inverse uniqueness of the full source profiles is required.

Define
\[
 \omega(r)=\sup_{\nu,\nu'\in\mathcal M:\ d_{\rm BL}(\mathsf P_\nu,\mathsf P_{\nu'})\le r}
             \|\Theta(\nu)-\Theta(\nu')\|.
\]
Then \(\omega(r)\to0\) as \(r\downarrow0\). Otherwise a sequence with observational distance tending to zero and a separated target pair has a convergent subsequence of admitted pairs by compactness. Its limit has equal actual joint observation laws and distinct target covariances, contradicting exact fiber constancy. The same argument works directly with the sup distance of the two raw mean fields. It proves an abstract uniform inverse modulus for the target only; it does not evaluate or bound its speed by a particular power, logarithm, or finite condition number. The fixed common support, fixed known operator and fixed design patch matter.

## Measurable actual-count estimator and risk bound

For any deterministic \(r_n\downarrow0\) choose in advance a finite list \(\nu_{n,1},\ldots,\nu_{n,L_n}\in\mathcal M\) whose actual observation laws form an \(r_n\)-net of the compact observation image in d_BL. The centers may be taken from that image; no latent colors or unrecorded positions are needed by the estimator. Let \(\widehat{\mathsf P}_n\) be the empirical law of the n actual iid records. Choose the first index minimizing \(d_{\rm BL}(\mathsf P_{\nu_{n,j}},\widehat{\mathsf P}_n)\), and output its \(\Theta\). This is measurable: for each fixed candidate probability, bounded-Lipschitz distance is a continuous function of the empirical law in the weak topology, and there are finitely many candidates. Computational efficiency is not claimed. By comparison with the nearest net point and the triangle inequality, for every truth \(\nu\),
\[
 d_{\rm BL}(\mathsf P_{\widehat\nu_n},\mathsf P_\nu)
   \le r_n+2d_{\rm BL}(\widehat{\mathsf P}_n,\mathsf P_\nu).
\]

For clarity the empirical deviation here is uniformly small without any model smoothness. For each \(u>0\), the test class of bounded 1-Lipschitz functions is compact in uniform norm by Arzelà-Ascoli. Take a finite u/4 sup-norm net of tests with cardinality \(L(u)\). If \(d_{\rm BL}(\widehat{\mathsf P}_n,\mathsf P_\nu)>u\), then one test in that net has absolute empirical deviation greater than \(u/2\). Bounded iid observations in [-1,1] and Hoeffding therefore give
\[
 \sup_\nu \Pr_\nu\{d_{\rm BL}(\widehat{\mathsf P}_n,\mathsf P_\nu)>u\}
 \le \min\{1,\,2L(u)e^{-nu^2/8}\}.
\]
The numerical exponent follows from range length two and threshold u/2. This uses one draw per true opportunity and accommodates dependence of the estimated two target rows arising from the same marks.

Let \(D_\Theta\) be the finite diameter of the compact target image (bounded by the common spatial support). For every u,
\[
 \sup_{\nu\in\mathcal M}\mathbb E_\nu
       \|\Theta(\widehat\nu_n)-\Theta(\nu)\|^2
 \le \omega(r_n+2u)^2+
      D_\Theta^2\min\{1,\,2L(u)e^{-nu^2/8}\}.
\]
Taking n to infinity for each fixed u and then u to zero proves uniform mean-square consistency. Alternatively choose a deterministic slowly decreasing u_n using finite covering numbers. If individual true shear is computed from covariance, impose a common positive tensor floor/compact admissible target and use a continuous stable projection and the usual covariance-to-shear map; the unconditional covariance result itself has no SPD restriction. This is a statistical existence construction, not a practical estimator or a dose prescription.

## Distinct comparison experiments

Under the broad reserve admitting the fixed simultaneous ordinary-null positive pair from the exact example, the ordinary unmarked actual laws agree at all poses for that pair. The pair's product-Frobenius target gap \(\Delta>0\) gives ordinary minimax root-mean-square lower bound \(\Delta/2\) at every n, including for causal bounded-pose policies whose pose choice is the same function or conditional kernel of the observed history. This follows from the same transcript law and the Hilbert squared-loss midpoint identity. In contrast the above fixed iid one-tag minimax covariance RMSE tends to zero. Hence there is an eventual strict broad risk comparison at equal true n on this fixed shared prior, but with no calculated dose or count rate. A narrower prior not admitting the ordinary pair cannot inherit that lower.

The separate three-HIT-category direct score construction also identifies both target moments by exact weighted raw fields: each vector coordinate of its direct conditional mean is the appropriate a row, so with efficiency the observed linear mean is the true selected target row and the exact clear signed average suffices. Compactness gives the same type of qualitative uniform consistency under that distinct actual iid mark law. Its finite conditional score second moments are bounded, enabling separate finite-dose procedures; they do not imply the two direct weights can be decoded pointwise from the single-tag law. Conversely the exact one-tag germ recovery is not a quantitative guarantee that it is as statistically well conditioned as the direct three-score code. No Markov ordering, equal-error count, or optimal mark-allocation theorem is asserted. No execution.
