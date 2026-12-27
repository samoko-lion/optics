# A physical spectral tag can rescue continuum Airy shear at exact DC

**Reviewed scope:** Unit known gain, fixed positive continuous spectrum, calibrated registered same true optics; one actual binary spectral split on the same incident record gives a single nontrivial probability h, ordinary HIT/MISS retained. For admitted fixed-direction nonreciprocal-affine shifts, 0 impossible vs 1 sufficient. General 2D at most two independent probability functions in a three-hit-category split plus MISS; low-jet span failure is not a full-law impossibility. Same reference only independent identical or identical conditional factor; actual square integral. No finite-dose or hardware claim.

Analytic donor subsequently independently reviewed. Use the connected, known **unit-gain incident** spectrum \(\nu\) and normalized clear Airy model of the audited reciprocal-affine phase classification. Cutoffs \(\kappa\) lie in a fixed compact positive interval; band-conditional post-shear, pre-phase position \(X\) is arbitrary and uniformly compact; the known chromatic displacement is \(d(\kappa)\). Let \(Y=X+d(\kappa)\) be position just before the Airy blur, and put \(s=\kappa^{-1}\). Assume the pre-phase aggregate covariance is \(T=\tau S^2\), with positive intrinsic isotropic scalar τ and common determinant-one SPD shear S. The question is exact continuum translated-square observability, not exact inference from a finite grid or finite noisy count.

## One actual categorical experiment, no duplicate observations

A Bernoulli spectral tag at each true incident has known probability \(h(\kappa)\in[0,1]\). The assumption is a calibrated **lossless split with the same conditional spatial kernel**: given \(\kappa\), assignment is independent of source position and of the actual detection/pose response, with the same registered Airy/square kernel in both branches. This is a statement of an ideal admissible receiver, not an assertion that a real optical splitter has already met the calibration. Let \(K_\kappa(x-Y)=P_\kappa(x+Q-Y)\) be the physical square hit probability. At a registered pose x the single incident mark can be
\[
 \Pr(\text{hit,tag 1})=\mathbb E[hK_\kappa(x-Y)],\quad
 \Pr(\text{hit,tag 0})=\mathbb E[(1-h)K_\kappa(x-Y)],\quad
 \Pr(\text{miss})=1-\mathbb E[K_\kappa(x-Y)] .
\]
Tag on miss, if retained, can be pooled for this proof. This is one categorical trial, not an ordinary hit measurement plus an independently repeated tagged measurement. Combining the two hit marks exactly recovers the ordinary HIT/MISS at the **same** photon budget. Every incident is charged, each tagged hit is normalized by the true incident count, and capture-conditioned colors or renormalizing by tagged hits are not used. For several tag rows use one multinomial split with known \(h_i(\kappa)\ge0,\ \sum_i h_i\le1\), residual untagged probability, and a pooled MISS. Loss, different blurred branch operators, unknown gain/phase transfer or a tag depending on position would be different laws.

## Exact signed Airy DC information from a retained tag

Let \(q\) stand for either the untagged aggregate row 1 or a retained tag row \(h_i\). The exact raw translated-square mean for that row is real analytic by compact OTF support. Equality on an open 2D spatial patch determines the whole mean, then its Fourier transform, and near zero one divides only by the known nonzero square transfer. The resulting normalized pre-square row on \(k=t e\) is
\[
 F_{q,e}(t)=\mathbb E[q(\kappa) H_\kappa(|t|)e^{-it e^\top Y}].
\]
Use \(C=4/\pi\) and \(H_\kappa(|t|)=1-Cs|t|+\frac{2}{3\pi}s^3|t|^3+O(|t|^5)\), uniformly on the compact cutoff interval. For \(U=e^\top Y\),
\[
 \begin{aligned}
 \Im F_{q,e}(t)&=-t\,\mathbb E[qU]+C t|t|\,\mathbb E[qsU]+O(|t|^3),\\
 \Re F_{q,e}(t)&=\mathbb E q-C|t|\mathbb E[qs]
     -\tfrac12 t^2\mathbb E[qU^2]\\
 &\quad+|t|^3\left[\tfrac{2}{3\pi}\mathbb E[qs^3]+\tfrac C2\mathbb E[qsU^2]\right]+O(t^4).
 \end{aligned}
\]
These are one-sided cusp coefficients, not finite spatial moments of the blurred Airy image. The known incident ν supplies the scalar terms. Hence each row gives vector centroid moments \(\mathbb E[qY]\) and \(\mathbb E[qsY]\); the ordinary real second jet on axes and diagonal yields \(\mathbb E[YY^\top]\). The tagged and reciprocal-weighted quadratic rows are also available from the real second and third jets if wanted, but not required for the reconstruction. Exact interpretation is conditional on the admitted bounded support and known pupil model; there is no continuation of arbitrary noisy means.

