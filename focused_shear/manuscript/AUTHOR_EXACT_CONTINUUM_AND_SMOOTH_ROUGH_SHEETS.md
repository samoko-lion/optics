**New recovery-stage document, independently statically audited; not an original historical byte stream.** Author-only exact theorem, companion and independent statement audit. Preserved aggregate pre-phase centroid and every conditional flux, not each color centroid for phase aliases; uniform fixed rate-tailored h not retuned.

# Main theorem: exact covariance under unresolved chromatic Airy diffraction

Author verification sheet, not submission prose, novelty claim, or statement of observed instrument performance.

## Fixed model

Let \(I=[\kappa_-,\kappa_+]\subset(0,\infty)\) be a nondegenerate known cutoff interval, and let \(\nu(d\kappa)=q(\kappa)\,d\kappa\) be the fixed known incident probability law. The density is integrable and continuous and strictly positive in the interior, so each compact active subinterval has a positive lower bound. Let \(\eta:I\to(0,1]\) be the supplied continuous scalar survival probability **before the square window**, and \(d:I\to\mathbb R^2\) the supplied continuous displacement in the registered coordinate. Neither changes across compared worlds. Let \(P_\kappa\) be the unit-mass intensity PSF of the ideal clear circular pupil. With Fourier convention \(\widehat f(k)=\int e^{-ik\cdot z}f(z)\,dz\), its real radial OTF is
\[
H_\kappa(r)=
\begin{cases}
\displaystyle \frac{2}{\pi}\big[\arccos(r/\kappa)-(r/\kappa)\sqrt{1-(r/\kappa)^2}\big],
&0\le r\le\kappa,\\
0,&r>\kappa .
\end{cases}
\]

At cutoff \(\kappa\) let the post-shear, pre-phase source position \(X\) have conditional probability law \(f_\kappa\). Use the broad class of arbitrary measurable conditional laws supported in one fixed disk \(B_R(0)\), \(R>0\). When imposing additional source or shear restrictions, the **necessity** below requires that this class still contain a compact centered smooth positive-interior baseline and its sufficiently small local spectral/spatial derivative perturbations, with support and positive-tensor slack. Conditional source profiles need not be spectrally tied, individually isotropic, or individually centered. The true cropped observation at each registered pose \(x\) is a single categorical draw:
\[
 J_f(x)=
 \int_I \eta(\kappa)
 \int_{B_R(0)}\int_Q P_\kappa(x+u-z-d(\kappa))\,du\,
 f_\kappa(dz)\,\nu(d\kappa),\qquad
 P(\mathrm{MISS}\mid x)=1-J_f(x).
\]
Here \(Q=-Q\) is the fixed centered square of positive area, and \(J_f\) is the probability of HIT per **true incident**; unknown wavelength and all non-HIT outcomes are pooled. The exact mean \(J_f\) is given on a nonempty open real two-dimensional pose patch. No color label, additional scene information, or precision claim for a finite pose set is part of this experiment.

For a fixed known continuous weight \(\tau:I\to[0,\infty)\) with \(\int_I\tau\,d\nu=1\), the target is the **pre-optical** centered covariance
\[
 m_\tau(f)=\int_I \tau(\kappa)\,E_{f_\kappa}X\,d\nu,\qquad
 \Sigma_\tau(f)=\int_I\tau(\kappa)\,E_{f_\kappa}(XX^\top)\,d\nu-m_\tau(f)m_\tau(f)^\top .
\]
The target weighting determines which population tensor is being estimated. Write \(a=\tau/\eta\) and \(\mathcal V=\operatorname{span}_{\mathbb R}\{1,\kappa^{-1}\}\) as functions on the admitted spectrum.

## Exact statement

On the broad source class above, \(\Sigma_\tau\) is identifiable from the exact open-patch record **if and only if**
\[
                  a\in\mathcal V,\qquad a\,d_1\in\mathcal V,\qquad a\,d_2\in\mathcal V .
\]
The conditions are modulo \(\nu\)-a.e. equality; the written continuity makes these equivalent to identities on the interior. Identifiable means any two admitted sources with equal \(J_f\) on the patch have equal \(\Sigma_\tau\).

