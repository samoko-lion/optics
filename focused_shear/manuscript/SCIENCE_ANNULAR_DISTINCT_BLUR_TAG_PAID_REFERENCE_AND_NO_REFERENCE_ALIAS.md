> Archived author-only theorem with independent static PASS; no experimental validation or hardware claim.

# Matched paid point calibration for a distinct blurred tag branch: exact covariance and reference-moment boundary

**New exact-law author result, pending independent review.** This extends only the separate moment-calibrated distinct-branch model of SCIENCE_ANNULAR_MATCHED_TAG_DISTINCT_BRANCH_KNOWN_WEIGHTED_BLUR_TENSOR.md. The main equal-kernel tag comparison and its finite-count results are not changed. No optical run, finite-reference accuracy estimate, hardware or practical dose claim.

## 1. The exact reference quantity

Keep the known normalized hard-annular base \(P_{\rho,s}\), calibrated reciprocal-cutoff bracket \(s\in[L,U]\subset(0,\infty)\), known true incident probability spectrum \(\nu\), compact conditional source law \(\mu_s\), and known actual scalar gain and pre-capture tag assignment with matching relation \(\eta(s)h(s)=A\tau(s)\), \(A>0\) known, \(\int \tau d\nu=1\). In the distinct tagged branch the actual spatial kernel is \(P_{\rho,s}*K_s\). The extra blur \(K_s\) is a possibly unknown measurable normalized incoherent displacement law, centered conditional on s and independent of source position at that color. It has finite selected integrated second moment. It need not be analytic, compactly supported or isotropic. The other optical branch can have a separate registered spatial kernel, and the actual mark law is the three exclusive T/O/M outcomes with true pooled MISS including loss or noncapture in either path, as in the antecedent. No common untagged capture is presumed.

Define the normalized desired spectral probability measure \(\upsilon(ds)=\tau(s)d\nu(s)\), and the unknown selected weighted blur tensor
\[
 \mathcal B_\upsilon =\int B_s\,d\upsilon(s),\qquad B_s=\int uu^T\,dK_s(u),\qquad
 \operatorname{tr}\mathcal B_\upsilon<\infty .
\]
Conditional centering means \(B_s\) is also the per-color blur covariance. The previous exact tagged open-pose proof identifies the selected mean and the source raw second tensor plus \(\mathcal B_\upsilon\), by the real near-DC known linear annular cusp and complex one-sided Taylor coefficients, then gives the selected source covariance after subtracting \(\mathcal B_\upsilon\) and centering. Equivalently, the identified effective source-plus-blur centered tensor is
\[
 \Sigma_{\rm eff}=\Sigma_{\rm src,\upsilon}+\mathcal B_\upsilon .
\]
This exact extraction uses no Airy image second moment. Thus precisely the selected weighted blur tensor, not the full functions \(K_s\) or their per-color moments, is the sufficient independently supplied calibration. Its three real symmetric-matrix entries are equivalent to the three directional values on axes and a diagonal; arbitrary unknown centered anisotropic blur needs all those tensor directions for the full selected covariance in this broad nuisance class. Particular narrower known isotropic/size/shape priors may need fewer.

## 2. A separately paid matched point law supplies that tensor exactly

Consider an actual point source with an achromatic spatial center \(x_0\) in the same registered branch coordinates, not an unknown color-dependent reference morphology. Its independently defined true incident spectral distribution, gain and pre-capture routing can differ in overall weights from those of the science. Let its known actual effective tagged spectral measure be \(A_{\rm ref}\sigma(ds)\), with \(A_{\rm ref}>0\) known, \(\sigma\) a probability measure on the bracket. Match the actual branch state and base diffraction operator and require the physical conditional blur \(K_s\) to be the same in science and reference at the corresponding colors; a similar broadband point fit is not evidence of this premise. The calibrated square registration and aperture effects for the reference are known. Its actual raw T mean is supplied on a nonempty open real pose patch, as a separate exact reference law, not a free reference moment read off the science capture.

The normalized pre-square optical Fourier mean is
\[
 \frac{F_{\rm ref}(k)}{A_{\rm ref}}
    =e^{-ik\cdot x_0}\int H_\rho(s|k|)\widehat K_s(k)d\sigma(s).
\]
Compact optical support is unchanged by arbitrary normalized blur, since the real frequency characteristic is bounded and multiplied by \(H_\rho\). The actual reference square mean is therefore real analytic in its registered pose, exactly as for the science. Exact equality on the open patch extends to the plane; divide the known square factor only on its nonempty real nonzero DC neighborhood. With \(\int\operatorname{tr}B_s\,d\sigma<\infty\), soft real Taylor coefficients suffice: the known linear cusp is \(-E_\sigma[4s/(\pi(1-\rho))]|t|\); the imaginary linear coefficient supplies the point center in each direction; the real quadratic coefficient after subtracting the cusp supplies the point raw second tensor plus \(\mathcal B_\sigma=\int B_s d\sigma\). Subtract the point center outer product (or first dephase by a known \(x_0\)) to obtain \(\mathcal B_\sigma\). Thus an unknown but common achromatic point location is immaterial to this central tensor if the reference satisfies the actual registration and fixed-center model. Unknown chromatically moving reference centers or source/point-dependent blur are not covered.

