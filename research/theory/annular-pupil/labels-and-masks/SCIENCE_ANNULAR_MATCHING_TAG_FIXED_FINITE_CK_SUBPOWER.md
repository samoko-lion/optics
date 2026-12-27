> Archived author-only source with independent static review; candidate wording retained. No experimental or instrument validation.

# Fixed finite spectral smoothness does not by itself remove the actual matching-tag subpower obstruction

Short conditional synthesis of the actual tagged spectral-power lower and the existing fixed guarded raw-pose upper. Adds an explicit smooth polynomial spectral dual so the actual hard pairs obey any separately fixed finite derivative caps with baseline slack. This is not an all-order spectral envelope theorem, a new device experiment, or a matched leading constant.

## 1. Same actual experiment and restricted prior

Use the known calibrated normalized hard-annulus exact matching HIT tag with fixed reciprocal-cutoff bracket \([L,U]\), uniform known \(s\), unit efficiency, zero displacement, real fixed square and bounded real registered causal or iid poses, true incidents recorded as tagged HIT / other HIT / MISS. The actual tag is \(h(s)=s^3/(2U^3)\) and the selected \(\tau=A s^3\), \(A=(\int s^3d\nu)^{-1}\). Restrict the broad source prior to profiles with a **fixed finite** number \(K\) of bounded spectral derivatives in \(s\), for example bounds on \(\sup_s\|\partial_s^j f_s\|_{L^\infty_x}\) or on the corresponding total variation norm for \(0\le j\le K\). Assume the common smooth centered radial baseline with strict positive spatial perturbation and covariance/support reserve is admitted with slack in these finite bounds; nonzero perturbations are not excluded by additional exact shape/endpoint constraints. The proof below concerns that explicit smoothness-cap class, not every narrower class called “smooth.”

The earlier actual tagged adaptive lower used spectral coefficients \(b_m\) bounded but only measurable, annihilating positive powers up to \(m\); the optical proof depends only on that boundedness and moment annihilation. We now choose \(b_m\) explicitly polynomial.

## 2. Polynomial spectral dual, same exponential target pairing

Scale actual cutoff to \(x=\kappa/\kappa_+\in[a,1]\), \(a=L/U\). Let \(\gamma=\log[(1+\sqrt a)/(1-\sqrt a)]\), the exterior Chebyshev exponent from this interval to zero. With ordinary Legendre polynomials \(P_j\) on \([-1,1]\), put
\[
 p_j(x)=\sqrt{\frac{2j+1}{1-a}}\,
 P_j\!\left(\frac{2x-1-a}{1-a}\right),\qquad
 K_m(x,0)=\sum_{j=0}^m p_j(x)p_j(0).
\]
The \(p_j\)'s are orthonormal in Lebesgue \(L^2([a,1])\). For every polynomial \(p\) of degree at most \(m\), \(\int_a^1 p(x)K_m(x,0)dx=p(0)\) by polynomial expansion in this orthonormal basis, evaluated at the exterior point.

The standard bound \(|P_j|\le1\) on \([-1,1]\) and the exterior degree-\(j\) Chebyshev inequality (alternation proof in the bandwidth-constants note) give \(|P_j(t_0)|\le e^{j\gamma}\), \(t_0=-(1+a)/(1-a)\). Thus
\[
 B_m=\frac{(m+1)^2}{1-a}e^{m\gamma}
 \quad\text{bounds }\sup_{[a,1]}|K_m(x,0)|.
\]
Define the real degree-at-most-\(m\) polynomial \(b_m=K_m/B_m\). Then
\[
 \|b_m\|_\infty\le1,\qquad
 \int_a^1 x^j b_m(x)dx=0\ (1\le j\le m),\qquad
 \int_a^1 b_m(x)dx=B_m^{-1}=\frac{1-a}{(m+1)^2}e^{-m\gamma}>0.
\]
This recovers the prior lower's spectral pairing on the same exponential scale, without the nonsmooth Hahn–Banach representative.

For fixed \(K\), repeated rescaled Markov inequality gives
\[
 \|\partial_x^j b_m\|_\infty\le
 [2m^2/(1-a)]^j\quad(0\le j\le K)
\]
(the derivative is zero for orders above its degree). Set \(\sigma_m=(m+1)^{-2K}\). Then all derivatives up to order \(K\) of \(\sigma_m b_m\) have a uniform bound depending only on \(a,K\), while its mean is exactly \((1-a)(m+1)^{-2K-2}e^{-m\gamma}\).

## 3. An actual smooth-in-color tagged hard pair

