# A physical barrier to algebraic recovery by ordinary Fourier-moment duals

**Reviewed scope:** True physical compact positive spin family; κ analyticity and cutoff-zero structure yield subpower residual lower under ordinary polynomial factorial coefficient test budget. Includes finite analytic/meromorphic calibrated tag examples only, no all-likelihood minimax implication. Nonlinear Lipschitz reduction only for finite moment dual metric.

**Proposed analytic result, subsequently independently reviewed.** For a concrete continuum clear-Airy class, including an admitted genuinely necessary one-tag rescue, the usual bounded-patch moment method cannot reach an algebraic upper merely by replacing flat-top windows with more clever ordinary polynomial tests of controlled factorial Cauchy budget. The obstruction is on test/approximation design and uniform stability in its moment norm, not on arbitrary likelihood estimators or rates of the physical observation.

## A physical signed source family and one exact test kernel

Take a fixed known incident density \(\nu\) bounded below on an inner interval of \([\kappa_-,\kappa_+]\subset(0,\infty)\), one actual native square \(Q\) with \(W=\widehat{\mathbf 1_Q}/|Q|\), known efficiencies, shifts and optional lossless calibrated tag probabilities. Restrict to a strict positive compact baseline and the physical conditional perturbations
\[
 f_\kappa=f_0+\epsilon_0 b(\kappa) f_\star,\qquad
 f_\star=(\partial_1^2-\partial_2^2)\chi,\qquad \|b\|_\infty\le1 ,
\]
where \(\chi\) is smooth, centered and compactly supported inside the baseline's positive region, of unit mass, and \(\epsilon_0>0\) is fixed sufficiently small for positivity and all support/size reserves. Spectral weights and every conditional mass and centroid are unchanged. The pre-phase target spin changes by \(4\epsilon_0\int b(\kappa)\tau(\kappa)d\nu/Z_\tau\) (up to the fixed normalized spin convention) and true target shear can if needed be realized by the usual positive aggregate covariance pullback about an admitted interior aligned baseline. Taking a supremum over continuous bounded \(b\) instead of measurable ones gives the same \(L^1\) residual by approximation on the fixed spectral measure. This is not a merely formal polynomial Taylor source.

A real linear ordinary-moment test on raw Fourier differences uses a tuple of polynomials \(P_j\), one per available row \(q_j=1,h_j\) (or equivalent retained outcomes). Ignore fixed overall area constants by taking the actual normalized field \(\widehat J_q/|Q|\) throughout. Change cutoff variable in its frequency integral to \(k=\kappa \xi,\ |\xi|\le1\). After removing the known constant \(\epsilon_0\), the resulting source response per cutoff is the real restriction of
\[
 G_P(z)=z^2\sum_j\eta(z)q_j(z)
 \int_{|\xi|\le1} H_1(|\xi|)\,
       W(z\xi)\,\widehat f_\star(z\xi)\,
       e^{-iz\xi^\top d(z)}\,P_j(z\xi)\,d\xi .
\]
If taking a real component of complex coefficients, use the holomorphic real-part restriction \((G_P(z)+\overline{G_P(\bar z)})/2\). The rescaled clear Airy overlap \(H_1\) is a bounded real function on the fixed unit disk; the moving cutoff no longer occurs in the analytic variable \(z\). The spin derivative contributes another factor \(z^2\), since \(\widehat f_\star(z\xi)=z^2(\xi_2^2-\xi_1^2)\widehat\chi(z\xi)\). Hence on this physical submodel the exact worst residual, up to constant normalization, is
\[
 \varepsilon_P=\int |g(\kappa)-G_P(\kappa)|\,d\nu,\qquad
 g=\tau/Z_\tau ,
\]
for estimation of the chosen spin row. This is the same low quadratic coefficient read by the desired positive spectral germ, not a sensor-plane unweighted Airy moment. The entire square multiplier is retained in the response.

## Ordinary derivative budget implies a subpower approximation barrier

