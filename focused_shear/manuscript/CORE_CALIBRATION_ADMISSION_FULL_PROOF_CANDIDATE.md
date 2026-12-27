**New recovery-stage standalone author proof, independently statically audited; not an original historical byte stream.** Different unqualified physical operators; no failure of fixed calibrated operator or actual-device inference.

# Calibration admission for a known clear-Airy operator: a reflected-cutoff broadband point veto

This exact analytical supplement gives a sufficient optical admission condition and an explicit failure if it is dropped. The physical spectral label, incident distributions, efficiency, phase convention, and square are the same in the counterpair; **only the unqualified wavelength-to-cutoff law and the admissible source change**. This is not a counterexample in the single fixed known operator class, not a general failure of point calibration, and not a device or empirical result.

## 1. What a known clear pupil supplies, and what it does not

Use angular Fourier frequency \(k\) conjugate to an image-plane length coordinate \(x\), with convention \(e^{-ik\cdot x}\). In a calibrated, scalar, shift-invariant incoherent Fraunhofer model, a uniformly illuminated unblocked circular pupil of known physical radius \(R\) and known focal distance/plate scale \(f\) gives a field proportional to
\[
 A_\lambda(x)=\int_{|z|\le R}e^{-i(2\pi/(\lambda f))x\cdot z}\,dz.
\]
After normalizing the intensity to integrate to one, its Fourier transform is the pupil autocorrelation divided by its zero-shift value: the normalized overlap of disks separated by \((\lambda f/(2\pi))|k|\). Thus
\[
 \widehat P_\lambda(k)=H(|k|/\kappa(\lambda)),\qquad
 \kappa(\lambda)=4\pi R/(\lambda f),\qquad
 H(r)=
 \begin{cases}
 (2/\pi)[\arccos r-r\sqrt{1-r^2}],&0\le r\le1,\\
 0,&r>1 .
 \end{cases}
\]
If the detector coordinate is angle instead of image-plane length, the calibrated coordinate conversion absorbs \(f\). The pupil formula assumes no additional unknown blur, angular-coordinate distortion, unequal subpixel transfer, pupil aberration, effective chromatic obscuration/apodization, or different wavelength-dependent optical states between point and science. A proved identical *effective* normalized transfer is sufficient; an actual physical pupil factorization is not necessary.

The full model also needs independent qualification of the true incident spectral law \(\nu\), the absolute scalar efficiency \(\eta\), the signed chromatic displacement \(d\) in the same coordinates (up to one known or explicitly common achromatic center gauge), and the actual translated square \(Q\). Before observing categories, a monochromatic registered point at known \(x_p\) has raw square-field transform
\[
 G_{p,\lambda}(k)=\widehat{\mathbf 1_Q}(k)
 \,\eta(\lambda)\,e^{-ik\cdot(x_p+d(\lambda))}
 H(|k|/\kappa(\lambda)).
\]
The pre-throughput point and science incident laws need not coincide, but the conditional registered optics and aperture must. Exact spectrally resolved true-incidence point fields for the active labels can in principle qualify this effective identity: the known square multiplier has a nonzero value at DC, the mass there gives \(\eta\), and the one-sided imaginary linear coefficient of the normalized transform gives the signed displacement relative to \(x_p\). This is a Fourier coefficient, not an assumption that the Airy PSF has an ordinary absolute spatial first moment. Under the known compact bandwidth and exact open 2D field hypothesis, spatial analyticity extends an exact field identity; only the known protected square factor is divided where nonzero. A finite noisy/cropped/rescaled point image, a fitted width or an unknown point spectrum does not yield that exact argument. The source's actual incident weights and target selection remain separate from point optics.

## 2. The reflected-cutoff ambiguity with a genuinely matched broadband point

Let the same physical spectral label be \(\xi\in[1,2]\), with known wavelength \(\lambda=\lambda_*/\xi\), and choose image units so the radius-\(R\) pupil above has cutoff \(\xi\). In optical world A use that fixed clear disk. In optical world B, allowed only when this law has not been qualified, let the effective clear radius at \(\xi\) be \(R(3-\xi)/\xi\), so its normalized circular Airy cutoff is \(\sigma(\xi)=3-\xi\). The ratio lies in \([1/2,2]\); both worlds have genuine nonnegative uniform pupil amplitudes at each wavelength and are normalized as probability densities after passage. This is an ideal conditional optical state, not a proposed hardware wavelength selector, and is not the same known achromatic pupil.

Let both point and science incident spectra be the same known true probability density
\[
 q(\xi)=C(1+1/\xi),\qquad C=(1+\log 2)^{-1},
\]
with zero registered chromatic displacement and the same known absolute efficiency \(\eta(\xi)=\gamma\,\xi/(1+\xi)\) for \(0<\gamma\) sufficiently small. If incidence is counted on a common larger illuminated reference pupil of radius \(R_{\rm ref}\ge2R\), the two clear apertures pass a fraction \((R_{\rm world}/R_{\rm ref})^2\) bounded below by \((R/(2R_{\rm ref}))^2>0\). Choose \(\gamma\) no larger than this floor. An ideal wavelength-only scalar transmission \(\eta(\xi)/[(R_{\rm world}/R_{\rm ref})^2]\in(0,1]\) after geometric passage then gives the same prewindow efficiency in both worlds, without changing the normalized PSF. This verifies passive probability normalization; nothing here specifies realization, throughput of an instrument, or actual read resources.

