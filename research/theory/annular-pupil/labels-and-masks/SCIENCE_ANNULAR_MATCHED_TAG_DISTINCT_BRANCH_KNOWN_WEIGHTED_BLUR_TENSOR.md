> Author-only exact theorem with independent static PASS. Different distinct-branch law; no inherited equal-kernel count or Blackwell conclusions.

# Exact tagged covariance with a distinct calibrated blurred output: only the weighted blur tensor is needed

**New author exact-law theorem, pending independent math/physical review.** This is a different physically admitted routing law from the equal-spatial-kernel tag in the main paper. It tolerates a genuinely different, potentially anisotropic and chromatic tagged-branch kernel under a precise centered independent blur moment calibration. It neither establishes a reverse transfer of existing count rates nor the same ordinary experiment after merging. No numerical/optical execution, device design or measured calibration.

## 1. Actual distinct-port law and calibration

Use the known centered normalized hard-annular diffraction intensity \(P_{\rho,s}\) at fixed known ratio \(0<\rho<1\) and reciprocal outer cutoff \(s\in[L,U]\), \(0<L<U<\infty\), with zero base chromatic displacement in the common registered coordinates. Its optical transfer is the true physical
\[
 \widehat P_{\rho,s}(k)=H_\rho(s|k|),\qquad
 H_\rho(y)=\frac{H_c(y)+\rho^2H_c(y/\rho)-2C_\rho(y)}{1-\rho^2},
\]
with the usual normalized clear OTF, saturated unequal-disk overlap through \((1-\rho)/2\), and compact outer support \(y\le1\). Its PSF is a nonnegative unit probability density. This is normalized admitted diffraction, not a statement about transmission across an upstream full outer disk.

The fixed incident photon distribution \(\nu\) is a probability measure on the bracket. The true pre-optical post-shear source at color s is the conditional probability measure \(\mu_s\), measurable in color, with a common compact spatial support. Choose the desired nonnegative normalized selected target \(\tau\), \(\int\tau\,d\nu=1\). The main cubic example has uniform s on [1,3], \(\tau=s^3/10\), unit admitted gain and \(h=s^3/54\).

For this theorem the physical routing is an independently qualified **pre-capture** color-only branch assignment, not a conditional label of a single unchanged spatial capture event. With actual known scalar gain \(\eta(s)\in[0,1]\) and routing probability \(h(s)\in[0,1]\), require the exact matching relation
\[
 \eta(s)h(s)=A\tau(s),\qquad A>0\text{ known}.
\]
For the unit-gain cubic benchmark \(A=5/27\). With the previously described ideal inverse-cubic gain and matching cubic routing the same relation can select \(\tau=1\); no new efficiency-specific count conclusion is intended. Any gain counted upstream of an attenuating pupil must incorporate its independently admitted transmission, rather than silently treating normalized PSFs as unit upstream passage.

The tagged branch is now allowed a distinct normalized kernel
\[
 P^T_s=P_{\rho,s}*K_s .
\]
Here \(K_s\) is a measurable family of nonnegative probability measures on the same registered spatial coordinate plane, representing an incoherent additive displacement statistically independent of the conditional source position given s. It may vary with wavelength, be anisotropic, have unbounded spatial support and have a nonanalytic characteristic function. Require conditional centering \(\int u\,dK_s(u)=0\) on the selected spectral support, and the finite calibrated **selected** second tensor
\[
 \mathcal B=\int \tau(s)\int uu^T\,dK_s(u)\,d\nu(s),\qquad
 \operatorname{tr}\mathcal B<\infty.
\]
The actual \(\mathcal B\) is supplied from an independent qualified calibration. The full family \(K_s\) need not be known to the inverse procedure, and may differ across compared admissible worlds, provided this same weighted tensor, the centering, and other stated convolution/normalization premises hold. Conditional independence and position-independent normalized blur matter; a source-dependent shift or uncalibrated chromatic center does not follow from this model.

