**New recovery-stage separate integrated author core revision; constituent proofs independently statically audited, hostile author-side readback completed with copy guards.** Not an original historical byte stream, human full-proof sign-off, or finished submission.

> **Author-only revised working manuscript.** Separate from the earlier draft. The analytic evidence is independently reviewed; human full-proof sign-off and final original prose are not recorded. Not for submission or external distribution.

# Which Target Covariances Does Broadband Airy Imaging Identify?

## Abstract

We study exact per-incident HIT/MISS probabilities on a nonempty open two-dimensional patch of native-square poses, with known clear-Airy optics, spectrum, efficiency and chromatic displacement. Target covariance is identifiable iff the target-to-efficiency weight and its two phase products are affine in reciprocal cutoff, with the stated strict local positivity/support reserve for necessity in the broad compact class. A positive same-law pair has equal incident covariances but distinct throughput-weighted pre-window covariances. Whole exterior profiles permit blockwise guards; fixed finite moment tables and finite menus of bounded exterior controls need not. The closing-gap true-count lower and separately paid fixed-gap confidence bound concern different experiments. A matched broadband point need not qualify an unpinned cutoff map.

## 1. The scientific target is part of the observation problem

Estimating the covariance under incident spectral weights is different from estimating it under throughput weights before the image window. Neither means conditioning on a captured HIT. This distinction matters when the conditional source profile can vary with wavelength. We ask whether a target is a function of the complete calibrated broadband observation law, rather than whether an estimator has a known response or an image reconstruction is unique.

