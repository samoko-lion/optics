# Separate author addendum — fixed quadrature-core pupil has the same exact cubic support boundary

**Independent mathematical and physical-scope PASS.** This is a separate ideal calibrated complex-pupil theorem, not a revision of the independently reviewed hard-annulus [main narrative v2](../../annular-pupil/sampling-and-stability/AUTHOR_ANNULAR_THRESHOLD_DESIGN_ANALYTIC_STATISTICS_INTEGRATED_NARRATIVE_V2.md). The linked full proofs establish the new model's exact threshold; no numerical optics, finite-dose study, new tag experiment or hardware finding is asserted.

## Known pupil and exact claim

Let Dₐ be the real centered disc indicator of radius a. Use one fixed known scalar aperture amplitude
\[
P=\gamma(D_1+i\beta D_\rho),\qquad
0<\rho<1,\quad\beta>0,\quad
0<\gamma\le1/\sqrt{1+\beta^2}.
\]
It is the quadrature superposition of **overlapping** real even clear discs, not an opaque annulus, a unit-modulus phase-only mask, or disjoint annulus/core quadrature. The core amplitude is \(\gamma(1+i\beta)\), relative phase \(\arctan\beta\). The equal mixed disc correlations cancel with opposite imaginary factors; the normalized single-pupil incoherent OTF is
\[
 H_{\rm q}(y)=\frac{H_c(y)+cH_c(y/\rho)}{Z},\qquad
 c=\beta^2\rho^2>0,\quad Z=1+c,
\]
where H_c is the actual clipped clear-disc transfer, zero beyond its cutoff. The two terms are not separately observed. The pupil is mathematically passive under the stated scalar rescaling. At maximum passive γ, uniform illumination of the outer entrance disc has integrated throughput \(Z/(1+\beta^2)\); the theorem instead normalizes the spatial kernel at its declared admitted optical plane. A separate fixed known positive scalar entrance loss is allowed if its rejection is included in true MISS, not as an assertion of equal entrance costs for different pupils. Exact known quadrature and coordinate scaling across the band are assumptions, not a measured achromatic element.

Fix positive reciprocal outer cutoff \(s\in[L,U]\), known normalized continuous q positive on the *closed* band, zero chromatic displacement (not zero internal pupil phase), a known registered fixed square, and compact independently variable unit conditional source densities. Require the broad compatible strictly positive local source reserve, including spectral endpoints in the contact case, and selected tensor/support reserve. Set \(A_\tau=(\int q s^3)^{-1}\) and \(\tau=A_\tau s^3\). Each true admitted incident is recorded as ordinary HIT or true complementary MISS; no extra color information is present.

**Theorem.** For each such fixed known \(\beta,\rho\) and band, the exact complete true square HIT/MISS probability law on a nonempty open real two-dimensional pose patch identifies the selected pre-optical cubic-weighted covariance if and only if
\[
\boxed{\rho U<L.}
\]
At strict overlap and contact there are actual positive compact unit-normalized conditional sources with identical complete optical and raw laws and distinct selected covariance. Physical shear follows only under the separate selected intrinsic-isotropic aggregate and positive tensor/inverse-pullback reserve. As in the hard-annulus model, the unit-gain ordinary **unweighted** aggregate is identified by the arithmetic average of its central signed optical germs; this is not a universal loss-of-covariance threshold. No uniform bound as β tends to zero, nor arbitrary phase-pupil claim, follows.

## What changes relative to the hard annulus