If the selected intrinsic aggregate covariance is \(\sigma_\tau^{2}\mathrm{Id}_2\) with unknown positive scalar and the true shear is represented by a common symmetric positive-definite \(S\) of determinant one, then \(\Sigma_\tau=\sigma_\tau^{2}S^2\) and
\[
                  S=\frac{\Sigma_\tau^{1/2}}{(\det\Sigma_\tau)^{1/4}} .
\]
Under this target-specific isotropy and the positive/support reserve, failure of a guard admits physically nonnegative normalized alternatives of distinct actual \(S\), whose full Airy HIT/MISS laws agree for every registered pose. The same known spectra and efficiency apply in both worlds. When \(a\notin\mathcal V\) the counterexample can preserve **every conditional centroid**; when \(a\in\mathcal V\) but an \(ad_j\) fails, it preserves the selected **aggregate** centroid, not generally the individual conditional centroids. The inverse shear is applied to all conditionals within each respective world to realize the intrinsic aggregate prior. The statement does not impose an exact intrinsic size, wavelengthwise shape prior, or arbitrary auxiliary measurement.

## Minimal proof checks for applicability

1. **Match what is recorded.** One fixed physically registered square, exact open-patch mean, known scalar throughput and wavelength displacement, true incident probability and pooled MISS. Compact optical Fourier support gives analytic equality of the square means. Divide by its Fourier multiplier only near DC for this theorem; it is nonzero there. Do not substitute an estimator’s weighted quadrupole, a crop-normalized flux, finite detector labels or a noisy grid for the full posed law.
2. **Match the tensor target.** Put \(\widetilde\mu_\kappa=E[X+d(\kappa)\mid\kappa]\), \(\widetilde M_\kappa=E[(X+d(\kappa))(X+d(\kappa))^\top\mid\kappa]\), and \(\langle v\rangle_\eta=\int\eta v\,d\nu\). The one-sided Airy Fourier jets give \(\langle\widetilde\mu\rangle_\eta,\langle\kappa^{-1}\widetilde\mu\rangle_\eta,\langle\widetilde M\rangle_\eta,\langle\kappa^{-1}\widetilde M\rangle_\eta\); for the last row subtract the known pure optical cubic \(2\langle\kappa^{-3}\rangle_\eta/(3\pi)\). The target is formed by subtracting both phase cross terms:
   \[
   m_\tau=\langle a(\widetilde\mu-d)\rangle_\eta,\quad
   \Sigma_\tau=
   \big\langle a\widetilde M-\widetilde\mu(ad)^\top-(ad)\widetilde\mu^\top+a\,dd^\top\big\rangle_\eta
   -m_\tau m_\tau^\top .
   \]
   These are Fourier coefficients, not spatial moments of the unwindowed Airy intensity.
3. **Match the lower prior.** The cutoff Airy relation has a weak adjoint across the moving edge; its zero-frequency scalar kernel is exactly \(\mathcal V\). A failed \(a\) uses a trace-free second-derivative source perturbation; a failed \(ad\) after \(a\) passes uses a dipole with translation that the known phase re-aligns. Check density floor, actual positivity and compact support, unchanged mass and the exact categorical equality, then the shear pullback. If independently supplied source-side color centroids or a tighter prior exclude these witnesses, this theorem does not decide the new model.
4. **Name which weighting is claimed.** For incident \(\tau=1\), check \(\eta^{-1}\) and \(d/\eta\). For throughput-weighted **pre-window** \(\tau=\eta/\int\eta\,d\nu\), \(a\) is constant and only \(d\in\mathcal V^2\) remains. Neither case is the distribution conditional on observed HIT. If isotropy is known only for incident light, a throughput-weighted covariance alone does not identify incident shear.

The smooth/rough tag result uses a different, explicitly marked **unit-gain** experiment and fixed test phase \(d=(s^2,s^4)\), \(s=1/\kappa\). It should follow as a companion result, not as part of this iff. This exact theorem has no finite-dose guarantee, general phase/PSF transfer, measurement validation, or publication implication.