[Semboloni et al., Eqs. 11, 16 and 25](https://doi.org/10.1093/mnras/stt602) address unweighted quadrupoles under finite PSF moments, weighted responses at the same applied shear, and affine local spectral models with two filters. [Nussbaum-Hoffer and Michaeli, §2, Lemma 2.1](https://openaccess.thecvf.com/content_ICCVW_2019/papers/PBDL/Hoffer_Multispectral_Reconstruction_From_Reference_Objects_in_the_Scene_ICCVW_2019_paper.pdf#page=2) give invisible spectral offsets in the full blur of a known edge in a discrete-band model. Our comparison is an exact true-incidence native-square law and a specified covariance with independently variable compact conditional sources. These distinctions assert scope, not priority.

## 2. Calibrated experiment and exact target criterion

Let \(\nu(d\kappa)=q(\kappa)d\kappa\) be the known incident probability law, with positive continuous density on a compact interval \(I\subset(0,\infty)\) of angular-spatial-frequency cutoffs. Each conditional pre-phase, pre-blur density \(f_\kappa\) has unit mass and common bounded compact support. The known scalar efficiency \(0<\eta\le1\) and known displacement \(d\) are continuous and refer to this same registered optical state. The clear normalized Airy transfer is
\[
 H_\kappa(r)=\frac2\pi\!\left[\arccos(r/\kappa)-(r/\kappa)\sqrt{1-(r/\kappa)^2}\right]
 \quad(r<\kappa),\qquad H_\kappa(r)=0\quad(r\ge\kappa).
\]
For example, a uniformly illuminated unobstructed circular pupil of known radius \(R\) and image-plane scale \(f\) in scalar Fraunhofer optics gives \(\kappa(\lambda)=4\pi R/(\lambda f)\). The registered effective spectral transfer may also be independently qualified without identifying its pupil factorization. Normalizing the PSF neither fixes absolute incidence and efficiency nor independently qualifies the wavelength-to-cutoff map.

In the \(\exp(-i\xi\cdot x)\) Fourier convention the pre-window intensity transform is
\[
 F(\xi)=\int \eta(\kappa)H_\kappa(|\xi|)e^{-i\xi\cdot d(\kappa)}\widehat f_\kappa(\xi)\,\nu(d\kappa).
\]
At pose \(z\) a centered native square \(Q\) translated by \(z\) gives one HIT with probability \(Y(z)=\int_{z+Q}F^\vee(x)\,dx\), or true MISS with probability \(1-Y(z)\). MISS includes throughput loss. The exact datum is this probability function on a nonempty open two-dimensional patch. Its Fourier multiplier has \(W_Q(0)=|Q|\), and \(F(0)=\int\eta\,d\nu\); neither is replaced by a captured-count normalization.

Let \(\tau\ge0\) be a known continuous target weight with \(\int\tau\,d\nu=1\), and \(m_\tau,R_\tau\) the target's pre-phase centroid and raw second tensor. Its covariance is \(\Sigma_\tau=R_\tau-m_\tau m_\tau^\top\). A physical shear reading additionally requires positive selected intrinsic aggregate isotropy: if \(\Sigma_\tau=\sigma^2S^2\) for an unknown \(\sigma^2>0\) and a common-in-world symmetric positive stretch \(S\) of determinant one, then \(S=\Sigma_\tau^{1/2}/(\det\Sigma_\tau)^{1/4}\). This is not per-color isotropy.

**Theorem 1.** Put \(s=\kappa^{-1}\), \(V=\operatorname{span}\{1,s\}\), \(a=\tau/\eta\). The exact law identifies \(\Sigma_\tau\) if \(a,ad_1,ad_2\in V\). Conversely, if a row fails and the broad class allows the strict local positive support reserve on an offending interior witness interval, there are positive normalized conditional families with identical complete laws at every pose and different target covariances. With the stipulated tensor/support and selected intrinsic-isotropy reserves they give different physical shears. Appendix A proves both directions; the lower is an existence theorem in that class, not an assertion for every source or arbitrary tighter prior.

**Worked example.** At uniform \(\kappa\in[1,2]\), with \(\eta=\kappa/(1+\kappa)\) and \(d=e_1/(1+\kappa)\) in pitch units, the incident rows \(1+s,se_1\) pass. The effective pre-window target needs a phase row proportional to \(s/(1+s)\), which fails. Appendix B gives an actual positive same-law pair with incident covariance \(I_2/4\) in both worlds and effective covariances \(I_2/4\mp(2\epsilon/Z)(e_1e_2^\top+e_2e_1^\top)\), \(Z=\int\eta\,d\nu\). Distinct physical shear is asserted only under effective-target isotropy, not simultaneous isotropy under both weightings.

## 3. Exterior profiles, moments and complete controls

**Theorem 2.** Suppose the unknown component is supported on finitely many nondegenerate active cutoff blocks with true positive separation (merge touching blocks). The supplied exterior information concerns the actual registered post-shear source before optical phase, not its unknown intrinsic image.

1. With complete known exterior profiles, the three required rows may have distinct affine coefficients on each active block. For sufficiency it is enough to supply the needed exterior optical field values on protected directional gap segments **and a central interval for the bottom or only block**, plus the true exterior target first/raw-second contributions. A failed local guard gives an exact witness within an actual positive support reserve in that block.
2. If only per-cutoff exterior moments through any fixed \(M\ge2\) are supplied, one common affine representation of each row across the active union suffices. Failure gives a complete-law witness in the broad class if its actual local witness or bridge has the requisite positive support and tensor reserves, including the exterior gap of a bridge. The higher exterior morphology need not agree. Moment contributions can be subtracted from the four DC rows but do not give a whole exterior field.
3. In the same bridge model, a fixed finite list of bounded exterior optical probes, or a predeclared finite control menu whose **complete** actual categories are such probes or matched complements, can leave the same witness. Each specified joint cell must be matched if labels share one incident. Fresh true incidences and a common causal policy on that finite action menu give identical complete transcripts, not merely matched score expectations.

Appendices C and D give these proofs. A known selector constant across the exterior, with continuously recorded poses on a known design positive on an open patch, supplies the unthinned exterior optical field at the exact-law level; wavelength-varying selection in general supplies only a weighted one absent justified unweighting. This boundary is not a statement about a finite realized log of such poses.

## 4. Finite counts and physical admission

**Theorem 3.** Use the fixed smooth positive incident density of the construction (uniform in \(s\) suffices), incident target, zero chromatic displacement, and inverse throughput \(a_0+\lambda|s-s_0|\), \(a_0\ge1,\lambda>0\). The same known exterior baseline in both worlds includes the true gap \(|s-s_0|<g\). For each prescribed finite \(k\) and all sufficiently small \(g>0\), there are pairs in the stated positive-reserve compact class with a uniform spectral \(C^k\) bound and a nonvanishing incident shear gap, agreeing on all supplied profiles. The HIT/MISS discrepancy is at most \(C_k\exp[-c_k\log(1/g)/g]\) on the fixed bounded registered pose region. For true incident count \(n\le\exp[c'_k\log(1/g)/g]\) with small fixed \(c'_k\), every estimator has a positive pairwise worst-case RMSE lower bound uniformly over common causal policies restricted to that region. A reference requires the same independent law or the same conditional kernel. The witnesses and constants can depend on \(k\); at each positive gap the separate block guards still hold. Appendix F.1 links the complete proof.

The separate fixed-gap upper in Appendix F.2 pays \(n_s\) science incidences **and** \(n_B\) independent exterior **source** incidences at the same calibrated state. A true exterior spectral label is retained on selected HITs of the same square, with a known selector bounded below and no active leakage; actual misses are charged. All active block guards hold. The conditional confidence result is sufficient at fixed protected gaps, with no practical dose or matched closing-gap rate.

**Operator admission.** The same registered cutoff map, absolute incidence and gain, relative phase/registration, square integration and true MISS must be qualified independently of the target inference. Appendix E gives two different **unpinned** cutoff maps with equal absolute point and science laws but different incident shear. It is not a counterexample when the map is known and does not rule out a qualified spectrally resolved or otherwise identifying point design. A known point's transfer also does not supply unknown extended-source exterior profiles. The existing Euclid DR1 COSMOS native-weight to shared broadband PSF association is only metadata and remains on hold for a joint same-state projection check; no group has been selected or tested for that gate. No real-system performance, exposure prescription, or instrument validation is inferred.

## Appendix A. Complete proof of Theorem 1

### A.1. Exact square means and aperture division

Use \(\widehat f(\xi)=\int e^{-i\xi\cdot x}f(x)\,dx\), with angular spatial frequency in one fixed unit. Before applying the square, the intensity \(I_f\) per true incident is the positive mixture of the conditional Airy images, translated by the corresponding \(d(\kappa)\) and weighted by \(\eta\,d\nu\). Its transform is
\[
 F(\xi)=\int_I \eta(\kappa)H_\kappa(|\xi|)
       \mathbb E\!\left[e^{-i\xi\cdot (X_\kappa+d(\kappa))}\mid\kappa\right]
       \nu(d\kappa).
\]
Here \(H_\kappa(0)=1\) and the conditional mass is one, so \(F(0)=\int\eta\,d\nu\); it is generally not one. Let \(Q\) be the centered, registered square of known side \(p\). Its translate \(z+Q\) gives one HIT with probability \(Y(z)=\int_{z+Q}I_f(x)\,dx\), and its true complementary MISS with probability \(1-Y(z)\). In particular, a throughput loss is not a separate spectral label. Because \(Q=-Q\), \(Y=I_f*\mathbf1_Q\). Both \(I_f\) and \(Y\) are integrable, and
\[
 \widehat Y(\xi)=W_Q(\xi)F(\xi),\qquad
 W_Q(\xi)=p^2\operatorname{sinc}(p\xi_1/2)\operatorname{sinc}(p\xi_2/2)
\]
in the native axes, with \(\operatorname{sinc}(0)=1\).

Let \(\kappa_+=\max I\). The factor \(H_\kappa(|\xi|)\) vanishes beyond the radial cutoff \(\kappa\), so \(\widehat Y\) is bounded and supported in \(|\xi|\le\kappa_+\), hence integrable. Its inverse Fourier formula extends to complex \(z\) by the same integral, dominated on any bounded set of imaginary parts by \(e^{\kappa_+|\operatorname{Im}z|}\) times the integrable real-frequency integrand. This gives an entire function of the pose variables, whose real restriction is the actual continuous square probability field. If two such fields agree on the given real open patch, select \(z_0\) inside it and any other real \(z\). Restrict their difference to the complex line \(z_0+\zeta(z-z_0)\). It is entire in \(\zeta\) and is zero for real \(\zeta\) sufficiently close to zero, so it vanishes at \(\zeta=1\). This proves equality of the global mean fields in the exact identifiability argument. Since the raw fields are integrable, their ordinary Fourier transforms agree as well.

The known unnormalized square multiplier satisfies \(W_Q(0)=p^2>0\). It thus has a nonzero reserve in a small fixed real neighborhood of the origin. Divide there to identify \(F\) near zero. No division at a sinc zero or reconstruction from finitely sampled poses is used.

### A.2. The four shifted spatial-moment rows

For a real unit ray direction \(e\) set \(X_\kappa^+=X_\kappa+d(\kappa)\) and \(\Phi_\kappa(t)=\mathbb E[e^{-it e\cdot X_\kappa^+}\mid\kappa]\). Let \(\widetilde\mu_\kappa=\mathbb E[X_\kappa^+\mid\kappa]\) and \(\widetilde M_\kappa=\mathbb E[X_\kappa^+(X_\kappa^+)^\top\mid\kappa]\), and abbreviate \(\langle g\rangle=\int\eta g\,d\nu\). Uniform compact support, also after the known bounded shift, gives a uniform analytic characteristic-function expansion for \(t\) near zero:
\[
 \Phi_\kappa(t)=1-it\,e^\top\widetilde\mu_\kappa
                 -\tfrac12t^2 e^\top\widetilde M_\kappa e+O(|t|^3).
\]
The constant is the exact unit conditional mass.

Put \(C=4/\pi\) and \(V_w(s)=\int_0^s\sqrt{1-wv^2}\,dv\) for \(w\) near zero. The normalized Airy OTF, below all cutoffs, is \(1-C|t|V_{t^2}(s)\). Indeed, as a function of normalized radial frequency \(u\), it has value one at zero and derivative \(-C\sqrt{1-u^2}\); substitute \(u=|t|s\). The two actual real half-rays of \(F(te)\), considered as separate analytic germs, are therefore
\[
 G_+(t)=\big\langle(1-CtV_{t^2}(s))\Phi_\kappa(t)\big\rangle
 \quad(t>0),\qquad
 G_-(t)=\big\langle(1+CtV_{t^2}(s))\Phi_\kappa(t)\big\rangle
 \quad(t<0).
\]
Each expression is analytic through zero as a germ when treated separately; the actual branch-joined Airy field need not be. Uniform bounded \(s\) and spatial supports justify integrating these convergent local expansions and taking their coefficients. The exact de-apertured values inferred above on each real half determine its germ; extending the germ to write the following algebra adds no observation. Their half-sum \(P_e=(G_++G_-)/2\) and removable divided difference \(J_e=(G_--G_+)/(2Ct)\) give
\[
 P_e=\langle\Phi_\kappa\rangle,\qquad J_e=\langle V_{t^2}(s)\Phi_\kappa\rangle .
\]
In particular \(V_{t^2}(s)=s-\tfrac16 t^2s^3+O(t^4)\) with a uniform remainder, and
\[
\begin{array}{ll}
 P_e'(0)=-i\,e^\top\langle\widetilde\mu\rangle,
 &P_e''(0)=-e^\top\langle\widetilde M\rangle e,\\[2pt]
 J_e'(0)=-i\,e^\top\langle s\widetilde\mu\rangle,
 &J_e''(0)=-e^\top\langle s\widetilde M\rangle e-\tfrac13\langle s^3\rangle .
\end{array}
\]
The last \(s^3\) contribution is **known** because \(\nu,\eta\) and the conditional unit masses are known. It is an optical weight correction, not a moment of the Airy intensity or a measured reference derivative. Equivalently, in the actually observed positive branch the imaginary linear and quadratic coefficients are \(-e^\top\langle\widetilde\mu\rangle\) and \(C e^\top\langle s\widetilde\mu\rangle\); the real quadratic and cubic coefficients are \(-e^\top\langle\widetilde M\rangle e/2\) and \(C e^\top\langle s\widetilde M\rangle e/2+(2/(3\pi))\langle s^3\rangle\). The known cubic term has the positive sign in this one-sided expression. These four identities use complex Fourier data inferred from the exact real field, not cosine-only data.

Take the two native axes and the unit diagonal. The two axial linear projections determine each first-moment vector. For either symmetric raw second tensor, the axes give the diagonal entries and the diagonal-ray value minus half their sum gives the off-diagonal entry. Thus all components of \(\langle\widetilde\mu\rangle,\langle s\widetilde\mu\rangle,\langle\widetilde M\rangle,\langle s\widetilde M\rangle\) are identified.

### A.3. Phase removal and one aggregate centering

Since \(X_\kappa=X_\kappa^+-d(\kappa)\), expand the first and raw second moment, then weight by \(\tau\,d\nu\):
\[
 m_\tau=\langle a\widetilde\mu\rangle-\langle ad\rangle,\qquad
 R_\tau=\langle a\widetilde M\rangle
       -\langle\widetilde\mu(ad)^\top+(ad)\widetilde\mu^\top\rangle
       +\langle a\,dd^\top\rangle .
\]
The terms with no source moment are known. The two rows weighted by \(a\) are synthesized from the \(1,s\) rows because \(a\in V\). Each component of either cross term uses a first-moment coordinate weighted by a known \(ad_j\in V\), so these terms are also identified. The target is normalized before the window, and its covariance is
\[
 \Sigma_\tau=R_\tau-m_\tau m_\tau^\top .
\]
Center **once** at the selected aggregate centroid, not separately in each conditional source; the latter would discard the between-cutoff centroid contribution. For the separate physical shear interpretation, if the selected intrinsic aggregate is isotropic with positive unknown scalar covariance \(\sigma^2I_2\) and one common determinant-one symmetric positive stretch \(S\) acts within the world, then \(\Sigma_\tau=\sigma^2 S^2\) and \(S=\Sigma_\tau^{1/2}/(\det\Sigma_\tau)^{1/4}\). Neither isotropy nor a positivity reserve for an adversarial perturbation is needed for the covariance sufficiency direction itself.

For the converse change coordinates to \(s=\kappa^{-1}\). The admitted law has density \(\gamma(s)=q(1/s)\eta(1/s)/s^2\) with respect to increasing \(ds\); the exact conditional densities and \(d\) are expressed in that coordinate. Thus the target measure is \(a(s)\gamma(s)\,ds\). Write \(H(rs)=H_{1/s}(r)\) for the actual clipped Airy transfer. No new spectral law is introduced.

### A.4. A compact test for a failed row

A continuous real \(g\notin V\) is not affine in every neighborhood of at least one interior point \(s_0\); if it were locally affine everywhere, affine formulas would agree on open overlaps and hence on the connected interval, then at endpoints by continuity. In any arbitrarily small interval \(I_0\ni s_0\) inside the interior choose \(s_1<s_2<s_3\) whose graph values are not collinear. Let \(c_1=s_3-s_2,\ c_2=-(s_3-s_1),\ c_3=s_2-s_1\). Then \(\sum c_j=\sum c_js_j=0\) and \(\sum c_jg(s_j)\ne0\). Use the same real even smooth unit-integral spectral bump of sufficiently small support centered at the three sites, and let A be their signed combination with coefficients \(c_j\). Thus \(A\in C_c^\infty(I_0)\), \(\int A=\int sA=0\) exactly, and \(\int gA\ne0\) by continuity and sufficiently small bump width. The twice-integrated function
\[
 b(s)=\int_{-\infty}^s(s-t)A(t)\,dt
\]
is real \(C_c^\infty(I_0)\) with \(b''=A\): on the right of the support it vanishes by both moment cancellations and on the left by definition. This proves the required local test using only continuity, without taking classical derivatives of g.

### A.5. Weak cutoff null and phase-aligned positive sources

For \(w=r^2\) and fixed \(r=|k|\) define \(L_w=(1-ws^2)\partial_s^2+ws\partial_s\). On the transmitting side \(rs<1\),
\[
 \partial_s H(rs)=-Cr\sqrt{1-ws^2},\qquad
 \partial_s^2 H(rs)=Cr^3s/\sqrt{1-ws^2},
\]
so \(L_w H(rs)=0\). On the other side H is truly zero. At an interior true cutoff \(s=1/r\), H and its first derivative tend to zero and the second derivative has only an integrable inverse-square-root singularity. Consequently integration by parts against the compact b has no boundary term there (or elsewhere in J), and the same equation is valid weakly for the zero continuation. The case r=0 is constant. With
\[
 A=b'',\qquad B=-(s^2 b)''-(s b)',\qquad
 L_w^*b=A+w B,
\]
we obtain \(\int_J H(rs)(A+r^2 B)\,ds=0\) for **every** r. This uses spectral derivatives only of the known Airy branch and of the smooth chosen b.

Choose a strict positive interior disk of a common baseline spatial density \(f^0\), centered at zero for convenience, with compact support and tensor/support slack in the held prior. It can have zero target center; a centered baseline at an allowed interior shear can be chosen with positive aggregate target covariance. For the witness interval choose \(x_0=d(s_0)\). By continuity of d shrink \(I_0\) before selecting b, so the displacements \(c(s)=x_0-d(s)\), for participating wavelengths only, lie well inside that disk. Pick a real even centered smooth compact unit-integral spatial bump \(\chi\) so all its translates by \(c(s)\) fit strictly inside the same disk. No common overlap over the entire spectral band is required. For a fixed constant-coefficient spatial derivative \(\mathcal D\) of order one or two define
\[
 \psi_s(z)=\gamma(s)^{-1}\!\left[
    A(s)\mathcal D\chi(z-c(s))+
    B(s)(-\Delta_z)\mathcal D\chi(z-c(s))\right],
\]
zero outside the compact active spectral interval. Local positivity and continuity of \(\gamma\) bound its reciprocal on this support. This is a bounded compact perturbation family; all conditional signed integrals are exactly zero. Small fixed opposite amplitudes in \(f_{\pm,s}=f^0\pm\varepsilon\psi_s\) preserve physical pointwise nonnegativity and all conditional unit masses. Where a perturbation is nonzero the baseline has a uniform positive margin, and elsewhere it is untouched; support can remain unchanged. No derivative of \(\gamma\), d or unknown source profiles in the wavelength variable is used.

Its physical phase factor multiplied by the perturbation's spatial translation is \(e^{-ik\cdot(d(s)+c(s))}=e^{-ik\cdot x_0}\) for all active colors. Fourier transforming in the spatial variable and multiplying by the actual \(\gamma\) cancels the reciprocal and gives the signed optical output
\[
 e^{-ik\cdot x_0}\,\widehat{\mathcal D\chi}(k)
         \int_J H(|k|s)(A+|k|^2 B)\,ds=0 .
\]
In particular the two full optical intensities agree by Fourier uniqueness, not merely their low coefficients. Their actual square HIT probabilities agree at every pose; MISS agrees by true incident complement. If the experiment also records a known matched point whose independent law or conditional kernel is identically stipulated in the worlds, it adds no distinguishing information. Marginal point equality alone under a different coupling is not used.

### A.6. A nonzero target contrast

**When \(a\notin V\):** use A.4 with \(g=a\) and put \(\mathcal D=\partial_1^2-\partial_2^2\). Conditional first moments do not change. In integration against a quadratic coordinate product, the second derivative bump has raw second tensor \(2\,\mathrm{diag}(1,-1)\), independently of its translation, while the order-four bump vanishes. Thus the signed selected covariance perturbation is \(2\,\mathrm{diag}(1,-1)\int a A\), trace-free and nonzero. This does not require a non-affine phase.

**When \(a\in V\) but \(ad\) fails coordinatewise:** use A.4 for an offending component of \(ad\) and put \(v=\int a(s)d(s)A(s)\,ds\ne0\). Select a real nonzero spatial vector \(u\perp v\) and \(\mathcal D=\partial_u\). Integration by parts gives the translated dipole signed first moment \(-u\) and signed raw second tensor \(-u c(s)^T-c(s)u^T\); the third-order term contributes no moment through order two. The selected true centroid increment is \(-u\int aA=0\) because \(a\) is affine and A has zero zeroth and first moments. In the second moment, the common \(x_0\) terms cancel by the same identity and the actual increment is \(uv^T+vu^T\). It is trace-free and nonzero: its action on u equals \(\|u\|^2v\). No supplied centroid or phase derivative was assumed.

In both cases the plus and minus positive covariance matrices stay positive, have the same trace and are distinct. Therefore they cannot be proportional, and their determinant-normalized positive square roots (the true SPD shears) differ. Pulling back each world's entire conditional family by its own constant shear inverse gives an intrinsic family whose **selected aggregate** covariance is \((\det\Sigma_a)^{1/2}I\); the broad held support/slack assumptions permit these nearby pullbacks. That is the physical isotropic-target realization. It neither fixes the intrinsic size exactly nor imposes per-color intrinsic isotropy or matched color centroids. These two true same-law worlds finish necessity.

## Appendix B. The positive incident/effective pair

Use a unit square, uniform physical cutoff \(\kappa\in[1,2]\) in radians per pitch, \(\eta(\kappa)=\kappa/(1+\kappa)\), and \(d=e_1/(1+\kappa)\). The incident target is \(\tau_I=1\); the pre-window effective target is \(\tau_E=\eta/Z\), \(Z=\int_1^2\eta\,d\kappa=1-\log(3/2)>0\). Thus \(a_I=1+s,\ a_Id_1=s\), whereas \(Za_E=1,\ Za_Ed_1=s/(1+s)\). The latter gives \(1/3,3/7,1/2\) at equally spaced \(s=1/2,3/4,1\), with second difference \(-1/42\). Both second phase coordinates are zero.

For explicit constants stay in \(\kappa\) coordinates. With \(r=|k|\), the weak operator of A.5 transforms into
\[
 L_r=\kappa(\kappa^2-r^2)\partial_\kappa^2+(2\kappa^2-3r^2)\partial_\kappa .
\]
In fact \(L_r\) acting on \(h(1/\kappa)\) equals \(sL_{r^2}h(s)\), using \(\partial_\kappa=-s^2\partial_s\). The clipped Airy transfer therefore satisfies the same weak equation in this coordinate; equivalently its cutoff derivatives on \(\kappa>r\) are \((4r/\pi)\sqrt{\kappa^2-r^2}/\kappa^3\) and \((4r/\pi)(3r^2-2\kappa^2)/[\kappa^4\sqrt{\kappa^2-r^2}]\). Here \(H_\kappa\) and its first cutoff derivative vanish and glue as in A.5, with locally integrable second derivative; the compact spectral test has no interval-end terms.

### B.1. Explicit spectral pairings

Let \(w\) be a nonnegative smooth unit-integral function proportional to \(\exp[-1/(1-16(\kappa-3/2)^2)]\) for \(|\kappa-3/2|<1/4\) and zero outside. The word “unit” defines its normalization; none of the steps require numerical integration of this bump. Set \(b=(1+\kappa)^3w/\kappa^2\). The distributional transpose against smooth spectral tests, with derivatives in \(\kappa\), is
\[
 L_r^{\mathsf t}b=A+r^2 B,\qquad
 A=(\kappa^3 b)''-(2\kappa^2 b)',\qquad
 B=-(\kappa b)''+(3b)' .
\]
For any smooth \(g\) on the interval, \(\int_1^2 A g=\int_1^2 b L_0g\). Integration by parts leaves only the boundary expression
\([g(\kappa^3b)'-g'\kappa^3b-2g\kappa^2b]_1^2\), which is zero by compact support. Direct differentiation gives
\[
 L_0\,1=0,\qquad L_0(1/\kappa)=0,\qquad
 L_0\!\left(\frac1{1+\kappa}\right)=-\frac{2\kappa^2}{(1+\kappa)^3}.
\]
Multiplication by \(b\) in the final case gives \(-2w\) pointwise. Consequently, with all integrals here taken over \([1,2]\),
\[
 \int A=0,\qquad \int sA=0,\qquad \int A\,d_1(\kappa)=-2.
\]
The last number does not depend on a computed bump integral or on a numerical value for \(Z\).

### B.2. Positive densities and equality of the full law

Let \(\chi\) be a radial nonnegative smooth unit-integral bump proportional to \(\exp[-1/(1-16|x|^2)]\) for \(|x|<1/4\) and zero outside. Write \(T=\partial_{x_2}\), \(x_0=(2/5)e_1\), and \(c_\kappa=x_0-d(\kappa)\). Start with the centered unit disk density \(f_0(x)=\pi^{-1}\mathbf 1_{\{|x|<1\}}\); the prior requires compact measurable nonnegative densities, not that this disk baseline be everywhere smooth. Define
\[
 v_\kappa(x)=\eta(\kappa)^{-1}
   \big[A(\kappa)T\chi(x-c_\kappa)
         +B(\kappa)(-\Delta_x)T\chi(x-c_\kappa)\big],\qquad
 f_\kappa^\pm=f_0\pm\epsilon v_\kappa .
\]
Each derivative term has spatial integral zero, so \(f_\kappa^\pm\) has unit mass for every cutoff. Where \(A\) or \(B\) can be nonzero, \(5/4\le\kappa\le7/4\), so \(4/11\le d_1\le4/9\). The larger absolute difference of these displacement endpoints from \(2/5\) is \(2/45\); hence the support of each perturbation lies in \(|x|\le 1/4+2/45=53/180<1\). Smooth compact spectral and spatial functions, and \(\eta\ge1/2\), give \(M=\sup_{\kappa,x}|v_\kappa(x)|<\infty\). Choose
\[
 \epsilon=\min\!\left\{\frac1{4\pi(1+M)},\,\frac Z{16}\right\}>0.
\]
On the perturbation support the baseline is \(1/\pi\), and \(\epsilon M\le1/(4\pi)\), so both conditional densities are at least \(3/(4\pi)\) there. Outside that support the perturbation vanishes. This establishes physical nonnegativity and conditional normalization without sampling either density.

To compare the registered optical intensities before the square, the true \(\eta(\kappa)\) cancels its reciprocal in \(v_\kappa\). The Fourier phase factors from the known displacement and the source bump center are \(e^{-ik\cdot d(\kappa)}e^{-ik\cdot c_\kappa}=e^{-ik\cdot x_0}\), while \(T\) contributes \(ik_2\) and \(-\Delta_x\) contributes \(r^2\). All remaining optical contrast is therefore
\[
 \widehat I_{f^+}(k)-\widehat I_{f^-}(k)
  =2\epsilon e^{-ik\cdot x_0}(ik_2)\widehat\chi(k)
       \int_1^2 H_\kappa(r)\,[A(\kappa)+r^2B(\kappa)]\,d\kappa=0 .
\]
Indeed the last integral is \(\langle H_\kappa,L_r^{\mathsf t}b\rangle=\langle L_rH_\kappa,b\rangle=0\) by the distributional cutoff calculation, including frequencies whose cutoff lies within the active spectral support. The registered intensities are integrable, so Fourier uniqueness gives equality almost everywhere, which is enough to integrate over any translated square. Both HIT and the true complementary MISS laws thus agree at every pose. This is equality of the complete measured law, not just a few coincident Fourier samples, moments, or captured-normalized scores.

### B.3. The two true covariances

The disk baseline has centroid zero and covariance \(I_2/4\): angular integration gives zero cross terms and \(\pi^{-1}\int_0^{2\pi}\cos^2\theta\,d\theta\int_0^1 r^3\,dr=1/4\). For the translated derivative bump, integration by parts and the centered radial \(\chi\) give
\[
 \int x\,T\chi(x-c_\kappa)\,dx=-e_2,\qquad
 \int xx^{\mathsf T}T\chi(x-c_\kappa)\,dx
   =-(c_\kappa e_2^{\mathsf T}+e_2c_\kappa^{\mathsf T}).
\]
The \((-\Delta_x)T\) term contributes zero to mass, first moment and raw second moment because its formal transpose annihilates every polynomial of degree at most two. Thus the aggregate first-moment perturbation for target \(\tau\) is \(\mp\epsilon e_2\int aA\). It vanishes for both targets by \(\int A=\int sA=0\), so in both cases the raw second tensor is also the central covariance.

With incident weighting, \((1+s)c_\kappa=(1+s)x_0-se_1\), whose pairing with \(A\) vanishes. With effective weighting, \(\int A c_\kappa=x_0\int A-e_1\int A d_1=2e_1\). Therefore
\[
 \Sigma_I^+=\Sigma_I^-=\frac14I_2,\qquad
 \Sigma_E^\pm=\frac14I_2\mp\frac{2\epsilon}{Z}
             (e_1e_2^{\mathsf T}+e_2e_1^{\mathsf T}).
\]
The sign is fixed by the displayed spatial integration by parts and the spectral pairing \(-2\). Since \(0<\epsilon/Z\le1/16\), the effective eigenvalues are \(1/4\pm2\epsilon/Z\) and lie in \([1/8,3/8]\). The effective covariances have common trace \(1/2\), different cross entries, and cannot be proportional.

For the **effective selected target**, one may express each physical world using one common, cutoff-independent, determinant-one positive symmetric stretch
\[
 S_\pm=\frac{(\Sigma_E^\pm)^{1/2}}{(\det\Sigma_E^\pm)^{1/4}},
 \qquad X_\kappa^\pm=S_\pm U_\kappa^\pm.
\]
The pullbacks \(U_\kappa^\pm=S_\pm^{-1}X_\kappa^\pm\) have effective aggregate covariance \(\sqrt{\det\Sigma_E^\pm}\,I_2\), so are admissible for the positive isotropic-target definition of physical shear. Since the effective covariances are nonproportional, the \(S_\pm\) are different. The common intrinsic disk of radius 2 is sufficient: \(\|S_\pm^{-1}\|_{\mathrm{op}}\le3^{1/4}<2\) because the positive eigenvalues of each effective covariance have ratio at most three. This physical conclusion is for **one selected weighting**, not simultaneous intrinsic isotropy for the incident and effective weights. The incident covariance equality holds as a pre-optical covariance statement; applying the same \(S_\pm^{-1}\) to it need not give an isotropic incident intrinsic tensor.

The [executed symbolic counterpair receipt](../../../reproducibility/author_arithmetic_check/CORE_COUNTERPAIR_RUN_RECEIPT.md) checks the operator and transpose coefficients, the \(-2\) pairing with symbolic unit bump mass, the signed tensor, and the support/positivity algebra. All four prescribed mutations were rejected. It is not an optical computation of these intensities or a proof of the general theorem.

## Appendix C. Exterior information and the common-guard bridge

### C.1. Known exterior field: peel on protected real segments

Use increasing reciprocal-cutoff blocks \(J_j=[l_j,u_j]\), \(u_j<l_{j+1}\). A supplied whole exterior profile is an actual registered post-shear, pre-phase profile, so its known phase and PSF contributions can be formed and subtracted. Alternatively use the stipulated exterior optical values on the protected segments and its true target first/raw-second moments. At any given real direction choose nondegenerate fixed subintervals of \((1/l_{j+1},1/u_j)\) and a final central interval in \((0,1/u_m)\), all avoiding zeros of the known square multiplier. Such subintervals exist: the multiplier is analytic along each ray and nonzero at zero, so its real zeros are isolated there. Subtract exterior light as optical fields, not as count records.

On the first high-frequency interval only the smallest-\(s\) active block transmits, and it is wholly on its positive central branch. Its analytic ray germ in \(|t|<1/u_1\) is fixed by its exact interval values. At the next gap only the first two blocks can transmit; evaluate the first germ on this lower interval (still inside its protected region), subtract it and recover the second. Continue in descending radial frequency. The last block uses the central interval below the lowest cutoff, which is also required in the single-block case. The exact branch coefficients of A.2 are now known separately on each block, so the affine coefficients may vary by block. Add the supplied exterior target mean and raw second contributions; undo phase and center globally. This identifies target moments, not all \(f_s\) within a block. A failed row in a block admits the localized A.4–A.6 construction there when the strict local reserve holds, leaving the entire exterior identical.

### C.2. A finite moment table: preserve it without preserving the exterior field

At fixed \(M\ge2\), the exterior moments and known displacement determine the exterior parts of the four DC rows, not the exterior optical field. Subtract these limited parts. One common affine representation of each target row across \(U\) is sufficient by A.2–A.3. To show why independent affine pieces may fail, take a violated row that is affine on each block. Two adjacent blocks then have unequal affine extensions \(h_L,h_R\); a row failing within a block needs only the local A.4 witness.

Use the reciprocal operator of A.5, \(L_w^{\mathsf t}=\mathcal A+w\mathcal B\), \(\mathcal A b=b''\), \(\mathcal B b=-s^2b''-5sb'-3b\). Choose one smooth compact taper \(\zeta\) equal to one in a neighborhood of the entire closed intervening gap, tapering only in the two active block interiors. For \(\ell=0\) or 1 set \(u_0=s^\ell\), \(b_j=\zeta u_j\), and
\[
 u_j=C_{j,\ell}s^{\ell+2j},\qquad C_{0,\ell}=1,\qquad
 C_{j,\ell}=C_{j-1,\ell}\frac{\ell+2j+1}{\ell+2j}.
\]
Because \(-\mathcal B s^q=(q+1)(q+3)s^q\), the recursion gives \(\mathcal A b_0=0,\ \mathcal A b_j=-\mathcal B b_{j-1}\) throughout the gap. For the actual first- or second-order spatial derivative \(T\) selected in A.6, let \(t_T\in\{1,2\}\), \(K=\lfloor(M-t_T)/2\rfloor\). Place the same even unit spatial bump and its derivative terms at \(x_0-d(s)\), then use the finite sum of spectral operators \(w^j(\mathcal A b_j+w\mathcal B b_j)\), \(0\le j\le K\), where \(w^j\) is realized by \((-\Delta)^j T\) on the bump and divide by the known \(\gamma(s)\) from Appendix A. As in A.5, the shift cancels and every complete science Fourier field vanishes for this signed perturbation. In the exterior gap all coefficients up to \(w^K\) cancel, leaving only \(w^{K+1}\mathcal B b_K\). The corresponding spatial derivative order \(t_T+2(K+1)>M\) annihilates every supplied exterior monomial even after translation; off the bridge the source is unchanged.

For the target contrast, integration by parts on the two active taper portions gives \(\int_U h\,b_0''=W(h_L-h_R,u_0)\) in the gap, where \(W(h,b)=hb'-h'b\). For \(h_L-h_R=c_0+c_1s\), seeds \(1,s\) give \(-c_1,c_0\). At least one detects the mismatch. The only contribution through degree two in space is from \(b_0''T\). If \(a\) fails, the quadrupole in A.6 makes the nonzero trace-free contrast with unchanged centroid. If \(a\) passes but \(ad\) fails, the chosen dipole is perpendicular to the nonzero phase-row pairing; its centroid term vanishes from the **common** affine representation of \(a\), and the change is again trace-free and nonzero. A single bound away from zero for the baseline over the actual compact, phase-aligned derivative supports, **including the bridged exterior**, licenses small opposite perturbations. This is a statement conditional on the supplied table admitting that reserve, not every possible table. The selected physical shear follows only under the positive tensor and isotropic pullback hypotheses.

## Appendix D. Finite bounded exterior probes and counted menus

Fix the spectral bridge of Appendix C and let the spatial bump vary over real even smooth tests in a symmetric disk inside the common support reserve. It need not be positive itself. Unit mass and evenness preserve the signed target increment computed by spatial integrations by parts. Choose the final perturbation amplitude only after choosing the bump so that the actual sources remain positive. For the exterior correction its optical image factors as \(Y^\chi=\chi*K\), convolution in position, where \(K\) is independent of \(\chi\), with common compact spatial Fourier support and zero spatial mass in each spectral component. To see uniform joint \(L^1\), use a Schwartz function \(\Phi\) with smooth compact Fourier transform equal to one on the optical bandwidth disk. Each derivative of an Airy intensity is \(P_s*\partial^\alpha\Phi\), bounded in spatial \(L^1\) uniformly since \(P_s\) has mass one; the known weights, phase translation and square preserve this property. The appropriate space is the common-bandwidth subspace of joint \(L^1(d\mu_{\rm ext}\,dz)\) and any explicitly modeled monochromatic bandlimited \(L^1(dz)\) summands. A bounded linear probe on that subspace can be extended with the same bound before the translation argument. There is no literal point evaluation in the nonatomic spectral \(L^1\) variable.

For each bounded probe \(\Lambda_j\), let \(L_j(u)=\Lambda_j(\tau_u K)\), with \(\tau_u\) spatial translation. Boundedness and the optical convolution give \(\Lambda_j(Y^\chi)=\int\chi(u)L_j(u)\,du\). The identity \(K=K*\Phi\) gives a real-analytic translation response: compactly supported smooth frequency integration for \(\Phi(\cdot-u)\) gives a spatially integrable bound on each compact complex \(u\)-set by frequency integration by parts, which permits convolution and the bounded functional. Also the normalized symmetric-box means of \(L_j\) tend to zero. In fact the box mean acts by convolution with the unit-mass box, and \(\int K_s=0\) reduces its joint \(L^1\) norm bound to integrals of \(|K_s(y)|\) multiplied by the translated-box \(L^1\) difference; this tends to zero at fixed \(y\) and is bounded by \(2\).

Only the even parts of \(L_j\) act on the chosen even test space. If mass belonged to their span as a functional, a finite even analytic combination would equal one on the disk and hence on the plane, contradicting its zero limiting box mean. Thus some even \(\chi\) in the common probe kernel has nonzero mass (otherwise mass would factor through the finite probe image). Normalize it to mass one. The perturbation retains the entire science field, the exterior moments, and the target contrast while matching all listed probes exactly.

For a predeclared finite auxiliary action set include every actual exterior routed HIT row and any actual joint cells as probes, not just separately reported summaries. A known bounded selector first integrates in spectrum; evaluation of the resulting bandlimited pose field is bounded because \(Y(z)=(Y*\Phi)(z)\) and \(|Y(z)|\le\|\Phi\|_\infty\|Y\|_1\). In the same-square experiment the residual HIT is ordinary HIT minus the sum of selected rows, and true MISS is one minus ordinary HIT. The full-science equality and the bounded-probe construction therefore match the complete category vector for each action simultaneously. With fresh conditionally independent true incidents and a common causal action kernel, equal transitions at every common history imply equal finite transcript laws, including allocations and stopping. Independent paid side arms count their own actual incidents and require every actual category to match. A list of matched score expectations, a changing unlisted menu, arbitrary hidden coupling, or a finite realization of continuously distributed auxiliary poses is not this experiment.

## Appendix E. Why a matched broadband point need not admit the cutoff map

Use a physical spectral label \(\xi\in[1,2]\). If the scale assignment is unqualified, let world A have clear-Airy cutoff \(\xi\) and world B cutoff \(3-\xi\); common phase is zero. Both are normalized Airy families. These can be modeled as conditional clear disks with radius ratio \((3-\xi)/\xi\) at the same wavelength, bounded away from zero and infinity; they are deliberately **not** the same qualified achromatic pupil. Take the same known true probability density \(q(\xi)=C_0(1+1/\xi)\) with \(C_0=(1+\log2)^{-1}\), and absolute efficiency \(\eta(\xi)=\gamma_0\,\xi/(1+\xi)\) for a fixed small \(\gamma_0>0\). This can be accounted for by counting on a common larger illuminated reference pupil, choosing \(\gamma_0\) below the uniform geometric passage floor and using scalar attenuation so the known total efficiency has that value in each world. It is a probability normalization, not a proposed optical device.

Then \(q\eta=C_0\gamma_0\) is a constant admitted density. Reflection of \(\xi\) therefore leaves the absolute mixture of normalized point responses unchanged, before any square. To compare science, let \(\rho\) be a centered radial compact unit density with a strict inner floor and \(\chi\) a smaller centered radial smooth unit bump, \(T=\partial_1^2-\partial_2^2\). Set
\[
 f_{\rm A,\xi}=\rho+\epsilon(\xi-3/2)T\chi,\quad
 f_{\rm B,\xi}=f_{\rm A,3-\xi}
\]
for fixed small positive \(\epsilon\). The density floor and bounded derivative ensure nonnegativity; both profiles have unit mass and zero center. The B science intensity is \(C_0\gamma_0\int_1^2 P_{3-\xi}*f_{\rm A,3-\xi}\,d\xi\), the A intensity by reflection. Thus actual point and science HIT/MISS agree absolutely, and the joint law agrees when the matched reference is independent or the same conditional kernel is stipulated.

The incident target instead weighs by \(q\), which is not reflection invariant. The centered tensors differ by opposite trace-free updates \(2\epsilon J_g\,\operatorname{diag}(1,-1)\), with
\[
 J_g=C_0\int_1^2(\xi-3/2)(1+1/\xi)\,d\xi
     =C_0[1-\tfrac32\log 2]\ne0 .
\]
Strict convexity gives \(\log2=\int_1^2d\xi/\xi>2/3\). For small amplitude the tensors are positive, have identical trace and differ; their determinant-normalized roots and selected-isotropic pullbacks give different physical shears. A's incident ratio is affine in \(1/\xi\), while B's ratio is not affine in \(1/(3-\xi)\). Thus this veto concerns a **different unpinned operator**, not a counterexample to Theorem 1 with known optics. A resolved point at a known non-reflection-fixed color distinguishes this particular pair; the example is not an impossibility for every calibrated reference design.

## Appendix F. Separate finite-count proof ledger

### F.1. Closing gap: a causal-count lower

Choose a fixed odd \(p\ge3\), \(p>k\), and a compact polynomial-in-\(w=|\xi|^2\) Airy adjoint test whose spectral coefficients vanish to order \(p\) at \(s_0\). Its exact polynomial recursion has no division at a transmitting edge. On an inner interval the coefficient equals \((s-s_0)^pQ_*(s,w)\), with \(Q_*(s,0)=0\); the fixed nonzero target spin comes from the uncorrected \(w=0\) coefficient. Cancel this entire profile on the gap by subtracting \(R_gQ_*\), with \(R_g=(s-s_0)^p\) there. Bounded exterior polynomial-moment extension and signed, polynomial-preserving smoothing give order \(\log(1/g)/g\) canceled moments and a uniform true \(C^k\) bound. The spatial derivatives are compact and the actual baseline retains positivity. Integrate the correction against the actual square kernel, analytic in \(s\) after rescaling to a fixed Airy Fourier disk, to obtain the stated HIT error and opposite MISS error. Uniform positive category floors give KL of order the squared discrepancy per incident; sum conditionally under the common causal policy, then apply two-point testing. An appended reference is harmless only with identical independent law or the same conditional kernel. This lower uses a gap-dependent pair, not a fixed-gap alias.

### F.2. Fixed gap: paid exterior-source upper

On each auxiliary exterior-tagged HIT, score \(u(\kappa)/\alpha(\kappa)\), zero on every other mark. The mean is \(\int_B\eta u C_\kappa(z)\,d\nu\) and the second moment is at most \(\|u\|_\infty^2/\alpha_*\). All poses and true incidents are counted; scores \(1,a,ad_1,ad_2\) share the same records. In each arm poses are uniform conditional on landing in the same fixed fitting square \(F\), with known masses \(\pi_s,\pi_B\). Bounded-bandwidth projection and Bernstein give raw radii jointly over all used rows with probability \(1-\gamma\), using \(n_s\pi_s\) and \(n_B\pi_B\alpha_*\). Neither pose mass nor \(\alpha_*\) discounts the paid \(n_s+n_B\). An admitted joint fit gives active raw discrepancy at most \(3(r_s+r_{B,1})\). Protected Fourier continuation and fixed-gap peeling give a sufficient covariance radius \(C\{\Omega(3[r_s+r_{B,1}])^\beta+\Omega(3r_{B,\mathrm{target}})^{\beta_B}\}\), \(\Omega(t)=\log\log(1/t)/\log(1/t)\) at small \(t\), with fixed positive design exponents. If true exterior moments are supplied, **append them to fitted active raw rows** (or constrain the fit) before centering, and omit only the target-row term, not optical exterior error. This is fixed-gap sufficiency, not a practical count.

## Proof and verification map

| Manuscript claim | Proof in this draft | Portable review artifact |
|---|---|---|
| Theorem 1: actual native-square law, four shifted rows, common affine sufficiency; complete same-law necessity under the local reserve | A.1–A.6 | [Sufficiency](../../../manuscripts/CORE_THEOREM1_SUFFICIENCY_FULL_PROOF_CANDIDATE.md); [necessity](../../../manuscripts/CORE_THEOREM1_NECESSITY_FULL_PROOF_CANDIDATE.md) |
| Explicit incident/effective target contrast; positivity; one selected physical pullback | B | [Standalone full example](../../../manuscripts/CORE_POSITIVE_COUNTERPAIR_FULL_APPENDIX_PROOF_CANDIDATE.md); [executed core arithmetic](../../../reproducibility/author_arithmetic_check/CORE_COUNTERPAIR_RUN_RECEIPT.md) |
| Whole exterior field versus any fixed finite moment table; optional per-block optical inputs | C | [Complete exterior hierarchy proof](../../../manuscripts/CORE_EXTERIOR_INFORMATION_HIERARCHY_FULL_PROOF_CANDIDATE.md) |
| Finite bounded probes and complete finite counted auxiliary transcript | D | [Probe/transcript proof](../../../manuscripts/CORE_FINITE_PROBE_COUNTED_TRANSCRIPT_FULL_PROOF_CANDIDATE.md) |
| Different unpinned cutoff maps can share an absolute matched broadband point and science law | E | [Calibration-admission proof](../../../manuscripts/CORE_CALIBRATION_ADMISSION_FULL_PROOF_CANDIDATE.md) |
| Fixed finite spectral \(C^k\) closing-gap lower under actual bounded causal poses | F.1 | [Proof](../../../manuscripts/CORE_FIXED_CK_CAUSAL_COUNT_LOWER_FULL_PROOF_CANDIDATE.md), [independent audit](../../../reviews/general/editorial/foundations/CORE_FIXED_CK_CAUSAL_COUNT_LOWER_FULL_PROOF_CANDIDATE_INDEPENDENT_AUDIT.md) |
| Separately paid fixed-gap exterior-source confidence | F.2 | [Proof](../../../manuscripts/CORE_FIXED_GAP_PAID_CONFIDENCE_FULL_PROOF_CANDIDATE.md), [independent audit](../../../reviews/general/editorial/foundations/CORE_FIXED_GAP_PAID_CONFIDENCE_FULL_PROOF_CANDIDATE_INDEPENDENT_AUDIT.md) |

Appendices A–E draw on constituent analytic proofs that were independently reviewed, not human approval of the integrated rewrite. The executed core fixture checks symbolic unit-bump, operator and positivity algebra, not optical fields; the rational Hankel fixture belongs only to the companion. No new execution or measurement occurred. Human sign-off on the cutoff, positivity, admission and both count laws is unrecorded, as are independent real calibration and a priority verdict.

## Held references

1. E. Semboloni et al., “On the shear estimation bias induced by the spatial variation of colour across galaxy profiles,” *MNRAS* **432** (2013), 2385–2401, [doi:10.1093/mnras/stt602](https://doi.org/10.1093/mnras/stt602), §§2, 2.1 and 5.2; Eqs. 11, 16, 25.
2. Nirit Nussbaum-Hoffer and Tomer Michaeli, “[Multispectral Reconstruction From Reference Objects in the Scene](https://openaccess.thecvf.com/content_ICCVW_2019/papers/PBDL/Hoffer_Multispectral_Reconstruction_From_Reference_Objects_in_the_Scene_ICCVW_2019_paper.pdf#page=2),” *ICCV Workshops* (2019), §2, Lemma 2.1 and Eq. 7.