Fix the spatial complex Cauchy radius \(\rho>0\) of the ordinary-moment framework. Write \(P_j(k)=\sum_\alpha c_{j,\alpha} k^\alpha\) and define
\[
 \mathcal B(P)=\sum_{j,\alpha}|c_{j,\alpha}|\,
        \alpha! \rho^{-|\alpha|} .
\]
This is the effective absolute derivative-test budget in the usual comparison: fixed-complex-neighborhood spatial continuation from patch sup discrepancy \(\delta\) gives ordinary test error at most \(\delta e^{O(\log(1/\delta)/\log\log(1/\delta))}\mathcal B(P)\), up to fixed conventions. A degree-\(N\) disk-sup bounded test has the familiar sufficient budget \(C^N N!\). Importantly, the result here uses the more precise coefficient budget, not just the maximum degree or an upper inequality on that degree.

First take \(d=0,\eta=\tau=1\) and the ordinary row. For complex \(z\) and every real \(|\xi|\le1\),
\[
 |P_j(z\xi)|\le
 \left(\sum_\alpha|c_{j,\alpha}|\alpha!\rho^{-|\alpha|}\right)
 e^{2\rho |z|}.
\]
This follows from the factorial series or the corresponding termwise maximum. The square and compact bump transforms have exponential-type bounds; thus \(G_P(0)=0\) and \(r_P(z)=g(z)-G_P(z)\) is entire with \(r_P(0)=1\) and
\[
 \sup_{|z|\le R}|r_P(z)| \le C(1+\mathcal B(P))(1+R)^C e^{C R}.
\]
The same argument admits bounded real positive branch efficiencies and tags on the physical interval whose products \(\eta q_j\) extend meromorphically through the complex plane with only a pole at zero of order strictly less than four and a finite-order entire growth bound after cancellation. Require \(z\,d(z)\) to extend holomorphically with polynomial growth, and require \(g\) to extend entirely with a fixed finite-order bound and \(g(0)\ne0\). Allowing such fixed growth makes the last exponent \(C R^\gamma\) for some fixed \(\gamma\ge1\); the response still vanishes at zero. These are sufficient hypotheses for the barrier, **not** required calibration assumptions of the actual upper or claims for arbitrary spectral tag functions.

Let \(T_{j-1}\) now denote the Taylor polynomial of \(r_P\) centered at zero, degree \(j-1\). Choose Cauchy radius \(R\asymp j^{1/\gamma}\). On any fixed positive cutoff interval \(I\) on which the spectral density is bounded below, the Taylor tail is bounded by
\[
 \sup_I |r_P-T_{j-1}|\le (1+\mathcal B(P))(C/j^{1/\gamma})^j .
\]
The fixed polynomial factor in \(R\) and the Cauchy exponential are absorbed into \(C^j\). For any ordinary polynomial of degree \(j-1\), its value at zero is bounded by \(C_1^j\) times its \(L^1(I)\) norm: e.g. use the rescaled Legendre coefficient integral and the exponential extrapolation bound to zero, with the finite polynomial prefactor absorbed. Since \(T_{j-1}(0)=r_P(0)\), the exact physical residual therefore satisfies, for every sufficiently large \(j\),
\[
 |g(0)| \le C_2^j \varepsilon_P
             +(1+\mathcal B(P))(C_3/j^{1/\gamma})^j .
\]
Choose \(j\) a sufficiently large fixed multiple of \(\log(2+\mathcal B(P))/\log\log(3+\mathcal B(P))\) with a fixed floor, and increase that floor if needed. The last term is at most \(|g(0)|/2\). Consequently
\[
 \varepsilon_P\ \ge\
 c\exp\!\left[-C\frac{\log(2+\mathcal B(P))}
                   {\log\log(3+\mathcal B(P))}\right].
\]
The proof uses a spectral **probe of analytic test response versus cutoff**, not a measurement of cutoffs outside their admitted range. In particular \(\kappa=0\) is a complex-analytic restriction proving an approximation bound, not a new physical pole or observation.