| Branch | Previously reviewed opaque hard annulus | Fixed quadrature-core theorem |
|---|---|---|
| Strict separation | First remove saturated mixed overlap and synthesize the physical clear sum by its two analytic lips; its hidden clear collar separates the components. | The actual calibrated optical transfer is already the clear sum. The same real interval \((\rho/L,1/U)\) has only the outer component active; no hidden mixed-field removal is needed. |
| Strict overlap | Five optical vector rows, including mixed branches, with a higher-order edge-aware annihilator. | Just three actual vector rows, hence an explicit weak second-order vector operator; the compact spatial spin lift uses derivatives of order at most four. |
| Contact | Separate weak scalar endpoint Green construction with the mixed branch and clearing of rational endpoint jets. | Two clear derivative branches only: explicit weak third-order scalar operator, simple edge-vanishing leading coefficient and normalized endpoint flux. The spectral adjoint polynomial in squared frequency has degree at most four; spatial derivatives of order at most ten suffice. |

These are constructive ceilings for this operator, not minimal derivative orders or finite numerical stability bounds.

**Proof route.** Exact open-pose mean equality extends globally by the compact optical frequency support; remove the known square aperture on nonzero regions and use exact continuity, not a noisy zero inversion. At strict separation, the outer signed germs follow by continuation from the actual separated interval. Subtraction from the known central sum and division by the positive c gives the inner signed germs, all at the same source factor. Cancelling the common linear odd row produces the cubic row and a known pure fifth spectral-mass correction to the raw second jets. Normalize, recover axes and diagonal, center once.

At strict overlap, choose disjoint compact interior intervals I and I/ρ. In low coordinate s, set \(w=r^2\), \(\lambda=\rho^{-2}\), \(B_j=1-\lambda^jws^2\), \(H_j=H_c(rs/\rho^j)\). The physical row decomposition is \((H_0,0),(0,H_2),(cH_1,H_1)\). The verified polynomial operator
\[
 \mathcal P_w(h_1,h_2)=\lambda(wsD_sh_1+B_0 D_s^2h_1)
 +c(\lambda^2wsD_sh_2+B_2D_s^2h_2)
\]
kills all three actual clipped rows, with the true second weak derivative locally integrable and no edge atoms. Its DC pairing with \(A_\tau s^3(1,\rho^{-3})\) is \(6A_\tau s(\lambda+c\rho^{-3})>0\). Transpose on a compact positive spectral test, use the actual high-color Jacobian factor ρ and division by q, and lift the degree-one polynomial in w by compact spin derivatives through order four. Both positive opposite-amplitude sources preserve each conditional mass and centroid while differing in selected covariance.

At contact the interior test interval disappears. With \(z=r^2, x=zs^2, B_o=1-x, B_i=1-\lambda x\), the verified scalar operator is
\[
 L_z=-sB_oB_i D_s^3+(1-\lambda x^2)D_s^2+\lambda z^2s^3D_s .
\]
Its leading simple zeros multiply the physical edge singularities; the weak product has no delta at true cutoff. The independently reviewed Green construction prescribes ordinary endpoint jets, compensating the true weighted inner derivative by \(1/(\beta^2\rho)\). The surviving clipped outer root at U and clipped inner root at L/ρ have exactly the same activity and value when L=ρU. The clearing polynomial \(D(z)=B_o(L)B_i(U)(1-U^2z)^4\) has D(0)=1; the explicit endpoint auxiliary gives a regular polynomial adjoint \(F(s,z)=\sum_{m=0}^{4}z^mf_m(s)\). No endpoint spectral atoms are included. The DC pairing \(\int s^3f_0(s)ds=6(\lambda-1)LU(1+1/(\beta^2\rho))>0\). Its finite compact lift by \((-\Delta_x)^m(\partial_1^2-\partial_2^2)\chi/q\) again gives exact optical and square-law equality, opposite true spin contrast and real normalized positive conditional sources with sufficiently small fixed amplitude.

These proof routes explain why the geometry survives a substantial change of the calibrated operator; they do not authorize applying the hard-annulus statistical instability or matching-label dose results to this new pupil.

## Explicit finite positive benchmark — not a general contrast bound