For the **matched effective spectral weighting** \(\sigma=\upsilon\), this recovered tensor is exactly \(\mathcal B_\upsilon\); equality of overall prewindow masses \(A_{\rm ref}=A\) is not needed. Hence equality of both actual exact science and this qualified matched point law implies equality of \(\Sigma_{\rm src,\upsilon}\), and physical shear under the stipulated positive selected intrinsic aggregate isotropy and determinant-one stretch. The reference supplies a blur moment independently, not individual source color centroids or full conditional PSFs. The exact point law need not be regarded as a claim that a finite number of paid point photons determines a tensor exactly. Any finite reference and science accuracy must separately account for every true incident opportunity and its actual observation/error law; no such rate or practical budget is proved here.

## 3. Precise reference-moment-summary criterion (not necessity for all full reference laws)

One may instead supply only exact reference *second-tensor summaries* at known effective probability measures \(\sigma_1,\ldots,\sigma_J\) (each acquired/calibrated in the same actual conditional blur state and with known finite weighted second moment). This observation is just the list of tensors \(\mathcal B_{\sigma_j}=\int B_s\,d\sigma_j\), not the complete reference images/category fields. Exact knowledge of these tensors recovers the needed \(\mathcal B_\upsilon\) whenever
\[
 \upsilon=\sum_{j=1}^J c_j\sigma_j \quad\hbox{as known finite signed measures on the color bracket}.
\]
Indeed the weighted moment is linear in the spectral measure; the coefficients c_j may have signs, but these are arithmetic coefficients of already acquired exact summaries, not proposed negative probabilities. For spectra given by normalized densities relative to one common true measure, this is the corresponding linear span of the actual normalized effective spectral weight functions. Matched reference is the single-row special case. Known point masses or singular component spectra, if admitted, can be expressed directly as measures in this criterion. The target's sufficient moment requirement is the single resulting tensor, not a full wavelength-resolved response.

Within the broad nuisance class of arbitrary measurable centered normalized compact blur families with strict positive tensor reserve, the span condition is also worst-case necessary for **this exact reference-moment-summary experiment together with the science law allowed in §4 below**. If it fails, let the finite positive dominating measure be \(\Lambda=\upsilon+\sum_j\sigma_j\). Their Radon–Nikodym densities are in \(L^1(\Lambda)\); the target density lies outside the finite-dimensional closed span of the reference densities. Real \(L^1/L^\infty\) duality and finite-dimensional separation give a bounded real measurable \(b(s)\), \(|b|\le1\), such that
\[
 \int b\,d\sigma_j=0\quad(1\le j\le J),\qquad
 b_\upsilon=\int b\,d\upsilon>0
\]
after choosing sign. This does not assume unknown incident weights; all reference and target measures are known, while b is a possible actual conditional blur variation.

For an actual physical realization of the moment residual, choose a small fixed radius \(\ell>0\) and constants \(0<\epsilon<d_0\), \(2d_0<\ell^2\). At each s form centered compact probability measures \(D_s^\pm\) with mass \((d_0\pm\epsilon b(s))/(2\ell^2)\) at each of \(+\ell e_1,-\ell e_1\), mass \((d_0\mp\epsilon b(s))/(2\ell^2)\) at each of \(+\ell e_2,-\ell e_2\), and remaining mass \(1-2d_0/\ell^2\) at zero. All masses are nonnegative, independent random displacements are physical probability kernels in the admitted incoherent model, and
\[
 \operatorname{Cov}(D_s^\pm)=d_0 I\pm\epsilon b(s)\operatorname{diag}(1,-1).
\]
A common arbitrarily small centered compact smooth displacement may also be convolved into them if smooth blur densities are desired; its covariance adds an identical fixed tensor and does not affect the contrast. The pure finite support probabilities suffice here. Swapping \(D_s^\pm\) between source and blur as in the next section yields identical actual science category laws but different selected source tensors, while every provided reference tensor summary remains \(d_0 I\) in both worlds because its b pairing is zero. The matched reference tensor criterion is therefore a substantive sufficient/necessary linear target criterion in this broad *summary* model, not just terminology.

