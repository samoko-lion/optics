**New recovery-stage document; not an original historical byte stream.** Author-only prose theorem and proof roadmap based on independent underlying proofs; draft not human validated.

> Author-only theorem donor for the minimal continuum paper. The established proof is condensed here; independently reconstruct and verify it before any external use. No new result or calibration claim.

## 2. Measurement model

Let \(\nu(d\kappa)=q(\kappa)\,d\kappa\) be a known probability distribution with continuous, strictly positive density on a compact interval \(I\subset(0,\infty)\) of optical cutoffs. Each true incident photon independently draws an unrecorded cutoff \(\kappa\). Its pre-optical position has unit-mass density \(f_\kappa\) supported within one common compact set. No factorization across cutoff and position is assumed. Conditional on cutoff, a known scalar survival probability \(0<\eta(\kappa)\le1\) precedes a normalized clear circular Airy intensity PSF and a known registered displacement \(d(\kappa)\in\mathbb R^2\). Assume \(\eta,d\) are continuous. Frequencies are angular spatial frequencies in one fixed unit; \(\kappa\) is the corresponding radial cutoff, not a frequency in cycles.

Use \(\widehat f(\xi)=\int e^{-i\xi\cdot x}f(x)\,dx\). With \(r=|\xi|\) and \(u=r/\kappa\), the normalized optical transfer is
\[
H_\kappa(r)=\frac{2}{\pi}\bigl(\arccos u-u\sqrt{1-u^2}\bigr)
\quad(0\le u<1),\qquad H_\kappa(r)=0\quad(u\ge1).
\]
The pre-window intensity has Fourier transform
\[
F(\xi)=\int_I \eta(\kappa)H_\kappa(|\xi|)\,
          e^{-i\xi\cdot d(\kappa)}\widehat f_\kappa(\xi)\,\nu(d\kappa).
\]
For a fixed centered native square \(Q\), the mark at center \(z\) is HIT with probability \(Y(z)=\int_{z+Q}F^\vee(x)\,dx\), and MISS with probability \(1-Y(z)\); loss by throughput and loss outside the square are not separately labeled. The exact datum is \(Y\) on a nonempty real open two-dimensional patch. There is no renormalization by observed hits: \(F(0)=\int\eta\,d\nu\), and \(Y\) uses the square indicator transform with value \(|Q|\) at zero.

For a continuous target weight \(\tau\ge0\), \(\int_I\tau\,d\nu=1\), write \(m_\tau\) and \(R_\tau\) for the aggregate pre-displacement, pre-blur centroid and raw second tensor under \(\tau\,d\nu\). The target is \(\Sigma_\tau=R_\tau-m_\tau m_\tau^\top\). If its intrinsic aggregate is positive isotropic, the determinant-one SPD stretch associated with physical shear is \(\Sigma_\tau^{1/2}/(\det\Sigma_\tau)^{1/4}\). The isotropy premise applies only to the selected target, not to each cutoff or simultaneously to every target weight.

## 3. Theorem 1: calibrated target identifiability

Put \(s=\kappa^{-1}\), \(V=\operatorname{span}\{1,s\}\) and \(a=\tau/\eta\). The exact untagged square law determines \(\Sigma_\tau\) if \(a\in V\) and \((ad)_j\in V\) for \(j=1,2\). Conversely, in the broad compact source class admitting the localized positive derivative perturbations below, failure of either condition gives two positive normalized conditional families with identical complete raw square laws at every pose and different \(\Sigma_\tau\). With the strict positive tensor and support margins for the selected isotropic target, the witnesses have distinct physical shears. The converse is an existence statement for this class, not an assertion about every source or a more restrictive morphology prior.