The other branch O may have its own normalized spatial kernel and independently registered square capture law; assume the actual routing/normalization premise, but no matching of its kernel to T or to the nominal ordinary annulus. Let the real square pose p specify the actual known tagged square \(p+Q\); \(Q\) has nonempty interior and positive finite area. Let \(J_{T,s}(p)\) and \(J_{O,s}(p)\) denote the actual conditional capture probabilities in the two respective paths after gain and assignment. One true incidence gives one of the exclusive categories
\[
 p_T(p)=\int\eta hJ_{T,s}(p)d\nu,\qquad
 p_O(p)=\int\eta(1-h)J_{O,s}(p)d\nu,\qquad
 p_M(p)=1-p_T(p)-p_O(p).
\]
Each J lies in [0,1]; hence these are nonnegative and sum to one. True pooled MISS includes gain rejection and outside-window loss in either path. No branch realization is additionally observed for a MISS and no separately counted photon is supplied. This physically different model can arise only under its actual calibrated routing and branch kernel assumptions. When the branch kernels differ, merging T and O generally gives the color-dependent mixture capture law, **not** the formerly assumed ordinary annular capture. Exact recovery here uses the T field alone.

## 2. Exact open-patch information despite arbitrary blur tails

The observed tagged mean is
\[
 Y_T(p)=A\int \tau(s)\int_{p+Q}(P_{\rho,s}*K_s*\mu_s)(y)\,dy\,d\nu(s).
\]
All kernels/sources are nonnegative normalized probability measures or densities. Thus \(Y_T\ge0\), integrable on the pose plane with mass \(A|Q|\) by Fubini. Write Fourier convention \(e^{-ik\cdot x}\) and use the known square multiplier \(W_Q(k)\) (the usual known sign convention for convolution with the reflected square, immaterial near zero). Fourier transformation of probability convolutions gives
\[
 \widehat Y_T(k)=W_Q(k)\,F_T(k),\qquad
 F_T(k)=A\int \tau(s)H_\rho(s|k|)\widehat K_s(k)\widehat\mu_s(k)d\nu(s).
\]
Even if \(K_s\) lacks compact spatial support or analytic Fourier behavior, \(|\widehat K_s(k)|\le1\) for real k, and the known diffraction factor is zero for \(s|k|>1\). The product is therefore supported in the fixed compact disk \(|k|\le1/L\), bounded by A in magnitude, and integrable; the square multiplier is bounded by its known area. The actual spatial pose mean obtained by inverse Fourier integration is consequently globally real analytic (indeed extends to entire complex pose variables, with bounds from the fixed compact frequencies). No analyticity of the blur's own Fourier transform is needed. The real-analytic response also agrees with the actual square probability by Fourier inversion and continuity of that spatial response.

Thus two admitted actual tagged fields equal on a nonempty open real two-dimensional pose patch are equal everywhere. Their Fourier transforms agree; since \(W_Q(0)=|Q|>0\), the known square factor can be divided on a nonempty real DC neighborhood. This determines the exact real-near-DC normalized optical field \(F_T/A\) from the actual open-patch law. It does not imply stable continuation of arbitrary noisy fields or inversion at square zeros.

## 3. Real near-DC moment extraction without Airy image moments

Fix a unit real direction \(v\) and signed real scalar t. Let \(X_s,U_s\) be independent conditionally on s with laws \(\mu_s,K_s\), and write
\(\Xi_s(t)=\mathbb E[e^{-it\,v\cdot(X_s+U_s)}\mid s]=\widehat\mu_s(tv)\widehat K_s(tv)\).
The conditional centering of \(U_s\) gives
\[
 m_s(v)=\mathbb E[v\cdot X_s\mid s],\quad
 R_s(v)=\mathbb E[(v\cdot X_s)^2\mid s],\quad
 B_s(v)=\mathbb E[(v\cdot U_s)^2\mid s],
\]
and the conditional mean and raw second moment of the sum are \(m_s(v)\) and \(R_s(v)+B_s(v)\). This holds even with color-dependent source centroids because the blur is independently centered at each admitted color.

On the positive bracket, choose a small fixed real neighborhood of t=0 where both clear branches in \(H_\rho(s|t|)\) are active and the mixed overlap saturated (e.g. \(U|t|<\min\{\rho,(1-\rho)/2,1\}\)). The exact clear expansion \(H_c(y)=1-(4/\pi)y+O(y^3)\) gives, uniformly in s,
\[
 H_\rho(s|t|)=1-a_s|t|+O(|t|^3),\qquad
 a_s=\frac4\pi\frac{(1+\rho)s}{1-\rho^2}=\frac{4s}{\pi(1-\rho)}.
\]
In particular there is **no optical quadratic term** for the normalized hard annulus in this real near-DC interval; its known linear cusp is not the second moment of an optical displacement.