Use the previous real compact centered unit spatial bump \(\chi\), spin derivative \(T=\partial_1^2-\partial_2^2\), and \(q_\kappa=1/[(U-L)\kappa^2]\). Take the actual conditional source pair
\[
 f^\pm_s(u)=f_0(u)\pm\alpha\,\sigma_m\,
    \frac{x^3 b_m(x)}{\kappa_+q_\kappa(\kappa)}\,T\chi(u),
 \qquad \kappa=1/s,\ x=\kappa/\kappa_+ .
\]
For fixed bracket, \(x(s)\) is smooth with all its first \(K\) derivatives bounded, and \(x^3/(\kappa_+q_\kappa)\) is a fixed smooth factor. The chain rule and previous uniform derivative bounds make every color derivative through order \(K\) of the perturbation uniformly bounded in either stated spatial norm, because \(T\chi\) is a fixed smooth compact function. Thus sufficiently small **fixed** \(\alpha>0\), depending on the prescribed finite \(K\), positive baseline and prior slack, admits all these pairs simultaneously, not an amplitude tied to incidental computed outcomes. Their conditional mass and centroid remain unchanged, positivity and support unchanged, and the strict positive selected tensor/inverse-stretch reserve holds as before. They are genuinely smooth in the admitted spectral variable; the proof does not require a discontinuous spectral mask or spectral observation.

The earlier physical raw square spin kernel has the actual analytic cutoff expansion \(K(\kappa,p)=\kappa^4\sum_{j\ge0}A_j(p)\kappa^j\) with \(|A_j(p)|\le C M^j/j!\) uniformly over the allowed bounded poses. The all-HIT perturbation contains \(x^3 b_m(x)\) and the tagged HIT contains \(b_m(x)\), since \(h=(a^3/2)x^{-3}\), both multiplied by \(\alpha\sigma_m\). Thus the reviewed annihilation proof gives the same factorial upper on the actual three categorical probability gaps, even multiplied by \(\sigma_m\le1\). Their baseline actual categorical floors are unchanged by the smoother construction and \(f_s^\pm\ge f_0/2\). The adaptive common-history KL estimate and choice \(m\asymp\log n/(2\log\log n)\) therefore remain valid.

The selected spin gap is now bounded below by \(c_K (m+1)^{-2K-2}e^{-m\gamma}\), since the normalized target's reciprocal-cubic factor leaves precisely \(\sigma_m\int b_m\) in the selected moment. Only the polynomial prefactor is changed. Consequently, under the same actual bounded causal pose experiment and this fixed finite smoothness-cap prior with slack, the same subpower RMSE lower persists:
\[
 \mathcal R^\star_{C^K}(n)\ge c_K\exp[-C_K\log n/\log\log n].
\]
The one-sided leading-coefficient ceiling from the bandwidth refinement, \(\limsup \log(1/\mathcal R^\star_{C^K})\log\log n/\log n\le\gamma/2\), is preserved as a conditional lower statement because the lost polynomial prefactor is lower order for fixed \(K\). No leading constant equality is established.

## 4. What the same-class upper implies, and what is still open

The existing audited fixed-iid matching-tag upper is uniform over the broader compact measurable source class, so applies unchanged to this smoother subclass; one can either fit the broader admitted class or use the same feasible-fit proof restricted to the \(C^K\) class containing truth. All true incident HIT/MISS+tag marks are charged. Therefore in the stated fixed finite-cap class with the described positive slack, the upper and adaptive lower have the same subpower order up to exponent constants. Merely imposing any separately fixed order of spectral derivative bounds does not produce a uniform algebraic \(n^{-\gamma_0}\) rate for that actual calibrated matching tag. This holds at a fixed known pupil ratio and inherits compact ratio uniformity only where the preceding normalized category floors and fixed guarded windows are available.

This does not prove a lower for every possible narrower smoothness prior. Finite polynomial spectral dimension, known exact source profiles at endpoints, all-order prescribed spectral jet equality, a fixed analytic/Gevrey derivative envelope, spectral separability/radial intrinsic constraints, or additional genuinely observed calibrated labels can exclude these increasing-degree smooth witness pairs and require a separate theorem. In particular \(\sigma_m=(m+1)^{-2K}\) cannot be used to claim an all-orders derivative bound with constants independent of \(m\). No optimal leading constant or practical count, no changing-\(K\) regime, hardware or new experimental claim.

Dependencies: optics_annular_matching_cubic_HIT_tag_actual_adaptive_subpower_obstruction_20261223.md plus its independent review; optics_annular_matching_tag_subpower_bandwidth_constants_uniform_threshold_scope_20261223.md for the exterior exponent (conditional on its separate audit); optics_annular_calibrated_matching_cubic_HIT_tag_uniform_subpower_and_approx_row_20261223.md and corresponding independent audit for actual uniform iid upper. The polynomial reproducing-kernel argument above supplies the finite smoothness ingredient explicitly; no optical calculation is required.
