**New recovery-stage document, independently statically audited; not an original historical byte stream.** Self-contained main sufficiency derivation, independently static PASS: exact continuous native-square open law/global bandlimit, protected nonzero aperture division, both complex signed Airy coefficient identities and known unit-flux cubic mass subtraction, known phase corrections and one global center. Covariance needs no isotropy; selected shear needs selected positive intrinsic isotropy. No finite noise/aperture uncertainty; human proof signoff outstanding.

# Author-only proof candidate: sufficient conditions in Core Theorem 1

We prove only sufficiency for the exact calibrated observation law. Let the true incident cutoff have known probability law \(\nu(d\kappa)=q(\kappa)\,d\kappa\) with continuous positive density on a compact interval \(I\subset(0,\infty)\). At cutoff \(\kappa\), the pre-optical position \(X_\kappa\) has an unknown conditional density of **unit mass**, with all conditional supports in one fixed compact spatial set. No separability of spectrum and position is required. The true scalar efficiency \(0<\eta\le1\) and chromatic displacement \(d\) are fixed, known and continuous. The normalized clear circular Airy optical transfer \(H_\kappa\) and native square are fixed and known. Let the target weight \(\tau\ge0\) satisfy \(\int\tau\,d\nu=1\), and write
\[
 s=\kappa^{-1},\qquad V=\operatorname{span}\{1,s\},\qquad a=\tau/\eta.
\]
Assume \(a,ad_1,ad_2\in V\). We show that the exact square HIT/MISS law on a nonempty real open two-dimensional set determines the central covariance of the pre-optical target.

## 1. Exact native-square law and local aperture division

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

## 2. Extract the four shifted spatial-moment rows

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

## 3. Undo the known phase before centering the selected aggregate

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

This closes only the sufficient part of [Core Theorem 1](focused_shear/manuscript/CONTINUUM_TARGET_CANDIDATE_MANUSCRIPT_REVISED.md). All equalities compare the same actual known transfer, spectrum, gain, phase and pose law, and no extra calibration is inferred by the argument. Real analyticity and local derivative identification here are exact-law statements, not controlled extrapolation of noise or reconstruction from a finite pose track. The two executed arithmetic fixtures elsewhere check selected algebra, not this sufficiency proof. No external search, computation, optical run or manuscript edit was made for this candidate.