For the conditional sum, use the real Taylor identity
\[
 \Xi_s(t)=1-it\,m_s(v)-\tfrac12 t^2[R_s(v)+B_s(v)]+r_s(t).
\]
The weighted remainder obeys \(\int\tau|r_s(t)|d\nu=o(t^2)\). To see this without a uniform third moment or an analytic blur, integrate the usual second-order complex exponential remainder against the joint selected probability distribution of \(s,X_s,U_s\). For real z, \(|e^{-iz}-1+iz+z^2/2|\le C|z|^2\), and its ratio to \(z^2\) tends to zero at zero. The joint selected second moment of \(v\cdot(X_s+U_s)\) is finite by the fixed compact source support and \(\operatorname{tr}\mathcal B<\infty\). Dominated convergence proves the stated weighted \(o(t^2)\). No uniform per-color third derivative or tail rate of \(K_s\) is invoked.

Write \(E_\tau\) for expectation under \(\tau(s)d\nu(s)\), \(\bar a=E_\tau a_s\) (known), \(m_\tau(v)=E_\tau m_s(v)\), \(R_\tau(v)=E_\tau R_s(v)\), and \(\mathcal B_v=v^T\mathcal Bv\). The product with the known cusp, integrated over color, now yields along the signed real line
\[
 \frac{F_T(tv)}A
 =1-\bar a|t|-it\,m_\tau(v)
 -\frac12t^2[R_\tau(v)+\mathcal B_v]
 +i t|t|\,E_\tau[a_s m_s(v)]+o(t^2).
\]
Indeed \(a_s\) is bounded, the selected second moments are integrable, and the displayed \(O(|t|^3)\) optical remainder multiplies a characteristic of modulus at most one. The only optical first-cusp/source-centroid cross term is purely imaginary at order \(t|t|\). This is a real-frequency asymptotic statement, not continuation of an arbitrarily nonanalytic blur through a signed analytic branch.

Therefore the exact known normalized tagged field supplies
\[
 m_\tau(v)=-\lim_{t\downarrow0}\frac{\Im[F_T(tv)/A]}t,\qquad
 R_\tau(v)+\mathcal B_v
 =-2\lim_{t\downarrow0}\frac{\Re[F_T(tv)/A]-1+\bar a t}{t^2}.
\]
The independently known \(\mathcal B\) removes the extra blur term. Along the two spatial axes and their unit diagonal these determine the source's full selected vector and raw symmetric second tensor. A **single** aggregate subtraction \(m_\tau m_\tau^T\) yields its exact unblurred selected covariance. Under the separately stipulated selected intrinsic aggregate isotropy, determinant-one stretch and positive tensor reserve this covariance also gives the physical reduced shear in the same convention as the main theorem. The proof never assumes a finite spatial second moment of the diffraction PSF itself; the finite-second-moment requirement is solely on the additional incoherent displacement, whose correction is separated from the known Airy/annular cusp.

## 4. Admission boundaries and what remains open

This proves exact covariance identification despite a potentially **different** tagged spatial kernel from the O path or nominal unblurred annulus, provided it is a known base annular transfer followed by such an admitted centered independent blur with common known **selected** moment \(\mathcal B\). Full chromatic PSF calibration is not asserted unnecessary for other targets or observation laws. The weighted blur tensor must correspond to the actual selected spectral weighting and same tagged optical state. For instance, an independently charged registered point reference with *that same effective tagged spectrum*, a known point source, the same convolutional blur state and exact open-patch mean could supply this moment by the same real near-DC formula with zero source second moment. A mismatched-spectrum broadband point or an unqualified nominal state does not supply it.

If the blur has nonzero color-dependent centers, the sum's first and second moments include additional actual chromatic translation and source-centroid cross terms. Merely knowing its per-color central covariance or its aggregate mean does not justify the preceding subtraction. A known common achromatic translation can be removed separately, but arbitrary variable or source-correlated displacements are not included. If the selected blur tensor is unknown, this extraction alone gives \(R_\tau+\mathcal B\), not the source tensor; no assertion about whether some differently calibrated extra category could recover the missing information is made.

This is not the equal-spatial-kernel retained-label theorem. The two paths can have different spatial capture probability operators; the merged law need not be the ordinary original annulus, so its exact Blackwell comparison, same-true-budget contrast, and old untagged aliases cannot be imported. The existing guarded analytic-Fourier count upper also need not survive an arbitrary finite-second-moment blur with nonanalytic Fourier behavior, and old lower category floors/rates must be independently qualified in the changed operator. **No finite-n or asymptotic rate, practical exposure or physical device realization is asserted.** This direct moment-calibrated branch result is a separate exact physical extension, not a reason to enlarge the main unit-gain equal-kernel manuscript's established comparisons.