Crucially \(q(\xi)\eta(\xi)=C\gamma\) is constant over \([1,2]\). Since \(\sigma\) preserves Lebesgue measure, an independently matched point at the same registered input position has exactly the same spatial **pre-aperture intensity** in the two worlds:
\[
 C\gamma\int_1^2P_\xi(x-x_p)d\xi
 =C\gamma\int_1^2P_{\sigma(\xi)}(x-x_p)d\xi,
\]
where \(P_\kappa\) denotes the normalized intensity PSF with cutoff \(\kappa\), not an optical field amplitude.

The science pair can be built with positive actual sources. Choose a centered radial compact unit density \(\rho\) with a strictly positive density floor on a smaller disk, and a smooth centered radial unit-mass bump \(\chi\) supported strictly in that disk. Define \(T=\partial_1^2-\partial_2^2\), \(g(\xi)=\xi-3/2\), and
\[
 f_{\mathrm A,\xi}=\rho+\epsilon g(\xi)T\chi,\qquad
 f_{\mathrm B,\xi}=f_{\mathrm A,\sigma(\xi)}
                 =\rho-\epsilon g(\xi)T\chi .
\]
With fixed sufficiently small \(0<\epsilon\), these are uniform compact nonnegative conditional densities. All have unit mass and zero centroid by compact derivative integration by parts; for example choose \(\epsilon\|g\|_\infty\|T\chi\|_\infty\) smaller than the positive density floor. The same change of color variable proves exact equality at all coordinates of blurred science intensities, since
\[
 I_{\mathrm B}=C\gamma\int_1^2P_{\sigma(\xi)}*f_{\mathrm A,\sigma(\xi)}\,d\xi
              =C\gamma\int_1^2P_\xi*f_{\mathrm A,\xi}\,d\xi=I_{\mathrm A}.
\]
These are equal before any square integration. Consequently every actual raw point and science square HIT probability is equal at every pose; true MISS is the complement of each such probability per counted reference-plane incident. The joint point/science experiment agrees if the reference is independently drawn in both worlds (or the same relevant reference/science conditional kernel is stipulated). This is not equality only after unit-sum crop normalization or equality of unrelated point marginals under an unspecified coupling.

For the **true incident** science target, \(\tau=1\) weights by \(q\,d\xi\), not by the uniform admitted measure. Compact derivative integration gives the signed second tensor of \(T\chi\) as \(2\,\mathrm{diag}(1,-1)\) with zero mean. If \(\Sigma_\rho=\sigma_\rho^2 I\), the true centered target covariances are
\[
 \Sigma_{\mathrm A,\mathrm B}
 =\Sigma_\rho\ \pm\ 2\epsilon J_g\,\mathrm{diag}(1,-1),\qquad
 J_g=\int_1^2 g(\xi)q(\xi)d\xi=C\,[1-\tfrac32\log 2]\ne0 .
\]
Indeed \(\int g\,d\xi=0\), and strict convexity of \(1/\xi\) on the uniform interval gives \(\log 2>1/(3/2)\). The covariances are positive for small \(\epsilon\), distinct and of the same positive trace, hence not proportional. Their determinant-one SPD roots \(S_w=\Sigma_w^{1/2}/(\det\Sigma_w)^{1/4}\) differ. Define each intrinsic conditional law by the inverse linear pullback \(S_w^{-1}\) from its actual post-shear pre-phase law. This preserves mass, positivity and a common compact support bound when the disk radii have fixed slack and \(\epsilon\) is small; the selected intrinsic aggregate covariance is \((\det\Sigma_w)^{1/2}I\). Thus both worlds are actual normalized optical source hypotheses with the required target isotropy, not two unphysical signed sources. No per-color isotropy is used.

In world A, \(a=\eta^{-1}=(1+1/\xi)/\gamma\) is affine in the actual reciprocal cutoff \(1/\xi\). In world B its actual reciprocal cutoff is \(s'=1/(3-\xi)\), and \(a=(1+s'/(3s'-1))/\gamma\) is not affine in \(s'\) on \([1/2,1]\); \(d=0\) in both. The pair therefore vetoes transferring an exact **known-map** target criterion using only this broadband point, without contradicting that fixed-operator theorem. It does not identify a failing real telescope.

## 3. Why the veto is not universal

A spectrally resolved point at known true \(\xi\) distinguishes the two transfer families except at the single fixed reflection label. An additional fully qualified broadband point whose known admitted spectrum is not reflection-invariant can also distinguish this pair: once divided by the known square near DC, the radial Airy positive germ determines all odd moments of reciprocal cutoff with respect to its admitted measure. The coefficients of \(r^{2n+1}\) in \(H(rs)\) are nonzero for every \(n\ge0\) by the binomial series for \(\sqrt{1-r^2s^2}\). On a positive compact reciprocal interval, \(s\,p(s^2)\) is uniformly dense in real continuous weights by approximating \(f(\sqrt y)/\sqrt y\) with polynomials in \(y\). Thus equal radial germs require equal admitted cutoff measures, not merely equal scalar total efficiency.

The same observation gives a sufficient structured broadband calibration example: if the wavelength-to-cutoff map is already exactly fixed and one-to-one, the achromatic phase and aperture are known, and a true-incident point spectrum has known coverage, its exact normalized-family raw field determines the admitted measure \(\eta\,d\nu_p\). It therefore determines \(\eta\) on that coverage in the corresponding a.e. sense (or pointwise under supplied continuity and interval support). This does not resolve arbitrary unknown joint pupil/phase/spectral responses, unstable continuation from finite data, or the extended science profiles. The admission decision is model-only until the effective registered transfer, physical normalization and separate scientific target weights are actually qualified.