The independently reviewed special contact construction uses \(\beta=1,\rho=1/2,[L,U]=[1,2],q=1,\tau=4s^3/15\), fixed dimensionless scale R=40 and actual support radius 45 in the optical/pitch units. It has a common positive smooth compact centered unit baseline, literal coefficient and spatial derivative bounds, and one fixed rational perturbation factor \(\alpha=1/32500000\). The analytic selected covariances have the form
\[
 \Sigma_\pm=R^2[\mu I\pm d_*\operatorname{diag}(1,-1)],
 \qquad d_*=288\alpha/5.
\]
The selected first-axis difference divided by common trace is exactly \(d_*/\mu>1/400000=2.5\times10^{-6}\). Under the selected intrinsic-isotropy condition the aligned shear gap also exceeds that value. This is a genuine analytical dimensionless contrast bound for one fixed broad source pair, not the result of a simulation or estimate from an image. The two actual raw laws coincide by the full analytic identity, not by a numerical tolerance. It does not guarantee an observable tagged-grid contrast, a small-source witness, a uniform positive gap for other parameter values, practical detectability or any real apparatus. The earlier distinct hard-annulus executed two-scalar illustration and its tighter real-square witness feasibility HOLD remain unchanged.

## Scientific positioning and proof record

Quadrature cancellation itself is classical correlation algebra, not a discovery. The checked [primary literature scope](../foundations/AUTHOR_QUADRATURE_CORE_PRIMARY_LITERATURE_SCOPE.md) credits O'Neill's aperture transfer ([1956](https://doi.org/10.1364/JOSA.46.000285)), Indebetouw–Bai's modal OTF and *approximate* multi-zone cross-term treatment ([1984](https://doi.org/10.1364/AO.23.004299), §II Eqs. 3–6), established phase-step pupil studies (Som [1972](https://doi.org/10.1364/AO.11.000655), abstract reviewed) and broadband binary phase-mask design (Fontbonne et al. [2022](https://doi.org/10.1364/AO.457214), abstract reviewed). The specific question is the exact target fiber and physical positive overlap/contact aliases for independently varying extended color profiles under one fixed known two-scale law. This is a bounded related-work distinction, not an exhaustive priority claim.

Full sources: [fixed quadrature-core exact threshold](../../../theory/polarization/spectral-statistics/SCIENCE_FIXED_QUADRATURE_CORE_EXACT_CUBIC_THRESHOLD.md), [mathematical audit](../../../reviews/polarization/mathematical/spectral-statistics/SCIENCE_FIXED_QUADRATURE_CORE_EXACT_CUBIC_THRESHOLD_INDEPENDENT_REDTEAM_AUDIT.md), [physical-scope audit](../../../reviews/polarization/physical/spectral-statistics/SCIENCE_FIXED_QUADRATURE_CORE_EXACT_CUBIC_THRESHOLD_INDEPENDENT_PHYSICAL_AUDIT.md), [explicit R40 positive touching pair](../../../theory/polarization/foundations/SCIENCE_QUADRATURE_CORE_TOUCHING_EXPLICIT_DEGREE4_POSITIVE_PAIR.md), [math audit](../../../reviews/polarization/mathematical/foundations/SCIENCE_QUADRATURE_CORE_TOUCHING_EXPLICIT_DEGREE4_POSITIVE_PAIR_INDEPENDENT_REDTEAM_AUDIT.md), [physical audit](../../../reviews/polarization/physical/foundations/SCIENCE_QUADRATURE_CORE_TOUCHING_EXPLICIT_DEGREE4_POSITIVE_PAIR_INDEPENDENT_PHYSICAL_AUDIT.md), and [actual pupil normalization scope](../../../theory/polarization/foundations/SCIENCE_QUADRATURE_CORE_ACTUAL_PUPIL_NORMALIZATION_PHYSICAL_SCOPE.md).

Keep this as a distinct exact model extension. Unknown cross-phase, arbitrary complex or apodized pupils, calibrated chromatic changes, prior restrictions forcing endpoint extinction and finite-count covariance estimation require distinct proofs. Neither the main narrative v2 nor any frozen numerical receipt is modified, and human proof and literature-equivalence review remain necessary.