## Reachable phase rows give exact covariance and shear

Let \(V=\mathrm{span}_{L^2(\nu)}\{1,s,h_i,sh_i : i\text{ retained}\}\). If both components of \(d(\kappa)\) belong to V, the measured centroid rows determine \(\mathbb E[Yd^\top]\). The incident ν independently fixes \(\bar d=\mathbb E d\) and \(\mathbb E[dd^\top]\). Then
\[
 m_X=\mathbb E Y-\bar d,\qquad
 T=\mathbb E[YY^\top]-\mathbb E[Yd^\top+dY^\top]+\mathbb E[dd^\top]-m_Xm_X^\top .
\]
This exactly determines \(S=T^{1/2}/(\det T)^{1/4}\). Common translation gauge cancels after centering. No individual wavelength morphology or per-band mass normalization is required.

* **No added tag.** \(V_0=\mathrm{span}\{1,s\}\), so reciprocal-affine d is already sufficient.
* **One tag.** If \(d=d_0+d_1s+v\psi(\kappa)\) with one fixed spatial direction v and a known real bounded scalar \(\psi\), set \(h=(\psi-\inf\psi)/(\sup\psi-\inf\psi)\) for a nonconstant residual, taking essential extrema with respect to ν. This is a valid probability and places each phase component in V. In particular any bounded continuous fixed-direction displacement works. More generally, one tag works by this criterion if \(d=a+bs+(c+es)h\) for fixed vectors and a bounded spectral probability h; the reciprocal-weighted tagged centroid matters and should not be dropped. For example noncollinear \(d=(\psi,s\psi)\) is reachable after rescaling a bounded ψ into a probability and absorbing affine terms.
* **At most two tag rows.** Use the two displacement coordinates, or any basis of their nonconstant residual classes modulo \(V_0\). Normalize each bounded residual range to [0,1/2] if two are needed. Then \(h_1+h_2\le1\), so a single ternary assignment with a residual branch supplies both spectral rows while preserving all ordinary hits and misses. If the phase-residual quotient dimension is one, one row as above suffices. This is a sufficiency count in the ideal categorical experiment, not a claim about how many physical filters or exposures realize it.

The independently accepted untagged Airy continuum alias in the connected known-ν, known-C² nonreciprocal-affine shift class supplies the **zero-tag impossibility** when its strict positive compact support and aggregate-isotropy baseline are admitted. It has identical untagged optical fields over the whole plane at different physical shears, even preserving the known spectrum and total center. Consequently one calibrated binary spectral split is minimal for the just-described fixed-direction/nonreciprocal-affine class (or another one-row-reachable nonaffine class containing the audited alias pair). This comparison cannot be imported into a narrower prior that excludes the alias, or a count of labels in a different recording law. Affine-reciprocal cases have minimum zero in this exact setting.

## What one or two rows are necessary for—and what is not proved

V is an exact reachability condition for **universal linear recovery of the mixed centroid-displacement moments from these centroid rows** in the arbitrary conditional-centroid model. If a displacement component is outside V, there is a real bounded \(r=d_i-\Pi_V d_i\) with \(\int r v\,d\nu=0\) for \(v\in V\) and \(b_r=\mathbb E[r d]\ne0\) (its i-th coordinate is \(\|r\|_{L^2}^2\)). This uses bounded d, bounded s, and bounded tag functions; V is finite-dimensional. In a class admitting a common interior shifted blob, let \(Y_\pm=\bar d+Z\pm\epsilon r(\kappa)e\), where Z is an independent centered compact smooth radial blob and e is parallel to \(b_r\). Then all extracted centroid rows coincide. All the quadratic and reciprocal-quadratic rows above coincide too: their conditional differences are scalar multiples of r and vanish after the corresponding weighted averages. Before the known phase shift the aggregate means are both zero; their covariance difference is the nonzero rank-one matrix \(-2\epsilon(e b_r^\top+b_r e^\top)\). Small \(\epsilon\), positive blob covariance and strict support slack permit positive compact alternatives and aggregate-isotropic shear pullback in this submodel. The two positive covariance matrices are not proportional, so the physical shears differ.

This is **jet-only necessity**, not equality of the full tagged fields. For a concrete reachability failure, view s on a nontrivial interval and take \(d=(s^2,s^4)\) (or small nonzero rescalings). A representation by one h would make \(s^2-a-bs=(c+es)h\) and \(s^4-f-gs=(u+vs)h\). Cross multiplication equates polynomials of degree ≤3 and degree 4 or 5, forcing e=c=0 and then an impossible first identity. Thus one tag cannot recover both components through the declared low-jet row span for this d, while two tags suffice. It remains possible in principle for one tag's **full** analytic fields to separate them; no general two-label minimality or tagged full-law alias is asserted. There is no noisy continuation, finite-grid, or finite-dose conclusion. No runs or data.