A more limited version, when \(\eta q_j,z\,d(z),g\) extend only to one fixed disk \(|z|\le R>2\kappa_+\) with suitable pole/vanishing assumptions, gives a geometric obstruction for \(e^{O(N)}\)-conditioned degree-\(N\) tests. For each real \(\xi\) one-dimensional Chebyshev propagation bounds \(P_j(z\xi)\) on that disk by \(C^N\) times the real disk sup. Replace the displayed entire tail by \(C C_0^N(1+\sum_j\|P_j\|_\infty)(\kappa_+/R)^j\). Legendre propagation to zero may defeat this particular tail ratio; instead use direct Lagrange propagation from a fixed inner real cutoff interval, with contour radius \(R\), degree \(j\asymp N+\log(2+\sum\|P_j\|_\infty)\), and remainder \((v/(R-v))^j\) for sample points \(\le v<R/2\). Cauchy derivative control on the inner interval upgrades its \(L^1\) error to a pointwise bound \(\lesssim\sqrt{M\varepsilon_P}+\varepsilon_P\), \(M=C C_0^N(1+\sum\|P_j\|_\infty)\). This yields \(\varepsilon_P\ge e^{-CN}(1+\sum\|P_j\|_\infty)^{-C}\). It is weaker than the entire factorial-budget result; no identity outside the optical model is assumed.

## Consequences, nonlinear stability and actual tag examples

Under the existing ordinary Cauchy measurement-error proof, to make \(\delta e^{o(\log(1/\delta))}\mathcal B(P)\) small one must stay with \(\log(2+\mathcal B(P))=O(\log(1/\delta))\). The proved residual barrier then leaves at best \(\exp[-C\log(1/\delta)/\log\log(1/\delta)]\) within this test-and-norm framework, not any algebraic \(\delta^\beta\) with fixed \(\beta>0\). Thus even finer positive-ray localization by these ordinary duals cannot turn exact finite-jet observability into an algebraic *certificate via this error ledger*. This does not show that the actual statistical experiment saturates Cauchy's test budget, or that likelihood fitting, different kernels, other spectra or other calibrated tags cannot achieve an algebraic rate.

The same barrier applies to a nonlinear ordinary-moment decoder assumed uniformly Lipschitz in the dual moment norm of the above budget. On this convex signed physical submodel, moment map \(M\) and target \(T\) are linear in \(b\). A decoder of maximum error \(\varepsilon\) and Lipschitz constant \(L\) implies \(|T(b)|\le 2\varepsilon\|b\|_\infty+L\|M b\|\) by comparing against the baseline and scaling. Extend this linear functional from the graph of \(M\) to the product norm by real Hahn–Banach. The finite-dimensional moment component of the extension is a polynomial tuple of budget at most \(L\), and the residual functional has norm at most \(2\varepsilon\) in \(L^\infty\) duality, exactly the \(L^1(d\nu)\) residual above because both terms have densities. This does not constrain an arbitrary nonlinear unstable decoder or a method controlling a different statistical metric.

An actual **needed one-tag** example covered by this barrier is \(\kappa\in[1,2]\), \(\eta=1/\kappa,\tau=1,d=0\), and \(h=\kappa-1\). On the admitted interval these are valid physical probabilities; \(a=\kappa=1+h\) satisfies the tagged row criterion, while the independently audited untagged efficiency classification gives an exact same-ordinary-law pair on the broad admitted class. The factors \(\eta\) and \(\eta h\) have at most simple poles at zero, canceled by \(z^4\), so the same factorial-budget obstruction holds on this truly tagged, exactly observable model. Likewise the unit-gain fixed-direction example \(d(\kappa)=\epsilon_d\kappa^2 e_1\) and \(h=(\kappa^2-1)/3\) on \([1,2]\) has polynomial growth of \(z d(z)\) and is covered with finite \(\gamma\), provided the corresponding audited ordinary alias class is admitted. These examples use actual mutually exclusive branch marks and no extra photons. More singular or irregular known tag probabilities need not meet this obstruction; in particular if calibrated spectral weights cancel the zero of the raw test response at \(z=0\), this proof supplies no contradiction. No generic optimality, arbitrary-tag minimax bound, observed negative or zero cutoffs, detector claim, data, or runs.

**Fixed-trace shear and finite-band scope.** On the constructed signed submodel the target covariance trace and all conditional first moments are unchanged. With an interior aligned baseline the target spin is a smooth function of reduced shear with fixed positive trace, so the same obstruction applies to shear reconstructions that are uniformly stable in this particular moment norm after bounded-prior conversion to spin. It does not apply to a spectrum supported on finitely many cutoffs: the interval \(L^1\)-to-extrapolation step is essential. Nor does it show that signed-germ jet estimators using calibrated references or observations outside the actual common moment experiment are bounded by this certificate.