**Sufficiency.** Compact optical bandwidth makes the exact square field real analytic, so open-patch equality gives global equality. Divide the known aperture transform only near DC, where it is nonzero. Denote by \(\widetilde\mu_\kappa,\widetilde M_\kappa\) the moments of the shifted source \(X+d(\kappa)\), and write \(\langle g\rangle=\int\eta g\,d\nu\). For a real unit direction \(e\) and \(r\downarrow0\), the Airy expansion is \(1-Crs+Dr^3s^3+O(r^5)\) with \(C=4/\pi\), \(D=2/(3\pi)\). The measured near-DC coefficients after aperture division satisfy
\[
\begin{aligned}
\operatorname{Re}F(re)={}&\langle1\rangle-Cr\langle s\rangle
-\tfrac12r^2 e^\top\langle\widetilde M\rangle e
+r^3\left(D\langle s^3\rangle+\tfrac C2 e^\top\langle s\widetilde M\rangle e\right)+O(r^4),\\
\operatorname{Im}F(re)={}&-r e^\top\langle\widetilde\mu\rangle
+Cr^2 e^\top\langle s\widetilde\mu\rangle+O(r^3).
\end{aligned}
\]
These are one-sided signed-ray Fourier coefficients, not spatial moments of the Airy intensity. In particular, \(D\langle s^3\rangle\) is a known optical term because the conditional masses are one. Subtract it and use directional polarization to identify first and raw second shifted tensors at weights \(1,s\). The two span conditions then give
\[
\begin{aligned}
m_\tau&=\langle a\widetilde\mu\rangle-\langle ad\rangle,\\
R_\tau&=\langle a\widetilde M\rangle
-\langle\widetilde\mu(ad)^\top+(ad)\widetilde\mu^\top\rangle
+\langle a dd^\top\rangle.
\end{aligned}
\]
Center after forming the aggregate, not separately at each cutoff.

**Necessity.** For each fixed \(r\), the cutoff operator
\[
L_r=\kappa(\kappa^2-r^2)\partial_\kappa^2+(2\kappa^2-3r^2)\partial_\kappa
\]
annihilates \(H_\kappa(r)\) distributionally: \(H_\kappa\) and its first cutoff derivative glue continuously at the edge, and its second derivative is locally integrable. For a real smooth interior test \(b\), set \(A=(\kappa^3b)''-(2\kappa^2b)'\) and \(B=-(\kappa b)''+(3b)'\). Then \(L_r^*b=A+r^2B\), and \(\int H_\kappa(r)(A+r^2B)\,d\kappa=0\). Center a compact unit bump \(\chi\) at \(x_0-d(\kappa)\); perturb the conditional source by a small multiple of
\[
(q\eta)^{-1}\bigl[A\,T\chi+B(-\Delta)T\chi\bigr]
\]
with both spatial terms at that center. Here \(T\) is a real spatial derivative. It changes no conditional mass. The phase becomes \(e^{-i\xi\cdot x_0}\), the factor \(q\eta\) cancels, and \(-\Delta\) contributes \(r^2\): the entire intensity difference is zero, including before the square is applied.

The annihilator of all \(A\) tests consists exactly of the weak solutions of \(L_0 h=\kappa(\kappa^2h')'=0\), namely \(V\). If \(a\notin V\), choose \(b\) with \(\int aA\ne0\) and use \(T=\partial_1^2-\partial_2^2\). The target covariance changes by a nonzero trace-free term without moving its centroid. If \(a\in V\) but \(ad\) fails the guard, choose \(b\) with \(v=\int A ad\ne0\) and use \(T=\partial_u\) with \(u\perp v\). The aggregate centroid is unchanged by \(\int aA=0\), while the covariance acquires a nonzero term proportional to \(uv^\top+vu^\top\). In each case the higher spatial derivative has no contribution through order two. Localize the witness where its shifted compact bumps fit inside a strict positive baseline, and reduce its amplitude to retain positivity and the support/tensor margins. The selected tensor’s determinant-normalized root and a common inverse stretch within each world provide the physical shear realization.

**Worked example.** On uniform \(\kappa\in[1,2]\), let \(\eta=\kappa/(1+\kappa)\) and \(d=e_1/(1+\kappa)\) in fixed pitch units. The incident rows are \(1+s\) and \(s e_1\), both in \(V\); the pre-window throughput target has a phase row proportional to \(s/(1+s)\), which is not in \(V\). The explicit example following Theorem 1 should give the positive equal-law pair, with identical incident covariance \(I/4\) and effective covariances \(I/4\mp(2\epsilon/Z)(e_1e_2^\top+e_2e_1^\top)\), \(Z=\int\eta\,d\nu\). Its physical pullbacks assume effective-target isotropy only.

Internal merge pins: the independent efficiency-classification instrument audit and the independently checked *Author example | same Airy HIT/MISS law, two different shape targets* (explicit counterpair falsification specification). No finite-noise bound, branch-specific exterior theorem, or device conclusion is part of Theorem 1.