The span necessity is deliberately not asserted for the **complete** mismatched-spectrum reference fields: they may encode further color-dependent structure beyond their second tensors. Additional independently calibrated other-branch source data can also resolve the target differently. Those would be richer observation laws and need their own identifiability argument.

## 4. Actual indistinguishable science worlds with no blur calibration

To verify the underlying ambiguity even for the complete T/O/M science law in the broad allowed distinct-branch model, choose a fixed smooth compact normalized centered radial baseline \(f_0\) with positive covariance \(\mu I\) and strict support/size/positive interior reserve. Use \(D_s^\pm\) from §3, or for no reference at all take \(b(s)=1\). Fix \(\ell\) small enough that the compact translated mixtures and their determinant-one intrinsic pullbacks remain inside one declared source support/tensor prior. Such a prior permits arbitrary bounded measurable color variation and these probability mixtures; do not infer eligibility in a narrower prior forbidding them.

Define the actual incident source conditionals and unknown centered tagged blur in the two worlds by
\[
 \mu_s^+ = f_0*D_s^+,\quad K_s^+=D_s^-;\qquad
 \mu_s^- = f_0*D_s^-,\quad K_s^-=D_s^+ .
\]
Both source conditionals are smooth positive-probability compact mixtures, of unit mass, centered, and nonnegative. In particular the positive mass at zero retains a strict positive common baseline interior floor. Their spectra, true gain, assignment probability, registered pupils/apertures and target weighting are identical in the two worlds. Only the admitted source and unknown branch blur nuisance differ. The tagged images are exactly identical at every color, because convolution is associative and commutative:
\[
 P_{\rho,s}*K_s^+*\mu_s^+
 =P_{\rho,s}*f_0*D_s^+*D_s^-
 =P_{\rho,s}*K_s^-*\mu_s^- .
\]
For the other branch choose any one *fixed* distinct normalized known base/relay kernel \(\widetilde P_s\) and the same swapped normalized unknown extra blur in that path in the two worlds, namely \(P^O_{+,s}=\widetilde P_s*D_s^-\) and \(P^O_{-,s}=\widetilde P_s*D_s^+\). For example \(\widetilde P_s\) can be the base annular kernel convolved with one fixed nontrivial known normalized blur, so O is genuinely a distinct branch. The other images also agree at every color by the same convolution identity. Consequently all actual T, O and complementary M probabilities agree at all real poses under the shared true incidence/routing law, not just their Fourier moments. This is a permitted nuisance family when no independent condition on O excludes the common swapped blur; an independently known fixed O kernel could break this particular pair.

The actual source selected tensor in world \(\pm\) is
\[
 \Sigma_{{\rm src},\upsilon}^{\pm}=(\mu+d_0) I
          \ \pm\ \epsilon b_\upsilon\,\operatorname{diag}(1,-1),
\]
because all conditional centroids are zero. The matrices are positive, same trace, and distinct. With sufficiently small \(\ell,\epsilon\) and the stipulated slack, each world's determinant-one inverse stretch has compact support and positive selected aggregate-isotropic intrinsic covariance (per-color isotropy is not required), giving different dimensionless physical selected shears. The actual tagged blur tensor in world \(\pm\) is \(d_0 I\mp\epsilon b_\upsilon\operatorname{diag}(1,-1)\); it exactly compensates the source difference. In particular even equal known aggregate blur trace would not distinguish this trace-free ambiguity. Conversely, knowing only its trace-free part would generally not fix the full covariance when its isotropic part is free; no such partial tensor is supplied in this broad model.

In the reference-summary counterpair of §3, a registered point measured only through the reference central tensor summaries would report identical \(\mathcal B_{\sigma_j}=d_0 I\) for all the chosen reference spectra, while the incident selected source covariances differ. In the no-reference case, the actual full science law already agrees with no need for such additional equalities. A genuinely matched full-law reference would distinguish the blur tensors by §2 and so defeats this counterexample with the required calibration. The point/blur states are not interchangeable across science and reference within each world.

## Scope

This identifies exactly the tensor calibration needed for the direct real near-DC correction and gives an actual no-reference nonidentifiability witness in the broad unknown-blur science law. The criterion for additional reference spectra is an exact moment-summary result only; no full-law necessity or noisy-reference rate is claimed. The calibrated conditional blur centering, independence and point/scene state-match are essential. An unknown chromatic displacement mean would add source-centroid cross terms that a matched blur central covariance alone would not correct. The reference's actual photon counts, incidence normalizer, accepted spectrum, pupil and registration must be known in its own law; they are not additional free virtual measurements. No equality of upstream gains or optical kernels between paths, ordinary effective annulus after merging, Blackwell/equal-budget transfer, hardware implementation, or practical finite-dose conclusion follows.
